"""Exact P46 Gauss discriminant on two lines, using 35 by 35 determinants."""
from itertools import combinations, combinations_with_replacement, product
import json


# The encoding is the one used in ../ramanujan/gauss.py.
Q = 343
R = 7


def field():
    def code(a, b, c):
        return a % 7 + 7*(b % 7) + 49*(c % 7)

    vectors = [(n % 7, (n // 7) % 7, n // 49) for n in range(Q)]
    assert all((x**3+x*x+1) % 7 for x in range(7))
    add, mul = [], []
    for a, b, c in vectors:
        add.append([code(a+x, b+y, c+z) for x, y, z in vectors])
        row = []
        for x, y, z in vectors:
            hi, top = b*z+c*y, c*z
            row.append(code(a*x-hi+top, b*x+a*y-top, a*z+b*y+c*x-hi+top))
        mul.append(row)
    neg = [row.index(0) for row in add]
    inv = [None]+[row.index(1) for row in mul[1:]]
    return add, mul, neg, inv


ADD, MUL, NEG, INV = field()
B = ADD[MUL[3][R]][NEG[6]]
C = ADD[MUL[3][MUL[R][R]]][NEG[MUL[12 % 7][R]]]
G = [0]*5 + [ADD[MUL[R][R]][NEG[12 % 7]], MUL[2][R], 1]


def power(a, n):
    assert n >= 0
    v = 1
    while n:
        if n & 1:
            v = MUL[v][a]
        n //= 2
        a = MUL[a][a]
    return v


def matrix_family():
    # X*(1,X,Y,XY)_i*(1,X,Y,XY)_j in the basis (1,X,...,X^4,y,Xy,X^2 y).
    def pair(i, j):
        d = i % 2 + j % 2
        h = i // 2 + j // 2
        if h == 0:
            return [(d+1, 1)]
        if h == 1:
            return [(d+5, 1)]
        return [(d, C), (d+1, B), (d+2, 1)]

    mon = list(combinations_with_replacement(range(4), 4))
    minors = {rows: [0]*35 for rows in combinations(range(8), 4)}
    # Laplace by columns. The j-th column is multiplication by the j-th basis vector.
    for indices in product(range(4), repeat=4):
        k = mon.index(tuple(sorted(indices)))
        for picks in product(*(pair(i, j) for j, i in enumerate(indices))):
            rows = [t[0] for t in picks]
            if len(set(rows)) != 4:
                continue
            c = 1
            for _, x in picks:
                c = MUL[c][x]
            if sum(i > j for i, j in combinations(rows, 2)) % 2:
                c = NEG[c]
            e = minors[tuple(sorted(rows))]
            e[k] = ADD[e[k]][c]

    def matrix(v):
        out = []
        for j in combinations(range(1, 8), 4):
            rows = (0,)+j
            vec = [0]*35
            for k, i in enumerate(rows):
                if v[i]:
                    z = MUL[NEG[v[i]] if k % 2 else v[i]]
                    g = minors[rows[:k]+rows[k+1:]]
                    vec = [ADD[a][z[b]] for a, b in zip(vec, g)]
            out.append(vec)
        assert len(out) == len(mon) == 35
        return out

    return matrix


def matrix_add(A, t, D):
    row = MUL[t]
    return [[ADD[a][row[b]] for a, b in zip(u, v)] for u, v in zip(A, D)]


def determinant(A):
    d = 1
    for i in range(len(A)):
        k = next((k for k in range(i, len(A)) if A[k][i]), None)
        if k is None:
            return 0
        if i != k:
            d = NEG[d]
            A[k], A[i] = A[i], A[k]
        d = MUL[d][A[i][i]]
        z = INV[A[i][i]]
        row = [MUL[z][x] for x in A[i][i+1:]]
        for j in range(i+1, len(A)):
            if A[j][i]:
                scaled = MUL[NEG[A[j][i]]]
                A[j][i+1:] = [ADD[a][scaled[b]] for a, b in zip(A[j][i+1:], row)]
    return d


def trim(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def lin(f, c, g):
    h = f+[0]*max(0, len(g)-len(f))
    for i, x in enumerate(g):
        h[i] = ADD[h[i]][MUL[c][x]]
    return trim(h)


def scale(f, c):
    return trim([MUL[c][x] for x in f])


def mul(f, g):
    h = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g):
                h[i+j] = ADD[h[i+j]][MUL[x][y]]
    return trim(h)


def divmod_poly(f, g):
    assert g
    q = [0]*max(0, len(f)-len(g)+1)
    r = list(f)
    while len(r) >= len(g):
        k = len(r)-len(g)
        c = q[k] = MUL[r[-1]][INV[g[-1]]]
        for j, x in enumerate(g):
            r[j+k] = ADD[r[j+k]][MUL[NEG[c]][x]]
        trim(r)
    return q, r


def divide(f, g):
    q, r = divmod_poly(f, g)
    assert not r
    return q


def monic(f):
    return scale(f, INV[f[-1]])


def gcd(f, g):
    while g:
        f, g = g, divmod_poly(f, g)[1]
    return monic(f)


def derivative(f):
    return trim([MUL[i % 7][x] for i, x in enumerate(f)][1:])


def value(f, t):
    d = 0
    for x in reversed(f):
        d = ADD[MUL[d][t]][x]
    return d


def interpolate(samples):
    f, g = [], [1]
    for x, b in samples:
        c = value(g, x)
        assert c
        f = lin(f, MUL[ADD[b][NEG[value(f, x)]]][INV[c]], g)
        g = mul(g, [NEG[x], 1])
    return f


def sqrt_poly(f):
    assert f and len(f) % 2
    d = len(f)//2
    a = next(x for x in range(1, Q) if MUL[x][x] == f[-1])
    g = [0]*d+[a]
    factor = INV[MUL[2][a]]
    for j in reversed(range(d)):
        g[j] = MUL[factor][ADD[f[d+j]][NEG[mul(g, g)[d+j]]]]
    assert mul(g, g) == f
    return g


def product_section(a, b):
    # (p + q*y)*(p' + q'*y).
    p = lin(mul(a[:3], b[:3]), MUL[a[3]][b[3]], [0, C, B, 1])
    u = lin(scale(a[:3], b[3]), a[3], b[:3])
    return p+[0]*(5-len(p))+u+[0]*(3-len(u))


def reconstruct(a, b, matrix, d0):
    D = matrix(G)
    A = matrix(product_section(a, a))
    H = matrix(product_section(a, b))
    Z = matrix(product_section(b, b))
    values = []
    for t in range(Q):
        p0 = ADD[a[0]][MUL[t][b[0]]]
        if not p0:
            continue
        base = matrix_add(matrix_add(A, MUL[2][t], H), MUL[t][t], Z)
        factor = INV[MUL[d0][power(p0, 30)]]
        row = interpolate([(u, MUL[factor][determinant(matrix_add(base, NEG[u], D))])
                           for u in range(17)])
        values.append((t, row+[0]*(17-len(row))))
        if len(values) == 41:
            break
    assert len(values) == 41
    terms = [interpolate([(t, row[j]) for t, row in values]) for j in range(17)]
    assert all(len(f) <= 41-2*j for j, f in enumerate(terms))
    # Fix one of the two signs, then divide in F_343[t].
    F = [sqrt_poly(terms[0])]
    for i in range(1, 9):
        f = terms[i]
        for j in range(1, i):
            f = lin(f, 6, mul(F[j], F[i-j]))
        F.append(divide(f, scale(F[0], 2)))
    assert all(len(f) <= 21-2*j for j, f in enumerate(F))
    for i, term in enumerate(terms):
        f = []
        for j in range(max(0, i-8), min(i, 8)+1):
            f = lin(f, 1, mul(F[j], F[i-j]))
        assert f == term
    return F


def resultant(f, g):
    u = 1
    while g:
        n, m = len(f)-1, len(g)-1
        if m == 0:
            return MUL[u][power(g[0], n)]
        r = divmod_poly(f, g)[1]
        if n*m % 2:
            u = NEG[u]
        u = MUL[u][power(g[-1], n-len(r)+1)]
        f, g = g, r
    return 0


def disc(F):
    samples = []
    for t in range(Q):
        f = [value(c, t) for c in F]
        if f[8]:
            d = MUL[resultant(f, derivative(f))][INV[f[8]]]
            samples.append((t, d))
        if len(samples) == 169:
            break
    assert len(samples) == 169
    d = interpolate(samples)
    assert len(d) == 169
    return d


def degrees(f):
    assert gcd(f, derivative(f)) == [1]
    factors = []
    v = [0, 1]
    g = list(f)
    for i in range(1, len(f)):
        n = Q
        u = [1]
        while n:
            if n & 1:
                u = divmod_poly(mul(u, v), g)[1]
            n //= 2
            v = divmod_poly(mul(v, v), g)[1]
        v = u
        h = gcd(g, lin(v, 6, [0, 1]))
        assert (len(h)-1) % i == 0
        factors += [i]*((len(h)-1)//i)
        g = divide(g, h)
        if len(g) == 1:
            break
        v = divmod_poly(v, g)[1]
    assert sum(factors) == len(f)-1
    return factors


def quartic(a, b):
    parts = [trim([x, y]) for x, y in zip(a, b)]
    p, z, w, q = parts
    u, v = lin(p, C, w), lin(p, NEG[C], w)
    left = mul(mul(v, v), lin(mul(u, u), NEG[C], mul(z, z)))
    right = mul(mul(q, q), mul(u, lin(scale(u, B), NEG[MUL[2][C]], z)))
    return lin(left, C, right)


def data(a, b, matrix, d0, expected):
    assert any(MUL[a[i]][b[j]] != MUL[a[j]][b[i]]
               for i, j in combinations(range(4), 2))
    F = reconstruct(a, b, matrix, d0)
    d = disc(F)
    # Successive squarefree layers. Recomposition below also checks no missing p-th powers.
    f = monic(d)
    layers = []
    for _ in range(4):
        g = gcd(f, derivative(f))
        layers.append(divide(f, g))
        f = g
    assert f == [1] and layers[2] == layers[3]
    w = layers[3]
    assert w == monic(quartic(a, b))
    e = divide(layers[1], w)
    h = divide(layers[0], layers[1])
    assert [len(t)-1 for t in (h, e, w)] == [44, 54, 4]
    assert gcd(layers[0], derivative(layers[0])) == [1]
    ww = mul(w, w)
    assert scale(mul(h, mul(mul(e, e), mul(ww, ww))), d[-1]) == d
    assert [degrees(t) for t in (h, e, w)] == expected
    f0 = divide(F[0], mul(ww, ww))
    assert divide(F[1], ww)
    assert len(f0) == len(F[-1]) == 5
    aux = mul(f0, F[-1])
    assert gcd(aux, derivative(aux)) == gcd(aux, layers[0]) == [1]
    signs = []
    for t in range(Q):
        if value(d, t) and value(F[-1], t):
            f = [value(c, t) for c in F]
            cycle = degrees(f)
            sign = power(value(d, t), 171)
            assert sign == (6 if len(cycle) % 2 else 1)
            signs.append(dict(t=t, degrees=cycle, sign=sign if sign == 1 else -1))
            if {z["sign"] for z in signs} == {1, -1}:
                break
    assert {z["sign"] for z in signs} == {1, -1}
    return dict(a=a, b=b, F=F, discriminant_leading=d[-1],
                simple=h, double=e, quadruple=w, degrees=expected,
                F0_over_W4=f0, F0_over_W4_degrees=degrees(f0),
                F8_degrees=degrees(F[-1]), signs=signs)


def main():
    matrix = matrix_family()
    d0 = determinant(matrix([1]+[0]*7))
    assert d0 == 1
    A, D = matrix([1]+[0]*7), matrix(G)
    square = interpolate([(t, determinant(matrix_add(A, NEG[t], D))) for t in range(17)])
    at_one = sqrt_poly(square)
    if at_one[0] != 1:
        at_one = scale(at_one, 6)
    assert at_one == [1, 0, 66, 0, 99, 0, 11, 0, 261]
    d1 = MUL[resultant(at_one, derivative(at_one))][INV[at_one[-1]]]
    assert d1 == 150 and power(d1, 171) == 6
    assert power(ADD[MUL[4][R]][15 % 7], 171) == 6
    lines = [
        data([165, 77, 202, 333], [24, 37, 274, 48], matrix, d0,
             [[3, 3, 7, 13, 18], [54], [1, 1, 2]]),
        data([242, 137, 336, 270], [341, 179, 73, 195], matrix, d0,
             [[1, 43], [1, 1, 11, 18, 23], [1, 1, 2]])
    ]
    return dict(field="a+7b+49c encodes a+b*r+c*r^2 with r^3+r^2+1=0",
                determinant_at_one=d0, F_at_one=at_one, disc_at_one=d1, lines=lines)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(main(), ensure_ascii=False, sort_keys=True, indent=2))
