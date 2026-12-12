#!/usr/bin/env python3
"""Rollback-safe Driver follow-up materialization.

The historical materializer writes taskbooks, publication records and the final
follow-up packet in several filesystem steps.  A later validation failure can
therefore leave a durable partial taskset even though the operation returned an
error.  This adapter preserves the existing review/follow-up semantics but makes
one invocation failure-atomic at the repository working-tree boundary:

* every taskbook is fully policy-prepared in a temporary directory first;
* final taskbook paths are created exclusively from those frozen bytes;
* all publication records are built before any publication record is persisted;
* publication records are then created exclusively;
* the follow-up packet is created last;
* any later failure removes only paths created by this invocation whose bytes
  still exactly equal the frozen candidate bytes.

An already-persisted immutable Driver review is not rolled back.  If follow-up
materialization fails, that review remains explicit `AWAITING_DRIVER_FOLLOWUP`
authority and is surfaced by the Driver queue.  Existing immutable history is
never rewritten or deleted.
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from control_plane import immutable_write_transaction as _tx  # noqa: E402


class DriverFollowupTransactionError(ValueError):
    pass


def _task_record_bytes(value: dict[str, Any]) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def _packet_bytes(value: dict[str, Any]) -> bytes:
    return (
        json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    ).encode("utf-8")


def _validate_packet_candidate(
    packet: dict[str, Any], root: Path, *, persisted: bool,
) -> None:
    """Validate this write without interpreting unrelated pending work as failure."""
    import research_driver_followup as impl
    from control_plane import research_driver_followup_fault_isolation as isolation

    if packet.get("decision") in {impl.TASK_SCOPE_DECISION, impl.EXISTING_ASSET_DECISION,
                                  impl.RESULT_CONTINUATION_DECISION, impl.EXISTING_TASK_DECISION}:
        impl.validate_packet(packet, root, current_publication_required=True)
    else:
        impl.validate_packet(packet, root)
    path = root / "research_driver_followups" / packet["review_id"] / f"{packet['packet_id']}.json"
    related = [
        row for row in isolation._raw_packets(root)
        if row.get("review_id") == packet["review_id"]
        or row.get("packet_id") == packet["packet_id"]
    ]
    previous_pin = packet.get("supersedes_followup_packet")
    if previous_pin is not None:
        expected = {packet["packet_id"]}
        pin = previous_pin
        while pin is not None:
            previous_id = pin["packet_id"]
            if previous_id in expected:
                raise DriverFollowupTransactionError("cyclic follow-up correction candidate")
            expected.add(previous_id)
            if pin != impl._followup_record_pin(packet["review_id"], previous_id, root):
                raise DriverFollowupTransactionError("superseded follow-up source bytes changed")
            pin = impl._load(root / pin["record_path"]).get("supersedes_followup_packet")
        if not persisted:
            expected.remove(packet["packet_id"])
        if (len(related) != len(expected)
                or {row.get("packet_id") for row in related} != expected
                or any(row.get("review_id") != packet["review_id"] for row in related)):
            raise DriverFollowupTransactionError("follow-up correction must preserve exactly its explicit source chain")
        current = impl.packet_map(root).get(packet["review_id"])
        expected_head = packet["packet_id"] if persisted else previous_pin["packet_id"]
        if current is None or current.get("packet_id") != expected_head:
            raise DriverFollowupTransactionError("follow-up correction current packet changed")
        if not persisted:
            return
        if current.get("_path") != path.relative_to(root).as_posix():
            raise DriverFollowupTransactionError("materialized follow-up correction path differs")
        if not path.is_file() or path.read_bytes() != _packet_bytes(packet):
            raise DriverFollowupTransactionError("materialized follow-up correction differs from frozen candidate bytes")
        return
    if not persisted:
        if related:
            raise DriverFollowupTransactionError("follow-up candidate has an existing review/packet identity")
        return
    if len(related) != 1 or related[0].get("_path") != path.relative_to(root).as_posix():
        raise DriverFollowupTransactionError("materialized follow-up is not the unique exact review packet")
    if not path.is_file() or path.read_bytes() != _packet_bytes(packet):
        raise DriverFollowupTransactionError("materialized follow-up differs from frozen candidate bytes")


def _candidate_post_audit(
    packet: dict[str, Any], root: Path, *, created: list[_tx.PlannedFile],
) -> list[str]:
    """Combine the current CI isolation gate with full validation of this write."""
    from control_plane import check_driver_followup_nonoperational_review_fault_isolated as checker

    errors = list(checker.audit(root))
    try:
        _validate_packet_candidate(packet, root, persisted=True)
    except Exception as exc:
        errors.append(str(exc))
    for planned in created:
        if not planned.path.is_file() or planned.path.read_bytes() != planned.content:
            errors.append(f"materialized follow-up source differs from frozen candidate bytes: {planned.path}")
    return errors


def _rollback_owned(created: list[_tx.PlannedFile]) -> list[str]:
    """Remove only unchanged bytes created by this invocation."""
    errors: list[str] = []
    for row in reversed(created):
        try:
            if not row.path.exists():
                continue
            if row.path.read_bytes() != row.content:
                errors.append(
                    f"refused rollback because candidate changed after creation: {row.path}"
                )
                continue
            row.path.unlink()
        except Exception as exc:  # pragma: no cover - defensive filesystem path
            errors.append(f"rollback failed for {row.path}: {exc}")
    return errors


def _raise_with_rollback(
    exc: Exception, created: list[_tx.PlannedFile]
) -> None:
    rollback_errors = _rollback_owned(created)
    detail = str(exc)
    if rollback_errors:
        detail += "; " + "; ".join(rollback_errors)
    raise DriverFollowupTransactionError(detail) from exc


def _prepared_taskbook_bytes(
    impl,
    task_spec: dict[str, Any],
    parent: str,
    root: Path,
) -> tuple[dict[str, Any], bytes]:
    from tools import research_task_records, research_taskbook

    raw = impl._taskbook_text(task_spec, parent)
    with tempfile.TemporaryDirectory() as td:
        candidate = Path(td) / "task.md"
        candidate.write_text(raw, encoding="utf-8")
        meta = research_task_records.prepare_taskbook(
            candidate,
            publisher_role="RESEARCH_DRIVER",
            parent_objective_id=parent,
            root=root,
        )
        # Freeze the same LF text that canonical preparation validated.
        prepared = candidate.read_text(encoding="utf-8").encode("utf-8")
        parsed, body = research_taskbook.split_taskbook(prepared.decode("utf-8"))
        if parsed != meta:
            raise DriverFollowupTransactionError(
                "prepared taskbook metadata differs from returned canonical metadata"
            )
        errors = research_task_records.validate_body(body)
        if errors:
            raise DriverFollowupTransactionError("; ".join(errors))
        return meta, prepared


def materialize(
    *,
    review_id: str,
    spec: dict[str, Any],
    created_at: str | None = None,
    root: Path = ROOT,
    publishing_driver_id: str | None = None,
    publisher_session_id: str | None = None,
) -> dict[str, Any]:
    """Materialize one follow-up invocation with rollback-safe final paths."""
    import research_driver_followup as impl
    from tools import research_task_records

    from control_plane.research_read_view import driver_validation_phase

    with driver_validation_phase(root):
        review = impl.review_map(root).get(review_id)
        if review is None:
            raise DriverFollowupTransactionError(f"unknown review_id: {review_id}")
        if not impl.review_requires_followup(review):
            raise DriverFollowupTransactionError(
                "review predates automatic follow-up policy cutover"
            )
        result = impl.result_map(root).get(str(review.get("result_id")))
        if result is None:
            raise DriverFollowupTransactionError("reviewed result is unavailable")
        parent = impl._source_parent_objective(review, result, root)
        decision = spec.get("decision")
        gates = spec.get("gate_decisions")
        task_specs = spec.get("tasks", [])
        if decision not in impl.DECISIONS:
            raise DriverFollowupTransactionError("spec decision is invalid")
        if decision == impl.RESULT_CONTINUATION_DECISION:
            impl._result_continuation_spec(spec)
        if not isinstance(task_specs, list):
            raise DriverFollowupTransactionError("spec tasks must be a list")

        normalized_gates = impl._gate_map(gates)
        impl._forced_gate_rules(review, result, normalized_gates)
        timestamp = impl._now(created_at)
        binding = impl._materialization_binding(
            review_id, publishing_driver_id, publisher_session_id, timestamp, root,
            require_current=True,
        )
    prospective_args = {}
    if "prospective_result_authority_binding" in spec:
        from control_plane import research_prospective_result_authority_binding as prospective
        prospective.validate_request(spec[prospective.FIELD])
        if binding is None or decision != "TASK_SET_PUBLISHED":
            raise DriverFollowupTransactionError("prospective binding requires native current publisher and taskset")
        prospective_args[prospective.FIELD] = spec[prospective.FIELD]
        current_source = research_task_records.current_records(root).get(prospective.SOURCE_TASK)
        if current_source is None or current_source.get("publication_id") != result.get("publication_id"):
            raise DriverFollowupTransactionError("prospective binding requires current source Task generation")
    publisher_id = binding["driver_id"] if binding else str(review["driver_id"])
    publisher_args = {} if binding is None else {
        "publishing_driver_id": publishing_driver_id,
        "publisher_session_id": publisher_session_id,
    }

    def assert_current_binding() -> None:
        if binding is not None and impl._materialization_binding(
            review_id, publishing_driver_id, publisher_session_id, timestamp, root,
            require_current=True,
        ) != binding:
            raise DriverFollowupTransactionError("materialization authority/review/Result changed before write")

    existing_rows = spec.get("existing_task_publications", [])
    existing_decisions = {impl.EXISTING_ASSET_DECISION, impl.EXISTING_TASK_DECISION}
    if decision not in existing_decisions and (existing_rows or spec.get("current_destination_continuation") is not None):
        raise DriverFollowupTransactionError("existing publications require the existing-asset decision")
    if decision in existing_decisions and binding is None:
        raise DriverFollowupTransactionError("existing asset binding requires an authenticated current publisher")
    if decision in existing_decisions and (
            spec.get("terminal_scope") is not None or spec.get("portfolio_continuation") is not None):
        raise DriverFollowupTransactionError("existing asset binding is not Task or parent closure")
    previous_id = spec.get("supersedes_followup_packet_id")
    if previous_id is not None and decision != impl.EXISTING_TASK_DECISION:
        raise DriverFollowupTransactionError("follow-up correction requires the existing-published-task decision")
    if decision in {"PARENT_OBJECTIVE_CLOSURE", impl.TASK_SCOPE_DECISION, impl.EXISTING_ASSET_DECISION,
                    impl.RESULT_CONTINUATION_DECISION, impl.EXISTING_TASK_DECISION}:
        if task_specs:
            raise DriverFollowupTransactionError(
                "zero-task follow-up spec cannot include tasks"
            )
        if decision == "PARENT_OBJECTIVE_CLOSURE":
            head = impl._objective_head(parent, root)
            if head is None or head.get("objective_status") != "CLOSED":
                raise DriverFollowupTransactionError(
                    "parent Objective must already be canonically CLOSED before no-task exception"
                )
        extra = {}
        if decision in existing_decisions:
            extra["current_destination_continuation"] = spec.get("current_destination_continuation")
        if decision == impl.EXISTING_TASK_DECISION:
            extra["supersedes_followup_packet_id"] = previous_id
        if decision == impl.TASK_SCOPE_DECISION:
            extra = {"terminal_scope": spec.get("terminal_scope"),
                     "portfolio_continuation": spec.get("portfolio_continuation")}
        if decision == impl.RESULT_CONTINUATION_DECISION:
            if binding is None:
                raise DriverFollowupTransactionError("accepted-result continuation requires an authenticated current publisher")
            extra = {"result_continuation": spec.get("result_continuation")}
        with driver_validation_phase(root):
            packet = impl.build_packet(
                review_id=review_id,
                decision=decision,
                gate_decisions=[normalized_gates[name] for name in impl.GATES],
                task_publications=existing_rows if decision in existing_decisions else [],
                driver_id=str(review["driver_id"]),
                created_at=timestamp,
                root=root,
                **extra,
                **publisher_args,
            )
        out = root / "research_driver_followups" / review_id / f"{packet['packet_id']}.json"
        planned = _tx.PlannedFile(out, _packet_bytes(packet))
        try:
            with driver_validation_phase(root):
                _validate_packet_candidate(packet, root, persisted=False)
            # Both live binding checks run outside every validation view.
            assert_current_binding()

            def postcheck():
                assert_current_binding()
                with driver_validation_phase(root):
                    return _candidate_post_audit(packet, root, created=[planned])
            _tx.commit([planned], postcheck=postcheck)
        except Exception as exc:
            raise DriverFollowupTransactionError(str(exc)) from exc
        return {**packet, "record_path": out.relative_to(root).as_posix()}

    if not task_specs:
        raise DriverFollowupTransactionError(
            "TASK_SET_PUBLISHED requires one or more task specs"
        )

    suffix = review_id.replace("DR-", "").lower()[:8]
    seen_paths: set[Path] = set()
    seen_task_ids: set[str] = set()
    prepared: list[tuple[dict[str, Any], dict[str, Any], Path, bytes]] = []
    for raw_spec in task_specs:
        if not isinstance(raw_spec, dict):
            raise DriverFollowupTransactionError("each task spec must be an object")
        task_id = impl._safe(raw_spec.get("task_id"), "task_id")
        if task_id in seen_task_ids:
            raise DriverFollowupTransactionError(
                f"one follow-up invocation cannot publish task_id twice: {task_id}"
            )
        seen_task_ids.add(task_id)
        filename = str(
            raw_spec.get("taskbook_filename") or f"{task_id}_{suffix}.md"
        )
        if "/" in filename or "\\" in filename or not filename.endswith(".md"):
            raise DriverFollowupTransactionError(
                "taskbook_filename must be one repository-local .md filename"
            )
        final_path = root / "research_tasks" / filename
        if final_path in seen_paths or final_path.exists():
            raise DriverFollowupTransactionError(
                f"follow-up taskbook path already exists: {final_path}"
            )
        seen_paths.add(final_path)
        meta, prepared_bytes = _prepared_taskbook_bytes(
            impl, raw_spec, parent, root
        )
        prepared.append((raw_spec, meta, final_path, prepared_bytes))

    taskbook_files = [
        _tx.PlannedFile(final_path, prepared_bytes)
        for _, _, final_path, prepared_bytes in prepared
    ]
    created: list[_tx.PlannedFile] = []
    try:
        assert_current_binding()
        _tx.commit(taskbook_files)
        created.extend(taskbook_files)

        record_files: list[_tx.PlannedFile] = []
        published_rows: list[dict[str, Any]] = []
        for task_spec, meta, path, _ in prepared:
            record = research_task_records.build_record(
                meta,
                path=path,
                publisher_role="RESEARCH_DRIVER",
                publisher_id=publisher_id,
                research_value=str(task_spec["research_value"]).strip(),
                published_at=timestamp,
                supersedes_publication_id=task_spec.get(
                    "supersedes_publication_id"
                ),
                root=root,
            )
            record_path = research_task_records.record_path(
                root, record["task_id"], record["publication_id"]
            )
            record_files.append(
                _tx.PlannedFile(record_path, _task_record_bytes(record))
            )
            published_rows.append(
                {
                    "task_id": record["task_id"],
                    "publication_id": record["publication_id"],
                    "task_role": task_spec.get("task_role", "RESEARCH"),
                }
            )

        assert_current_binding()
        _tx.commit(record_files)
        created.extend(record_files)

        packet = impl.build_packet(
            review_id=review_id,
            decision="TASK_SET_PUBLISHED",
            gate_decisions=[normalized_gates[name] for name in impl.GATES],
            task_publications=published_rows,
            **prospective_args,
            driver_id=str(review["driver_id"]),
            created_at=timestamp,
            root=root,
            **publisher_args,
        )
        packet_path = (
            root
            / "research_driver_followups"
            / review_id
            / f"{packet['packet_id']}.json"
        )
        packet_file = _tx.PlannedFile(packet_path, _packet_bytes(packet))
        _validate_packet_candidate(packet, root, persisted=False)
        assert_current_binding()
        _tx.commit([packet_file])
        created.append(packet_file)

        # The exact successor-publication reader needs this new native packet
        # as evidence. Audit the complete local taskset inside the same owned
        # rollback boundary, rather than its deliberately incomplete prefix.
        errors = list(research_task_records.audit(root))
        errors.extend(_candidate_post_audit(packet, root, created=created))
        assert_current_binding()
        if errors:
            raise DriverFollowupTransactionError(
                "follow-up audit failed: " + "; ".join(errors)
            )
        return {
            **packet,
            "record_path": packet_path.relative_to(root).as_posix(),
        }
    except Exception as exc:
        _raise_with_rollback(exc, created)
    raise AssertionError("unreachable")


def install(root: Path = ROOT) -> None:
    import research_driver_followup as impl

    if getattr(impl, "_rollback_safe_materialize_installed", False):
        return
    impl.nontransactional_materialize = impl.materialize
    impl.materialize = materialize
    impl._rollback_safe_materialize_installed = True


def audit(root: Path = ROOT) -> list[str]:
    try:
        install(root)
        import research_driver_followup as impl

        if impl.materialize is not materialize:
            return ["rollback-safe Driver follow-up materializer is not installed"]
    except Exception as exc:
        return [str(exc)]
    return []


if __name__ == "__main__":
    errors = audit()
    if errors:
        for error in errors:
            print("ERROR:", error)
        raise SystemExit(1)
    print("PASS: Driver follow-up materialization is rollback-safe.")
