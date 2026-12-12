"""Reproduce the two new POWER bindings and their exact Source dependencies."""
import argparse
import json
from pathlib import Path

from check_source import PROOF, MAP, digest, git, require, verify_native, verify_source

EXPANDED = "26c7779d5dcecf4059111f6a8bc47bd4acc21247"
VERIFIED = "c18b456722a2cb1a2085a384b0225e01345f1386"
FILES = "4bf9de251b5a500124bd1a8f7c70e40dc1e12d004025d2cc15a4a43f3d67f039"
FULL = "6a257e6e5307c963081d5a201f7b6a7dd2fed3ff8c5c91152a82881399e52081"
PENDING = "0f95fc1a975ab640debaa5b7900b3e6873b9131eaa1adb22f8907221b4987e8c"
NEW = {"RS-POWER-TRACE-LOCAL-GAP-CERTIFICATE-20261212": "TP2-37EFC9F828B57BF0C293",
       "RS-POWER-TRACE-PAIRED-WINDOW-REJECTION-20261212": "TP2-59598EF07247D94C4B1A"}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rows", nargs=2, type=Path, metavar=("FULL", "PENDING"))
    args = ap.parse_args()
    original, expanded = [json.loads(git("show", ref + ":" + MAP)) for ref in (PROOF, EXPANDED)]
    a, b = [data["task_assignments"] for data in (original, expanded)]
    require({k: v for k, v in b.items() if k not in NEW} == a, "unexpected changes")
    require(all(b[k]["publication_id"] == pid and b[k]["kind"] == "RESEARCH" and
                b[k]["mother_problem_id"] == "OBJ-POWER-RESEARCH-TRANSFER-20261124"
                for k, pid in NEW.items()), "incorrect POWER destination")
    old = verify_source(PROOF, original)
    for rev in (EXPANDED, VERIFIED):
        files = verify_source(rev, expanded, binding_count=353, formal_count=139, manifest_hash=FILES)
        require(all(files[k] == v for k, v in old.items()), "prior bytes changed")
    if not args.rows:
        print("Two new publications, one existing mother. Public Source checks only.")
        return
    full, pending = [sorted(json.loads(p.read_bytes()), key=lambda r: r["task_id"]) for p in args.rows]
    require(digest(full) == FULL and digest(pending) == PENDING, "expanded rows")
    require(len(full) == len({r["task_id"] for r in full}) == 556 and len(pending) == 352, "inventory size")
    require([r for r in full if r["dispatch_state"] == "NEEDS_DISPATCH"] == pending, "subset")
    require({r["task_id"]: r["publication_id"] for r in pending if r["task_id"] in NEW and
             r["state"] == "READY" and r["kind"] == "RESEARCH"} == NEW, "new rows")
    verify_native(original, *([r for r in rows if r["task_id"] not in NEW] for rows in (full, pending)))
    print("Expanded historical inventory matched. 556 tasks, 352 pending, 353 bindings.")


if __name__ == "__main__":
    main()
