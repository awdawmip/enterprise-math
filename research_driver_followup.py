#!/usr/bin/env python3
"""Driver-review -> automatic follow-up taskset barrier.

A Driver review is a semantic checkpoint, not a place where the control loop may
silently stop.  Reviews created after the policy cutover must be followed by one
immutable follow-up packet.  The packet either:

* pins one or more post-review immutable task publications (the normal case); or
* proves that the canonical parent Objective is already CLOSED; or
* closes a satisfied Task and records a concrete return to the portfolio queue,
  without closing its parent Objective; or
* binds an exact synthesized integration route to an existing published task,
  with explicit current-Driver continuation when that publication is superseded; or
* accepts a pinned negative scientific result while preserving an incomplete
  Task, unknown original process obligations and an unclosed parent.

The packet explicitly evaluates formalization, external prior-art/duplication,
independent replication, integration/tool harvest, adversarial audit, and
mathematical-continuation gates.  A terminal review cannot become terminal
runtime authority while its required follow-up packet is missing or invalid.

Historical reviews before the cutover remain immutable compatibility evidence.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from control_plane import research_result_records_impl as result_impl
import research_objective_records
from tools import research_task_records, research_taskbook

ROOT = Path(__file__).resolve().parent
PACKET_ROOT = ROOT / "research_driver_followups"

SCHEMA = "ENTERPRISE_MATH_DRIVER_REVIEW_FOLLOWUP_V1"
POLICY = "AUTO_PUBLISH_TASKSET_OR_PARENT_CLOSE_V1"
# User-directed cutover: reviews at/after 2026-08-27 17:19 Asia/Taipei.
CUTOVER_REVIEWED_AT = "2026-08-27T09:19:00+00:00"

TASK_SCOPE_DECISION = "TASK_SCOPE_CLOSURE_PORTFOLIO_CONTINUATION"
EXISTING_ASSET_DECISION = "EXISTING_CONTROL_ASSET_BOUND"
EXISTING_TASK_DECISION = "EXISTING_PUBLISHED_TASK_BOUND"
RESULT_CONTINUATION_DECISION = "RESULT_ACCEPTED_TASK_OPEN_CONTINUATION"
RESULT_CONTINUATION_STATE = "ACCEPTED_RESULT_TASK_INCOMPLETE"
RESULT_SCOPE_BINDING_SCHEMA = "ENTERPRISE_MATH_ACCEPTED_RESULT_SCOPE_BINDING_V1"
TASK_COMPLETION_ASSESSMENT_SCHEMA = "ENTERPRISE_MATH_DRIVER_TASK_COMPLETION_ASSESSMENT_V1"
NEGATIVE_TASK_ALTERNATIVE_SCHEMA = "ENTERPRISE_MATH_DECLARED_NEGATIVE_TASK_ALTERNATIVE_V1"
DECISIONS = {"TASK_SET_PUBLISHED", "PARENT_OBJECTIVE_CLOSURE", TASK_SCOPE_DECISION, EXISTING_ASSET_DECISION,
             RESULT_CONTINUATION_DECISION, EXISTING_TASK_DECISION}
GATE_DECISIONS = {"REQUIRED", "SATISFIED_BY_REVIEWED_RESULT", "SATISFIED_BY_EXISTING_CONTROL_ASSET", "NOT_REQUIRED", "NOT_REVIEWED"}
GATES = (
    "MATHEMATICAL_CONTINUATION",
    "LEAN_FORMALIZATION",
    "EXTERNAL_PRIOR_ART_DUPLICATION",
    "INDEPENDENT_REPLICATION",
    "INTEGRATION_OR_TOOL_HARVEST",
    "ADVERSARIAL_AUDIT",
)
TASK_ROLES = {
    "MATHEMATICAL_CONTINUATION",
    "LEAN_FORMALIZATION",
    "EXTERNAL_PRIOR_ART_DUPLICATION",
    "INDEPENDENT_REPLICATION",
    "INTEGRATION_OR_TOOL_HARVEST",
    "ADVERSARIAL_AUDIT",
    "REVISION",
    "PARALLEL_REFERENCE_OR_SYNTHESIS",
    "OTHER",
}
GATE_TO_ROLE = {gate: gate for gate in GATES}
ID_RE = re.compile(r"^[A-Za-z0-9._-]+$")


class DriverFollowupError(ValueError):
    pass


def _load(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise DriverFollowupError(f"{path}: JSON root must be an object")
    return value


def _save_exclusive(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    try:
        with path.open("x", encoding="utf-8") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
    except FileExistsError as exc:
        raise DriverFollowupError(f"immutable follow-up packet already exists: {path}") from exc


def _parse_time(value: Any, label: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise DriverFollowupError(f"{label} is required")
    try:
        dt = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError as exc:
        raise DriverFollowupError(f"{label} is not ISO-8601") from exc
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _now(value: str | None = None) -> str:
    if value:
        return _parse_time(value, "created_at").isoformat()
    return datetime.now(timezone.utc).isoformat()


def _safe(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip() or not ID_RE.fullmatch(value.strip()):
        raise DriverFollowupError(f"{label} is invalid")
    return value.strip()


def packet_id(
    review_id: str, decision: str, task_publication_ids: list[str], *,
    supersedes_packet_id: str | None = None,
    continuation_publication_id: str | None = None,
) -> str:
    payload = {
        "review_id": review_id,
        "decision": decision,
        "task_publication_ids": sorted(task_publication_ids),
    }
    if supersedes_packet_id is not None:
        payload["supersedes_packet_id"] = supersedes_packet_id
    if continuation_publication_id is not None:
        payload["continuation_publication_id"] = continuation_publication_id
    return "DFU-" + hashlib.sha256(
        json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
    ).hexdigest()[:20].upper()


def iter_packets(root: Path = ROOT) -> list[dict[str, Any]]:
    directory = root / "research_driver_followups"
    if not directory.exists():
        return []
    out: list[dict[str, Any]] = []
    for path in sorted(directory.glob("*/*.json")):
        value = _load(path)
        schema = value.get("schema")
        # V1_3 stores a legacy followup_id, not a current packet_id.
        # Keep its immutable file as historical evidence, outside this index.
        if schema == "ENTERPRISE_MATH_RESEARCH_DRIVER_FOLLOWUP_V1_3":
            continue
        value["_path"] = path.relative_to(root).as_posix()
        out.append(value)
    return out


def _followup_record_pin(
    review_id: str, previous_id: str, root: Path,
) -> dict[str, str]:
    review_id = _safe(review_id, "review_id")
    previous_id = _safe(previous_id, "superseded follow-up packet_id")
    relative = f"research_driver_followups/{review_id}/{previous_id}.json"
    path = (root / relative).resolve()
    if not path.is_relative_to((root / "research_driver_followups").resolve()) or not path.is_file():
        raise DriverFollowupError("superseded follow-up source record is unavailable")
    data = path.read_bytes()
    previous = json.loads(data)
    if (not isinstance(previous, dict) or previous.get("review_id") != review_id
            or previous.get("packet_id") != previous_id
            or previous.get("schema") != SCHEMA or previous.get("policy") != POLICY):
        raise DriverFollowupError("superseded follow-up source identity mismatch")
    return {"packet_id": previous_id, "record_path": relative,
            "record_sha256": "sha256:" + hashlib.sha256(data).hexdigest()}


def packet_map(root: Path = ROOT) -> dict[str, dict[str, Any]]:
    grouped: dict[str, dict[str, dict[str, Any]]] = {}
    for item in iter_packets(root):
        rid = item.get("review_id")
        if not isinstance(rid, str) or not rid:
            raise DriverFollowupError(f"{item.get('_path', '<packet>')}: missing review_id")
        pid = _safe(item.get("packet_id"), "packet_id")
        group = grouped.setdefault(rid, {})
        if pid in group:
            raise DriverFollowupError(f"duplicate follow-up packet identity: {pid}")
        group[pid] = item
    out: dict[str, dict[str, Any]] = {}
    for rid, group in grouped.items():
        replaced: dict[str, str] = {}
        for pid, item in group.items():
            pin = item.get("supersedes_followup_packet")
            if pin is None:
                continue
            if item.get("decision") != EXISTING_TASK_DECISION or not isinstance(pin, dict):
                raise DriverFollowupError("follow-up correction requires the existing-published-task decision")
            previous_id = _safe(pin.get("packet_id"), "superseded follow-up packet_id")
            if previous_id == pid or previous_id not in group:
                raise DriverFollowupError("follow-up correction has a missing or self predecessor")
            if pin != _followup_record_pin(rid, previous_id, root):
                raise DriverFollowupError("superseded follow-up record path/digest drift")
            if previous_id in replaced:
                raise DriverFollowupError(f"multiple follow-up corrections for packet {previous_id}")
            previous = group[previous_id]
            for field in ("review_id", "result_id", "task_id", "source_publication_id", "driver_id"):
                if item.get(field) != previous.get(field):
                    raise DriverFollowupError(f"follow-up correction changes its source {field}")
            if _parse_time(item.get("created_at"), "created_at") < _parse_time(previous.get("created_at"), "previous created_at"):
                raise DriverFollowupError("follow-up correction predates its source packet")
            replaced[previous_id] = pid
        heads = set(group) - set(replaced)
        if len(heads) != 1:
            raise DriverFollowupError(f"multiple or cyclic follow-up packets for review {rid}")
        head = next(iter(heads))
        seen: set[str] = set()
        cursor = head
        while cursor not in seen:
            seen.add(cursor)
            pin = group[cursor].get("supersedes_followup_packet")
            if pin is None:
                break
            cursor = pin["packet_id"]
        if len(seen) != len(group):
            raise DriverFollowupError(f"disconnected follow-up correction chain for review {rid}")
        out[rid] = group[head]
    return out


def review_map(root: Path = ROOT) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for item in result_impl.iter_reviews(root):
        rid = item.get("review_id")
        if isinstance(rid, str) and rid:
            if rid in out:
                raise DriverFollowupError(f"duplicate review_id: {rid}")
            out[rid] = item
    return out


def result_map(root: Path = ROOT) -> dict[str, dict[str, Any]]:
    return result_impl.result_map(root)


def publication_map(root: Path = ROOT) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for item in research_task_records.iter_records(root):
        pid = item.get("publication_id")
        if isinstance(pid, str) and pid:
            if pid in out:
                raise DriverFollowupError(f"duplicate publication_id: {pid}")
            out[pid] = item
    return out


def review_requires_followup(review: dict[str, Any]) -> bool:
    reviewed = _parse_time(review.get("reviewed_at"), "reviewed_at")
    cutover = _parse_time(CUTOVER_REVIEWED_AT, "cutover")
    return reviewed >= cutover


def _source_parent_objective(
    review: dict[str, Any], result: dict[str, Any], root: Path
) -> str:
    pid = review.get("publication_id")
    for publication in research_task_records.iter_records(root):
        if publication.get("publication_id") == pid:
            if publication.get("task_id") != result.get("task_id"):
                raise DriverFollowupError("source publication task differs from reviewed result")
            parent = publication.get("parent_objective_id")
            if not isinstance(parent, str) or not parent.strip():
                raise DriverFollowupError("source publication has no parent_objective_id")
            return parent.strip()
    raise DriverFollowupError(f"review source publication is unavailable: {pid}")


def _objective_head(parent_objective_id: str, root: Path) -> dict[str, Any] | None:
    return research_objective_records.current_head(parent_objective_id, root)


def _result_continuation_spec(spec: dict[str, Any]) -> None:
    if (not {"decision", "tasks", "result_continuation"} <= set(spec)
            or set(spec)-{"decision", "gate_decisions", "tasks", "result_continuation"}):
        raise DriverFollowupError("accepted-result continuation requires exact spec fields")


def _result_acceptance_continuation(
    review: dict[str, Any], result: dict[str, Any], *, continuation: Any,
    tasks: list[Any], gates: dict[str, dict[str, Any]], root: Path,
    current_publication_required: bool = False,
) -> dict[str, Any]:
    """Accept the pinned negative result without certifying Task/process completion."""
    if review.get("disposition") != "ACCEPTED" or review.get("destination_class") != "NONE":
        raise DriverFollowupError("accepted-result continuation requires ACCEPTED/NONE authority")
    if result.get("terminal_verdict") != "NO_GO":
        raise DriverFollowupError("accepted-result continuation requires unchanged raw NO_GO")
    if result.get("method_harvest") not in {"RESULT_ONLY", "CANDIDATE_NOT_TOOL"}:
        raise DriverFollowupError("accepted-result continuation cannot grant tool-bearing harvest")
    if tasks:
        raise DriverFollowupError("accepted-result continuation cannot publish tasks")
    if current_publication_required:
        current = research_task_records.current_records(root).get(str(result.get("task_id")))
        if current is None or current.get("publication_id") != result.get("publication_id"):
            raise DriverFollowupError("accepted-result continuation requires the current operational Task publication")
    fields = {"source_result_id", "parent_objective_id", "original_terminal_verdict",
              "accepted_result_scope", "scope_evidence", "original_process_status", "unresolved_obligations",
              "action", "dispatcher", "next_action", "remaining_parent_scope", "evidence_refs",
              "task_completion_granted", "parent_completion_granted", "parent_final_granted"}
    if not isinstance(continuation, dict) or set(continuation) != fields:
        raise DriverFollowupError("accepted-result continuation requires exact typed fields")
    if (continuation["source_result_id"] != result.get("result_id")
            or continuation["original_terminal_verdict"] != "NO_GO"):
        raise DriverFollowupError("accepted-result continuation Result/verdict mismatch")
    if continuation["parent_objective_id"] != _source_parent_objective(review, result, root):
        raise DriverFollowupError("accepted-result continuation parent Objective mismatch")
    if (continuation["action"] != "REEVALUATE_CANONICAL_PORTFOLIO"
            or continuation["dispatcher"] != "research_control_dispatch.py"):
        raise DriverFollowupError("accepted-result continuation must reevaluate the canonical portfolio")
    if not isinstance(continuation["next_action"], str) or not continuation["next_action"].strip():
        raise DriverFollowupError("accepted-result continuation requires a concrete next_action")
    for field in ("remaining_parent_scope", "evidence_refs"):
        values = continuation[field]
        if (not isinstance(values, list) or not values
                or any(not isinstance(v, str) or not v.strip() for v in values)
                or len(values) != len(set(values))):
            raise DriverFollowupError(f"accepted-result continuation {field} requires nonempty unique strings")
    for flag in ("task_completion_granted", "parent_completion_granted", "parent_final_granted"):
        if continuation[flag] is not False:
            raise DriverFollowupError("accepted-result continuation grants no Task or parent completion/final")
    if continuation["original_process_status"] != "UNKNOWN":
        raise DriverFollowupError("accepted-result continuation must preserve original process UNKNOWN")
    obligations = continuation["unresolved_obligations"]
    if not isinstance(obligations, list) or not obligations:
        raise DriverFollowupError("accepted-result continuation requires unresolved process obligations")
    for obligation in obligations:
        if not isinstance(obligation, dict) or set(obligation) != {"kind", "status", "description", "evidence_refs"}:
            raise DriverFollowupError("accepted-result process obligation requires exact typed fields")
        refs = obligation["evidence_refs"]
        if (obligation["kind"] != "ORIGINAL_PROCESS_PROVENANCE" or obligation["status"] != "UNKNOWN"
                or not isinstance(obligation["description"], str) or not obligation["description"].strip()
                or not isinstance(refs, list) or not refs
                or any(not isinstance(v, str) or not v.strip() for v in refs)
                or len(refs) != len(set(refs))):
            raise DriverFollowupError("accepted-result process obligation must retain UNKNOWN with evidence")

    # The actual Driver supplies a scope quote. We verify its provenance, never
    # infer mathematical satisfaction or original chronology from its wording.
    relative, _ = _result_record_pin(review, result, root)
    raw = _load(root / relative)
    for field in ("result_id", "task_id", "publication_id", "terminal_verdict", "hard_target_disposition"):
        if raw.get(field) != result.get(field):
            raise DriverFollowupError(f"accepted-result continuation differs from raw Result: {field}")
    if raw.get("method_harvest") not in {"RESULT_ONLY", "CANDIDATE_NOT_TOOL"}:
        raise DriverFollowupError("accepted-result continuation cannot hide raw tool harvest")
    sources = [review]
    if review.get("review_authority_kind") == "REVIEW_SYNTHESIS":
        sources = _task_scope_synthesis_sources(review, result, root)
    reports = []
    for source in sources:
        _, _, report = _driver_task_assessment_report(source, result, root)
        if source.get("disposition") == "ACCEPTED":
            reports.append((source, report))
    scope = continuation["accepted_result_scope"]
    evidence = continuation["scope_evidence"]
    source_id = evidence.get("scientific_review_id") if isinstance(evidence, dict) else None
    reports = [(source, report) for source, report in reports if source.get("review_id") == source_id]
    if (not isinstance(scope, str) or not scope.strip() or len(reports) != 1
            or reports[0][1].count(scope) != 1):
        raise DriverFollowupError("accepted-result scope must uniquely quote the actual Driver's pinned report")
    source = next(source for source, report in reports if scope in report)
    _result_scope_evidence(continuation, source, result, root)
    _parse_result_scope_binding(reports[0][1], source, result, continuation)
    return copy.deepcopy(continuation)


def _parse_result_scope_binding(report, review, result, continuation) -> dict[str, Any]:
    """Only the DR-pinned report can attest the full scientific interface."""
    markers = re.findall(
        r"(?m)^<!--[ \t]+(ENTERPRISE_MATH_ACCEPTED_RESULT_SCOPE_BINDING_[^\s]+)[ \t]*\r?$", report)
    pattern = rf"(?ms)^<!-- {RESULT_SCOPE_BINDING_SCHEMA}[ \t]*\r?\n(.*?)\r?\n-->[ \t]*\r?$"
    blocks = re.findall(pattern, report)
    if markers != [RESULT_SCOPE_BINDING_SCHEMA] or len(blocks) != 1:
        raise DriverFollowupError("accepted-result continuation requires one unique scientific scope binding in the immutable Driver report; unbound old reports are unsupported")

    def unique_fields(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise DriverFollowupError("duplicate scientific scope binding field")
            value[key] = item
        return value

    try:
        binding = json.loads(blocks[0], object_pairs_hook=unique_fields)
    except (ValueError, TypeError) as exc:
        raise DriverFollowupError(f"invalid scientific scope binding: {exc}") from exc
    expected = {
        "schema": RESULT_SCOPE_BINDING_SCHEMA,
        "scientific_driver_id": review.get("driver_id"),
        "result_id": result.get("result_id"), "publication_id": result.get("publication_id"),
        "historical_source_commit": continuation["scope_evidence"]["historical_source_commit"],
        "interface_artifact": continuation["scope_evidence"]["interface_artifact"],
        "scope_quote_sha256": hashlib.sha256(continuation["accepted_result_scope"].encode("utf-8")).hexdigest(),
        "consumption": "FULL_DOCUMENT",
        "covered_fields": ["scope", "statement", "hypotheses", "unresolved"],
    }
    if not isinstance(binding, dict) or set(binding) != set(expected):
        raise DriverFollowupError("scientific scope binding requires the exact nine typed fields")
    for field, value in expected.items():
        if binding[field] != value:
            raise DriverFollowupError(f"immutable scientific scope binding mismatch: {field}")
    return binding


def _result_scope_evidence(continuation, review, result, root: Path) -> None:
    """Consume the Driver's complete immutable interface, without judging it."""
    evidence = continuation["scope_evidence"]
    fields = {"scientific_review_id", "historical_source_commit", "report_artifact", "interface_artifact", "selected_scope_pointer", "consumption"}
    if (not isinstance(evidence, dict) or set(evidence) != fields
            or evidence["selected_scope_pointer"] != "/scope"
            or evidence["consumption"] != "FULL_DOCUMENT"):
        raise DriverFollowupError("accepted-result scope requires exact full-document evidence and /scope reference")
    if not isinstance(evidence["historical_source_commit"], str) or not re.fullmatch(r"[0-9a-f]{40}", evidence["historical_source_commit"]):
        raise DriverFollowupError("accepted-result scope requires an explicit historical provenance locator")
    pin_fields = {"repository", "path", "git_blob_sha1", "sha256"}
    for name in ("report_artifact", "interface_artifact"):
        pin = evidence[name]
        if not isinstance(pin, dict) or set(pin) != pin_fields:
            raise DriverFollowupError("accepted-result scope requires complete immutable artifact pins")
        path = (root / pin["path"]).resolve()
        if (not path.is_relative_to(root.resolve()) or not path.is_file()
                or hashlib.sha256(path.read_bytes()).hexdigest() != pin["sha256"]):
            raise DriverFollowupError("accepted-result scope immutable/current artifact bytes drifted")
        if pin["path"] not in continuation["evidence_refs"]:
            raise DriverFollowupError("accepted-result scope artifacts must be explicit evidence_refs")
    report = evidence["report_artifact"]
    interface = evidence["interface_artifact"]
    if (report["path"] != review.get("review_path")
            or not result_impl._same_git_blob_identity(report["git_blob_sha1"], review.get("review_blob_sha1"))
            or "sha256:" + report["sha256"] != review.get("review_sha256")):
        raise DriverFollowupError("accepted-result scope report differs from the actual Driver review")
    document = _load(root / interface["path"])
    if (document.get("reviewer") != review.get("driver_id")
            or any(document.get(key) != result.get(key) for key in ("result_id", "publication_id"))):
        raise DriverFollowupError("accepted-result interface differs from the actual Driver/Result publication")
    for name in ("scope", "statement"):
        if not isinstance(document.get(name), str) or not document[name].strip():
            raise DriverFollowupError(f"accepted-result full interface requires {name}")
    for name in ("hypotheses", "unresolved"):
        values = document.get(name)
        if not isinstance(values, list) or not values or any(not isinstance(v, str) or not v.strip() for v in values):
            raise DriverFollowupError(f"accepted-result full interface requires nonempty {name}")
    _result_scope_snapshot(continuation, root)


