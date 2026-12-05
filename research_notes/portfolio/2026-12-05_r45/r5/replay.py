"""Rebuild the endpoint game using full scalar supports on the five named labels."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("generator", nargs="?", type=Path,
                    default=HERE / "../../../../research_checks/R5_F8_REBUILD_20261202_695bbd77.js")
args = parser.parse_args()
packet = json.loads(subprocess.check_output(["node", str(HERE / "check.js"), str(args.generator), "--rows"]))
L = 25845652773852463277015040000
labels = [18, 24, 17, 82, 34]
actions = {}
for row in packet["rows"]:
    centers = [2 * int(value) for value in row["centers"]]
    endpoints = {x + delta for x in centers for delta in (-L, L)}
    masks = {tuple(i for i, x in enumerate(centers) if abs(x - y) <= L) for y in endpoints}
    maximal = tuple(sorted(s for s in masks if not any(set(s) < set(t) for t in masks)))
    actions[maximal] = min(actions.get(maximal, row["price"]), row["price"])
    assert [h for h, c in zip(labels, centers) if abs(int(row["answer"]) - c) > L] == row["excluded"]

@lru_cache(None)
def value(capacities):
    if sum(c > 0 for c in capacities) <= 1:
        return 0
    answer = float("inf")
    for supports, price in actions.items():
        successors = {tuple(c if i in support else max(0, c-1)
                            for i, c in enumerate(capacities)) for support in supports}
        if capacities not in successors:
            answer = min(answer, price + max(value(state) for state in successors))
    return answer

exact = {f:value((f+1,)*5) for f in range(7)}
assert all(v == 735+950*f for f, v in exact.items())
for f in [*range(501), 1000, 10000, 10**12 + 145]:
    q, rem = divmod(f,214)
    F, T = f+1, 735+950*f
    # Joint-low, A-only, B-only schedule after high exits. q=0 has a simultaneous low exit.
    h_bound = 519*F + 223*f
    j_bound = 296*F + 296*f
    a_bound = 735*F - q + 215*f
    b_bound = (735*F + 213*q) + 214*f
    assert max(h_bound, j_bound, a_bound, b_bound) == T-q
    assert min(q+1, f-213*(q+1)) <= q
    assert f - 213*q == q+rem
print(json.dumps({"distinct_support_actions":len(actions), "five_label_minimax":exact,
                  "states":value.cache_info().currsize,
                  "f213_exact":735+950*213, "f214_bounds":[735+950*214-1,735+950*214]}))
