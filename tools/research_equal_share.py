#!/usr/bin/env python3
"""Plan CAS-protected, equal nominal research slots; never authorize research.

The Chat worker reads this Source file, the allocation map, and the service
ledger. It commits ``ledger_after_text`` with ``expected_blob_sha`` through the
existing GitHub update-file connector before acting on a plan. A conflicting or
unknown write MUST be read back and reconciled under the original platform run
ID. This module has no network, CLAIM, Task, permission, or timeout authority.

Only reserve/start/finish/cancel alter slot accounting. No historical Issue or
Task-event replay is needed. An unfinished scientific frontier may be yielded
after a slot and continued in a later slot; completion of mathematics is never
a fairness boundary. The quantity measured is nominal slots, not CPU/tokens.
"""
from __future__ import annotations

import argparse
import copy
from datetime import datetime, timedelta, timezone
import json
import math
from pathlib import Path
import sys


MAP_SCHEMA = "ENTERPRISE_MATH_MOTHER_PROBLEM_ALLOCATION_MAP_V1"
LEDGER_SCHEMA = "ENTERPRISE_MATH_MOTHER_PROBLEM_SERVICE_LEDGER_V1"
PLAN_SCHEMA = "ENTERPRISE_MATH_MOTHER_PROBLEM_SLOT_PLAN_V1"
QUANTUM_SECONDS = 600
SAVE_MARGIN_SECONDS = 120
ACTIVE = {"RESERVED", "STARTED"}
TERMINAL = {"YIELDED", "CANCELLED"}
MODES = {"CANONICAL_TASK", "PORTABLE", "REVIEW"}
PRIORITY_WEIGHTS = {"P0": 0.4, "P1": 0.3, "P2": 0.2, "P3": 0.1}


class PlanError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise PlanError(message)


def nonempty(value, name):
    require(isinstance(value, str) and bool(value.strip()), name + " is required")
    return value


def clock(value):
    nonempty(value, "timezone-aware timestamp")
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise PlanError("invalid timestamp: " + value) from exc
    require(result.tzinfo is not None, "timestamp must include a timezone")
    return result.astimezone(timezone.utc)


