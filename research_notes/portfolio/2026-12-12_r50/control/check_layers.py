"""Audit the two RH bindings and preserve the earlier POWER inventory."""
from collections import Counter
import argparse
import json
from pathlib import Path

from check_expansion import EXPANDED, FILES, FULL, PENDING
from check_source import MAP, digest, git, require, verify_source

AT = "c3ce80dfbd826da271be7c025f77fa811fde5dd7"
REPLAY = "41423fa71e8363d49a95576783231840efbd24ae"
MANIFEST = "f46631eae1f71401fe615e4856e4fe717deff0b01322731f21dce51695dab7ed"
ALL_ROWS = "075e84fc981710cd5762b1133846bb45a411cbb405380e19c0fa754174b14fc8"
SUBSET = "8e99cbc8d7ba1aa7c66e3e072906c527c7782ceaba32cc74d4b3a8362bb7b3e1"
NEW = {"RS-RH-GROWING-FACTOR-LAYERS-20261212": "TP2-FADB0129CE58C035411F",
       "RS-RH-CRITICAL-JOINT-ENERGY-20261212": "TP2-52A2E811A3B03EE92247"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs=2, type=Path, metavar=("FULL", "PENDING"))
    args = parser.parse_args()
    old, current = (json.loads(git("show", ref + ":" + MAP)) for ref in (EXPANDED, AT))
    a, b = [m["task_assignments"] for m in (old, current)]
    require({k: v for k, v in b.items() if k not in NEW} == a, "old assignments")
    for k, pid in NEW.items():
        require(b[k]["publication_id"] == pid and b[k]["kind"] == "RESEARCH" and
                b[k]["mother_problem_id"] == "OBJ-RH-COMPOSITE-ROAD-UNIFORM-ENERGY", k)
    earlier = verify_source(EXPANDED, old, binding_count=353, formal_count=139, manifest_hash=FILES)
    for rev in (AT, REPLAY):
        later = verify_source(rev, current, binding_count=355, formal_count=139, manifest_hash=MANIFEST)
        require(all(later[path] == data for path, data in earlier.items()), "old bytes")
    if not args.rows:
        print("Two RH publications on one existing mother. Public Source checks only.")
        return
    full, pending = [sorted(json.loads(p.read_bytes()), key=lambda r: r["task_id"]) for p in args.rows]
    require(len(full) == len({r["task_id"] for r in full}) == 558 and len(pending) == 354, "sizes")
    require([r for r in full if r["dispatch_state"] == "NEEDS_DISPATCH"] == pending, "subset")
    for rows, prev, latest in ((full, FULL, ALL_ROWS), (pending, PENDING, SUBSET)):
        require(digest(rows) == latest, "current digest")
        require(digest([r for r in rows if r["task_id"] not in NEW]) == prev, "all earlier fields")
    require({r["task_id"]: r["publication_id"] for r in pending if r["task_id"] in NEW and
             r["state"] == "READY" and r["kind"] == "RESEARCH"} == NEW, "two ready tasks")
    bindings = {r["task_id"]: (r["publication_id"], r["kind"]) for r in full
                if r["dispatch_state"] in {"NEEDS_DISPATCH", "AWAITING_REVIEW"}}
    require(bindings == {k: (v["publication_id"], v["kind"]) for k, v in b.items()}, "binding")
    require(Counter((r["kind"], r["state"]) for r in pending) == {
        ("RESEARCH", "READY"): 222, ("RESEARCH", "HANDOFF_READY"): 95,
        ("RESEARCH", "FROZEN_RETURN"): 11, ("GOVERNANCE", "READY"): 16,
        ("GOVERNANCE", "HANDOFF_READY"): 10}, "states")
    print("Confirmed 558 tasks, 354 pending, 355 bindings. The prior 556 records match exactly.")


if __name__ == "__main__":
    main()
