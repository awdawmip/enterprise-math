"""Exact reusable arithmetic for the original kernel's divisor correction."""

from fractions import Fraction as F
from pathlib import Path
from math import gcd
import importlib.util


def load_previous(previous_path):
    """Load unchanged Round 15 primitives from an explicit package directory."""
    path = Path(previous_path) / "arithmetic/certify_divisor_projection.py"
    if not path.is_file():
        raise FileNotFoundError(f"Round 15 divisor primitive not found: {path}")
    spec = importlib.util.spec_from_file_location("round15_divisor_projection", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load Round 15 divisor primitive: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def weights(R, mu, phi):
    """Return the same finite rational optimal weights as Round 15."""
    lam = [F(0)] + [
        d * sum((F(mu[k] * mu[d * k], phi[d * k])
                 for k in range(1, R // d + 1)), F(0))
        for d in range(1, R + 1)
    ]
    return lam


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def prime_divisors(n):
    p = 2
    answer = []
    while p * p <= n:
        if n % p == 0:
            answer.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        answer.append(n)
    return answer


def ramanujan(q, n, mu):
    return sum(d * mu[q // d] for d in divisors(gcd(q, n)))


def bernoulli2(t):
    t = F(t)
    u = t - (t.numerator // t.denominator)
    return u * u - u + F(1, 6)


def direct_bernoulli_sum(t, lam):
    return sum(((int(d == 1) - d * lam[d]) * bernoulli2(F(t) / d)
                for d in range(1, len(lam))), F(0))


def primitive_bernoulli_sum(t, R, mu, phi):
    # This is the exact inclusion-exclusion form of the primitive Fourier series.
    return -sum((F(mu[q] * q * q, phi[q]) *
                 sum((F(mu[h], h * h) * bernoulli2(F(t) * h / q)
                      for h in divisors(q)), F(0))
                 for q in range(2, R + 1)), F(0))


def spectral_mass(R, mu, phi):
    answer = F(0)
    for q in range(2, R + 1):
        local = F(mu[q] ** 2 * q ** 4, phi[q] ** 2)
        for p in prime_divisors(q):
            local *= 1 - F(1, p ** 4)
        answer += local
    return answer


def correction_costs(X, lam, J):
    """Rational upper bounds; uses pi^2 < 10, no floating point acceptance."""
    R = len(lam) - 1
    W = sum((abs(v) for v in lam), F(0))
    A = sum((d * abs(lam[d]) for d in range(1, R + 1)), F(0))
    continuous_squared = F(1, 8) * F(X + R * R, X ** 4) * J
    closed_integer_squared = (
        3 * continuous_squared
        + (4 * (W + 1) + (A + 1) / (2 * X)) ** 2 / X ** 3
        + F(3, 64) * (A + 1) ** 2 / X ** 4
    )
    return {
        "W": W,
        "A": A,
        "continuous_squared": continuous_squared,
        "closed_integer_squared": closed_integer_squared,
    }
