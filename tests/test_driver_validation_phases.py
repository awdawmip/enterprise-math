"""An isolated driver invocation has no transaction-wide read cache."""
from contextlib import contextmanager
from contextvars import copy_context
from unittest import mock

import pytest

from control_plane import research_driver_followup_transaction as transaction
from control_plane import research_read_view as views
from tests import test_followup_existing_asset as existing


def sample(root, counts):
    def compute():
        counts.append(1)
        return {"nested": [(root / "sample").read_text()]}

    raw = views.source_object(root / "sample", compute)
    rows = views.source_rows(root, "record", compute)
    derived = views.reuse_read(root, "derived", ("fixed",), compute)
    return [raw, rows, derived]


def test_independent_phase_copies_and_expiry_even_for_copied_context(tmp_path):
    count = []
    path = tmp_path / "sample"
    path.write_text("before")
    with views.isolated_driver_plan(tmp_path):
        with views.driver_validation_phase(tmp_path):
            first = sample(tmp_path, count)
            for row in first:
                row["nested"].clear()
            assert sample(tmp_path, count) == [{"nested": ["before"]}] * 3
            assert len(count) == 3
            copied = copy_context()
        path.write_text("after")
        assert copied.run(sample, tmp_path, count) == [{"nested": ["after"]}] * 3
        assert sample(tmp_path, count) == [{"nested": ["after"]}] * 3
        assert len(count) == 9
        with views.driver_validation_phase(tmp_path):
            for _ in range(2):
                assert sample(tmp_path, count) == [{"nested": ["after"]}] * 3
        assert len(count) == 12
    def outside():
        with views.driver_validation_phase(tmp_path):
            for _ in range(2):
                sample(tmp_path, count)
    copied.run(outside)
    assert len(count) == 18


@pytest.mark.parametrize("context", [views.immutable_source_view, views.read_view])
def test_rejects_broad_or_nested_views_before_any_read(tmp_path, context):
    with context(tmp_path):
        with pytest.raises(RuntimeError, match="inherit"), views.isolated_driver_plan(tmp_path):
            pytest.fail()
    with views.isolated_driver_plan(tmp_path):
        with pytest.raises(RuntimeError, match="nested"), views.isolated_driver_plan(tmp_path):
            pytest.fail()
        with pytest.raises(RuntimeError, match="root changed"), views.driver_validation_phase(tmp_path / "other"):
            pytest.fail()
        with context(tmp_path):
            with pytest.raises(RuntimeError, match="inherit"), views.driver_validation_phase(tmp_path):
                pytest.fail()
        with views.driver_validation_phase(tmp_path):
            with pytest.raises(RuntimeError, match="inherit"), views.driver_validation_phase(tmp_path):
                pytest.fail()


def test_read_failure_and_validation_failure_expire_views(tmp_path):
    def fail():
        raise ValueError("injected")

    with pytest.raises(ValueError, match="injected"), views.isolated_driver_plan(tmp_path):
        with views.driver_validation_phase(tmp_path):
            for _ in range(2):
                with pytest.raises(ValueError, match="injected"):
                    views.reuse_read(tmp_path, "key", (), fail)
            assert views.reuse_read(tmp_path, "key", (), lambda: 1) == 1
            fail()
    with views.isolated_driver_plan(tmp_path), views.driver_validation_phase(tmp_path):
        assert views.reuse_read(tmp_path, "key", (), lambda: 2) == 2


def test_review_history_snapshot_restores_readers_and_rejects_drift(tmp_path):
    from tools import research_dispatch, research_result_records as records

    path = tmp_path / "research_result_reviews/RR-SAMPLE/DR-FIXTURE.json"
    path.parent.mkdir(parents=True)
    originals = (records.iter_results, records.iter_reviews)
    with views.isolated_driver_plan(tmp_path):
        with pytest.raises(Exception, match="authority snapshot inputs changed"):
            with views.driver_validation_phase(tmp_path, review_history=True):
                assert records.iter_reviews is not originals[1]
                path.write_text("{}")
        assert (records.iter_results, records.iter_reviews) == originals


@pytest.mark.parametrize("method", [
    "test_reuses_old_publication_without_republishing_or_closing",
    "test_postwrite_asset_drift_rolls_back_only_new_packet",
    "test_explicit_driver_continuation_preserves_synthesis_and_full_chain",
    "test_continuation_head_change_during_write_rolls_back_packet",
    "test_requires_current_authorized_publisher",
])
def test_existing_asset_contract_with_disjoint_reads(method):
    case = existing.ExistingAssetTests(methodName=method)
    try:
        case.setUp()
        with views.isolated_driver_plan(case.root):
            getattr(case, method)()
    finally:
        case.doCleanups()


@pytest.mark.parametrize("stage", ["prewrite", "postwrite"])
def test_actual_commit_boundary_sees_new_review_bytes(stage):
    case = existing.ExistingAssetTests()
    try:
        case.setUp()
        path = case.root / case.review["_review_path"]
        before = path.read_bytes()
        validate = transaction._validate_packet_candidate
        commit = transaction._tx.commit

        def changed_input():
            path.write_bytes(before + b"\n")

        def check(packet, root, *, persisted):
            result = validate(packet, root, persisted=persisted)
            if not persisted and stage == "prewrite":
                changed_input()
            return result

        def write(planned, *, postcheck):
            assert not views._live(views._CURRENT) and not views._live(views._SOURCE)
            def after():
                assert not views._live(views._CURRENT) and not views._live(views._SOURCE)
                if stage == "postwrite":
                    changed_input()
                return postcheck()
            return commit(planned, postcheck=after)

        with views.isolated_driver_plan(case.root), \
                mock.patch.object(transaction, "_validate_packet_candidate", side_effect=check), \
                mock.patch.object(transaction._tx, "commit", side_effect=write) as written:
            with pytest.raises(transaction.DriverFollowupTransactionError, match="changed before write"):
                case.materialize()
            assert written.call_count == int(stage == "postwrite")
        case.assert_no_packet()
        assert path.read_bytes() == before + b"\n"
    finally:
        case.doCleanups()
