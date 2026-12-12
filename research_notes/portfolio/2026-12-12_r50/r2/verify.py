#!/usr/bin/env python3
"""固定 X6 观察器。复算上下界，标准库及带 __int128 的 C++17 编译器即可。"""

import argparse
from collections import Counter
import hashlib
from itertools import combinations, product
import json
from math import gcd
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "fixed.json").read_text(encoding="utf-8"))
T = DATA["terms"]
C = DATA["capacities"]
V = [tuple(v) for v in DATA["vectors"]]
N = DATA["normals"]
P = DATA["points"]
E = DATA["edges"]
AXES = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def neg(a):
    return tuple(-x for x in a)


def gaps(v):
    x, y, z = v
    heights = (0, x+3*y+6*z, 3*x+12*y+30*z, 7*x+39*y+126*z)
    return tuple(abs(b-a) for a, b in combinations(heights, 2))


def directions():
    rows = {}
    for v in product(range(-10, 11), repeat=3):
        if next((x for x in v if x), 0) <= 0:
            continue
        if all(sum(max(0, s*x) for x in v) <= 10 for s in (-1, 1)):
            rows[v] = gaps(v)
    assert len(rows) == 1935 and all(any(r) for r in rows.values())
    return rows


# Positive strict rows A and equality rows Z define a relatively open cone.
# The coordinate rows are always in A, so the closure is pointed.
def rays(A, Z):
    found = set()
    for a, b in combinations(A+Z, 2):
        p = cross(a, b)
        g = gcd(*p)
        if not g:
            continue
        if max(p) <= 0:
            p = neg(p)
        if min(p) < 0 or any(dot(z, p) for z in Z):
            continue
        if all(dot(t, p) >= 0 for t in A):
            found.add(tuple(x//g for x in p))
    if all(any(dot(t, p) > 0 for p in found) for t in A):
        return found
    return set()


def comparison(term, row, k, l):
    # All six forms > 0 iff l F_v < k times the announced term.
    i, g = T[term]
    return [tuple(k*g*x-l*h*y for x, y in zip(c, C[i])) for c, h in zip(C, row)]


def upper(rows):
    bank = [rows[v] for v in V]
    kept = {}
    for v, r in rows.items():
        if not any(all(3*x <= 2*y for x, y in zip(w, r)) for w in bank):
            kept[v] = r
    assert len(kept) == 24 and set(V) <= kept.keys()
    stats = Counter()
    covers = []
    depths = Counter()
    budgets = Counter()
    outputs = set()

    def shape(node, depth, cost):
        if len(node) == 2:
            mask, term = node
            assert 0 <= mask < (1 << len(V)) and 0 <= term < len(T)
            outputs.add((mask, term))
            stats["leaves"] += 1
            stats["depth"] = max(depth, stats["depth"])
            stats["max_quadratics"] = max(cost, stats["max_quadratics"])
            return
        i, j, sign, yes, no = node
        assert 0 <= i < len(N) and -1 <= j < len(N) and sign in (-1, 1)
        stats["nodes"] += 1
        stats["quadratic_nodes"] += int(j >= 0)
        for child in (yes, no):
            shape(child, depth+1, cost+(j >= 0))

    def check_leaf(A, Z, R, mask, term):
        def weak(a):
            return all(dot(a, p) >= 0 for p in R)

        def impossible(forms):
            return any(weak(neg(a)) for a in forms) or not rays(A+forms, Z)

        single = False
        for v, row in kept.items():
            low = comparison(term, row, 1, 1)
            assert impossible(low)  # F_v >= announced value
            single |= all(weak(a) for a in low)
            high = comparison(term, row, 3, 2)
            if v in V and mask & (1 << V.index(v)):
                assert all(weak(a) and any(dot(a, p) > 0 for p in R) for a in high)
            else:
                assert impossible(high)
        if single:
            stats["single_direction_cones"] += 1
            return

        # Find two rows such that no point makes both scores too large.
        fail = {}
        for v in V:
            fail[v] = [neg(a) for a in comparison(term, rows[v], 1, 1) if not weak(a)]
        for u, v in combinations(V, 2):
            if all(not rays(A+[a, b], Z) for a in fail[u] for b in fail[v]):
                covers.append([mask, term, u, v])
                return
        raise AssertionError("unverified optimum")

    def walk(node, A, Z, R, depth, cost):
        if len(node) == 2:
            stats["nonempty_cones"] += 1
            stats["with_equalities"] += int(bool(Z))
            depths[str(depth)] += 1
            budgets[str(cost)] += 1
            check_leaf(A, Z, R, *node)
            return
        i, j, s, yes, no = node
        for signs in product((-1, 0, 1), repeat=1+(j >= 0)):
            a, z, test = A[:], Z[:], s
            for idx, sign in zip((i, j), signs):
                test *= sign
                if sign == 0:
                    z.append(N[idx])
                else:
                    a.append(N[idx] if sign > 0 else neg(N[idx]))
            r = rays(a, z)
            if r:
                walk(yes if test > 0 else no, a, z, r, depth+1, cost+(j >= 0))

    tree = DATA["tree"]
    shape(tree, 0, 0)
    walk(tree, AXES, [], AXES, 0, 0)
    assert stats["depth"] == 6 and stats["max_quadratics"] == 2
    assert stats["nonempty_cones"] == 205 and len(covers) == 2
    return dict(stats, two_direction_cones=covers, outputs=len(outputs),
                retained_directions=len(kept), cones_by_depth=depths, cones_by_budget=budgets)


def sign_of_ratio_difference(a, c, b, d):
    # Compare a/c to b/d. Denominators are ordered triples of coefficients
    # at degrees 0, 1, 3 in epsilon, with positive leading coefficient.
    for x, y in zip(c, d):
        n = a*y - b*x
        if n:
            return 1 if n > 0 else -1
    return 0


def label(rows, p, q, normal):
    assert all(col > (0, 0, 0) for col in zip(p, q, normal))
    den = [(dot(c, p), dot(c, q), dot(c, normal)) for c in C]
    assert min(den) > (0, 0, 0)
    cmp = sign_of_ratio_difference
    scores = []
    for row in rows.values():
        a, c = 0, den[0]
        for b, d in zip(row, den):
            if cmp(a, c, b, d) < 0:
                a, c = b, d
        if not scores or cmp(a, c, g, t) < 0:
            g, t = a, c
        scores.append((a, c))
    terms = [h for h, (i, f) in enumerate(T) if cmp(f, den[i], g, t) == 0]
    assert len(terms) == 1
    near = tuple(v for v, (a, c) in zip(rows, scores) if cmp(2*a, c, 3*g, t) < 0)
    return terms[0], near


def witnesses(rows):
    germs = []
    for a, b, k in E:
        germs += [(a, b, k, 1), (b, a, k, 1)]
    for a, b, edge in DATA["extra"]:
        germs.append((a, b, E[edge][2], 1))
    a, b, edge = DATA["reverse"]
    germs.append((a, b, E[edge][2], -1))
    assert len(germs) == 126 and len(set(germs)) == len(germs)
    out, names = [], {}
    for j, (a, b, k, s) in enumerate(germs):
        p, q = P[a], P[b] if s > 0 else neg(P[b])
        assert any(cross(p, q)) and dot(p, N[k]) == dot(q, N[k]) == 0
        pair = []
        for n in (N[k], neg(N[k])):
            key = label(rows, p, q, n)
            pair.append(names.setdefault(key, len(names)))
        assert (pair[0] != pair[1]) == (j < 125)
        out.append((a, b, k, s, *pair))
    assert len(names) == 35
    h = ""
    for type_name, name, matrix in (("Vec", "P", P), ("Vec", "N", N), ("Germ", "G", out)):
        h += f"constexpr {type_name} {name}[] = {{\n"
        h += "".join("    {" + ", ".join(map(str, r)) + "},\n" for r in matrix)
        h += "};\n"
    return h, {"germs": len(out), "labels": len(names),
               "direct_scores": 2*len(out)*len(rows), "sides": 2*len(out),
               "same_label_pair": out[-1], "header_sha256": hashlib.sha256(h.encode()).hexdigest()}


def run():
    if not __debug__:
        raise SystemExit("Python assertions must be enabled")
    parser = argparse.ArgumentParser()
    parser.add_argument("--sanitize", action="store_true",
                        help="enable UBSan and use a smaller direct-mapped cache")
    args = parser.parse_args()
    rows = directions()
    upper_result = upper(rows)
    header, pair_stats = witnesses(rows)
    with TemporaryDirectory() as folder:
        d = Path(folder)
        (d / "inputs.hpp").write_text(header, encoding="utf-8")
        opts = ["-O3"]
        if args.sanitize:
            opts = ["-O2", "-fsanitize=undefined", "-fno-sanitize-recover=all", "-DCACHE_BITS=19"]
        cmd = [os.environ.get("CXX", "g++"), "-std=c++17", "-Wall", "-Wextra",
               *opts, "-I", str(d), str(HERE / "lower.cpp"), "-o", str(d / "lower")]
        subprocess.run(cmd, check=True)
        lower = json.loads(subprocess.check_output([str(d / "lower")], text=True))
    assert lower["linear_root_pass"] == lower["product_root_pass"] == 0
    assert lower["smooth_root_pass"] == 0
    report = {"directions": len(rows), "upper": upper_result, "witnesses": pair_stats,
              "lower": lower, "K6": 2}
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    run()
