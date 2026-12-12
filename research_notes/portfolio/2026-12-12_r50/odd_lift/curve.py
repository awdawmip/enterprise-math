"""Rank-three polynomial lattices for the cubic Kummer curve."""
from typing import NamedTuple
from algebra import Field


class Div(NamedTuple):
    mat: tuple       # Upper triangular reduced row Hermite basis
    den: tuple       # Monic common denominator
    inf: tuple       # Components at infinity_0, infinity_1, infinity_2


class Fn(NamedTuple):
    row: tuple       # Coefficients along 1, Y, Y^2
    den: tuple


class Curve(Field):
    def __init__(self, F):
        super().__init__()
        self.F, self.N = F, len(F)-1
        assert self.N > 0 and self.N % 3 == 0 and F[-1] == 1
        assert self.power(self.X, self.p, F) == self.X
        self.g = self.N-2
        self.identity = ((self.one, (), ()), ((), self.one, ()), ((), (), self.one))
        self.zero = Div(self.identity, self.one, (0, 0, 0))
        self.S = [1]     # S(z)^3=z^N F(1/z)
        self.S2 = [1]

    def times_row(self, a, b):
        out = [(), (), ()]
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        t = self.product(x, y)
                        if i+j >= 3:
                            t = self.product(t, self.F)
                        out[(i+j) % 3] = self.plus(out[(i+j) % 3], t)
        return tuple(out)

    def shift_row(self, a, n):
        return tuple(self.scale(v, pow(self.zeta, (i*n) % 3, self.p))
                     for i, v in enumerate(a))

    def scalar_row(self, row, pol):
        return tuple(self.product(x, pol) for x in row)

    def norm_row(self, row):
        y = self.times_row(self.shift_row(row, 1), self.shift_row(row, 2))
        r = self.times_row(row, y)
        assert r[0] and not r[1] and not r[2]
        return r[0]

    def normalize_function(self, u, den):
        assert any(u) and den
        c = den
        for x in u:
            c = self.gcd(c, x)
        den = self.exact(den, c)
        inv = self.inv(den[-1])
        return Fn(tuple(self.scale(self.exact(x, c), inv) for x in u), self.scale(den, inv))

    def fn_ratio(self, a, b):
        adj = self.times_row(self.shift_row(b.row, 1), self.shift_row(b.row, 2))
        N = self.times_row(adj, b.row)
        assert N[0] and not N[1] and not N[2]
        num = self.scalar_row(self.times_row(a.row, adj), b.den)
        return self.normalize_function(num, self.product(a.den, N[0]))

    def hermite(self, rows, den, inf):
        # The rows already generate an O-ideal as a k[X]-module.
        assert len(rows) >= 3 and den and den[-1] == 1
        rows = [tuple(row) for row in rows if any(row)]
        self.counters['hermite_calls'] += 1
        for i in range(3):
            while True:
                j = min((j for j in range(i, len(rows)) if rows[j][i]),
                        key=lambda j: len(rows[j][i]))
                rows[i], rows[j] = rows[j], rows[i]
                pivot = rows[i][i]
                r = self.inv(pivot[-1])
                if r != 1:
                    rows[i] = tuple(self.scale(x, r) for x in rows[i])
                for k in range(i+1, len(rows)):
                    if rows[k][i]:
                        pol, _ = self.quot(rows[k][i], rows[i][i])
                        rows[k] = tuple(self.plus(a, self.product(b, pol), self.p-1)
                                        for a, b in zip(rows[k], rows[i]))
                        self.counters['hermite_reductions'] += 1
                if all(not r[i] for r in rows[i+1:]):
                    break
            for j in range(i):
                if rows[j][i]:
                    pol, _ = self.quot(rows[j][i], rows[i][i])
                    if pol:
                        rows[j] = tuple(self.plus(x, self.product(y, pol), self.p-1)
                                        for x, y in zip(rows[j], rows[i]))
        assert all(not any(r) for r in rows[3:])
        rows = rows[:3]
        c = den
        for row in rows:
            for x in row:
                c = self.gcd(c, x)
        if c != self.one:
            den = self.exact(den, c)
            rows = [tuple(self.exact(x, c) for x in row) for row in rows]
        self.high['hermite_entry_degree'] = max(self.high['hermite_entry_degree'],
                                                max(len(x)-1 for r in rows for x in r))
        self.high['denominator_degree'] = max(self.high['denominator_degree'], len(den)-1)
        self.high['infinity_coefficient'] = max(self.high['infinity_coefficient'], *map(abs, inf))
        return Div(tuple(rows), den, tuple(inf))

    def push(self, D):
        a, b, c = [D.mat[i][i] for i in range(3)]
        return self.cancel(self.product(a, self.product(b, c)), self.power(D.den, 3))

    @staticmethod
    def deg_fin(D):
        return sum(len(D.mat[i][i])-len(D.den) for i in range(3))

    def degree_D(self, D):
        return self.deg_fin(D)+sum(D.inf)

    def abs_D(self, D):
        return self.deg_fin(D)-2*self.deg_fin(self.min_D(D, self.zero))+sum(map(abs, D.inf))

    def opposite(self, D):
        # Coefficient Y^2 of uv is the anti-diagonal dot product.
        (a, b, c), (_, d, e), (_, _, f) = D.mat
        af, ad, df = self.product(a, f), self.product(a, d), self.product(d, f)
        nx = self.p-1
        rows = [((), (), df), ((), af, self.scale(self.product(b, f), nx)),
                (ad, self.scale(self.product(a, e), nx),
                 self.plus(self.product(b, e), self.product(c, d), nx))]
        return self.hermite([self.scalar_row(t, D.den) for t in rows], self.product(a, df),
                            tuple(-x for x in D.inf))

    def sum_D(self, D, E):
        if D == self.zero or E == self.zero:
            return E if D == self.zero else D
        return self.hermite([self.times_row(r, t) for r in D.mat for t in E.mat],
                            self.product(D.den, E.den), tuple(a+b for a, b in zip(D.inf, E.inf)))

    def min_D(self, D, E):
        rows = [self.scalar_row(r, E.den) for r in D.mat]+[self.scalar_row(r, D.den) for r in E.mat]
        return self.hermite(rows, self.product(D.den, E.den),
                            tuple(min(a, b) for a, b in zip(D.inf, E.inf)))

    def max_D(self, D, E):
        return self.opposite(self.min_D(self.opposite(D), self.opposite(E)))

    def rho(self, D, s=1):
        return self.hermite([self.shift_row(r, s) for r in D.mat], D.den,
                            tuple(D.inf[(j+s) % 3] for j in range(3)))

    def lam(self, D):
        return self.sum_D(D, self.opposite(self.rho(D, -1)))

    def add_branch(self, D, x, n):
        if not n:
            return D
        # n P_x = div_finite((X-x)^a) + r P_x, 0<=r<3.
        a, r = divmod(n, 3)
        H = (self.neg(x), 1)
        assert not self.quot(self.F, H)[1]
        e = max(-a, 0)
        rows = [self.scalar_row(row, self.power(H, a+e+int(i < r)))
                for i, row in enumerate(self.identity)]
        P = self.hermite(rows, self.power(H, e), (0, 0, 0))
        return self.sum_D(D, P)

    def extend_series(self, n):
        while len(self.S) < n:
            j = len(self.S)
            # S^2_j without 2 S_j, S^3_j without 3 S_j.
            a = sum(self.S[t]*self.S[j-t] for t in range(1, j)) % self.p
            b = (a+sum(self.S[t]*self.S2[j-t] for t in range(1, j))) % self.p
            v = self.F[-1-j] if j < len(self.F) else 0
            c = (v-b)*pow(3, -1, self.p) % self.p
            self.S.append(c)
            self.S2.append((2*c+a) % self.p)

    def expansion(self, row, precision):
        # Expand the numerator simultaneously at the three infinity points,
        # with a common shift z^m that clears the maximum possible pole.
        m = max(len(x)-1+i*(self.N//3) for i, x in enumerate(row) if x)
        self.extend_series(precision)
        self.high['series_precision'] = max(self.high['series_precision'], precision)
        v = [[0]*precision for _ in range(3)]
        for i, a in enumerate(row):
            shift = m-(len(a)-1+i*(self.N//3))
            h = [[1], self.S, self.S2][i]
            for l, c in enumerate(a[::-1]):
                if shift+l >= precision:
                    break
                if c:
                    for t in range(min(len(h), precision-shift-l)):
                        r = shift+l+t
                        v[i][r] = self.add(v[i][r], self.mul(c, h[t]))
        out = []
        for j in range(3):
            powers = [pow(self.zeta, i*j, self.p) for i in range(3)]
            out.append(tuple(self.dot(powers, col) for col in zip(*v)))
        assert any(r[0] for r in out)
        return m, out

    @staticmethod
    def first(v):
        return next((i for i, x in enumerate(v) if x), len(v))

    def inf_fn(self, f):
        n = 1
        while True:
            m, coeff = self.expansion(f.row, n)
            first = [self.first(v) for v in coeff]
            if max(first) < n:
                return tuple(a-m+len(f.den)-1 for a in first)
            assert n <= 3*m+1
            n *= 2

    def principal(self, f):
        D = self.hermite([self.times_row(f.row, r) for r in self.identity],
                         f.den, self.inf_fn(f))
        assert self.degree_D(D) == 0
        return D

    def weight(self, row, den, inf):
        m, coeff = self.expansion(row, max(inf)-min(inf)+1)
        shifts = [self.first(v)+a for v, a in zip(coeff, inf)]
        order = min(shifts)
        vec = tuple(v[order-a] if b == order else 0 for a, b, v in zip(inf, shifts, coeff))
        return m-len(den)+1-order, vec, max(i for i, x in enumerate(vec) if x)

    def reduced_basis(self, D, ramified=False):
        # Finite conditions for L(D) or L(D+R), R the finite zero divisor of F.
        negative = self.opposite(D)
        rows = list(negative.mat)
        den = self.product(negative.den, self.F) if ramified else negative.den
        sizes = [self.weight(row, den, D.inf) for row in rows]
        limit = sum(3*(s[0]+len(den)-1+max(D.inf))+s[2] for s in sizes)
        self.high['reduction_budget'] = max(self.high['reduction_budget'], limit)
        steps = 0
        while len({t[-1] for t in sizes}) != 3:
            i, j = next((i, j) for i in range(3) for j in range(3)
                        if i != j and sizes[i][2] == sizes[j][2] and sizes[i][0] >= sizes[j][0])
            n, a, t = sizes[i]
            k, b, _ = sizes[j]
            factor = self.neg(self.mul(a[t], self.inv(b[t])))
            rows[i] = tuple(self.plus(x, y, factor, n-k) for x, y in zip(rows[i], rows[j]))
            sizes[i] = self.weight(rows[i], den, D.inf)
            assert (sizes[i][0], sizes[i][2]) < (n, t)
            steps += 1
            assert steps <= limit
        self.counters['weighted_reductions'] += steps
        self.high['weighted_steps_per_basis'] = max(self.high['weighted_steps_per_basis'], steps)
        assert sum(w[0] for w in sizes) == self.g+3-1-self.degree_D(D)-(3*self.N if ramified else 0)
        return rows, den, sizes

    def reduce_D(self, D):
        assert self.degree_D(D) == 0
        inf = (D.inf[0]+self.g,)+D.inf[1:]
        rows, den, sizes = self.reduced_basis(D._replace(inf=inf))
        i = min(range(3), key=lambda j: sizes[j][0])
        assert sizes[i][0] <= 0
        u = self.normalize_function(rows[i], den)
        out = self.sum_D(D, self.principal(u))
        assert self.abs_D(out) <= 2*self.g and self.degree_D(out) == 0
        assert out.den == self.one and out.inf[0] >= -self.g and min(out.inf[1:]) >= 0
        return out, u
