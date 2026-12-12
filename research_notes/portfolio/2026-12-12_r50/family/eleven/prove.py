"""Optional proof producer. The independent replay imports no SAT library."""
import json
import sys
from itertools import combinations
from pysat.solvers import Glucose4

from cnf import Formula
from roles import cases


def discover(p, model):
    """A closed component may have a spurious fixed point. Supply its edges."""
    selected = {
        i: next(v for v in options if v in model)
        for i, options in enumerate(p.choices) if i
    }
    seen = set()
    for i in selected:
        path = []
        j = i
        while j and j not in seen:
            path.append(j)
            seen.add(j)
            j = p.transitions[selected[j]]
        if j not in path:
            continue
        edges = [selected[v] for v in path[path.index(j):]]
        k = len(p.clauses)
        p.cycle(edges)
        if any(not any(lit in model for lit in c) for c in p.clauses[k:]):
            return ["cycle", edges]
        del p.clauses[k:]

    def observe(row, u, v):
        return tuple(
            tuple(x in model for i, x in enumerate(field) if i not in (u, v))
            + (field[u] in model or field[v] in model,)
            for field in row
        )

    for u, v in combinations(p.R, 2):
        obs = [observe(row, u, v) for row in p.rows]
        if all(obs[i] != obs[j] for i, j in p.pairs):
            p.merge(u, v)
            return ["merge", [u, v]]
    raise ValueError("remaining candidate")


def solve(h, a):
    p = Formula(h, a)
    cuts = []
    while True:
        with Glucose4(bootstrap_with=p.clauses, with_proof=True) as solver:
            if solver.solve():
                cuts.append(discover(p, set(solver.get_model())))
                continue
            proof = []
            for line in solver.get_proof():
                if not line.startswith("d"):
                    nums = list(map(int, line.split()))
                    if nums[-1] != 0:
                        raise ValueError("malformed proof")
                    proof.append(nums[:-1])
            return [h, a, cuts, proof]


def main():
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    for i, (gap, size, h, a) in enumerate(cases()):
        if i < start:
            continue
        print(i, gap, size, file=sys.stderr, flush=True)
        print(json.dumps(solve(h, a), separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
