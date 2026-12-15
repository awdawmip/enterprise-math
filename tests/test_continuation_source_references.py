"""Historical Source references remain exact read candidates, never current work."""
import hashlib
import json
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

import control_plane
from control_plane import research_continuation as continuation


OLD_COMMIT = "900dc3caaea4373ec81e7f58d4856210d662c1be"
OLD_PATH = "research_notes/driver/2026-11-22_f7_r493_bounded_gauge_rigidity_and_single_sample_uniqueness.md"
OLD_REF = OLD_COMMIT + ":" + OLD_PATH
CURRENT = "a" * 40


class SourceReferenceTests(unittest.TestCase):
    def candidate(self, ref):
        return continuation._fixed_source_candidate(ref, "CURRENT_TASKBOOK_DECLARED_INPUT")

    def test_real_f7_commit_path_and_existing_spellings_resolve_identically(self):
        expected = {"repository": continuation.REPOSITORY, "source_commit": OLD_COMMIT,
                    "path": OLD_PATH, "verification": "PENDING_IMMUTABLE_READBACK",
                    "provenance": "CURRENT_TASKBOOK_DECLARED_INPUT"}
        for ref in (OLD_REF, OLD_PATH + "@" + OLD_COMMIT,
                    "https://github.com/awdawmip/enterprise-math/blob/" + OLD_COMMIT + "/" + OLD_PATH,
                    {"commit": OLD_COMMIT, "path": OLD_PATH},
                    {"source_commit": OLD_COMMIT, "path": OLD_PATH}, {"ref": OLD_REF}):
            with self.subTest(ref=ref):
                self.assertEqual(expected, self.candidate(ref))

    def test_url_decoding_keeps_the_named_commit_and_file(self):
        candidate = self.candidate("https://github.com/awdawmip/enterprise-math/blob/"
                                   + OLD_COMMIT + "/research_notes/a%20b.md#L2-L3")
        self.assertEqual(OLD_COMMIT, candidate["source_commit"])
        self.assertEqual("research_notes/a b.md", candidate["path"])

    def test_mutable_refs_blob_ids_and_wrong_repository_are_not_commit_inputs(self):
        invalid = ("main:" + OLD_PATH, OLD_COMMIT[:12] + ":" + OLD_PATH,
                   OLD_PATH + "@main", OLD_PATH + "#blob=" + OLD_COMMIT,
                   continuation.REPOSITORY + "@" + OLD_COMMIT,
                   "https://github.com/awdawmip/enterprise-math/blob/main/" + OLD_PATH,
                   "https://github.com/other/repo/blob/" + OLD_COMMIT + "/" + OLD_PATH,
                   {"repository": "other/repo", "commit": OLD_COMMIT, "path": OLD_PATH},
                   {"commit": OLD_COMMIT, "source_commit": CURRENT, "path": OLD_PATH})
        for ref in invalid:
            with self.subTest(ref=ref):
                self.assertIsNone(self.candidate(ref))

    def test_unsafe_paths_and_malformed_urls_are_rejected_without_normalization(self):
        for path in ("../x.md", "/x.md", "notes/../x.md", "notes/./x.md", "notes//x.md",
                     "notes/.git/config", "notes\\x.md", "notes/x:other.md", "notes/x\n.md"):
            with self.subTest(path=path):
                self.assertIsNone(self.candidate(OLD_COMMIT + ":" + path))
                self.assertIsNone(self.candidate({"commit": OLD_COMMIT, "path": path}))
        for ref in ("https://[bad/path", "https://github.com/awdawmip/enterprise-math/blob/"
                    + OLD_COMMIT + "/notes/%2e%2e/x.md",
                    "https://github.com/awdawmip/enterprise-math/blob/" + OLD_COMMIT + "/notes/%0ax.md"):
            self.assertIsNone(self.candidate(ref))

    def test_missing_immutable_file_is_only_a_candidate_until_transport_readback(self):
        candidate = self.candidate(OLD_COMMIT + ":research_notes/missing.md")
        self.assertEqual("PENDING_IMMUTABLE_READBACK", candidate["verification"])
        self.assertNotIn("sha256", candidate)
        self.assertNotIn("git_blob_sha1", candidate)
        self.assertNotIn("completed_units", candidate)


