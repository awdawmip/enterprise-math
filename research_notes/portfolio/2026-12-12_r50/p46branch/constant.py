"""P46 sign normalization in Z[r]/(r^3-6*r^2+36)."""
from itertools import combinations, combinations_with_replacement, product
from math import prod
import json


class Cubic:
    def __init__(self, a=0, b=0, c=0):
        self.v = (a, b, c)

    def __bool__(self):
        return any(self.v)

    def __eq__(self, other):
        return self.v == (other.v if isinstance(other, Cubic) else (other, 0, 0))

    def __add__(self, other):
        d, e, f = other.v if isinstance(other, Cubic) else (other, 0, 0)
        a, b, c = self.v
        return Cubic(a+d, b+e, c+f)

    __radd__ = __add__

    def __neg__(self):
        a, b, c = self.v
        return Cubic(-a, -b, -c)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        d, e, f = other.v if isinstance(other, Cubic) else (other, 0, 0)
        a, b, c = self.v
        w = b*f+c*e+6*c*f
        return Cubic(a*d-36*w, a*e+b*d-36*c*f, a*f+b*e+c*d+6*w)

    __rmul__ = __mul__

    def __floordiv__(self, n):
        assert all(x % n == 0 for x in self.v)
        return Cubic(*(x//n for x in self.v))

    def mod7(self):
        a, b, c = self.v
        return (a % 7) + 7*(b % 7) + 49*(c % 7)


r = Cubic(0, 1)
B = 3*r-6
C = 3*r*r-12*r
D = r*r-12
G = [0]*5+[D, 2*r, 1]


def build():
    def pair(i, j):
        d, h = i % 2 + j % 2, i // 2 + j // 2
        if h == 0:
            return [(d+1, 1)]
        if h == 1:
            return [(d+5, 1)]
        return [(d, C), (d+1, B), (d+2, 1)]

    mon = list(combinations_with_replacement(range(4), 4))
    minors = {rows: [Cubic()]*35 for rows in combinations(range(8), 4)}
    for indices in product(range(4), repeat=4):
        k = mon.index(tuple(sorted(indices)))
        for picks in product(*(pair(i, j) for j, i in enumerate(indices))):
            rows = [t[0] for t in picks]
            if len(set(rows)) != 4:
                continue
            c = prod(x for _, x in picks)
            if sum(i > j for i, j in combinations(rows, 2)) % 2:
                c = -c
            e = minors[tuple(sorted(rows))]
            e[k] += c

    def matrix(v):
        out = []
        for j in combinations(range(1, 8), 4):
            rows = (0,)+j
            vec = [Cubic()]*35
            for k, i in enumerate(rows):
                if v[i]:
                    z = (-1)**k*v[i]
                    g = minors[rows[:k]+rows[k+1:]]
                    vec = [a+z*b for a, b in zip(vec, g)]
            out.append(vec)
        return out

    return matrix


def matrix_product(A, H):
    return [[Cubic()+sum(x*y for x, y in zip(a, b) if x and y)
             for b in zip(*H)] for a in A]


def solve(A, H):
    n = len(A)
    d = 1
    for j in range(n):
        pos = next(i for i in range(j, n) if A[i][j] == 1 or A[i][j] == -1)
        if pos != j:
            d = -d
            A[pos], A[j] = A[j], A[pos]
            H[pos], H[j] = H[j], H[pos]
        if A[j][j] == -1:
            d = -d
            A[j] = [-x for x in A[j]]
            H[j] = [-x for x in H[j]]
        for i in range(n):
            if i != j and A[i][j]:
                c = A[i][j]
                A[i] = [a-c*b for a, b in zip(A[i], A[j])]
                H[i] = [a-c*b for a, b in zip(H[i], H[j])]
    assert d == 1 and A == [[int(i == j) for j in range(n)] for i in range(n)]
    return H


def main():
    matrix = build()
    A, H = matrix([1]+[0]*7), matrix(G)
    N = solve(A.copy(), H.copy())
    assert matrix_product(A, N) == H
    W = N
    tr = [None]
    h = [Cubic(1)]
    for i in range(1, 17):
        tr.append(Cubic()+sum(W[j][j] for j in range(35)))
        h.append((-sum(h[i-j]*tr[j] for j in range(1, i+1)))//(2*i))
        W = matrix_product(W, N)
    assert not any(h[9:]) and not any(h[1::2])
    assert [x.mod7() for x in h[:9]] == [1, 0, 66, 0, 99, 0, 11, 0, 261]

    assert C*C*(B*B-4*C) == -3888
    # 46656 * ((2/(CD)+1/36)^2 - 12/144^2) = -(4r+15).
    u = C*D
    assert 46656*((288+4*u)*(288+4*u)-12*u*u) == -(4*r+15)*144**2*u*u
    v = 8*r*r-69*r+168
    assert h[8]*(4*r+15) == (46656*432)**2*v*v
    assert h[8]*(4*r+15) == 15552*46656*3*432**2*v*v
    return dict(field="r^3-6*r^2+36=0, basis 1,r,r^2",
                determinant_at_one=1, traces=[t.v for t in tr[1:]],
                F_at_one=[x.v for x in h[:9]], H_times_4r_plus_15_root=(46656*432*v).v)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(main(), ensure_ascii=False, sort_keys=True, indent=2))
