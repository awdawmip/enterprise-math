"""Read-only synthetic probes of frozen ce53f1a scheduling code.

No live dispatch, Issue event, claim, repository mutation, or network call.
The Objective probe checks wrapper wiring with isolated fake dependencies,
not the complete production runtime.
"""
from __future__ import annotations

import ast
from contextlib import nullcontext
from datetime import datetime, timezone
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import sys
import types

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source"
AT = datetime(2026, 12, 1, 8, tzinfo=timezone.utc)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


fair = load("audit_fair", SOURCE / "tools/research_fair_selection.py")
config = {"enabled": True, "wait_scale_days": 7, "max_wait_bonus": 3, "unclaimed_bonus": 1.5}


def state(task, priority="P2", at=AT):
    return {"task_id": task, "priority": priority, "kind": "RESEARCH",
            "dispatch_state": "NEEDS_DISPATCH", "state": "READY",
            "scheduling_trace": [{"event": "AVAILABLE", "at": at.isoformat(),
                                  "eligible": True, "comment_id": 0, "phase": 2}]}


def rotate(states, seed, *, counts, credits=None, group=None):
    by_key = {fair.target_key(s): s for s in states}
    family = {k: group if group is not None else k[0] for k in by_key}
    weights = {"P0": 40, "P1": 30, "P2": 20, "P3": 10}
    with fair.selection_scope(seed, AT):
        return fair._rotate(states, by_key, family, weights,
                            credits or {p: Fraction() for p in weights}, {},
                            counts, set(), 0, set(), config)


states = [state("A"), state("B")]
keys = [fair.target_key(s) for s in states]
seeds = [f"synthetic-{i}" for i in range(128)]
base = [rotate(states, seed, counts={})["task_id"] for seed in seeds]
penalized = [rotate(states, seed, counts={keys[1]: 100})["task_id"] for seed in seeds]
assert base == penalized

credit_states = [state("A", "P0"), state("B", "P2")]
credits = {"P0": Fraction(-100), "P1": Fraction(), "P2": Fraction(100), "P3": Fraction()}
known = rotate(credit_states, "credit-probe", counts={}, credits=credits)
credit_states[1]["scheduling_history_degraded"] = "SYNTHETIC_UNKNOWN_START"
degraded = rotate(credit_states, "credit-probe", counts={}, credits=credits)
assert known["fair_selection"]["effective_priority_weights"] == {"P0": 10.0, "P2": 80.0}
assert degraded["fair_selection"]["effective_priority_weights"] == {"P0": 40.0, "P2": 20.0}

# Exact source functions, with only the data providers replaced by inert stubs.
fake_tools = types.ModuleType("tools")
fake_tools.__path__ = []
fake_core = types.ModuleType("tools.research_dispatch_core")
fake_public = types.ModuleType("tools.research_dispatch")
fake_records = types.ModuleType("tools.research_task_records")
fake_results = types.ModuleType("tools.research_result_records")
fake_objectives = types.ModuleType("research_objective_records")
fake_records.ROOT = SOURCE
fake_records.current_records = lambda root: {"T": {"parent_objective_id": "OBJ", "parent_task_id": None}}
fake_results.task_result_state = lambda *args: None
fake_objectives.current_head = lambda *args: {"objective_status": "CLOSED", "objective_generation_id": "OG"}
task = {"task_id": "T", "base_state": "READY", "registration_source": "IMMUTABLE_TASK_RECORD", "publication_id": "TP"}
fake_core.ROOT = SOURCE
fake_core.research_task_records = fake_records
fake_core.Path = Path
fake_core.Any = object
fake_core.datetime = datetime
fake_core._dispatch_result_read_snapshot = lambda root: nullcontext()
fake_core.merged_definitions = lambda root: [dict(task)]
fake_core.reduce_definition = lambda t, events, **kwargs: {"task_id": t["task_id"], "state": "READY", "dispatch_state": "NEEDS_DISPATCH"}
tree = ast.parse((SOURCE / "tools/research_dispatch_core.py").read_text())
node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "effective_states")
exec(compile(ast.Module(body=[node], type_ignores=[]), "frozen-effective-states", "exec"), fake_core.__dict__)
fake_public.ROOT = SOURCE
fake_public._core = fake_core
fake_public.merged_definitions = fake_core.merged_definitions
fake_public.reduce_definition = fake_core.reduce_definition
fake_public.effective_states = fake_core.effective_states
for name, value in [("research_dispatch", fake_public), ("research_task_records", fake_records), ("research_result_records", fake_results)]:
    setattr(fake_tools, name, value)
    sys.modules["tools." + name] = value
sys.modules["tools"] = fake_tools
sys.modules["research_objective_records"] = fake_objectives
handoff = load("audit_handoff", SOURCE / "control_plane/research_handoff_scope_runtime.py")
parent = load("audit_parent", SOURCE / "control_plane/research_parent_objective_dispatch_gate.py")
handoff.install(SOURCE)
parent.install(SOURCE)
# The exact final bind performed by research_control_bootstrap.install.
fake_core.merged_definitions = fake_public.merged_definitions
enriched = fake_public.merged_definitions(SOURCE)[0]
direct = fake_public.reduce_definition(enriched, [], now=AT, root=SOURCE)
inventory = fake_public.effective_states([], now=AT, root=SOURCE)[0]
assert direct["dispatch_state"] == "PARENT_OBJECTIVE_CLOSED"
assert inventory["dispatch_state"] == "NEEDS_DISPATCH"

out = {
    "source_commit": "ce53f1afaaa14c3f7294d638f233f897207ac8c1",
    "scope": "synthetic pure-function and isolated wrapper-wiring probes; no live dispatch",
    "singleton_directions": {
        "seed_count": len(seeds),
        "winners_unchanged_when_B_claim_count_changes_0_to_100": base == penalized,
        "reason": "Task-count and unclaimed weights only affect the within-direction draw, which has one candidate here."
    },
    "one_degraded_candidate_disables_all_credit_multipliers": {
        "known_effective_weights": known["fair_selection"]["effective_priority_weights"],
        "degraded_effective_weights": degraded["fair_selection"]["effective_priority_weights"]
    },
    "objective_gate_wiring": {
        "direct_facade_reduce_definition": direct["dispatch_state"],
        "core_defined_effective_states": inventory["dispatch_state"],
        "public_and_core_reducer_identical": fake_public.reduce_definition is fake_core.reduce_definition,
        "limitation": "Other deployment-specific rebinding is outside this isolated source wiring probe; verify against native runtime."
    }
}
print(json.dumps(out, indent=2))
(HERE / "pure_selection_probes.json").write_text(json.dumps(out, indent=2) + "\n")
