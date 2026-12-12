"""All 57 allowed denominators. Integer branch certificates, no lattice package required."""
from fractions import Fraction
from math import prod
from operator import mul
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")

L = 5040
D = [d for d in range(4, 2333) if L % d == 0]
M, N = len(D), len(D) - 7
S = 1 << 54


def dot(x, y):
    return sum(map(mul, x, y))


def det(rows):
    """Fraction-free elimination with row pivots."""
    a = [r[:] for r in rows]
    s, h = 1, 1
    for i in range(len(a) - 1):
        j = next(k for k in range(i, len(a)) if a[k][i])
        if i != j:
            s = -s
            a[i], a[j] = a[j], a[i]
        b = a[i][i]
        for k in range(i + 1, len(a)):
            for j in range(i + 1, len(a)):
                v = b * a[k][j] - a[k][i] * a[i][j]
                assert v % h == 0
                a[k][j] = v // h
        h = b
    return s * a[-1][-1]


def small_labels():
    report = {}
    for d, roots, hits in ((2, [4, 6, 18], [3, 5, 9, 70]),
                           (3, [5, 7, 24], [4, 6, 12, 90])):
        nodes = roots + hits

        def f(x):
            return sum(Fraction((t - 1) * t**6, x**6) *
                       prod(Fraction(x - w, t - w) for w in nodes if w != t)
                       for t in hits)

        a = [f(x) / (x - 1) for x in range(d + 1, 2333) if L % x == 0]
        assert min(a) == 0 and max(a) == 1 and f(d) > 2332
        report[d] = str(f(d))
    return report


