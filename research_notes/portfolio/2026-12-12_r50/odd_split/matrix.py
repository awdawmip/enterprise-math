"""Exact Kummer norm checks. Base field F_p, q odd and q | p-1.
Only branch and infinity support of D is implemented. The solver receives
group polynomials H_i labelled by multiplicities, not their roots.
Polynomial coefficients are in increasing order, with () for zero.
"""
from collections import defaultdict
from functools import lru_cache
import json
from math import isqrt


class Polys:
    one = (1,)
    X = (0, 1)

    def __init__(self, p):
        self.p = p

    def tidy(self, a):
        a = [x % self.p for x in a]
        while a and not a[-1]:
            a.pop()
        return tuple(a)

    def add(self, a, b, c=1):
        v = list(a) + [0] * max(0, len(b)-len(a))
        for j, t in enumerate(b):
            v[j] += c*t
        return self.tidy(v)

    def mul(self, a, b, mod=()):
        v = [0] * (len(a)+len(b)-1)
        for i, t in enumerate(a):
            if t:
                for j, u in enumerate(b):
                    v[i+j] += t*u
        w = self.tidy(v)
        return self.divmod(w, mod)[1] if mod and len(w) >= len(mod) else w

    def divmod(self, a, b):
        inv = pow(b[-1], -1, self.p)
        v = [0] * max(0, len(a)-len(b)+1)
        while len(a) >= len(b):
            i = len(a)-len(b)
            v[i] = a[-1]*inv % self.p
            a = self.add(a, (0,)*i+b, -v[i])
        return self.tidy(v), a

    def exact(self, a, b):
        v, r = self.divmod(a, b)
        assert not r
        return v

    def gcd(self, a, b):
        while b:
            a, b = b, self.divmod(a, b)[1]
        return self.mul(a, (pow(a[-1], -1, self.p),))

    def power(self, x, n, H=()):
        # Negative powers below are only used for units in split F_p-algebras.
        if n < 0:
            assert H and self.gcd(x, H) == self.one
            n %= self.p-1
        y = self.one
        while n:
            if n & 1:
                y = self.mul(y, x, H)
            n //= 2
            if n:
                x = self.mul(x, x, H)
        return y

    def prod(self, terms, H=()):
        y = self.one
        for a in terms:
            y = self.mul(y, a, H)
        return y


def nullspace(p, rows, n):
    """A basis of the column kernel, with lexicographic pivot choices."""
    pivots = {}
    for a in rows:
        row = list(a)
        for i in range(n):
            x = row[i]
            if not x:
                continue
            if i in pivots:
                row = [(r-x*t) % p for r, t in zip(row, pivots[i])]
            else:
                inv = pow(x, -1, p)
                pivots[i] = tuple(t*inv % p for t in row)
                break
    kernel = []
    for j in range(n):
        if j in pivots:
            continue
        v = [0] * n
        v[j] = 1
        for i in sorted(pivots, reverse=True):
            v[i] = -sum(a*b for a, b in zip(pivots[i], v)) % p
        kernel.append(v)
    return kernel


def apply(p, rows, v):
    return [sum(a*b for a, b in zip(row, v)) % p for row in rows]