def at(value):
    return value.astimezone(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z").replace(".000Z", "Z")


def encoded(value):
    def normalize(item):
        if isinstance(item, dict):
            return {key: normalize(child) for key, child in item.items()}
        if isinstance(item, list):
            return [normalize(child) for child in item]
        if isinstance(item, float) and item.is_integer():
            return int(item)
        return item
    return (json.dumps(normalize(value), ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")


def new_ledger(epoch_id, created_at):
    """Used once by deployment, never implicitly by a missing-ledger worker."""
    clock(created_at)
    return {
        "schema": LEDGER_SCHEMA,
        "epoch_id": nonempty(epoch_id, "epoch_id"),
        "created_at": created_at,
        "revision": 0,
        "quantum_seconds": QUANTUM_SECONDS,
        "measurement": "NOMINAL_RESEARCH_SLOTS_NOT_CPU_OR_TOKENS",
        "execution_authorized": False,
        "groups": {},
        "runs": {},
        "active_run_by_worker": {},
    }


def _schema(value):
    return value.get("schema", value.get("schema_version"))


def _groups(allocation_map):
    require(_schema(allocation_map) == MAP_SCHEMA, "unsupported allocation-map schema")
    groups = {}
    for group in allocation_map.get("groups", []):
        key = nonempty(group.get("mother_problem_id"), "mother_problem_id")
        require(key not in groups, "duplicate mother_problem_id")
        groups[key] = group
    require(isinstance(allocation_map.get("task_assignments"), dict), "task_assignments is required")
    return groups


def _scientific_open(group):
    return group.get("group_kind") == "SCIENTIFIC" and group.get("status") == "OPEN"


def _budget_available(group):
    if not _scientific_open(group):
        return False
    available = group.get("available_for_budget", True)
    require(type(available) is bool, "available_for_budget must be a Source boolean")
    if not available:
        nonempty(group.get("availability_reason"), "shared-map unavailable reason")
        require(bool(group.get("evidence")), "unavailable mother needs source evidence")
        clock(group.get("recheck_after"))
    return available


def _validate_ledger(ledger):
    require(_schema(ledger) == LEDGER_SCHEMA, "unsupported ledger schema")
    require(ledger.get("quantum_seconds") == QUANTUM_SECONDS, "quantum must be 600 nominal seconds")
    require(ledger.get("execution_authorized") is False, "service ledger cannot authorize execution")
    require(isinstance(ledger.get("revision"), int) and ledger["revision"] >= 0, "invalid ledger revision")
    for field in ("groups", "runs", "active_run_by_worker"):
        require(isinstance(ledger.get(field), dict), "ledger " + field + " must be an object")
    # Counters are cached service accounting, not recomputed from Task history.
    for group in ledger["groups"].values():
        for field in ("served_slots", "inflight_slots"):
            require(type(group.get(field)) is int and group[field] >= 0, "invalid service counter")
    for worker_id, run_id in ledger["active_run_by_worker"].items():
        run = ledger["runs"].get(run_id, {})
        require(run.get("worker_id") == worker_id and run.get("state") in ACTIVE,
                "active worker index disagrees with run ledger")


def _bucket(ledger, group_id):
    bucket = ledger["groups"].setdefault(group_id, {
        "served_slots": 0, "inflight_slots": 0,
        "observed_wall_elapsed_seconds": 0.0,
        "started_slots": 0,
    })
    bucket.setdefault("observed_wall_elapsed_seconds", 0.0)
    bucket.setdefault("started_slots", 0)
    return bucket


def _digest_race(seed, domain, key, weight=1.0):
    # Recorded lottery seed, not a cryptographic identity or evidence digest.
    value = 2166136261
    for byte in (seed + "\0" + domain + "\0" + key).encode("utf-8"):
        value = ((value ^ byte) * 16777619) & 0xffffffff
    value = ((value ^ (value >> 16)) * 0x85ebca6b) & 0xffffffff
    value = ((value ^ (value >> 13)) * 0xc2b2ae35) & 0xffffffff
    value = (value ^ (value >> 16)) & 0xffffffff
    unit = (value + 1) / (2 ** 32 + 1)
    return -math.log(unit) / max(weight, 1e-12), key


def _waiting_days(task, now):
    """Use only supplied canonical availability, never creation age guesses."""
    if task.get("scheduling_history_degraded"):
        return 0.0, False
    edges = [e for e in task.get("scheduling_trace", []) if e.get("event") == "AVAILABLE"]
    if not edges:
        return 0.0, False
    try:
        edge = max(edges, key=lambda e: (clock(e["at"]), e.get("comment_id") or 0, e.get("phase", 0)))
        if not edge.get("eligible"):
            return 0.0, True
        return max(0.0, (now - clock(edge["at"])).total_seconds() / 86400), True
    except (KeyError, PlanError):
        return 0.0, False


def _choose_task(tasks, seed, now):
    """Existing priority shares and waiting bonus apply inside ONE mother only.

    Inventory projections often omit accepted-CLAIM and availability traces.
    Missing evidence is explicitly degraded, never interpreted as 'unclaimed'.
    No parent-task hierarchy is used to create additional mother shares.
    """
    priorities = sorted({t.get("priority", "P2") for t in tasks})
    priority = min(priorities, key=lambda p: _digest_race(seed, "within-mother-priority", p, PRIORITY_WEIGHTS.get(p, 0.1)))
    pool = [t for t in tasks if t.get("priority", "P2") == priority]
    def details(task):
        days, known = _waiting_days(task, now)
        count = task.get("successful_claim_count")
        count_known = type(count) is int and count >= 0
        age = 1 + min(3.0, days / 7)
        weight = age * ((1.5 if count == 0 else 1.0) / (1 + min(count, 3)) if count_known else 1.0)
        return weight, known, count_known, days
    chosen = min(pool, key=lambda t: _digest_race(seed, "within-mother-task", t["task_id"], details(t)[0]))
    weight, wait_known, count_known, days = details(chosen)
    return chosen, {
        "method": "SEEDED_PRIORITY_AND_WAITING_WITHIN_SELECTED_MOTHER",
        "priority_weights": PRIORITY_WEIGHTS,
        "selected_task_weight": weight,
        "canonical_waiting_history_available": wait_known,
        "canonical_claim_count_available": count_known,
        "waiting_days": days,
    }


def _candidates(allocation_map, inventory, request, groups):
    """Prepare candidates, with native exact authorization still mandatory."""
    by_group = {}
    diagnostics = {"unmapped_tasks": [], "role_mismatch_tasks": [], "stale_mapping_tasks": [],
                   "excluded_group_tasks": [], "review_only_tasks": [], "unknown_waiting_history": True}
    allowed_kinds = request.get("allowed_task_kinds", ["RESEARCH"])
    require(isinstance(allowed_kinds, list), "allowed_task_kinds must be a list")
    # Service duty is not a Source identity. A PUBLIC_MATH_INTAKE automation may
    # hold a genuine RESEARCHER role; neither string grants a native permission.
    source_role = request.get("source_role", request.get("worker_role"))
    for task in inventory.get("tasks", []):
        task_id = task.get("task_id")
        if task.get("dispatch_state") != "NEEDS_DISPATCH" or task.get("kind") not in allowed_kinds:
            continue
        assignment = allocation_map["task_assignments"].get(task_id, {})
        group_id = assignment.get("mother_problem_id")
        if assignment.get("status") != "MAPPED" or not group_id:
            diagnostics["unmapped_tasks"].append(task_id)
            continue
        if assignment.get("publication_id") and assignment["publication_id"] != task.get("publication_id"):
            diagnostics["stale_mapping_tasks"].append(task_id)
            continue
        if group_id not in groups or not _scientific_open(groups[group_id]):
            diagnostics["excluded_group_tasks"].append(task_id)
            continue
        required_role = (task.get("continuation") or {}).get("required_role")
        if required_role and required_role != source_role:
            diagnostics["role_mismatch_tasks"].append(task_id)
            continue
        if not task.get("publication_id"):
            continue
        review_only = "LEGACY_FROZEN_RETURN_PENDING_DRIVER_REVIEW"
        if (assignment.get("review_only_publication_id") == task["publication_id"]
                or task.get("review_required_for_research_continuation") is True
                or task.get("evidence_status") == review_only
                or (task.get("continuation") or {}).get("evidence_status") == review_only):
            diagnostics["review_only_tasks"].append(task_id)
            continue
        by_group.setdefault(group_id, {"tasks": [], "portable": [], "reviews": []})["tasks"].append(task)
    for portable in request.get("portable_candidates", []):
        group_id = portable.get("mother_problem_id")
        require(group_id in groups and _scientific_open(groups[group_id]),
                "portable candidate must name an OPEN scientific allocation group")
        for field in ("frontier_ref", "source_permission_ref", "author_ref"):
            nonempty(portable.get(field), "portable " + field)
        by_group.setdefault(group_id, {"tasks": [], "portable": [], "reviews": []})["portable"].append(portable)
    for review in request.get("review_candidates", []):
        group_id = review.get("mother_problem_id")
        require(group_id in groups and _scientific_open(groups[group_id]),
                "review candidate must name an OPEN scientific allocation group")
        for field in ("result_ref", "driver_authorization_receipt_ref", "author_ref"):
            nonempty(review.get(field), "review " + field)
        by_group.setdefault(group_id, {"tasks": [], "portable": [], "reviews": []})["reviews"].append(review)
    diagnostics["scientific_open_without_candidate"] = sorted(
        g for g, value in groups.items() if _scientific_open(value) and g not in by_group)
    diagnostics["selection_is_claim"] = False
    return by_group, diagnostics


def _choose_work(pool, request, group_id, seed, now):
    # Advice ranks only current candidates inside the already selected mother.
    # It neither creates a candidate nor supplies any execution authorization.
    diagnostic = None

    def text(value):
        return isinstance(value, str) and bool(value.strip())

    def fallback(status, reason):
        return {"status": status, "mother_problem_id": group_id, "reason": reason}

    if "within_mother_preferences" in request:
        preferences = request["within_mother_preferences"]
        if not isinstance(preferences, list):
            diagnostic = fallback("FALLBACK_INVALID_ADVICE", "within_mother_preferences must be a list")
        else:
            matching = [p for p in preferences if isinstance(p, dict) and p.get("mother_problem_id") == group_id]
            if len(matching) > 1:
                diagnostic = fallback("FALLBACK_AMBIGUOUS_ADVICE", "multiple advice entries name the selected mother")
            elif len(matching) == 1:
                advice = matching[0]
                if (not all(text(advice.get(field)) for field in ("strategy_ref", "frontier_ref", "rationale"))
                        or not isinstance(advice.get("preferred_work"), list) or not advice["preferred_work"]):
                    diagnostic = fallback("FALLBACK_INVALID_ADVICE", "advice needs source references, rationale, and ordered exact work selectors")
                else:
                    for index, selector in enumerate(advice["preferred_work"]):
                        if not isinstance(selector, dict):
                            continue
                        matches = []
                        mode = selector.get("mode")
                        if mode == "CANONICAL_TASK" and text(selector.get("task_id")) and text(selector.get("publication_id")):
                            matches = [t for t in pool["tasks"] if t["task_id"] == selector["task_id"] and t["publication_id"] == selector["publication_id"]]
                        elif mode == "REVIEW" and text(selector.get("result_ref")):
                            matches = [r for r in pool["reviews"] if r["result_ref"] == selector["result_ref"]]
                        elif mode == "PORTABLE" and text(selector.get("frontier_ref")):
                            matches = [p for p in pool["portable"] if p["frontier_ref"] == selector["frontier_ref"]]
                        if len(matches) != 1:
                            continue
                        chosen = matches[0]
                        choice = ({"mode": "CANONICAL_TASK", "task_id": chosen["task_id"], "publication_id": chosen["publication_id"]}
                                  if mode == "CANONICAL_TASK" else {**copy.deepcopy(chosen), "mode": mode})
                        choice["selection"] = {"method": "SOURCE_BOUND_PREFERENCE_WITHIN_SELECTED_MOTHER",
                                               "strategy_ref": advice["strategy_ref"], "frontier_ref": advice["frontier_ref"],
                                               "rationale": advice["rationale"], "preference_index": index}
                        return choice, {"status": "APPLIED", "mother_problem_id": group_id, "preference_index": index}
                    diagnostic = fallback("FALLBACK_NO_UNIQUE_MATCH", "no exact selector uniquely matches a current eligible candidate")
    if pool["tasks"]:
        chosen, detail = _choose_task(pool["tasks"], seed, now)
        return {"mode": "CANONICAL_TASK", "task_id": chosen["task_id"], "publication_id": chosen["publication_id"], "selection": detail}, diagnostic
    if pool["reviews"]:
        chosen = min(pool["reviews"], key=lambda p: _digest_race(seed, "review-result", p["result_ref"]))
        return {**copy.deepcopy(chosen), "mode": "REVIEW"}, diagnostic
    chosen = min(pool["portable"], key=lambda p: _digest_race(seed, "portable-frontier", p["frontier_ref"]))
    return {**copy.deepcopy(chosen), "mode": "PORTABLE"}, diagnostic


def _request_run(request, ledger):
    run_id = nonempty(request.get("run_id"), "actual platform run_id")
    worker_id = nonempty(request.get("worker_id"), "worker_id")
    run = ledger["runs"].get(run_id)
    if run:
        require(run["worker_id"] == worker_id, "run_id belongs to another worker")
    return run_id, worker_id, run


def _run_status(run, now):
    if run.get("recovery_required"):
        return "RECOVER_ORIGINAL_RUN_AND_PENDING_WRITES"
    if run["state"] == "RESERVED":
        return "VERIFY_EXACT_NATIVE_OR_PORTABLE_AUTHORIZATION_THEN_START"
    if run["state"] == "STARTED":
        if now >= clock(run["deadline_at"]):
            return "CHECKPOINT_AND_RELEASE_NOW_DO_NOT_START_MORE_SCIENCE"
        if now >= clock(run["save_by_at"]):
            return "SAVE_AND_PREPARE_LEGAL_HANDOFF"
        return "CONTINUE_WITHIN_ORIGINAL_SLOT"
    return "NO_MORE_SCIENTIFIC_WORK_IN_THIS_PLATFORM_RUN"


def _execution(execution, run, allocation_map):
    require(isinstance(execution, dict), "execution evidence is required")
    mode = execution.get("mode")
    require(mode in MODES, "unknown execution mode")
    if mode == "CANONICAL_TASK":
        task_id = nonempty(execution.get("task_id"), "exact task_id")
        assignment = allocation_map["task_assignments"].get(task_id, {})
        require(assignment.get("status") == "MAPPED" and assignment.get("mother_problem_id") == run["mother_problem_id"],
                "authorized exact task must belong to the reserved mother problem")
        nonempty(execution.get("publication_id"), "current publication_id")
        require(not assignment.get("publication_id") or assignment["publication_id"] == execution["publication_id"],
                "new publication requires a current authoritative allocation mapping")
        if run["state"] == "RESERVED":
            require(assignment.get("review_only_publication_id") != execution["publication_id"],
                    "review-only publication cannot start a canonical research task")
        nonempty(execution.get("authorization_receipt_ref"), "genuine current native authorization receipt")
    elif mode == "PORTABLE":
        for field in ("frontier_ref", "source_permission_ref", "author_ref"):
            nonempty(execution.get(field), "portable " + field)
        require(execution.get("mother_problem_id") == run["mother_problem_id"],
                "portable execution must belong to the reserved mother problem")
    else:
        for field in ("result_ref", "driver_authorization_receipt_ref", "author_ref"):
            nonempty(execution.get(field), "review " + field)
        require(execution.get("mother_problem_id") == run["mother_problem_id"],
                "review must belong to the reserved mother problem")
    return copy.deepcopy(execution)


def plan(operation, allocation_map, ledger, inventory, request, *, ledger_raw=None, ledger_blob_sha=None):
    """Return a proposed CAS write and next action, without side effects."""
    require(operation in {"reserve", "start", "finish", "interrupt", "cancel", "status"}, "unknown operation")
    groups = _groups(allocation_map)
    _validate_ledger(ledger)
    now = clock(request.get("now"))
    before_raw = encoded(ledger) if ledger_raw is None else ledger_raw
    require(json.loads(before_raw) == ledger, "ledger bytes do not match parsed ledger")
    expected = nonempty(ledger_blob_sha, "GitHub-provided ledger_blob_sha")
    require(len(expected) == 40 and all(c in "0123456789abcdef" for c in expected), "ledger_blob_sha must be the GitHub file blob SHA")
    if request.get("expected_blob_sha") is not None:
        require(request["expected_blob_sha"] == expected, "read ledger blob SHA does not match exact input bytes")
    after = copy.deepcopy(ledger)
    run_id, worker_id, original = _request_run(request, after)
    run = original
    diagnostics = {}
    changed = False
    next_action = None

    if operation == "reserve":
        if original:
            # One actual platform run can never buy a second slot, including
            # after cancellation or a finished but mathematically OPEN frontier.
            next_action = _run_status(original, now)
        else:
            nonempty(request.get("run_identity_ref"), "verified current platform-run identity reference")
            nonempty(request.get("worker_role"), "worker_role")
            seed = nonempty(request.get("selection_seed"), "new-run random selection_seed")
            require(request.get("pending_mutation_resolved") is True,
                    "reconcile pending/UNKNOWN writes before reserving another slot")
            require(request.get("prior_execution_safely_released") is True,
                    "existing own execution must be safely released; passive lease expiry is insufficient")
            active = after["active_run_by_worker"].get(worker_id)
            require(not active, "worker has unresolved earlier run " + str(active))
            candidates, diagnostics = _candidates(allocation_map, inventory, request, groups)
            scores = {g: after["groups"].get(g, {}).get("served_slots", 0) +
                         after["groups"].get(g, {}).get("inflight_slots", 0)
                      for g, group in groups.items() if _budget_available(group)}
            diagnostics["source_unavailable_groups"] = [
                {"mother_problem_id": g, "reason": group["availability_reason"],
                 "evidence": group["evidence"], "recheck_after": group["recheck_after"],
                 "recheck_due": now >= clock(group["recheck_after"])}
                for g, group in groups.items() if _scientific_open(group) and not _budget_available(group)]
            if not scores:
                next_action = "NO_OPEN_SCIENTIFIC_MOTHER_PROBLEM"
            else:
                least = min(scores.values())
                lowest = [g for g, count in scores.items() if count == least]
                executable = [g for g in scores if g in candidates]
                selected_score = min((scores[g] for g in executable), default=None)
                tied = [g for g in executable if scores[g] == selected_score]
                deferred = sorted(g for g in scores if selected_score is not None and scores[g] < selected_score)
                diagnostics["global_group_scores"] = scores
                diagnostics["global_minimum_service_groups"] = sorted(lowest)
                diagnostics["minimum_groups_without_worker_candidate"] = sorted(g for g in lowest if g not in candidates)
                diagnostics["executable_minimum_service_score"] = selected_score
                diagnostics["deferred_lower_service_groups"] = deferred
                if not tied:
                    next_action = "NO_SLOT_FOR_ROLE_FIND_AUTHORIZED_FRONTIER"
                else:
                    next_action = "RESERVE_EXECUTABLE_MINIMUM"
            if next_action == "RESERVE_EXECUTABLE_MINIMUM":
                group_id = min(tied, key=lambda g: _digest_race(seed, "equal-mother-tie", g))
                choice, preference_diagnostic = _choose_work(candidates[group_id], request, group_id, seed, now)
                if preference_diagnostic:
                    diagnostics["within_mother_preference"] = preference_diagnostic
                run = {"run_id": run_id, "worker_id": worker_id,
                       "worker_role": request["worker_role"],
                       "source_role": request.get("source_role"),
                       "run_identity_ref": request["run_identity_ref"],
                       "mother_problem_id": group_id, "state": "RESERVED",
                       "reserved_at": at(now), "nominal_seconds": QUANTUM_SECONDS,
                       "allocation_map_source_commit": allocation_map.get("source_commit"), "selection_seed": seed,
                       "selection": choice, "recovery_required": False,
                       "inventory_snapshot_id": inventory.get("snapshot_id"),
                       "service_score_before": scores[group_id]}
                if deferred:
                    run["deferred_lower_service_groups"] = deferred
                after["runs"][run_id] = run
                after["active_run_by_worker"][worker_id] = run_id
                _bucket(after, group_id)["inflight_slots"] += 1
                changed = True
                next_action = "COMMIT_RESERVATION_CAS_THEN_VERIFY_EXACT_AUTHORIZATION"

    elif operation == "status":
        require(run is not None, "unknown run_id")
        next_action = _run_status(run, now)

    elif operation == "start":
        require(run is not None, "reserve this actual platform run first")
        execution = _execution(request.get("execution"), run, allocation_map)
        if run["state"] in {"STARTED", "YIELDED"}:
            require(run.get("execution") == execution, "start retry changes execution evidence")
            next_action = _run_status(run, now)
        else:
            require(run["state"] == "RESERVED", "cancelled run cannot start")
            require(not run.get("recovery_required"), "resolve interrupted reservation before start")
            require(request.get("reservation_cas_verified") is True,
                    "verify committed reservation before start")
            require(run["mother_problem_id"] in groups and _budget_available(groups[run["mother_problem_id"]]),
                    "mother problem is no longer OPEN, scientific, and budget-available")
            require(now >= clock(run["reserved_at"]), "start precedes reservation")
            run.update(state="STARTED", execution=execution, started_at=at(now),
                       deadline_at=at(now + timedelta(seconds=QUANTUM_SECONDS)),
                       save_by_at=at(now + timedelta(seconds=QUANTUM_SECONDS - SAVE_MARGIN_SECONDS)))
            _bucket(after, run["mother_problem_id"])["started_slots"] += 1
            changed = True
            next_action = "COMMIT_START_CAS_BEFORE_SCIENCE_STOP_BY_DEADLINE"

    elif operation == "interrupt":
        require(run is not None and run["state"] in ACTIVE, "only an active slot can be interrupted")
        reason = nonempty(request.get("reason"), "interruption reason")
        if not run.get("recovery_required"):
            run.update(recovery_required=True, interrupted_at=at(now), interruption_reason=reason)
            changed = True
        next_action = "RECOVER_ORIGINAL_RUN_NO_AUTO_EXPIRY_NO_NEW_SLOT"

    elif operation == "cancel":
        require(run is not None, "unknown run_id")
        if run["state"] == "CANCELLED":
            next_action = _run_status(run, now)
        else:
            require(run["state"] == "RESERVED", "started research consumes service even if no progress; finish it")
            nonempty(request.get("reason"), "cancellation reason")
            require(request.get("no_science_started") is True, "cannot cancel an executed slot")
            require(request.get("pending_mutation_resolved") is True and
                    request.get("prior_execution_safely_released") is True,
                    "cancel requires reconciled writes and no protected execution")
            if run.get("recovery_required"):
                nonempty(request.get("reconciliation_receipt_ref"), "interruption reconciliation receipt")
            run.update(state="CANCELLED", ended_at=at(now), cancellation_reason=request["reason"],
                       recovery_required=False)
            _bucket(after, run["mother_problem_id"])["inflight_slots"] -= 1
            after["active_run_by_worker"].pop(worker_id, None)
            changed = True
            next_action = "COMMIT_CANCELLATION_NO_SERVICE_OR_RESULT_CREDIT"

    elif operation == "finish":
        require(run is not None, "unknown run_id")
        if run["state"] == "YIELDED":
            next_action = _run_status(run, now)
        else:
            require(run["state"] == "STARTED", "unexecuted reservations cannot be recorded as served")
            evidence = request.get("finish_evidence")
            require(isinstance(evidence, dict), "finish_evidence is required")
            require(evidence.get("safe_boundary_verified") is True and
                    evidence.get("pending_mutation_resolved") is True,
                    "finish requires safe boundary and reconciled writes; passive expiry is insufficient")
            nonempty(evidence.get("outcome"), "honest scientific outcome including NO_PROGRESS or PARTIAL")
            if run["execution"]["mode"] == "CANONICAL_TASK":
                nonempty(evidence.get("release_receipt_ref") or evidence.get("terminal_receipt_ref"),
                         "verified native release=true checkpoint or legal terminal receipt")
            elif run["execution"]["mode"] == "PORTABLE":
                nonempty(evidence.get("frontier_checkpoint_ref"), "portable scientific frontier/checkpoint reference")
                require(evidence.get("source_save_status") in {"DURABLE", "KNOWN_PERSISTENCE_DEBT"},
                        "portable persistence must be durable or explicitly known debt")
                if evidence["source_save_status"] == "DURABLE":
                    nonempty(evidence.get("source_evidence_ref"), "source commit/path/hash evidence")
                else:
                    nonempty(evidence.get("persistence_debt_ref"), "honest known persistence debt reference")
            else:
                nonempty(evidence.get("review_evidence_ref"), "genuine mathematical review evidence/record")
            if run["execution"].get("protected_research_run_ref"):
                nonempty(evidence.get("release_receipt_ref") or evidence.get("terminal_receipt_ref"),
                         "release evidence for an actually protected research run")
            if run.get("recovery_required"):
                nonempty(evidence.get("reconciliation_receipt_ref"), "interruption reconciliation receipt")
            require(now >= clock(run["started_at"]), "finish precedes start")
            elapsed = (now - clock(run["started_at"])).total_seconds()
            run.update(state="YIELDED", ended_at=at(now), recovery_required=False,
                       finish_evidence=copy.deepcopy(evidence),
                       observed_wall_elapsed_seconds=elapsed,
                       overrun_wall_seconds=max(0.0, elapsed - QUANTUM_SECONDS))
            bucket = _bucket(after, run["mother_problem_id"])
            bucket["inflight_slots"] -= 1
            bucket["served_slots"] += 1
            bucket["observed_wall_elapsed_seconds"] += elapsed
            after["active_run_by_worker"].pop(worker_id, None)
            changed = True
            next_action = "COMMIT_YIELD_ONE_SERVED_SLOT_REGARDLESS_OF_SCIENTIFIC_OUTCOME"

    if changed:
        after["revision"] += 1
        after["updated_at"] = at(now)
        _validate_ledger(after)
    after_raw = encoded(after) if changed else before_raw
    selected = (run or {}).get("execution", (run or {}).get("selection", {}))
    return {
        "schema": PLAN_SCHEMA,
        "operation": operation,
        "execution_authorized": False,
        "selection_is_claim": False,
        "commit_required": changed,
        "expected_blob_sha": expected,
        "ledger_after": after,
        "ledger_after_text": after_raw.decode("utf-8"),
        "run_id": run_id,
        "mother_problem_id": (run or {}).get("mother_problem_id"),
        "exact_task_id": selected.get("task_id"),
        "execution_mode": selected.get("mode"),
        "state": (run or {}).get("state"),
        "nominal_seconds": QUANTUM_SECONDS,
        "next_action": next_action,
        "diagnostics": diagnostics,
        "retry_rule": "CAS_CONFLICT_OR_UNKNOWN_READ_BACK_ORIGINAL_RUN_ID_NEVER_CHANGE_ID",
        "measurement_limit": "NOMINAL_SLOTS; WALL_ELAPSED_INCLUDES_INTERRUPTION; CPU_AND_TOKENS_UNOBSERVED",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--operation", required=True, choices=["reserve", "start", "finish", "interrupt", "cancel", "status"])
    parser.add_argument("--allocation-map", required=True)
    parser.add_argument("--ledger", required=True)
    parser.add_argument("--ledger-blob-sha", required=True, help="exact blob SHA returned by GitHub fetch_file")
    parser.add_argument("--inventory", help="canonical candidate projection; required for reserve, may have tasks=[]")
    parser.add_argument("--request", required=True)
    parser.add_argument("--output-plan", help="write JSON plan here instead of stdout")
    parser.add_argument("--output-ledger", help="write exact proposed UTF-8 ledger bytes here for GitHub CAS")
    args = parser.parse_args(argv)
    try:
        require(args.operation != "reserve" or bool(args.inventory), "reserve needs an explicit inventory file")
        raw = Path(args.ledger).read_bytes()
        result = plan(args.operation,
                      json.loads(Path(args.allocation_map).read_bytes()),
                      json.loads(raw),
                      json.loads(Path(args.inventory).read_bytes()) if args.inventory else {},
                      json.loads(Path(args.request).read_bytes()), ledger_raw=raw, ledger_blob_sha=args.ledger_blob_sha)
        if args.output_ledger:
            Path(args.output_ledger).write_bytes(result["ledger_after_text"].encode("utf-8"))
        result_raw = encoded(result)
        if args.output_plan:
            Path(args.output_plan).write_bytes(result_raw)
        else:
            sys.stdout.buffer.write(result_raw)
        return 0
    except (PlanError, ValueError, OSError) as exc:
        print(json.dumps({"error": str(exc), "execution_authorized": False, "commit_required": False}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

