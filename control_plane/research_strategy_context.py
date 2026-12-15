"""Read-only current method and frontier context, separate from frozen Task inputs.

The projection consumes existing strategy/map data. It neither allocates a mother
problem nor edits a Task, grants execution, or promotes author evidence to a result.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
from pathlib import Path
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[1]
STRATEGY_PATH = "research_priorities/current_strategy.json"
MAP_PATH = "research_controls/mother_problem_allocation_map.json"
STRATEGY_SCHEMA = "ENTERPRISE_MATH_CURRENT_RESEARCH_STRATEGY_V1"
SCHEMA = "ENTERPRISE_MATH_CURRENT_RESEARCH_STRATEGY_CONTEXT_V1"
REPOSITORY = "awdawmip/enterprise-math"


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _text(value: Any) -> str | None:
    return value if isinstance(value, str) and value.strip() else None


def _base(state: str) -> dict[str, Any]:
    return {"schema": SCHEMA, "state": state,
            "scope": "METHOD_AND_WORK_CHOICE_WITHIN_SELECTED_MOTHER",
            "authority_granted": False, "changes_mother_allocation": False,
            "mathematical_acceptance_granted": False, "task_completion_granted": False}


def _source(path: str, source_commit: str | None) -> dict[str, Any]:
    valid_pin = isinstance(source_commit, str) and re.fullmatch(r"[0-9a-f]{40}", source_commit)
    return {"repository": REPOSITORY, "path": path,
            "source_commit": source_commit if valid_pin else None,
            "pin_origin": "CALLER_SUPPLIED_SOURCE_COMMIT" if valid_pin else "UNPINNED_CALLER_CONTEXT"}


def _task_identity(task: Mapping[str, Any], metadata: Mapping[str, Any],
                   mother_problem_id: str | None) -> tuple[str | None, str | None]:
    task_id = _text(task.get("task_id")) or _text(metadata.get("task_id"))
    mother = (_text(mother_problem_id) or _text(task.get("mother_problem_id"))
              or _text(metadata.get("mother_problem_id"))
              or _text(metadata.get("parent_objective_id")) or _text(task.get("parent_objective_id")))
    return task_id, mother


def explicit_free_phase_a(*contexts: Mapping[str, Any] | None) -> bool:
    """Only explicit Phase-A markers; generic FREE is not a phase inference."""
    for value in contexts:
        context = _mapping(value)
        if context.get("free_phase_a") is True:
            return True
        if any(context.get(key) in ("FREE_PHASE_A", "FREE_A")
               for key in ("phase", "research_phase", "mode", "research_mode")):
            return True
        if context.get("role") == "FREE" and context.get("phase") in ("A", "PHASE_A"):
            return True
    return False


def _canonical_result_view(result_state: Mapping[str, Any] | None) -> dict[str, Any]:
    # The canonical reducer owns acceptance. Preserve its reported state and
    # disposition without reimplementing its Review/follow-up/parallel gates.
    if result_state is None:
        return {"status": "NOT_SUPPLIED", "meaning": "NO_ACCEPTANCE_INFERRED_FROM_AUTHOR_FRONTIER"}
    result = _mapping(result_state.get("result"))
    review = _mapping(result_state.get("review"))
    return {"status": "CANONICAL_RESULT_REVIEW_VIEW", "recorded_state": result_state.get("state"),
            "result_id": result.get("result_id"), "result_ref": result.get("_record_path"),
            "review_disposition": review.get("disposition"),
            "review_ref": review.get("_review_path", review.get("_record_path")),
            "scope": "EXACT_CANONICAL_RESULT_SCOPE; NO_MOTHER_OR_TASK_COMPLETION_INFERRED"}


def project_current_research_strategy(
    strategy: Mapping[str, Any] | None, allocation_map: Mapping[str, Any] | None, *,
    task: Mapping[str, Any] | None = None, metadata: Mapping[str, Any] | None = None,
    runtime: Mapping[str, Any] | None = None, result_state: Mapping[str, Any] | None = None,
    mother_problem_id: str | None = None, source_commit: str | None = None,
    restricted: bool = False, free_phase_a: bool = False,
) -> dict[str, Any]:
    """Pure projection. Callers supply their existing canonical task/result view."""
    task, metadata, runtime = _mapping(task), _mapping(metadata), _mapping(runtime)
    if restricted:
        return _base("WITHHELD_BY_SCIENTIFIC_SOURCE_FIREWALL")
    if free_phase_a or explicit_free_phase_a(task, metadata, runtime):
        return _base("WITHHELD_FOR_FREE_PHASE_A")
    task_id, mother = _task_identity(task, metadata, mother_problem_id)
    if task_id is None and mother is None:
        return _base("NO_MOTHER_SELECTED")
    strategy, allocation_map = _mapping(strategy), _mapping(allocation_map)
    assignment = _mapping(_mapping(allocation_map.get("task_assignments")).get(task_id))
    assigned = _text(assignment.get("mother_problem_id")) if assignment.get("status") == "MAPPED" else None
    stale_assignment = (assigned is not None and _text(task.get("publication_id")) is not None
                        and _text(assignment.get("publication_id")) is not None
                        and task["publication_id"] != assignment["publication_id"])
    if stale_assignment:
        assigned = None
    if assigned and mother_problem_id and assigned != mother_problem_id:
        return _base("MOTHER_MAPPING_CONFLICT")
    mother = assigned or mother
    if mother is None:
        value = _base("MOTHER_MAPPING_UNAVAILABLE")
        if stale_assignment:
            value["mother_resolution"] = {"status": "STALE_TASK_ASSIGNMENT_IGNORED",
                                          "assignment_publication_id": assignment["publication_id"],
                                          "current_publication_id": task["publication_id"]}
        return value

    groups = allocation_map.get("groups", [])
    group_index, group = next(((i, row) for i, row in enumerate(groups if isinstance(groups, list) else [])
                              if isinstance(row, Mapping) and row.get("mother_problem_id") == mother),
                             (None, {}))
    route = _mapping(_mapping(strategy.get("mother_routes")).get(mother))
    active = strategy.get("schema") == STRATEGY_SCHEMA and strategy.get("status") == "ACTIVE"
    context = _base("AVAILABLE" if active and route else "NO_ROUTE_FOR_MOTHER" if active else "STRATEGY_UNAVAILABLE")
    context["mother_problem_id"] = mother
    if stale_assignment:
        context["mother_resolution"] = {"status": "STALE_TASK_ASSIGNMENT_IGNORED",
                                        "assignment_publication_id": assignment["publication_id"],
                                        "current_publication_id": task["publication_id"]}
    context["sources"] = {"strategy": _source(STRATEGY_PATH, source_commit),
                          "allocation_map": _source(MAP_PATH, source_commit)}
    if active:
        context["strategy"] = {"strategy_id": strategy.get("strategy_id"), "version": strategy.get("version"),
                               "common_guidance": copy.deepcopy(strategy.get("common_guidance", [])),
                               **{key: copy.deepcopy(route[key]) for key in (
                                   "objective", "critical_gap", "next_decision", "preferred_work_modes",
                                   "reconsider_when", "source_refs") if key in route}}

    context["original_task_obligation"] = {
        "task_id": task_id, "publication_id": task.get("publication_id"),
        "taskbook_path": task.get("taskbook_path"),
        "frontier": copy.deepcopy(runtime.get("frontier", task.get("frontier", metadata.get("frontier")))),
        "next_action": copy.deepcopy(runtime.get("next_action", task.get("next_action", metadata.get("next_action")))),
        "meaning": "UNCHANGED_TASK_OBLIGATION; NOT_REPLACED_BY_CURRENT_STRATEGY",
    }
    context["accepted_frontier"] = _canonical_result_view(result_state)
    update_key = "current_research_update" if "current_research_update" in group else "research_update"
    update = _mapping(group.get(update_key))
    if group.get("group_kind") == "SCIENTIFIC" and update.get("status") == "AUTHOR_EVIDENCE":
        context["author_frontier"] = {
            **{key: copy.deepcopy(update[key]) for key in ("status", "at", "source", "summary_zh", "summary", "service_credit")
               if key in update}, "map_pointer": f"/groups/{group_index}/{update_key}",
        }
        context["comparison"] = {
            "action": "RESOLVE_OLD_OBLIGATION_AGAINST_NEW_AUTHOR_EVIDENCE",
            "relevance": "NOT_YET_VERIFIED_FOR_EXACT_TASK_SCOPE",
            "guidance": "Compare exact domain, hypotheses, parameter range and outputs with the unchanged task. Read/use author evidence only if existing source and exposure rules permit. Canonical authority decides any closure or Review.",
        }
    else:
        context["author_frontier"] = {"status": "NO_AUTHOR_EVIDENCE_IN_CURRENT_MAP"}
    return context


def load_current_research_strategy(*, root: Path, task: Mapping[str, Any] | None = None,
                                  metadata: Mapping[str, Any] | None = None,
                                  runtime: Mapping[str, Any] | None = None,
                                  result_state: Mapping[str, Any] | None = None,
                                  mother_problem_id: str | None = None,
                                  source_commit: str | None = None,
                                  restricted: bool = False, free_phase_a: bool = False) -> dict[str, Any]:
    inputs = dict(task=task, metadata=metadata, runtime=runtime, result_state=result_state,
                  mother_problem_id=mother_problem_id, source_commit=source_commit,
                  restricted=restricted, free_phase_a=free_phase_a)
    # Do not even request strategy/map bytes while a source boundary is active.
    if (restricted or free_phase_a or explicit_free_phase_a(task, metadata, runtime)
            or _task_identity(_mapping(task), _mapping(metadata), mother_problem_id) == (None, None)):
        return project_current_research_strategy(None, None, **inputs)
    documents, availability = {}, {}
    for name, path in (("strategy", STRATEGY_PATH), ("allocation_map", MAP_PATH)):
        try:
            value = json.loads((root / path).read_text(encoding="utf-8"))
            if not isinstance(value, dict):
                raise ValueError("expected object")
            documents[name], availability[name] = value, "READ"
        except (OSError, ValueError, TypeError):
            documents[name], availability[name] = None, "UNAVAILABLE"
    context = project_current_research_strategy(documents["strategy"], documents["allocation_map"], **inputs)
    context["source_availability"] = availability
    return context


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--task-id")
    parser.add_argument("--mother-id")
    parser.add_argument("--source-commit", help="Actual caller Source pin; omitted means explicitly unpinned.")
    parser.add_argument("--free-phase-a", action="store_true")
    parser.add_argument("--json", action="store_true", help="Emit the read-only context as JSON (also the default).")
    args = parser.parse_args()
    if not args.task_id and not args.mother_id and not args.free_phase_a:
        parser.error("supply --task-id or --mother-id")
    value = load_current_research_strategy(root=args.root, task={"task_id": args.task_id},
                                          mother_problem_id=args.mother_id, source_commit=args.source_commit,
                                          free_phase_a=args.free_phase_a)
    print(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
