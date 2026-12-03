#!/usr/bin/env python3
"""Bounded exact checks of the new coalescence and lattice-energy constants."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import gcd
import argparse
import json

from sieve_lattice import (
    load_previous, weights, divisors, ramanujan,
    direct_bernoulli_sum, primitive_bernoulli_sum,
    spectral_mass, correction_costs,
)


def rat(q):
    q = F(q)
    return f"{q.numerator}/{q.denominator}"


def pi_upper_identity():
    # x^4(1-x)^4/(1+x^2) has positive integral = 22/7 - pi.
    numerator = [F(0)] * 9
    for k, v in enumerate([1, -4, 6, -4, 1]):
        numerator[k + 4] = F(v)
    remainder = numerator[:]
    quotient = [F(0)] * 7
    for degree in range(8, 1, -1):
        c = remainder[degree]
        quotient[degree - 2] = c
        remainder[degree] -= c
        remainder[degree - 2] -= c
    assert remainder[0] == -4 and remainder[1] == 0
    assert all(v == 0 for v in remainder[2:])
    integral = sum((q / (j + 1) for j, q in enumerate(quotient)), F(0))
    assert integral == F(22, 7)
    assert F(22, 7) ** 2 < 10
    return {"rational_part": rat(integral), "arctangent_coefficient": "-4/1",
            "consequence": "pi < 22/7 and pi^2 < 10"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", required=True, type=Path,
                        help="Round 15 package directory containing arithmetic/certify_divisor_projection.py")
    args = parser.parse_args()
    previous = load_previous(args.previous)
    cases = [1, 2, 3, 5, 8, 16, 32, 64, 128]
    mu, phi = previous.sieve_mu_phi(max(cases))
    records = []
    counts = {"regular_equations": 0, "ramanujan_value_equalities": 0,
              "bernoulli_value_equalities": 0, "distinct_frequencies_checked": 0}
    sample_t = [F(i, 7) for i in range(-14, 29)] + [F(0), F(17, 3), F(101, 5)]
    for R in cases:
        lam = weights(R, mu, phi)
        for q in range(1, R + 1):
            value = sum((F(int(q * m == 1), m * m) - F(q, m) * lam[q * m]
                         for m in range(1, R // q + 1)), F(0))
            expected = F(int(q == 1)) - F(q * q * mu[q], phi[q])
            assert value == expected
            counts["regular_equations"] += 1
        for n in range(1, 2 * R + 8):
            divisor_value = sum((lam[d] for d in divisors(n) if d <= R), F(0))
            ramanujan_value = sum((F(mu[q], phi[q]) * ramanujan(q, n, mu)
                                   for q in range(1, R + 1)), F(0))
            assert divisor_value == ramanujan_value
            counts["ramanujan_value_equalities"] += 1
        for t in sample_t:
            assert direct_bernoulli_sum(t, lam) == primitive_bernoulli_sum(t, R, mu, phi)
            counts["bernoulli_value_equalities"] += 1
        frequencies = sorted({F(a, q) for q in range(2, R + 1) if mu[q]
                              for a in range(1, q) if gcd(a, q) == 1})
        if frequencies:
            gaps = [b - a for a, b in zip(frequencies, frequencies[1:])]
            gaps.append(1 + frequencies[0] - frequencies[-1])
            min_gap = min(gaps)
            assert min_gap >= F(1, R * R)
        else:
            min_gap = None
        counts["distinct_frequencies_checked"] += len(frequencies)
        J = spectral_mass(R, mu, phi)
        assert J < 7 * R ** 3
        costs = correction_costs(8 * R + 1, lam, J)
        records.append({
            "R": R, "J_R": rat(J), "J_R_over_R_cubed": rat(J / R ** 3),
            "W_R": rat(costs["W"]), "A_R": rat(costs["A"]),
            "frequencies_mod_one": len(frequencies),
            "minimum_cyclic_gap": None if min_gap is None else rat(min_gap),
            "lambda_sha256": sha256("\n".join(rat(v) for v in lam[1:]).encode()).hexdigest(),
            "status": "PASS_EXACT_RATIONAL",
        })

    zeta_bound = sum((F(1, n * n) for n in range(1, 6)), F(0)) + F(1, 5)
    assert zeta_bound == F(5989, 3600) < F(5, 3)
    product_bound = F(5, 2) * F(5, 4) ** 4
    assert product_bound == F(3125, 512) < 7
    # The numerator of 4/p^2 - (2p-1)/(p(p-1)^2) is positive for p>=3.
    assert 2 * 3 * 3 - 7 * 3 + 4 > 0 and 4 * 3 - 7 > 0
    result = {
        "schema": "original_kernel_ramanujan_lattice_energy_v1",
        "status": "PASS_EXACT_RATIONAL",
        "arithmetic": "fractions.Fraction; no floating point acceptance",
        "constants": {"zeta_two_rational_upper": rat(zeta_bound),
                      "mean_phi_ratio_product_upper": rat(product_bound),
                      "coefficient_square_sum": "J_R/180",
                      "continuous_energy_coefficient": "pi^2/80 < 1/8",
                      "universal_continuous_coefficient": "7/8",
                      "pi_upper_identity": pi_upper_identity()},
        "cost": {"mu_phi_sieve_limit": max(cases), "coefficient_sets": len(cases),
                 "new_prime_logarithms": 0, "new_G_queries": 0,
                 "new_zero_queries": 0, **counts},
        "cases": records,
        "analytic_scope": "Checks finite algebra/constants; interval large-sieve and asymptotic transfer are proved in the companion note.",
    }
    path = Path(__file__).with_name("lattice_energy_certificate.json")
    payload = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    path.write_text(payload, encoding="utf-8")
    print(json.dumps({"status": result["status"], "certificate": str(path),
                      "sha256": sha256(payload.encode()).hexdigest(),
                      "cost": result["cost"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
