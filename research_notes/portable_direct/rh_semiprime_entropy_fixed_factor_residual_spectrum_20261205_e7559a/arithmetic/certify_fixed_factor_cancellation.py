"""Exact check of the fixed four-factor coprimality and cancellation slice.

The infinite-parameter theorem is proved in FIXED_FACTOR_CANCELLATION.md.
This entry checks its predetermined finite arithmetic obligation and the
rational constants used there. It does not execute predecessor programs.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path


def mobius_trial(n: int) -> int:
    remaining = n
    factors = 0
    for p in range(2, isqrt(n) + 1):
        if remaining % p:
            continue
        remaining //= p
        factors += 1
        if remaining % p == 0:
            return 0
    if remaining > 1:
        factors += 1
    return -1 if factors % 2 else 1


def make_certificate() -> dict:
    X, R, n = 2048, 161, 5005
    primes = (5, 7, 11, 13)
    assert prod(primes) == n and 2 * X < n < 3 * X
    assert R**3 <= X**2 < (R + 1)**3
    assert all(all(p % d for d in range(2, isqrt(p) + 1)) for p in primes)

    mu = {q: mobius_trial(q) for q in range(1, R + 1)}
    phi = {q: sum(gcd(k, q) == 1 for k in range(1, q + 1)) for q in range(1, R + 1)}

    def h(bound: int, coprime_to: int = 1) -> F:
        return sum((F(mu[k] ** 2, phi[k]) for k in range(1, bound + 1)
                    if gcd(k, coprime_to) == 1), F(0))

    def lam(d: int, keep_coprimality: bool = True) -> F:
        return F(mu[d] * d, phi[d]) * h(R // d, d if keep_coprimality else 1)

    divisors = [d for d in range(1, R + 1) if n % d == 0]
    expected_divisors = sorted(prod(part) for size in range(3) for part in combinations(primes, size))
    assert divisors == expected_divisors and len(divisors) == 11
    assert max(prod(part) for part in combinations(primes, 2)) <= R
    assert min(prod(part) for part in combinations(primes, 3)) > R

    true_divisor_value = sum((lam(d) for d in divisors), F(0))
    deleted_coprime_value = sum((lam(d, False) for d in divisors), F(0))

    def c_q(q: int) -> int:
        common = gcd(q, n)
        return sum(d * mu[q // d] for d in range(1, common + 1) if common % d == 0)

    true_ramanujan_value = sum((F(mu[q] * c_q(q), phi[q]) for q in range(1, R + 1)), F(0))
    assert true_ramanujan_value == true_divisor_value
    lost_inner_mass = {p: h(R // p) - h(R // p, p) for p in primes}
    assert lost_inner_mass == {5: F(3, 4), 7: F(5, 12), 11: F(1, 10), 13: F(0)}
    assert all(h(R // d) == h(R // d, d) for d in divisors if mu[d] == 1 and d > 1)
    assert true_divisor_value - deleted_coprime_value == F(5521, 3600)

    # Independently enumerate the actual subset labels, retaining every factor.
    base_coefficient = 0
    log_factor_coefficients = [0] * 4
    for size in range(3):
        for indices in combinations(range(4), size):
            sign = (-1) ** size
            base_coefficient += sign
            for index in indices:
                log_factor_coefficients[index] -= sign
    assert base_coefficient == 3 and log_factor_coefficients == [-2] * 4
    assert base_coefficient == (-1) ** 2 * comb(3, 2)
    assert -log_factor_coefficients[0] == (-1) ** 2 * comb(2, 1)
    assert F(2, 3) * base_coefficient + sum(log_factor_coefficients) * F(1, 4) == 0

    exp_39_20_lower = sum((F(39, 20) ** k / factorial(k) for k in range(9)), F(0))
    exp_9_8_lower = sum((F(9, 8) ** k / factorial(k) for k in range(5)), F(0))
    h6 = sum((F(1, k) for k in range(1, 7)), F(0))
    assert exp_39_20_lower > 7 and h6 - F(39, 20) == F(1, 2)
    assert exp_9_8_lower > 3
    c_s_elementary_lower = F(1, 2) + F(1, 2) * F(2, 3) + F(1, 6)
    assert c_s_elementary_lower == 1
    critical_gap_lower = 1 - F(2, 3) * F(9, 8)
    assert critical_gap_lower == F(1, 4)

    a, b = F(6, 5), F(5, 4)
    assert 2 < a**4 < b**4 < F(5, 2) < 3
    kernel_lower = F(1, 72)
    volume = (b - a) ** 4
    ell4_lower = F(1)
    weighted_integral_lower = kernel_lower * volume * ell4_lower
    prefactor_magnitude = F(2 * 4**4, 3 * factorial(4))
    mixed_magnitude_lower = prefactor_magnitude * weighted_integral_lower
    assert volume == F(1, 160000)
    assert prefactor_magnitude == F(64, 9)
    assert weighted_integral_lower == F(1, 11520000)
    assert mixed_magnitude_lower == F(1, 1620000)
    assert F(4**4, factorial(4)) * volume == F(1, 15000)

    return {
        "schema": "RIEMANN_FIXED_FACTOR_CANCELLATION_V1",
        "status": "PASS",
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "input": {"X": X, "R": R, "n": n, "factors": list(primes)},
        "true_truncated_divisors": divisors,
        "true_divisor_value": str(true_divisor_value),
        "independent_ramanujan_value": str(true_ramanujan_value),
        "value_after_deleting_inner_coprimality": str(deleted_coprime_value),
        "inner_mass_excluded_at_each_prime": {str(p): str(v) for p, v in lost_inner_mass.items()},
        "actual_coprimality_correction": str(true_divisor_value - deleted_coprime_value),
        "subset_coefficients": {"logR_plus_cS": base_coefficient, "individual_log_factors": log_factor_coefficients,
                                "logX_coefficient_at_r_two_thirds": "0"},
        "elementary_positivity": {"exp39over20_lower": str(exp_39_20_lower),
                                 "exp9over8_lower": str(exp_9_8_lower),
                                 "H6": str(h6), "cS_strict_lower": "1",
                                 "cS_minus_two_thirds_log3_strict_lower": str(critical_gap_lower)},
        "four_factor_box": {"a": str(a), "b": str(b), "product_range": [str(a**4), str(b**4)],
                            "volume": str(volume), "ell4_strict_lower": str(ell4_lower),
                            "J4_strict_lower": str(weighted_integral_lower),
                            "mixed_prefactor": "-64/9",
                            "liminf_negative_mixed_magnitude_lower": str(mixed_magnitude_lower),
                            "eventual_half_constant": str(mixed_magnitude_lower / 2),
                            "distinct_source_count_leading_constant": "1/15000"},
        "cost": {"fixed_arithmetic_instances": 1, "mobius_table_entries": R, "totient_table_entries": R,
                 "totient_gcd_comparisons": R * (R + 1) // 2, "ramanujan_terms": R,
                 "active_divisor_terms": len(divisors), "subset_terms": len(expected_divisors),
                 "prime_factor_trial_divisions": sum(isqrt(p) - 1 for p in primes),
                 "rational_exponential_terms": 14, "prime_log_evaluations": 0,
                 "G_queries": 0, "zero_queries": 0, "numerical_integrations": 0,
                 "predecessor_main_runs": 0},
        "scope": {"finite_arithmetic_and_rational_constants_only": True,
                  "analytic_asymptotics_machine_proved": False,
                  "finite_sample_is_asymptotic_start": False},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("fixed_factor_cancellation_certificate.json"))
    args = parser.parse_args()
    certificate = make_certificate()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {args.output}")


if __name__ == "__main__":
    main()
