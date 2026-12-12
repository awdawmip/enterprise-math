"""Optional RUP producer for each assignment that survives the direct screen."""
from pathlib import Path
import json
import sys
from pysat.solvers import Glucose4

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from full_formula import FullFormula
from full_roles import cases, screen


def solve(h, a):
    p = FullFormula(h, a)
    with Glucose4(bootstrap_with=p.clauses, with_proof=True) as solver:
        if solver.solve():
            raise ValueError("unexpected survivor")
        proof = []
        for line in solver.get_proof():
            if not line.startswith("d"):
                nums = list(map(int, line.split()))
                if nums[-1] != 0:
                    raise ValueError("malformed proof")
                proof.append(nums[:-1])
        return proof


if __name__ == "__main__":
    for i, (t, h, a) in enumerate(cases()):
        if screen(t, h, a) == "cnf":
            print(json.dumps([i, h, a, solve(h, a)], separators=(",", ":")), flush=True)