def read_basis():
    raw = Path(__file__).with_name("basis.txt").read_text().splitlines()
    rows = [list(map(int, line.split())) for line in raw]
    assert (N, M) == (48, 55) and len(rows) == N
    assert [L // d for d in D[N:]] == list(range(9, 2, -1))
    assert all(len(r) == M for r in rows)
    assert det([r[:N] for r in rows]) == 1
    for j in range(7):
        vals = [(L // d)**j for d in D]
        assert all(dot(row, vals) == 0 for row in rows)
    return [[m * (d - 1) for m, d in zip(row, D)] for row in rows]


def selectors(B, scale):
    # Generate integer test vectors. The only needed properties of these
    # heuristics are checked separately in the bounds and at each cut.
    p = [[scale * (i == j) for i in range(M)] for j in range(M)]
    projections, g = [], []
    for v in B:
        projections.append(p)
        u = [dot(r, v) for r in p]
        diag = dot(u, v)
        assert diag > 0
        g.append(u)
        p = [[a - (x * y + diag // 2) // diag for a, y in zip(r, u)]
             for r, x in zip(p, u)]

    dual = [None] * N
    for i in reversed(range(N)):
        u = [scale * x for x in g[i]]
        for j in range(i + 1, N):
            w = dot(g[i], B[j])
            u = [x - w * y for x, y in zip(u, dual[j])]
        diag = dot(g[i], B[i])
        dual[i] = [(x + diag // 2) // diag for x in u]
    return projections, g, dual


def coefficient_bound(B, dual, scale, cap):
    residual = max(sum(abs(dot(u, v) - scale * (i == j)) for j, v in enumerate(B))
                   for i, u in enumerate(dual))
    assert 0 <= residual < scale
    width = max(max(0, max(u)) - min(0, min(u)) for u in dual)
    z = cap * width // (scale - residual)
    return {"row_error": residual, "width": width, "scale": scale, "bound": z}


def solve(B, cap, scale=S, iterations=10):
    P, g, dual = selectors(B, scale)
    bound = coefficient_bound(B, dual, scale, cap)
    Z = bound["bound"]
    axis = [dot(u, v) for u, v in zip(g, B)]
    slack = [Z * sum(abs(dot(u, v)) for v in B[:i]) for i, u in enumerate(g)]
    width = [cap * (max(0, max(u)) - min(0, min(u))) for u in g]
    forced = [[k for k in range(M) if all(v[k] == 0 for v in B[:i])]
              for i in range(N)]
    nodes = [0] * N
    budget = [0] * N
    cuts = [0] * N
    leaves = []

    def separate(i, known, y, a, b):
        # q's are suggestions only. Exclusion always requires the exact
        # support inequality on the original integer rows, at "return".
        y = y[:]
        for k in forced[i]:
            y[k] = 0
        q = y
        for _ in range(iterations):
            hi, lo = max(q), min(q)
            upper = a * max(hi, 0) - b * min(lo, 0)
            gap = scale * upper - dot(q, y)
            if gap < 0:
                assert all(q[k] == 0 for k in forced[i])
                error = Z * sum(abs(dot(q, v)) for v in B[:i])
                return dot(q, known) > upper + error
            if gap == 0:
                break
            # Seek a separating direction from another projected vertex.
            h, l = P[i][q.index(hi)], P[i][q.index(lo)]
            ac = a if hi > 0 else 0
            bc = b if lo < 0 else 0
            w = [ac * x - bc * z - t for x, z, t in zip(h, l, y)]
            den = 5 * dot(w, w)
            if den == 0:
                break
            q = [x - (8 * gap * z + den // 2) // den for x, z in zip(q, w)]
            for k in forced[i]:
                q[k] = 0
        return False

    def walk(i, started, r, y):
        if i < 0:
            if started:
                assert any(r)
                assert sum(max(t, 0) for t in r) <= cap
                assert sum(max(-t, 0) for t in r) <= cap
                assert all(t % (d - 1) == 0 for t, d in zip(r, D))
                leaves.append([[d, t // (d - 1)] for t, d in zip(r, D) if t])
            return
        v = dot(g[i], r)
        span = width[i] + slack[i]
        low = max(-Z if started else 0, -((span + v) // axis[i]))
        high = min(Z, (span - v) // axis[i])
        for z in range(low, high + 1):
            nodes[i] += 1
            known = [x + z * w for x, w in zip(r, B[i])]
            a = cap - sum(max(0, known[k]) for k in forced[i])
            b = cap - sum(max(0, -known[k]) for k in forced[i])
            if min(a, b) < 0:
                budget[i] += 1
                continue
            # y approximates the projection of known. Its accuracy is
            # irrelevant to soundness, since the test uses B and known.
            t = v + z * axis[i]
            update = [x + (t * w + axis[i] // 2) // axis[i] for x, w in zip(y, g[i])]
            if separate(i, known, update, a, b):
                cuts[i] += 1
                continue
            walk(i - 1, started or z != 0, known, update)

    walk(N - 1, False, [0] * M, [0] * M)
    return {"cap": cap, "global_coefficient": bound, "nodes_by_index": nodes,
            "budget_cuts": budget, "separator_cuts": cuts,
            "total": sum(nodes), "leaves_up_to_sign": sorted(leaves)}


def check_witness(w):
    pos = sum((d - 1) * max(n, 0) for d, n in w)
    neg = sum((d - 1) * max(-n, 0) for d, n in w)
    diff = [sum(n * Fraction(d - 1, d)**j for d, n in w) for j in range(8)]
    assert [pos, neg] == [2332, 2276]
    assert diff[:7] == [0] * 7 and diff[7] != 0
    return {"signed_denominators": w, "masses": [pos, neg],
            "H0_to_H7_differences": list(map(str, diff))}


def run():
    B = read_basis()
    a = solve(B, 2331)
    b = solve(B, 2332)
    assert not a["leaves_up_to_sign"] and len(b["leaves_up_to_sign"]) == 1
    return {"denominators": D, "small_label_values": small_labels(),
            "minor": 1, "search": a, "positive_control": b,
            "witness": check_witness(b["leaves_up_to_sign"][0])}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2))
