"""Replay 12-block certificates and count every assignment, including screened ones."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import lzma
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent
sys.path.insert(0, str(BASE))

from check import check_rup, controls
from full_formula import FullFormula
from full_roles import TRIPLES, cases, screen


def records():
    if sys.argv[1:] == ["--stdin"]:
        yield from map(json.loads, sys.stdin)
        return
    for file in sorted(ROOT.glob("proof-*.jsonl.xz")):
        with lzma.open(file, "rt", encoding="ascii") as stream:
            yield from map(json.loads, stream)


def verify(exe):
    controls(exe)
    stream = records()
    seen = set()
    digest = sha256()
    stats = Counter()
    by_block = {str(t): Counter() for t in TRIPLES}
    for i, (t, h, a) in enumerate(cases()):
        key = (tuple(h), tuple(a))
        if key in seen:
            raise ValueError("repeated assignment")
        seen.add(key)
        status = screen(t, h, a)
        stats[status] += 1
        by_block[str(t)][status] += 1
        if status != "cnf":
            continue
        record = next(stream, None)
        if not record or record[:3] != [i, h, a] or len(record) != 4:
            raise ValueError(f"missing or wrong certificate at {i}")
        p = FullFormula(h, a)
        proof = record[3]
        if not check_rup(exe, p.top, p.clauses, proof):
            raise ValueError(f"RUP rejected at {i}")
        stats["unit_only"] += int(not proof)
        stats["proof_clauses"] += len(proof)
        stats["cnf_clauses"] += len(p.clauses)
        stats["variables"] += p.top
        digest.update((json.dumps(record, separators=(",", ":")) + "\n").encode("ascii"))
    if any(True for _ in stream):
        raise ValueError("unused certificate")
    stats["cases"] = len(seen)
    return dict(
        totals=stats, by_triple=by_block, records_sha256=digest.hexdigest(),
    )


def main():
    if sys.argv[1:] not in ([], ["--stdin"]):
        raise SystemExit("usage: python3 check_full.py [--stdin]")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "rup"
        subprocess.run(
            ["c++", "-std=c++17", "-O2", BASE / "rup.cc", "-o", exe], check=True,
        )
        result = verify(exe)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
