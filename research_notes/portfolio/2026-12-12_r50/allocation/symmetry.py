"""A preflight identity certificate for finite sparse integer management DAGs.

The toy DAG is given by coefficients, not a table of terminal values.
Attach mask identities only after a zero Gram norm on the requested split.
"""
from collections import Counter
from itertools import combinations
from math import comb


def table(i, j):
    # Explicit split-conditioned public integer weights on the metadata only.
    weights = {
        (1, 2): (9, 9, 15, 18, 21, 24, 27, 30),
        (1, 3): (9, 12, 15, 15, 21, 24, 27, 30),
        (2, 2): (9, 12, 15, 18, 21, 21, 27, 30),
    }
    w = weights.get((i, j), (9, 12, 15, 18, 21, 24, 27, 30))
    p, q = Counter({(0, 0): 1000}), Counter()
    for u in range(8):
        bit = 1 << u
        for key in ((bit, 0), (0, bit)):
            p[key] -= 2 * w[u]
            q[key] += w[u]
        p[bit, bit] -= 7
        q[bit, bit] += 3
    if (i, j) in weights:
        # The scalar (|x|+|y|-i-j) is zero on the requested split. Its
        # sparse expansion is asymmetric in column names but band-symmetric.
        mark = 1 << {(1, 2): 0, (1, 3): 2, (2, 2): 4}[i, j]
        for u, v in ((mark, 0), (0, mark)):
            p[u, v] -= i + j
            for r in range(8):
                p[u | (1 << r), v] += 1
                p[u, v | (1 << r)] += 1
    return p, q


def norm(poly, i, j, n, paid):
    def ways(x, size):
        w = x.bit_count()
        return 0 if w > size else comb(n - w, size - w)
    total = 0
    for (x, y), a in poly.items():
        for (s, t), b in poly.items():
            paid["gram_products"] += 1
            total += a * b * ways(x | s, i) * ways(y | t, j)
    assert total >= 0
    return total


def swap_bit(mask, u, v):
    return (mask ^ (1 << u) ^ (1 << v)) if (
        (mask >> u ^ mask >> v) & 1) else mask


def delta(poly, u, v):
    values = Counter(poly)
    for (x, y), a in poly.items():
        values[swap_bit(x, u, v), swap_bit(y, u, v)] -= a
    return {k: v for k, v in values.items() if v}


def moments(poly, i, j, n, paid):
    # M[s] = sum f(x,y) [s in x].  Compute base and corrections.
    def extension(k, r):
        return comb(n - r, k - r) if k >= r else 0
    base, correction = 0, [0] * n
    for (x, y), a in poly.items():
        paid["moment_terms"] += 1
        u, v = x.bit_count(), y.bit_count()
        rest = a * extension(j, v)
        new = extension(i, u + 1)
        base += rest * new
        while x:
            b = x & -x
            correction[b.bit_length() - 1] += rest * (extension(i, u) - new)
            paid["moment_corrections"] += 1
            x ^= b
    return [base + c for c in correction]


def reduce_pivots(poly, i, j, pivot, n, paid):
    # A sufficient simplification before the exact Gram test. The two
    # remaining rows need not be polynomially independent on their slices.
    b = 1 << pivot
    for t, amount in enumerate((i, j)):
        new = Counter()
        for xy, c in poly.items():
            if not (xy[t] & b):
                new[xy] += c
                continue
            for r in range(-1, n):
                if r == pivot:
                    continue
                z = list(xy)
                z[t] ^= b
                if r >= 0:
                    z[t] |= 1 << r
                new[tuple(z)] += c * (amount if r == -1 else -1)
                paid["pivot_terms"] += 1
        poly = {k: v for k, v in new.items() if v}
    return poly


def identify():
    """No mask profiles, terminal rows or oracle calls are used."""
    paid = Counter()
    result = {}
    for i, j in ((1, 2), (1, 3), (2, 2)):
        p, q = table(i, j)
        paid["terms"] += len(p) + len(q)
        for poly in (p, q):
            assert all(poly[b, a] == c for (a, b), c in poly.items())
        mq = moments(q, i, j, 8, paid)
        for u, v in combinations(range(8), 2):
            paid["tested_transpositions"] += 1
            if mq[u] != mq[v]:
                paid["excluded_by_moment"] += 1
                continue
            f, g = delta(p, u, v), delta(q, u, v)
            paid["difference_terms"] += len(f) + len(g)
            pivot = next(s for s in range(8) if s not in (u, v))
            left = reduce_pivots(f, i, j, pivot, 8, paid)
            right = reduce_pivots(g, i, j, pivot, 8, paid)
            if norm(left, i, j, 8, paid) + norm(right, i, j, 8, paid) == 0:
                # Even the successful split has unequal formal coefficients.
                assert f and (i, j) not in result
                sigma = list(range(8))
                sigma[u], sigma[v] = v, u
                result[i, j] = tuple(sigma)
    assert len(result) == 3
    return result, dict(paid)


def value(poly, x, y):
    return sum(a for (u, v), a in poly.items()
               if x & u == u and y & v == v)


def audit():
    # This full small oracle runs separately, after identification.
    import fibers
    from stage import Plan
    sy, paid = identify()
    plan = Plan(8, 4)
    count = 0
    for i, j in plan.splits("AA"):
        p, q = table(i, j)
        for a in combinations(range(8), i):
            x = sum(1 << bit for bit in a)
            for b in combinations(range(8), j):
                y = sum(1 << bit for bit in b)
                pair = value(p, x, y), value(q, x, y)
                assert pair == fibers.observer(plan, "AA", (x, y), sy)
                assert pair == fibers.observer(plan, "AA", (y, x), sy)
                count += 1
    # A nontrivial residual Gram test and a nearby non-invariant control.
    paid_norm = Counter()
    assert norm({(3, 0): 1}, 1, 2, 8, paid_norm) == 0
    assert norm({(1, 0): 1, (2, 0): -1}, 1, 2, 8, paid_norm) == 56
    return dict(transpositions={str(k): v for k, v in sy.items()},
                preflight=paid, posthoc_checks=count)
