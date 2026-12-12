"""Replay the stored RUP certificates with standard Python and a C++17 compiler."""
from array import array
from collections import Counter
from hashlib import sha256
from itertools import zip_longest
from pathlib import Path
import json
import lzma
import subprocess
import sys
import tempfile

from cnf import Formula
from control import check_positive
from roles import cases

ROOT = Path(__file__).resolve().parent
SHARDS = sorted(ROOT.glob("proof-*.jsonl.xz"))


def records():
    sources = [sys.stdin] if sys.argv[1:] == ["--stdin"] else SHARDS
    for source in sources:
        if source is sys.stdin:
            yield from map(json.loads, source)
        else:
            with lzma.open(source, "rt", encoding="ascii") as f:
                yield from map(json.loads, f)


def check_rup(exe, n, clauses, proof):
    data = array("i", [n, len(clauses), len(proof)])
    if data.itemsize != 4:
        raise ValueError("requires a native 32-bit int")
    for c in clauses:
        data.extend(c)
        data.append(0)
    for c in proof:
        if any(type(x) != int or not 1 <= abs(x) <= n for x in c):
            raise ValueError("invalid proof literal")
        data.extend(c)
        data.append(0)
    run = subprocess.run([exe], input=data.tobytes(), capture_output=True)
    if run.returncode == 0 and run.stdout == b"accepted\n":
        return True
    if run.returncode == 1 and b"invalid clause or invalid proof" in run.stderr:
        return False
    raise RuntimeError(run)


def controls(exe):
    four = [[1, 2], [1, -2], [-1, 2], [-1, -2]]
    checks = [
        check_rup(exe, 1, [[1], [-1]], []),
        check_rup(exe, 2, four, [[1]]),
        not check_rup(exe, 2, four, []),
        not check_rup(exe, 2, four[:2], [[-1]]),
        not check_rup(exe, 2, [[1, -1]], [[]]),
    ]
    if not all(checks):
        raise ValueError("RUP control failed")
    return check_positive((ROOT / "positive.txt").read_text(encoding="ascii"))


def verify(exe):
    positive = controls(exe)
    digest = sha256()
    by_gap = [[0, 0] for _ in range(12)]
    seen = set()
    stats = Counter()
    for k, (expected, record) in enumerate(zip_longest(cases(), records())):
        if expected is None or record is None:
            raise ValueError("wrong number of certificates")
        gap, size, h, a = expected
        hx, ax, cuts, proof = record
        key = (tuple(h), tuple(a))
        if hx != h or ax != a or key in seen:
            raise ValueError(f"duplicate or misassigned certificate at {k}")
        seen.add(key)
        by_gap[gap][size] += 1
        p = Formula(h, a)
        for kind, args in cuts:
            if any(type(i) != int for i in args):
                raise ValueError("invalid cut parameters")
            if kind == "cycle":
                p.cycle(args)
            elif kind == "merge":
                p.merge(*args)
            else:
                raise ValueError("unknown cut")
            stats[kind] += 1
        if not check_rup(exe, p.top, p.clauses, proof):
            raise ValueError(f"failed RUP check at case {k}")
        stats["cases"] += 1
        stats["unit_only"] += int(not proof)
        stats["proof_clauses"] += len(proof)
        stats["cnf_clauses"] += len(p.clauses)
        stats["variables"] += p.top
        digest.update((json.dumps(record, separators=(",", ":")) + "\n").encode("ascii"))
    return dict(
        by_gap_then_size=by_gap, totals=dict(stats), positive=positive,
        records_sha256=digest.hexdigest(), rup_controls_passed=5,
    )


def main():
    if sys.argv[1:] not in ([], ["--stdin"]):
        raise SystemExit("usage: python3 check.py [--stdin]")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "rup"
        subprocess.run(
            ["c++", "-std=c++17", "-O2", ROOT / "rup.cc", "-o", exe], check=True,
        )
        result = verify(exe)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
