#!/usr/bin/env python3
"""Exact finite checks for the optimal divisor background; no G queries."""

from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
import json


def sieve_mu_phi(limit):
    mu = [1] * (limit + 1)
    phi = list(range(limit + 1))
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, limit + 1):
        if is_prime[p]:
            for n in range(p, limit + 1, p):
                phi[n] -= phi[n] // p
                mu[n] = -mu[n]
                if n != p:
                    is_prime[n] = False
            for n in range(p * p, limit + 1, p * p):
                mu[n] = 0
    phi[1] = 1
    return mu, phi


def rational(q):
    return f"{q.numerator}/{q.denominator}"


def gram(lam, R):
    return sum(
        (lam[d] * lam[e] * F(gcd(d, e), d * e)
         for d in range(1, R + 1) for e in range(1, R + 1)), F(0)
    )


def certify(R, mu, phi):
    h = sum((F(mu[q] ** 2, phi[q]) for q in range(1, R + 1)), F(0))
    lam = [F(0)] + [
        d * sum((F(mu[k] * mu[d * k], phi[d * k])
                 for k in range(1, R // d + 1)), F(0))
        for d in range(1, R + 1)
    ]
    mean = sum((lam[d] / d for d in range(1, R + 1)), F(0))
    square_mean = gram(lam, R)
    assert mean == 1 and lam[1] == h and square_mean == h

    # An independent direct matrix-vector computation: A lambda = e_1.
    for i in range(1, R + 1):
        v = sum((lam[d] * F(gcd(i, d), i * d)
                 for d in range(1, R + 1)), F(0))
        assert v == (1 if i == 1 else 0)

    W = sum((abs(x) for x in lam), F(0))
    weighted_W = sum((d * abs(lam[d]) for d in range(1, R + 1)), F(0))
    W_independent = F(0)
    weighted_independent = F(0)
    for n in range(1, R + 1):
        divisors = [d for d in range(1, n + 1) if n % d == 0]
        W_independent += F(mu[n] ** 2 * sum(divisors), phi[n])
        weighted_independent += F(mu[n] ** 2 * sum(d * d for d in divisors), phi[n])
    assert W == W_independent and weighted_W == weighted_independent
    assert W < 8 * R and weighted_W <= R * W

    # Completion of the square for a separate, arbitrary rational coefficient set.
    test = [F(0)] + [F((d % 7) - 3, d + 1) for d in range(1, R + 1)]
    y = [F(0)] + [sum((test[d] / d for d in range(q, R + 1, q)), F(0))
                      for q in range(1, R + 1)]
    defect = gram(test, R) - 2 * test[1] + h
    squared = sum((phi[q] * (y[q] - F(mu[q], phi[q])) ** 2
                   for q in range(1, R + 1)), F(0))
    assert defect == squared and defect >= 0

    packed = "\n".join(rational(v) for v in lam[1:]).encode()
    return {
        "R": R,
        "h_R": rational(h),
        "mean": rational(mean),
        "square_mean": rational(square_mean),
        "W_R": rational(W),
        "A_R": rational(weighted_W),
        "lambda_sha256": sha256(packed).hexdigest(),
        "matrix_vector_components": R,
        "ordered_pairs_per_gram": R * R,
        "completed_square_defect": rational(defect),
        "status": "PASS_EXACT_RATIONAL",
    }


def main():
    cases = [1, 2, 3, 4, 8, 16, 32, 64, 128]
    mu, phi = sieve_mu_phi(max(cases))
    result = {
        "schema": "original_kernel_optimal_divisor_background_v1",
        "arithmetic": "fractions.Fraction; all acceptance comparisons exact",
        "source_cost": {
            "mu_phi_sieve_limit": max(cases),
            "new_prime_logarithms": 0,
            "new_G_queries": 0,
            "coefficient_sets": len(cases),
            "direct_gram_ordered_pairs": 2 * sum(R * R for R in cases),
            "direct_matrix_vector_components": sum(cases),
        },
        "cases": [certify(R, mu, phi) for R in cases],
        "status": "PASS_EXACT_RATIONAL",
    }
    target = Path(__file__).with_name("divisor_projection_certificate.json")
    payload = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    target.write_text(payload, encoding="utf-8")
    print(json.dumps({"path": str(target), "status": result["status"],
                      "sha256": sha256(payload.encode()).hexdigest(),
                      "cost": result["source_cost"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
