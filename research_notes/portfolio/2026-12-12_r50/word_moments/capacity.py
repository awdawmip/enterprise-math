"""Exact finite collision widths via the Euler derivation, no word-length search."""
from collections import defaultdict
from math import comb, factorial, gcd, lcm, prod
from itertools import product, combinations
from functools import lru_cache
import json

D = 20
ODD = tuple(range(3, D, 2))


def columns(m):
    for k in range(3, m+1, 2):
        h = {3: 1, 5: 2, 7: 3, 9: 6}.get(k, k-2)
        if m < k+h:
            return 1+(m-k)//2
    return 0


FIX = tuple((m, j) for m in range(3, D) for j in range(min(columns(m), D-m)))


def zero():
    return [[0]*(r+1) for r in range(D)]


def inverse_right(X, a):
    # Matrix product X U_a^{-1}, including the diagonal of X.
    Y = zero()
    for r in range(D):
        v = 0
        Y[r][r] = X[r][r]
        for u in range(r-1, -1, -1):
            v = -a*(X[r][u+1]+(u+2)*v)
            Y[r][u] = X[r][u]+v
    return Y


def first(a):
    # E(U_a) U_a^{-1}; E multiplies each subdiagonal by its index.
    X = zero()
    for u in range(D):
        term = a
        for r in range(u+1, D):
            X[r][u] = (r-u)*term
            term *= -a*r
    return inverse_right(X, a)


def lift(X, a):
    # Ad(U_a)(X)-X.
    Y = inverse_right(X, a)
    out = zero()
    for u in range(D):
        v = 0
        for r in range(u+1, D):
            v = a*(Y[r-1][u]-(r-1)*v)
            out[r][u] = Y[r][u]+v-X[r][u]
    return out


