"""Small exact model of the Gauss idempotent construction in cyclotomic.md.

Coefficients run from low to high degree. External inputs are a prime p,
an integer 2 <= m < p, and a dictionary of supplied auxiliary primes.
A promised prime p is never tested by a loop of length proportional to p.
"""
from functools import lru_cache
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def valuation(n, r):
    assert n > 0 and r >= 2
    s = 0
    while n % r == 0:
        n //= r
        s += 1
    return s


def orbit(a, m):
    assert gcd(a, m) == 1 and m >= 2
    x = 1
    while True:
        yield x
        x = x * a % m
        if x == 1:
            return


def check_aux(p, r, ell):
    if not (2 <= r < p and prime(r) and ell not in (2, 3, p, r)
            and ell > 1 and (ell - 1) % (12*r) == 0
            and prime(ell) and pow(p, (ell-1)//r, ell) != 1):
        raise ValueError(("invalid auxiliary", p, r, ell))


def trim(v):
    while v and not v[-1]:
        v.pop()
    return tuple(v)


def subtract(a, b, p):
    out = list(a) + [0]*max(0, len(b)-len(a))
    for i, y in enumerate(b):
        out[i] = (out[i]-y) % p
    return trim(out)


def multiply(a, b, p):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i+j] += x*y
    return trim([x % p for x in c])


def divmod_poly(a, b, p):
    rem = list(a)
    quotient = [0]*max(0, len(a)-len(b)+1)
    recip = pow(b[-1], -1, p)
    while len(rem) >= len(b):
        u = quotient[len(rem)-len(b)] = rem[-1] * recip % p
        for i, x in enumerate(b):
            k = len(rem) - len(b) + i
            rem[k] = (rem[k]-x*u) % p
        while rem and rem[-1] == 0:
            rem.pop()
    return trim(quotient), tuple(rem)


def monic_gcd(a, b, p):
    while b:
        a, b = b, divmod_poly(a, b, p)[1]
    inv = pow(a[-1], -1, p)
    return tuple(x*inv % p for x in a)


@lru_cache(maxsize=None)
def phi(p, m):
    g = (p-1,) + (0,)*(m-1) + (1,)
    for d in range(1, m):
        if m % d == 0:
            g, rem = divmod_poly(g, phi(p, d), p)
            assert not rem
    return g


class Powers:
    def power(self, x, n):
        assert n >= 0
        y = self.one
        while n:
            if n & 1:
                y = self.mul(y, x)
            n >>= 1
            if n:
                x = self.mul(x, x)
        return y


class Ring(Powers):
    """F_p[X]/g, g monic. The same operations work in the split algebra."""
    one = (1,)
    zero = ()

    def __init__(self, p, g):
        assert len(g) > 1 and g[-1] == 1
        self.p, self.g = p, g
        self.d = len(g)-1
        self.indices = [(i, x) for i, x in enumerate(g[:-1]) if x]
        self.x = self.reduce((0, 1))

    def number(self, x):
        return (x % self.p,) if x % self.p else ()

    def reduce(self, poly):
        w = list(poly)
        for j in range(len(w)-1, self.d-1, -1):
            u = w[j] % self.p
            if u:
                for i, x in self.indices:
                    w[j-self.d+i] -= u*x
        return trim([x % self.p for x in w[:self.d]])

    def scale(self, a, k):
        return trim([x*k % self.p for x in a])

    def add(self, a, b):
        if len(b) > len(a):
            a, b = b, a
        v = list(a)
        for i, y in enumerate(b):
            v[i] = (v[i]+y) % self.p
        return trim(v)

    def mul(self, a, b):
        if not a or not b:
            return ()
        if len(a) == 1:
            return self.scale(b, a[0])
        if len(b) == 1:
            return self.scale(a, b[0])
        return self.reduce(multiply(a, b, self.p))

    def translate(self, a, v, m):
        out = [0]*m
        for i, x in enumerate(a):
            out[i*v % m] = x
        return self.reduce(out)


class Tensor(Powers):
    """K[Z]/Phi_m, with Phi_m stored over the base field."""
    def __init__(self, K, f):
        self.K = K
        self.d = len(f)-1
        self.indices = [(i, x) for i, x in enumerate(f[:-1]) if x]
        self.one = (K.one,)

    def reduce(self, v):
        K = self.K
        for i in range(len(v)-1, self.d-1, -1):
            if v[i]:
                for j, x in self.indices:
                    k = i-self.d+j
                    v[k] = K.add(v[k], K.scale(v[i], -x))
        return trim(v[:self.d])

    def add(self, a, b):
        if len(a) < len(b):
            a, b = b, a
        w = list(a)
        for j, x in enumerate(b):
            w[j] = self.K.add(w[j], x)
        return trim(w)

    def scale(self, a, c):
        return trim([self.K.mul(x, c) for x in a])

    def mul(self, a, b):
        K = self.K
        v = [()]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        v[i+j] = K.add(v[i+j], K.mul(x, y))
        return self.reduce(v)

    def powers_and_sum(self, x, n):
        if not n:
            return self.one, ()
        y, s = self.powers_and_sum(x, n//2)
        s = self.add(s, self.mul(s, y))
        y = self.mul(y, y)
        if n % 2:
            s, y = self.add(s, y), self.mul(y, x)
        return y, s


def character_coordinates(p, m):
    """Return independent projections of units modulo <p> onto prime powers."""
    units = tuple(i for i in range(1, m) if gcd(i, m) == 1)
    known = {a: () for a in orbit(p, m)}
    moduli = []
    # Scan for a cyclic group of largest possible r-power order modulo known.
    t = len(units)//len(known)
    for r in range(2, t+1):
        if t % r or not prime(r):
            continue
        while len(units)//len(known) % r == 0:
            best = 1
            for g in units:
                z = 1
                for j in range(1, t+1):
                    z = z*g % m
                    if z in known:
                        break
                assert z in known
                R = r**valuation(j, r)
                if R > best:
                    # j is the order modulo known. The lift must retain that
                    # r-part modulo <p> so direct coordinates stay independent.
                    h = pow(g, j//R, m)
                    y = pow(h, R, m)
                    if not any(known[y]):
                        best, seed = R, h
            assert best > 1
            moduli.append((r, best))
            ext = {}
            z = 1
            for j in range(best):
                for a, vec in known.items():
                    b = z*a % m
                    assert b not in ext
                    ext[b] = vec + (j,)
                z = z*seed % m
            known = ext
    assert len(known) == len(units)
    for i, (r, R) in enumerate(moduli):
        lab = {a: v[i] for a, v in known.items()}
        assert lab[p % m] == 0 and len(set(lab.values())) == R
        assert all(lab[x*y % m] == (lab[x]+lab[y]) % R for x in units for y in units)
        for f in range(2, m+1):
            if m % f:
                continue
            primitive = {a % f: x for a, x in lab.items()}
            if all(primitive[a % f] == x for a, x in lab.items()):
                assert set(primitive) == {u for u in range(1, f) if gcd(u, f) == 1}
                yield r, R, f, primitive, lab
                break
        else:
            raise ArithmeticError("no conductor")


def primary(K, r, ell):
    """Frozen character normalization. Use the original sequential Jacobi product."""
    p, d, zeta = K.p, K.d, K.x
    assert K.power(zeta, r) == K.one and zeta != K.one
    s = valuation(p**d-1, r)
    if s == 1:
        return zeta
    check_aux(p, r, ell)
    h = (ell-1)//r
    scalar = K.number(ell)
    if r != 2:
        base = pow(p, h, ell)
        powers = {pow(base, j, ell): j for j in range(r)}
        labels = [None] + [powers[pow(a, h, ell)] for a in range(1, ell)]
        den = pow(d, -1, r)
        values = [K.power(zeta, i) for i in range(r)]
        for a in range(1, r-1):
            bins = [0]*r
            for x in range(2, ell):
                bins[-den*(a*labels[x]+labels[1-x]) % r] += 1
            J = K.zero
            for count, z in zip(bins, values):
                J = K.add(J, K.scale(z, count))
            scalar = K.mul(scalar, J)
    w = K.power(scalar, (p**d-1)//r**s)
    assert K.power(w, r**(s-1)) == zeta
    return w


def two_extension(p):
    assert p % 4 == 3
    K = Ring(p, (1, 0, 1))
    s = valuation(p*p-1, 2)
    z = K.x
    for _ in range(s-2):
        a, b = z
        assert b
        c = pow((a*a+b*b) % p, (p+1)//4, p)
        assert (c*c-a*a-b*b) % p == 0
        for sign in (1, -1):
            u = (a+sign*c)*pow(2, -1, p) % p
            A = pow(u, (p+1)//4, p)
            if A and A*A % p == u:
                B = b*pow(2*A, -1, p) % p
                prev, z = z, (A, B)
                assert K.mul(z, z) == prev
                break
        else:
            raise ArithmeticError("norm square")
    assert K.power(z, 2**(s-2)) == K.x
    return K, z


def minimal(K, w):
    """Multiply all conjugate linear factors of a full-degree element."""
    coefs = [K.one]
    u = w
    for _ in range(K.d):
        out = [K.zero]*(len(coefs)+1)
        for j, a in enumerate(coefs):
            out[j] = K.add(out[j], K.scale(K.mul(u, a), -1))
            out[j+1] = K.add(out[j+1], a)
        coefs = out
        u = K.power(u, K.p)
    assert u == w and all(len(c) <= 1 for c in coefs)
    return tuple(c[0] if c else 0 for c in coefs)


def root_field(K, w, r, R):
    """Extend a table entry only far enough for a character of order R."""
    p = K.p
    if r == 2 and R > 2 and p % 4 == 3:
        K, w = two_extension(p)
    s = valuation(p**K.d-1, r)
    if R > r**s:
        e = R//r**s
        f = minimal(K, w)
        poly = [0]*(K.d*e+1)
        poly[::e] = f
        K = Ring(p, tuple(poly))
        w = K.x
        s = valuation(p**K.d-1, r)
        assert r**s == R
    assert K.d == len(list(orbit(p, R)))
    u = (p**K.d-1)//r**s
    assert K.power(w, r**s) == K.one and K.power(w, r**(s-1)) != K.one
    return K, w, s, u


def digit_log(K, r, s, base, value):
    """Compute the exponent in a promised cyclic subgroup of order r^s."""
    if s == 0:
        assert value == K.one
        return 0
    gen = K.power(base, r**(s-1))
    digits = {K.power(gen, i): i for i in range(r)}
    assert len(digits) == r
    accum = 0
    for j in range(s):
        rem = K.mul(value, K.power(base, (-accum) % (r**s)))
        digit = digits[K.power(rem, r**(s-1-j))]
        accum += digit * r**j
    assert K.power(base, accum) == value
    return accum


def coordinate_projector(m, f, lab, field, r, R):
    K, w, s, u = field
    p = K.p
    j = valuation(R, r)
    A = Tensor(K, phi(p, m))
    zeta = K.power(w, r**(s-j))
    g = [K.zero]*m
    for a, i in lab.items():
        g[a*(m//f)] = K.power(zeta, -i % R)
    G = A.reduce(g)
    C = A.power(G, R)
    assert len(C) == 1 and C[0]
    b = digit_log(K, r, s-j, K.power(w, R), K.power(C[0], u))
    scalar = K.mul(K.power(C[0], u//R), K.power(w, -b % r**s))
    V = A.scale(A.power(G, u % R), scalar)
    check, total = A.powers_and_sum(V, R)
    assert check == A.one and all(len(t) <= 1 for t in total)
    inv = pow(R, -1, p)
    return tuple(t[0]*inv % p if t else 0 for t in total), b


class Table:
    """No general polynomial factorization call. The supplied pool can be sparse."""
    def __init__(self, p, aux):
        self.p = p
        self.aux = dict(aux)
        for r, ell in self.aux.items():
            check_aux(p, r, ell)
        self.entries = {}
        self.splits = {}
        self.traces = {}
        self.used = set()

    def entry(self, r):
        p = self.p
        if r in self.entries:
            return self.entries[r]
        assert prime(r) and 2 <= r < p
        # Use a fixed low-coefficient-first lex order.
        g = min(self.split(r))
        K = Ring(p, g)
        assert K.d == len(list(orbit(p, r)))
        ell = None
        if valuation(p**K.d-1, r) > 1:
            self.used.add(r)
            ell = self.aux[r]
        w = primary(K, r, ell)
        self.entries[r] = K, w
        return K, w

    def split(self, m):
        if m in self.splits:
            return self.splits[m]
        p = self.p
        assert 2 <= m < p
        modulus = phi(p, m)
        ring = Ring(p, modulus)
        projection = ring.one
        trace = []
        for r, R, f, primitive, lab in character_coordinates(p, m):
            K, w = self.entry(r)
            field = root_field(K, w, r, R)
            e, b = coordinate_projector(m, f, primitive, field, r, R)
            assert e and ring.mul(e, e) == e
            assert ring.power(e, p) == e
            # The stabilizer of this projector must be the character kernel.
            assert all((ring.translate(e, a, m) == e) == (i == 0) for a, i in lab.items())
            trace.append(dict(r=r, R=R, conductor=f, degree=field[0].d, s=field[2], digit=b))
            projection = ring.mul(projection, e)
        assert projection and ring.mul(projection, projection) == projection
        H = set(orbit(p, m))
        parts = []
        remaining = {a for a in range(1, m) if gcd(a, m) == 1}
        while remaining:
            seed = min(remaining)
            remaining -= {seed*a % m for a in H}
            e = ring.translate(projection, seed, m)
            g = monic_gcd(modulus, subtract(e, (1,), p), p)
            assert len(g) == len(H)+1
            parts.append(g)
        self.traces[m] = trace
        self.splits[m] = tuple(sorted(parts))
        return self.splits[m]
