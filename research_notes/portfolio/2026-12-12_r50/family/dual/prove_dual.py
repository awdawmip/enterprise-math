"""Optional proof producer for a specified one-joint-escape part."""
from pathlib import Path
import json
import sys

from pysat.solvers import Glucose4

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "eleven"))
from prove import discover
from check_dual import name
from dual_formula import Dual
from orbits import PARTS, cases
from screen import screen


def solve(h, a, mode):
    p = Dual(h, a, mode)
    cuts = []
    while True:
        with Glucose4(bootstrap_with=p.clauses, with_proof=True) as solver:
            if solver.solve():
                cuts.append(discover(p, set(solver.get_model())))
                continue
            proof = []
            for line in solver.get_proof():
                if line.startswith("d"):
                    continue
                nums = list(map(int, line.split()))
                if nums[-1] != 0:
                    raise ValueError("malformed proof")
                proof.append(nums[:-1])
            return cuts, proof


if __name__ == "__main__":
    [part] = [p for p in PARTS if [name(p)] == sys.argv[1:]]
    for i, (h, a) in enumerate(cases(*part)):
        if screen(*part, h, a) == "cnf":
            cuts, proof = solve(h, a, part[-1])
            print(json.dumps([i, h, a, cuts, proof], separators=(",", ":")), flush=True)
