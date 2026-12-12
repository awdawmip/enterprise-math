"""Independent replay of each one-joint-escape branch."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent / "eleven"
sys.path.insert(0, str(BASE))

from check import check_rup, controls
from dual_formula import Dual
from orbits import PARTS, cases
from screen import screen


def name(part):
    return "-".join(map(str, part))


def verify_part(exe, part, source=None):
    """With a supplied text stream this function never calls a SAT solver."""
    if source is None:
        from prove_dual import solve
    else:
        stream = map(json.loads, source)
    seen = set()
    digest = sha256()
    stats = Counter()
    for i, (h, a) in enumerate(cases(*part)):
        key = tuple(h), tuple(a)
        if key in seen:
            raise ValueError("duplicate assignment")
        seen.add(key)
        reason = screen(*part, h, a)
        stats[reason] += 1
        if reason != "cnf":
            continue
        if source is None:
            cuts, proof = solve(h, a, part[-1])
            record = [i, h, a, cuts, proof]
        else:
            record = next(stream, None)
        if not record or len(record) != 5 or record[:3] != [i, h, a]:
            raise ValueError(f"missing or misassigned certificate {part} {i}")
        p = Dual(h, a, part[-1])
        for kind, args in record[3]:
            if any(type(j) != int for j in args):
                raise ValueError("invalid cut")
            if kind == "cycle":
                p.cycle(args)
            elif kind == "merge":
                p.merge(*args)
            else:
                raise ValueError("unknown cut")
            stats[kind] += 1
        proof = record[4]
        if not check_rup(exe, p.top, p.clauses, proof):
            raise ValueError(f"invalid RUP certificate {part} {i}")
        stats["proof_clauses"] += len(proof)
        stats["cnf_clauses"] += len(p.clauses)
        stats["variables"] += p.top
        stats["unit_only"] += int(not proof)
        digest.update((json.dumps(record, separators=(",", ":")) + "\n").encode("ascii"))
    if source is not None and any(True for _ in stream):
        raise ValueError("unused certificate")
    stats["cases"] = len(seen)
    return dict(stats=stats, records_sha256=digest.hexdigest())


def report(results):
    total = Counter()
    for result in results.values():
        total.update(result["stats"])
    return dict(parts=results, total=total)


def main():
    stdin = "--stdin" in sys.argv[1:]
    requested = [arg for arg in sys.argv[1:] if arg != "--stdin"]
    parts = [p for p in PARTS if not requested or name(p) in requested]
    if (requested and len(parts) != len(requested)) or (stdin and len(parts) != 1):
        raise SystemExit("usage: check_dual.py [part ...] [--stdin for one part]")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "rup"
        subprocess.run(
            ["c++", "-std=c++17", "-O2", BASE / "rup.cc", "-o", exe], check=True,
        )
        controls(exe)
        results = {name(p): verify_part(exe, p, sys.stdin if stdin else None) for p in parts}
    print(json.dumps(report(results), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