@lru_cache(None)
def nodes(m, j):
    pts = list(range(j+1))+[-m-1-i for i in range(j)]
    den = [prod(x-y for y in pts if y != x) for x in pts]
    common = lcm(*den)
    multipliers = [common//s for s in den]
    for i in range(j):
        multipliers[i] += (-1)**(m+1)*multipliers[j+1+i]
    return common, multipliers[:j+1]


def dd(X, m, j):
    den, coeff = nodes(m, j)
    value = sum(c*X[m+i][i] for i, c in enumerate(coeff))
    assert value % den == 0
    return value//den


def words(length):
    return product((0, 1), repeat=length)


def enumerate_y(a):
    prev = {}
    for length in range(1, D//2+1):
        cur = {}
        for w in words(length):
            c = a if w[0] == 0 else 1
            cur[w] = X = lift(prev[w[1:]], c) if prev else first(c)
            assert all(X[m][0] == 0 for m in range(2*length-1))
            yield w, X
        prev = cur


@lru_cache(None)
def lagrange(m):
    # m! times the Lagrange polynomials at 0,1,...,m, ascending coefficients.
    out = []
    for i in range(m+1):
        p = [(-1)**(m-i)*comb(m, i)]
        for j in range(m+1):
            if j != i:
                p = [(p[t-1] if t else 0)-x*j for t, x in enumerate(p)]+[p[-1]]
        out.append(p)
    return tuple(zip(*out))


def interpolate(v):
    m = len(v)-1
    out = []
    for p in lagrange(m):
        z = sum(x*y for x, y in zip(p, v))
        assert z % factorial(m) == 0
        out.append(z//factorial(m))
    return tuple(out)


def checks(sublayers):
    # Direct full products at (2,1), independent of first and lift.
    def mul(X, Y):
        return [[sum(X[r][i]*Y[i][u] for i in range(u, r+1))
                 for u in range(r+1)] for r in range(D)]

    def unit(a):
        return [[(-1)**(r-u-1)*a**(r-u)*prod(range(u+1, r))
                 if r > u else 1 for u in range(r+1)] for r in range(D)]

    units = (unit(2), unit(1))
    total = 0
    for n in range(1, 7):
        for w in words(n):
            M = unit(0)
            for bit in w:
                M = mul(M, units[bit])
            W = zero()
            for h in range(1, n+1):
                for v in combinations(w, h):
                    for r, row in enumerate(sublayers[v]):
                        for u, z in enumerate(row):
                            W[r][u] += z
            assert mul(W, M) == [[(r-u)*x for u, x in enumerate(row)] for r, row in enumerate(M)]
            total += 1
    return total


def catalog():
    values = defaultdict(list)
    fixed = {}
    total = None
    for a in range(D):
        small = {}
        for w, X in enumerate_y(a):
            if a == 2:
                if len(w) <= 6:
                    small[w] = X
                fixed[w] = tuple(dd(X, m, j) for m, j in FIX)
            for m in ODD:
                if a <= m:
                    values[w, m].append(X[m][0])
        if a == 2:
            total = checks(small)
    formal = {key: interpolate(val) for key, val in values.items()}
    return fixed, formal, total


def functionals(m):
    # Modulo the known sum of all mixed coefficients, use the cheapest basis.
    out = set()
    for j in range(1, m-1):
        for f in (lambda i: int(i == j), lambda i: int(i <= j),
                  lambda i: comb(i, j), lambda i: comb(m-i, j),
                  lambda i: (-1)**i*comb(i, j)):
            h = tuple(f(i)-f(m-1) for i in range(1, m-1))
            g = gcd(*h)
            if g:
                out.add(tuple(x//g for x in h))
    return sorted(out)


def spans(table):
    out = []
    for (left, right), numbers in sorted(table.items()):
        base = min(numbers)
        if base != max(numbers):
            out.append((left, right, max(numbers)-base, gcd(*(v-base for v in numbers))))
    return out


def bounds(fixed, formal):
    def shape(w):
        return len(w)-sum(w), sum(w)
    const = {}
    for i, pair in enumerate(FIX):
        table = defaultdict(list)
        for w, v in fixed.items():
            table[shape(w)].append(v[i])
        const[pair] = spans(table)
    poly = {}
    for m in ODD:
        # Every Y of a fixed composition has the same pure and mixed totals.
        test = defaultdict(set)
        for w in fixed:
            v = formal[w, m]
            test[shape(w)].add((v[0], v[-1], sum(v)))
        assert all(len(s) == 1 for s in test.values())
        poly[m] = []
        for h in functionals(m):
            table = defaultdict(list)
            for w in fixed:
                v = formal[w, m]
                table[shape(w)].append(sum(x*y for x, y in zip(v[1:], h)))
            poly[m].append((h, spans(table)))
    return const, poly


def alternatives(n, m, data):
    width = step = 0
    for a, b, spread, multiple in data:
        z = comb(n//2, a)*comb(n-n//2, b)
        if z:
            width += z*spread
            step = gcd(step, multiple)
    return 1+width//lcm(step or 1, m)


def retain(sorted_options, rank):
    rows = {}
    sizes = []
    for size, h in sorted_options:
        v = list(h)
        for pivot, w in sorted(rows.items()):
            if v[pivot]:
                v = [w[pivot]*x-v[pivot]*y for x, y in zip(v, w)]
                g = gcd(*v)
                if g:
                    v = [x//g for x in v]
        if any(v):
            rows[next(i for i, x in enumerate(v) if x)] = v
            sizes.append(size)
            if len(rows) == rank:
                return sizes
    raise ValueError("incomplete family")


def capacity(bounds, formal, n, d):
    const, poly = bounds
    if not formal:
        items = []
        for (m, j), data in const.items():
            if m+j < d:
                complete = all(columns(t) <= d-t for t in range(3, m))
                step = m*(2*j+m+1) if complete and m % 2 == 0 else m
                items.append(alternatives(n, step, data))
        return items
    items = []
    for m in range(3, d, 2):
        options = sorted((alternatives(n, m, data), h) for h, data in poly[m])
        items += retain(options, m-2)
    return items


def point(bounds, formal, d):
    def compare(n):
        sizes = capacity(bounds, formal, n, d)
        return comb(n, n//2), prod(sizes), sizes
    lo, hi = 1, 2
    while True:
        words, matrices, _ = compare(hi)
        if words > matrices:
            break
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        words, matrices, _ = compare(mid)
        if words > matrices:
            hi = mid
        else:
            lo = mid
    words, matrices, sizes = compare(hi)
    assert words > matrices
    return dict(d=d, n=hi, strict=True, words_bits=words.bit_length(),
                capacity_bits=matrices.bit_length(), coordinates=len(sizes))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    fixed, formal, total = catalog()
    data = bounds(fixed, formal)
    out = dict(subword_tables=len(fixed), direct_checks=total,
               fixed_2_1=[point(data, False, d) for d in range(4, D+1)],
               formal=[point(data, True, d) for d in range(4, D+1, 2)])
    print(json.dumps(out, indent=2, sort_keys=True))
