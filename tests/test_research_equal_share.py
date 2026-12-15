"""Offline slot/CAS regressions, with each fixture also run in an IO-free JS VM.

All workers/run IDs, native receipts and science are synthetic test data.
No real dispatch, claim, authorization, remote mutation or research is executed.
"""
from __future__ import annotations

import copy
from datetime import datetime, timedelta, timezone
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("equal_share", ROOT / "tools/research_equal_share.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def fixture():
    groups = [{"mother_problem_id": name, "title": name, "group_kind": "SCIENTIFIC", "status": "OPEN"}
              for name in ["A", "B", "C"]]
    mapping = {"schema": core.MAP_SCHEMA, "source_commit": "frozen-test-source", "groups": groups, "task_assignments": {}}
    tasks = []
    for group in groups:
        name = group["mother_problem_id"]
        # Child multiplicity and a higher local priority may not buy mother time.
        for number in range(8 if name == "A" else 1):
            task = name + str(number)
            mapping["task_assignments"][task] = {"mother_problem_id": name, "status": "MAPPED", "publication_id": "PUB-" + task}
            tasks.append({"task_id": task, "publication_id": "PUB-" + task, "kind": "RESEARCH",
                          "priority": "P0" if name == "A" else "P3", "dispatch_state": "NEEDS_DISPATCH",
                          "state": "READY", "continuation": {}})
    return mapping, {"tasks": tasks, "snapshot_id": "SYNTHETIC-FIXTURE", "execution_authorized": False}


def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


class MemoryCAS:
    def __init__(self, ledger):
        self.raw = core.encoded(ledger)

    @property
    def ledger(self):
        return json.loads(self.raw)

    def commit(self, proposed):
        if proposed["expected_blob_sha"] != blob(self.raw):
            return False
        if proposed["commit_required"]:
            self.raw = proposed["ledger_after_text"].encode()
        return True


class SlotTests(unittest.TestCase):
    def setUp(self):
        self.mapping, self.inventory = fixture()
        self.server = MemoryCAS(core.new_ledger("OFFLINE-TEST", "2026-12-01T00:00:00Z"))
        self.now = datetime(2026, 12, 1, tzinfo=timezone.utc)

    def request(self, run="run-1", worker="worker-1", **extra):
        result = {"run_id": run, "worker_id": worker, "now": core.at(self.now),
                  "worker_role": "RESEARCHER", "source_role": "RESEARCHER",
                  "run_identity_ref": "test-provider:" + run, "selection_seed": "recorded-seed-" + run,
                  "pending_mutation_resolved": True, "prior_execution_safely_released": True}
        result.update(extra)
        return result

    def calculate(self, operation, request, server=None, mapping=None, inventory=None, expect_error=None):
        server = server or self.server
        data = {"operation": operation, "allocation_map": mapping or self.mapping,
                "ledger": server.ledger, "inventory": self.inventory if inventory is None else inventory,
                "request": request, "ledger_raw": server.raw.decode(), "ledger_blob_sha": blob(server.raw)}
        js = json.loads(subprocess.run(["node", str(ROOT / "tests/run_js_plan.js"), str(ROOT / "tools/research_equal_share.js")],
                                      input=json.dumps(data, ensure_ascii=False), text=True, capture_output=True, check=True).stdout)
        try:
            py = core.plan(operation, data["allocation_map"], data["ledger"], data["inventory"], request,
                           ledger_raw=server.raw, ledger_blob_sha=data["ledger_blob_sha"])
        except core.PlanError as error:
            self.assertIsNotNone(expect_error)
            self.assertIn(expect_error, str(error))
            self.assertIn(expect_error, js.get("error", ""))
            return None
        self.assertIsNone(expect_error)
        self.assertIn("ok", js, js)
        self.assertEqual(py, js["ok"], "Python and portable JS must agree for this fixture")
        return py

    def commit(self, operation, request, **kwargs):
        result = self.calculate(operation, request, **kwargs)
        self.assertTrue(self.server.commit(result))
        return result

    def start(self, request, reservation):
        request = {**request, "reservation_cas_verified": True, "execution": {
            "mode": "CANONICAL_TASK", "task_id": reservation["exact_task_id"],
            "publication_id": "PUB-" + reservation["exact_task_id"],
            "authorization_receipt_ref": "test-native:verified-exact-authorization"}}
        return self.commit("start", request), request

    def finish(self, request, **evidence):
        self.now += timedelta(seconds=600)
        return self.commit("finish", {**request, "now": core.at(self.now), "finish_evidence": {
            "safe_boundary_verified": True, "pending_mutation_resolved": True,
            "outcome": "PARTIAL", "release_receipt_ref": "test-native:checkpoint-release-true", **evidence}})

    def preference(self, group, *selectors):
        return {"mother_problem_id": group, "strategy_ref": "test-source:strategy-commit:current_strategy.json",
                "frontier_ref": "test-source:frontier-commit:" + group,
                "rationale": "Resolve the current proof gap using the named candidate.",
                "preferred_work": list(selectors)}

    def test_children_priorities_and_unfinished_tasks_do_not_buy_extra_mother_slots(self):
        for i in range(9):
            req = self.request("continued-science-" + str(i))
            reservation = self.commit("reserve", req)
            started, start_req = self.start(req, reservation)
            self.finish(start_req, outcome="NO_PROGRESS")
            counts = [self.server.ledger["groups"].get(g, {}).get("served_slots", 0) for g in ["A","B","C"]]
            self.assertLessEqual(max(counts)-min(counts), 1)
        self.assertEqual(counts, [3,3,3])
        # Every synthetic scientific frontier remains OPEN throughout.
        self.assertTrue(all(t["state"] == "READY" for t in self.inventory["tasks"]))

    def test_concurrent_cas_loser_reloads_and_reserves_another_mother(self):
        first = self.calculate("reserve", self.request("parallel-1", "worker-1", selection_seed="same-draw"))
        second_req = self.request("parallel-2", "worker-2", selection_seed="same-draw")
        second = self.calculate("reserve", second_req)
        self.assertEqual(first["mother_problem_id"], second["mother_problem_id"])
        self.assertTrue(self.server.commit(first))
        self.assertFalse(self.server.commit(second))
        retry = self.calculate("reserve", second_req)
        self.assertNotEqual(first["mother_problem_id"], retry["mother_problem_id"])
        self.assertTrue(self.server.commit(retry))
        self.assertEqual(sum(g["inflight_slots"] for g in self.server.ledger["groups"].values()), 2)

    def test_same_platform_run_never_double_consumes_or_restarts_after_yield(self):
        req = self.request()
        reservation = self.commit("reserve", req)
        self.assertFalse(self.calculate("reserve", req)["commit_required"])
        started, start_req = self.start(req, reservation)
        self.assertFalse(self.calculate("start", start_req)["commit_required"])
        self.finish(start_req)
        self.assertFalse(self.calculate("finish", start_req)["commit_required"])
        replay = self.calculate("reserve", req)
        self.assertFalse(replay["commit_required"])
        self.assertEqual(replay["next_action"], "NO_MORE_SCIENTIFIC_WORK_IN_THIS_PLATFORM_RUN")
        self.assertEqual(sum(g["served_slots"] for g in self.server.ledger["groups"].values()), 1)
        self.calculate("reserve", {**req, "worker_id": "different-worker"}, expect_error="belongs to another worker")

    def test_unstarted_cancellation_is_not_research_service(self):
        req = self.request()
        reservation = self.commit("reserve", req)
        self.calculate("finish", req, expect_error="unexecuted reservations")
        self.commit("cancel", {**req, "reason": "native exact preparation rejected", "no_science_started": True})
        bucket = self.server.ledger["groups"][reservation["mother_problem_id"]]
        self.assertEqual((bucket["served_slots"], bucket["inflight_slots"]), (0,0))
        self.assertFalse(self.calculate("reserve", req)["commit_required"])

    def test_interrupted_slot_never_auto_expires_or_fabricates_completion(self):
        req = self.request()
        reservation = self.commit("reserve", req)
        _, started_req = self.start(req, reservation)
        self.commit("interrupt", {**req, "reason": "connection unknown after science save"})
        self.now += timedelta(days=3)
        self.calculate("reserve", self.request("later-actual-run"), expect_error="unresolved earlier run")
        status = self.calculate("status", {**req, "now": core.at(self.now)})
        self.assertEqual(status["next_action"], "RECOVER_ORIGINAL_RUN_AND_PENDING_WRITES")
        self.assertEqual(sum(g["served_slots"] for g in self.server.ledger["groups"].values()), 0)
        self.finish(started_req, reconciliation_receipt_ref="test:original-write-readback")

    def test_deadline_requests_safe_yield_without_task_completion(self):
        req = self.request()
        reservation = self.commit("reserve", req)
        started, start_req = self.start(req, reservation)
        self.now += timedelta(seconds=481)
        result = self.calculate("status", {**req, "now": core.at(self.now)})
        self.assertEqual(result["next_action"], "SAVE_AND_PREPARE_LEGAL_HANDOFF")
        self.now += timedelta(seconds=120)
        result = self.calculate("status", {**req, "now": core.at(self.now)})
        self.assertEqual(result["next_action"], "CHECKPOINT_AND_RELEASE_NOW_DO_NOT_START_MORE_SCIENCE")
        self.calculate("finish", {**req, "now": core.at(self.now), "finish_evidence": {
            "safe_boundary_verified": True, "pending_mutation_resolved": True, "outcome": "NO_PROGRESS"}},
            expect_error="release=true")

    def test_portable_without_fabricated_claim_and_honest_persistence_debt(self):
        portable = {"mother_problem_id":"A", "frontier_ref":"test:scientific-frontier",
                    "source_permission_ref":"test:portable-source-rule", "author_ref":"test:genuine-author"}
        req = self.request(allowed_task_kinds=[], portable_candidates=[portable])
        reservation = self.commit("reserve", req, inventory={"tasks":[]})
        self.assertIsNone(reservation["exact_task_id"])
        start = {**req, "reservation_cas_verified":True, "execution":{**portable, "mode":"PORTABLE"}}
        self.commit("start", start)
        self.now += timedelta(seconds=601)
        finished = self.commit("finish", {**req, "now":core.at(self.now), "finish_evidence":{
            "safe_boundary_verified":True, "pending_mutation_resolved":True, "outcome":"PARTIAL",
            "frontier_checkpoint_ref":"test:honest-local-frontier", "source_save_status":"KNOWN_PERSISTENCE_DEBT",
            "persistence_debt_ref":"test:known-not-written-yet"}})
        self.assertEqual(finished["ledger_after"]["groups"]["A"]["served_slots"],1)
        self.assertNotIn("claim_id", finished["ledger_after"]["runs"][req["run_id"]]["execution"])

    def test_work_conserving_fallback_keeps_b_c_debt_and_prioritizes_reentry(self):
        review = {"mother_problem_id":"A", "result_ref":"test:Result-A",
                  "driver_authorization_receipt_ref":"test:own-DA", "author_ref":"test:own-driver"}
        req = self.request("driver-1","driver",worker_role="RESEARCH_DRIVER",source_role="RESEARCH_DRIVER",
                           allowed_task_kinds=[],review_candidates=[review])
        reserved = self.commit("reserve",req)
        self.assertEqual(reserved["mother_problem_id"],"A")
        self.commit("start",{**req,"reservation_cas_verified":True,"execution":{**review,"mode":"REVIEW"}})
        self.now += timedelta(seconds=600)
        self.commit("finish",{**req,"now":core.at(self.now),"finish_evidence":{
            "safe_boundary_verified":True,"pending_mutation_resolved":True,"outcome":"PARTIAL",
            "review_evidence_ref":"test:actual-math-review-record"}})
        next_req = {**req, "run_id": "driver-2", "run_identity_ref": "test:driver-2", "now": core.at(self.now)}
        fallback = self.commit("reserve", next_req)
        self.assertEqual(fallback["mother_problem_id"], "A")
        self.assertEqual(fallback["diagnostics"]["global_minimum_service_groups"], ["B", "C"])
        self.assertEqual(fallback["diagnostics"]["deferred_lower_service_groups"], ["B", "C"])
        self.assertEqual(fallback["ledger_after"]["runs"]["driver-2"]["deferred_lower_service_groups"], ["B", "C"])
        for mother in ["B", "C"]:
            self.assertEqual(fallback["ledger_after"]["groups"].get(mother, {}).get("served_slots", 0), 0)
        portable = {"mother_problem_id":"B", "frontier_ref":"test:frozen-proof",
                    "source_permission_ref":"test:independent-reproduction", "author_ref":"test:actual-author",
                    "unit":"Recompute the prior proof's frozen certificate"}
        recovered = self.calculate("reserve", self.request("reentry", "worker-other",
                                  allowed_task_kinds=[], portable_candidates=[portable]),
                                  inventory={"tasks":[]})
        self.assertEqual(recovered["mother_problem_id"], "B")
        self.assertEqual(recovered["execution_mode"], "PORTABLE")
        self.assertEqual(recovered["diagnostics"]["deferred_lower_service_groups"], [])

    def test_review_only_candidate_not_offered_but_ordinary_frozen_remains(self):
        inventory = copy.deepcopy(self.inventory)
        b = next(t for t in inventory["tasks"] if t["task_id"] == "B0")
        c = next(t for t in inventory["tasks"] if t["task_id"] == "C0")
        b.update(state="FROZEN_RETURN", evidence_status="LEGACY_FROZEN_RETURN_PENDING_DRIVER_REVIEW")
        c.update(state="FROZEN_RETURN", review_required_for_research_continuation=False)
        inventory["tasks"] = [b,c]
        plan = self.calculate("reserve", self.request(), inventory=inventory)
        self.assertEqual(plan["exact_task_id"], "C0")
        self.assertEqual(plan["diagnostics"]["review_only_tasks"], ["B0"])
        inventory["tasks"] = [b]
        none = self.calculate("reserve", self.request(), inventory=inventory)
        self.assertEqual(none["next_action"], "NO_SLOT_FOR_ROLE_FIND_AUTHORIZED_FRONTIER")
        self.assertFalse(none["commit_required"])

    def test_compact_inventory_review_routing_is_bound_to_publication(self):
        task = next(t for t in self.inventory["tasks"] if t["task_id"] == "B0")
        task.update(state="FROZEN_RETURN", continuation={"required_role": "RESEARCHER"})
        inventory = {"tasks": [task]}
        request = self.request()
        # This is a reservation made before the shared map recorded the freeze.
        reserved = self.commit("reserve", request, inventory=inventory)
        self.assertEqual("B0", reserved["exact_task_id"])
        assignment = self.mapping["task_assignments"]["B0"]
        assignment["review_only_publication_id"] = task["publication_id"]
        remaining = self.request("another-run", "another-worker")
        denied = self.calculate("reserve", remaining, inventory=inventory)
        self.assertEqual(["B0"], denied["diagnostics"]["review_only_tasks"])
        self.assertFalse(denied["commit_required"])
        start = {**request, "reservation_cas_verified": True, "execution": {
            "mode": "CANONICAL_TASK", "task_id": "B0", "publication_id": task["publication_id"],
            "authorization_receipt_ref": "test:given-receipt"}}
        self.calculate("start", start, expect_error="review-only publication")

        portable = {"mother_problem_id": "B", "frontier_ref": "test:independent-frontier",
                    "source_permission_ref": "test:portable-authority", "author_ref": "test:author"}
        review = {"mother_problem_id": "B", "result_ref": "test:frozen-result",
                  "driver_authorization_receipt_ref": "test:driver-authority", "author_ref": "test:driver"}
        for mode, field, evidence in (("PORTABLE", "portable_candidates", portable),
                                      ("REVIEW", "review_candidates", review)):
            candidate = {**remaining, field: [evidence]}
            if mode == "REVIEW":
                candidate.update(worker_role="RESEARCH_DRIVER", source_role="RESEARCH_DRIVER")
            plan = self.calculate("reserve", candidate, inventory=inventory)
            self.assertEqual(mode, plan["execution_mode"])
            self.assertEqual("B", plan["mother_problem_id"])
            self.assertFalse(plan["execution_authorized"])

        task["publication_id"] = "PUB-B0-SUCCESSOR"
        stale = self.calculate("reserve", remaining, inventory=inventory)
        self.assertEqual(["B0"], stale["diagnostics"]["stale_mapping_tasks"])
        assignment["publication_id"] = task["publication_id"]
        successor = self.calculate("reserve", remaining, inventory=inventory)
        self.assertEqual("B0", successor["exact_task_id"])
        self.assertEqual("CANONICAL_TASK", successor["execution_mode"])
        self.assertEqual([], successor["diagnostics"]["review_only_tasks"])

    def test_review_only_map_marker_does_not_rewrite_started_slot(self):
        task = next(t for t in self.inventory["tasks"] if t["task_id"] == "B0")
        request = self.request()
        reserved = self.commit("reserve", request, inventory={"tasks": [task]})
        _, started = self.start(request, reserved)
        self.mapping["task_assignments"]["B0"]["review_only_publication_id"] = task["publication_id"]
        retry = self.calculate("start", started)
        self.assertEqual("STARTED", retry["state"])
        self.assertFalse(retry["commit_required"])

    def test_source_blocking_is_explicit_and_reentry_keeps_debt(self):
        mapping = copy.deepcopy(self.mapping)
        for group in mapping["groups"]:
            if group["mother_problem_id"] in {"B","C"}:
                group.update(available_for_budget=False,availability_reason="verified dependency blocked",
                             evidence=["test:exact-current-source-block"],recheck_after="2026-12-01T03:00:00Z")
        req = self.request()
        reserved = self.commit("reserve",req,mapping=mapping)
        self.assertEqual(reserved["mother_problem_id"],"A")
        _, start_req = self.start(req,reserved)
        self.finish(start_req)
        reopened = self.calculate("reserve",self.request("new-after-reopen"))
        self.assertIn(reopened["mother_problem_id"],["B","C"])
        bad = copy.deepcopy(mapping)
        del bad["groups"][1]["evidence"]
        self.calculate("reserve",self.request("bad-map"),mapping=bad,expect_error="source evidence")

    def test_role_and_publication_mapping_do_not_bypass_native_gates(self):
        inventory = copy.deepcopy(self.inventory)
        for task in inventory["tasks"]:
            task["continuation"]["required_role"] = "RESEARCH_DRIVER"
        refused = self.calculate("reserve",self.request(),inventory=inventory)
        self.assertFalse(refused["commit_required"])
        self.assertEqual(len(refused["diagnostics"]["role_mismatch_tasks"]),10)
        inventory = copy.deepcopy(self.inventory)
        for task in inventory["tasks"]:
            task["publication_id"] = "NEW-UNMAPPED-PUBLICATION"
        refused = self.calculate("reserve",self.request(),inventory=inventory)
        self.assertEqual(len(refused["diagnostics"]["stale_mapping_tasks"]),10)
        self.assertFalse(refused["execution_authorized"])

    def test_source_advice_selects_across_work_modes_after_unchanged_mother_draw(self):
        request = self.request()
        original = self.calculate("reserve", request)
        group = original["mother_problem_id"]
        portable = {"mother_problem_id": group, "frontier_ref": "test:bounded-reproduction",
                    "source_permission_ref": "test:portable-permission", "author_ref": "test:actual-author"}
        review = {"mother_problem_id": group, "result_ref": "test:submitted-result",
                  "driver_authorization_receipt_ref": "test:driver-receipt", "author_ref": "test:actual-driver"}
        request.update(portable_candidates=[portable], review_candidates=[review])
        # Merely supplying more modes keeps the original default decision and bytes.
        self.assertEqual(original, self.calculate("reserve", request))
        selectors = [{"mode": "REVIEW", "result_ref": review["result_ref"]},
                     {"mode": "PORTABLE", "frontier_ref": portable["frontier_ref"]},
                     {"mode": "CANONICAL_TASK", "task_id": original["exact_task_id"],
                      "publication_id": "PUB-" + original["exact_task_id"]}]
        for index, selector in enumerate(selectors):
            with self.subTest(mode=selector["mode"]):
                advice = self.preference(group, selector, *selectors[:index], *selectors[index + 1:])
                result = self.calculate("reserve", {**request, "within_mother_preferences": [advice]})
                self.assertEqual(result["execution_mode"], selector["mode"])
                self.assertEqual(result["mother_problem_id"], group)
                self.assertEqual(result["ledger_after"]["groups"], original["ledger_after"]["groups"])
                run = result["ledger_after"]["runs"][request["run_id"]]
                self.assertEqual(run["selection_seed"], request["selection_seed"])
                self.assertEqual(run["nominal_seconds"], 600)
                self.assertEqual(run["selection"]["selection"]["strategy_ref"], advice["strategy_ref"])
                self.assertEqual(run["selection"]["selection"]["rationale"], advice["rationale"])
                self.assertEqual(result["diagnostics"]["within_mother_preference"]["status"], "APPLIED")
                self.assertFalse(result["execution_authorized"])
                self.assertFalse(result["selection_is_claim"])

    def test_irrelevant_advice_and_nonexistent_work_cannot_change_mother_or_create_candidate(self):
        request = self.request()
        original = self.calculate("reserve", request)
        group = original["mother_problem_id"]
        other = next(g for g in ["A", "B", "C"] if g != group)
        advice = self.preference(other, {"mode": "CANONICAL_TASK", "task_id": other + "0", "publication_id": "PUB-" + other + "0"})
        self.assertEqual(original, self.calculate("reserve", {**request, "within_mother_preferences": [advice]}))
        self.assertEqual(original, self.calculate("reserve", {**request, "within_mother_preferences": []}))
        fabricated = self.preference(group, {"mode": "REVIEW", "result_ref": "test:not-a-candidate"},
                                    {"mode": "CANONICAL_TASK", "task_id": other + "0", "publication_id": "PUB-" + other + "0"})
        result = self.calculate("reserve", {**request, "within_mother_preferences": [fabricated]})
        self.assertEqual(result["ledger_after_text"], original["ledger_after_text"])
        self.assertEqual(result["diagnostics"]["within_mother_preference"]["status"], "FALLBACK_NO_UNIQUE_MATCH")
        empty = self.calculate("reserve", {**request, "within_mother_preferences": [fabricated]}, inventory={"tasks": []})
        self.assertFalse(empty["commit_required"])
        self.assertEqual(empty["next_action"], "NO_SLOT_FOR_ROLE_FIND_AUTHORIZED_FRONTIER")

    def test_advice_skips_stale_publications_and_source_ineligible_tasks(self):
        inventory = copy.deepcopy(self.inventory)
        inventory["tasks"] = [t for t in inventory["tasks"] if t["task_id"].startswith("A")]
        tasks = inventory["tasks"]
        tasks[0]["dispatch_state"] = "OWNED"
        tasks[1]["continuation"]["required_role"] = "RESEARCH_DRIVER"
        tasks[2]["review_required_for_research_continuation"] = True
        tasks[3]["publication_id"] = "NEW-UNMAPPED-PUBLICATION"
        selectors = [{"mode": "CANONICAL_TASK", "task_id": "A" + str(i), "publication_id": "PUB-A" + str(i)} for i in range(4)]
        selectors += [{"mode": "CANONICAL_TASK", "task_id": "A4", "publication_id": "OLD-PUB-A4"},
                      {"mode": "CANONICAL_TASK", "task_id": "A4", "publication_id": "PUB-A4"}]
        request = self.request(within_mother_preferences=[self.preference("A", *selectors)])
        result = self.calculate("reserve", request, inventory=inventory)
        self.assertEqual(result["exact_task_id"], "A4")
        self.assertEqual(result["diagnostics"]["within_mother_preference"]["preference_index"], 5)
        self.assertEqual(result["diagnostics"]["role_mismatch_tasks"], ["A1"])
        self.assertEqual(result["diagnostics"]["review_only_tasks"], ["A2"])
        self.assertEqual(result["diagnostics"]["stale_mapping_tasks"], ["A3"])

    def test_invalid_or_ambiguous_optional_advice_falls_back_without_blocking_research(self):
        request = self.request()
        original = self.calculate("reserve", request)
        group = original["mother_problem_id"]
        selector = {"mode": "CANONICAL_TASK", "task_id": original["exact_task_id"],
                    "publication_id": "PUB-" + original["exact_task_id"]}
        valid = self.preference(group, selector)
        cases = [(None, "FALLBACK_INVALID_ADVICE"),
                 ({group: valid}, "FALLBACK_INVALID_ADVICE"),
                 ([{**valid, "strategy_ref": "  "}], "FALLBACK_INVALID_ADVICE"),
                 ([{**valid, "preferred_work": "REVIEW"}], "FALLBACK_INVALID_ADVICE"),
                 ([{**valid, "preferred_work": [None, {}, {"mode": "CANONICAL_TASK", "task_id": original["exact_task_id"]}]}], "FALLBACK_NO_UNIQUE_MATCH"),
                 ([valid, valid], "FALLBACK_AMBIGUOUS_ADVICE")]
        for preferences, status in cases:
            with self.subTest(preferences=preferences):
                result = self.calculate("reserve", {**request, "within_mother_preferences": preferences})
                self.assertEqual(result["ledger_after_text"], original["ledger_after_text"])
                self.assertEqual(result["diagnostics"]["within_mother_preference"]["status"], status)

    def test_ambiguous_candidate_reference_advances_to_next_exact_preference(self):
        request = self.request()
        group = self.calculate("reserve", request)["mother_problem_id"]
        reviews = [{"mother_problem_id": group, "result_ref": "test:same-result",
                    "driver_authorization_receipt_ref": "test:driver-" + str(i), "author_ref": "test:driver"} for i in range(2)]
        portable = {"mother_problem_id": group, "frontier_ref": "test:unique-frontier",
                    "source_permission_ref": "test:portable-permission", "author_ref": "test:author"}
        advice = self.preference(group, {"mode": "REVIEW", "result_ref": "test:same-result"},
                                 {"mode": "PORTABLE", "frontier_ref": portable["frontier_ref"]})
        result = self.calculate("reserve", {**request, "review_candidates": reviews, "portable_candidates": [portable],
                                            "within_mother_preferences": [advice]})
        self.assertEqual(result["execution_mode"], "PORTABLE")
        self.assertEqual(result["diagnostics"]["within_mother_preference"]["preference_index"], 1)

    def test_advice_retry_keeps_original_choice_and_start_still_needs_same_mother_authorization(self):
        request = self.request()
        group = self.calculate("reserve", request)["mother_problem_id"]
        portable = {"mother_problem_id": group, "frontier_ref": "test:bounded-frontier",
                    "source_permission_ref": "test:portable-permission", "author_ref": "test:author"}
        advice = self.preference(group, {"mode": "PORTABLE", "frontier_ref": portable["frontier_ref"]})
        request.update(portable_candidates=[portable], within_mother_preferences=[advice])
        reserved = self.commit("reserve", request)
        retry = self.calculate("reserve", {**request, "within_mother_preferences": None, "portable_candidates": []})
        self.assertFalse(retry["commit_required"])
        self.assertEqual(retry["execution_mode"], "PORTABLE")
        self.assertEqual(retry["ledger_after_text"], reserved["ledger_after_text"])
        other = next(g for g in ["A", "B", "C"] if g != group)
        self.calculate("start", {**request, "reservation_cas_verified": True,
                                 "execution": {**portable, "mode": "PORTABLE", "mother_problem_id": other}},
                       expect_error="portable execution must belong")
        self.calculate("start", {**request, "reservation_cas_verified": True,
                                 "execution": {"mode": "CANONICAL_TASK", "task_id": group + "0", "publication_id": "PUB-" + group + "0"}},
                       expect_error="genuine current native authorization receipt")
        execution = {**portable, "mode": "PORTABLE"}
        started = self.commit("start", {**request, "reservation_cas_verified": True, "execution": execution})
        self.assertEqual(started["state"], "STARTED")
        self.assertEqual(sum(g["inflight_slots"] for g in self.server.ledger["groups"].values()), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)

