#!/usr/bin/env python3
"""Exact rational author checks for dyadic spectral sampling; no zeta data."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def pair(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def divisors(n: int) -> list[int]:
    return [j for j in range(1, n + 1) if n % j == 0]


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % j for j in range(2, int(n**0.5) + 1))


def certify(inputs: dict) -> dict:
    q = Fraction(*inputs["q"])
    size = inputs["polygon_base_size"]
    groups = inputs["groups"]
    assert 0 < q < Fraction(1, 2) and size >= 1 and groups >= 1
    bound = q / ((1 + q) * (1 - 2 * q))
    weights: dict[int, Fraction] = {}
    signs: dict[int, int] = {}
    records = []
    mass = Fraction(0)
    divisor_contributions = 0
    prime_formula_checks = 0
    for d in range(1, groups + 1):
        residual = q ** (2 * d - 1)
        for j in divisors(d)[:-1]:
            residual += weights[j] * q ** (d // j - 1) * (-1) ** (signs[j] * (d // j))
            divisor_contributions += 1
        weights[d] = abs(residual)
        signs[d] = int(residual > 0)
        assert residual + weights[d] * (-1) ** signs[d] == 0
        mass += weights[d]
        assert mass <= bound
        if d > 2 and is_prime(d):
            assert residual == q ** (2 * d - 1) - q**d
            assert weights[d] == q**d - q ** (2 * d - 1) > 0
            prime_formula_checks += 1
        records.append({"d": d, "weight": pair(weights[d]), "epsilon": signs[d]})

    zero_moments = 0
    nonmultiple_moments = 0
    for k in range(1, size * groups + 1):
        if k % size:
            assert all(k % (size * j) for j in range(1, groups + 1))
            nonmultiple_moments += 1
        else:
            d = k // size
            moment_over_R_power = q ** (2 * d)
            for j in divisors(d):
                moment_over_R_power += weights[j] * q ** (d // j) * (-1) ** (signs[j] * (d // j))
            assert moment_over_R_power == 0
            assert all(d % j for j in range(d + 1, groups + 1))
        zero_moments += 1

    coefficient_checks = 0
    denom = inputs["coefficient_beta_denominator"]
    for b in range(1, denom):
        beta = Fraction(b, denom)
        for gamma in range(-inputs["coefficient_gamma_max"], inputs["coefficient_gamma_max"] + 1):
            real_denominator = beta * (1 - beta) + gamma**2
            imag_denominator = gamma * (1 - 2 * beta)
            norm = real_denominator**2 + imag_denominator**2
            real_c = real_denominator / norm
            imag_c = -imag_denominator / norm
            assert real_c > 0
            assert real_c * real_denominator - imag_c * imag_denominator == 1
            assert real_c * imag_denominator + imag_c * real_denominator == 0
            coefficient_checks += 1

    return {
        "schema": "EM_DYADIC_SPECTRAL_AUTHOR_CHECK_V1",
        "scope": "Exact rational abstract exponential-series countermodel, not zeta zeros or prime road",
        "inputs": inputs,
        "counts": {
            "recursive_groups": groups,
            "proper_divisor_contributions": divisor_contributions,
            "zero_integer_moments": zero_moments,
            "zero_moments_by_nondivisibility": nonmultiple_moments,
            "zero_moments_by_rational_cancellation": groups,
            "odd_prime_group_formula_checks": prime_formula_checks,
            "positive_real_coefficient_identity_checks": coefficient_checks,
            "partial_mass_bounds": groups,
        },
        "finite_added_mass": pair(mass),
        "infinite_added_mass_upper_bound": pair(bound),
        "total_mass_upper_bound": pair(1 + bound),
        "group_data": records,
        "unbounded_claim_basis": "Analytic proofs in DYADIC_SPECTRAL_PEAKS_AND_NONATTAINMENT.md; finite computations do not establish infinite coverage",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs", type=Path, default=Path(__file__).with_name("dyadic_spectral_inputs.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("dyadic_spectral_certificate.json"))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = certify(json.loads(args.inputs.read_text()))
    rendered = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode()
    if args.check:
        assert args.output.read_bytes() == rendered
    else:
        args.output.write_bytes(rendered)
    print(json.dumps({"status": "exact-byte-match" if args.check else "written", "counts": result["counts"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
