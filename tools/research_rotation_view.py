#!/usr/bin/env python3
"""Build the read-only console index. No Task, allocation, clock or network writes."""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
from typing import Any

if __package__:
    from . import research_equal_share as policy
else:
    import research_equal_share as policy

ROOT = Path(__file__).resolve().parents[1] / "research_controls"
MAP = "mother_problem_allocation_map.json"
LEDGER = "mother_problem_service_ledger.json"
VIEW = "mother_problem_console.json"
SCHEMA = "ENTERPRISE_MATH_ROTATION_VIEW_V1"
EVIDENCE = re.compile(r"https://github\.com/awdawmip/enterprise-math/blob/[0-9a-f]{40}/research_notes/[A-Za-z0-9._/-]+")


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def _unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON keys")
    return obj


def parse(raw: bytes) -> dict:
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique)
    require(isinstance(obj, dict), "expected a JSON object")
    return obj


def group_counts(ledger: dict) -> tuple[Counter, dict]:
    """Check the existing ledger within its own epoch, without event replay."""
    policy._validate_ledger(ledger)
    served, inflight, states, active, last = Counter(), Counter(), Counter(), {}, {}
    for key, run in ledger["runs"].items():
        policy.nonempty(key, "run_id")
        require(key == run["run_id"], "run identity drift")
        state = run["state"]
        require(state in policy.ACTIVE | policy.TERMINAL, "unrecognized reservation state")
        states[state] += 1
        group = run["mother_problem_id"]
        policy.nonempty(group, "mother_problem_id")
        if state == "YIELDED":
            policy.clock(run["ended_at"])
            served[group] += 1
            if group not in last or policy.clock(last[group]) < policy.clock(run["ended_at"]):
                last[group] = run["ended_at"]
        if state in policy.ACTIVE:
            policy.nonempty(run.get("worker_id"), "worker_id")
            require(run["worker_id"] not in active, "two active reservations for a worker")
            active[run["worker_id"]] = key
            inflight[group] += 1
    require(active == ledger["active_run_by_worker"], "incomplete worker index")
    for group in set(ledger["groups"]) | set(served) | set(inflight):
        row = ledger["groups"].get(group, {})
        require(row.get("served_slots") == served[group] and row.get("inflight_slots") == inflight[group],
                f"cached counters disagree with the reservation ledger at {group}")
    return states, last


def build(map_bytes: bytes, ledger_bytes: bytes) -> dict[str, Any]:
    """Only public routing fields. Never copy authors' notes or run payloads."""
    mapping, ledger = parse(map_bytes), parse(ledger_bytes)
    groups = policy._groups(mapping)
    require(bool(groups), "missing roster")
    states, last = group_counts(ledger)
    require(type(ledger["revision"]) is int, "invalid ledger revision type")
    policy.nonempty(ledger["epoch_id"], "epoch_id")
    policy.nonempty(mapping.get("inventory_snapshot_id"), "inventory_snapshot_id")
    data = {
        "schema": SCHEMA, "execution_authorized": False, "authority": "READ_ONLY_INDEX",
        "map_sha256": sha256(map_bytes).hexdigest(), "ledger_sha256": sha256(ledger_bytes).hexdigest(),
        "mapping_time": mapping["as_of"], "inventory_snapshot_id": mapping["inventory_snapshot_id"],
        "epoch": ledger["epoch_id"], "revision": ledger["revision"],
        "updated_at": ledger.get("updated_at") or ledger["created_at"],
        "quantum_seconds": policy.QUANTUM_SECONDS, "run_states": dict(sorted(states.items())),
        "groups": [], "bindings": [],
    }
    policy.clock(data["mapping_time"])
    policy.clock(data["updated_at"])
    locations = {}
    for ident, group in sorted(groups.items()):
        require(group.get("group_kind") in ("SCIENTIFIC", "GOVERNANCE"), "unrecognized group kind")
        policy.nonempty(group.get("status"), "group status")
        title = policy.nonempty(group.get("display_title_zh") or group.get("title"), "title")
        available = policy._budget_available(group)
        bucket = ledger["groups"].get(ident, {})
        row = dict(id=ident, title=title, kind=group["group_kind"], status=group["status"],
                   available=available, served=bucket.get("served_slots", 0),
                   inflight=bucket.get("inflight_slots", 0))
        if ident in last:
            row["last_yield"] = last[ident]
        if policy._scientific_open(group) and not available:
            row.update(recheck_after=group["recheck_after"],
                       reason=group.get("recovery_condition") or group["availability_reason"])
        frontier = group.get("portable_frontier")
        if frontier:
            require(frontier.get("native_claim_or_result_granted") is False,
                    "portable frontier must retain its nonauthorizing boundary")
            row.update(unit=policy.nonempty(frontier["unit"], "unit"),
                       next=policy.nonempty(frontier["bounded_next_action_and_acceptance"], "next action"))
        if group.get("evidence"):
            require(isinstance(group["evidence"], list), "evidence array required")
            row["evidence"] = group["evidence"][-1]
            policy.nonempty(row["evidence"], "evidence")
        update = group.get("research_update")
        if update is not None:
            require(group["group_kind"] == "SCIENTIFIC" and update.get("status") == "AUTHOR_EVIDENCE"
                    and update.get("service_credit") is False, "foreground evidence cannot grant service")
            policy.clock(update["at"])
            link = policy.nonempty(update["source"], "evidence link")
            require(EVIDENCE.fullmatch(link) and not {"", ".", ".."}.intersection(link.split("/")[3:])
                    and link in group.get("evidence", []), "missing immutable research note")
            row.update(note=policy.nonempty(update.get("summary_zh"), "progress summary"),
                       note_at=update["at"], evidence=link)
        locations[ident] = len(data["groups"])
        data["groups"].append(row)
    for task, item in sorted(mapping["task_assignments"].items()):
        policy.nonempty(task, "task_id")
        pid = policy.nonempty(item.get("publication_id"), "publication_id")
        require(item.get("status") == "MAPPED" and item.get("kind") in ("RESEARCH", "GOVERNANCE"),
                "only current mapped bindings supported")
        mid = item["mother_problem_id"]
        require(mid in locations, "unknown mother")
        require(item.get("source_ref") == f"research_task_records/{task}/{pid}.json", "source path mismatch")
        data["bindings"].append([task, pid, locations[mid], item["kind"]])
    return data


