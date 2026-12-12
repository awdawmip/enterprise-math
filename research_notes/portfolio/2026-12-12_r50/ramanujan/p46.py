"""Exact F_(7^6) arithmetic for the P46 theta and Frobenius calculations.
Field order of coefficients: 1, r, r^2, a, ar, ar^2.
"""
from collections import Counter
from itertools import combinations
from functools import lru_cache
import json

P = 7
N = P**6
ZERO = (0, 0, 0)
ONE = (1, 0, 0)


def triadd(u, v, c=1):
    return tuple((x+c*y) % P for x, y in zip(u, v))


def trimul(u, v):
    h = [0]*5
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            h[i+j] += x*y
    for k in (4, 3):  # r^3 = -r^2-1
        h[k-1] -= h[k]
        h[k-3] -= h[k]
    return tuple(t % P for t in h[:3])


class K:
    def __init__(self, low=ZERO, high=ZERO):
        self.low, self.high = low, high

    def code(self):
        return self.low+self.high

    def __hash__(self):
        return hash(self.code())

    def __bool__(self):
        return self.low != ZERO or self.high != ZERO

    def __eq__(self, b):
        b = elt(b)
        return self.low == b.low and self.high == b.high

    def __neg__(self):
        return K(triadd(ZERO, self.low, -1), triadd(ZERO, self.high, -1))

    def __add__(self, b):
        b = elt(b)
        return K(triadd(self.low, b.low), triadd(self.high, b.high))

    __radd__ = __add__

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return (-self) + b

    def __mul__(self, b):
        b = elt(b)
        return K(triadd(trimul(self.low, b.low), trimul(self.high, b.high), 5),
                 triadd(trimul(self.low, b.high), trimul(self.high, b.low)))

    __rmul__ = __mul__

    def __pow__(self, n):
        if n < 0:
            assert self
            n %= N-1
        b, v = elt(1), self
        while n:
            if n & 1:
                b *= v
            v *= v
            n //= 2
        return b

    def __truediv__(self, b):
        return self * (elt(b)**(-1))

    def __rtruediv__(self, b):
        return elt(b) / self


def elt(a):
    return a if isinstance(a, K) else K((a % P, 0, 0))


R = K((0, 1, 0))
A = K(ZERO, ONE)
O = None


def f(x):
    return x**3-6*x**2+36


def fp(x):
    return 3*x*x-12*x


def neg(Q):
    return O if Q is O else (Q[0], -Q[1])


def F(Q, e=1):
    return O if Q is O else (Q[0]**(7**e), Q[1]**(7**e))


@lru_cache(None)
def add(Q, T):
    if Q is O:
        return T
    if T is O:
        return Q
    x, y = Q
    u, v = T
    if x == u:
        if y == -v:
            return O
        m = fp(x)/(2*y)
    else:
        m = (y-v)/(x-u)
    t = m*m + 6-x-u
    w = m*(x-t)-y
    assert w*w == f(t)
    return t, w


def scale(Q, n):
    X = O
    while n:
        if n & 1:
            X = add(Q, X)
        Q = add(Q, Q)
        n //= 2
    return X


def total(points):
    X = O
    for T in points:
        X = add(X, T)
    return X


def branch():
    assert all(f(t) % 7 for t in range(7))
    assert all((t*t-5) % 7 for t in range(7))
    assert f(R) == 0 and A*A == 5
    T = (R, elt(0))
    U = (A, 1-A)
    V = F(U)
    B = [O, T, F(T), F(T, 2), U, neg(U), V, neg(V)]
    assert len(set(B)) == 8 and total(B) is O
    for Q in B[1:]:
        assert Q[1]**2 == f(Q[0])
    for Q in B[4:]:
        assert F(Q, 2) == Q and scale(Q, 55) is O
        assert add(Q, Q)[0] == Q[0]-3
    assert 1 + sum((y*y-f(x)) % 7 == 0 for x in range(P) for y in range(P)) == 11
    return B


def mat_inverse(H):
    H = [[elt(t) for t in row] + [elt(i == j) for j in range(4)]
         for i, row in enumerate(H)]
    for i in range(4):
        r = next(k for k in range(i, 4) if H[k][i])
        H[i], H[r] = H[r], H[i]
        a = H[i][i]**(-1)
        H[i] = [x*a for x in H[i]]
        for k in range(4):
            if i != k:
                t = H[k][i]
                H[k] = [x-t*y for x, y in zip(H[k], H[i])]
    return [row[4:] for row in H]


def mat_rank(M):
    V = [[elt(x) for x in row] for row in M]
    rank = 0
    for col in range(len(V[0])):
        r = next((j for j in range(rank, len(V)) if V[j][col]), None)
        if r is None:
            continue
        V[rank], V[r] = V[r], V[rank]
        a = V[rank][col]**(-1)
        V[rank] = [x*a for x in V[rank]]
        for k in range(rank+1, len(V)):
            t = V[k][col]
            V[k] = [x-t*y for x, y in zip(V[k], V[rank])]
        rank += 1
    return rank


def residue_data(Q):
    if Q is O:
        return [0, 0, 0, 1], elt(-2)
    x, y = Q
    if y:
        c = 1/(2*x*f(x))
    else:
        c = 2/(fp(x)*(x*x-12))
    return [1, x, y, x*x], c


