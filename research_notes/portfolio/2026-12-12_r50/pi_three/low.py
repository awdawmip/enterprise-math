"""Bivariate finite certificate for the rank-seven three-adic transfer."""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pi_seven"))
from powers import rows


def red(x, mod):
    return x.numerator * pow(x.denominator, -1, mod) % mod


def logpart(x):
    # x is 1 modulo 3. In log(1+t) only the first eight terms
    # could survive at precision 3^5.
    assert red(x-1, 3) == 0
    return -sum((1-x)**i / Q(i) for i in range(1, 9))


def j_polynomials():
    # Primitive J(3y) and J(-1/2+3y) modulo 3^5 in ordinary powers.
    # P_ell is found by antidifferencing y^ell from the top.
    j0 = [Q(0)]*10
    j0[1] = logpart(4) / 2
    for ell in range(1, 9):
        rem = [Q(0)]*ell + [Q(1)]
        factor = (-1)**(ell+1) * Q(3**ell, ell) * (1+Q(1, 2**ell))
        for k in range(ell+1, 0, -1):
            coefficient = rem[k-1] / k
            j0[k] += factor*coefficient
            for a in range(k):
                rem[a] -= comb(k, a)*coefficient
        assert not any(rem)
    aux = j0.copy()
    for k in range(1, 9):
        aux[k] += (-1)**(k+1)*Q(3**k, k)
    jh = [sum(aux[k]*comb(k, i)*Q(-1, 2)**(k-i)
              for k in range(i, len(aux))) for i in range(len(aux))]
    assert all(red(a, 243) == 0 for a in j0[::2]+jh[::2])
    return j0, jh


def multiply(a, b):
    r = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            h = (i+k, j+l)
            r[h] = r.get(h, 0)+x*y
    return {k: x for k, x in r.items() if x}


def logarithm():
    j0, jh = j_polynomials()
    upper = [-1, -1, 1, 1, 1, 3, 3]
    lower = [0, 0, 1, 1, 1, 2, 2]
    r = {}
    for d, (a, b) in enumerate(zip(j0, jh)):
        for i in range(d+1):
            j = d-i
            if j == 0:
                z = 5*2**i*a-(4+2*3**i)*b
            else:
                z = comb(d, i)*(a*sum(t**i for t in lower)-b*sum(t**i for t in upper))
                if (i, j) == (0, 1):
                    z += 2*logpart(64)
            if red(z, 243):
                r[i, j] = red(z, 243)
    assert all(x % 3 == 0 for x in r.values())
    return r


def inverse():
    s = logarithm()
    c = {(0, 0): 1}
    t = c.copy()
    for i in range(1, 9):
        t = multiply(t, s)
        for k, x in t.items():
            c[k] = (c.get(k, 0) + red(Q(x, factorial(i)), 243)) % 243
    return {k: x for k, x in c.items() if x}


def weight():
    w = {}
    for d, a in enumerate([1, 14, 76, 168]):
        for i in range(d+1):
            w[i, d-i] = a*comb(d, i)
    w[2, 0] -= 16
    w[2, 1] -= 96
    w[3, 0] -= 96
    return w


def pivots(n):
    saved = []
    divs = []
    for row in rows(n):
        v = row
        d = 0
        while True:
            for j, u in saved:
                c = v[j] % 3
                if c:
                    v = [x-c*y for x, y in zip(v, u)]
            j = next((i for i, x in enumerate(v) if x % 3), None)
            if j is not None:
                break
            assert any(v)
            v = [x//3 for x in v]
            d += 1
        divs.append(d)
        c = pow(v[j], -1, 3)
        saved.append((j, [c*x for x in v]))
    idx = [j for j, u in saved]
    assert len(set(idx)) == n
    missing = sorted(set(range(36))-set(idx))
    assert missing == [26, 33, 34]
    return dict(n=n, columns=n*n, pivot_indices=idx, divisions=divs,
                missing_under_36=missing)


def table(r):
    return [[i, j, v % 243] for (i, j), v in sorted(r.items()) if v % 243]


def degree(r, k):
    return max(i+j for (i, j), v in r.items() if v % 3**k)


def certificate():
    a, b = j_polynomials()
    u = inverse()
    v = multiply(u, weight())
    j0 = [red(x, 243) for x in a]
    jh = [red(x, 243) for x in b]
    assert j0 == [0, 90, 0, 15, 0, 162, 0, 0, 0, 0]
    assert jh == [0, 237, 0, 105, 0, 162, 0, 0, 0, 0]
    assert degree(v, 5) == 3
    at_zero = 27 + sum(Q(comb(2*n, n)**7 * (168*n**3+76*n*n+14*n+1),
                         2**(20*n)) for n in range(3))
    assert red(at_zero, 3**10) == 3**9
    return dict(primitive_zero=j0, primitive_half=jh,
                log_inverse=table(logarithm()), inverse=table(u),
                inverse_times_weight=table(v), degree=degree(v, 5),
                value_at_zero=str(at_zero), algebra=pivots(63))


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
