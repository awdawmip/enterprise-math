"""Deterministic reconstruction of the p13 and p11 certificates.

Default: rebuild all three C++ runs. Add --saved to check the recorded
summaries, integer bounds and witness without rebuilding the C++ searches.
"""
import argparse
from fractions import Fraction as F
from itertools import accumulate
import json
from math import gcd, prod
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

import parameters

if not __debug__:
    raise RuntimeError("Do not use -O")
HERE = Path(__file__).resolve().parent
C = 2331


def execute(work, cpp, name, extra=(), args=()):
    binary = work / name
    run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Wpedantic",
         "-I", str(work), *extra, str(HERE / cpp), "-o", str(binary)], check=True)
    result = run([str(binary), *args], text=True, capture_output=True, check=True)
    return result.stdout, result.stderr


def allowed(b, p):
    # All prime factors of b must be strictly smaller than p.
    primes = 2*3*5*7*(11 if p == 13 else 1)
    while (d := gcd(b, primes)) > 1:
        b //= d
    return b == 1


def pair_census(p):
    """Exact coefficient counts independent of the C++ masks and torus grid."""
    n = C//(p*p)
    dp = [[0]*(C+1) for _ in range(n+1)]
    signed = [[0]*(C+1) for _ in range(n+1)]
    dp[0][0] = signed[0][0] = 1
    labels = 0
    for b in range((C+1)//p, p, -1):
        if not allowed(b, p):
            continue
        labels += 1
        t = b//p
        w = p*b-1
        for j in range(t, n+1):
            row, prev = dp[j], dp[j-t]
            for i in range(w, C+1):
                row[i] += prev[i-w]
        for j in range(n, t-1, -1):
            row, prev = signed[j], signed[j-t]
            for i in range(C, w-1, -1):
                row[i] -= prev[i-w]
    prefixes = [list(accumulate(row)) for row in dp]
    nonzero = [(q, w, v) for q, row in enumerate(signed)
               for w, v in enumerate(row) if v]

    def disjoint(a, b):
        return sum(v*prefixes[a-q][C-w]*prefixes[b-q][C-w]
                   for q, w, v in nonzero if q <= min(a, b))

    return labels, [row[-1] for row in prefixes], disjoint


def p13_bounds():
    a = [1]+[0]*13
    for q in range(1, 14):
        for _ in range(12):
            for t in range(q, 14):
                a[t] += a[t-q]
    bound = max(sum(a[k]*a[i-k]*a[j-k] for k in range(j+1))
                for i in range(7, 14) for j in range(1, i+1) if 14 <= i+j <= 16)
    assert max(a) < 2**32 and bound < 2**63 and 13**15 < 2**64
    return {"max_positive_count_without_cost": max(a),
            "max_absolute_sum_bound": bound, "key_range": 13**15}


def p13_control():
    # Previously reported over-budget q=3 sphere witness. Rebuild the
    # signs in the D(B)-D(A) shift convention by Python modular inversion.
    a, b = [18], [17, 19]
    h = [39, 21, 33, -8, 1, -19, 0, -2, 5, -3, -5, -4]
    z = [v+sum(u % 13 == r for u in a)-sum(u % 13 == r for u in b)
         for r, v in enumerate(h, 1)]
    digits = []
    for j in range(1, 7):
        m = 13**j
        raw = sum(pow(u, -j, m) for u in a)-sum(pow(u, -j, m) for u in b)
        assert (raw+sum(t*pow(i, -j, m) for i, t in enumerate(h, 1))) % m == 0

        def d(side):
            v = sum(pow(u, -j, m)-pow(u % 13, -j, m) for u in side) % m
            assert v % 13 == 0
            return v//13

        lift = sum(t*pow(i, -j, m) for i, t in enumerate(z, 1)) % m
        assert lift % 13 == 0 and lift//13 == (d(b)-d(a)) % (m//13)
        if j > 1:
            digits.append(lift//13)
    masses = [sum(13*u-1 for u in side)+sum((13*r-1)*max(sign*v, 0)
              for r, v in enumerate(h, 1)) for side, sign in [(a, 1), (b, -1)]]
    assert masses == [3124, 4260]
    return {"over_budget_masses": masses, "shift": digits}


def inspect13(rows):
    labels, sizes, disjoint = pair_census(13)
    schedule = [(a, q-a) for q in (16, 15, 14) for a in range(13, (q+1)//2-1, -1)]
    assert [tuple(r["q"]) for r in rows] == schedule
    for r, (a, b) in zip(rows, schedule, strict=True):
        assert r["mode"] == "smooth" and r["codes"] == 13**6
        assert r["profiles"] == [sizes[a], sizes[b]]
        assert r["disjoint"] == disjoint(a, b)
        assert 0 <= r["probes"] <= r["disjoint"] <= sizes[a]*sizes[b]
        assert r["lifts"] <= r["joint_lifts"] and r["light"] <= r["codes"]
        assert r["valid"] == r["exact"] == 0
    totals = {field: sum(r[field] for r in rows)
              for field in ("disjoint", "lifts", "probes", "exact", "valid")}
    totals["raw"] = sum(prod(r["profiles"]) for r in rows)
    return {"positive_labels": labels, "by_order": sizes,
            "bounds": p13_bounds(), "control": p13_control(),
            "totals": totals, "splits": rows}


def parse11(log):
    a, b, h = log.strip().splitlines()
    assert a.startswith("local candidate P_A ") and b.startswith("P_B ") and h.startswith("h ")
    return [list(map(int, part.split()[begin:])) for part, begin in ((a, 3), (b, 1), (h, 1))]


def inspect_witness(w):
    a, b, h = w
    assert len(h) == 10 and not set(a) & set(b)
    assert all(u > 11 and allowed(u, 11) for u in a+b)
    sides = [a.copy(), b.copy()]
    for r, t in enumerate(h, 1):
        sides[int(t < 0)] += [r]*abs(t)
    assert not set(sides[0]) & set(sides[1])
    masses = [sum(11*u-1 for u in side) for side in sides]
    assert max(masses) <= C
    signatures = [[sum(pow(u, -j, 11**j) for u in side) % 11**j
                   for j in range(1, 7)] for side in sides]
    assert signatures[0] == signatures[1]
    exact = [[sum(F(11*u-1, 11*u)**j for u in side)
              for j in range(7)] for side in sides]
    difference = [x-y for x, y in zip(*exact)]
    gap = 16*difference[2]-8*difference[1]
    assert gap == F(4320573923, 12757500) and gap > C-masses[1]
    assert all(0 <= 16*F(e, e+1)**2-8*F(e, e+1) <= e for e in range(1, C+1))
    return {"vertical_A_B_horizontal_difference": w, "masses": masses,
            "order": [sum(u//11 for u in side) for side in sides],
            "sizes": list(map(len, sides)), "six_modular_residues": signatures[0],
            "H_differences": list(map(str, difference)),
            "16H2_minus_8H1": str(gap), "remaining_right_mass": C-masses[1],
            "strict_excess": str(gap-(C-masses[1]))}


def inspect11(runs, witness):
    labels, sizes, disjoint = pair_census(11)
    c, lo, hi = parameters.parameters()
    for s in runs:
        assert s["p"] == 11 and s["valid"] == 1
        assert s["by_order"] == sizes and s["profiles"] == sum(sizes)
        assert s["positive_labels"] == labels
        assert s["overlaps"] == sum(s["overlaps_by_order"])
    assert len(runs) == 2
    assert runs[0]["overlaps_by_order"] == runs[1]["overlaps_by_order"]
    n = sum(disjoint(a, b)//(2 if a == b else 1)
            for a in range(20) for b in range(a+1) if 1 <= a+b <= 35)
    return {"projections": c, "lower": lo, "upper": hi,
            "max_width": max(x+y for x, y in zip(lo, hi))*2*C,
            "disjoint_pairs_before_grid": n, "runs": runs,
            "candidate": inspect_witness(witness)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--saved", action="store_true",
                        help="recheck saved counts and witness only, without running C++")
    args = parser.parse_args()
    if args.saved:
        old = json.loads((HERE/"results.json").read_text())
        rows = old["p13"]["splits"]
        both = old["p11"]["runs"]
        witness = old["p11"]["candidate"]["vertical_A_B_horizontal_difference"]
    else:
        with TemporaryDirectory() as directory:
            work = Path(directory)
            out, err = execute(work, "join.cpp", "join", args=("smooth",))
            assert not err
            rows = list(map(json.loads, out.splitlines()))
            (work/"parameters.hpp").write_text(parameters.header()+"\n")
            both = []
            witnesses = []
            for extra in [(), ("-DALTERNATE",)]:
                out, err = execute(work, "p11.cpp", "p11", extra=extra)
                both.append(json.loads(out))
                witnesses.append(parse11(err))
            assert witnesses[0] == witnesses[1]
            witness = witnesses[0]
    result = {"p13": inspect13(rows), "p11": inspect11(both, witness)}
    if args.saved:
        assert result == old
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
