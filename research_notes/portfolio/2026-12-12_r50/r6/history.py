"""Reconstruct the old cover, replay 1227/1228 and compare quotient with full model."""
from base64 import b64decode
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from math import gcd
import zlib

from geometry import Model, Section, cross, dot, inverse, primitive, support_lines
from rebuild import source
from solve import digest, direction_order, enumerate_chart, improve, polygon, seed


PIVOTS = (1, 0, 14, 15, 16, 4, 3, 2, 20, 21, 22, 5, 24, 25, 26)


def quotient(m, include_time):
    I = inverse([c[:12] for c in m.C])
    kernel = [primitive([-sum(m.C[j][k] * I[j][i] for j in range(12)) for i in range(12)]
                        + [int(k == j) for j in range(12, 15)], True) for k in range(12, 15)]
    directions = list(zip(*kernel))
    if include_time:
        directions.extend(primitive([dot(n, v) for n in kernel]) for v in (m.a, m.b))
    normals = set()
    for x, y in combinations(directions, 2):
        w = cross(x, y)
        n = primitive([dot(w, col) for col in zip(*kernel)], True)
        if n:
            assert all(dot(n, c) == 0 for c in m.C)
            normals.add(n)
    return sorted(normals)


def inequalities(m, normals, T):
    result = []
    for n in normals:
        x, y = dot(n, m.A), dot(n, m.B)
        center = x * m.r + y * m.u + dot(n, m.m)
        cost = sum(abs(dot(n, c)) for c in m.U)
        a, b = dot(n, m.a), dot(n, m.b)
        for sign in (1, -1):
            bound = sign * center + cost
            if T:
                bound += F(max(0, sign * a), T**2) + F(max(0, sign * b), T)
            result.append(primitive([-bound, sign * x, sign * y]))
    return result


def clip(cuts):
    # Start with two independent strips. Keep the incoming supporting
    # line at each vertex when clipping by subsequent closed half-planes.
    i = next(i for i in range(0, len(cuts), 2) if any(cuts[i][1:]))
    j = next(j for j in range(i + 2, len(cuts), 2) if cross(cuts[i], cuts[j])[0])
    box = [cuts[k] for k in (i, j, i + 1, j + 1)]
    poly = [(u, primitive(cross(u, v), True)) for u, v in zip(box, box[1:] + box[:1])]
    for c in cuts:
        new = []
        previous = dot(c, poly[-1][1]) <= 0
        for edge, x in poly:
            inside = dot(c, x) <= 0
            if inside != previous:
                y = primitive(cross(edge, c), True)
                assert y[0] > 0
                new.append((c if inside else edge, y))
            if inside:
                new.append((edge, x))
            previous = inside
        poly = new
    points = [x for _, x in poly]
    assert all(dot(c, x) <= 0 for x in points for c in cuts)
    return points