class HistoricalPacketTests(unittest.TestCase):
    """Exercise real packet assembly with fixed upstream authority observations."""
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.task_id = "RS-SOURCE-REFERENCE-TEST"
        self.book = "research_tasks/source_reference.md"
        self.record_path = "research_task_records/" + self.task_id + "/TP2-REF.json"
        self.record = {"task_id": self.task_id, "publication_id": "TP2-REF", "taskbook_path": self.book}
        self.metadata = {"task_id": self.task_id, "source_refs": [OLD_REF]}
        self.runtime = {**self.record, "last_progress_ref": OLD_REF,
                        "last_progress_at": "2026-11-24T00:00:00Z", "dispatch_state": "NEEDS_DISPATCH"}
        self.files = {self.book: json.dumps(self.metadata), self.record_path: json.dumps(self.record),
                      OLD_PATH: "Different current bytes must not satisfy the old reference.\n"}
        manifest = {"schema": "ENTERPRISE_MATH_SOURCE_BLOB_MANIFEST_V1",
                    "source_commit": CURRENT, "blobs": {}}
        for name, content in self.files.items():
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            data = content.encode()
            target.write_bytes(data)
            manifest["blobs"][name] = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        (self.root / "EM_SOURCE_BLOBS.json").write_text(json.dumps(manifest))
        (self.root / "EM_SNAPSHOT_READY.json").write_text(json.dumps({"sha": CURRENT}))

    def declare(self, ref):
        data = json.dumps({"task_id": self.task_id, "source_refs": [ref]}).encode()
        (self.root / self.book).write_bytes(data)
        path = self.root / "EM_SOURCE_BLOBS.json"
        manifest = json.loads(path.read_text())
        manifest["blobs"][self.book] = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        path.write_text(json.dumps(manifest))

    def packet(self, restricted=False):
        # Authoritative task/reducer inputs are upstream of this regression.
        # Artifact pinning, reference parsing and packet assembly remain real.
        package = types.ModuleType("tools")
        package.research_dispatch = types.SimpleNamespace(reduce_definition=lambda *a, **k: dict(self.runtime))
        package.research_task_records = types.SimpleNamespace(current_records=lambda root: {self.task_id: self.record})
        package.research_result_records = types.SimpleNamespace(task_result_state=lambda *a, **k: None)
        package.research_taskbook = types.SimpleNamespace(split_taskbook=lambda text: (json.loads(text), ""))
        firewall = types.SimpleNamespace(validate_config=lambda value: {"allowed_source_pins": []} if restricted else None)
        with mock.patch.dict("sys.modules", {"tools": package}), \
             mock.patch.object(control_plane, "research_source_firewall", firewall, create=True), \
             mock.patch.object(continuation, "_definition", return_value=dict(self.runtime)), \
             mock.patch.object(continuation, "checkpoint_frontier", return_value={
                 "state": "NOT_FOUND", "source_artifacts": [], "execution_authorized": False}):
            return continuation.continuation_packet(self.task_id, root=self.root, events=[],
                now=continuation.datetime.fromisoformat("2026-12-15T00:00:00+00:00"), source_commit=CURRENT)

    def test_old_reference_bypasses_current_manifest_without_becoming_a_checkpoint(self):
        before = {p: (self.root / p).read_bytes() for p in self.files}
        packet = self.packet()
        self.assertEqual([], packet["artifact_errors"])
        self.assertEqual([], packet["unresolved_source_refs"])
        self.assertEqual([(OLD_COMMIT, OLD_PATH)], [(p["source_commit"], p["path"])
                         for p in packet["immutable_external_artifact_candidates"]])
        self.assertNotIn(OLD_PATH, [p["path"] for p in packet["source_artifacts"]])
        self.assertIsNone(packet["progress_reference_readback"])
        self.assertIsNone(packet["continuation_seed"])
        self.assertIsNone(packet["durable_frontier"])
        self.assertEqual("NOT_FOUND", packet["persisted_checkpoint"]["state"])
        self.assertEqual([], packet["frontier_template"]["completed_units"])
        self.assertFalse(packet["execution_authorized"])
        self.assertFalse(packet["route"]["execution_authorized"])
        self.assertEqual(before, {p: (self.root / p).read_bytes() for p in self.files})

    def test_invalid_explicit_reference_cannot_downgrade_to_current_same_named_bytes(self):
        for ref in ({"commit": "main", "path": OLD_PATH},
                    {"commit": OLD_COMMIT, "source_commit": CURRENT, "path": OLD_PATH},
                    {"repository": "other/repo", "path": OLD_PATH}):
            with self.subTest(ref=ref):
                self.declare(ref)
                packet = self.packet()
                self.assertEqual([ref], packet["unresolved_source_refs"])
                self.assertNotIn(OLD_PATH, [p["path"] for p in packet["source_artifacts"]])

    def test_current_relative_source_still_uses_its_actual_current_manifest_pin(self):
        self.declare(OLD_PATH)
        packet = self.packet()
        current = next(pin for pin in packet["source_artifacts"] if pin["path"] == OLD_PATH)
        self.assertEqual(CURRENT, current["source_commit"])
        self.assertEqual([], packet["unresolved_source_refs"])
        self.assertEqual(OLD_COMMIT, packet["immutable_external_artifact_candidates"][0]["source_commit"])

    def test_source_firewall_still_withholds_unapproved_historical_inputs(self):
        packet = self.packet(restricted=True)
        self.assertEqual([], packet["immutable_external_artifact_candidates"])
        self.assertEqual([], packet["unresolved_source_refs"])
        self.assertIsNone(packet["last_progress_ref"])
        self.assertEqual(1, packet["source_access_policy"]["withheld_declared_input_count"])
        self.assertFalse(packet["execution_authorized"])


if __name__ == "__main__":
    unittest.main()
