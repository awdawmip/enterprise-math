"""Exact packet and residue-complex checks. Python 3.10+, standard library only."""
from fractions import Fraction as Q
from itertools import product, combinations
import json


class G:
    """Gaussian rational."""
    def __init__(self, a, b=0):
        if isinstance(a, G):
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = Q(a), Q(b)

    def __add__(self, x):
        x = G(x)
        return G(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.a, -self.b)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, x):
        x = G(x)
        return G(self.a*x.a - self.b*x.b, self.a*x.b + self.b*x.a)

    __rmul__ = __mul__

    def bar(self):
        return G(self.a, -self.b)

    def norm(self):
        return self.a**2 + self.b**2

    def __truediv__(self, x):
        x = G(x)
        return (self * x.bar()) * (1 / x.norm())

    def __bool__(self):
        return bool(self.a or self.b)

    def __eq__(self, x):
        return not bool(self - x)

    def power(self, e):
        assert self.norm() == 1 and e in (-1, 0, 1)
        return (self.bar(), G(1), self)[e+1]

    def pair(self):
        return [str(self.a), str(self.b)]


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(G, row))
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in pivots:
                pivots[j] = [x / v[j] for x in v]
                break
            v = [x - y*v[j] for x, y in zip(v, pivots[j])]
    return len(pivots)


# Blocks are indexed by the stated order of the two horizontal phases.
i = G(0, 1)
m = G(2, 1) / G(2, -1)
U = [G(1), G(-1), i, -i, m]
T = [G(1), i, G(-1), m, -m, i*m, -i*m]
H = [1, 1, 1, 1, 5]
L = [1, 1, 1, 5, 5, 5, 5]
D = [[-6, 24, -18], [9, -6, -3], [-24, 36, -12],
     [-4, -4, 8], [25, -50, 25]]
A = [1, 1, -1, -1, 0]
B = [-3, 0, -3, 1, 5]
assert m == G(Q(3, 5), Q(4, 5))
assert rank([A, B]) == 2
for f in (A, B):
    assert all(not sum(x*y.power(e) for x, y in zip(f, U)) for e in (-1, 0, 1))


def packet(delta, h):
    # Block entries are in order (00, 01=10, 11).
    coeffs = (1 + delta, -1, -1, 1)
    K = [(-9, -1, 1), (-6, -5, 0), (14, -1, -1)]
    K.extend((c*t*t, c*t, c) for c, t in zip(coeffs, (3, 0, -3, 1)))
    mult = []
    for k, (a, b, c) in enumerate(K):
        mat = []
        for u in range(5):
            row = []
            for v in range(5):
                v0 = (a*A[u]*A[v] + b*(A[u]*B[v]+B[u]*A[v]) + c*B[u]*B[v])
                if k < 3 and u == v:
                    v0 += D[u][k]
                if not h and v == 0 and k in (0, 1):
                    # One-sided invisible mask breaks the row equations.
                    v0 += (1 if k == 0 else -1) * A[u]
                n, r = divmod(25*v0, H[u]*H[v]*L[k])
                assert r == 0
                row.append(n)
            mat.append(row)
        mult.append(mat)
    return mult


def trace_rank(weighted, q):
    d = [Q(1), Q(1), Q(1, q)]
    rows = {}
    for (u, v, t), w in weighted.items():
        loc = (u, v, t)
        slopes = U[u], U[v], T[t]
        for j, nu in product(range(3), repeat=2):
            for power in range(1 + (j != nu)):
                key = (j, loc[:j]+loc[j+1:], nu, power)
                row = rows.setdefault(key, [G(0)]*9)
                a = slopes[j].power(power) * w
                row[3*j + nu] += a * d[nu]
                row[3*nu + j] -= a * (slopes[nu] * slopes[j].bar())
    line = all(not (r[1] + r[3]) for r in rows.values())
    return rank(rows.values()), line