def _result_scope_snapshot(continuation, root: Path, stored=None, *, require_current=False):
    """Verify current snapshot membership; historical publication is a locator."""
    from control_plane.research_continuation import artifact_pin, verify_source_snapshot, ContinuationError

    try:
        if (root / "EM_SOURCE_BLOBS.json").exists():
            source = _load(root / "EM_SOURCE_BLOBS.json").get("source_commit")
        else:
            source = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"],
                capture_output=True, text=True, check=True, timeout=10,
                env={**os.environ, "GIT_NO_LAZY_FETCH": "1"}).stdout.strip()
        verify_source_snapshot(root, source)
        snapshot = {"source_commit": source, "verification_basis": "CURRENT_SOURCE_MEMBERSHIP",
                    "historical_membership_reverified": False}
        for name in ("report_artifact", "interface_artifact"):
            content = continuation["scope_evidence"][name]
            actual = artifact_pin(root, content["path"], source)
            if {key: value for key, value in actual.items() if key != "source_commit"} != content:
                raise DriverFollowupError("accepted-result scope differs from current verified Source membership")
            snapshot[name] = actual
        if stored is not None:
            if (not isinstance(stored, dict) or set(stored) != set(snapshot)
                    or not isinstance(stored["source_commit"], str)
                    or not re.fullmatch(r"[0-9a-f]{40}", stored["source_commit"])
                    or stored["verification_basis"] != "CURRENT_SOURCE_MEMBERSHIP"
                    or stored["historical_membership_reverified"] is not False):
                raise DriverFollowupError("accepted-result scope requires the writer's actual Source snapshot pins")
            for name in ("report_artifact", "interface_artifact"):
                expected = {**continuation["scope_evidence"][name], "source_commit": stored["source_commit"]}
                if stored[name] != expected:
                    raise DriverFollowupError("accepted-result stored Source snapshot content pins drifted")
            if require_current and stored != snapshot:
                raise DriverFollowupError("accepted-result Source snapshot changed before write")
        return snapshot
    except (ContinuationError, OSError, ValueError, subprocess.SubprocessError) as exc:
        raise DriverFollowupError(f"accepted-result scope current Source evidence: {exc}") from exc


