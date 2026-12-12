"""Exact arithmetic for k=F_13[T]/(T^9-3).  Packed coefficients have
non-overlapping limbs.  No random, primitive-root or factorization routines.
Univariate polynomials are tuples in ascending order, zero is ().
"""
from functools import lru_cache
from collections import Counter


class Field:
    p, degree, radicand, q, zeta = 13, 9, 3, 3, 3
    one = (1,)
    X = (0, 1)

    def __init__(self):
        p, d = self.p, self.degree
        self.Q = p**d
        # Each unreduced coefficient has at most d summands of size (p-1)^2.
        self.bits = (d*(p-1)**2).bit_length()
        self.mask = (1 << self.bits)-1
        self.omega = 1 << self.bits
        self.s, self.t = 0, self.Q-1
        while self.t % self.q == 0:
            self.s += 1
            self.t //= self.q
        self.counters = Counter()
        self.high = Counter()
        assert self.exp(self.radicand, self.q) == 1 and self.radicand != 1
        assert self.exp(self.omega, d) == self.radicand
        assert self.exp(self.omega, self.q**(self.s-1)) == self.zeta

    def encode(self, a):
        if isinstance(a, (tuple, list)):
            return [self.encode(t) for t in a]
        if not isinstance(a, int):
            raise TypeError(a)
        out, t = 0, 1
        for _ in range(self.degree):
            digit = a & self.mask
            assert digit < self.p
            out += digit*t
            t *= self.p
            a >>= self.bits
        assert not a
        return out

    @lru_cache(maxsize=32768)
    def add(self, a, b):
        if not a or not b:
            return a or b
        p, bits, mask = self.p, self.bits, self.mask
        t = a+b
        if t <= mask:
            return t % p
        c, shift = 0, 0
        while t:
            c |= ((t & mask) % p) << shift
            shift += bits
            t >>= bits
        return c

    @lru_cache(maxsize=32768)
    def neg(self, a):
        return self.mul(a, self.p-1)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    @lru_cache(maxsize=65536)
    def mul(self, a, b):
        if not a or not b:
            return 0
        if a == 1 or b == 1:
            return a*b
        bits, mask, p, d = self.bits, self.mask, self.p, self.degree
        t = a*b
        if t <= mask:
            return t % p
        t, upper = t & ((1 << (bits*d))-1), t >> (bits*d)
        c, shift = 0, 0
        while t or upper:
            c |= (((t & mask)+self.radicand*(upper & mask)) % p) << shift
            shift += bits
            t >>= bits
            upper >>= bits
        return c

    def exp(self, x, n):
        if n < 0:
            return self.exp(self.inv(x), -n)
        y = 1
        while n:
            if n & 1:
                y = self.mul(y, x)
            n //= 2
            if n:
                x = self.mul(x, x)
        return y

    @lru_cache(maxsize=8192)
    def inv(self, a):
        assert a
        if a < self.p:
            return pow(a, -1, self.p)
        x = self.exp(a, self.Q-2)
        assert self.mul(a, x) == 1
        return x

    def poly(self, terms):
        v = list(terms)
        while v and not v[-1]:
            v.pop()
        if len(v)-1 > self.high['polynomial_degree']:
            self.high['polynomial_degree'] = len(v)-1
        return tuple(v)

    def plus(self, a, b, c=1, shift=0):
        if not b or not c:
            return a
        v = list(a)+[0]*max(0, len(b)+shift-len(a))
        for i, x in enumerate(b):
            if x:
                v[i+shift] = self.add(v[i+shift], self.mul(c, x))
        return self.poly(v)

    def scale(self, a, c):
        return tuple(self.mul(x, c) for x in a) if c else ()

    def product(self, a, b, H=()):
        if not a or not b:
            return ()
        if len(a) == 1:
            c = self.scale(b, a[0])
        elif len(b) == 1:
            c = self.scale(a, b[0])
        else:
            v = [0]*(len(a)+len(b)-1)
            for i, x in enumerate(a):
                if x:
                    for j, y in enumerate(b):
                        if y:
                            v[i+j] = self.add(v[i+j], self.mul(x, y))
            c = self.poly(v)
        return self.quot(c, H)[1] if H and len(c) >= len(H) else c

    def quot(self, a, b):
        assert b
        if len(a) < len(b):
            return (), a
        if len(b) == 1:
            return self.scale(a, self.inv(b[0])), ()
        lead = self.inv(b[-1])
        v = list(a)
        out = [0]*(len(a)-len(b)+1)
        while len(v) >= len(b):
            i = len(v)-len(b)
            out[i] = self.mul(lead, v[-1])
            c = self.neg(out[i])
            for j, x in enumerate(b):
                if x:
                    v[i+j] = self.add(v[i+j], self.mul(c, x))
            while v and not v[-1]:
                v.pop()
        return tuple(out), tuple(v)

    def exact(self, a, b):
        quotient, rem = self.quot(a, b)
        assert not rem
        return quotient

    def gcd(self, a, b):
        while b:
            a, b = b, self.quot(a, b)[1]
        return self.scale(a, self.inv(a[-1])) if a else ()

    def reciprocal(self, a, H):
        x, y, u, v = H, a, (), self.one
        while y:
            q, r = self.quot(x, y)
            x, y, u, v = y, r, v, self.plus(u, self.product(q, v), self.p-1)
        assert len(x) == 1
        return self.quot(self.scale(u, self.inv(x[0])), H)[1]

    def power(self, a, n, H=()):
        if n < 0:
            return self.power(self.reciprocal(a, H), -n, H)
        y = self.one
        while n:
            if n & 1:
                y = self.product(y, a, H)
            n //= 2
            if n:
                a = self.product(a, a, H)
        return y

    def cancel(self, a, b):
        assert b
        c = self.gcd(a, b)
        x, y = self.exact(a, c), self.exact(b, c)
        lead = self.inv(y[-1])
        return self.scale(x, lead), self.scale(y, lead)

    def residue(self, a, b, H):
        if not a:
            return ()
        x, y = self.cancel(a, b)
        return self.product(x, self.reciprocal(y, H), H)

    def root(self, a, H):
        # H is square-free and splits into linear factors over k.
        q, s, t, w = self.q, self.s, self.t, self.omega
        y = self.power(a, t*pow(t, -1, q**s), H)
        root_t = self.power(self.product(a, self.reciprocal(y, H), H), pow(q, -1, t), H)
        parts = [(H, 0)]
        for j in range(s):
            nxt = []
            left = self.power(y, q**(s-1-j), H)
            for h, k in parts:
                for b in range(q):
                    e = k+b*q**j
                    right = self.exp(w, e*q**(s-1-j))
                    d = self.gcd(h, self.plus(left, (right,), self.p-1))
                    if d != self.one:
                        nxt.append((d, e))
            assert sum(len(d)-1 for d, _ in nxt) == len(H)-1
            parts = nxt
        result = ()
        for d, e in parts:
            assert e % q == 0
            co = self.exact(H, d)
            proj = self.product(co, self.reciprocal(co, d), H)
            result = self.plus(result, proj, self.exp(w, e//q))
        v = self.product(result, root_t, H)
        assert self.power(v, q, H) == a
        return v

    def kernel(self, rows, n):
        pivots = {}
        self.high['linear_cols'] = max(self.high['linear_cols'], n)
        count = 0
        for a in rows:
            count += 1
            row = list(a)
            assert len(row) == n
            for i in range(n):
                x = row[i]
                if not x:
                    continue
                if i in pivots:
                    c = self.neg(x)
                    for l in range(i, n):
                        v = pivots[i][l]
                        if v:
                            row[l] = self.add(row[l], self.mul(c, v))
                else:
                    t = self.inv(x)
                    pivots[i] = tuple(self.mul(t, v) for v in row)
                    break
        self.high['linear_rows'] = max(self.high['linear_rows'], count)
        out = []
        for j in range(n):
            if j in pivots:
                continue
            x = [0]*n
            x[j] = 1
            for i in sorted(pivots, reverse=True):
                x[i] = self.neg(self.dot(x, pivots[i]))
            out.append(x)
        return out

    def dot(self, u, v):
        t = 0
        for x, y in zip(u, v):
            if x and y:
                t = self.add(t, self.mul(x, y))
        return t

    def apply(self, rows, v):
        return [self.dot(row, v) for row in rows]
