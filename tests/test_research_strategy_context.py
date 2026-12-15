"""Actual route bodies and new author evidence cannot rewrite frozen science."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from control_plane import research_strategy_context as context


ROOT = Path(__file__).resolve().parents[1]
MOTHER = "COHERENT_BRC_WORKING_EXTENSION"
SOURCE = "a" * 40
AUTHOR_REF = "https://github.com/awdawmip/enterprise-math/blob/" + "b" * 40 + "/research_notes/cbrc_real/README.md"
STRATEGY = {
    "schema": context.STRATEGY_SCHEMA, "strategy_id": "fixture", "version": 2, "status": "ACTIVE",
    "common_guidance": ["Preserve exact hypotheses and source exposure rules."],
    "mother_routes": {
        MOTHER: {"objective": "Resolve the exact F7 half-error boundary.",
                 "critical_gap": "Old B31 obligations need comparison with the new certificate.",
                 "next_decision": "Compare hypotheses before selecting independent verification.",
                 "preferred_work_modes": ["REVIEW", "PORTABLE", "CANONICAL_TASK"],
                 "reconsider_when": ["Independent review changes the bound."], "source_refs": [AUTHOR_REF]},
        "OTHER": {"objective": "An unrelated mother objective.", "critical_gap": "Other gap."},
    },
}
ALLOCATION = {
    "source_commit": "c" * 40,
    "groups": [{"mother_problem_id": MOTHER, "group_kind": "SCIENTIFIC",
                "research_update": {"status": "AUTHOR_EVIDENCE", "at": "2026-12-12T22:56:22Z",
                                    "source": AUTHOR_REF, "summary_zh": "实值半误差首次失效半径为 128。",
                                    "service_credit": False}}],
    "task_assignments": {"T1": {"mother_problem_id": MOTHER, "status": "MAPPED", "publication_id": "P1"}},
}
TASK = {"task_id": "T1", "publication_id": "P1", "taskbook_path": "research_tasks/T1.md",
        "frontier": "Verified through B30.", "next_action": "Assemble B31."}


class ResearchStrategyContextTests(unittest.TestCase):
    def test_new_author_frontier_is_body_context_with_old_obligation_preserved(self):
        original = copy.deepcopy((STRATEGY, ALLOCATION, TASK))
        value = context.project_current_research_strategy(STRATEGY, ALLOCATION, task=TASK, source_commit=SOURCE)
        self.assertEqual("AVAILABLE", value["state"])
        self.assertEqual(STRATEGY["mother_routes"][MOTHER]["objective"], value["strategy"]["objective"])
        self.assertEqual(2, value["strategy"]["version"])
        self.assertIn("128", value["author_frontier"]["summary_zh"])
        self.assertEqual(AUTHOR_REF, value["author_frontier"]["source"])
        self.assertEqual("AUTHOR_EVIDENCE", value["author_frontier"]["status"])
        self.assertFalse(value["author_frontier"]["service_credit"])
        self.assertEqual("NOT_SUPPLIED", value["accepted_frontier"]["status"])
        self.assertEqual("Assemble B31.", value["original_task_obligation"]["next_action"])
        self.assertEqual("Verified through B30.", value["original_task_obligation"]["frontier"])
        self.assertEqual("RESOLVE_OLD_OBLIGATION_AGAINST_NEW_AUTHOR_EVIDENCE", value["comparison"]["action"])
        self.assertIn("source and exposure rules", value["comparison"]["guidance"])
        self.assertEqual(original, (STRATEGY, ALLOCATION, TASK))
        for key in ("authority_granted", "changes_mother_allocation", "mathematical_acceptance_granted", "task_completion_granted"):
            self.assertFalse(value[key])
        self.assertEqual(SOURCE, value["sources"]["allocation_map"]["source_commit"])
        self.assertNotEqual(ALLOCATION["source_commit"], value["sources"]["allocation_map"]["source_commit"])

    def test_acceptance_uses_existing_canonical_view_without_author_promotion(self):
        canonical = {"state": "TERMINAL", "result": {"result_id": "RR-X", "_record_path": "results/RR-X.json"},
                     "review": {"disposition": "PASS", "_review_path": "reviews/DR-X.json"}}
        original = copy.deepcopy(canonical)
        value = context.project_current_research_strategy(STRATEGY, ALLOCATION, task=TASK, result_state=canonical)
        self.assertEqual("PASS", value["accepted_frontier"]["review_disposition"])
        self.assertEqual("TERMINAL", value["accepted_frontier"]["recorded_state"])
        self.assertEqual("AUTHOR_EVIDENCE", value["author_frontier"]["status"])
        self.assertFalse(value["task_completion_granted"])
        self.assertEqual(original, canonical)

    def test_other_mother_never_gets_f7_route_or_frontier(self):
        value = context.project_current_research_strategy(STRATEGY, ALLOCATION, mother_problem_id="OTHER")
        self.assertEqual("An unrelated mother objective.", value["strategy"]["objective"])
        self.assertNotIn("128", json.dumps(value, ensure_ascii=False))
        self.assertEqual("NO_AUTHOR_EVIDENCE_IN_CURRENT_MAP", value["author_frontier"]["status"])
        conflicting = context.project_current_research_strategy(STRATEGY, ALLOCATION, task=TASK, mother_problem_id="OTHER")
        self.assertEqual("MOTHER_MAPPING_CONFLICT", conflicting["state"])
        self.assertNotIn("strategy", conflicting)

    def test_missing_strategy_or_missing_map_is_non_authorizing_context(self):
        without_strategy = context.project_current_research_strategy(None, ALLOCATION, task=TASK)
        self.assertEqual("STRATEGY_UNAVAILABLE", without_strategy["state"])
        self.assertEqual("AUTHOR_EVIDENCE", without_strategy["author_frontier"]["status"])
        self.assertNotIn("strategy", without_strategy)
        without_map = context.project_current_research_strategy(STRATEGY, None, task=TASK,
                                                               metadata={"parent_objective_id": MOTHER})
        self.assertEqual("AVAILABLE", without_map["state"])
        self.assertEqual("NO_AUTHOR_EVIDENCE_IN_CURRENT_MAP", without_map["author_frontier"]["status"])
        unconfigured = context.project_current_research_strategy(STRATEGY, ALLOCATION, mother_problem_id="UNKNOWN")
        self.assertEqual("NO_ROUTE_FOR_MOTHER", unconfigured["state"])
        self.assertEqual(STRATEGY["common_guidance"], unconfigured["strategy"]["common_guidance"])
        self.assertNotIn("objective", unconfigured["strategy"])
        self.assertFalse(unconfigured["authority_granted"])

    def test_stale_task_assignment_uses_current_task_mother_without_a_gate(self):
        current_task = {**TASK, "publication_id": "P2", "parent_objective_id": "OTHER"}
        value = context.project_current_research_strategy(STRATEGY, ALLOCATION, task=current_task)
        self.assertEqual("STALE_TASK_ASSIGNMENT_IGNORED", value["mother_resolution"]["status"])
        self.assertEqual("OTHER", value["mother_problem_id"])
        self.assertEqual("AVAILABLE", value["state"])
        self.assertNotIn("128", json.dumps(value, ensure_ascii=False))

    def test_only_scientific_author_update_can_enter_author_layer(self):
        changed = copy.deepcopy(ALLOCATION)
        changed["groups"][0]["research_update"]["status"] = "ACCEPTED"
        value = context.project_current_research_strategy(STRATEGY, changed, task=TASK)
        self.assertEqual("NO_AUTHOR_EVIDENCE_IN_CURRENT_MAP", value["author_frontier"]["status"])
        self.assertEqual("NOT_SUPPLIED", value["accepted_frontier"]["status"])
        changed["groups"][0]["current_research_update"] = copy.deepcopy(ALLOCATION["groups"][0]["research_update"])
        value = context.project_current_research_strategy(STRATEGY, changed, task=TASK)
        self.assertTrue(value["author_frontier"]["map_pointer"].endswith("/current_research_update"))

    def test_source_firewall_and_free_phase_a_do_not_read_strategy_or_map(self):
        for kwargs, state in (({"restricted": True}, "WITHHELD_BY_SCIENTIFIC_SOURCE_FIREWALL"),
                              ({"free_phase_a": True}, "WITHHELD_FOR_FREE_PHASE_A"),
                              ({"metadata": {"role": "FREE", "phase": "PHASE_A"}}, "WITHHELD_FOR_FREE_PHASE_A")):
            with self.subTest(kwargs=kwargs), mock.patch.object(Path, "read_text", side_effect=AssertionError("source exposure")):
                value = context.load_current_research_strategy(root=ROOT, task=TASK, **kwargs)
            self.assertEqual(state, value["state"])
            self.assertNotIn("strategy", value)
            self.assertNotIn("author_frontier", value)
        with mock.patch.object(Path, "read_text", side_effect=AssertionError("unsolicited agenda read")):
            self.assertEqual("NO_MOTHER_SELECTED", context.load_current_research_strategy(root=ROOT)["state"])

    def test_cli_emits_actual_body_and_marks_unpinned_context_honestly(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for path, value in ((context.STRATEGY_PATH, STRATEGY), (context.MAP_PATH, ALLOCATION)):
                output = root / path
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text(json.dumps(value))
            result = subprocess.run([sys.executable, str(ROOT / "control_plane/research_strategy_context.py"),
                                     "--root", str(root), "--task-id", "T1", "--json"],
                                    text=True, capture_output=True, check=False)
        self.assertEqual(0, result.returncode, result.stderr)
        value = json.loads(result.stdout)
        self.assertEqual("AVAILABLE", value["state"])
        self.assertEqual(STRATEGY["mother_routes"][MOTHER]["critical_gap"], value["strategy"]["critical_gap"])
        self.assertEqual("UNPINNED_CALLER_CONTEXT", value["sources"]["strategy"]["pin_origin"])
        self.assertIsNone(value["sources"]["strategy"]["source_commit"])


if __name__ == "__main__":
    unittest.main()