def _task_scope_continuation(
    review: dict[str, Any], result: dict[str, Any], *, terminal_scope: Any,
    continuation: Any, tasks: list[Any], gates: dict[str, dict[str, Any]],
    root: Path, current_publication_required: bool = False,
) -> dict[str, Any]:
    """Validate the completed-Task decision; grant no parent or claim authority."""
    if review.get("disposition") != "ACCEPTED":
        raise DriverFollowupError("TASK-scope closure requires ACCEPTED review authority")
    if result.get("terminal_verdict") == "AUDIT_COMPLETE":
        # Audit completion is a native Result verdict, not a PASS alias. Only
        # its literal satisfied target admits this Task-only continuation.
        if result.get("hard_target_disposition") != "SATISFIED":
            raise DriverFollowupError("AUDIT_COMPLETE TASK-scope closure requires literal hard_target_disposition SATISFIED; a Driver assessment cannot retype it")
    elif result.get("terminal_verdict") == "NEGATIVE_BOUNDARY":
        if str(result.get("hard_target_disposition", "")).strip().upper() in {
            "PARTIAL", "PARTIALLY_SATISFIED", "INCOMPLETE", "NOT_SATISFIED", "UNSATISFIED",
            "NEGATIVE_BOUNDARY", "NO_GO", "FAIL", "FAILED", "BLOCKED",
        }:
            raise DriverFollowupError("TASK-scope closure cannot retype an explicitly incomplete or negative target")
        # A negative scientific verdict is never retyped into PASS. Even a
        # literal SATISFIED target needs the Driver's explicit pinned branch.
        try:
            _driver_task_completion_assessment(review, result, root)
        except DriverFollowupError as exc:
            raise DriverFollowupError(
                "TASK-scope closure requires a PASS/SUCCESS Result or a valid "
                "NEGATIVE_BOUNDARY assessment: " + str(exc)
            ) from exc
    elif result.get("terminal_verdict") not in {"PASS", "SUCCESS"}:
        raise DriverFollowupError("TASK-scope closure requires a PASS/SUCCESS Result or AUDIT_COMPLETE with literal SATISFIED")
    if (result.get("terminal_verdict") != "NEGATIVE_BOUNDARY"
            and result.get("hard_target_disposition") != "SATISFIED"):
        if str(result.get("hard_target_disposition", "")).strip().upper() in {
            "PARTIAL", "PARTIALLY_SATISFIED", "INCOMPLETE", "NOT_SATISFIED", "UNSATISFIED",
            "NEGATIVE_BOUNDARY", "NO_GO", "FAIL", "FAILED", "BLOCKED",
        }:
            raise DriverFollowupError("TASK-scope closure requires hard_target_disposition SATISFIED; an explicit incomplete or negative target cannot be retyped")
        _driver_task_completion_assessment(review, result, root)
    if terminal_scope != "TASK":
        raise DriverFollowupError("completed-Task follow-up requires terminal_scope TASK")
    if current_publication_required:
        current = research_task_records.current_records(root).get(str(result.get("task_id")))
        if current is None or current.get("publication_id") != result.get("publication_id"):
            raise DriverFollowupError("TASK-scope closure requires the current operational Task publication")
    if tasks:
        raise DriverFollowupError("TASK-scope portfolio continuation cannot publish new tasks")
    fields = {
        "source_result_id", "parent_objective_id", "action", "dispatcher",
        "next_action", "remaining_parent_scope", "evidence_refs",
    }
    if not isinstance(continuation, dict) or set(continuation) != fields:
        raise DriverFollowupError("portfolio_continuation requires the exact typed continuation fields")
    if continuation["source_result_id"] != result.get("result_id"):
        raise DriverFollowupError("portfolio continuation Result mismatch")
    parent = _source_parent_objective(review, result, root)
    if continuation["parent_objective_id"] != parent:
        raise DriverFollowupError("portfolio continuation parent Objective mismatch")
    if continuation["action"] != "REEVALUATE_CANONICAL_PORTFOLIO":
        raise DriverFollowupError("portfolio continuation must reevaluate the canonical portfolio")
    if continuation["dispatcher"] != "research_control_dispatch.py":
        raise DriverFollowupError("portfolio continuation must use research_control_dispatch.py")
    if not isinstance(continuation["next_action"], str) or not continuation["next_action"].strip():
        raise DriverFollowupError("portfolio continuation requires a concrete next_action")
    for field in ("remaining_parent_scope", "evidence_refs"):
        values = continuation[field]
        if (not isinstance(values, list) or not values
                or any(not isinstance(item, str) or not item.strip() for item in values)
                or len(values) != len(set(values))):
            raise DriverFollowupError(f"portfolio continuation {field} requires nonempty unique strings")
    return dict(continuation)


def _result_record_pin(
    review: dict[str, Any], result: dict[str, Any], root: Path,
) -> tuple[str, str]:
    relative = result.get("_record_path")
    if not isinstance(relative, str) or not relative:
        raise DriverFollowupError("TASK-scope closure requires a persisted current Result")
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise DriverFollowupError("TASK-scope Result path is not a repository-local file")
    relative = path.relative_to(root.resolve()).as_posix()
    digest = "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()
    if review.get("review_authority_kind") == "REVIEW_SYNTHESIS":
        ids = review.get("source_review_ids")
        if not isinstance(ids, list) or not ids or len(ids) != len(set(ids)):
            raise DriverFollowupError("TASK-scope synthesis requires its exact source review set")
        sources = [item for item in result_impl.iter_reviews(root) if item.get("review_id") in ids]
        if {item.get("review_id") for item in sources} != set(ids) or len(sources) != len(ids):
            raise DriverFollowupError("TASK-scope source reviews are unavailable or duplicated")
    else:
        sources = [review]
    for source in sources:
        if (source.get("result_id") != result.get("result_id")
                or source.get("result_record_path") != relative
                or source.get("result_record_sha256") != digest):
            raise DriverFollowupError("TASK-scope review does not pin current Result bytes")
    return relative, digest


def _task_scope_synthesis_sources(
    review: dict[str, Any], result: dict[str, Any], root: Path,
) -> list[dict[str, Any]]:
    """Use the current canonical exact set, never quarantined physical history."""
    from tools import research_result_records as canonical
    import research_review_evidence as evidence

    _synthesis_record_pin(review, root)
    state = evidence.state(str(result["result_id"]), root)
    synthesis = review["review_synthesis"]
    if (state.get("review_state") != "REVIEW_SYNTHESIS_TERMINAL"
            or state.get("synthesis") != synthesis
            or synthesis.get("operational_disposition") != "ACCEPTED"
            or review.get("disposition") != "ACCEPTED"
            or any(review.get(key) != result.get(key)
                   for key in ("result_id", "task_id", "publication_id"))):
        raise DriverFollowupError("TASK-scope assessment requires current exact accepted synthesis")
    ids = review.get("source_review_ids")
    if (not isinstance(ids, list) or len(ids) < 2
            or any(not isinstance(item, str) or not item for item in ids)
            or len(ids) != len(set(ids))):
        raise DriverFollowupError("TASK-scope synthesis source set is invalid")
    sources = [row for row in canonical.iter_reviews(root)
               if row.get("result_id") == result["result_id"]]
    if (len(sources) != len(ids)
            or {row.get("review_id") for row in sources} != set(ids)):
        raise DriverFollowupError("TASK-scope synthesis differs from canonical current review set")
    for row in sources:
        _source_review_record_pin(row, row["review_id"], result["result_id"], root)
        # An invalid immutable DR/report is not an ineligible assessment to skip.
        # All sources must retain their actual Result and report byte bindings.
        _driver_task_assessment_report(row, result, root)
    return sources


def _driver_task_completion_assessment(
    review: dict[str, Any], result: dict[str, Any], root: Path,
) -> dict[str, Any]:
    """Select one valid assessment by the synthesis author, never by timestamp."""
    if review.get("review_authority_kind") != "REVIEW_SYNTHESIS":
        return _immutable_driver_task_completion_assessment(review, result, root)
    sources = _task_scope_synthesis_sources(review, result, root)
    candidates = []
    for source in sources:
        if (source.get("driver_id") != review["review_synthesis"].get("synthesized_by")
                or source.get("disposition") != "ACCEPTED"):
            continue
        bound_report = _driver_task_assessment_report(source, result, root)
        try:
            candidates.append(_parse_driver_task_completion_assessment(source, *bound_report, root))
        except DriverFollowupError:
            # Preserve old genuine reports, including an erroneous typed block.
            # Such a block grants nothing; source/report integrity was checked
            # above. A corrected report must be separately reviewed and pinned.
            continue
    if len(candidates) != 1:
        raise DriverFollowupError(
            "TASK-scope synthesis requires exactly one valid assessment by synthesized_by; "
            f"found {len(candidates)}"
        )
    return candidates[0]


def _driver_task_assessment_report(
    review: dict[str, Any], result: dict[str, Any], root: Path,
) -> tuple[dict[str, Any], str, str]:
    """Validate a genuine immutable DR/candidate and return its pinned report."""
    if (review.get("record_schema") != result_impl.REVIEW_SCHEMA
            or review.get("review_authority_kind") not in {None, "IMMUTABLE_REVIEW"}):
        raise DriverFollowupError(
            "TASK-scope closure requires hard_target_disposition SATISFIED or an explicit "
            "assessment bound to an immutable Driver review")
    if any(review.get(key) != result.get(key) for key in ("result_id", "task_id", "publication_id")):
        raise DriverFollowupError("Task completion assessment review/Result publication mismatch")
    result_path, result_digest = _result_record_pin(review, result, root)
    raw_result = _load(root / result_path)
    for field in ("result_id", "task_id", "publication_id", "terminal_verdict", "hard_target_disposition"):
        if raw_result.get(field) != result.get(field):
            raise DriverFollowupError(f"Task completion assessment differs from raw Result: {field}")

    relative = review.get("review_path")
    if not isinstance(relative, str) or not relative:
        raise DriverFollowupError("Task completion assessment requires the pinned review report")
    candidate = Path(relative)
    report_path = (root / candidate).resolve()
    if (candidate.is_absolute() or ".." in candidate.parts
            or not report_path.is_relative_to(root.resolve()) or not report_path.is_file()):
        raise DriverFollowupError("Task completion assessment report must be repository-local")
    report_bytes = report_path.read_bytes()
    report_blob = result_impl._blob(report_path)
    if (not result_impl._same_git_blob_identity(report_blob, review.get("review_blob_sha1"))
            or "sha256:" + hashlib.sha256(report_bytes).hexdigest() != review.get("review_sha256")):
        raise DriverFollowupError("Task completion assessment review report bytes drifted")
    expected_review = result_impl.review_id(
        str(result["result_id"]), str(review.get("driver_id")),
        str(review.get("review_blob_sha1")), str(review.get("disposition")),
    )
    if review.get("review_id") != expected_review:
        raise DriverFollowupError("Task completion assessment review identity differs from its report")

    return raw_result, result_digest, report_bytes.decode("utf-8")


def _negative_task_alternative(
    assessment: dict[str, Any], result: dict[str, Any], root: Path,
) -> None:
    """Pin a Driver-declared Taskbook alternative; do not infer its semantics."""
    proof = assessment.get("negative_return_evidence")
    fields = {"schema", "taskbook_path", "taskbook_blob_sha1", "taskbook_sha256",
              "negative_return_clause", "completion_basis", "parent_completion_granted"}
    if not isinstance(proof, dict) or set(proof) != fields:
        raise DriverFollowupError("negative Task completion requires exact negative_return_evidence fields")
    if (proof["schema"] != NEGATIVE_TASK_ALTERNATIVE_SCHEMA
            or proof["completion_basis"] != "DECLARED_TASKBOOK_NEGATIVE_ALTERNATIVE"
            or proof["parent_completion_granted"] is not False):
        raise DriverFollowupError("negative Task alternative cannot grant parent completion or other scope")
    relative = proof["taskbook_path"]
    if not isinstance(relative, str) or not relative or relative != result.get("taskbook_path"):
        raise DriverFollowupError("negative Task alternative taskbook differs from the raw Result")
    path = (root / relative).resolve()
    if (Path(relative).is_absolute() or ".." in Path(relative).parts
            or not path.is_relative_to(root.resolve()) or not path.is_file()):
        raise DriverFollowupError("negative Task alternative taskbook must be repository-local")
    content = path.read_bytes()
    blob = result_impl._blob(path)
    if (not result_impl._same_git_blob_identity(blob, result.get("taskbook_blob_sha1"))
            or proof["taskbook_blob_sha1"] != blob
            or proof["taskbook_sha256"] != "sha256:" + hashlib.sha256(content).hexdigest()):
        raise DriverFollowupError("negative Task alternative taskbook byte binding mismatch")
    publications = [row for row in research_task_records.iter_records(root)
                    if row.get("task_id") == result.get("task_id")
                    and row.get("publication_id") == result.get("publication_id")]
    if (len(publications) != 1 or publications[0].get("taskbook_path") != relative
            or not result_impl._same_git_blob_identity(
                publications[0].get("taskbook_blob_sha1"), blob)):
        raise DriverFollowupError("negative Task alternative requires the exact published Taskbook")
    clause = proof["negative_return_clause"]
    if (not isinstance(clause, str) or not clause.strip()
            or content.decode("utf-8").count(clause) != 1):
        raise DriverFollowupError("negative Task alternative requires an exact unique Taskbook clause")


