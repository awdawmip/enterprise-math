"""Exact radial elimination, certified boundary walk and 2-D membership cuts."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from math import gcd, lcm

from rebuild import data, source


def dot(u, v):
    assert len(u) == len(v)
    return sum(a * b for a, b in zip(u, v))


def cross(x, y):
    return (x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2],
            x[0] * y[1] - x[1] * y[0])


def det2(u, v):
    return u[0] * v[1] - u[1] * v[0]


def scale(v, k):
    return tuple(k * x for x in v)


def primitive(row, positive=False):
    d = lcm(*(x.denominator for x in row))
    v = [int(d * x) for x in row]
    g = gcd(*v)
    if not g:
        return None
    if positive and next(x for x in v if x) < 0:
        g = -g
    return tuple(x // g for x in v)


def inverse(columns):
    n = len(columns)
    z = [list(map(F, row)) + [F(int(i == j)) for j in range(n)]
         for i, row in enumerate(zip(*columns))]
    for i in range(n):
        pivot = next(j for j in range(i, n) if z[j][i])
        z[i], z[pivot] = z[pivot], z[i]
        z[i] = [x / z[i][i] for x in z[i]]
        for j in range(n):
            if j != i and z[j][i]:
                z[j] = [x - z[j][i] * y for x, y in zip(z[j], z[i])]
    inv = [row[n:] for row in z]
    assert all(dot(a, b) == int(i == j)
               for i, a in enumerate(inv) for j, b in enumerate(columns))
    return inv


class Model:
    def __init__(self, tag=1228):
        packet = data()["models"][str(tag)]
        self.G, self.m, self.e, self.C = [packet[key] for key in ("G", "m", "e", "cols")]
        assert len(self.C) == 12 and len(self.e) == len(self.m) == 15
        assert all(len(c) == 15 for c in self.C) and min(self.e) > 0
        self.U = self.C + [[e * int(i == j) for j in range(15)]
                           for i, e in enumerate(self.e)]
        d = json.loads(source("prefix1141/fixture1141.json"))
        self.r, self.u, aj, am, dj, K, H = [F(d[key]) for key in ("r0", "u", "aj", "am", "dj", "K", "H")]
        self.A = [-self.G * aj, -self.G * dj] + [0] * 13
        self.B = [0, self.G * am] + [0] * 13
        assert det2(self.A, self.B) and K > 0 and H > 0
        self.a = [-x * K / 10**364 for x in self.A[:2]] + [0] * 13
        self.b = [F(0), self.B[1] * H / 10**182] + [0] * 13

    def target(self, row):
        q, p, h = row
        return [a * (F(p, q) - self.r) + b * (F(h, q) - self.u) - m
                for a, b, m in zip(self.A, self.B, self.m)]

    def check(self, row, z, t, alpha, beta):
        assert len(z) == 27 and max(map(abs, z)) <= 1
        assert 0 <= alpha <= (F(1, t**2) if t else 0)
        assert 0 <= beta <= (F(1, t) if t else 0)
        for u, a, b, v in zip(zip(*self.U), self.a, self.b, self.target(row)):
            assert dot(u, z) + alpha * a + beta * b == v


class Section:
    # All numbers here are zero based. Coordinates 12 and 13 (point errors)
    # enter only after the 13 radial equations have been solved.
    free = (6, 7, 8, 9, 10, 11, 16, 17, 18, 21, 23, 24)

    def __init__(self, model):
        self.model = model
        m = model
        P = self.piv = [j for j in range(27) if j not in self.free and j not in (12, 13)]
        I = inverse([m.U[j][2:] for j in P])
        H = self.H = [[-dot(i, m.U[k][2:]) for k in self.free] for i in I]
        z = self.z = [-dot(i, m.m[2:]) for i in I]
        self.bounds = {k: abs(z[j]) + sum(map(abs, H[j])) for j, k in enumerate(P)}
        active = [j for j, i in enumerate(P) if self.bounds[i] >= 1]
        assert [P[j] for j in active] == [19, 20, 22]
        # M times the 15 coordinates (free, 19, 20, 22) equals b.
        rows = [primitive(H[j] + [-int(k == j) for k in active] + [-z[j]])
                for j in active]
        cols = list(zip(*rows))
        self.M, self.b = cols[:-1], cols[-1]
        # The raw point image before adding the two point errors and time.
        C = [[m.U[k][i] + sum(m.U[p][i] * H[j][q] for j, p in enumerate(P))
              for i in range(2)] for q, k in enumerate(self.free)] + [[0, 0]] * 3
        offset = [m.m[i] + sum(m.U[p][i] * z[j] for j, p in enumerate(P)) for i in range(2)]
        self.G = lcm(*(x.denominator for row in C + [offset] for x in row))
        self.D = [[int(self.G * x) for x in row] for row in C]
        self.offset = [int(x * self.G) for x in offset]

    @lru_cache(None)
    def frame(self, base):
        """Solve the three equations in the specified coordinates by adjugate."""
        u, v, w = (self.M[i] for i in base)
        I = [cross(v, w), cross(w, u), cross(u, v)]
        d = dot(I[0], u)
        assert d
        if d < 0:
            d, I = -d, [scale(row, -1) for row in I]
        a = [dot(i, self.b) for i in I]
        b = {j: tuple(-dot(i, c) for i in I) for j, c in enumerate(self.M) if j not in base}
        g = gcd(d, *a, *(x for row in b.values() for x in row))
        d //= g
        a = [x // g for x in a]
        b = {j: tuple(x // g for x in row) for j, row in b.items()}
        C = {j: tuple(d * self.D[j][k] + sum(row[i] * self.D[z][k] for i, z in enumerate(base))
                      for k in range(2)) for j, row in b.items()}
        return d, a, b, C

    def info(self, signs):
        base = tuple(j for j, x in enumerate(signs) if x == 0)
        assert len(signs) == 15 and len(base) == 3 and set(signs) <= {-1, 0, 1}
        d, a, b, C = self.frame(base)
        h = [a[i] + sum(signs[j] * row[i] for j, row in b.items()) for i in range(3)]
        return base, d, b, C, h

    def step(self, signs, i):
        base, d, b, _, h = self.info(signs)
        dz = [-signs[i] * v for v in b[i]]
        limits = [(F(2), i)]
        for j, v in enumerate(dz):
            if v:
                limits.append((F(d - (h[j] if v > 0 else -h[j]), abs(v)), base[j]))
        length, k = min(limits)
        assert length > 0
        row = list(signs)
        if i == k:
            row[i] *= -1
        else:
            row[i] = 0
            row[k] = 1 if dz[base.index(k)] > 0 else -1
        return tuple(row)

    def discover(self):
        """Deterministic search only. verify() checks the result without trusting this walk."""
        for s in product((-1, 1), repeat=12):
            state = s + (0, 0, 0)
            _, d, _, _, h = self.info(state)
            if max(map(abs, h)) < d:
                break
        for _ in range(100):
            _, d, _, C, h = self.info(state)
            assert max(map(abs, h)) < d
            bad = [j for j, c in C.items() if scale(c, state[j]) < (0, 0)]
            if not bad:
                break
            state = self.step(state, min(bad))
        assert not bad
        out = []
        while state not in out:
            out.append(state)
            _, d, _, C, h = self.info(state)
            assert max(map(abs, h)) < d
            dirs = {j: scale(c, -state[j]) for j, c in C.items() if any(c)}
            choices = [j for j, c in dirs.items() if all(det2(c, v) >= 0 for v in dirs.values())]
            state = self.step(state, min(choices))
            assert len(out) < 200
        assert state == out[0]
        return out

    def vertex(self, state):
        base, d, _, _, h = self.info(state)
        assert max(map(abs, h)) < d
        ints = list(scale(state, d))
        for k, val in zip(base, h):
            ints[k] = val
        assert all(dot(row, ints) == d * x for row, x in zip(zip(*self.M), self.b))
        return primitive([self.G * d] + [d * c + dot(col, ints)
                                         for c, col in zip(self.offset, zip(*self.D))])

    def lift(self, state):
        """Return all 27 box coordinates, leaving point errors set to zero."""
        base, d, _, _, h = self.info(state)
        point = list(map(F, state))
        for k, val in zip(base, h):
            point[k] = F(val, d)
        u = point[:12]
        z = [F(0)] * 27
        for j, x in zip(self.free, u):
            z[j] = x
        for j, c, v in zip(self.piv, self.H, self.z):
            z[j] = v + dot(c, u)
        assert max(map(abs, z)) <= 1 and point[12:] == [z[19], z[20], z[22]]
        return z

    def verify(self, states):
        """Each edge is globally supporting by its signed free coefficients."""
        pts = [self.vertex(s) for s in states]
        assert len(set(pts)) == len(pts) >= 3
        edges = []
        for state, u, v in zip(states, pts, pts[1:] + pts[:1]):
            n = primitive(cross(v, u))
            _, _, _, C, _ = self.info(state)
            assert all(state[j] * dot(n[1:], c) >= 0 for j, c in C.items())
            edges.append(n)
        for i, n in enumerate(edges):
            assert det2(n[1:], edges[(i + 1) % len(edges)][1:]) > 0
            for j, p in enumerate(pts):
                assert dot(n, p) == 0 if j in (i, (i + 1) % len(pts)) else dot(n, p) < 0
        return pts


def support_lines(model, vertices):
    # Normals of the radial polygon plus generators of the two independent
    # point errors and both time segments. The b segment is vertical here.
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for c in (model.a, model.b):
        n = primitive([c[1], -c[0]], positive=True)
        dirs.extend([n, scale(n, -1)])
    dirs.extend(primitive(cross(y, x)[1:]) for x, y in zip(vertices, vertices[1:] + vertices[:1]))
    lines = []
    records = []
    for n in dirs:
        X, Y = dot(n, model.A[:2]), dot(n, model.B[:2])
        values = [F(dot(n, t[1:]), t[0]) for t in vertices]
        h = max(values)
        active = {j for j, v in enumerate(values) if v == h}
        h += sum(abs(k) * e for k, e in zip(n, model.e[:2]))
        C = -X * model.r - Y * model.u - h
        A, B = max(0, dot(n, model.a[:2])), max(0, dot(n, model.b[:2]))
        line = primitive([C, X, Y, A, B])
        if line not in lines:
            lines.append(line)
            records.append((n, active))
    return lines, records
