"""Operational routing consumes the complete existing evidence, including both checks."""
from hashlib import sha256
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import research_operational_publications as operational
import research_parallel_evidence as evidence
from tests.publication_forks_fixture import historical_registry


ROOT = Path(__file__).resolve().parents[1]
Q29 = "RS-P000-PHILOSOPHY-FIRST-RETURN-PROFILE-1WL-N13-COLLISION-FRONTIER"
RESULT = "RR-FB1330BF11DA90424B65"


class PublicationContinuity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.intakes = evidence.intakes(ROOT)
        cls.references = evidence.reference_passes(ROOT)
        cls.syntheses = operational.synthesis_map(ROOT)
        cls.heads = operational.publication_heads(ROOT)
        cls.rows = operational.resolution_map(ROOT)
        cls.old = historical_registry()["quarantines"]

    def test_exact_heads_unchanged_and_all_checks_disclosed(self):
        self.assertEqual(5, len(self.old))
        self.assertEqual(12, sum(len(q["publication_ids"]) for q in self.old))
        for previous in self.old:
            task = previous["task_id"]
            with self.subTest(task=task):
                row = self.rows[task]
                ids = sorted(previous["publication_ids"])
                self.assertIsNone(previous["operational_publication_id"])
                self.assertEqual(ids, sorted(p["publication_id"] for p in self.heads[task]))
                self.assertEqual(ids, sorted(row["retained_parallel_publication_ids"]))
                intake = self.intakes[row["parallel_intake_id"]]
                state = evidence.intake_state(intake, ROOT)
                synthesis = state["synthesis"]
                self.assertEqual(row["parallel_synthesis_id"], synthesis["synthesis_id"])
                self.assertEqual(synthesis["operational_publication_id"], row["operational_publication_id"])
                self.assertEqual(ids, sorted(synthesis["publication_ids"]))
                self.assertEqual([RESULT] if task == Q29 else [], synthesis["result_ids"])
                digest = evidence.evidence_hash(ids, synthesis["result_ids"])
                self.assertEqual(digest, row["evidence_set_sha256"])
                self.assertEqual(digest, synthesis["evidence_set_sha256"])
                checks = self.references[intake["intake_id"]]
                self.assertEqual({r["pass_id"] for r in checks}, set(synthesis["reference_pass_ids"]))
                self.assertEqual({1, 2}, {r["pass_number"] for r in checks})
                self.assertEqual({"SHARED_CONTROL_CONTEXT_DISCLOSED"},
                                 {r["independence_status"] for r in checks})
                self.assertEqual(len({r["reviewer_id"] for r in checks}) == 1,
                                 row["reference_process"]["same_reviewer"])
                for field in ("working_truth_granted", "foundation_authority_granted",
                              "canonical_promotion_granted", "successor_triggered", "parent_closure_granted"):
                    self.assertIs(row[field], False)

    def test_later_reference_invalidates_selection_until_resynthesized(self):
        for previous in self.old:
            task = previous["task_id"]
            row = self.rows[task]
            iid = row["parallel_intake_id"]
            refs = self.references[iid]
            extra = dict(refs[0], pass_id="RP-TEST-NEW-REFERENCE", pass_number=3)
            changed = {**self.references, iid: [*refs, extra]}
            with self.subTest(task=task), patch.object(evidence, "reference_passes", return_value=changed):
                state = evidence.intake_state(self.intakes[iid], ROOT)
                self.assertIsNone(state["synthesis"])
                self.assertIn(row["parallel_synthesis_id"], state["stale_synthesis_ids"])
                with self.assertRaisesRegex(operational.OperationalPublicationError, "current reference"):
                    operational._normalized_resolution(
                        task, row, set(previous["publication_ids"]), self.syntheses, ROOT
                    )

    def test_n13_result_is_not_reassigned_or_granted_again(self):
        row = self.rows[Q29]
        intake = self.intakes[row["parallel_intake_id"]]
        synthesis = self.syntheses[row["parallel_synthesis_id"]]
        self.assertIs(synthesis["task_terminal"], False)
        self.assertTrue(intake["dispatch_authority_unchanged"])
        result = evidence.results(ROOT)[RESULT]
        self.assertEqual("TP2-2BB590EA80230A7A7D4C", result["publication_id"])
        self.assertEqual(result["publication_id"], row["operational_publication_id"])
        self.assertEqual("ER-B045187F5EDFF39075A8", result["execution_record_id"])
        self.assertEqual("EM-P000Q29N13-6C1B4E", result["researcher_id"])
        self.assertNotEqual(result["researcher_id"], row["driver_id"])
        self.assertEqual({"DR-EB92CA0A4ACC645F494D"},
                         {r["review_id"] for r in evidence.result_reviews(ROOT)[RESULT]})
        for pin in intake["source_pins"]:
            with self.subTest(path=pin["path"]):
                raw = (ROOT / pin["path"]).read_bytes()
                self.assertEqual(len(raw), pin["bytes"])
                self.assertEqual(sha256(raw).hexdigest(), pin["sha256"])
        refs = evidence._validated_pass_map(intake, self.references[intake["intake_id"]])
        for change in (dict(result_ids=[]), dict(reference_pass_ids=list(refs)[:1]),
                       dict(publication_ids=[result["publication_id"]])):
            with self.subTest(change=change), self.assertRaises(evidence.ParallelEvidenceError):
                evidence._validate_synthesis(dict(synthesis, **change), intake, refs,
                                             require_current_references=True)


if __name__ == "__main__":
    unittest.main()
