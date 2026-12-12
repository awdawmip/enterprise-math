"""Exact finite diagnostics for the harmonic limits. Python 3.10+."""
from fractions import Fraction as Q
from math import comb, factorial
import json


def check_algebra():
    def C(n):
        return Q(comb(2*n, n)*comb(3*n, n), 27**n)

    def b(n, x):
        t = Q(1)
        for j in range(n):
            t *= Q((2*j+1+2*x)*(3*j+1)*(3*j+2),
                   36*(j+1)*(j+1+x)*(j+1+2*x))
        return t

    def w(n, x):
        return sum((1+6*x+6*j)*b(j, x) for j in range(n))

    for x in range(10):
        for n in range(15):
            g = Q(-4*n*(3*x+3*n+2), 2*x+n+1)
            assert w(n, x)-C(x+1)/C(x)*w(n, x+1) == b(n, x)*g

    def R(n, j):
        return Q(factorial(n-1)*factorial(n),
                 factorial(n-1-j)*factorial(n+j))

    def average(n, s, f):
        return sum(s**j * R(n, j)*f(j) for j in range(n))

    for s in (1, -1):
        for n in range(1, 25):
            direct = sum(C(j) * (1 if s == 1 else Q(1, 2*j+1)) for j in range(n))
            rhs = average(n, s, lambda j: (1 if s == 1 else 3) *
                          (Q(3, 3*j+1) + s*Q(3, 3*j+2)))
            assert direct == n*C(n)*rhs
            for k in range(8):
                v = average(n, s, lambda j: j**(k+1) + s*(j+1)**(k+1))
                u = average(n, s, lambda j: j**k - s*(j+1)**k)
                assert v == n*(int(k == 0)-u)
    return {"WZ_pairs": 150, "interpolation": 48, "summation_by_parts": 384}


def remove(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return x, v


def update(t, v, num, den, p, modulus):
    a, u = remove(num, p)
    b, w = remove(den, p)
    v += u-w
    assert v >= 0
    return t*a*pow(b, -1, modulus) % modulus, v


def check_prime(p, levels):
    assert p > 3 and all(p % j for j in range(2, p))
    sign = 1 if p % 3 == 1 else -1
    modulus = p**(4*levels+3)
    stop = p**levels
    endpoints = {k*p**a for a in range(levels+1) for k in (1, 2, 3)}
    unit_c = unit_b = 1
    v_c = v_b = A = B = W = 0
    sums = {}
    for j in range(3*stop+1):
        c = unit_c * pow(p, v_c, modulus) % modulus
        b = unit_b * pow(p, v_b, modulus) % modulus
        if j in endpoints:
            sums[j] = (A, B, W, c, b)
        if j == 3*stop:
            break
        if j < stop:
            # Each p-factor of 2j+1 is covered by the two upper parameters.
            u, w = remove(2*j+1, p)
            assert v_c >= w
            A = (A+c) % modulus
            B = (B+unit_c*pow(p, v_c-w, modulus)*pow(u, -1, modulus)) % modulus
        W = (W+(6*j+1)*b) % modulus
        top = (3*j+1)*(3*j+2)
        unit_c, v_c = update(unit_c, v_c, top, 9*(j+1)**2, p, modulus)
        unit_b, v_b = update(unit_b, v_b, (2*j+1)*top,
                             36*(j+1)**3, p, modulus)

    rows = []
    for d in range(1, levels+1):
        N = p**d
        target = sum(pow(x, -2, N) for x in range(1, N//3+1) if x % p)
        target = (sign**d)*target % N
        a, b, _, u, _ = sums[N]
        x, y, _, _, _ = sums[N//p]
        got = []
        for first, prev, factor in ((a, x, 3), (b, y, 6)):
            delta = first-sign*prev
            assert delta % (N*N) == 0
            residue = delta//(N*N)*pow(u, -1, N) % N
            assert (residue+factor*target) % N == 0
            got.append(residue)
        c_inf = -5*target*pow(6, -1, N) % N
        assert (3*got[0]+got[1]-18*c_inf) % N == 0
        for k in (1, 2, 3):
            w = sums[k*N][2]
            old = sums[k*N//p][2]
            coeff = sums[k*N][4]
            assert (w-sign*p*old-18*(N*k)**3*coeff*c_inf) % (N**4) == 0
        rows.append([d, target, *got, c_inf])
    return {"p": p, "largest_power": stop, "rows": rows}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    cases = [(5, 6), (7, 5), (11, 4), (13, 4), (17, 3), (19, 3),
             (23, 3), (29, 3), (31, 2), (41, 2), (97, 2), (239, 1), (373, 1)]
    print(json.dumps({"rational": check_algebra(),
                      "samples": [check_prime(p, d) for p, d in cases]}, indent=2))
