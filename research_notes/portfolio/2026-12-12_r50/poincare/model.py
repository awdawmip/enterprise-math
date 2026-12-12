"""Oriented local and global Q matrices, raw face potentials and Euler counting."""
from collections import defaultdict
from itertools import combinations
from math import gcd

V = tuple(range(4))
W = 5
E = tuple(combinations(V, 2))
F = tuple(tuple(j for j in V if j != i) for i in V)
D = tuple((i, j) for i in V for j in F[i])
OLD = ((V, 1),)
STAR = tuple(((W,)+F[i], (-1)**i) for i in V)
EXT = tuple((F[i]+(4,), (-1)**i) for i in V)
SINGLE = (1, 2, 4)


def edge(x, y):
    return (x, y) if x < y else (y, x)


def opposite(i, j):
    return tuple(k for k in V if k != i and k != j)


def unit(n, j):
    return tuple(int(i == j) for i in range(n))


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b))


def blocks(tets):
    keys = sorted({edge(i, j) for T, _ in tets for i, j in combinations(T, 2)})
    rows = {e: [0]*(3*len(tets)) for e in keys}
    for h, ((a, b, c, d), sign) in enumerate(tets):
        pairs = ((edge(a, b), edge(c, d)), (edge(a, c), edge(b, d)), (edge(a, d), edge(b, c)))
        for t in range(3):
            for s in (1, -1):
                for e in pairs[(t+s) % 3]:
                    rows[e][3*h+t] += s*sign
    return rows


def indices(masks):
    return tuple(3*i+j for i, mask in enumerate(masks) for j in range(3) if mask >> j & 1)


def compression(masks, r):
    """Columns of P, C_J, and the old-root correction for every possible new root."""
    components = {k: k for k in V+E}
    for i, j in D:
        if not (masks[i] >> F[i].index(j) & 1):
            u, v = components[edge(i, j)], components[j]
            for a in components:
                if components[a] == u:
                    components[a] = v
    for c in dict.fromkeys(components.values()):
        if c == components[r]:
            continue
        x = {k: int(y == c) for k, y in components.items()}
        P = tuple(x[edge(i, j)]-x[j] for i, j in D)
        C = tuple(x[0, j]+x[opposite(0, j)] for j in F[0])
        delta = {(i, j): -x[j]-x[opposite(i, j)] for i, j in D}
        yield P, C, delta


def reconstruct(q, r):
    z = {i: q[r, i]-q[i, r] if i != r else 0 for i in V}
    L = {(i, j): q[i, j]-z[j] for i, j in E}
    assert all(L[edge(i, j)]+z[j] == q[i, j] for i, j in D)
    return z, L


def pullback(z, L):
    C = tuple(L[0, j]+L[opposite(0, j)] for j in F[0])
    delta = {(i, j): z[j]-L[opposite(i, j)] for i, j in D}
    return C, delta


def arithmetic(matrix, value):
    """Integer diagonalisation by Euclid, carrying the Euler row under column moves."""
    A = list(map(list, matrix))
    row = list(value)
    m, n = len(A), len(row)
    assert all(len(v) == n for v in A)
    diag = []
    for h in range(min(m, n)):
        pos = next(((i, j) for i in range(h, m) for j in range(h, n) if A[i][j]), None)
        if pos is None:
            break
        i, j = pos
        A[h], A[i] = A[i], A[h]
        for x in A+[row]:
            x[h], x[j] = x[j], x[h]
        while True:
            if A[h][h] < 0:
                A[h] = [-y for y in A[h]]
            p = A[h][h]
            assert p > 0
            for i in range(h+1, m):
                if not A[i][h]:
                    continue
                q, z = divmod(A[i][h], p)
                A[i] = [y-q*x for x, y in zip(A[h], A[i])]
                if z:
                    A[i], A[h] = A[h], A[i]
                    break
            else:
                for j in range(h+1, n):
                    if not A[h][j]:
                        continue
                    q, z = divmod(A[h][j], p)
                    for x in A+[row]:
                        x[j] -= q*x[h]
                        if z:
                            x[j], x[h] = x[h], x[j]
                    if z:
                        break
                else:
                    diag.append(p)
                    break
    assert all(z == (diag[i] if j == i and i < len(diag) else 0)
               for i, a in enumerate(A) for j, z in enumerate(a))
    diag += [0]*(n-len(diag))
    g = gcd(*(y for y, d in zip(row, diag) if not d))
    kills = tuple(all(y % p == 0 or d % p != 0 for y, d in zip(row, diag)) for p in (3, 5))
    return n-diag.count(0), diag.count(0), g, kills


def integral_basis(rows):
    """Specific closed controls have unit pivots in these column orders."""
    A = list(map(list, rows))
    n = len(A[0])
    pivots = []
    for j in range(n):
        h = len(pivots)
        i = next((i for i in range(h, len(A)) if abs(A[i][j]) == 1), None)
        if i is None:
            assert all(v[j] == 0 for v in A[h:])
            continue
        pivots.append(j)
        A[i], A[h] = A[h], A[i]
        if A[h][j] < 0:
            A[h] = [-z for z in A[h]]
        for k in range(len(A)):
            b = A[k][j]
            if k != h and b:
                A[k] = [z-b*y for y, z in zip(A[h], A[k])]
    for j in sorted(set(range(n))-set(pivots)):
        z = list(unit(n, j))
        for i, p in enumerate(pivots):
            z[p] = -A[i][j]
        yield tuple(z)


class Closed:
    """Forest propagation on actual vertices, independent of the star compression."""

    def __init__(self, tets):
        self.tets = [T for T, sign in tets]
        self.B = blocks(tets)
        self.n = len(self.tets)
        self.faces = defaultdict(list)
        self.edges = {}
        self.gauges = defaultdict(list)
        self.q_index = {}
        self.adj = defaultdict(list)
        for i, T in enumerate(self.tets):
            for j in T:
                self.gauges[j].append(i)
                face = tuple(sorted(set(T)-{j}))
                self.faces[face].append((i, j))
            for a, b in combinations(T, 2):
                self.edges[edge(a, b)] = i
                v = b if a == T[0] else next(j for j in T[1:] if j not in (a, b))
                self.q_index[i, edge(a, b)] = 3*i+T.index(v)-1
        for face, pair in self.faces.items():
            (a, i), (b, j) = pair
            for x in face:
                left = self.q_index[a, edge(x, i)]
                right = self.q_index[b, edge(x, j)]
                self.adj[a, x].append((b, left, right))
                self.adj[b, x].append((a, right, left))

    def read(self, q, roots, checked=True):
        tri = {}
        for j, root in roots.items():
            tri[root, j] = 0
            todo = [root]
            while todo:
                i = todo.pop()
                for k, a, b in self.adj[i, j]:
                    val = tri[i, j]+q[a]-q[b]
                    if (k, j) not in tri:
                        tri[k, j] = val
                        todo.append(k)
                    elif checked:
                        assert tri[k, j] == val
        assert len(tri) == 4*self.n
        chi = sum(q)+sum(tri.values())
        for face, pair in self.faces.items():
            i, y = pair[0]
            chi -= sum(tri[i, j]+q[self.q_index[i, edge(j, y)]] for j in face)
        for (j, k), i in self.edges.items():
            chi += tri[i, j]+tri[i, k]+sum(q[3*i:3*i+3])-q[self.q_index[i, (j, k)]]
        return chi, tri

    def row(self, roots):
        return tuple(self.read(unit(3*self.n, j), roots, False)[0] for j in range(3*self.n))
