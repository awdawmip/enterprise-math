"""Finite model of the elementary driver, with dynamic evaluation in split algebras.

This is the extra quasi-polynomial route in driver.md. It does not implement
the external curve/norm splitter. Inputs use a promised prime p and
low-degree-first coefficient lists over F_p.
"""
from collections import Counter
from fields import Table, Ring, valuation, prime, divmod_poly, monic_gcd, subtract


def clean(v):
    while v and not v[-1]:
        v.pop()
    return tuple(v)


def add(B, a, b):
    v = list(a) + [B.zero]*max(0, len(b)-len(a))
    for j, c in enumerate(b):
        v[j] = B.add(v[j], c)
    return clean(v)


def negative(B, a):
    return tuple(B.neg(x) for x in a)


def mul(B, a, b):
    w = [B.zero]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    w[i+j] = B.add(w[i+j], B.mul(x, y))
    return clean(w)


def divide(B, a, b):
    """A nonconstant leading-coefficient zero test is routed to its owner."""
    w = list(a)
    if not b:
        raise ZeroDivisionError
    inv = B.one if b[-1] == B.one else B.inv(b[-1])
    q = [B.zero]*max(0, len(a)-len(b)+1)
    while len(w) >= len(b):
        k = len(w)-len(b)
        q[k] = B.mul(w[-1], inv)
        for j, x in enumerate(b):
            w[k+j] = B.add(w[k+j], B.neg(B.mul(x, q[k])))
        while w and not w[-1]:
            w.pop()
    return clean(q), tuple(w)


def poly_gcd(B, a, b):
    while b:
        a, b = b, divide(B, a, b)[1]
    c = B.inv(a[-1])
    return tuple(B.mul(x, c) for x in a)


class Base:
    zero = 0
    one = 1
    depth = 0

    def __init__(self, p):
        self.p = p

    def num(self, a):
        return a % self.p

    def add(self, a, b):
        return (a+b) % self.p

    def mul(self, a, b):
        return a*b % self.p

    def neg(self, a):
        return -a % self.p

    def inv(self, a):
        return pow(a, -1, self.p)


class Found(Exception):
    def __init__(self, owner, factor):
        self.owner, self.factor = owner, factor


class Quotient:
    """For split f, element zero tests and inverses can reveal a factor.

    Arithmetic skips structurally zero terms only as a computation shortcut.
    All decisions that require uniformity use mixed(), inv() or monic gcds.
    """
    zero = ()

    def __init__(self, B, f):
        self.B, self.f, self.p = B, f, B.p
        self.depth = B.depth+1
        self.one = (B.one,)
        self.x = divide(B, (B.zero, B.one), f)[1]

    def constant(self, a):
        return (a,) if a else ()

    def num(self, a):
        return self.constant(self.B.num(a))

    def add(self, a, b):
        return add(self.B, a, b)

    def neg(self, a):
        return negative(self.B, a)

    def mul(self, a, b):
        return divide(self.B, mul(self.B, a, b), self.f)[1]

    def power(self, a, n):
        y = self.one
        while n:
            if n & 1:
                y = self.mul(y, a)
            n >>= 1
            if n:
                a = self.mul(a, a)
        return y

    def evaluate(self, v, y):
        acc = self.zero
        for a in reversed(v):
            acc = self.add(self.mul(acc, y), self.constant(a))
        return acc

    def mixed(self, a):
        if not a or a == self.one:
            return
        g = poly_gcd(self.B, self.f, a)
        if len(g) > 1:
            assert len(g) < len(self.f)
            raise Found(self, g)

    def inv(self, a):
        if a == self.one:
            return self.one
        if not a:
            raise ZeroDivisionError
        B = self.B
        u, v = self.f, a
        x, y = self.zero, self.one
        while v:
            q, rem = divide(B, u, v)
            u, v = v, rem
            x, y = y, add(B, x, negative(B, mul(B, q, y)))
        b = B.inv(u[-1])
        if len(u) > 1:
            raise Found(self, tuple(B.mul(c, b) for c in u))
        return tuple(B.mul(c, b) for c in x)