def _immutable_driver_task_completion_assessment(
    review: dict[str, Any], result: dict[str, Any], root: Path,
) -> dict[str, Any]:
    bound_report = _driver_task_assessment_report(review, result, root)
    return _parse_driver_task_completion_assessment(review, *bound_report, root)


def _parse_driver_task_completion_assessment(
    review: dict[str, Any], raw_result: dict[str, Any], result_digest: str,
    report_text: str, root: Path,
) -> dict[str, Any]:
    """Parse already verified report bytes; binding failures are never skipped."""
    if review.get("disposition") != "ACCEPTED":
        raise DriverFollowupError("Task completion assessment requires ACCEPTED Driver review")
    pattern = rf"(?ms)^<!-- {TASK_COMPLETION_ASSESSMENT_SCHEMA}\s*\n(.*?)\n-->\s*$"
    blocks = re.findall(pattern, report_text)
    if len(blocks) != 1:
        raise DriverFollowupError(
            "TASK-scope closure requires hard_target_disposition SATISFIED or exactly one "
            "pinned Driver Task completion assessment")

    def unique_fields(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise DriverFollowupError("duplicate Driver Task completion assessment field")
            value[key] = item
        return value

    try:
        assessment = json.loads(blocks[0], object_pairs_hook=unique_fields)
    except (ValueError, TypeError) as exc:
        raise DriverFollowupError(f"invalid Driver Task completion assessment: {exc}") from exc
    expected = {
        "schema": TASK_COMPLETION_ASSESSMENT_SCHEMA,
        "driver_id": review.get("driver_id"),
        "task_id": raw_result["task_id"], "publication_id": raw_result["publication_id"],
        "result_id": raw_result["result_id"], "result_record_sha256": result_digest,
        "original_hard_target_disposition": raw_result["hard_target_disposition"],
        "disposition": "SATISFIED", "terminal_scope": "TASK",
    }
    fields = set(expected) | {"assessment"}
    if raw_result.get("terminal_verdict") == "NEGATIVE_BOUNDARY":
        fields.add("negative_return_evidence")
    if not isinstance(assessment, dict) or set(assessment) != fields:
        raise DriverFollowupError("Driver Task completion assessment requires exact typed fields")
    for field, value in expected.items():
        if assessment.get(field) != value:
            raise DriverFollowupError(f"Driver Task completion assessment binding mismatch: {field}")
    if not isinstance(assessment["assessment"], str) or not assessment["assessment"].strip():
        raise DriverFollowupError("Driver Task completion assessment requires an explicit bounded judgment")
    if raw_result.get("terminal_verdict") == "NEGATIVE_BOUNDARY":
        _negative_task_alternative(assessment, raw_result, root)
    return assessment


def _parent_status_at_materialization(parent: str, root: Path) -> str:
    head = _objective_head(parent, root)
    if head is None:
        return "ABSENT_NOT_CLOSED"
    status = head.get("objective_status")
    if status not in {"OPEN", "PARKED"}:
        raise DriverFollowupError("TASK-scope portfolio continuation requires an open/unclosed parent; use canonical parent closure for CLOSED")
    return str(status)


def _gate_map(value: Any) -> dict[str, dict[str, Any]]:
    # Optional research planning annotations, not six admission prerequisites.
    # Missing assessments remain explicitly unreviewed, never satisfied.
    if value is None:
        value = []
    if not isinstance(value, list):
        raise DriverFollowupError("gate_decisions must be a list when supplied")
    out: dict[str, dict[str, Any]] = {
        gate: {"gate": gate, "decision": "NOT_REVIEWED", "reason": "Not reviewed.", "evidence_refs": []}
        for gate in GATES
    }
    seen: set[str] = set()
    for row in value:
        if not isinstance(row, dict):
            raise DriverFollowupError("gate_decisions rows must be objects")
        gate = row.get("gate")
        if gate not in GATES:
            raise DriverFollowupError(f"unknown follow-up gate: {gate}")
        if gate in seen:
            raise DriverFollowupError(f"duplicate follow-up gate: {gate}")
        seen.add(gate)
        decision = row.get("decision")
        if decision not in GATE_DECISIONS:
            raise DriverFollowupError(f"{gate}: invalid gate decision")
        reason = row.get("reason", "Not reviewed." if decision == "NOT_REVIEWED" else "No rationale recorded.")
        if not isinstance(reason, str):
            raise DriverFollowupError(f"{gate}: reason must be a string")
        evidence = row.get("evidence_refs", [])
        if (
            not isinstance(evidence, list)
            or any(not isinstance(item, str) or not item.strip() for item in evidence)
            or len(evidence) != len(set(evidence))
        ):
            raise DriverFollowupError(f"{gate}: evidence_refs must be a unique string list")
        if decision in {"SATISFIED_BY_REVIEWED_RESULT", "SATISFIED_BY_EXISTING_CONTROL_ASSET"} and not evidence:
            raise DriverFollowupError(
                f"{gate}: {decision} requires evidence_refs"
            )
        out[gate] = {
            "gate": gate,
            "decision": decision,
            "reason": reason.strip(),
            "evidence_refs": evidence,
        }
    return out


def _forced_gate_rules(
    review: dict[str, Any], result: dict[str, Any], gates: dict[str, dict[str, Any]]
) -> None:
    """Compatibility hook: planning annotations grant no authority or truth.

    Research, storage and continuation do not require a fixed checklist. Lean
    is deferred by user direction; a real proof or recomputation is assessed
    for the particular proposition, independently of these optional labels.
    """
    return None


def _task_rows(value: Any) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        raise DriverFollowupError("task_publications must be a list")
    out: list[dict[str, Any]] = []
    seen: set[str] = set()
    for row in value:
        if not isinstance(row, dict):
            raise DriverFollowupError("task_publications rows must be objects")
        pid = _safe(row.get("publication_id"), "task publication_id")
        if pid in seen:
            raise DriverFollowupError(f"duplicate task publication in follow-up packet: {pid}")
        seen.add(pid)
        role = row.get("task_role", "REFERENCE")
        if not isinstance(role, str) or not role.strip():
            raise DriverFollowupError(f"{pid}: task_role must be nonblank descriptive text")
        task_id = _safe(row.get("task_id"), "task_id")
        out.append({"task_id": task_id, "publication_id": pid, "task_role": role})
    return out


def _synthesis_record_pin(review: dict[str, Any], root: Path) -> dict[str, str]:
    synthesis = review.get("review_synthesis")
    rid = _safe(review.get("result_id"), "synthesis result_id")
    sid = _safe(review.get("review_id"), "synthesis_id")
    relative = f"research_review_syntheses/{rid}/{sid}.json"
    path = root / relative
    if not isinstance(synthesis, dict) or not path.is_file():
        raise DriverFollowupError("existing asset binding requires the raw exact-set synthesis")
    raw = _load(path)
    if (raw.get("schema") != "ENTERPRISE_MATH_REVIEW_SYNTHESIS_V1"
            or raw.get("synthesis_id") != sid or raw.get("result_id") != rid
            or raw.get("synthesized_by") != review.get("driver_id")
            or len(raw.get("review_ids", [])) < 2
            or sorted(raw.get("review_ids", [])) != sorted(review.get("source_review_ids", []))
            or raw != {key: value for key, value in synthesis.items() if not key.startswith("_")}):
        raise DriverFollowupError("existing asset raw synthesis differs from its exact operational authority")
    return {"synthesis_id": sid, "record_path": relative,
            "record_sha256": "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()}


def _selected_destination(row: dict[str, str], continuation: Any) -> str:
    """Require an explicit current Driver judgment tied to both endpoints."""
    reference = f"{row['task_id']}/{row['publication_id']}"
    selected_id = row["publication_id"]
    if continuation is not None:
        if not isinstance(continuation, dict) or set(continuation) != {"publication_id", "rationale", "evidence_refs"}:
            raise DriverFollowupError("current destination continuation requires publication_id, rationale and evidence_refs")
        selected_id = _safe(continuation.get("publication_id"), "continued destination publication_id")
        if selected_id == row["publication_id"]:
            raise DriverFollowupError("destination continuation must identify a later publication")
        if not isinstance(continuation.get("rationale"), str) or not continuation["rationale"].strip():
            raise DriverFollowupError("destination continuation requires the current Driver's routing rationale")
        evidence = continuation.get("evidence_refs")
        if (not isinstance(evidence, list) or not evidence
                or any(not isinstance(ref, str) or not ref.strip() for ref in evidence)
                or len(evidence) != len(set(evidence))
                or reference not in evidence
                or f"{row['task_id']}/{selected_id}" not in evidence):
            raise DriverFollowupError("destination continuation must cite both exact source and current publication references")
    return selected_id


def _existing_asset_pins(
    review: dict[str, Any], rows: list[dict[str, Any]],
    gates: dict[str, dict[str, Any]], parent: str, root: Path, *,
    bound_at: str, continuation: Any = None,
    current_publication_required: bool = False,
) -> list[dict[str, str]]:
    """Bind an exact integration route, optionally continued by the live Driver.

    Continuation is an explicit routing judgment, never a replacement synthesis
    or permission to use a quarantined publication. Preserve every source pin.
    """
    if (review.get("review_authority_kind") != "REVIEW_SYNTHESIS"
            or review.get("disposition") != "ACCEPTED"
            or review.get("destination_class") != "FOLLOWUP_TASK"):
        raise DriverFollowupError("existing asset binding requires ACCEPTED/FOLLOWUP_TASK review synthesis")
    if len(rows) != 1 or rows[0]["task_role"] != "INTEGRATION_OR_TOOL_HARVEST":
        raise DriverFollowupError("existing asset binding requires one integration task publication")
    row = rows[0]
    reference = f"{row['task_id']}/{row['publication_id']}"
    if review.get("destination_ref_or_none") != reference:
        raise DriverFollowupError("existing asset differs from the exact synthesis destination")
    publications = publication_map(root)
    original = publications.get(row["publication_id"])
    if original is None or original.get("task_lineage") != "INTEGRATION":
        raise DriverFollowupError("existing synthesis destination must be an integration publication")
    selected_id = _selected_destination(row, continuation)
    if current_publication_required:
        current = research_task_records.current_records(root).get(row["task_id"])
        if current is None or current.get("publication_id") != selected_id:
            raise DriverFollowupError(
                "existing asset requires the current operational publication; the authorized Driver must "
                "explicitly continue the exact route to a valid current publication, or repair its publication first"
            )
    # Resolve only the explicitly selected publication; never advance it from a
    # timestamp or automatically replace the synthesis destination.
    pins = []
    seen = set()
    pid = selected_id
    while True:
        if pid in seen:
            raise DriverFollowupError("existing asset publication succession contains a cycle")
        seen.add(pid)
        publication = publications.get(pid)
        if (publication is None or publication.get("task_id") != row["task_id"]
                or publication.get("parent_objective_id") != parent
                or publication.get("publisher_role") != "RESEARCH_DRIVER"
                or publication.get("task_lineage") not in {"INTEGRATION", "MAINTENANCE"}):
            raise DriverFollowupError("existing asset requires a Driver-published integration/maintenance chain in the same parent")
        if _parse_time(publication.get("published_at"), "published_at") > _parse_time(bound_at, "bound_at"):
            raise DriverFollowupError("existing asset publication postdates its binding")
        relative = research_task_records.record_path(root, row["task_id"], pid).relative_to(root).as_posix()
        path = root / relative
        if not path.is_file():
            raise DriverFollowupError("existing asset raw publication is unavailable")
        raw = _load(path)
        for key in ("task_id", "publication_id", "publisher_role", "publisher_id", "published_at",
                    "parent_objective_id", "task_lineage", "taskbook_path", "taskbook_blob_sha1",
                    "supersedes_publication_id", "publication_generation"):
            if raw.get(key) != publication.get(key):
                raise DriverFollowupError("existing asset raw publication differs from its validated view")
        taskbook_relative = publication.get("taskbook_path")
        taskbook = (root / str(taskbook_relative)).resolve()
        if not taskbook.is_relative_to((root / "research_tasks").resolve()) or not taskbook.is_file():
            raise DriverFollowupError("existing asset taskbook is unavailable")
        blob = research_task_records.taskbook_blob(taskbook)
        if blob != publication.get("taskbook_blob_sha1"):
            raise DriverFollowupError("existing asset taskbook blob drift")
        pins.append({"task_id": row["task_id"], "publication_id": pid,
                     "record_path": relative,
                     "record_sha256": "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest(),
                     "taskbook_path": taskbook_relative, "taskbook_blob_sha1": blob})
        if pid == row["publication_id"]:
            break
        pid = publication.get("supersedes_publication_id")
        if not isinstance(pid, str) or not pid:
            raise DriverFollowupError("current destination is not a successor of the exact synthesis destination")
    return list(reversed(pins))


def _review_destination_scope(
    path: Path, record: dict[str, Any], *, successor: bool,
) -> tuple[dict[str, Any], str]:
    """Compare the assignment text as well as its catalog fields.

    Preserve the accepted publication ID. The historical writer could use
    a different identity recipe. Every newly selected hop must bind the
    actual book and publisher under the current V2 formula.
    """
    try:
        meta, body = research_taskbook.split_taskbook(path.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        raise DriverFollowupError("invalid existing destination taskbook") from exc
    if (not isinstance(meta, dict) or not body.strip()
            or any(meta.get(k) != record.get(k) for k in (
                "task_id", "parent_objective_id", "kind", "owner", "frontier", "next_action",
                "task_lineage", "parent_task_id", "migration_source", "parent_objective_generation_id"))
            or any(meta[k] != record[k] for k in meta.keys() & record.keys())):
        raise DriverFollowupError("existing Task record and taskbook scope disagree")
    if successor and record["publication_id"] != research_task_records.publication_id(
            record["task_id"], record["taskbook_blob_sha1"], record["publisher_id"],
            record["parent_objective_id"]):
        raise DriverFollowupError("successor identity does not bind its taskbook and publisher")
    documentary = {"parent_objective_generation_id", "migration_source", "required_source_reads", "policy_review"}
    return {k: v for k, v in meta.items() if k not in documentary}, body


def _existing_published_task_pins(
    review: dict[str, Any], rows: list[dict[str, Any]],
    gates: dict[str, dict[str, Any]], parent: str, root: Path, *,
    bound_at: str, continuation: Any = None, current_publication_required: bool = False,
) -> list[dict[str, str]]:
    """Reference the single-review destination without publishing another Task.

    This is distinct from exact-set synthesis integration. The existing Task's
    lineage, publisher, current owner and completion state are never rewritten.
    """
    # Original immutable review records predating the typed authority-kind field
    # carry the same canonical REVIEW_SCHEMA but have no review_authority_kind.
    # Retain their exact evidence while never accepting a synthesis in this route.
    if (review.get("record_schema") != result_impl.REVIEW_SCHEMA
            or review.get("review_authority_kind") not in {None, "IMMUTABLE_REVIEW"}
            or review.get("disposition") != "ACCEPTED"
            or review.get("destination_class") != "FOLLOWUP_TASK"):
        raise DriverFollowupError("existing published Task requires one operational ACCEPTED/FOLLOWUP_TASK review")
    if len(rows) != 1:
        raise DriverFollowupError("existing published Task requires one exact destination reference")
    row = rows[0]
    reference = f"{row['task_id']}/{row['publication_id']}"
    if review.get("destination_ref_or_none") != reference:
        raise DriverFollowupError("existing Task differs from the exact accepted review destination")
    publications = publication_map(root)
    selected = _selected_destination(row, continuation)
    original = publications.get(row["publication_id"])
    if original is None:
        raise DriverFollowupError("existing destination publication is unavailable")
    if current_publication_required:
        heads = research_task_records.current_records(root)
        current = heads.get(row["task_id"])
        if current is None or current.get("publication_id") != selected:
            raise DriverFollowupError("existing destination is not the operational Task publication")
        if continuation is not None:
            source = heads.get(review.get("task_id"))
            if not source or source.get("publication_id") != review.get("publication_id"):
                raise DriverFollowupError("destination succession requires the current reviewed source Task")

    # Keep the accepted reference in the row. Only the separately chosen
    # destination can be newer. Reconstruct pins on every read, including
    # intermediate publications, without silently chasing a later head.
    pins = []
    seen = set()
    pid = selected
    child = None
    selected_scope = None
    upper_time = _parse_time(bound_at, "bound_at")
    while True:
        if pid in seen:
            raise DriverFollowupError("existing Task publication succession contains a cycle")
        seen.add(pid)
        publication = publications.get(pid)
        if (publication is None or publication.get("task_id") != row["task_id"]
                or publication.get("publication_id") != pid
                or publication.get("parent_objective_id") != parent
                or publication.get("publisher_role") != "RESEARCH_DRIVER"):
            raise DriverFollowupError("existing destination must be the exact Driver-published Task in the reviewed parent")
        stamp = _parse_time(publication.get("published_at"), "published_at")
        if stamp > upper_time:
            raise DriverFollowupError("existing Task publication postdates its binding or successor")
        upper_time = stamp
        relative = research_task_records.record_path(root, row["task_id"], pid).relative_to(root).as_posix()
        path = (root / relative).resolve()
        if not path.is_relative_to((root / "research_task_records").resolve()) or not path.is_file():
            raise DriverFollowupError("existing Task raw publication is unavailable")
        data = path.read_bytes()
        raw = json.loads(data)
        if not isinstance(raw, dict):
            raise DriverFollowupError("existing Task raw publication must be an object")
        for field in ("task_id", "publication_id", "parent_objective_id", "publisher_role", "publisher_id",
                      "published_at", "task_lineage", "taskbook_path", "taskbook_blob_sha1"):
            if raw.get(field) != publication.get(field):
                raise DriverFollowupError("existing Task raw publication differs from its validated view")
        if continuation is not None:
            # An authority rebind can add scientific provenance, not silently
            # repurpose the reviewed task or transfer ownership.
            stable = ("kind", "task_lineage", "parent_task_id", "owner", "frontier",
                      "next_action", "research_value", "terminal_scope")
            if (raw.get("record_schema") != research_task_records.RECORD_SCHEMA
                    or raw.get("record_state") != "ACTIVE"
                    or raw.get("working_truth_granted") is not False
                    or raw.get("canonical_promotion_granted") is not False
                    or not all(isinstance(raw.get(k), str) and raw[k].strip()
                               for k in ("publisher_id", "kind", "owner", "task_lineage", "frontier", "next_action"))
                    or any(raw.get(k) != original.get(k) for k in stable)
                    or raw != {k: v for k, v in publication.items() if not k.startswith("_")}):
                raise DriverFollowupError("existing Task succession changes scope, owner or validated publication")
            generation = raw.get("publication_generation")
            if (type(generation) is not int or generation < 1
                    or (child is not None and generation + 1 != child["publication_generation"])):
                raise DriverFollowupError("existing Task succession requires adjacent publication generations")
            migration = raw.get("migration_source")
            if pid != row["publication_id"] and migration is not None:
                if (not isinstance(migration, dict)
                        or migration.get("source_task_id") != row["task_id"]
                        or migration.get("source_publication_id") != raw.get("supersedes_publication_id")):
                    raise DriverFollowupError("documentary migration disagrees with the publication chain")
            child = raw
        taskbook_relative = publication.get("taskbook_path")
        taskbook = (root / str(taskbook_relative)).resolve()
        if not taskbook.is_relative_to((root / "research_tasks").resolve()) or not taskbook.is_file():
            raise DriverFollowupError("existing Task taskbook is unavailable")
        blob = research_task_records.taskbook_blob(taskbook)
        if blob != publication.get("taskbook_blob_sha1"):
            raise DriverFollowupError("existing Task taskbook blob drift")
        if continuation is not None:
            scope = _review_destination_scope(taskbook, raw, successor=pid != row["publication_id"])
            if selected_scope is not None and scope != selected_scope:
                raise DriverFollowupError("existing Task succession changes taskbook scope or body")
            selected_scope = scope
        pins.append({"task_id": row["task_id"], "publication_id": pid,
                     "record_path": relative, "record_sha256": "sha256:" + hashlib.sha256(data).hexdigest(),
                     "taskbook_path": taskbook_relative, "taskbook_blob_sha1": blob})
        if pid == row["publication_id"]:
            return list(reversed(pins))
        pid = _safe(raw.get("supersedes_publication_id"), "predecessor publication_id")


def _source_review_record_pin(
    row: dict[str, Any] | None, review_id: str, result_id: str, root: Path,
) -> dict[str, str]:
    # The canonical reader supplies _review_path; never prefer Result metadata.
    relative = (row.get("_review_path") if "_review_path" in row
                else row.get("_record_path")) if row else None
    if not isinstance(relative, str) or not relative:
        raise DriverFollowupError("materialization source review lacks a raw record path")
    path = (root / relative).resolve()
    if not path.is_relative_to((root / "research_result_reviews").resolve()) or not path.is_file():
        raise DriverFollowupError("materialization source review path is unavailable")
    raw_bytes = path.read_bytes()
    raw_review = json.loads(raw_bytes)
    # A canonical compatibility view can normalize review_sha256. Identity and
    # raw bytes are pinned here; authority semantics are bound independently.
    if (not isinstance(raw_review, dict) or raw_review.get("review_id") != review_id
            or raw_review.get("result_id") != result_id
            or raw_review.get("review_id") != row.get("review_id")
            or raw_review.get("result_id") != row.get("result_id")):
        raise DriverFollowupError("materialization raw review identity/content mismatch")
    return {"review_id": review_id, "record_path": relative,
            "record_sha256": "sha256:" + hashlib.sha256(raw_bytes).hexdigest()}


def _materialization_binding(
    review_id: str, publishing_driver_id: str | None,
    publisher_session_id: str | None, created_at: str, root: Path, *,
    require_current: bool = False,
) -> dict[str, Any] | None:
    """Bind a new publisher without rewriting the source review's actor.

    The native caller authenticates the live session. Source independently
    requires that exact session in its validated DA envelope and pins the
    operational review set and raw evidence. Historical packet audits evaluate
    DA at creation; write boundaries additionally require it to remain active.
    """
    if publishing_driver_id is None and publisher_session_id is None:
        return None
    if not all(isinstance(value, str) and value.strip()
               for value in (publishing_driver_id, publisher_session_id)):
        raise DriverFollowupError("materialization publisher requires both Driver and session")
    import research_driver_authority as authority
    import research_driver_followup_guard as guard

    driver = publishing_driver_id.strip().upper()
    session = publisher_session_id.strip()
    active = authority.require_active_driver(driver, created_at, root)
    if active is None:
        raise DriverFollowupError("materialization requires enabled source-backed Driver authority")
    if require_current:
        current = authority.require_active_driver(driver, _now(), root)
        if current is None or current.get("authority_record_id") != active.get("authority_record_id"):
            raise DriverFollowupError("materialization Driver authority changed before write")
    payload = json.loads(active["source_body"])
    if payload.get("session_id") != session:
        raise DriverFollowupError("materialization publisher session differs from the authenticated DA session")
    authority_relative = active.get("_record_path")
    if not isinstance(authority_relative, str) or not authority_relative:
        raise DriverFollowupError("materialization DA lacks its raw source record path")
    authority_path = (root / authority_relative).resolve()
    if not authority_path.is_relative_to(root.resolve()) or not authority_path.is_file():
        raise DriverFollowupError("materialization DA source record is unavailable")
    review = guard.authority_map(root).get(review_id)
    if review is None:
        raise DriverFollowupError("materialization requires the current exact review authority")
    result = result_map(root).get(str(review.get("result_id")))
    if result is None:
        raise DriverFollowupError("materialization Result is unavailable")
    result_path, result_digest = _result_record_pin(review, result, root)
    ids = review.get("source_review_ids") or [review_id]
    if not isinstance(ids, list) or not ids or len(ids) != len(set(ids)):
        raise DriverFollowupError("materialization requires an exact unique source review set")
    raw_reviews = guard._immutable_review_map(root)
    pins = []
    for rid in sorted(ids):
        pins.append(_source_review_record_pin(raw_reviews.get(rid), rid, result["result_id"], root))
    semantic = {key: value for key, value in review.items() if not key.startswith("_")}
    return {
        "schema": "ENTERPRISE_MATH_FOLLOWUP_PUBLISHER_BINDING_V1",
        "driver_id": driver, "session_id": session,
        "authority_record_id": active["authority_record_id"],
        "authority_source_comment_id": active["source_comment_id"],
        "authority_source_body_sha256": active["source_body_sha256"],
        "authority_record_path": authority_relative,
        "authority_record_sha256": "sha256:" + hashlib.sha256(authority_path.read_bytes()).hexdigest(),
        "source_review_driver_id": review["driver_id"],
        "source_review_authority_id": review_id,
        "source_review_authority_sha256": "sha256:" + hashlib.sha256(
            json.dumps(semantic, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        ).hexdigest(),
        "source_review_records": pins,
        "source_result_record_path": result_path,
        "source_result_record_sha256": result_digest,
    }


def build_packet(
    *,
    review_id: str,
    decision: str,
    gate_decisions: list[dict[str, Any]],
    task_publications: list[dict[str, Any]],
    driver_id: str,
    created_at: str,
    root: Path = ROOT,
    terminal_scope: str | None = None,
    portfolio_continuation: dict[str, Any] | None = None,
    publishing_driver_id: str | None = None,
    publisher_session_id: str | None = None,
    current_destination_continuation: dict[str, Any] | None = None,
    prospective_result_authority_binding: dict[str, Any] | None = None,
    result_continuation: dict[str, Any] | None = None,
    supersedes_followup_packet_id: str | None = None,
) -> dict[str, Any]:
    reviews = review_map(root)
    results = result_map(root)
    review = reviews.get(review_id)
    if review is None:
        raise DriverFollowupError(f"unknown review_id: {review_id}")
    if not review_requires_followup(review):
        raise DriverFollowupError("historical pre-cutover review does not require a follow-up packet")
    result = results.get(str(review.get("result_id")))
    if result is None:
        raise DriverFollowupError("review references unknown result")
    if driver_id.strip().upper() != str(review.get("driver_id", "")).strip().upper():
        raise DriverFollowupError("follow-up driver_id must equal the reviewed Driver")
    if decision not in DECISIONS:
        raise DriverFollowupError("invalid follow-up decision")

    gates = _gate_map(gate_decisions)
    _forced_gate_rules(review, result, gates)
    rows = _task_rows(task_publications)
    parent = _source_parent_objective(review, result, root)
    recommendation = result.get("next_control_plane_recommendation")
    if not isinstance(recommendation, str) or not recommendation.strip():
        raise DriverFollowupError("reviewed result lacks next_control_plane_recommendation")

    pids = [row["publication_id"] for row in rows]
    previous_pin = None
    if supersedes_followup_packet_id is not None:
        if decision != EXISTING_TASK_DECISION:
            raise DriverFollowupError("follow-up correction requires the existing-published-task decision")
        previous_id = _safe(supersedes_followup_packet_id, "superseded follow-up packet_id")
        previous = packet_map(root).get(review_id)
        if previous is None or previous.get("packet_id") != previous_id:
            raise DriverFollowupError("follow-up correction must explicitly name the current packet")
        previous_pin = _followup_record_pin(review_id, previous_id, root)
    identity_kwargs = {"supersedes_packet_id": previous_pin["packet_id"]} if previous_pin else {}
    if decision == EXISTING_TASK_DECISION and current_destination_continuation is not None:
        if len(rows) != 1:
            raise DriverFollowupError("existing published Task requires one exact destination reference")
        identity_kwargs["continuation_publication_id"] = _selected_destination(rows[0], current_destination_continuation)
    value = {
        "schema": SCHEMA,
        "policy": POLICY,
        "packet_id": packet_id(review_id, decision, pids, **identity_kwargs),
        "review_id": review_id,
        "result_id": result["result_id"],
        "task_id": result["task_id"],
        "source_publication_id": result["publication_id"],
        "driver_id": str(review["driver_id"]).strip().upper(),
        "review_disposition": review.get("disposition"),
        "review_destination_class": review.get("destination_class"),
        "parent_objective_id": parent,
        "source_next_control_plane_recommendation": recommendation,
        "decision": decision,
        "gate_decisions": [gates[name] for name in GATES],
        "task_publications": rows,
        "created_at": created_at,
        "working_truth_granted": False,
        "foundation_authority_granted": False,
        "canonical_promotion_granted": False,
    }
    publisher = _materialization_binding(
        review_id, publishing_driver_id, publisher_session_id, created_at, root,
    )
    if publisher is not None:
        value["materialization_publisher"] = publisher
    if previous_pin is not None:
        value["supersedes_followup_packet"] = previous_pin
    if result_continuation is not None and decision != RESULT_CONTINUATION_DECISION:
        raise DriverFollowupError("result_continuation requires the accepted-result decision")
    if decision == RESULT_CONTINUATION_DECISION:
        if publisher is None:
            raise DriverFollowupError("accepted-result continuation requires an authenticated current publisher")
        if terminal_scope is not None or portfolio_continuation is not None:
            raise DriverFollowupError("accepted-result continuation is not Task or parent closure")
        continuation = _result_acceptance_continuation(
            review, result, continuation=result_continuation, tasks=rows, gates=gates,
            root=root, current_publication_required=True,
        )
        path, digest = _result_record_pin(review, result, root)
        value.update(
            result_continuation=continuation,
            scope_source_snapshot=_result_scope_snapshot(continuation, root),
            source_result_record_path=path, source_result_record_sha256=digest,
            parent_status_at_materialization=_parent_status_at_materialization(parent, root),
            task_completion_granted=False, parent_completion_granted=False, parent_final_granted=False,
        )
    if decision == EXISTING_ASSET_DECISION:
        if publisher is None:
            raise DriverFollowupError("existing asset binding requires an authenticated current publisher")
        current = research_task_records.current_records(root).get(result["task_id"])
        if current is None or current.get("publication_id") != result.get("publication_id"):
            raise DriverFollowupError("existing asset binding requires the current source Task publication")
        value.update(
            task_publications=[], existing_task_publications=rows,
            source_synthesis_record_pin=_synthesis_record_pin(review, root),
            existing_asset_pins=_existing_asset_pins(review, rows, gates, parent, root,
                bound_at=created_at, continuation=current_destination_continuation,
                current_publication_required=True),
            parent_completion_granted=False, parent_final_granted=False,
        )
        if current_destination_continuation is not None:
            value["current_destination_continuation"] = current_destination_continuation
    if decision == EXISTING_TASK_DECISION:
        if publisher is None:
            raise DriverFollowupError("existing published Task binding requires an authenticated current publisher")
        if terminal_scope is not None or portfolio_continuation is not None:
            raise DriverFollowupError("existing published Task binding is not Task/parent closure")
        if current_destination_continuation is not None:
            value["current_destination_continuation"] = current_destination_continuation
        value.update(
            task_publications=[], existing_task_publications=rows,
            existing_task_pins=_existing_published_task_pins(
                review, rows, gates, parent, root, bound_at=created_at,
                continuation=current_destination_continuation, current_publication_required=True),
            task_completion_granted=False, parent_completion_granted=False, parent_final_granted=False,
        )
    if decision == TASK_SCOPE_DECISION:
        continuation = _task_scope_continuation(
            review, result, terminal_scope=terminal_scope,
            continuation=portfolio_continuation, tasks=rows, gates=gates, root=root,
            current_publication_required=True,
        )
        path, digest = _result_record_pin(review, result, root)
        value.update(
            terminal_scope="TASK", portfolio_continuation=continuation,
            source_result_record_path=path, source_result_record_sha256=digest,
            parent_status_at_materialization=_parent_status_at_materialization(parent, root),
            parent_completion_granted=False, parent_final_granted=False,
        )
    if prospective_result_authority_binding is not None:
        from control_plane import research_prospective_result_authority_binding as prospective
        prospective.validate_request(prospective_result_authority_binding)
        value[prospective.FIELD] = prospective.expected_binding(value, root)
    return value


def validate_packet(
    packet: dict[str, Any], root: Path = ROOT, *, current_publication_required: bool = False,
) -> None:
    if packet.get("schema") != SCHEMA:
        raise DriverFollowupError("wrong follow-up packet schema")
    if packet.get("policy") != POLICY:
        raise DriverFollowupError("wrong follow-up policy")

    if "prospective_result_authority_binding" in packet:
        from control_plane import research_prospective_result_authority_binding as prospective
        prospective.validate_binding(packet, root)

    review_id = _safe(packet.get("review_id"), "review_id")
    reviews = review_map(root)
    results = result_map(root)
    publications = publication_map(root)
    review = reviews.get(review_id)
    if review is None:
        raise DriverFollowupError("follow-up packet references unknown review")
    if not review_requires_followup(review):
        raise DriverFollowupError("follow-up packet may not retroactively govern a legacy review")

    result = results.get(str(review.get("result_id")))
    if result is None:
        raise DriverFollowupError("reviewed result is unavailable")
    if packet.get("result_id") != result.get("result_id"):
        raise DriverFollowupError("packet result_id mismatch")
    if packet.get("task_id") != result.get("task_id"):
        raise DriverFollowupError("packet task_id mismatch")
    if packet.get("source_publication_id") != result.get("publication_id"):
        raise DriverFollowupError("packet source publication mismatch")
    if str(packet.get("driver_id", "")).strip().upper() != str(review.get("driver_id", "")).strip().upper():
        raise DriverFollowupError("packet Driver differs from review Driver")
    if packet.get("review_disposition") != review.get("disposition"):
        raise DriverFollowupError("packet review disposition drift")
    if packet.get("review_destination_class") != review.get("destination_class"):
        raise DriverFollowupError("packet review destination drift")
    publisher = packet.get("materialization_publisher")
    if publisher is not None:
        if not isinstance(publisher, dict):
            raise DriverFollowupError("invalid materialization publisher binding")
        expected_publisher = _materialization_binding(
            review_id, publisher.get("driver_id"), publisher.get("session_id"),
            packet.get("created_at"), root,
        )
        if expected_publisher is None or publisher != expected_publisher:
            raise DriverFollowupError("materialization publisher or exact evidence binding drift")
    publishing_driver = publisher["driver_id"] if publisher else review.get("driver_id")

    parent = _source_parent_objective(review, result, root)
    if packet.get("parent_objective_id") != parent:
        raise DriverFollowupError("packet parent Objective differs from source task")

    recommendation = result.get("next_control_plane_recommendation")
    if packet.get("source_next_control_plane_recommendation") != recommendation:
        raise DriverFollowupError(
            "Driver follow-up packet must consume the exact result next_control_plane_recommendation"
        )

    gates = _gate_map(packet.get("gate_decisions"))
    _forced_gate_rules(review, result, gates)
    rows = _task_rows(packet.get("task_publications"))
    decision = packet.get("decision")
    if decision not in DECISIONS:
        raise DriverFollowupError("invalid follow-up decision")
    if decision != RESULT_CONTINUATION_DECISION and packet.get("result_continuation") is not None:
        raise DriverFollowupError("result_continuation requires the accepted-result decision")
    if decision in {EXISTING_ASSET_DECISION, EXISTING_TASK_DECISION}:
        if rows:
            raise DriverFollowupError("existing asset binding cannot publish new tasks")
        rows = _task_rows(packet.get("existing_task_publications"))
    elif packet.get("existing_task_publications") or packet.get("current_destination_continuation") is not None:
        raise DriverFollowupError("existing publications require the existing-asset decision")

    created = _parse_time(packet.get("created_at"), "packet created_at")
    reviewed = _parse_time(review.get("reviewed_at"), "reviewed_at")
    if created < reviewed:
        raise DriverFollowupError("follow-up packet predates its Driver review")
    previous_pin = packet.get("supersedes_followup_packet")
    if previous_pin is not None:
        if decision != EXISTING_TASK_DECISION or not isinstance(previous_pin, dict):
            raise DriverFollowupError("follow-up correction requires the existing-published-task decision")
        previous_id = _safe(previous_pin.get("packet_id"), "superseded follow-up packet_id")
        if previous_pin != _followup_record_pin(review_id, previous_id, root):
            raise DriverFollowupError("superseded follow-up source path/digest drift")
        previous = _load(root / previous_pin["record_path"])
        for field in ("review_id", "result_id", "task_id", "source_publication_id", "driver_id"):
            if previous.get(field) != packet.get(field):
                raise DriverFollowupError(f"follow-up correction changes its source {field}")
        if created < _parse_time(previous.get("created_at"), "previous created_at"):
            raise DriverFollowupError("follow-up correction predates its source packet")

    required_roles = {
        GATE_TO_ROLE[gate]
        for gate, row in gates.items()
        if row["decision"] == "REQUIRED"
    }
    actual_roles = {row["task_role"] for row in rows}

    if decision == "TASK_SET_PUBLISHED":
        if not rows:
            raise DriverFollowupError("TASK_SET_PUBLISHED requires at least one task publication")
    elif decision == RESULT_CONTINUATION_DECISION:
        if publisher is None:
            raise DriverFollowupError("accepted-result continuation requires an authenticated current publisher")
        if packet.get("terminal_scope") is not None or packet.get("portfolio_continuation") is not None:
            raise DriverFollowupError("accepted-result continuation is not Task or parent closure")
        continuation = _result_acceptance_continuation(
            review, result, continuation=packet.get("result_continuation"), tasks=rows,
            gates=gates, root=root, current_publication_required=current_publication_required,
        )
        if packet.get("scope_source_snapshot") is None:
            raise DriverFollowupError("accepted-result continuation requires actual Source snapshot evidence")
        _result_scope_snapshot(continuation, root, packet["scope_source_snapshot"],
                               require_current=current_publication_required)
        path, digest = _result_record_pin(review, result, root)
        if packet.get("source_result_record_path") != path or packet.get("source_result_record_sha256") != digest:
            raise DriverFollowupError("accepted-result current Result record digest/path drift")
        if packet.get("parent_status_at_materialization") not in {"OPEN", "PARKED", "ABSENT_NOT_CLOSED"}:
            raise DriverFollowupError("accepted-result continuation must record an unclosed parent observation")
        for flag in ("task_completion_granted", "parent_completion_granted", "parent_final_granted"):
            if packet.get(flag) is not False:
                raise DriverFollowupError("accepted-result continuation grants no Task or parent completion/final")
    elif decision == EXISTING_TASK_DECISION:
        if publisher is None:
            raise DriverFollowupError("existing published Task binding requires an authenticated current publisher")
        if packet.get("terminal_scope") is not None or packet.get("portfolio_continuation") is not None:
            raise DriverFollowupError("existing published Task binding is not Task/parent closure")
        pins = _existing_published_task_pins(
            review, rows, gates, parent, root, bound_at=packet.get("created_at"),
            continuation=packet.get("current_destination_continuation"),
            current_publication_required=current_publication_required)
        if packet.get("existing_task_pins") != pins:
            raise DriverFollowupError("existing Task publication/taskbook pin drift")
        for flag in ("task_completion_granted", "parent_completion_granted", "parent_final_granted"):
            if packet.get(flag) is not False:
                raise DriverFollowupError("existing Task binding grants no Task or parent completion/final")
    elif decision == EXISTING_ASSET_DECISION:
        if publisher is None:
            raise DriverFollowupError("existing asset binding requires an authenticated current publisher")
        if packet.get("source_synthesis_record_pin") != _synthesis_record_pin(review, root):
            raise DriverFollowupError("existing asset raw synthesis pin drift")
        if current_publication_required:
            current = research_task_records.current_records(root).get(result["task_id"])
            if current is None or current.get("publication_id") != result.get("publication_id"):
                raise DriverFollowupError("existing asset binding requires the current source Task publication")
        pins = _existing_asset_pins(review, rows, gates, parent, root,
            bound_at=packet.get("created_at"), continuation=packet.get("current_destination_continuation"),
            current_publication_required=current_publication_required)
        if packet.get("existing_asset_pins") != pins:
            raise DriverFollowupError("existing asset publication/taskbook pin drift")
        for flag in ("parent_completion_granted", "parent_final_granted"):
            if packet.get(flag) is not False:
                raise DriverFollowupError("existing asset binding cannot grant parent completion/final")
        if packet.get("terminal_scope") is not None or packet.get("portfolio_continuation") is not None:
            raise DriverFollowupError("existing asset binding is not Task or parent closure")
    elif decision == TASK_SCOPE_DECISION:
        _task_scope_continuation(
            review, result, terminal_scope=packet.get("terminal_scope"),
            continuation=packet.get("portfolio_continuation"), tasks=rows, gates=gates, root=root,
            current_publication_required=current_publication_required,
        )
        path, digest = _result_record_pin(review, result, root)
        if packet.get("source_result_record_path") != path or packet.get("source_result_record_sha256") != digest:
            raise DriverFollowupError("TASK-scope current Result record digest/path drift")
        # This is a frozen observation, not a live parent status assertion. A
        # later independent Objective update must not reopen this completed Task.
        if packet.get("parent_status_at_materialization") not in {"OPEN", "PARKED", "ABSENT_NOT_CLOSED"}:
            raise DriverFollowupError("TASK-scope packet must record an unclosed parent observation")
        for flag in ("parent_completion_granted", "parent_final_granted"):
            if packet.get(flag) is not False:
                raise DriverFollowupError("TASK-scope packet cannot grant parent completion/final")
    else:
        if rows:
            raise DriverFollowupError("PARENT_OBJECTIVE_CLOSURE cannot carry task publications")
        head = _objective_head(parent, root)
        if head is None or head.get("objective_status") != "CLOSED":
            raise DriverFollowupError(
                "no-task exception is valid only after canonical parent Objective head is CLOSED"
            )

    for row in rows:
        publication = publications.get(row["publication_id"])
        if publication is None:
            raise DriverFollowupError(
                f"follow-up publication does not exist: {row['publication_id']}"
            )
        if publication.get("task_id") != row["task_id"]:
            raise DriverFollowupError(
                f"{row['publication_id']}: packet task_id differs from publication"
            )
        if publication.get("parent_objective_id") != parent:
            raise DriverFollowupError(
                f"{row['publication_id']}: follow-up task left the reviewed parent Objective"
            )
        if publication.get("publisher_role") != "RESEARCH_DRIVER":
            raise DriverFollowupError(
                f"{row['publication_id']}: automatic review follow-up must be Driver-published"
            )
        if (decision not in {EXISTING_ASSET_DECISION, EXISTING_TASK_DECISION} and
                str(publication.get("publisher_id", "")).strip().upper() != str(publishing_driver).strip().upper()):
            raise DriverFollowupError(
                f"{row['publication_id']}: " + (
                    "follow-up task publisher differs from the bound materializing Driver"
                    if publisher else "follow-up task publisher is not the reviewing Driver"
                )
            )
        published = _parse_time(publication.get("published_at"), "published_at")
        if decision in {EXISTING_ASSET_DECISION, EXISTING_TASK_DECISION} and published > created:
            raise DriverFollowupError("existing asset publication postdates its binding")
        if decision not in {EXISTING_ASSET_DECISION, EXISTING_TASK_DECISION} and published < reviewed:
            raise DriverFollowupError(
                f"{row['publication_id']}: follow-up task was published before the review"
            )
        taskbook_path = publication.get("taskbook_path")
        if not isinstance(taskbook_path, str) or not (root / taskbook_path).exists():
            raise DriverFollowupError(
                f"{row['publication_id']}: follow-up taskbook missing"
            )
        if research_task_records.taskbook_blob(root / taskbook_path) != publication.get("taskbook_blob_sha1"):
            raise DriverFollowupError(
                f"{row['publication_id']}: follow-up taskbook blob drift"
            )

    identity_kwargs = {"supersedes_packet_id": previous_pin["packet_id"]} if previous_pin else {}
    if decision == EXISTING_TASK_DECISION and packet.get("current_destination_continuation") is not None:
        identity_kwargs["continuation_publication_id"] = pins[-1]["publication_id"]
    expected_id = packet_id(review_id, str(decision), [row["publication_id"] for row in rows], **identity_kwargs)
    if packet.get("packet_id") != expected_id:
        raise DriverFollowupError("follow-up packet_id mismatch")
    if packet.get("working_truth_granted") is not False:
        raise DriverFollowupError("follow-up packet cannot grant Working Truth")
    if packet.get("foundation_authority_granted") is not False:
        raise DriverFollowupError("follow-up packet cannot grant Foundation authority")
    if packet.get("canonical_promotion_granted") is not False:
        raise DriverFollowupError("follow-up packet cannot grant canonical promotion")


def audit(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        packets = packet_map(root)
        reviews = review_map(root)
    except Exception as exc:
        return [str(exc)]

    for rid, review in reviews.items():
        try:
            required = review_requires_followup(review)
        except Exception as exc:
            errors.append(f"{rid}: cannot evaluate follow-up cutover: {exc}")
            continue
        packet = packets.get(rid)
        if not required and packet is not None:
            errors.append(
                f"{rid}: legacy pre-cutover review must not be retroactively governed by a packet"
            )

    for rid, packet in packets.items():
        prefix = packet.get("_path", rid)
        if rid not in reviews:
            errors.append(f"{prefix}: packet references unknown review")
            continue
        try:
            validate_packet(packet, root)
        except Exception as exc:
            errors.append(f"{prefix}: {exc}")
    return errors


def _stored_followup_state(review_id: str, root: Path = ROOT) -> dict[str, Any]:
    review = review_map(root).get(review_id)
    if review is None:
        return {
            "review_id": review_id,
            "required": True,
            "ready": False,
            "state": "UNKNOWN_REVIEW",
            "packet": None,
        }
    try:
        required = review_requires_followup(review)
    except Exception as exc:
        return {
            "review_id": review_id,
            "required": True,
            "ready": False,
            "state": "FOLLOWUP_POLICY_ERROR",
            "error": str(exc),
            "packet": None,
        }
    if not required:
        return {
            "review_id": review_id,
            "required": False,
            "ready": True,
            "state": "LEGACY_PRE_CUTOVER",
            "packet": None,
        }
    packet = packet_map(root).get(review_id)
    if packet is None:
        return {
            "review_id": review_id,
            "required": True,
            "ready": False,
            "state": "AWAITING_FOLLOWUP_TASKSET_PUBLICATION",
            "packet": None,
        }
    try:
        validate_packet(packet, root)
    except Exception as exc:
        return {
            "review_id": review_id,
            "required": True,
            "ready": False,
            "state": "FOLLOWUP_PACKET_INVALID",
            "error": str(exc),
            "packet": packet,
        }
    return {
        "review_id": review_id,
        "required": True,
        "ready": True,
        "state": {
            "TASK_SET_PUBLISHED": "FOLLOWUP_TASKSET_READY",
            "PARENT_OBJECTIVE_CLOSURE": "PARENT_OBJECTIVE_CLOSED",
            TASK_SCOPE_DECISION: "TASK_SCOPE_CLOSED_PORTFOLIO_CONTINUATION",
            EXISTING_ASSET_DECISION: "EXISTING_CONTROL_ASSET_READY",
            EXISTING_TASK_DECISION: "EXISTING_PUBLISHED_TASK_READY",
            RESULT_CONTINUATION_DECISION: RESULT_CONTINUATION_STATE,
        }[packet["decision"]],
        "packet": packet,
    }


def state_for_review(review_id: str, root: Path = ROOT) -> dict[str, Any]:
    """Expose truthful advice status independently of research permission."""
    try:
        value = _stored_followup_state(review_id, root)
    except DriverFollowupError as exc:
        value = {"review_id": review_id, "ready": False,
                 "state": "FOLLOWUP_METADATA_INVALID", "error": str(exc), "packet": None}
    return {**value, "legacy_policy_required": value.get("required", False),
            "required": False, "blocks_research": False,
            "followup_policy": "OPTIONAL_RESEARCH_PLANNING",
            "formalization_policy": "DEFERRED_NOT_DEFAULT"}


def _taskbook_text(spec: dict[str, Any], parent: str) -> str:
    required = (
        "task_id",
        "title",
        "task_role",
        "frontier",
        "next_action",
        "research_value",
        "mother_question",
        "frozen_inputs_and_scope",
        "hard_target_and_required_outputs",
        "research_value_to_preserve",
        "success_kill_and_return_criteria",
    )
    for field in required:
        if not isinstance(spec.get(field), str) or not str(spec[field]).strip():
            raise DriverFollowupError(f"task spec {field} is required")
    role = spec.get("task_role", "RESEARCH")
    if not isinstance(role, str) or not role.strip():
        raise DriverFollowupError("task spec task_role must be nonblank descriptive text")
    lineage = str(spec.get("task_lineage") or "CONTINUATION").upper()
    if lineage not in {"NEW_DIRECTION", "CONTINUATION", "REPLAY", "INTEGRATION", "MAINTENANCE"}:
        raise DriverFollowupError("task spec has invalid task_lineage")
    parent_task_id = spec.get("parent_task_id")
    successor_gate = spec.get("successor_gate")
    if lineage == "CONTINUATION":
        if not isinstance(parent_task_id, str) or not parent_task_id.strip():
            raise DriverFollowupError("CONTINUATION follow-up requires parent_task_id")
        if not isinstance(successor_gate, dict):
            raise DriverFollowupError("CONTINUATION follow-up requires successor_gate")
    else:
        successor_gate = None

    meta = {
        "task_id": spec["task_id"].strip(),
        "title": spec["title"].strip(),
        "kind": str(spec.get("kind") or "RESEARCH").upper(),
        "owner": str(spec.get("owner") or "taskbook/unassigned"),
        "base_state": "READY",
        "priority": str(spec.get("priority") or "P1").upper(),
        "leverage": str(spec.get("leverage") or "HIGH").upper(),
        "frontier": spec["frontier"].strip(),
        "next_action": spec["next_action"].strip(),
        "dependencies": spec.get("dependencies", []),
        "source_refs": spec.get("source_refs", []),
        "evidence_status": "DRIVER_REVIEW_FOLLOWUP_V1",
        "last_progress_ref": None,
        "last_progress_at": None,
        "hard_block": spec.get("hard_block"),
        "tags": list(dict.fromkeys([role, "DRIVER_AUTO_FOLLOWUP"] + list(spec.get("tags", [])))),
        "claim_lease_minutes": int(spec.get("claim_lease_minutes", 120)),
        "created_by_role": "RESEARCH_DRIVER",
        "task_authority": "PENDING_PUBLICATION",
        "publication_contract": research_task_records.TASKBOOK_PUBLICATION_CONTRACT,
        "publication_template": research_task_records.TASKBOOK_TEMPLATE,
        "registry_key": spec["task_id"].strip(),
        "parent_objective_id": parent,
        "identity_policy": "AUTO_RESOLVE_OR_ALLOCATE",
        "final_response_identity_policy": "INHERIT_GLOBAL",
        "identity_lane": str(spec.get("identity_lane") or role),
        "origin_kind": str(spec.get("origin_kind") or "DRIVER_ROADMAP"),
        "task_lineage": lineage,
        "parent_task_id": parent_task_id,
        "successor_gate": successor_gate,
    }
    body = f"""# {spec['title'].strip()}

Status: `READY / DRIVER REVIEW FOLLOW-UP / PENDING IMMUTABLE PUBLICATION`

## 0. Mother question

{spec['mother_question'].strip()}

## 1. Frozen inputs and scope

{spec['frozen_inputs_and_scope'].strip()}

## 2. Hard target and required outputs

{spec['hard_target_and_required_outputs'].strip()}

## 3. Research value to preserve

{spec['research_value_to_preserve'].strip()}

## 4. Success, kill, and return criteria

{spec['success_kill_and_return_criteria'].strip()}
"""
    return research_taskbook.render_taskbook(meta, body)


def _preflight_taskbook(text: str, root: Path) -> None:
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "task.md"
        path.write_text(text, encoding="utf-8")
        meta, body = research_taskbook.split_taskbook(text)
        body_errors = research_task_records.validate_body(body)
        if body_errors:
            raise DriverFollowupError("; ".join(body_errors))
        research_task_records.prepare_taskbook(
            path,
            publisher_role="RESEARCH_DRIVER",
            parent_objective_id=meta["parent_objective_id"],
            root=root,
        )


def materialize(
    *,
    review_id: str,
    spec: dict[str, Any],
    created_at: str | None = None,
    root: Path = ROOT,
    publishing_driver_id: str | None = None,
    publisher_session_id: str | None = None,
) -> dict[str, Any]:
    if ("prospective_result_authority_binding" in spec
            or spec.get("decision") in {TASK_SCOPE_DECISION, EXISTING_ASSET_DECISION, RESULT_CONTINUATION_DECISION,
                                        EXISTING_TASK_DECISION}
            or publishing_driver_id is not None or publisher_session_id is not None):
        # The public and storage entry points share the same candidate-first,
        # exact-byte transaction for this new decision.
        from control_plane.research_driver_followup_transaction import materialize as transactional
        publisher_args = {}
        if publishing_driver_id is not None or publisher_session_id is not None:
            publisher_args = {"publishing_driver_id": publishing_driver_id,
                              "publisher_session_id": publisher_session_id}
        return transactional(review_id=review_id, spec=spec, created_at=created_at, root=root,
                             **publisher_args)
    review = review_map(root).get(review_id)
    if review is None:
        raise DriverFollowupError(f"unknown review_id: {review_id}")
    if not review_requires_followup(review):
        raise DriverFollowupError("review predates automatic follow-up policy cutover")
    result = result_map(root).get(str(review.get("result_id")))
    if result is None:
        raise DriverFollowupError("reviewed result is unavailable")
    parent = _source_parent_objective(review, result, root)
    decision = spec.get("decision")
    gates = spec.get("gate_decisions")
    task_specs = spec.get("tasks", [])
    if decision not in DECISIONS:
        raise DriverFollowupError("spec decision is invalid")
    if not isinstance(task_specs, list):
        raise DriverFollowupError("spec tasks must be a list")

    normalized_gates = _gate_map(gates)
    _forced_gate_rules(review, result, normalized_gates)

    if decision == "PARENT_OBJECTIVE_CLOSURE":
        if task_specs:
            raise DriverFollowupError("parent closure spec cannot include tasks")
        head = _objective_head(parent, root)
        if head is None or head.get("objective_status") != "CLOSED":
            raise DriverFollowupError(
                "parent Objective must already be canonically CLOSED before no-task exception"
            )
        packet = build_packet(
            review_id=review_id,
            decision=decision,
            gate_decisions=[normalized_gates[name] for name in GATES],
            task_publications=[],
            driver_id=str(review["driver_id"]),
            created_at=_now(created_at),
            root=root,
        )
        out = root / "research_driver_followups" / review_id / f"{packet['packet_id']}.json"
        _save_exclusive(out, packet)
        errors = audit(root)
        if errors:
            raise DriverFollowupError(
                "follow-up packet created but audit failed: " + "; ".join(errors)
            )
        return {**packet, "record_path": out.relative_to(root).as_posix()}

    if not task_specs:
        raise DriverFollowupError("TASK_SET_PUBLISHED requires one or more task specs")

    existing_paths: set[Path] = set()
    prepared: list[tuple[dict[str, Any], str, Path]] = []
    suffix = review_id.replace("DR-", "").lower()[:8]
    for task_spec in task_specs:
        if not isinstance(task_spec, dict):
            raise DriverFollowupError("each task spec must be an object")
        text = _taskbook_text(task_spec, parent)
        _preflight_taskbook(text, root)
        task_id = _safe(task_spec.get("task_id"), "task_id")
        filename = str(task_spec.get("taskbook_filename") or f"{task_id}_{suffix}.md")
        if "/" in filename or "\\" in filename or not filename.endswith(".md"):
            raise DriverFollowupError("taskbook_filename must be one repository-local .md filename")
        path = root / "research_tasks" / filename
        if path in existing_paths or path.exists():
            raise DriverFollowupError(f"follow-up taskbook path already exists: {path}")
        existing_paths.add(path)
        prepared.append((task_spec, text, path))

    published_rows: list[dict[str, Any]] = []
    for task_spec, text, path in prepared:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        meta = research_task_records.prepare_taskbook(
            path,
            publisher_role="RESEARCH_DRIVER",
            parent_objective_id=parent,
            root=root,
        )
        supersedes = task_spec.get("supersedes_publication_id")
        record = research_task_records.build_record(
            meta,
            path=path,
            publisher_role="RESEARCH_DRIVER",
            publisher_id=str(review["driver_id"]),
            research_value=str(task_spec["research_value"]).strip(),
            published_at=_now(created_at),
            supersedes_publication_id=supersedes,
            root=root,
        )
        record_path = research_task_records.record_path(
            root, record["task_id"], record["publication_id"]
        )
        research_task_records._save_json_exclusive(record_path, record)
        published_rows.append(
            {
                "task_id": record["task_id"],
                "publication_id": record["publication_id"],
                "task_role": task_spec.get("task_role", "RESEARCH"),
            }
        )

    publication_errors = research_task_records.audit(root)
    if publication_errors:
        raise DriverFollowupError(
            "follow-up task publication(s) created but task audit failed: "
            + "; ".join(publication_errors)
        )

    packet = build_packet(
        review_id=review_id,
        decision="TASK_SET_PUBLISHED",
        gate_decisions=[normalized_gates[name] for name in GATES],
        task_publications=published_rows,
        driver_id=str(review["driver_id"]),
        created_at=_now(created_at),
        root=root,
    )
    out = root / "research_driver_followups" / review_id / f"{packet['packet_id']}.json"
    _save_exclusive(out, packet)
    errors = audit(root)
    if errors:
        raise DriverFollowupError(
            "follow-up packet created but audit failed: " + "; ".join(errors)
        )
    return {**packet, "record_path": out.relative_to(root).as_posix()}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Enterprise Math Driver-review automatic follow-up taskset barrier"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("audit")

    state = sub.add_parser("state")
    state.add_argument("--review-id", required=True)

    materialize_parser = sub.add_parser("materialize")
    materialize_parser.add_argument("--review-id", required=True)
    materialize_parser.add_argument("--spec", required=True)
    materialize_parser.add_argument("--created-at")

    args = parser.parse_args()
    if args.command == "audit":
        errors = audit()
        if errors:
            for error in errors:
                print("ERROR:", error)
            return 1
        governed = sum(
            1 for review in review_map().values() if review_requires_followup(review)
        )
        print(
            f"PASS: Driver review follow-up barrier valid "
            f"({governed} post-cutover review(s), {len(iter_packets())} packet(s))."
        )
        return 0
    if args.command == "state":
        print(
            json.dumps(
                state_for_review(args.review_id),
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            )
        )
        return 0

    spec_path = Path(args.spec)
    if not spec_path.is_absolute():
        spec_path = ROOT / spec_path
    if not spec_path.exists():
        raise DriverFollowupError(f"follow-up spec not found: {spec_path}")
    spec = _load(spec_path)
    result = materialize(
        review_id=args.review_id,
        spec=spec,
        created_at=args.created_at,
        root=ROOT,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except DriverFollowupError as exc:
        print("ERROR:", exc)
        raise SystemExit(1)
