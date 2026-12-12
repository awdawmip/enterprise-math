"""Construct exactly d(k) integer probes, with an explicit secant bound."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("Assertions required")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def inv(rows):
    d = len(rows)
    a = [list(map(Q, r))+[Q(i == j) for j in range(d)] for i, r in enumerate(rows)]
    for i in range(d):
        j = next(h for h in range(i, d) if a[h][i])
        a[i], a[j] = a[j], a[i]
        pivot = a[i][i]
        a[i] = [x/pivot for x in a[i]]
        for h in range(d):
            if h != i and a[h][i]:
                c = a[h][i]
                a[h] = [x-c*y for x, y in zip(a[h], a[i])]
    assert all(a[i][j] == (i == j) for i in range(d) for j in range(d))
    return [r[d:] for r in a]


def pairs(k):
    return list(combinations_with_replacement(range(k), 2))


def multi(k, degree):
    return [tuple(indices.count(i) for i in range(k))
            for t in range(degree+1)
            for indices in combinations_with_replacement(range(k), t)]


def y_grid(k):
    for j in range(min(3, k)+1):
        for places in combinations(range(k), j):
            for vals in product((2, 3, 4), repeat=j):
                x = [1]*k
                for i, v in zip(places, vals):
                    x[i] = v
                yield tuple(x)


def z_grid(k, t):
    return [tuple(1 if i == j else u for j in range(k))
            for u in (t, 2*t) for i in range(k)]


class Probes:
    def __init__(self, counts):
        self.c = tuple(counts)
        k = self.k = len(counts)
        N = sum(counts)
        assert k >= 2 and all(isinstance(x, int) and x > 0 for x in counts)
        self.o = (1,)*(k-1)+(8*N+1,)
        self.v = [tuple(counts[-1]*(1+(j == i)) for j in range(k-1))
                  + (-(N-counts[-1]+counts[i]),) for i in range(k-1)]
        assert all(dot(v, counts) == 0 and all(v) for v in self.v)
        self.H = (2*N*N)**2
        self.small = multi(k-1, 3)
        self.pairs = pairs(k-1)
        self.poles = [(i, j, h) for i in range(k) for j, h in pairs(k)
                      if j != i and h != i]
        self.x = [self.point(a) for a in self.small]
        self.x.extend(self.point([3*(j == i)+(j == h) for j in range(k-1)])
                      for i, h in self.pairs)
        self.y, self.inverse = self.middle()
        self.t, self.margin = self.outer()
        self.z = z_grid(k, self.t)
        assert len(self.x)+len(self.y)+len(self.z) == (
            comb(k+2, 3)+comb(k+1, 2)+k*comb(k, 2)+2*k)
        self.K = max(1+1458*self.H*(3+12*self.H),
                     max(sum(map(abs, row)) for row in self.inverse),
                     8*k*self.t/self.margin)
        self.U = max(self.norms(q) for q in self.x+self.y+self.z)
        self.T = int(2*self.K*self.U)+1
        assert self.T > 2*self.K*self.U
        self.sites = [tuple(v*scale for v in q)
                      for rows, scale in ((self.x, self.T**2), (self.y, self.T), (self.z, 1))
                      for q in rows]
        assert len(set(self.sites)) == len(self.sites)

    def point(self, a):
        q = tuple(u+dot(a, v) for u, v in zip(self.o, zip(*self.v)))
        assert min(q) > 0
        assert self.chart(q) == (1, list(a))
        return q

    def chart(self, q):
        u = Q(dot(q, self.c), dot(self.o, self.c))
        v = [(x-u)/self.c[-1] for x in q[:-1]]
        a = sum(v)/self.k
        z = [t-a for t in v]
        assert all(x == u*y+dot(z, w) for x, y, w in zip(q, self.o, zip(*self.v)))
        return u, z

    def leading(self, q):
        u, z = self.chart(q)
        w = [3*u-sum(z)]+z
        factors = [[Q(1)] for _ in w]
        for x, row in zip(w, factors):
            for i in range(3):
                row.append(row[-1]*(x-i*u)/(i+1))
        px = [u*prod(row[j] for row, j in zip(factors, (3-sum(a),)+a))
              for a in self.small]
        qx = [z[i]*z[j] for i, j in self.pairs]
        return px, qx

    def linear(self, q):
        n = dot(q, self.c)
        return [Q(n*x) for x in q]+[Q(n*q[j]*q[h], q[i]) for i, j, h in self.poles]

    def last(self, q, midpoint):
        n = dot(q, self.c)
        v = [Q(n, x) for x in q]
        s = sum(a*b for a, b in zip(v, midpoint, strict=True))
        return [x/15+2*x*(s-x*a)/9 for x, a in zip(v, midpoint)]+[x*x for x in v]

    def norms(self, q):
        px, qx = self.leading(q)
        w = sum(map(abs, qx))
        return (sum(map(abs, px))+18*self.H*w*w+w+
                sum(self.linear(q))+sum(self.last(q, [1]*self.k)))

    def middle(self):
        chosen, pivots = [], []
        for q in y_grid(self.k):
            row = self.linear(q)
            for j, v in pivots:
                c = row[j]
                if c:
                    row = [x-c*y for x, y in zip(row, v)]
            if not any(row):
                continue
            j = next(i for i, x in enumerate(row) if x)
            pivots.append((j, [x/row[j] for x in row]))
            chosen.append(q)
            if len(chosen) == len(row):
                break
        assert len(chosen) == self.k+len(self.poles)
        return chosen, inv([self.linear(q) for q in chosen])

    def outer(self):
        k = self.k
        t = 2
        while True:
            margin = Q(1)
            for basis in range(k+1):
                a = [int(i == basis) for i in range(k)]
                rows = [[x/dot(q, self.c)**2 for x in self.last(q, a)]
                        for q in z_grid(k, t)]
                top = [[2*t*(x-y) for x, y in zip(u, v)] for u, v in zip(rows, rows[k:])]
                bottom = [[2*y-x for x, y in zip(u, v)] for u, v in zip(rows, rows[k:])]
                for i, col in enumerate(zip(*(top+bottom))):
                    margin = min(margin, col[i]-sum(abs(x) for j, x in enumerate(col) if j != i))
            if margin > 0:
                return t, margin
            t *= 2


def evaluate(plan, state, q):
    """Return F0, F2, F4 for any future positive integer subdivision vector."""
    p, b, y, a, d = state
    px, qx = plan.leading(q)
    u = dot(qx, b)
    f4 = dot(px, p)+9*u*u
    f2 = u+dot(plan.linear(q), y)
    f0 = Q(1, 36)+dot(plan.last(q, [x/2 for x in a]), a+d)
    return f0, f2, f4


def beta(plan, state, q):
    return 2*sum(evaluate(plan, state, q))/dot(plan.c, q)**4


if __name__ == "__main__":
    import json
    import sys
    plan = Probes(list(map(int, sys.argv[1:])))
    print(json.dumps({"counts": plan.c, "t": plan.t, "T": plan.T,
                      "K": str(plan.K), "U": str(plan.U), "margin": str(plan.margin),
                      "sites": plan.sites}, indent=2))
