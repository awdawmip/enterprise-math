"""Singular base z=1. Projections use the falling-factorial basis."""
from math import comb, factorial

from flint import fmpz_mat


def val(n, p):
    v = 0
    while n and n % p == 0:
        n //= p
        v += 1
    return v if n else None


def values(p, d, modulus):
    # c_n = C(2n,n)^8 C(4n,2n) / 2^(20n).  Keep all units throughout.
    a, units, valuations = 1, [1], [0]
    v = 0
    for i in range(p*d-1):
        u = (2*i+1)**7*(4*i+1)*(4*i+3)
        w = (i+1)**9*2048
        while u % p == 0:
            u //= p
            v += 1
        while w % p == 0:
            w //= p
            v -= 1
        a = a*u*pow(w, -1, modulus) % modulus
        units.append(a)
        valuations.append(v)
    rows = []
    for s in range(d):
        inv = pow(units[s], -1, modulus)
        ratios = []
        for i in range(p):
            n = p*s+i
            e = valuations[n]-valuations[s]
            assert e >= 0
            ratios.append(units[n]*inv*p**e % modulus)
        # T(H_k)(s), H_k(Y)=Y(Y-1)...(Y-k+1).
        z = [1]*p
        row = []
        for k in range(8):
            row.append(sum(x*y for x, y in zip(z, ratios)) % modulus)
            z = [x*(p*s+i-k) for i, x in enumerate(z)]
        rows.append(row)
    return rows


def times_linear(poly, a, b):
    # (a Y+b)H_k(Y) = a H_(k+1)(Y) + (ak+b) H_k(Y).
    out = {}
    for k, c in poly.items():
        out[k] = out.get(k, 0)+(a*k+b)*c
        out[k+1] = out.get(k+1, 0)+a*c
    return out


def difference(j):
    # 2048[(Y+1/2)^7(Y+1/4)(Y+3/4) H_j(Y+1) - Y^9 H_j(Y)].
    a = {j: 1}
    if j:
        a[j-1] = j
    for d, b in [(2, 1)]*7+[(4, 1), (4, 3)]:
        a = times_linear(a, d, b)
    b = {j: 2048}
    for _ in range(9):
        b = times_linear(b, 1, 0)
    for k, c in b.items():
        a[k] -= c
    assert a.pop(j+9) == 0 and a[j+8] == 1024*(2*j+9)
    return a


def projections(p, d, modulus, beta):
    # Row n is p^beta[n] times the projected H_n.
    rows = [[int(i == j) for i in range(8)] for j in range(8)]
    for n in range(8, d):
        a = difference(n-8)
        c = a.pop(n)
        h = beta[n]-beta[n-1]
        k = -pow(c//p**h, -1, modulus)
        terms = [(w*p**(beta[n-1]-beta[i]) % modulus, rows[i])
                 for i, w in a.items()]
        rows.append([k*sum(w*u[j] for w, u in terms) % modulus for j in range(8)])
    return rows


def singular(p):
    d = 400 if p == 3 else 160
    e = 36
    beta = [0]*8
    for n in range(8, d):
        beta.append(beta[-1]+val(2*n-7, p))
    assert all(5*b <= 3*i if p == 3 else 2*b <= i for i, b in enumerate(beta))
    m = p**(e+beta[-1])
    modulus = m*p**val(factorial(d-1), p)
    rows = values(p, d, modulus)
    proj = projections(p, d, m, beta)
    matrix = [[0]*8 for _ in range(8)]
    fac = 1
    for n in range(d):
        if n:
            fac *= n
        w = p**val(fac, p)
        z = pow(fac//w, -1, m)
        co = [comb(n, j)*(-1)**(n-j) for j in range(n+1)]
        r = [sum(c*v[k] for c, v in zip(co, rows)) % modulus for k in range(8)]
        assert all(x % w == 0 for x in r)
        r = [z*(x//w) % m for x in r]
        h = p**beta[n]
        assert all(x % h == 0 for x in r)
        for k in range(8):
            for j in range(8):
                matrix[j][k] = (matrix[j][k]+(r[k]//h)*proj[n][j]) % (p**e)
    char = [int(c) % (p**e) for c in reversed(fmpz_mat(matrix).charpoly().coeffs())]
    vals = [min(val(c, p), e) if c else e for c in char]
    assert vals[-1] == 32
    assert all(32-v <= 8*(8-i) for i, v in enumerate(vals))
    return dict(p=p, d=d, e=e, beta_max=beta[-1], matrix=matrix,
                char=char, v=vals)