def primary_fibres(A, table, stats):
    p, X, F = A.p, A.x, A.f
    K, w = table.entry(2)
    s = valuation(p-1, 2)
    lifted = tuple(A.constant(c) for c in F)
    h, rem = divide(A, lifted, (A.neg(X), A.one))
    assert not rem
    C = Quotient(A, h)
    delta = C.add(C.x, C.neg(C.constant(X)))
    z = C.power(delta, (p-1)//2**s)
    cells = [(0, h)]
    for j in range(s):
        scale = 2**(s-1-j)
        power = C.power(z, scale)
        next_cells = []
        for b, f in cells:
            target = K.power(w, b*scale)[0]
            diff = C.add(power, C.num(-target))
            g = poly_gcd(A, f, diff)
            if len(g) > 1:
                next_cells.append((b, g))
            if len(g) < len(f):
                q, rem = divide(A, f, g)
                assert not rem
                next_cells.append((b+2**j, q))
        cells = next_cells
    degrees = {b: len(g)-1 for b, g in cells}
    assert sum(degrees.values()) == len(F)-2
    assert all(degrees.get(b ^ (1 << (s-1))) == d for b, d in degrees.items())
    stats["uniform_profiles"] += 1
    return min(cells, key=lambda cell: (len(cell[1]), cell[0]))[1]


def cycle_test(A, image, table, stats):
    p, n, X = A.p, len(A.f)-1, A.x
    orbit = [X]
    for h in range(1, n+1):
        y = A.evaluate(image, orbit[-1])
        diff = A.add(y, A.neg(X))
        if not diff:
            break
        A.mixed(diff)
        orbit.append(y)
    else:
        raise ArithmeticError("a finite endomorphism must contain a cycle")
    assert h >= 2
    r = next(i for i in range(2, h+1) if h % i == 0)
    assert prime(r)
    stats["cycles"] += 1
    stats["largest_cycle_prime"] = max(r, stats["largest_cycle_prime"])
    K, w = table.entry(r)
    Q, zeta = p**K.d, K.x
    s = valuation(Q-1, r)
    # K tensor A. Only the coefficient zero tests use the split algebra A.
    E = Quotient(A, tuple(A.num(a) for a in K.g))

    def embed(value):
        return tuple(A.num(a) for a in value)

    nodes = orbit[::h//r]
    assert len(nodes) == r
    weights = [embed(K.power(zeta, -j % r)) for j in range(r)]
    for i in range(1, r):
        u = E.zero
        for k, t in zip(weights, nodes):
            u = E.add(u, E.mul(k, E.constant(A.power(t, i))))
        if u:
            break
    else:
        raise ArithmeticError("Vandermonde")
    for c in u:
        A.mixed(c)
    v = E.power(u, (Q-1)//r**s)
    b = 0
    stats["digit_separators"] += 1
    for j in range(s):
        scale = r**(s-1-j)
        test = E.power(v, scale)
        for d in range(r):
            h0 = b + d*r**j
            value = embed(K.power(w, h0*scale))
            diff = E.add(test, E.neg(value))
            for c in diff:
                A.mixed(c)
            if not diff:
                b = h0
                break
        else:
            raise ArithmeticError("missing digit")
    raise ArithmeticError("a nonconstant cycle character must split")


def split(B, f, table, stats):
    """One proper divisor of a promised totally split square-free polynomial."""
    n = len(f)-1
    if n < 2:
        raise ValueError("split degree")
    A = Quotient(B, f)
    stats["split_calls"] += 1
    stats["depth"] = max(stats["depth"], A.depth)
    try:
        cell = primary_fibres(A, table, stats)
        assert n % 2 == 1 and len(cell)-1 <= (n-1)//2
        # Lift a root computation over A. Keep the smaller child on each cut.
        while len(cell) > 2:
            left = split(A, cell, table, stats)
            right, rem = divide(A, cell, left)
            assert not rem
            cell = left if len(left) <= len(right) else right
        cycle_test(A, A.neg(cell[0]), table, stats)
    except Found as found:
        if found.owner is not A:
            raise
        assert 1 < len(found.factor) < len(f)
        return found.factor
    raise ArithmeticError("no separator")


def fixed_vector(A):
    """Nonconstant element of ker(Frob-I), or None when dimension one."""
    p, n = A.p, A.d
    mat = [[0]*n for _ in range(n)]
    z = A.one
    step = A.power(A.x, p)
    for j in range(n):
        for i, x in enumerate(z):
            mat[i][j] = x
        mat[j][j] = (mat[j][j]-1) % p
        z = A.mul(z, step)
    pivots = []
    for j in range(1, n):
        row = next((i for i in range(len(pivots), n) if mat[i][j]), None)
        if row is None:
            continue
        k = len(pivots)
        mat[k], mat[row] = mat[row], mat[k]
        d = pow(mat[k][j], -1, p)
        mat[k] = [x*d % p for x in mat[k]]
        for i in range(n):
            if i != k and mat[i][j]:
                q = mat[i][j]
                mat[i] = [(x-q*y) % p for x, y in zip(mat[i], mat[k])]
        pivots.append(j)
    free = next((j for j in range(1, n) if j not in pivots), None)
    if free is None:
        return None
    v = [0]*n
    v[free] = 1
    for i, j in enumerate(pivots):
        v[j] = -mat[i][free] % p
    b = clean(v)
    assert len(b) > 1 and A.power(b, p) == b
    return b


def minimal_split(A, b):
    """First dependence among 1,b,b^2,... over F_p."""
    p = A.p
    rows = []
    v = A.one
    for j in range(A.d+1):
        row = list(v) + [0]*(A.d-len(v)) + [0]*(A.d+1)
        row[A.d+j] = 1
        for k, y in rows:
            d = row[k]
            row = [(a-d*w) % p for a, w in zip(row, y)]
        k = next((i for i in range(A.d) if row[i]), None)
        if k is None:
            g = clean(row[A.d:])
            assert g[-1] == 1 and len(g) >= 3
            return g
        inv = pow(row[k], -1, p)
        rows.append((k, [a*inv % p for a in row]))
        v = A.mul(v, b)
    raise ArithmeticError("linear dependence")


def evaluate(A, coeffs, b):
    acc = A.zero
    for y in reversed(coeffs):
        acc = A.add(A.mul(acc, b), A.number(y))
    return acc


def factor(p, raw, aux, stats):
    """Return (leading coefficient, {monic irreducible: multiplicity})."""
    raw = clean([x % p for x in raw])
    if not raw:
        raise ValueError("zero polynomial")
    c = raw[-1]
    inv = pow(c, -1, p)
    f = tuple(x*inv % p for x in raw)
    n = len(f)-1
    table = Table(p, aux) if p > n and n > 1 else None
    out = Counter()
    todo = [(f, 1)]
    while todo:
        g, e = todo.pop()
        stats["nodes"] += 1
        if len(g) < 2:
            continue
        if len(g) == 2:
            out[g] += e
            continue
        dg = clean([i*g[i] % p for i in range(1, len(g))])
        if not dg:
            stats["frobenius_roots"] += 1
            todo.append((g[::p], e*p))
            continue
        d = monic_gcd(g, dg, p)
        if len(d) == 1:
            A = Ring(p, g)
            b = fixed_vector(A)
            if b is None:
                out[g] += e
                continue
            if table is None:
                stats["scalar_scans"] += 1
                for i in range(p):
                    d = monic_gcd(g, subtract(b, (i,), p), p)
                    if 1 < len(d) < len(g):
                        break
            else:
                h = minimal_split(A, b)
                stats["split_minimal"] += 1
                stats["largest_minimal"] = max(len(h)-1, stats["largest_minimal"])
                s = split(Base(p), h, table, stats)
                d = monic_gcd(g, evaluate(A, s, b), p)
        assert 1 < len(d) < len(g)
        z, rem = divmod_poly(g, d, p)
        assert not rem
        todo.extend(((d, e), (z, e)))
    return c, out
