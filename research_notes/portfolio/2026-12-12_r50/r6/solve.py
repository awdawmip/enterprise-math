"""The complete all-real-time minimum denominator of the public 1228 model."""
import argparse
import ast
from fractions import Fraction as F
from functools import cmp_to_key
from hashlib import sha256
from itertools import product
import json
from math import gcd, isqrt, prod

from geometry import Model, Section, cross, det2, dot, scale, support_lines
from rebuild import source


def digest(item):
    return sha256(json.dumps(item, separators=(",", ":"), sort_keys=True).encode()).hexdigest()


def seed():
    code = source("2026-12-01_r6_prefix1226_verify.py")
    return [ast.literal_eval(next(s[len(key):] for s in code.splitlines() if s.startswith(key)))
            for key in ("V=", "ws=")]


def direction_order(lines):
    def cmp(i, j):
        a, b = lines[i][1:3]
        u, v = lines[j][1:3]
        half1 = b < 0 or (b == 0 and a < 0)
        half2 = v < 0 or (v == 0 and u < 0)
        if half1 != half2:
            return int(half1) - int(half2)
        return sign(b * u - a * v)
    return sorted(range(len(lines)), key=cmp_to_key(cmp))


def polygon(lines, order, T):
    # T=0 is a code for the limit only.
    cuts = []
    for i in order:
        x, y, z, a, b = lines[i]
        cuts.append((x * T**2 - a - b * T, y * T**2, z * T**2) if T else (x, y, z))
    vertices = [cross(c, d) for c, d in zip(cuts, cuts[1:] + cuts[:1])]
    assert all(x[0] > 0 for x in vertices)
    assert all(dot(x, c) <= 0 for x in vertices for c in cuts)
    return cuts, vertices


