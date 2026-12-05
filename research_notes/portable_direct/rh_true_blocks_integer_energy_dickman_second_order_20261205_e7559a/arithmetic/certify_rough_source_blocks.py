"""Exact finite check for the fixed R=11 source pair and block constants.

This is one scientific replay entry, not a generator of additional examples.
It does not run a predecessor, evaluate prime logarithms, or query G/zeros.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, gcd, isqrt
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


def phi_direct(n: int) -> int:
    return sum(gcd(k, n) == 1 for k in range(1, n + 1))


def omega(x: F, n: int) -> F:
    if x < n <= 2 * x:
        return 2 - 2 * x / n
    if 2 * x < n < 4 * x:
        return 4 * x / n - 1
    return F(0)


def make_certificate() -> dict:
    R, W, X, composite, prime = 11, 2, 32, 165, 167
    mu = {n: mobius_trial(n) for n in range(1, R + 1)}
    phi = {n: phi_direct(n) for n in range(1, R + 1)}
    h = sum((F(mu[n] ** 2, phi[n]) for n in range(1, R + 1)), F(0))

    def ramanujan(q: int, n: int) -> int:
        common = gcd(q, n)
        return sum(d * mu[q // d] for d in range(1, common + 1) if common % d == 0)

    def ramanujan_source(n: int) -> F:
        return sum((F(mu[q] * ramanujan(q, n), phi[q]) for q in range(1, R + 1)), F(0))

    def lam(d: int) -> F:
        inner = sum(
            (F(mu[k] ** 2, phi[k]) for k in range(1, R // d + 1) if gcd(k, d) == 1),
            F(0),
        )
        return F(mu[d] * d, phi[d]) * inner

    def divisor_source(n: int) -> F:
        return sum((lam(d) for d in range(1, R + 1) if n % d == 0), F(0))

    values = {
        "h11": h,
        "lambda3": lam(3),
        "lambda5": lam(5),
        "lambda11": lam(11),
        "L165": ramanujan_source(composite),
        "L167": ramanujan_source(prime),
        "O64_165": omega(F(64), composite),
        "O64_167": omega(F(64), prime),
        "O56_165": omega(F(56), composite),
        "O56_167": omega(F(56), prime),
    }
    expected = {
        "h11": F(113, 30),
        "lambda3": F(-3),
        "lambda5": F(-5, 2),
        "lambda11": F(-11, 10),
        "L165": F(-17, 6),
        "L167": F(113, 30),
        "O64_165": F(91, 165),
        "O64_167": F(89, 167),
        "O56_165": F(59, 165),
        "O56_167": F(57, 167),
    }
    assert values == expected
    direct_composite = divisor_source(composite)
    direct_prime = divisor_source(prime)
    assert direct_composite == values["L165"]
    assert direct_prime == values["L167"]
    assert composite == 3 * 5 * 11 and gcd(composite, W) == gcd(prime, W) == 1
    prime_verified = all(prime % d != 0 for d in range(2, isqrt(prime) + 1))
    assert prime_verified

    sub_a, sub_b = 56, 64
    kernel_lower = F(sub_b - sub_a, sub_b ** 2) * omega(F(sub_a), composite) * omega(F(sub_a), prime)
    assert kernel_lower == F(1121, 4702720)
    pair_lower = 2 * (-values["L165"]) * (5 - h) * kernel_lower
    assert pair_lower == F(705109, 423244800) and pair_lower > 0

    exponential_upper = sum((F(1, factorial(j)) for j in range(5)), F(0)) + F(1, 100)
    assert exponential_upper == F(1631, 600)
    assert exponential_upper < F(11, 4)
    assert F(11, 4) ** 5 < prime

    # The interval length, positive window, two original kernels, and x^-2.
    normalized_kernel_lower = F(1, 4) * F(1, 2) * F(1, 2) ** 2 * F(4, 9)
    hard_kernel_lower = F(1, 4) * F(1, 2) ** 2 * F(4, 9)
    assert normalized_kernel_lower == F(1, 72)
    assert hard_kernel_lower == F(1, 36)

    block_constants = {}
    for j, a, b, sign in [
        (2, F(3, 2), F(8, 5), -1),
        (3, F(4, 3), F(7, 5), 1),
    ]:
        assert 2 < a ** j < b ** j < 3
        integral_lower = normalized_kernel_lower * (b - a) ** j
        coefficient = F(sign * 2 * j ** j, 9 * factorial(j))
        asymptotic_magnitude_lower = abs(coefficient) * integral_lower
        hard_integral_lower = hard_kernel_lower * (b - a) ** j
        block_constants[str(j)] = {
            "factor_interval": [str(a), str(b)],
            "scaled_product_interval": [str(a ** j), str(b ** j)],
            "factor_interval_width": str(b - a),
            "integral_lower_chi": str(integral_lower),
            "mixed_asymptotic_prefactor": str(coefficient),
            "mixed_magnitude_lower_chi": str(asymptotic_magnitude_lower),
            "mixed_magnitude_lower_hard": str(abs(coefficient) * hard_integral_lower),
            "eventual_half_constant_chi": str(asymptotic_magnitude_lower / 2),
        }

    assert block_constants["2"]["integral_lower_chi"] == "1/7200"
    assert block_constants["2"]["mixed_magnitude_lower_chi"] == "1/16200"
    assert block_constants["2"]["mixed_magnitude_lower_hard"] == "1/8100"
    assert block_constants["3"]["integral_lower_chi"] == "1/243000"
    assert block_constants["3"]["mixed_magnitude_lower_chi"] == "1/243000"
    assert block_constants["3"]["mixed_magnitude_lower_hard"] == "1/121500"

    return {
        "schema": "RIEMANN_ROUGH_SOURCE_BLOCKS_V1",
        "status": "PASS",
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "input": {"R": R, "W": W, "X": X, "composite": composite, "prime": prime},
        "finite_values": {key: str(value) for key, value in values.items()},
        "independent_divisor_values": {"165": str(direct_composite), "167": str(direct_prime)},
        "prime_167_trial_division": {"verified": prime_verified, "divisors_tested": list(range(2, isqrt(prime) + 1))},
        "true_kernel_subinterval": {"left": sub_a, "right": sub_b, "kernel_lower": str(kernel_lower)},
        "true_positive_pair_lower": str(pair_lower),
        "elementary_log_bound": {
            "exponential_series_upper": str(exponential_upper),
            "larger_rational_upper": "11/4",
            "fifth_power": str(F(11, 4) ** 5),
            "conclusion": "log(167)>5",
        },
        "normalized_kernel_lower": str(normalized_kernel_lower),
        "hard_kernel_lower": str(hard_kernel_lower),
        "block_constants": block_constants,
        "cost": {
            "new_source_instances": 1,
            "mobius_table_entries": R,
            "totient_table_entries": R,
            "totient_gcd_tests": R * (R + 1) // 2,
            "ordinary_prime_trial_checks": 1,
            "prime_log_evaluations": 0,
            "G_queries": 0,
            "zero_queries": 0,
            "predecessor_main_runs": 0,
            "numerical_integrations": 0,
        },
        "scope": {
            "analytic_asymptotics_machine_proved": False,
            "fixed_probe_and_stated_rational_block_constants_only": True,
            "proof_hash_embedded": False,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("rough_source_blocks_certificate.json"))
    args = parser.parse_args()
    certificate = make_certificate()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {args.output}")


if __name__ == "__main__":
    main()
