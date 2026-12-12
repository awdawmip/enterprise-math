"""AP endpoint and first local Newton edge, checked from the original Laplacian."""
import json
from fractions import Fraction
from math import comb, factorial, lcm, prod


def exact_div(a, b):
    quotient, remainder = divmod(a, b)
    assert remainder == 0
    return quotient


def split(x, p):
    assert x
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v, x


def vp(x, p):
    return split(x, p)[0]


def predicted(p, a):
    m = p**a
    n, z = m-1, 2*m-1
    w = [(-1)**i * comb(n, i) for i in range(m)]
    C, B = factorial(n) * m**(2*n), comb(2*n, n)
    U = Fraction(C**z * prod(w) * prod(w[:-1]) * w[-1]**m *
                 (factorial(n)*B*m**n)**n,
                 factorial(n)**z * m**(m*m) * factorial(m*m))
    e = n*vp(factorial(n), p) + (4*m*m-7*m+2)*a - vp(factorial(m*m), p)
    assert e == a*(4*n*n-1) - exact_div(2*n, p-1)
    assert vp(U.numerator, p)-vp(U.denominator, p) == e
    return e, U


def initial_form(p, a):
    base = {p**j-1: 1 if j < a else p-1 for j in range(a+1)}
    result = {0: 1}
    for _ in range((p-1)*p**(a-1)):
        out = {}
        for i, u in result.items():
            for j, v in base.items():
                out[i+j] = (out.get(i+j, 0) + u*v) % p
        result = {i: c for i, c in out.items() if c}
    return result


def bareiss(A):
    sign = prev = 1
    z = len(A)
    for k in range(z-1):
        if not A[k][k]:
            r = next((i for i in range(k+1, z) if A[i][k]), None)
            if r is None:
                return 0
            A[k], A[r] = A[r], A[k]
            sign = -sign
        pivot = A[k][k]
        for i in range(k+1, z):
            b = A[i][k]
            for j in range(k+1, z):
                A[i][j] = exact_div(pivot*A[i][j] - b*A[k][j], prev)
        prev = pivot
    return sign*A[-1][-1]


def interpolate(values):
    """Newton forward interpolation at 0,1,... in integer monomial basis."""
    falling = []
    for r in range(len(values)):
        falling.append(exact_div(values[0], factorial(r)))
        values = [b-a for a, b in zip(values, values[1:])]
    coeff = []
    for i in reversed(range(len(falling))):
        coeff = [falling[i]] + coeff
        for j in range(len(coeff)-1):
            coeff[j] -= i*coeff[j+1]
    return coeff


def polynomial(p, a):
    """Use only the original binomial layer sum. Delete the last right vertex."""
    m = p**a
    n, z = m-1, 2*m-1
    w = [(-1)**i * comb(n, i) for i in range(m)]
    D = [1]*z
    for i in range(m):
        for j in range(m):
            for h in range(m):
                d = 1+i+m*j+m*m*h
                D[i] = lcm(D[i], d)
                if j < n:
                    D[m+j] = lcm(D[m+j], d)

    def sample(t):
        A = [[0]*z for _ in range(z)]
        for i in range(m):
            for j in range(m):
                L = sum(w[h]*t**h * exact_div(D[i], 1+i+m*j+m*m*h)
                        for h in range(m))*w[i]*w[j]
                A[i][i] += L
                if j < n:
                    R = exact_div(L*D[m+j], D[i])
                    A[m+j][m+j] += R
                    A[i][m+j], A[m+j][i] = -L, -R
        return bareiss(A)

    values = [sample(1-h) for h in range(n*z+1)]
    coeff = interpolate(values)
    assert coeff[0] == values[0] and sum(coeff) == values[1] == 0
    assert sum(v*(-1)**i for i, v in enumerate(coeff)) == sample(2)
    expected, U = predicted(p, a)
    c, unit = split(coeff[0], p)
    assert c-vp(prod(D), p) == expected
    ratio = Fraction(coeff[0], prod(D))/U
    assert (ratio.numerator-ratio.denominator) % p == 0
    lower = {}
    for i, t in enumerate(coeff):
        if t:
            v, u = split(t, p)
            score = (p-1)*(v-c+2*a*i) + i
            assert score >= 0
            if score == 0:
                assert i % (p-1) == 0
                lower[i] = u*pow(unit, -1, p)*(-1)**(i//(p-1)) % p
    assert lower == initial_form(p, a)
    assert max(lower) == n*(m-m//p)
    return dict(m=m, p=p, a=a, valuation=expected, samples=len(values),
                first_edge=max(lower), residual=lower)


def modular_determinant(A, p, precision):
    """Compute one nonzero determinant digit by column scaling and elimination."""
    modulus = p**precision
    z = len(A)
    loss, digit = 0, 1
    for k in range(z):
        column = [(vp(A[i][k], p), i) for i in range(k, z) if A[i][k]]
        assert column
        e, r = min(column)
        if r != k:
            A[k], A[r] = A[r], A[k]
            digit *= -1
        power = p**e
        modulus //= power
        loss += e
        assert modulus > 1
        pivot = exact_div(A[k][k], power)
        inv = pow(pivot, -1, modulus)
        digit = digit * (pivot % p) % p
        for i in range(k+1, z):
            b = exact_div(A[i][k], power) * inv % modulus
            for j in range(k+1, z):
                A[i][j] = (A[i][j] - b*A[k][j]) % modulus
    return loss, digit


def endpoint(p, a):
    """A separate check using the factorial Cauchy product at t=1."""
    m = p**a
    n, z = m-1, 2*m-1
    w = [(-1)**i*comb(n, i) for i in range(m)]
    C = factorial(n) * m**(2*n)
    edges = []
    for i in range(m):
        for j in range(m):
            denom = prod(1+i+m*j+m*m*h for h in range(m))
            u, top = split(C*w[i]*w[j], p)
            v, bottom = split(denom, p)
            edges.append((i, m+j, u-v, top, bottom))
    row = [min(e for i, j, e, _, _ in edges if r in (i, j))
           for r in range(z)]
    expected, U = predicted(p, a)
    precision = expected - sum(row) + 1
    assert precision > 0
    modulus = p**precision
    A = [[0]*z for _ in range(z)]
    for i, j, e, top, bottom in edges:
        digit = top*pow(bottom, -1, modulus) % modulus
        for r, s in [(i, j), (j, i)]:
            if r < z:
                weight = digit*p**(e-row[r]) % modulus
                A[r][r] = (A[r][r]+weight) % modulus
                if s < z:
                    A[r][s] = -weight % modulus
    e, digit = modular_determinant(A, p, precision)
    assert sum(row)+e == expected
    unit = split(U.numerator, p)[1] * pow(split(U.denominator, p)[1], -1, p)
    assert digit == unit % p == 1
    return dict(m=m, p=p, a=a, valuation=expected, unit=digit,
                scaled_digits=precision)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not disable Python assertions")
    small = [(2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2)]
    more = [(11, 1), (13, 1), (2, 4), (5, 2), (3, 3), (2, 5)]
    print(json.dumps(dict(polynomials=[polynomial(*p) for p in small],
                          endpoint=[endpoint(*p) for p in small+more]),
                     indent=2, sort_keys=True))
