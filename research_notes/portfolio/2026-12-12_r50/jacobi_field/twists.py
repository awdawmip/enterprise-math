"""Deterministic finite-field transfer and cyclotomic shift splitters.

See twists.md. All markers and auxiliary primes belong to the caller's Table.
The model is for small public arithmetic cases, not a speed benchmark.
"""
from math import prod
from fields import (Ring, Tensor, digit_log, monic_gcd, orbit, prime, subtract,
                    two_extension, valuation)
from driver import Base, Quotient


def primes(n):
    return tuple(i for i in range(2, n+1) if prime(i))


def embed(table, source, target, stats):
    """Image of the source generator. Select one primitive idempotent by a tower."""
    p, a, d = source.p, source.d, target.d
    assert p == target.p == table.p and d % a == 0 and d < p
    if a == 1 or source.g == target.g:
        return source.x
    stats["nontrivial_transfers"] += 1
    L = Quotient(Base(p), target.g)
    A = Quotient(L, tuple(L.num(c) for c in source.g))
    frob = A.power(A.x, p)

    def sigma(b):
        return A.evaluate(b, frob)

    def trace_basis():
        for i in range(1, a):
            x = A.power(A.x, i)
            for j in range(1, d):
                v = A.mul(x, A.constant(L.power(L.x, j)))
                t = A.zero
                for _ in range(d):
                    t = A.add(t, v)
                    v = A.power(v, p)
                yield t
        # Traces with i=0 or j=0 are scalar and have zero nontrivial resolvent.

    e, D = A.one, 1
    while D < a:
        t = next(r for r in primes(a//D) if (a//D) % r == 0)
        k, w = table.entry(t)
        V = Quotient(A, tuple(A.num(c) for c in k.g))
        s = valuation(p**k.d-1, t)
        u = (p**k.d-1)//t**s

        def lift(value):
            return tuple(A.num(c) for c in value)

        weights = [lift(k.power(k.x, -i % t)) for i in range(t)]
        for b in trace_basis():
            G = V.zero
            for i in range(a//D):
                term = V.constant(A.mul(e, b))
                G = V.add(G, V.mul(term, weights[i % t]))
                for _ in range(D):
                    b = sigma(b)
            if G:
                break
        else:
            raise ArithmeticError("missing relative character")
        # G^t lies in e*k. Read it in a fixed nonzero coordinate of e.
        C = V.power(G, t)
        row = next(i for i, v in enumerate(e) if v)
        col = next(i for i, c in enumerate(e[row]) if c)
        inv = pow(e[row][col], -1, p)
        scalar = tuple(inv*v[row][col] % p if v else 0 for v in C)
        assert scalar and V.mul(V.constant(e), lift(scalar)) == C
        b = digit_log(k, t, s-1, k.power(w, t), k.power(scalar, u))
        test = V.mul(V.power(G, u), lift(k.power(w, -b % t**s)))
        assert V.power(test, t) == V.constant(e)
        z, total = V.constant(e), V.zero
        for _ in range(t):
            total = V.add(total, z)
            z = V.mul(z, test)
        assert len(total) == 1
        child = A.mul(total[0], A.num(pow(t, -1, p)))
        assert child and child != e and A.mul(e, child) == child
        assert A.mul(child, child) == A.power(child, p) == child
        v = child
        for _ in range(D*t):
            v = sigma(v)
        assert v == child
        e, D = child, D*t
        stats["relative_steps"] += 1

    ex = A.mul(A.x, e)
    row = next(i for i, v in enumerate(e) if v)
    result = L.mul(ex[row], L.inv(e[row]))
    assert A.mul(e, A.constant(result)) == ex
    assert L.evaluate(source.g, result) == L.zero
    return result


def transfer(table, K, r, exponent, stats):
    p = table.p
    if r == 2 and K.d == 2 and p % 4 == 3:
        L, w = two_extension(p)
    else:
        L, w = table.entry(r)
    s = valuation(p**L.d-1, r)
    assert s >= exponent
    w = L.power(w, r**(s-exponent))
    root = embed(table, L, K, stats)
    value = K.zero
    for a in reversed(w):
        value = K.add(K.mul(value, root), K.number(a))
    assert K.power(value, r**exponent) == K.one
    assert K.power(value, r**(exponent-1)) != K.one
    return value


def numeric_phi(p, d):
    out = {}
    for i in range(1, d+1):
        if d % i == 0:
            out[i] = (p**i-1)//prod(out[e] for e in out if i % e == 0)
    return out[d]


def profile(p, n, d):
    """Numerical parameters only. Remove the known primes, not the residual."""
    assert 1 <= d <= n < p and n >= 2
    N = T = numeric_phi(p, d)
    smooth = {}
    for r in primes(n):
        if T % r == 0:
            smooth[r] = valuation(T, r)
            T //= r**smooth[r]
    if d == 1:
        return N, T, smooth, 1, 1
    factors = [r for r in primes(d) if d % r == 0]
    power = prod(p**(d//r)-1 for r in factors)
    width = 2**(len(factors)-1)
    return N, T, smooth, power, width


class Twist:
    def __init__(self, table, n, d, stats):
        p = table.p
        N, T, smooth, H, width = profile(p, n, d)
        cap = T if d == 1 else 2*width*T-1
        if cap > p:
            raise ValueError(("shift bound exceeds field", p, n, d, cap))
        if d == 1:
            K = Ring(p, (0, 1))
        elif d == 2 and p % 4 == 3:
            K = two_extension(p)[0]
        elif d == 2:
            w = table.entry(2)[1][0]
            K = Ring(p, (p-w, 0, 1))
        else:
            r0 = next(r for r in smooth if len(list(orbit(p, r))) == d)
            K = table.entry(r0)[0]
        assert K.d == d
        self.p, self.K, self.d, self.cap = p, K, d, cap
        self.T, self.S, self.exponent = T, N//T, H*T % (p**d-1)
        self.stats = stats
        self.markers = {r: (s, transfer(table, K, r, s, stats)) for r, s in smooth.items()}
        assert self.exponent and self.exponent*self.S % (p**d-1) == 0

    def bound(self, m):
        if self.d == 1:
            return max(1, self.T-m+2)
        return 1 if m > (self.cap+1)//2 else self.cap-m+2

    def split(self, F):
        """One factor of monic, square-free, totally split F over F_p."""
        K, p, m = self.K, self.p, len(F)-1
        assert m >= 2 and F[-1] == 1
        A = Tensor(K, F)
        for a in range(self.bound(m)):
            self.stats["shifts"] += 1
            if self.d == 1:
                h = monic_gcd(F, (a, 1), p)
                if len(h) > 1:
                    return h
            base = (K.add(K.x, K.number(a)), K.one)
            G = A.power(base, self.exponent)
            assert A.power(G, self.S) == A.one
            for r, (s, w) in self.markers.items():
                v, b = A.power(G, self.S//r**s), 0
                for j in range(s):
                    scale = r**(s-j-1)
                    y = A.power(v, scale)
                    for u in range(r):
                        j0 = b+u*r**j
                        c = K.power(w, j0*scale)
                        h = F
                        for i in range(K.d):
                            values = tuple(t[i] if i < len(t) else 0 for t in y)
                            diff = subtract(values, (c[i] if i < len(c) else 0,), p)
                            h = monic_gcd(h, diff, p)
                        if 1 < len(h) < len(F):
                            return h
                        if len(h) == len(F):
                            b = j0
                            break
                    else:
                        raise ArithmeticError("lost a primary digit")
        raise ArithmeticError("all shifts failed")