def prior():
    m = Model(1225)
    I = inverse([m.U[j] for j in PIVOTS])
    V, ws = seed()
    normals = quotient(m, False)
    assert len(normals) == 91
    normals.extend(primitive([dot(w, col) for col in zip(*I)], True) for w in ws)
    first = inequalities(m, normals, 10**28)
    rows, box = enumerate_chart(first, clip(first), 10**138, V)
    assert not rows and box == [(0, 1), (-2, 0), (0, 0)]
    saved = []
    for T, count, reduced in ((10**30, 80, 70), (0, 77, 67)):
        cuts = inequalities(m, normals, T)
        rows, box = enumerate_chart(cuts, clip(cuts), 10**139, V)
        unit = [row for row in rows if gcd(*row) == 1]
        assert box == [(0, 9), (-21, 0), (-4, 1)]
        assert (len(rows), len(unit)) == (count, reduced)
        saved.append(unit)
    finite, limit = saved
    assert set(limit) <= set(finite)
    stream = source("2026-12-01_r6_prefix1227_compact.json.zlib.b64")
    raw = zlib.decompress(b64decode(stream))
    assert sha256(raw).hexdigest() == "9552b97aa45cb4e0ff2532524e18f592b0b0d97d9bb16471337a401b0cbce299"
    records = json.loads(raw)
    assert len(records) == len(finite)
    primal, exclusions = [], []
    free = [j for j in range(27) if j not in PIVOTS]
    for i, (row, record) in enumerate(zip(finite, records)):
        v = m.target(row)
        if len(record) == 12:
            z = [F(0)] * 27
            for j, val in zip(free, record):
                z[j] = F(val, 10**12)
            rem = [k - dot(u, z) for k, u in zip(v, zip(*m.U))]
            for j, coeff in zip(PIVOTS, I):
                z[j] = dot(coeff, rem)
            m.check(row, z, 0, 0, 0)
            assert max(map(abs, z)) < 1 and row in limit
            primal.append(i)
        else:
            w, t = record
            n = [dot(w, c) for c in zip(*I)]
            if dot(n, v) < 0:
                n = [-x for x in n]
            d = dot(n, v) - sum(abs(dot(n, c)) for c in m.U)
            a, b = max(0, dot(n, m.a)), max(0, dot(n, m.b))
            assert d > 0 and d * t**2 > a + b * t and d * (t - 1)**2 <= a + b * (t - 1)
            exclusions.append(t)
    assert (len(primal), len(exclusions)) == (45, 25) and max(exclusions) < 10**30

    # Inclusion of the new grid in the old one and exact regeneration
    # of the 45 signed maximum ratios from the new radial model.
    newer = Model()
    s = newer.G // m.G
    assert newer.G == m.G * s and s == 10000
    for i in range(15):
        pay = abs(newer.m[i] - s * m.m[i]) + newer.e[i]
        pay += sum(abs(x[i] - s * y[i]) for x, y in zip(newer.C, m.C))
        assert pay <= s * m.e[i]
    info = [(dot(n, newer.A), dot(n, newer.B), dot(n, newer.m),
             dot(n, newer.a), dot(n, newer.b), sum(abs(x) * e for x, e in zip(n, newer.e)))
            for n in quotient(newer, False)]
    clear = []
    for i in primal:
        q, p, h = finite[i]
        x, y = F(p, q) - newer.r, F(h, q) - newer.u
        best = None
        for k, (u, v, center, a, b, cost) in enumerate(info):
            val = u * x + v * y - center
            for sign in (-1, 1):
                diff = sign * val - F(max(0, sign * a), 10**60) - F(max(0, sign * b), 10**30)
                ratio = diff / cost
                if best is None or ratio > best[0]:
                    best = (ratio, k, sign)
        assert best[0] > 1
        clear.append([i, best[1], best[2], str(best[0])])
    clear_hash = sha256(json.dumps(clear).encode()).hexdigest()
    assert clear_hash == "719b6be7a20b94bd4eab6dd8d47a490889620a0970a200061e14b5531d84b01e"
    return dict(primitive_1226=len(finite), limit_1226=len(limit),
                permanent_1227=len(primal), excluded_1227=len(exclusions),
                cleared_1228=len(clear), clear1228_sha256=clear_hash)


def compare():
    m = Model()
    section = Section(m)
    lines, _ = support_lines(m, section.verify(section.discover()))
    full, vertices = polygon(lines, direction_order(lines), 10**30)
    extended = quotient(m, True)
    assert len(extended) == 100
    cuts = inequalities(m, extended, 10**30)
    pts = clip(cuts)
    V = improve(pts, seed()[0])
    rows, box = enumerate_chart(cuts, pts, 10**141, V)
    unit = [v for v in rows if gcd(*v) == 1]
    inside = [v for v in unit if all(dot(c, v) <= 0 for c in full)]
    assert len(unit) == 352 and len(inside) == 173
    assert unit[0][0] > 10**140 and unit[0] not in inside
    direct, _ = enumerate_chart(full, vertices, 10**141, V)
    assert inside == [v for v in direct if gcd(*v) == 1]
    return dict(projected_normals=len(extended), chart=V, box=box, Q=10**141, T=10**30,
                quotient_primitive=len(unit), bounded_primitive=len(inside),
                first_false_positive=unit[0], full_rows_sha256=digest(inside))


if __name__ == "__main__":
    print(json.dumps(dict(historical=prior(), comparison=compare()), sort_keys=True, indent=2))
