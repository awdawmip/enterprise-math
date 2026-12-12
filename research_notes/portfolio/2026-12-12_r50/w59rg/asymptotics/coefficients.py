"""Rational checks of auxiliary coefficient identities, never a native phase run."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial
import json


def rise(a, j):
    x = F(1)
    for i in range(j):
        x *= a+i
    return x


def choose(a, j):
    return rise(a-j+1, j)/factorial(j)


@lru_cache(None)
def mass(k):
    return F(2*4**(k-1), k*k*comb(2*k, k))


@lru_cache(None)
def beta(k):
    return F(factorial(k-1))/rise(F(3, 2), k)


def positive(H):
    # Leading pivot elimination. No tolerance is used.
    while H:
        a = H[0][0]
        assert a > 0
        H = [[x-row[0]*y/a for x, y in zip(row[1:], H[0][1:])]
             for row in H[1:]]


def basis(k, j):
    """Jacobi coefficients from the two binomial expansions in (3)."""
    D = rise(F(3, 2), j)/factorial(j)
    w = [choose(j+F(1, 2), j-r)*comb(k+j-1, r) for r in range(j+1)]
    x = [sum((-1)**i*comb(r, i)*w[r] for r in range(i, j+1))
         for i in range(j+1)][::-1]
    assert sum(x) == D
    assert x[-1] == choose(k+2*j-F(1, 2), j)
    for r in range(j):
        assert w[r+1]*(r+1)*(F(3, 2)+r) == w[r]*(j-r)*(k+j-1-r)
        # The descending coefficients used for F in the proof of (1).
        assert w[j-r-1]*(r+1)*(k+r) == w[j-r]*(j-r)*(j+F(1, 2)-r)
    return x


def quadratic(a, moment, shift=0):
    return sum(x*y*moment(shift+i+j)
               for i, x in enumerate(a) for j, y in enumerate(a))


def family(k, d):
    K = k+2*d
    S = F(0)
    prev = None
    for j in range(d+1):
        x = basis(k, j)
        for i in range(j):
            assert sum(v*beta(k+r+i) for r, v in enumerate(x)) == 0
        h = quadratic(x, beta, k)
        D = rise(F(3, 2), j)/factorial(j)
        assert h == (beta(k+2*j)*D*rise(k+j+F(1, 2), j)/rise(k+j, j))
        S += beta(K)*D*D/h
        assert S == rise(F(5, 2), j)/factorial(j)*beta(K)/beta(k+j)
        s = k+2*j-F(1, 2)
        b = (1+((k-1)**2-F(1, 4))/(s*(s+2)))/2
        assert quadratic(x, beta, k+1) == h*b
        if j:
            x0, h0 = prev
            a2 = j*(j+F(1, 2))*(k+j-1)*(k+j-F(1, 2))/(s*s*(s-1)*(s+1))
            assert a2 == (x0[-1]/x[-1])**2*h/h0
            assert h/h0 <= (j+F(1, 2))/j
        prev = x, h
    assert S == rise(F(5, 2), d)/factorial(d)*rise(k+d, d)/rise(k+d+F(3, 2), d)
    for n in range(k, K+1):
        assert mass(n) == (1+F(1, 2*n))*beta(n)
    # Exact positive definiteness of both differences in the one-degree sandwich.
    positive([[mass(k+i+j)-beta(k+i+j) for i in range(d+1)] for j in range(d+1)])
    positive([[beta(k+i+j)-mass(k+i+j+2) for i in range(d)] for j in range(d)])


def solve_last(H):
    n = len(H)
    rows = [v+[F(int(i == n-1))] for i, v in enumerate(H)]
    for i in range(n):
        pivot = rows[i][i]
        assert pivot > 0
        rows[i] = [x/pivot for x in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [y-rows[j][i]*x for x, y in zip(rows[i], rows[j])]
    return [v[-1] for v in rows]


def correction(d):
    """Two formal columns in s=1/k, independently from the gap moments."""
    h0, h1 = [], []
    for n in range(2*d+1):
        terms = [rise(F(1, 2), i)/factorial(i) for i in range(n+1)]
        lead = factorial(n)*sum(terms)
        next1 = -F(n*(n+1), 2)*lead - F(factorial(n), 2)*sum(
            i*v for i, v in enumerate(terms))
        assert lead == rise(F(3, 2), n)
        assert next1 == -F(n*(3*n+4), 6)*lead
        h0.append(lead)
        h1.append(next1)
    a = solve_last([[h0[i+j] for i in range(d+1)] for j in range(d+1)])
    assert 1/a[d] == factorial(d)*rise(F(3, 2), d)
    # Relative correction is affine in the formal parameter z/(1-z).
    c = 3*d + quadratic(a, h1.__getitem__)/a[d]
    slope = 2*a[d-1]/a[d]
    assert (c, slope) == (-3*d*d+F(7*d, 6), -2*d*d-d)
    return [d, str(c), str(slope)]


def run():
    tilts = (1, 2, 3, 4, 7, 16, 63, 128, 1024)
    d = 12
    for k in tilts:
        family(k, d)
    return dict(tilts=tilts, jacobi_degree_max=d, strict_gram_comparisons=2*len(tilts),
                correction_columns=['d', 'constant', 'coefficient_of_z_over_1_minus_z'],
                corrections=[correction(j) for j in range(1, d+1)])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use ordinary Python with assertions enabled.')
    print(json.dumps(run(), indent=2, sort_keys=True))
