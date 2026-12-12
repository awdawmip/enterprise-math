"""One immutable review can retain a superseded Task destination explicitly."""
from contextlib import ExitStack
import copy
import hashlib
import json
from pathlib import Path
import shutil
import unittest
from unittest import mock

import research_driver_followup as impl
from control_plane import research_driver_followup_transaction as tx
from tests import test_followup_current_publisher as fixture
from tools import research_taskbook, research_task_records as tasks

BASE = Path(__file__).resolve().parents[1]
TASK = "RS-NATIVE-FILAMENT-POSTAUDIT-HYPERBOLA-JOUKOWSKI-EXTERNAL-PRIOR-ART-AUDIT"
OLD, CURRENT = "TP2-39ACFC69F85D8661CFBF", "TP2-0B9541A191FE5231A19B"
AT = "2026-12-12T07:45:00+00:00"


def continuation(pid=CURRENT):
    return {"publication_id": pid, "rationale": "Same bounded question after authority rebind.",
            "evidence_refs": [f"{TASK}/{OLD}", f"{TASK}/{pid}"]}


class SingleReviewSuccession(unittest.TestCase):
    """Use the real two publications and taskbooks with the isolated DA fixture."""

    def setUp(self):
        self.f = fixture.CurrentPublisherBindingTests()
        self.f.setUp()
        self.addCleanup(self.f.tearDown)
        self.root = self.f.root
        self.pubs = {}
        for pid in (OLD, CURRENT):
            ref = Path("research_task_records") / TASK / f"{pid}.json"
            raw = json.loads((BASE / ref).read_text(encoding="utf-8"))
            self.pubs[pid] = raw
            for rel in (ref, raw["taskbook_path"]):
                path = self.root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(BASE / rel, path)
        self.review = self.f.review
        self.review.update(record_schema=impl.result_impl.REVIEW_SCHEMA,
                           task_id="RS-OLD", publication_id="TP2-OLD",
                           destination_class="FOLLOWUP_TASK",
                           destination_ref_or_none=f"{TASK}/{OLD}")
        self.save_review()
        row = {"task_id": TASK, "publication_id": OLD, "task_role": "INTEGRATION_OR_TOOL_HARVEST"}
        self.spec = {"decision": impl.EXISTING_TASK_DECISION, "tasks": [],
                     "existing_task_publications": [row],
                     "current_destination_continuation": continuation()}
        self.heads = {TASK: self.pubs[CURRENT], "RS-OLD": {"publication_id": "TP2-OLD"}}
        self.parent = self.pubs[OLD]["parent_objective_id"]
        stack = ExitStack()
        self.addCleanup(stack.close)
        for patch in (
            mock.patch.object(impl, "review_requires_followup", return_value=True),
            mock.patch.object(impl, "_source_parent_objective", return_value=self.parent),
            mock.patch.object(tasks, "current_records", side_effect=lambda root: self.heads),
            mock.patch.object(tx, "_candidate_post_audit", side_effect=self.postcheck),
        ):
            stack.enter_context(patch)

    def save_review(self):
        fixture.write_json(self.root / self.review["_review_path"],
                           {k: v for k, v in self.review.items() if not k.startswith("_")})

    def postcheck(self, packet, root, **kw):
        tx._validate_packet_candidate(packet, root, persisted=True)
        return []

    def create(self, *, authorized=True):
        publisher = {"publishing_driver_id": fixture.CURRENT, "publisher_session_id": fixture.SESSION}
        return tx.materialize(review_id="DR-OLD", spec=self.spec, root=self.root, created_at=AT,
                              **(publisher if authorized else {}))

    def files(self):
        return {p.relative_to(self.root).as_posix(): p.read_bytes()
                for p in self.root.rglob("*") if p.is_file()}

    def rejected(self, pattern=".*", **kw):
        before = self.files()
        with self.assertRaisesRegex((impl.DriverFollowupError, tx.DriverFollowupTransactionError), pattern):
            self.create(**kw)
        self.assertEqual(before, self.files())

    def path(self, pid):
        return self.root / "research_task_records" / TASK / f"{pid}.json"

    def test_operational_publication_uses_separate_explicit_pin(self):
        # Older, pre-typed immutable reviews have no authority-kind field.
        del self.review["review_authority_kind"]
        self.save_review()
        before = self.files()
        v = self.create()
        self.assertEqual(self.files().keys() - before.keys(), {v["record_path"]})
        self.assertTrue(all((self.root / p).read_bytes() == x for p, x in before.items()))
        self.assertEqual(v["task_publications"], [])
        self.assertEqual(v["existing_task_publications"], self.spec["existing_task_publications"])
        self.assertEqual(v["current_destination_continuation"], continuation())
        self.assertEqual([row["publication_id"] for row in v["existing_task_pins"]], [OLD, CURRENT])
        self.assertEqual(v["driver_id"], fixture.ORIGINAL)
        self.assertEqual(v["materialization_publisher"]["driver_id"], fixture.CURRENT)
        self.assertEqual(v["packet_id"], impl.packet_id(
            "DR-OLD", impl.EXISTING_TASK_DECISION, [OLD], continuation_publication_id=CURRENT))
        self.assertNotEqual(v["packet_id"], impl.packet_id("DR-OLD", impl.EXISTING_TASK_DECISION, [OLD]))
        for flag in ("task_completion_granted", "parent_completion_granted", "parent_final_granted",
                     "working_truth_granted", "canonical_promotion_granted", "foundation_authority_granted"):
            self.assertIs(v[flag], False)
        impl.validate_packet(v, self.root, current_publication_required=True)
        self.heads[TASK] = {"publication_id": "TP2-LATER"}
        impl.validate_packet(v, self.root)  # frozen historical routing remains exactly pinned
        with self.assertRaisesRegex(impl.DriverFollowupError, "operational"):
            impl.validate_packet(v, self.root, current_publication_required=True)

    def test_original_unchanged_binding_retains_identity(self):
        self.heads[TASK] = self.pubs[OLD]
        del self.spec["current_destination_continuation"]
        v = self.create()
        self.assertEqual(v["packet_id"], impl.packet_id("DR-OLD", impl.EXISTING_TASK_DECISION, [OLD]))
        self.assertEqual(len(v["existing_task_pins"]), 1)
        self.assertNotIn("current_destination_continuation", v)

    def test_explicit_packet_correction_keeps_old_bytes_and_one_head(self):
        previous = {"schema": impl.SCHEMA, "policy": impl.POLICY, "review_id": "DR-OLD",
                    "packet_id": "DFU-OLD-MISMATCH", "decision": "TASK_SET_PUBLISHED",
                    "result_id": "RR-OLD", "task_id": "RS-OLD", "source_publication_id": "TP2-OLD",
                    "driver_id": fixture.ORIGINAL, "created_at": fixture.CREATED}
        path = self.root / "research_driver_followups/DR-OLD/DFU-OLD-MISMATCH.json"
        fixture.write_json(path, previous)
        original = path.read_bytes()
        self.rejected("existing review/packet identity")
        self.spec["supersedes_followup_packet_id"] = previous["packet_id"]
        v = self.create()
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(v["supersedes_followup_packet"]["record_sha256"],
                         "sha256:" + hashlib.sha256(original).hexdigest())
        self.assertEqual(impl.packet_map(self.root)["DR-OLD"]["packet_id"], v["packet_id"])
        self.rejected("must explicitly name")
        path.write_bytes(original + b"\n")
        with self.assertRaisesRegex(impl.DriverFollowupError, "drift"):
            impl.validate_packet(v, self.root)

    def test_never_advance_implicitly_or_replace_original_reference(self):
        self.rejected("authenticated current publisher", authorized=False)
        self.spec["current_destination_continuation"] = None
        self.rejected("operational")
        self.spec["current_destination_continuation"] = continuation()
        self.spec["existing_task_publications"][0]["publication_id"] = CURRENT
        self.rejected("later publication|exact accepted")

    def test_rejects_missing_evidence_and_cross_mode_requests(self):
        for delta in ({"rationale": " "}, {"evidence_refs": []}, {"evidence_refs": [f"{TASK}/{CURRENT}"]},
                      {"evidence_refs": [f"{TASK}/{OLD}"] * 2}, {"extra": 0}, {"publication_id": OLD},
                      {"publication_id": "../other"}, {"publication_id": "TP2-OTHER"}):
            with self.subTest(delta=delta):
                self.spec["current_destination_continuation"] = {**continuation(), **delta}
                self.rejected()
        self.spec["current_destination_continuation"] = continuation()
        for field, val in (("tasks", [{"task_id": "RS-NEW"}]), ("terminal_scope", "TASK"),
                           ("portfolio_continuation", {})):
            with self.subTest(field=field):
                self.spec[field] = val
                self.rejected()
                del self.spec[field]
        self.review["review_authority_kind"] = "REVIEW_SYNTHESIS"
        self.save_review()
        self.rejected("immutable|operational ACCEPTED")

    def test_detect_stale_source_and_destination(self):
        for key in (TASK, "RS-OLD"):
            with self.subTest(key=key):
                original = self.heads.pop(key)
                self.rejected("operational|current reviewed")
                self.heads[key] = original

    def test_invalid_supersession_is_rejected(self):
        pub = self.pubs[CURRENT]
        for field, value in (
            ("supersedes_publication_id", CURRENT), ("supersedes_publication_id", "TP2-NONE"),
            ("supersedes_publication_id", None), ("publication_generation", 4),
            ("publication_generation", True), ("published_at", "2026-12-20T00:00:00Z"),
            ("published_at", "2026-08-26T00:00:00Z"), ("publisher_role", "RESEARCHER"),
            ("owner", "different-owner"), ("task_lineage", "INTEGRATION"), ("record_state", "INACTIVE"),
            ("frontier", "a different target"), ("next_action", "new task"), ("parent_objective_id", "PO-X"),
            ("canonical_promotion_granted", True), ("migration_source", {"source_publication_id": "TP2-X"}),
        ):
            with self.subTest(field=field, value=value):
                fixture.write_json(self.path(CURRENT), {**pub, field: value})
                self.rejected()
        # A cycle is also invalid without documentary migration metadata.
        fixture.write_json(self.path(CURRENT), {**pub, "supersedes_publication_id": CURRENT,
                                               "migration_source": None})
        self.rejected("cycle|record and taskbook")

    def third(self, *, change_text=False):
        current = self.pubs[CURRENT]
        meta, body = research_taskbook.split_taskbook((self.root / current["taskbook_path"]).read_text())
        meta.pop("migration_source")
        if change_text:
            body += "Different question.\n"
        rel = "research_tasks/THIRD.md"
        book = self.root / rel
        book.write_text(research_taskbook.render_taskbook(meta, body), encoding="utf-8")
        blob = tasks.taskbook_blob(book)
        pid = tasks.publication_id(TASK, blob, fixture.CURRENT, self.parent)
        third = {**current, "publication_id": pid, "publication_generation": 3,
                 "published_at": "2026-11-20T00:00:00Z", "supersedes_publication_id": CURRENT,
                 "publisher_id": fixture.CURRENT, "taskbook_path": rel, "taskbook_blob_sha1": blob,
                 "migration_source": None}
        fixture.write_json(self.path(pid), third)
        self.heads[TASK] = third
        self.spec["current_destination_continuation"] = continuation(pid)
        return pid

    def test_fresh_publication_with_matching_record_fields_cannot_change_the_body(self):
        self.third(change_text=True)
        self.rejected("body")

    def test_rejects_wrong_successor_identity_despite_matching_taskbook_blob(self):
        fixture.write_json(self.path(CURRENT), {**self.pubs[CURRENT], "publisher_id": fixture.CURRENT})
        self.rejected("identity does not bind")

    def test_intermediate_raw_record_and_taskbook_are_pinned(self):
        third_id = self.third()
        v = self.create()
        self.assertEqual([r["publication_id"] for r in v["existing_task_pins"]], [OLD, CURRENT, third_id])
        for action in ("omit", "digest"):
            clone = copy.deepcopy(v)
            if action == "omit":
                del clone["existing_task_pins"][1]
            else:
                clone["existing_task_pins"][1]["record_sha256"] = "sha256:" + "0" * 64
            with self.assertRaisesRegex(impl.DriverFollowupError, "pin drift"):
                impl.validate_packet(clone, self.root)
        for path in (self.path(CURRENT), self.root / self.pubs[OLD]["taskbook_path"],
                     self.root / self.pubs[CURRENT]["taskbook_path"]):
            with self.subTest(path=path):
                b = path.read_bytes()
                path.write_bytes(b + b"\n")
                with self.assertRaisesRegex(impl.DriverFollowupError, "drift"):
                    impl.validate_packet(v, self.root)
                path.write_bytes(b)

    def test_head_race_during_commit_rolls_back_only_new_packet(self):
        def change_head(packet, root, **kw):
            self.heads[TASK] = {"publication_id": "TP2-NEWER"}
            return self.postcheck(packet, root, **kw)
        with mock.patch.object(tx, "_candidate_post_audit", side_effect=change_head):
            self.rejected("operational")