class Norm(Polys):
    def __init__(self, p, q, omega, layers, infinity, scalar):
        super().__init__(p)
        self.q = q
        self.H, self.w = zip(*layers)
        self.d = infinity
        self.scalar = scalar
        self.F = self.prod(self.H)
        self.N = len(self.F)-1
        self.s, self.t = 0, p-1
        while self.t % q == 0:
            self.s += 1
            self.t //= q
        self.omega = omega
        self.zeta = pow(omega, q**(self.s-1), p)
        assert self.s and 1 != self.zeta and pow(self.zeta, q, p) == 1
        assert self.N % q == 0 and q == len(self.d)
        assert self.divmod(self.X, self.F)[1] == self.power(self.X, p, self.F)
        assert sum(self.d)+sum((len(h)-1)*w for h, w in layers) == 0
        self.G = self.prod([(scalar,)]+[self.power(h, w) for h, w in layers if w > 0])
        self.B = self.prod(self.power(h, -w) for h, w in layers if w < 0)
        self.roots = []
        for i, (h, w) in enumerate(layers):
            a = self.prod([(scalar,)]+[self.power(u, v-w, h)
                                        for j, (u, v) in enumerate(layers) if j != i], h)
            r = self.unit_root(a, h)
            assert self.power(r, q, h) == a
            self.roots.append(r)
        self.dimensions = {}

    def unit_root(self, a, h):
        p, q, w, s, t = self.p, self.q, self.omega, self.s, self.t
        y = self.power(a, t*pow(t, -1, q**s), h)
        u = self.power(self.mul(a, self.power(y, -1, h), h), pow(q, -1, t), h)
        parts = [(h, 0)]
        for j in range(s):
            nxt = []
            lhs = self.power(y, q**(s-1-j), h)
            for H, v in parts:
                for b in range(q):
                    val = v+b*q**j
                    rhs = pow(w, val*q**(s-1-j), p)
                    d = self.gcd(H, self.add(lhs, (rhs,), -1))
                    if d != self.one:
                        nxt.append((d, val))
            parts = nxt
            assert self.prod(H for H, _ in parts) == h
        out = ()
        for H, v in parts:
            assert v % q == 0
            e = self.power(self.exact(h, H), p-1, h)
            out = self.add(out, e, pow(w, v//q, p))
        return self.mul(u, out, h)

    def rho(self, a, i=1):
        return tuple(self.mul(t, (pow(self.zeta, i*j, self.p),))
                     for j, t in enumerate(a))

    def curve_mul(self, a, b):
        c = [()] * self.q
        for i, f in enumerate(a):
            for j, g in enumerate(b):
                t = self.mul(f, g)
                if i+j >= self.q:
                    t = self.mul(t, self.F)
                k = (i+j) % self.q
                c[k] = self.add(c[k], t)
        return tuple(c)

    def orbit_product(self, a):
        v = (self.one,)+((),)*(self.q-1)
        for i in range(self.q):
            v = self.curve_mul(v, self.rho(a, i))
        assert v[0] and not any(v[1:])
        return v[0]

    @lru_cache(None)
    def series(self, a, f, count):
        # At infinity use the q-th root with constant 1. Other branches
        # follow from multiplication by zeta^j.
        p, q = self.p, self.q
        modulus = (0,)*count+(1,)
        root = [1]
        for i in range(1, count):
            v = self.power(tuple(root), q, modulus)
            coeff = self.F[-1-i] if i < len(self.F) else 0
            root.append((coeff-(v[i] if i < len(v) else 0))*pow(q, -1, p) % p)
        out = self.power(tuple(root), a, modulus)
        for H, r in zip(self.H, f):
            den = H[::-1]
            e = -1-r
            if e < 0:
                inv = [1]
                for i in range(1, count):
                    inv.append(-sum(den[j]*inv[i-j] for j in range(1, min(len(den), i+1))) % p)
                den, e = tuple(inv), -e
            out = self.mul(out, self.power(den, e, modulus), modulus)
        return out+(0,)*(count-len(out))

    def section(self, s):
        p, q, N = self.p, self.q, self.N
        columns = []
        for b in range(q):
            shifts = [sum(self.d[(j+t) % q] for t in range(b)) for j in range(q)]
            for a in range(q):
                f = tuple((a+b*w)//q for w in self.w)
                base = N+sum(e*(len(H)-1) for e, H in zip(f, self.H))-a*(N//q)
                for t in range(base+s+max(shifts)+1):
                    columns.append((b, a, t, f, shifts, base))
        n = len(columns)
        eq = defaultdict(lambda: [0]*n)
        ev = [[0]*n for _ in range(q*q)]
        for col, (b, a, t, f, shifts, base) in enumerate(columns):
            for i, (H, w, r) in enumerate(zip(self.H, self.w, self.roots)):
                rem = (a+b*w) % q
                u = self.prod([self.power(self.X, t, H), self.power(r, b, H)]
                              + [self.power(g, f[i]-f[j], H)
                                 for j, g in enumerate(self.H) if j != i], H)
                for l in range(q-rem):
                    z = pow(self.zeta, b*l+w*b*(b-1)//2, p)
                    for h, c in enumerate(u):
                        eq[('branch', i, l, rem+l, h)][col] = c*z % p
            for j in range(q):
                order = s+shifts[j]+base-t
                if order > 0:
                    continue
                for i, c in enumerate(self.series(a, f, 1-order)):
                    c = c*pow(self.zeta, a*j, p) % p
                    if order+i < 0:
                        eq[('inf', j, b, order+i)][col] = c
                    else:
                        wrap = 0 in [(j+l) % q for l in range(b)]
                        ev[q*j+(j+b) % q][col] = (c*self.scalar if wrap else c) % p
        basis = nullspace(p, eq.values(), n)
        self.dimensions[s] = len(basis)
        return columns, eq, ev, basis

    def solve(self):
        p, q = self.p, self.q
        left, right = -self.N-1, 0
        while right-left > 1:
            mid = (left+right)//2
            if self.section(mid)[-1]:
                right = mid
            else:
                left = mid
        columns, eq, ev, basis = self.section(right)
        # Test injectivity of infinity evaluation at the extreme twist.
        mats = [apply(p, ev, v) for v in basis]
        assert mats and not nullspace(p, zip(*mats), len(mats))
        # Use a linear combination, so a rank-one target can differ from
        # the first basis vector even when that vector was already rank one.
        M = [sum((j+1)*x for j, x in enumerate(row)) % p for row in zip(*mats)]
        i, j = divmod(next(i for i, c in enumerate(M) if c), q)
        output = [M[q*k+j]*M[q*i+l] % p for k in range(q) for l in range(q)]
        aug = [list(row)+[y] for row, y in zip(zip(*mats), output)]
        ker = nullspace(p, aug, len(basis)+1)
        assert len(ker) == 1 and ker[0][-1]
        v = [-x*pow(ker[0][-1], -1, p) % p for x in ker[0][:-1]]
        sol = apply(p, zip(*basis), v)
        assert not any(apply(p, eq.values(), sol)) and apply(p, ev, sol) == output
        # Clear a common denominator from all c_b. It is rho-invariant.
        top = [max(0, max(f[i] for _, _, _, f, _, _ in columns))
               for i in range(len(self.H))]
        C = [[() for _ in range(q)] for _ in range(q)]
        for t0, (b, a, t, f, _, _) in zip(sol, columns):
            if t0:
                a0 = self.prod([self.power(self.X, t)]
                               + [self.power(H, j-k) for H, j, k in zip(self.H, top, f)])
                C[b][a] = self.add(C[b][a], a0, t0)
        C = [tuple(v) for v in C]
        assert all(any(v) for v in C)
        hnum, hden = self.rho(C[0]), C[1]
        for b in range(1, q):
            assert self.curve_mul(hnum, C[b]) == self.curve_mul(hden, self.rho(C[b-1]))
        lhs = tuple(self.mul(self.B, x) for x in self.curve_mul(hnum, C[0]))
        rhs = tuple(self.mul(self.G, x) for x in self.curve_mul(hden, self.rho(C[-1])))
        assert lhs == rhs
        # Direct product of the q conjugates, independent of the rank argument.
        norm1 = self.orbit_product(hnum)
        norm2 = self.orbit_product(hden)
        assert self.mul(norm1, self.B) == self.mul(norm2, self.G)
        rankM = q-len(nullspace(p, (M[t:t+q] for t in range(0, q*q, q)), q))
        return dict(p=p, q=q, N=self.N, omega=self.omega, layers=list(zip(self.H, self.w)),
                    infinity=self.d, c=self.scalar, residual_roots=self.roots,
                    twist=right, dimensions=sorted(self.dimensions.items()),
                    columns=len(columns), equations=len(eq), initial_rank=rankM,
                    rank_one=output, h_numerator=hnum, h_denominator=hden,
                    norm_degrees=[len(norm1)-1, len(norm2)-1])


def examples():
    # Finite reproducibility fixtures only. The second layer is passed as a
    # single polynomial, constructed here from roots to certify splitting.
    for q, p, omega, roots in [
        (3, 7, 4, [1, 6]),
        (3, 19, 4, [1, 7]),
        (3, 109, 81, [1, 2, 4, 8, 16, 17, 19, 23]),
        (3, 109, 81, [1, 2, 4, 8, 16, 17, 19, 23, 27, 32, 33, 34, 38, 41]),
        (5, 31, 2, [1, 5, 6, 25]),
        (5, 101, 16, [1, 6, 10, 14]),
        (5, 101, 16, [1, 6, 10, 14, 17, 32, 36, 39, 41]),
        (7, 43, 21, [1, 6, 7, 36, 37, 42]),
    ]:
        assert all(p % j for j in range(2, isqrt(p)+1))
        R = Polys(p)
        H = R.prod(((p-x, 1) for x in roots))
        for w in ([1, -1, 0, q+1] if len(roots)+1 <= 5 else [1, -1]):
            d = [-w]+[0]*(q-1)
            obj = Norm(p, q, omega, [(R.X, w), (H, 0)], d, pow(H[0], w, p))
            yield obj.solve()


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions are required")
    print(json.dumps(list(examples()), sort_keys=True, indent=2))
