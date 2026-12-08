"""Same-threshold control: primes versus a random set of density 1/log n.

Both sets are restricted to p1 > y with the SAME y, so the comparison is free
of the K(a) continuum model and of the p<2 boundary.  If the prime deficit is
a small-prime boundary effect, the ratio M0_prime(y)/M0_random(y) must rise
toward 1 as y grows.  If it stays flat, the deficit is a bulk multiplicative
effect (a singular-series-type constant).
"""

import argparse
import json
import math
import random

import boundary_scan as B


def random_set(limit, seed):
    rng = random.Random(seed)
    return [n for n in range(2, limit + 1) if rng.random() < 1.0 / math.log(n)]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("x", type=int)
    ap.add_argument("--nbins", type=int, default=16)
    ap.add_argument("--seed", type=int, default=20261208)
    ap.add_argument("--thresholds", default="2,3,5,7,11,31,101,317")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    th = [int(t) for t in args.thresholds.split(",")]
    limit = 2 * math.isqrt(args.x) + 2
    ps = random_set(limit, args.seed)
    res = B.scan(args.x, args.nbins, th, ps=ps)
    res["kind"] = "random"
    res["seed"] = args.seed
    res["set_size"] = len(ps)
    out = args.out or f"boundary_random_{args.x}.json"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=2)
        fh.write("\n")
    print(f"x={args.x} random set={len(ps)} total M0={res['total_M0']:.1f}")
    for i, y in enumerate(th):
        m = sum(b["M0_restricted"][i] for b in res["bins"])
        c = sum(b["count_restricted"][i] for b in res["bins"])
        print(f"  p1>{y:5d}  M0={m:14.1f}  count={c:10d}")
