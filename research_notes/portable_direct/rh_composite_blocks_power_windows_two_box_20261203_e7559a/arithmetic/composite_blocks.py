"""Exact finite arithmetic for complete small-prime composite source blocks."""

from fractions import Fraction as F
from math import gcd, lcm


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius_divisor_prefix(a, v, mu):
    """m_a(v), evaluated exactly at a nonnegative rational v."""
    v = F(v)
    return sum(mu[d] for d in divisors(a) if d <= v)


def restriction_coefficients(R, a, mu, phi):
    assert 2 <= a <= R and mu[a] != 0
    return [F(0)] + [
        F(mu[q] * mobius_divisor_prefix(a, F(R, q), mu), phi[q])
        if gcd(q, a) == 1 else F(0)
        for q in range(1, R + 1)
    ]


def restriction_spectral_mass(R, a, mu, phi, prime_divisors):
    coeff = restriction_coefficients(R, a, mu, phi)
    total = F(0)
    for q in range(2, R + 1):
        term = coeff[q] ** 2 * q ** 4
        for p in prime_divisors(q):
            term *= 1 - F(1, p ** 4)
        total += term
    return total


def merged_background_coefficients(lam, wheel, mu):
    """B_W(x)=sum_l e_l Z(x/l), merging all coincident lcm positions."""
    coeff = {}
    for a in divisors(wheel):
        if a == 1:
            continue
        for d in range(1, len(lam)):
            ell = lcm(a, d)
            coeff[ell] = coeff.get(ell, F(0)) - mu[a] * lam[d]
    return {ell: value for ell, value in coeff.items() if value}


def rational_budgets(X, R, wheel, lam, mu, phi, prime_divisors):
    factors = [a for a in divisors(wheel) if a > 1]
    masses = {a: restriction_spectral_mass(R, a, mu, phi, prime_divisors)
              for a in factors}
    # pi^2/80 < 1/8; Cauchy pays the finite inclusion-exclusion sum.
    continuous = len(factors) * sum(
        (F(a * a * (X + a * R * R), 8 * X ** 4) * masses[a]
         for a in factors), F(0))
    merged = merged_background_coefficients(lam, wheel, mu)
    U = sum((abs(v) for v in merged.values()), F(0))
    V = sum((ell * abs(v) for ell, v in merged.items()), F(0))
    integer = (3 * continuous
               + (4 * U + V / (2 * X)) ** 2 / X ** 3
               + F(3, 64) * V * V / X ** 4)
    return {"masses": masses, "merged": merged, "U": U, "V": V,
            "continuous_upper": continuous, "integer_upper": integer}


def omega(x, n):
    x, n = F(x), F(n)
    if x < n <= 2 * x:
        return 2 - 2 * x / n
    if 2 * x < n < 4 * x:
        return 4 * x / n - 1
    return F(0)


def prefix(values, reciprocal_power=0):
    result = [F(0)]
    for n in range(1, len(values)):
        result.append(result[-1] + values[n] / n ** reciprocal_power)
    return result


def observation(x, p0, p1):
    return (3 * p0[2 * x] - 2 * p0[x] - p0[4 * x]
            + x * (2 * p1[x] - 6 * p1[2 * x] + 4 * p1[4 * x]))


def source_diagonal_at(x, q0, q1, q2):
    left0, left1, left2 = [q[2 * x] - q[x] for q in (q0, q1, q2)]
    right0, right1, right2 = [q[4 * x] - q[2 * x] for q in (q0, q1, q2)]
    return (4 * left0 - 8 * x * left1 + 4 * x * x * left2
            + right0 - 8 * x * right1 + 16 * x * x * right2)


def background_Z(y, harmonic):
    y = F(y)
    n1, n2, n4 = [t.numerator // t.denominator for t in (y, 2 * y, 4 * y)]
    return (3 * n2 - 2 * n1 - n4
            + y * (2 * harmonic[n1] - 6 * harmonic[n2] + 4 * harmonic[n4]))

