"""An integer dual certificate and an independent cyclic convolution check."""
from collections import Counter
from itertools import product

MU = (
    (0, 1, 2, 1, -2, 1),
    (-7, 6, -5, 0, 2, 0),
    (-2, 5, -2, 2, 0, 0),
    (0, 2, 0, 0, 0, 0),
)


def certificate():
    marks = set(product((0, 1), range(3)))
    centers = {(i, j) for i, j in marks if j != 1}
    step = ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))
    mu = {(i, j): MU[max(-i, i-1)][abs(j-1)]
          for i in range(-3, 5) for j in range(-4, 7)}
    p, r = Counter(), Counter()
    for (i, j), weight in mu.items():
        for u, v in step:
            p[i+u, j+v] += weight
        for u, v in marks:
            r[i-u, j-v] += weight
    for (i, j), weight in p.items():
        for u, v in centers:
            r[i-u, j-v] -= weight
    negative = {z: w for z, w in p.items() if w < 0}
    positive = {z: w for z, w in r.items() if w > 0}
    assert negative == {(0, 1): -5, (1, 1): -5}
    assert positive == {(0, 1): 14, (0, -1): 14, (0, 6): 2, (0, -6): 2,
                        **{z: 1 for z in product((-2, 2), (-4, 4))}}
    assert (sum(mu.values()), r[0, 0]) == (34, -36)
    return {"mu_sum": sum(mu.values()), "r_at_zero": r[0, 0],
            "negative_p": sorted(negative.items()), "positive_r": sorted(positive.items())}


def reciprocal(q, t):
    """One column of the inverse circulant matrix modulo a small prime."""
    near = (0, 1, q-1, t, q-t)
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        mat = [[int((i-j) % q in near) for j in range(q)]+[int(i == 0)] for i in range(q)]
        for j in range(q):
            v = next((i for i in range(j, q) if mat[i][j]), None)
            if v is None:
                break
            mat[j], mat[v] = mat[v], mat[j]
            inv = pow(mat[j][j], -1, p)
            mat[j] = [(a*inv) % p for a in mat[j]]
            for i in range(q):
                c = mat[i][j]
                if i != j and c:
                    mat[i] = [(a-c*b) % p for a, b in zip(mat[i], mat[j])]
        else:
            g = [row[-1] for row in mat]
            assert all(sum(g[(v-a) % q] for a in near) % p == int(v == 0)
                       for v in range(q))
            return p, g
    raise ArithmeticError("No verified inverse with the listed small primes")


def anchored(q, t, counts):
    """Test all one-edge, and all marked-square two-edge, omission equations.

    The first omitted edge is 0,1. The two selected square vertices in
    the mixed case are t,1+t. A final check separates every graph edge.
    """
    p, g = reciprocal(q, t)
    total = sum(g)
    step = (0, 1, q-1, t, q-t)
    cost = (4*q+2)//5
    square = {frozenset(e) for e in ((0, 1), (0, t), (1, t+1), (t, t+1))}

    def possible(plus, minus, need, avoid, mixed):
        counts["right_sides"] += 1
        omit = set()
        for v in range(q):
            c = (total+sum(g[(v-z) % q] for z in plus)
                 -sum(g[(v-z) % q] for z in minus)) % p
            if c > 1:
                return None
            if c:
                omit.add(v)
        if not set(need) <= omit or omit.intersection(avoid):
            return None
        if q-len(omit)+int(mixed) != cost:
            return None
        if not all(sum((v-a) % q in omit for a in step)
                   == 1+plus.count(v)-minus.count(v) for v in range(q)):
            return None
        seen = set()
        for x in range(q):
            for a in (1, t):
                edge = frozenset((x, (x+a) % q))
                signature = edge-omit
                if mixed and edge in square:
                    signature = signature | {q}
                seen.add(signature)
        if len(seen) != 2*q:
            return None
        return sorted(omit)

    pure, mixed = [], []
    for minus in ([()] if q % 5 == 3 else [(x,) for x in range(2, q)]):
        sol = possible((0, 1), minus, (0, 1), minus, False)
        if sol:
            pure.append(sol)
    if q % 5 == 4:
        for i in range(q):
            for d in (1, t):
                j = (i+d) % q
                if (i, j) == (0, 1):
                    continue
                sol = possible((0, 1, t, t+1, i, j), (), (0, 1, i, j), (t, t+1), True)
                if sol:
                    mixed.append(sol)
    counts["orientations"] += 1
    counts["pure_solutions"] += len(pure)
    counts["mixed_solutions"] += len(mixed)
    return pure, mixed


def unsigned(a, q):
    return min(a % q, (-a) % q)


def profile(q):
    """All step ratios t up to sign, keeping the distinguished edge horizontal."""
    assert q % 5 in (3, 4)
    counts = Counter()
    pure, mixed = {}, {}
    for t in range(2, (q+1)//2):
        p, m = anchored(q, t, counts)
        if p:
            pure[t] = p
        if m:
            mixed[t] = m
    want = pow(3, -1, q) if q % 5 == 3 else 3*pow(4, -1, q)
    assert set(pure) == {unsigned(want, q)}
    assert set(mixed) == ({q//2} if q % 5 == 4 else set())
    return {"q": q, "counts": counts, "pure": pure, "mixed": mixed}