def mat_sum(M, T, c=1):
    return [[elt(x)+c*y for x, y in zip(row, v)] for row, v in zip(M, T)]


def mat_pack(M):
    return [elt(M[i][j]).code() for i in range(4) for j in range(i, 4)]


def evaluate(M, v):
    return sum(M[i][j]*v[i]*v[j] for i in range(4) for j in range(4))


def inverse_cone(data, subset):
    return [[sum(data[t][0][i]*data[t][0][j]*data[t][1] for t in subset)
             for j in range(4)] for i in range(4)]


def quadrics(B, j):
    T = B[j]
    fourths = [s for s in combinations(range(8), 4) if 0 in s
               and total(B[i] for i in s) == T]
    assert fourths == [(0, j, 4, 5), (0, j, 6, 7)]
    data = [residue_data(Q) for Q in B]
    assert mat_rank(inverse_cone(data, range(8))) == 0
    cones = []
    r = T[0]
    h = A*(fp(r)/5)**86
    assert h*h == fp(r) and h**343 == -h
    # Matrices of 2Q_1, 2Q_2 for the elliptic normal quartic.
    M = [[0, 0, 0, 1], [0, -2, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]]
    N2 = [[-72, 0, 0, 6], [0, 0, 0, -1], [0, 0, 2, 0], [6, -1, 0, 0]]
    for b in (r+h, r-h):
        assert fp(b)**2 == 4*f(b)*(r-6+2*b)
        H = mat_sum(N2, M, b-6)
        assert mat_rank(H) == 4
        assert all(evaluate(H, v) == 0 for v, _ in data)
        cones.append(H)
    for s in fourths:
        H = mat_inverse(inverse_cone(data, s))
        assert mat_rank(H) == 4
        assert all(H[2][i] == 0 for i in (0, 1, 3))
        for i, (v, c) in enumerate(data):
            assert evaluate(H, v)*c == (1 if i in s else -1)
        cones.append(H)
    assert mat_rank([sum(H, []) for H in cones]) == 4
    assert all(cones[jj][p][q]**343 == cones[jj ^ 1][p][q]
               for jj in (0, 2) for p in range(4) for q in range(4))
    return dict(delta_index=j, partitions_through_O=fourths,
                hessians_01_prym_23_ramification=list(map(mat_pack, cones)),
                each_rank=4, span_rank=4)


def abelian_orbits(B, j):
    T = B[j]
    tor = B[:4]
    even_sets = [s for n in (0, 2, 4) for s in combinations(range(8), n)
                 if n != 4 or 0 in s]
    assert len(even_sets) == 64
    # An unordered pair of representatives modulo pullback translations by T.
    action = {}
    fixed = {}
    for name, op, power in [('sigma', neg, -1), ('tau', lambda x: F(x, 3), 0),
                            ('sigma_tau', lambda x: neg(F(x, 3)), 1),
                            ('tau_squared', lambda x: F(x, 6), 2)]:
        perm = tuple(B.index(op(Q)) for Q in B)
        fixed[name] = set()
        flips = {}
        values = Counter()
        for s in even_sets:
            if set(perm[i] for i in s) != set(s):
                continue
            q2 = add(T, total(B[i] for i in s if i < 4))
            qodd = neg(total(B[i] for i in s if i >= 4))
            assert op(qodd) == qodd and scale(qodd, 55) is O
            assert add(scale(qodd, 28), scale(qodd, 28)) == qodd
            move = {-1: q2, 0: F(q2), 1: add(q2, F(q2)), 2: O}[power]
            flips[s] = int(move not in (O, T))
            if not flips[s]:
                fixed[name].add(s)
                values['odd_I' if len(s) == 2 else 'even_I'] += 2
        identical = len(set(flips.values())) == 1
        count = len(flips) if identical else 0
        action[name] = dict(branch_permutation=perm, fixed_pairs=len(flips),
                            swapped_pairs=sum(flips.values()),
                            fixed_even=values['even_I']+count,
                            fixed_odd=values['odd_I']+count,
                            fixed_II_per_parity=count)
        if name == 'tau_squared':
            assert values['odd_I'] == 56 and values['even_I'] == 72 and count == 64
        else:
            assert values['odd_I'] == values['even_I'] == 8 and count == 0
    common = fixed['tau'] & fixed['sigma']
    assert len(common) == 2 and all(len(s) == 2 for s in common)
    result = {}
    for parity, n, common_count in [('even', 136, 0), ('odd', 120, 2*len(common))]:
        count2 = {g: (v['fixed_'+parity]-common_count)//2
                  for g, v in action.items() if g != 'tau_squared'}
        count4, rest = divmod(n-common_count-2*sum(count2.values()), 4)
        assert not rest
        result[parity] = dict(length_one=common_count, length_two_by_stabilizer=count2,
                              length_four=count4)
    return dict(action=action, orbits=result)


def run():
    B = branch()
    return dict(field_basis=['1', 'r', 'r^2', 'a', 'ar', 'ar^2'],
                branches=[None if Q is O else [x.code() for x in Q] for Q in B],
                two_torsion=[dict(**quadrics(B, j), **abelian_orbits(B, j))
                             for j in range(1, 4)])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    print(json.dumps(run(), indent=2, sort_keys=True))
