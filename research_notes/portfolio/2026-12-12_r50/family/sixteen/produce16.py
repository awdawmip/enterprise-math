"""Generate an ASCII reverse-unit-propagation proof and the invoked cycle clauses."""
import argparse
from array import array
from hashlib import blake2b
import json
from pathlib import Path

import pysolvers
from pysat.solvers import Glucose4
from endmodel import EndModel, PARTS


def cuts(p, model):
    selected = [next((g for g in row if g in model), None) for row in p.choices]
    seen = set()
    for start in range(1, len(selected)):
        path = []
        j = start
        while j and j not in seen:
            path.append(j)
            seen.add(j)
            j = p.transitions[selected[j]]
        if j in path:
            cycle = [selected[k] for k in path[path.index(j):]]
            for clause in p.cycle(cycle):
                if not any(x in model for x in clause):
                    yield clause


def produce(part, path, model=EndModel, hint=False):
    p = model(part)
    selected = []
    with Glucose4(bootstrap_with=p.clauses, with_proof=True) as solver:
        while solver.solve():
            clauses = list(cuts(p, set(solver.get_model())))
            if not clauses:
                raise ValueError("unresolved assignment", part)
            for c in clauses:
                solver.add_clause(c)
            selected.extend(clauses)
        with path.open("x", encoding="ascii", newline="\n") as out:
            print(json.dumps(selected, separators=(",", ":")), file=out)
            # Stream the same lines as Glucose4.get_proof() in python-sat 1.9.dev27.
            # The largest part would otherwise hold both full copies in memory.
            pysolvers.flushpr(solver.prfp)
            solver.prfile.seek(0)
            ids = {}
            keep = array("i", [0])
            for line in solver.prfile:
                deleting = line.startswith(b"d")
                if hint:
                    # Optional expiry hints only. A missing hint keeps the clause.
                    raw = line[1:] if deleting else line
                    key = blake2b(b" ".join(sorted(raw.split())), digest_size=16).digest()
                    if deleting:
                        i = ids.pop(key, None)
                        if i is not None:
                            keep[i] = len(keep) - 1
                    else:
                        ids[key] = len(keep)
                        keep.append(0)
                if not deleting:
                    print(line.rstrip().decode("ascii"), file=out)
        if hint:
            with path.with_suffix(".keep").open("x", encoding="ascii", newline="\n") as out:
                for x in keep[1:]:
                    print(x, file=out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", choices=PARTS)
    parser.add_argument("proof", type=Path, help="a new file")
    args = parser.parse_args()
    produce(args.part, args.proof, hint=args.part == "right15")