def certificate(delta, h):
    n = packet(delta, h)
    weighted = {(u, v, t): n[t][u][v]*H[u]*H[v]*L[t]
                for u, v, t in product(range(5), range(5), range(7)) if n[t][u][v]}
    fourier = {}
    for a, b, c in product((-1, 0, 1), repeat=3):
        f = sum(w * U[u].power(a) * U[v].power(b) * T[t].power(c)
                for (u, v, t), w in weighted.items())
        assert f == (2400 if a == b == c != 0 else 0)
        if f:
            fourier[str((a,b,c))] = f.pair()
    supports = [{(u,v) for u,v,t in weighted if t == k} for k in range(7)]
    assert len(set.union(*supports)) == 25
    if h:
        assert not set.intersection(*supports)
        assert all(len(s) < 25 for s in supports)
    assert any(U[u] != U[v] for u,v,t in weighted)
    row_sums = [[sum(weighted.get((u,v,t),0) for t in range(7))
                 for v in range(5)] for u in range(5)]
    assert any(map(any, row_sums)) == bool(delta)
    rk = {}
    for q in (3, 7):
        value, line = trace_rank(weighted, q)
        assert value == 6 + delta - h
        assert line == bool(h)
        rk[q] = value
    return dict(delta3=delta, h=h, nonzero=len(weighted),
                common_pairs=len(set.intersection(*supports)),
                pairs_by_t=list(map(len, supports)),
                n_by_t=n, fourier_nonzero=fourier,
                trace_rank=rk, weighted_row_sums=row_sums)

# Cochains on the nonempty intersections of the 25 distinct horizontal graphs.
# For one surface factor the conormal basis is either its line (-slope,1)
# or both ambient coordinate covectors. Its tangent H^1(O) vanishes on points.
# The second factor has the same complexes by exchanging the coordinates.
MOD = 101


def residue(a):
    return (a.numerator * pow(a.denominator, -1, MOD)) % MOD


roots = [(residue(x.a) + 10*residue(x.b)) % MOD for x in U]
assert 10**2 % MOD == MOD - 1 and len(set(roots)) == 5


def label(face):
    u = face[0] // 5
    return u if all(x//5 == u for x in face) else None


def dim(kind, u):
    if kind == "constant":
        return 1
    if kind == "H1":
        return int(u is not None)
    return 1 + (u is None)


def image(kind, u, v, index):
    if kind == "normal" and u is not None and v is None:
        return [(-roots[u]) % MOD, 1][index],
    return [int(j == index) for j in range(dim(kind, u))]


def rank_step(kind, degree):
    cols = {}
    width = 0
    for face in combinations(range(25), degree + 1):
        u = label(face)
        cols[face] = u, width
        width += dim(kind, u)
    pivots = {}
    height = 0
    for face in combinations(range(25), degree + 2):
        v = label(face)
        for index in range(dim(kind, v)):
            height += 1
            row = {}
            for m in range(len(face)):
                u, start = cols[face[:m]+face[m+1:]]
                for j, coeff in enumerate(image(kind, u, v, index)):
                    if coeff:
                        row[start+j] = ((-1)**m * coeff) % MOD
            while row:
                k = max(row)
                if k not in pivots:
                    inv = pow(row[k], -1, MOD)
                    pivots[k] = {j: inv*y % MOD for j, y in row.items()}
                    break
                a = row[k]
                for j, y in pivots[k].items():
                    b = (row.get(j,0) - a*y) % MOD
                    if b:
                        row[j] = b
                    else:
                        row.pop(j, None)
    return (width, height, len(pivots))


def complex_check(kind, degrees):
    steps = [rank_step(kind, j) for j in range(max(degrees) + 1)]
    for j in degrees:
        prev = steps[j-1]
        cur = steps[j]
        assert prev[1] == cur[0] == prev[2] + cur[2]
    return dict(degrees_vanishing=degrees, columns_rows_rank=steps)


def normalized_chains():
    # Cyclic coinvariants split as Sym^3 V plus exterior cubes in degree 3.
    data = []
    for d in range(1, 6):
        triples = set(product(range(d), repeat=3))
        orbits = {min((x, y, z), (y, z, x), (z, x, y)) for x, y, z in triples}
        sym = len({tuple(sorted(t)) for t in triples})
        alt = sum(1 for _ in combinations(range(d), 3))
        assert len(orbits) == sym + alt
        data.append([d, len(orbits), sym, alt])
    return data


def main():
    packets = [certificate(delta, h) for h in (1, 0) for delta in (0, 1)]
    complexes = {name: complex_check(name, deg) for name, deg in
                 [("constant", [1, 2]), ("H1", [1]), ("normal", [2])]}
    payload = dict(horizontal=[x.pair() for x in U], third=[x.pair() for x in T],
                   packets=packets, cyclic_orbits=normalized_chains(),
                   cochains_mod_101=complexes)
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
