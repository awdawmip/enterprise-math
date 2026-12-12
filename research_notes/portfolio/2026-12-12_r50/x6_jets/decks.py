"""Exhaustive finite certificate for the abstract weighted binary deck.

This module only treats combinatorial words and integer polynomial identities.
The separate signed BRC check of the lifted witnesses is in check.py.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, lcm


def convolution(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def forced_divisor(n, s):
    """Monic up to sign, with constant term 1. Proof in census.md."""
    factors = []
    poly = [1]
    for _ in range(s):
        poly = convolution(poly, [1, -1])
    if n < 2**s:
        factors.append(2)
        poly = convolution(poly, [1, 1])
    for p in (3, 5, 7):
        cap = (n + p - 1) // p
        if (p * cap**2)**((p-1)//2) < p**s or (s >= p and cap < p):
            factors.append(p)
            poly = convolution(poly, [1] * p)
    return factors, poly


def schur_rows(poly, dim):
    """Right-to-left completion of squares for ||poly * x||^2."""
    corr = [sum(x * y for x, y in zip(poly, poly[d:])) for d in range(dim)]
    form = [[Fraction(corr[abs(i-j)]) for j in range(dim)] for i in range(dim)]
    rows = []
    for i in reversed(range(dim)):
        v = form[i][:i+1]
        pivot = v[-1]
        assert pivot > 0
        mult = lcm(*(z.denominator for z in v))
        row = [int(z * mult) for z in v]
        weight = 1 / (pivot * mult**2)
        rows.append((row, weight.numerator, weight.denominator))
        for j in range(i):
            coeff = v[j] / pivot
            for k in range(i):
                form[j][k] -= coeff * v[k]
    rows.reverse()
    # An independent identity check of all coefficients of the quadratic form.
    for j in range(dim):
        for k in range(j, dim):
            rec = sum(Fraction(row[j] * row[k] * p, q)
                      for row, p, q in rows[k:])
            assert rec == corr[k-j]
    return rows


def ternary(n, s):
    """Find all +/-/0 differences through length n, oriented and stripped."""
    factors, poly = forced_divisor(n, s)
    dim = n + 1 - len(poly)
    description = {"n": n, "multiplicity_at_least": s,
                   "prime_factors": factors, "divisor": poly}
    if dim <= 0:
        return description, []
    rows = schur_rows(poly, dim)
    x = [0] * dim
    hits = []
    counts = [0] * (dim + 1)
    scale = 2**24

    def visit(j, budget):
        counts[j] += 1
        if j == dim:
            c = convolution(x, poly)
            if max(c) > 1 or min(c) < -1:
                return
            while not c[-1]:
                c.pop()
            assert c[0] == 1
            assert all(sum(a * comb(k, q) for k, a in enumerate(c)) == 0
                       for q in range(s))
            hits.append(tuple(c))
            return
        row, num, den = rows[j]
        shift = sum(poly[h] * x[j-h] for h in range(1, min(j+1, len(poly))))
        prev = sum(row[k] * x[k] for k in range(j))
        for z in ((1,) if j == 0 else (-1, 0, 1)):
            x[j] = z - shift
            # Each cost is rounded DOWN. No admissible vector can be pruned.
            cost = (prev + row[j] * x[j])**2 * num * scale // den
            if cost <= budget:
                visit(j + 1, budget - cost)

    visit(0, n * scale)
    assert len(set(hits)) == len(hits)
    description.update(nodes_by_depth=counts, hits_by_length=dict(Counter(map(len, hits))))
    return description, sorted(hits, key=lambda x: (len(x), x))


def ordered_pairs(indices, exponents):
    pairs = list(combinations(sorted(indices), 2))
    return tuple(sum(i**a * j**b for i, j in pairs) for a, b in exponents)


def survivors(diff, d):
    """Necessary two-D conditions, followed by an exact list of common supports."""
    h = (d - 6) // 2
    tests = [(k-b, b) for k in range(1, h+1) for b in range((k+1)//2)]
    pos = {i for i, z in enumerate(diff) if z > 0}
    neg = {i for i, z in enumerate(diff) if z < 0}
    free = [i for i, z in enumerate(diff) if not z]

    def score(shared):
        f = ordered_pairs(pos | shared, tests)
        g = ordered_pairs(neg | shared, tests)
        return tuple(a - b for a, b in zip(f, g))

    base = score(set())
    col = [tuple(x-y for x, y in zip(score({i}), base)) for i in free]
    target = tuple(-x for x in base)
    half = len(free) // 2

    def subsets(start, end):
        val = [0] * len(base)
        picked = set()

        def rec(i):
            if i == end:
                yield tuple(val), set(picked)
                return
            yield from rec(i+1)
            picked.add(free[i])
            for k, x in enumerate(col[i]):
                val[k] += x
            yield from rec(i+1)
            for k, x in enumerate(col[i]):
                val[k] -= x
            picked.remove(free[i])

        return rec(start)

    left = defaultdict(list)
    for key, picked in subsets(0, half):
        left[key].append(picked)
    for key, right in subsets(half, len(free)):
        needed = tuple(t-k for t, k in zip(target, key))
        for block in left.get(needed, ()):
            q = block | right
            assert not any(score(q))
            yield tuple("".join(str(int(i in S or i in q)) for i in range(len(diff)))
                        for S in (pos, neg))


def weight(word):
    return 2 * len(word) + word.count("D")


def deck(bits, d, one=1, add=int.__add__):
    """All choices omit, select E, or select D at a 1-bit."""
    ans = {"": one}
    for bit in bits:
        assert bit in "01"
        for word, count in tuple(ans.items()):
            for letter in ("ED" if bit == "1" else "E"):
                w = word + letter
                if weight(w) <= d:
                    ans[w] = add(ans[w], count) if w in ans else count
    return ans


def leading_word(w):
    # T > U, encoded by 1 > 0.
    return "".join("11" if s == "E" else "110" for s in w)


def separation(u, v, d):
    a, b = deck(u, d), deck(v, d)
    diffs = {k: a.get(k, 0) - b.get(k, 0) for k in set(a) | set(b)
             if a.get(k, 0) != b.get(k, 0)}
    if not diffs:
        return None
    degree = min(map(weight, diffs))
    first = [w for w in diffs if weight(w) == degree]
    assert len(set(map(leading_word, first))) == len(first)
    w = max(first, key=leading_word)
    return degree, w, diffs[w]


def census():
    # For a difference visible first at degree >d >=3, multiplicity at 1
    # is at least floor((d-1)/2). Each scan covers ALL shorter lengths.
    tables, cases = [], []
    minima = {1: 1, 2: 1}
    witnesses = {3: ("1", "0")}
    for s, cap in enumerate([2, 4, 7, 12, 16, 30, 42, 42, 42], 1):
        desc, items = ternary(cap, s)
        tables.append(desc)
        if s >= 8:
            continue
        for d in (2*s+1, 2*s+2):
            counts = Counter()
            survive = 0
            for diff in items:
                for u, v in survivors(diff, d):
                    survive += 1
                    found = separation(u, v, d + 1)
                    if found is None or found[0] > d:
                        n = len(u)
                        counts[n] += 1
                        if d not in minima or n < minima[d]:
                            minima[d] = n
                        if found is not None:
                            old = witnesses.get(found[0])
                            if old is None or len(old[0]) > n:
                                witnesses[found[0]] = u, v
            cases.append({"through_degree": d, "length_cap": cap,
                          "pair_filter_survivors": survive,
                          "deck_collisions_at_stripped_lengths": dict(counts)})
            assert d in minima or cap == 42
    assert all(d in minima for d in range(1, 15))
    assert 15 not in minima and 16 not in minima
    bounds = []
    for n in range(1, 43):
        full = 1 + max(d for d, k in minima.items() if k <= n)
        mult = max([0] + [t["multiplicity_at_least"] for t in tables
                          if t.get("hits_by_length") and min(t["hits_by_length"]) <= n])
        sparse = 2 * mult + 3
        assert len(witnesses[full][0]) <= n and full <= sparse
        if bounds and bounds[-1][2:] == [full, sparse]:
            bounds[-1][1] = n
        else:
            bounds.append([n, n, full, sparse])
    assert not tables[-1].get("hits_by_length")
    return {"bounds_first_last_full_sparse": bounds,
            "difference_sieves": tables, "tests": cases}, witnesses