def improve(points, V):
    """A chart search on rounded sample coordinates. It proves no bounds."""
    selected = points[::4]

    def project(v):
        return [(10**260 * dot(v, x) + x[0] // 2) // x[0] for x in selected]

    basis = [project(v) + list(v) for v in V]

    def gram():
        mu = [[F(0)] * 3 for _ in range(3)]
        vectors, length = [], []
        for i, v in enumerate(basis):
            u = v[:len(selected)]
            for j in range(i):
                c = mu[i][j] = F(dot(u, vectors[j]), length[j])
                u = [a - c * b for a, b in zip(u, vectors[j])]
            vectors.append(u)
            length.append(dot(u, u))
        return mu, length

    i = 1
    while i < 3:
        for j in range(i - 1, -1, -1):
            m, length = gram()
            c = round(m[i][j])
            if c:
                basis[i] = [x - c * y for x, y in zip(basis[i], basis[j])]
        m, length = gram()
        if length[i] < (F(3, 4) - m[i][i - 1]**2) * length[i - 1]:
            basis[i], basis[i - 1] = basis[i - 1], basis[i]
            i = max(i - 1, 1)
        else:
            i += 1
    return [v[-3:] for v in basis]


def unimodular_inverse(V):
    a, b, c = V
    d = dot(a, cross(b, c))
    assert abs(d) == 1
    cols = [scale(cross(p, q), d) for p, q in ((b, c), (c, a), (a, b))]
    assert all(dot(u, v) == int(i == j) for i, u in enumerate(V) for j, v in enumerate(cols))
    return list(zip(*cols))


def enumerate_chart(cuts, points, Q, V):
    W = unimodular_inverse(V)
    box = []
    for v in V:
        vals = [(Q * dot(v, x), x[0]) for x in points]
        box.append((min(0, *[-((-a) // b) for a, b in vals]),
                    max(0, *[a // b for a, b in vals])))
    rows = []
    for k in product(*(range(lo, hi + 1) for lo, hi in box)):
        row = tuple(dot(w, k) for w in W)
        if 0 < row[0] <= Q and all(dot(c, row) <= 0 for c in cuts):
            rows.append(row)
    rows.sort()
    return rows, box


def sign(x):
    return int(x > 0) - int(x < 0)


def compare(p, q):
    """Sign of the difference of two positive quadratic roots."""
    d, b, a = p
    D, B, A = q
    c, k = d * B - b * D, d * A - a * D
    if c == 0:
        return -sign(k)
    if c * k >= 0:
        return -sign(c)
    return sign(c) * sign(D * k * k + B * k * c - A * c * c)


def cap(row, lines):
    q, p, h = row
    best = take = None
    for i, (C, X, Y, a, b) in enumerate(lines):
        D = C * q + X * p + Y * h
        if D <= 0:
            continue
        z = (D, b * q, a * q)
        assert D <= z[1] + z[2]  # the recorded candidates are feasible at t=1
        if best is None or compare(z, best) < 0:
            best, take = z, i
    return best, take


def last_integer(z):
    d, b, a = z
    t = (b + isqrt(b * b + 4 * d * a)) // (2 * d)
    assert d * t * t <= b * t + a and d * (t + 1)**2 > b * (t + 1) + a
    return t


def frontier(rows, lines):
    best = None
    out = []
    for row in rows:
        root, k = cap(row, lines)
        if root is None or best is None or compare(root, best) > 0:
            out.append(dict(triple=row, edge=k, last_integer=last_integer(root) if root else None))
            if root is None:
                break
            best = root
    return out


def select(front, lines, t):
    assert t >= 1
    for item in front:
        q, p, h = item["triple"]
        if all((c * q + x * p + y * h) * t**2 <= q * (a + b * t)
               for c, x, y, a, b in lines):
            return item
    raise AssertionError("no feasible row")


def triangle(vertices, row):
    """Exact barycentric coordinates in a fan, with homogeneous divisors."""
    for i in range(1, len(vertices) - 1):
        u, v, w = vertices[0], vertices[i], vertices[i + 1]
        den = dot(u, cross(v, w))
        if not den:
            continue
        weights = [F(dot(row, cross(b, c)) * a[0], den * row[0])
                   for a, b, c in ((u, v, w), (v, w, u), (w, u, v))]
        if min(weights) >= 0:
            assert sum(weights) == 1
            return list(zip((0, i, i + 1), weights))
    raise AssertionError("outside fan")


def direct_witness(section, states, records, lines, order, row, T):
    """Lift one feasible (q,p,h) back to the 27 original bounded coordinates."""
    m = section.model
    _, points = polygon(lines, order, T)
    z = [F(0)] * 27
    a, b = F(0), F(0)
    for i, weight in triangle(points, row):
        u, I = records[order[i]]
        v, J = records[order[(i + 1) % len(order)]]
        state = states[min(I & J)]
        corner = section.lift(state)
        for j in (0, 1):
            corner[12 + j] = F(sign(u[j] or v[j]))
        z = [x + weight * y for x, y in zip(z, corner)]
        if T:
            if (dot(u, m.a[:2]) or dot(v, m.a[:2])) > 0:
                a += weight / T**2
            if (dot(u, m.b[:2]) or dot(v, m.b[:2])) > 0:
                b += weight / T
    m.check(row, z, T, a, b)
    return digest([[x.numerator, x.denominator] for x in [*z, a, b]])


def solve():
    section = Section(Model())
    states = section.discover()
    pts = section.verify(states)
    lines, records = support_lines(section.model, pts)
    assert (len(pts), len(lines)) == (34, 40)
    order = direction_order(lines)
    seed_chart, _ = seed()
    V = seed_chart
    stages, seen = [], set()
    witnesses = {}
    # Start with a round upper bound in the limiting cone. The first
    # admissible row there is a valid cap at every smaller finite time.
    Q = 2 * 10**141
    for power in [None, *range(34, -1, -1)]:
        T = 0 if power is None else 10**power
        cuts, vertices = polygon(lines, order, T)
        V = improve(vertices, V)
        all_rows, box = enumerate_chart(cuts, vertices, Q, V)
        rows = [r for r in all_rows if gcd(*r) == 1]
        assert rows
        if stages:
            assert stages[-1]["minimum"] in rows
        seen.update(rows)
        stages.append(dict(power=power, Q=Q, chart=V, box=box, primitive=len(rows),
                           minimum=rows[0], rows_sha256=digest(rows)))
        if power in (None, 30, 0):
            name = "limit" if power is None else f"10^{power}"
            witnesses[name] = direct_witness(section, states, records, lines, order, rows[0], T)
        Q = rows[0][0]
    distinct = sorted(seen)
    assert len({q for q, p, h in distinct}) == len(distinct)
    front = frontier(distinct, lines)
    assert front[-1]["triple"] == stages[0]["minimum"] and front[-1]["edge"] is None
    assert len({f["last_integer"] for f in front}) == len(front)
    # Every finite cap on the lower envelope is genuinely quadratic.
    # Also check both neighboring integer times directly in the 40 cuts.
    for current, following in zip(front, front[1:]):
        q, p, h = current["triple"]
        c, x, y, a, b = lines[current["edge"]]
        D = c * q + x * p + y * h
        disc = (q * b)**2 + 4 * D * q * a
        assert min(D, a, b) > 0 and isqrt(disc)**2 < disc
        t = current["last_integer"]
        assert select(front, lines, t) == current
        assert select(front, lines, t + 1) == following
    for stage in stages[1:]:
        assert select(front, lines, F(10**stage["power"]))["triple"] == stage["minimum"]

    # Additional exact covers, independent of the minimizing windows.
    covers = []
    for power, exponent in ((28, 140), (30, 141)):
        T = 10**power
        cuts, vertices = polygon(lines, order, T)
        W = improve(vertices, seed_chart)
        rows, box = enumerate_chart(cuts, vertices, 10**exponent, W)
        primitive = [v for v in rows if gcd(*v) == 1]
        caps = [cap(row, lines) for row in primitive]
        assert all(z is not None for z, _ in caps)
        i = max(range(len(caps)), key=cmp_to_key(lambda a, b: compare(caps[a][0], caps[b][0])))
        z, edge = caps[i]
        final = last_integer(z)
        assert next(f for f in front if f["triple"][0] > 10**exponent) == select(front, lines, F(final + 1))
        assert select(front, lines, F(final))["triple"] == primitive[i]
        covers.append(dict(T=T, Q=10**exponent, chart=W, box=box, all_rows=len(rows),
                           primitive=len(primitive), rows_sha256=digest(primitive),
                           permanent=0, last=primitive[i], edge=edge, first_empty_integer=final + 1))
        witnesses[f"last_under_10^{exponent}"] = direct_witness(
            section, states, records, lines, order, primitive[i], final)

    summary = dict(polygon_vertices=len(pts), signed_inequalities=len(lines),
                   frames=len({tuple(i for i, v in enumerate(s) if v == 0) for s in states}),
                   line_sha256=digest(lines), direct_27_coordinate_checks=witnesses,
                   windows=len(stages) - 1, candidates=len(distinct),
                   chart_points=sum(prod(b - a + 1 for a, b in s["box"]) for s in stages),
                   bands=len(front), first_permanent=front[-1]["triple"],
                   first_permanent_integer=front[-2]["last_integer"] + 1)
    return dict(summary=summary, covers=covers, bands=front, stages=stages, states=states)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--at", help="query a rational t>=1 in the saved exact table")
    args = parser.parse_args()
    if args.at is None:
        result = solve()
    else:
        from rebuild import HERE
        report = json.loads((HERE / "results.json").read_bytes())
        section = Section(Model())
        points = section.verify(report["states"])
        lines, _ = support_lines(section.model, points)
        assert digest(lines) == report["summary"]["line_sha256"]
        result = select(report["bands"], lines, F(args.at))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
