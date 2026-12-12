#!/usr/bin/env python3
"""Compose independent nonoperational-review causes for follow-up isolation.

Driver-authority quarantine, result-binding quarantine, and invalid-review audit
quarantine are deliberately separate registries with separate validators. The
existing follow-up isolation only needs one fact: whether its source review is
currently nonoperational. This adapter supplies the union to that layer without
changing any underlying quarantine's semantics.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


class NonoperationalReviewSourceAdapterError(ValueError):
    pass


def _merge_causes(
    causes: list[tuple[str, dict[str, dict[str, Any]]]],
) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    source: dict[str, str] = {}
    for cause_name, rows in causes:
        for review_id, row in rows.items():
            if review_id in out:
                raise NonoperationalReviewSourceAdapterError(
                    f"review cannot be quarantined by multiple cause registries without explicit synthesis: "
                    f"{review_id} ({source[review_id]}, {cause_name})"
                )
            out[review_id] = row
            source[review_id] = cause_name
    return out


def _with_result_causes(rows: dict[str, dict[str, Any]], root: Path) -> dict[str, dict[str, Any]]:
    """Explicitly compose Result dependency loss with independently proved review faults."""
    from control_plane import research_result_authority_fault_isolation as result_authority

    out = dict(rows)
    for review_id, result_row in result_authority.validated_review_rows(root).items():
        previous = out.get(review_id)
        if previous is None:
            out[review_id] = result_row
            continue
        for key in ("review_id", "result_id", "task_id", "publication_id"):
            if key in previous and previous[key] != result_row[key]:
                raise NonoperationalReviewSourceAdapterError(
                    f"Result/review cause synthesis has conflicting {key}: {review_id}"
                )
        # Retain the original registry's fields and disposition interpretation.
        out[review_id] = {**previous, "result_control_authority_cause": result_row}
    return out


def review_rows(root: Path = ROOT) -> dict[str, dict[str, Any]]:
    from control_plane import research_driver_review_authority_fault_isolation as authority
    from control_plane import research_result_review_binding_fault_isolation as binding
    from control_plane import research_result_review_audit_fault_isolation as invalid_review

    return _with_result_causes(_merge_causes(
        [
            ("DRIVER_AUTHORITY", authority.validated_quarantines(root)),
            ("RESULT_BINDING", binding.validated_quarantines(root)),
            ("INVALID_REVIEW_RECORD", invalid_review.validated_rows(root)),
        ]
    ), root)


def _install_review_dependencies(root: Path) -> None:
    """Establish bootstrap's review-only view before reading Gen2 authority."""
    from control_plane import research_driver_review_authority_fault_isolation as authority
    from control_plane import research_driver_review_authority_compat_runtime as authority_compat
    from control_plane import research_result_review_audit_fault_isolation as invalid_review
    from control_plane import research_result_review_binding_fault_isolation as binding
    from control_plane import research_result_authority_fault_isolation as result_authority

    invalid_review.install(root)
    binding.install(root)
    authority_compat.install(root)
    authority.install(root)
    result_authority.install(root)


def install(root: Path = ROOT) -> None:
    """Teach the existing follow-up isolation to consume the union of causes."""
    from control_plane import research_driver_followup_fault_isolation as followup
    from control_plane import research_driver_review_authority_fault_isolation as authority

    if getattr(followup, "_nonoperational_review_source_adapter_installed", False):
        return
    # A prospective successor validates its packet through the canonical review
    # authority map. Do not install either task-blocking layer or recurse into
    # the whole bootstrap while establishing these exact review prerequisites.
    _install_review_dependencies(root)

    def combined_followup_validated(local_root: Path = followup.ROOT) -> dict[str, dict[str, Any]]:
        from control_plane.research_read_view import reuse_read
        from control_plane import research_result_review_binding_fault_isolation as binding
        from control_plane import research_result_review_audit_fault_isolation as invalid_review
        from tools import research_result_records as results
        from tools import research_dispatch
        import research_driver_authority as driver_authority

        inputs=(authority.validated_quarantines,binding.validated_quarantines,
            invalid_review.validated_rows,followup._validated_quarantines,
            results.iter_results,results.iter_reviews,driver_authority.active_authority_at,
            research_dispatch._dispatch_result_read_snapshot)
        return reuse_read(local_root,('nonoperational_review','followup_validation'),inputs,
            lambda:compute_followup_validated(local_root))

    def compute_followup_validated(local_root: Path) -> dict[str, dict[str, Any]]:
        import research_driver_authority as driver
        import research_driver_followup_guard as guard
        from control_plane import research_result_review_binding_fault_isolation as binding
        from control_plane import research_result_review_audit_fault_isolation as invalid_review
        from tools import research_dispatch

        source_rows = _merge_causes(
            [
                ("DRIVER_AUTHORITY", authority.validated_quarantines(local_root)),
                ("RESULT_BINDING", binding.validated_quarantines(local_root)),
                ("INVALID_REVIEW_RECORD", invalid_review.validated_rows(local_root)),
            ]
        )
        # Native successor checks reread the same canonical Result/Review view
        # for packet and publisher binding. Reuse the existing bounded reader;
        # its byte-drift guard and reader restoration finish before returning.
        with research_dispatch._dispatch_result_read_snapshot(local_root):
            with guard._followup_review_batch(local_root), driver._event_batch(local_root):
                return followup._validated_quarantines(local_root, source_rows)

    followup.validated_quarantines = combined_followup_validated
    followup._nonoperational_review_source_adapter_installed = True
    # Validate immediately so bootstrap fails closed on any stale exact pin.
    combined_followup_validated(root)


def audit(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        review_rows(root)
        install(root)
        from control_plane import research_driver_followup_fault_isolation as followup

        errors.extend(followup.audit(root))
    except Exception as exc:
        errors.append(str(exc))
    return errors


if __name__ == "__main__":
    failures = audit()
    if failures:
        for failure in failures:
            print("ERROR:", failure)
        raise SystemExit(1)
    print("PASS: follow-up isolation consumes all exact nonoperational review causes.")
