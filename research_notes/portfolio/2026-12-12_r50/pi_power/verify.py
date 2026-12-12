"""Exact finite algebra for the two rank-five proofs. Python 3.10+."""
from fractions import Fraction as Q
from math import gcd, lcm, comb
import json


def weight(kind, x, n):
    if kind == "A":
        return 120*n*n + (34 + 84*x)*n + 3 + 10*x
    return 20*n*n + (8 + 12*x)*n + 1 + 2*x


def kernel(kind, n):
    u = comb(2*n, n)
    if kind == "A":
        return Q(u**4 * comb(4*n, 2*n), 2**(16*n))
    return Q(u**5 * (-1)**n, 2**(12*n))


def wz(kind):
    # The cleared identity has degree <=5 in each variable.
    half = Q(1, 2)
    k = int(kind == "B")
    for x in range(6):
        for n in range(6):
            rho = (x + half)**2 * (x + half + k*n)
            t, ell = (2-k)*n - x - half, x+n+1
            u = n + x + half if k else 2*n - x + half
            left = -rho * weight(kind, x+1, n) - t*ell**2 * weight(kind, x, n)
            right = 4*(-1)**k * (n+half)**3 * u*t - (16 if k else 256)*n**3 * ell**2
            assert left == right


def terms(kind, r):
    x = Q(2*r+1, 2)
    b = [Q(1)]
    for n in range(r):
        v = ((n + Q(1, 2))/(n+1))**3 / (n+1+x)**2
        if kind == "A":
            v *= Q((2*n-r)*(2*n+1-r), 64)
        else:
            v *= Q(-(n-r)*(n+1+r), 4)
        b.append(b[-1] * v)
    assert sum(y * weight(kind, x, j) for j, y in enumerate(b)) == (
        (8 if kind == "A" else 2) * ((2*r+1)*Q(comb(2*r, r), 4**r))**2)
    m = lcm(*(y.denominator for y in b))
    a = [int(y*m) for y in b]
    g = gcd(*a)
    return [y // g for y in a]


def falling(n, size):
    u = [1]
    for j in range(size-1):
        u.append(u[-1] * (n-j))
    return u


def rows(kind, n):
    xy = [(i, d-i) for d in range(2*n-1) for i in range(d+1)
          if i < n and d-i < n]
    basis = [falling(q, n) for q in range(n)]
    a = []
    for r in range(n):
        b = terms(kind, r)
        y = [sum(v * basis[q][j] for q, v in enumerate(b)) for j in range(n)]
        a.append([basis[r][i]*y[j] for i, j in xy])
    return a


def det(a):
    a = [v[:] for v in a]
    n = len(a)
    sign = last = 1
    for k in range(n-1):
        if not a[k][k]:
            i = next((i for i in range(k+1, n) if a[i][k]), None)
            if i is None:
                return 0
            a[i], a[k] = a[k], a[i]
            sign = -sign
        for i in range(k+1, n):
            for j in range(k+1, n):
                t = a[k][k]*a[i][j] - a[i][k]*a[k][j]
                assert t % last == 0
                a[i][j] = t // last
        last = a[k][k]
    return sign * a[-1][-1]


def saturated(a, p):
    # All coordinates of each saved functional are exactly integral.
    saved, shifts = [], []
    for row in a:
        v = row[:]
        d = 0
        while True:
            for j, u in saved:
                c = v[j] % p
                if c:
                    v = [x-c*y for x, y in zip(v, u)]
            j = next((i for i, x in enumerate(v) if x % p), None)
            if j is not None:
                break
            assert any(v)
            v = [x // p for x in v]
            d += 1
        scale = pow(v[j], -1, p)
        saved.append((j, [scale*x for x in v]))
        shifts.append(d)
        if sum(j < 15 for j, _ in saved) == 15:
            return {"p": p, "n": len(saved), "pivots": [j for j, _ in saved],
                    "divisions": shifts}
    raise ArithmeticError("missing low-degree pivot")


def report(kind):
    wz(kind)
    a = rows(kind, 30)
    minors = [det([u[:15] for u in a[r:r+15]]) for r in range(16)]
    g = gcd(*minors)
    assert g
    small = {}
    for p in (2, 3, 5, 7, 11):
        while g % p == 0:
            small[p] = small.get(p, 0) + 1
            g //= p
    assert g == 1, g
    small_certs = [saturated(a, p) for p in (5, 7, 11)]
    first = []
    for p in (3, 5, 7, 11, 13, 17, 19):
        w = sum(kernel(kind, j) * weight(kind, 0, j) for j in range(p))
        v = w - p**2 * weight(kind, 0, 0)
        assert v and v.denominator % p
        depth = 0
        while v.numerator % p == 0:
            depth += 1
            v /= p
        if p >= 5 or kind == "A":
            assert depth >= 5
        else:
            assert depth == 4
        first.append([p, depth, v.numerator * pow(v.denominator, -1, p) % p])
    return {"kind": kind, "cleared_wz_grid": 36, "minors": minors,
            "gcd_factorization": small, "dual_bases": small_certs,
            "diagnostic_p_depth_unit": first}


if __name__ == "__main__":
    print(json.dumps({"rank5": [report(k) for k in "AB"]}, indent=2))
