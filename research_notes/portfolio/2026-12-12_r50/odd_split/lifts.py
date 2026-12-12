"""Exhaustive genus-one check of geometric choices and label signs.
This is a small finite oracle test, not the unknown-root factoring algorithm.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import comb, isqrt
import json


p, q, zeta, omega = 7, 3, 4, 7
size = p**3


def digits(x):
    return (x % p, (x//p) % p, x//(p*p))


def pack(x, y, z):
    return x % p + p*(y % p) + p*p*(z % p)


def product_raw(x, y):
    a, b, c = digits(x)
    d, e, f = digits(y)
    return pack(a*d+4*(b*f+c*e), a*e+b*d+4*c*f, a*f+b*e+c*d)


elems = range(size)
add = [[pack(*(i+j for i, j in zip(digits(a), digits(b))))
        for b in elems] for a in elems]
mul = [[product_raw(a, b) for b in elems] for a in elems]
neg = [row.index(0) for row in add]
sub = [[add[a][neg[b]] for b in elems] for a in elems]
inv = [None]+[row.index(1) for row in mul[1:]]


def times(*terms):
    t = 1
    for v in terms:
        t = mul[t][v]
    return t


assert times(omega, omega, omega) == zeta and pow(zeta, 3, p) == 1
roots = defaultdict(list)
for i in elems:
    roots[mul[i][i]].append(i)


def weights(N, r):
    # Solve W_next[j]-W_next[j-1]=W[j], requiring zero sum.
    prev = [-N, N]+[0]*(r-2)
    val, left = 0, N
    while left % r == 0:
        val += 1
        left //= r
    m = 1+(r-1)*val
    W = [prev]
    for t in range(m):
        nxt = [0]
        for i in range(1, r):
            nxt.append(nxt[-1]+prev[i])
        avg, rem = divmod(sum(nxt), r)
        if t == m-1:
            assert rem
            break
        assert rem == 0
        nxt = [x-avg for x in nxt]
        assert sum(nxt) == 0 and [nxt[j]-nxt[j-1] for j in range(r)] == prev
        W.append(nxt)
        prev = nxt
    return W


def lattice_tests():
    rows = []
    for r in range(3, 114, 2):
        if any(r % i == 0 for i in range(2, isqrt(r)+1)):
            continue
        for N in range(r, 241, r):
            W = weights(N, r)
            rows.append((len(W), max(abs(x).bit_length() for w in W for x in w)))
    # Separate exact binomial tests, including high r-adic valuation.
    checks = 0
    for r in [3, 5, 7, 11, 13, 17, 19, 23, 97, 109]:
        for e in range(1, 6):
            m = 1+(r-1)*e
            for j in range(1, m):
                assert comb(r**e, j) % (r**((m-j+r-2)//(r-1))) == 0
                checks += 1
    return dict(lattices=len(rows), binomial_tests=checks, max_depth=max(x[0] for x in rows),
                max_bits=max(x[1] for x in rows))


def check_curve(a, b):
    # U=Y/X, Z=2ab/X-(a+b).  Z^2=A U^3+B, origin P_0.
    A, B = 4*a*b % p, (a-b)**2 % p
    O = None
    branch = (O, (0, (b-a) % p), (0, (a-b) % p))
    inf = tuple((pow(zeta, j, p), (-a-b) % p) for j in range(q))
    points = [O]+[(u, z) for u in elems for z in roots[add[times(A, u, u, u)][B]]]
    assert set(branch+inf).issubset(set(points))

    def minus(P):
        return (P[0], neg[P[1]]) if P else O

    def sigma(P):
        return (mul[zeta][P[0]], P[1]) if P else O

    @lru_cache(None)
    def chord(P, Q):
        # Return the group sum and a function with divisor P+Q-(P+Q)_E-O.
        # Each factor is a line specified as (sign, slope-or-None, base).
        if not P or not Q:
            return P or Q, ()
        if P == minus(Q):
            return O, ((1, None, P),)
        if P == Q:
            m = times(3, A, P[0], P[0], inv[mul[2][P[1]]])
        else:
            m = times(sub[P[1]][Q[1]], inv[sub[P[0]][Q[0]]])
        u = sub[sub[times(m, m, inv[A])][P[0]]][Q[0]]
        z = sub[times(m, sub[P[0]][u])][P[1]]
        R = u, z
        assert times(z, z) == add[times(A, u, u, u)][B]
        return R, ((1, m, P), (-1, None, R))

    def plus(P, Q):
        return chord(P, Q)[0]

    def lam(P):
        return plus(P, minus(sigma(P)))

    def sum_with_lines(seq):
        acc, lines = O, []
        for P in seq:
            acc, terms = chord(acc, P)
            lines.extend(terms)
        return acc, lines

    def lead(m, P, T):
        # Uniformizer U at finite branch points. At O use the original Y.
        if T is O:
            return (-2, a*b % p) if m is None else (-3, 2*(a*b)**2 % p)
        if m is None:
            return (0, neg[P[0]]) if P[0] else (1, 1)
        v = add[sub[T[1]][P[1]]][mul[m][P[0]]]
        if v:
            return 0, v
        if m:
            return 1, neg[m]
        return 3, times(A, inv[times(2, T[1])])

    W = weights(3, 3)

    def labels(R, w):
        # D=R-O. Positive and negative lists for lambda D-W.
        pos, negs = [R], [sigma(R)]
        for P, j in zip(inf, w):
            (negs if j > 0 else pos).extend([P]*abs(j))
        T1, L1 = sum_with_lines(pos)
        T2, L2 = sum_with_lines(negs)
        assert T1 == T2 and len(pos) == len(negs)
        h = []
        for P in branch:
            order, c = 0, 1
            for side, lines in [(1, L1), (-1, L2)]:
                for sign, m, S in lines:
                    e, f = lead(m, S, P)
                    order += side*sign*e
                    c = times(c, f if side == sign else inv[f])
            assert order == 0
            h.append(c)
        assert len({times(t, t, t) for t in h}) == 1
        # gamma=h(P_0) is permitted in this test with known points.
        l = tuple(times(pow(zeta, int(R == P)-int(P is O), p), h[0], inv[z])
                  for z, P in zip(h, branch))
        assert all(t in {1, 2, 4} for t in l)
        return l

    def test_chain(R):
        d = [lam(lam(R)), lam(R), R]
        tape = []
        for i, (T, w) in enumerate(zip(d, W)):
            ll = labels(T, w)
            tape.append(ll)
            if len(set(ll)) > 1:
                return i+1, tape
            assert i < 2
            U = O
            for j, P in zip(W[i+1], inf):
                for _ in range(abs(j)):
                    U = plus(U, P if j > 0 else minus(P))
            assert U == T
        raise AssertionError('constant through the obstructed layer')

    lifts = defaultdict(list)
    for P in points:
        lifts[lam(lam(P))].append(P)
    options = [lifts[plus(P, minus(inf[0]))] for P in branch]
    assert all(len(xs) == 9 for xs in options)
    sums = Counter(plus(plus(U, V), W0) for U, V, W0 in product(*options))
    histogram, witness = Counter(), {}
    for R, count in sums.items():
        t, tape = test_chain(R)
        histogram[t] += count
        if t not in witness:
            witness[t] = dict(sum_class=R, labels=tape)
    return dict(a=a, b=b, cardinality=len(points), triples=sum(histogram.values()),
                sum_classes=len(sums), first_separation=dict(histogram), witness=witness)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions are required")
    rows = [check_curve(a, b) for a, b in combinations(range(1, p), 2)]
    print(json.dumps(dict(weights=lattice_tests(), cubics=rows), sort_keys=True, indent=2))
