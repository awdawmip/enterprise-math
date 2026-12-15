#!/usr/bin/env python3
"""Build a bounded, source-pinned startup packet for one canonical dispatch request.

The full dispatch receipt remains diagnostic authority.  This projection carries only
what a fresh researcher needs to start safely: exact route identity, exact immutable
task publication binding, a compact projection of the taskbook's authoritative
sections when it fits, and at most one exact first dependency path.

It deliberately never enumerates task/result directories and never parses natural
language to infer task availability or claim authority.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any, Iterable

if __package__:
    from .research_normative_context import current_normative_context
    from .research_strategy_context import explicit_free_phase_a, load_current_research_strategy
else:
    from research_normative_context import current_normative_context
    from research_strategy_context import explicit_free_phase_a, load_current_research_strategy

ROOT = Path(__file__).resolve().parents[1]
POLICY_PATH = ROOT / "research_context_budget.json"
SCHEMA = "ENTERPRISE_MATH_RESEARCHER_STARTUP_PACKET_V1"
TASK_FRONTMATTER = re.compile(
    r"<!--\s*ENTERPRISE_MATH_TASK_V1\s*(\{.*?\})\s*-->", re.DOTALL
)
TASK_SECTIONS = (
    "Mother question",
    "Frozen inputs and scope",
    "Hard target and required outputs",
    "Research value to preserve",
    "Success, kill, and return criteria",
)
PATH_TOKEN = re.compile(
    r"(?P<path>(?:research_[A-Za-z0-9_.-]+|research|docs|definitions|scripts|src|EnterpriseMath|artifacts|control_plane)/[^\s,;]+\.(?:md|json|py|lean|txt|csv))"
)


class StartupPacketError(RuntimeError):
    pass


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise StartupPacketError(message)


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    _require(isinstance(value, dict), f"expected JSON object: {path}")
    return value


def _budget(root: Path) -> dict[str, Any]:
    policy = _load_json(root / "research_context_budget.json")
    value = policy.get("researcher_cold_start_envelope")
    _require(isinstance(value, dict), "missing researcher_cold_start_envelope policy")
    return value


def _git_blob_sha1(raw: bytes) -> str:
    """Return the Git blob object id format used by taskbook_blob_sha1."""
    payload = f"blob {len(raw)}\0".encode("ascii") + raw
    return "sha1:" + hashlib.sha1(payload).hexdigest()


def _task_metadata(text: str) -> dict[str, Any]:
    match = TASK_FRONTMATTER.match(text.lstrip())
    if not match:
        return {}
    try:
        value = json.loads(match.group(1))
    except json.JSONDecodeError as exc:
        raise StartupPacketError(f"invalid ENTERPRISE_MATH_TASK_V1 metadata: {exc}") from exc
    _require(isinstance(value, dict), "task metadata must be an object")
    return value


def _section_projection(text: str) -> tuple[dict[str, str], list[str], str | None]:
    """Extract only a layout whose complete task body fits the five sections.

    Extra text is potentially a task constraint, even when every expected heading
    exists.  Keep such tasks on the exact-taskbook path instead of silently
    dropping it. Fenced examples are body text, not Markdown section boundaries.
    """
    metadata = TASK_FRONTMATTER.match(text.lstrip())
    if metadata:
        text = text.lstrip()[metadata.end():]
    lines = text.splitlines()
    wanted = set(TASK_SECTIONS)
    out: dict[str, list[str]] = {name: [] for name in TASK_SECTIONS}
    current: str | None = None
    seen: list[str] = []
    issues: list[str] = []
    document_title: str | None = None
    fence_char: str | None = None
    fence_length = 0

    def issue(code: str) -> None:
        if code not in issues:
            issues.append(code)

    for line in lines:
        fence = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence_char is not None:
            if current is not None:
                out[current].append(line)
            elif line.strip():
                issue("UNREPRESENTED_TASKBOOK_CONTENT")
            if (fence and fence.group(1)[0] == fence_char
                    and len(fence.group(1)) >= fence_length
                    and not fence.group(2).strip()):
                fence_char = None
            continue
        if fence:
            fence_char, fence_length = fence.group(1)[0], len(fence.group(1))
            if current is not None:
                out[current].append(line)
            else:
                issue("UNREPRESENTED_TASKBOOK_CONTENT")
            continue
        if line.startswith("## "):
            name = line[3:].strip()
            if name in seen:
                issue("DUPLICATE_TASK_SECTION")
            if name in wanted:
                seen.append(name)
            else:
                issue("UNREPRESENTED_TASKBOOK_CONTENT")
            current = name if name in wanted else None
            continue
        # Preserve the one document title separately; all other preamble/body
        # text uses exact fallback rather than being assumed non-normative.
        if line.startswith("# "):
            if document_title is None and not seen:
                document_title = line[2:]
                continue
            issue("UNREPRESENTED_TASKBOOK_CONTENT")
        if current is not None:
            out[current].append(line)
        elif line.strip():
            issue("UNREPRESENTED_TASKBOOK_CONTENT")
    if fence_char is not None:
        issue("UNCLOSED_TASKBOOK_FENCE")
    sections = {name: "\n".join(out[name]).strip() for name in TASK_SECTIONS
                if "\n".join(out[name]).strip()}
    if not all(name in sections for name in TASK_SECTIONS):
        issue("MISSING_REQUIRED_TASK_SECTIONS")
    if seen != [name for name in TASK_SECTIONS if name in seen]:
        issue("TASK_SECTION_ORDER_NOT_PRESERVED")
    return sections, issues, document_title


def _extract_sections(text: str) -> dict[str, str]:
    """Compatibility helper; completeness is decided by _section_projection."""
    return _section_projection(text)[0]


def _candidate_paths(value: Any) -> Iterable[str]:
    if isinstance(value, str):
        text = value.strip().strip("`\"'")
        if text:
            yield text
        # An explicit ref/URL is indivisible: regex fallback must not erase it.
        if (("@" in text and " / " not in text) or "://" in text
                or text.startswith("/") or ".." in Path(text).parts):
            return
        for match in PATH_TOKEN.finditer(value):
            yield match.group("path").rstrip(".)]}")
        for part in value.split(" / "):
            part = part.strip().strip("`\"'").rstrip(".)]}")
            if "/" in part and "." in Path(part).name:
                yield part
    elif isinstance(value, list):
        for item in value:
            yield from _candidate_paths(item)


def _existing_repo_path(root: Path, values: Iterable[Any]) -> str | None:
    seen: set[str] = set()
    for value in values:
        for raw in _candidate_paths(value):
            if "\\" in raw and ("@" in raw or "://" in raw):
                continue
            candidate = raw.replace("\\", "/")
            if candidate in seen:
                continue
            seen.add(candidate)
            # Keep repository URLs exact; do not read their path from this checkout.
            prefix = "https://github.com/awdawmip/enterprise-math/blob/"
            if candidate.startswith(prefix):
                tail = candidate[len(prefix):]
                if re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+", tail) and not (
                    {".", ".."} & set(tail.split("/"))
                ):
                    return candidate
                continue
            path, at, ref = candidate.partition("@")
            if (
                not re.fullmatch(r"[A-Za-z0-9_./-]+", path)
                or path.startswith("/")
                or {".", ".."} & set(path.split("/"))
                or (at and (not re.fullmatch(r"[A-Za-z0-9_./-]+", ref)
                            or not Path(path).suffix or ref.startswith("/")
                            or {".", ".."} & set(ref.split("/"))))
            ):
                continue
            resolved = (root / path).resolve()
            if not resolved.is_relative_to(root.resolve()):
                continue
            # A ref-qualified declaration is a read hint, not local verification
            # of that other revision. Never substitute the current file's bytes.
            if at or resolved.is_file():
                return candidate
    return None


def _first_dependency_ref(
    root: Path, publication: dict[str, Any], metadata: dict[str, Any],
    target: dict[str, Any] | None = None,
) -> str | None:
    live_ref = target.get("last_progress_ref") if target else None
    if live_ref and live_ref != publication.get("publication_id"):
        # An unresolved current frontier must not silently fall back to old work.
        if isinstance(live_ref, str) and "@" in live_ref and " / " in live_ref:
            return None  # Preserve ambiguous provenance on task.last_progress_ref.
        return _existing_repo_path(root, [live_ref])
    explicit = publication.get("startup_read_plan")
    if isinstance(explicit, dict):
        path = _existing_repo_path(root, [explicit.get("first_dependency_ref")])
        if path:
            return path

    # A durable frontier is normally the highest-value first read for a resumed
    # HANDOFF task and is already exact/pinned by the task publication.
    path = _existing_repo_path(
        root,
        [publication.get("last_progress_ref"), metadata.get("last_progress_ref")],
    )
    if path:
        return path

    dependencies = metadata.get("dependencies")
    if isinstance(dependencies, list):
        unsatisfied: list[Any] = []
        for item in dependencies:
            if isinstance(item, str):
                unsatisfied.append(item)
            elif isinstance(item, dict) and item.get("satisfied") is not True:
                unsatisfied.extend([item.get("path"), item.get("target")])
        path = _existing_repo_path(root, unsatisfied)
        if path:
            return path

    return _existing_repo_path(root, [metadata.get("source_refs"), publication.get("source_refs")])


def _publication_for_target(root: Path, target: dict[str, Any]) -> tuple[dict[str, Any], Path]:
    task_id = target.get("task_id")
    publication_id = target.get("publication_id")
    _require(isinstance(task_id, str) and task_id, "dispatch target missing task_id")
    _require(
        isinstance(publication_id, str) and publication_id,
        "dispatch target missing publication_id",
    )
    path = root / "research_task_records" / task_id / f"{publication_id}.json"
    _require(path.is_file(), f"missing exact task publication: {path.relative_to(root)}")
    publication = _load_json(path)
    _require(publication.get("task_id") == task_id, "publication task_id mismatch")
    _require(
        publication.get("publication_id") == publication_id,
        "publication_id mismatch",
    )
    return publication, path


def _task_projection(
    root: Path, publication: dict[str, Any]
) -> tuple[dict[str, Any], dict[str, Any]]:
    taskbook_path = publication.get("taskbook_path")
    _require(isinstance(taskbook_path, str) and taskbook_path, "publication missing taskbook_path")
    path = root / taskbook_path
    _require(path.is_file(), f"missing exact taskbook: {taskbook_path}")
    raw = path.read_bytes()
    actual_sha1 = _git_blob_sha1(raw)
    expected_sha1 = publication.get("taskbook_blob_sha1")
    _require(expected_sha1 == actual_sha1, f"taskbook blob mismatch: {taskbook_path}")
    text = raw.decode("utf-8")
    metadata = _task_metadata(text)
    sections, coverage_issues, document_title = _section_projection(text)
    return (
        {
            "taskbook_path": taskbook_path,
            "taskbook_blob_sha1": actual_sha1,
            "taskbook_bytes": len(raw),
            "sections": sections,
            "document_title": document_title,
            "complete": not coverage_issues,
            "coverage_issues": coverage_issues,
        },
        metadata,
    )


def _serialized_packet(value: dict[str, Any]) -> bytes:
    """Use the same readable UTF-8 LF bytes for budgeting and CLI output."""
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode(
        "utf-8"
    )


def _serialized_size(value: dict[str, Any]) -> int:
    return len(_serialized_packet(value))


def _annotate_packet_size(packet: dict[str, Any]) -> int:
    packet["packet_bytes"] = 0
    while True:
        task = packet.get("task")
        if task is not None:
            external = task["taskbook_bytes"] if task["projection"] is None else 0
            packet["read_plan"]["external_taskbook_bytes"] = external
            packet["read_plan"]["packet_plus_external_taskbook_bytes"] = (
                packet["packet_bytes"] + external
            )
        size = _serialized_size(packet)
        if packet["packet_bytes"] == size:
            return size
        packet["packet_bytes"] = size


def build_packet(receipt: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
    budget = _budget(root)
    hard_max = budget.get("compact_packet_hard_max_bytes")
    _require(isinstance(hard_max, int) and hard_max > 0, "invalid compact packet budget")

    route = receipt.get("route")
    _require(isinstance(route, dict), "receipt missing route")
    request_id = receipt.get("request_id")
    source_sha = receipt.get("source_sha")
    _require(isinstance(request_id, str) and request_id, "receipt missing request_id")
    _require(isinstance(source_sha, str) and source_sha, "receipt missing source_sha")

    packet: dict[str, Any] = {
        "schema": SCHEMA,
        "current_normative_context": current_normative_context(),
        "current_research_strategy": load_current_research_strategy(
            root=root, free_phase_a=explicit_free_phase_a(receipt, route)),
        "request_id": request_id,
        "generated_at": receipt.get("generated_at"),
        "source_sha": source_sha,
        "control_epoch": (route.get("startup_transport") or {}).get("control_epoch"),
        "kind": receipt.get("kind"),
        "action": route.get("action"),
        "new_claim_required": route.get("new_claim_required"),
        "owner_claim_preserved": route.get("owner_claim_preserved"),
        "reason": route.get("reason"),
        "task": None,
        "read_plan": {
            "reading_budget_mode": "ADAPTIVE_SOFT_GUIDANCE",
            "additional_reads_require_approval": False,
            "first_dependency_ref": None,
            "if_first_dependency_unknown": "TASK_UNDERSTANDING_THEN_BOUNDED_TARGETED_SEARCH_ONLY",
            "dependency_ref_verification": "SOURCE_READ_REQUIRED_PRESERVE_DECLARED_REF",
            "context_accounting": "PACKET_AND_EXTERNAL_TASKBOOK_ONLY_NOT_END_TO_END",
            "forbidden": [
                "REMOTE_FETCH_AGENTS_MD_FOR_ORDINARY_START",
                "FULL_DISPATCH_RECEIPT_ON_ORDINARY_START",
                "CURRENT_CONTROL_AUTHORITY_ON_ORDINARY_START",
                "ISSUE_240_FULL_COMMENT_STREAM_IN_CONVERSATION",
                "HIGH_FANOUT_DIRECTORY_OR_RECURSIVE_TREE_DISCOVERY",
            ],
        },
        "diagnostics": {
            "receipt_path": receipt.get("immutable_receipt_path"),
            "load_policy": "TRIGGERED_ONLY",
        },
    }

    target = route.get("target")
    for field in ("surface", "target_key", "required_guard", "required_mcp_tool",
                  "expected_previous_claim_id", "expected_previous_comment_id",
                  "claim_id_is_predecessor", "execution_authorized", "legacy_client_action", "canonical_lane_entrypoint"):
        if field in route:
            packet[field] = route[field]
    if route.get("action") == "VERIFY_SESSION_LIVENESS" and "targets" in route:
        targets = route["targets"]
        _require(isinstance(targets, list), "liveness targets must be a list")
        fields = ("target_key", "surface", "task_id", "execution_cohort_id",
                  "execution_lane_id", "claim_id", "owner_lease_until")
        _require(all(isinstance(row, dict) for row in targets), "invalid liveness target")
        # A bounded diagnostic prefix is not a scheduler selection or a claim.
        shown = [{k: row[k] for k in fields if k in row} for row in targets[:20]]
        packet["liveness_targets"] = {
            "items": shown, "total": len(targets), "omitted": len(targets) - len(shown),
            "next_index": len(shown) if len(shown) < len(targets) else None,
            "receipt_path": receipt.get("immutable_receipt_path"),
            "receipt_json_pointer": "/route/targets",
            "scope": "DIAGNOSTIC_ONLY_NO_SELECTION_OR_CLAIM",
        }
    if "assigned_driver_selection" in route:
        packet["assigned_driver_selection"] = route["assigned_driver_selection"]
        packet["required_guard"] = route.get("required_guard")
    if "assigned_research_selection" in route:
        packet["assigned_research_selection"] = route["assigned_research_selection"]
        packet["selection_scope"] = route.get("selection_scope")
        packet["selection_status"] = route.get("selection_status")
        packet["required_guard"] = route.get("required_guard")
        packet["next_control_steps"] = route.get("next_control_steps", [])
    if isinstance(target, dict) and target.get("task_id"):
        publication, publication_path = _publication_for_target(root, target)
        projection, metadata = _task_projection(root, publication)
        packet["current_research_strategy"] = load_current_research_strategy(
            root=root, task=publication, metadata=metadata, runtime=target,
            source_commit=source_sha,
            restricted=metadata.get("source_firewall") is not None,
            free_phase_a=explicit_free_phase_a(receipt, route, target),
        )
        first_dependency = _first_dependency_ref(root, publication, metadata, target)
        packet["read_plan"]["first_dependency_ref"] = first_dependency
        packet["task"] = {
            "task_id": target.get("task_id"),
            "publication_id": target.get("publication_id"),
            "publication_record_path": publication_path.relative_to(root).as_posix(),
            "taskbook_path": projection["taskbook_path"],
            "taskbook_blob_sha1": projection["taskbook_blob_sha1"],
            "taskbook_bytes": projection["taskbook_bytes"],
            "title": target.get("title"),
            "identity_lane": target.get("identity_lane"),
            "owner": target.get("owner"),
            "state": target.get("state"),
            "dispatch_state": target.get("dispatch_state"),
            "claim_id": target.get("claim_id"),
            "researcher_id": target.get("researcher_id"),
            "lease_until": target.get("lease_until"),
            "frontier": target.get("frontier"),
            "next_action": target.get("next_action"),
            "projection_mode": "INLINE_EXACT_TASKBOOK_SECTIONS"
            if projection["complete"]
            else "EXACT_TASKBOOK_REQUIRED",
            "projection": projection["sections"] if projection["complete"] else None,
            # Unknown metadata can contain a frozen scope or hard constraint.
            # Carry it whole, not just the few fields used for routing.
            "taskbook_metadata": metadata if projection["complete"] else None,
            "taskbook_title": projection["document_title"] if projection["complete"] else None,
            "required_task_sections": list(TASK_SECTIONS),
        }
        if projection["coverage_issues"]:
            packet["task"]["projection_incomplete_reasons"] = projection["coverage_issues"]
        for field in ("execution_cohort_id", "execution_lane_id", "output_prefix",
                      "lane_output_prefix", "last_progress_ref", "last_progress_at"):
            if field in target:
                packet["task"][field] = target[field]

    size = _annotate_packet_size(packet)
    strategy = packet["current_research_strategy"].get("strategy")
    if size > hard_max and isinstance(strategy, dict) and "common_guidance" in strategy:
        # Preserve the actual selected-mother route and author evidence inline.
        # The shared method is already linked; do not trade exact Task text for
        # its repeated general guidance on the compact cold-start surface.
        strategy.pop("common_guidance")
        packet["current_research_strategy"]["omitted_fields"] = ["strategy.common_guidance"]
        packet["current_research_strategy"]["omission_reason"] = "COMPACT_PACKET_BUDGET; READ_SOURCES_STRATEGY_IF_NEEDED"
        size = _annotate_packet_size(packet)
    if (
        size > hard_max
        and packet["task"] is not None
        and packet["task"]["projection"] is not None
    ):
        packet["task"]["projection"] = None
        packet["task"]["taskbook_metadata"] = None
        packet["task"]["taskbook_title"] = None
        packet["task"]["projection_mode"] = "EXACT_TASKBOOK_REQUIRED_PACKET_BUDGET"
        size = _annotate_packet_size(packet)
    if (size > hard_max and packet["task"] is not None
            and "original_task_obligation" in packet["current_research_strategy"]):
        # The exact old frontier/action already occur in this same packet.
        # Deduplicate only that repeated view, never the actual new mother
        # route or author summary; the reference requires no extra source read.
        packet["current_research_strategy"]["original_task_obligation"] = {
            "packet_ref": "/task", "meaning": "UNCHANGED_TASK_OBLIGATION; FRONTIER_AND_NEXT_ACTION_IN_SAME_PACKET"}
        size = _annotate_packet_size(packet)
    liveness = packet.get("liveness_targets")
    while size > hard_max and liveness is not None and liveness["items"]:
        liveness["items"].pop()
        liveness["omitted"] += 1
        liveness["next_index"] = len(liveness["items"])
        size = _annotate_packet_size(packet)
    if size > hard_max:
        context = packet["current_research_strategy"]
        if context.get("mother_problem_id") and context.get("sources"):
            deferred = {
                "state": "BUDGET_DEFERRED", "mother_problem_id": context["mother_problem_id"],
                "required_source_reads": context["sources"],
                "source_access": "EXISTING_TASK_AND_EXPOSURE_RULES_STILL_APPLY",
                "authority_granted": False,
            }
            if isinstance(context.get("strategy"), dict):
                deferred["strategy_version"] = context["strategy"].get("version")
            author = context.get("author_frontier", {})
            if author.get("status") == "AUTHOR_EVIDENCE":
                deferred["author_frontier"] = {key: author[key] for key in ("status", "source") if key in author}
            packet["current_research_strategy"] = deferred
            size = _annotate_packet_size(packet)
    if size > hard_max:
        # A current route is an enhancement, not a new startup admission gate.
        # Preserve the legacy packet when even an explicitly deferred view
        # cannot fit. Workers resolve current Source context on field absence.
        packet.pop("current_research_strategy")
        packet["current_normative_context"]["project"].pop("strategy_path", None)
        packet["current_normative_context"]["project"].pop("strategy_context_field", None)
        size = _annotate_packet_size(packet)
    _require(
        size <= hard_max,
        f"startup packet exceeds {hard_max} bytes: {size}",
    )
    return packet


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()

    receipt = _load_json(args.receipt)
    packet = build_packet(receipt, args.root.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(_serialized_packet(packet))
    print(
        json.dumps(
            {
                "startup_packet": "PASS",
                "request_id": packet["request_id"],
                "action": packet["action"],
                "packet_bytes": packet["packet_bytes"],
                "output": str(args.output),
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