def encode(data: dict) -> bytes:
    # One group/binding per line keeps incremental map updates reviewable.
    def compact(item):
        return json.dumps(item, ensure_ascii=False, separators=(",", ":"), sort_keys=True, allow_nan=False)
    head = {k: v for k, v in data.items() if k not in {"groups", "bindings"}}
    chunks = [compact(head)[:-1]]
    for field in ("groups", "bindings"):
        rows = ",\n".join("    " + compact(item) for item in data[field])
        chunks.append(f',\n  "{field}":[\n{rows}\n  ]')
    return ("".join(chunks) + "}\n").encode("utf-8")


def check_inventory(data: dict, rows: list[dict]) -> dict:
    """Report join gaps for a supplied complete inventory, never dispatch."""
    index = {(task, pid): (group, kind) for task, pid, group, kind in data["bindings"]}
    tasks, counts, unmapped, pending = set(), Counter(), [], Counter()
    for row in rows:
        task, pid, state = row["task_id"], row.get("publication_id"), row["dispatch_state"]
        policy.nonempty(task, "inventory Task")
        policy.nonempty(state, "dispatch state")
        require(task not in tasks, f"duplicate inventory Task {task}")
        tasks.add(task)
        counts[state] += 1
        if state not in {"NEEDS_DISPATCH", "AWAITING_REVIEW"}:
            continue
        binding = index.get((task, pid))
        if not binding or binding[1] != row["kind"]:
            unmapped.append([task, pid])
        elif state == "NEEDS_DISPATCH" and row["kind"] == "RESEARCH":
            pending[binding[0]] += 1
    eligible = [(g["served"] + g["inflight"], g["id"]) for g in data["groups"] if g["available"]]
    low = min((score for score, _ in eligible), default=None)
    return dict(tasks=len(tasks), dispatch_counts=dict(sorted(counts.items())),
                unmatched=sorted(unmapped), research_candidates=sum(pending.values()),
                recent_author_notes=sum("note" in g for g in data["groups"]),
                eligible=len(eligible), scores=dict(sorted(Counter(s for s, _ in eligible).items())),
                minimum=[mid for score, mid in eligible if score == low],
                max_children=max(pending.values(), default=0), execution_authorized=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="replace only the derived read-only view")
    ap.add_argument("--inventory", type=Path, help="optional complete native row array, kept local")
    args = ap.parse_args()
    doc = build((ROOT / MAP).read_bytes(), (ROOT / LEDGER).read_bytes())
    body = encode(doc)
    if args.inventory:
        report = check_inventory(doc, json.loads(args.inventory.read_text(encoding="utf-8")))
        print(json.dumps(report, ensure_ascii=False, sort_keys=True))
        require(not report["unmatched"], "refresh the original source map before publishing")
    target = ROOT / VIEW
    if args.write:
        target.write_bytes(body)
    require(target.exists() and target.read_bytes() == body, "stale rotation view, rebuild with --write")
    print(f"{len(doc['groups'])} groups, {len(doc['bindings'])} bindings, ledger r{doc['revision']}, "
          f"{len(body)} bytes, sha256={sha256(body).hexdigest()}")


if __name__ == "__main__":
    main()
