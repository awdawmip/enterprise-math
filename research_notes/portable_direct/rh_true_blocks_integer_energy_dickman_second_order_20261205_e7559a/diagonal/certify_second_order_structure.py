#!/usr/bin/env python3
"""Exact finite structure checks for the actual 1/p Dickman correction.

Reads fixed Round19 files to bind dependencies. Never executes an old main or
repeats the Dickman constant integral. All new arithmetic uses Fraction.
"""
import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import factorial
from pathlib import Path


EXPECTED_PREVIOUS = {
    "diagonal/PRIMORIAL_DICKMAN_DISPERSION.md":
        "c6d3c526df6911a4e8a0af5d38bf1ce241d6728e4ad47e3238bfc0060aba126e",
    "diagonal/dickman_dispersion_certificate.json":
        "5da318ff28280ff282f0e97cc655fd580dcd5f3b0d3e88b1b1bf6918437f3aa5",
    "INTEGER_DIAGONALS_AND_ORIGINAL_CORRELATIONS.md":
        "fc2e8aa4e8e010c0de5bcdb528f4675a7bc14c9feeb86c226f4c6a6f59ec18fc",
}


def polynomial_add(a, b):
    result = a.copy()
    for k, v in b.items():
        result[k] = result.get(k, F(0)) + v
    return {k: v for k, v in result.items() if v}


def polynomial_multiply(a, b):
    result = {}
    for i, x in a.items():
        for j, y in b.items():
            result[i+j] = result.get(i+j, F(0)) + x*y
    return {k: v for k, v in result.items() if v}


def finite_cumulant_check():
    # Original finite divisor probabilities P/phi(d), not local cumulants.
    phi = {1: 1, 2: 1, 3: 2, 5: 4, 6: 2, 10: 4, 15: 8, 30: 8}
    primes = (2, 3, 5)
    vectors = {d: tuple(int(d % p == 0) for p in primes) for d in phi}
    probabilities = {d: F(4, 15*phi[d]) for d in phi}
    assert sum(probabilities.values(), F(0)) == 1
    moments = {}
    updates = 0
    for degree in (2, 4):
        indices = [(a, b, degree-a-b) for a in range(degree+1)
                   for b in range(degree-a+1)]
        coefficients = {e: F(0) for e in indices}
        for t, pt in probabilities.items():
            for u, pu in probabilities.items():
                difference = tuple(x-y for x, y in zip(vectors[t], vectors[u]))
                for e in indices:
                    multinomial = factorial(degree)
                    term = pt*pu
                    for d, power in zip(difference, e):
                        multinomial //= factorial(power)
                        term *= d**power
                    coefficients[e] += multinomial*term
                    updates += 1
        moments[degree] = coefficients
    cumulant = moments[4].copy()
    convolution_updates = 0
    for a, va in moments[2].items():
        for b, vb in moments[2].items():
            key = tuple(x+y for x, y in zip(a, b))
            cumulant[key] -= 3*va*vb
            convolution_updates += 1
    expected = {e: F(0) for e in cumulant}
    expected[(4, 0, 0)] = F(-1, 4)
    expected[(0, 4, 0)] = F(-4, 27)
    expected[(0, 0, 4)] = F(8, 625)
    assert cumulant == expected
    serialize = lambda d: {",".join(map(str, k)): str(v) for k, v in sorted(d.items())}
    return {
        "status": "PASS_EXACT_RATIONAL", "W": 30,
        "variables": ["log 2", "log 3", "log 5"],
        "second_moment": serialize(moments[2]),
        "fourth_moment": serialize(moments[4]),
        "predeclared_fourth_cumulant": serialize(expected),
        "direct_fourth_cumulant": serialize(cumulant),
        "distinct_ordered_divisor_pairs": 64, "pair_moment_evaluations": 128,
        "moment_coefficient_updates": updates,
        "cumulant_product_updates": convolution_updates,
    }


def rational_structure_checks():
    # (2p-1)p+(p-1)^2 = 3p^2-3p+1, as a polynomial identity.
    numerator = polynomial_add(
        polynomial_multiply({1: F(2), 0: F(-1)}, {1: F(1)}),
        polynomial_multiply({1: F(1), 0: F(-1)}, {1: F(1), 0: F(-1)}))
    assert numerator == {2: F(3), 1: F(-3), 0: F(1)}
    weight2 = F(3*2**2-3*2+1, 2**2*(2-1)**2)
    weight3 = F(3*3**2-3*3+1, 3**2*(3-1)**2)
    assert weight2 == F(7, 4) and weight3 == F(19, 36)
    log3_exp_lower = sum((F(6, 5)**j / factorial(j) for j in range(4)), F(0))
    assert log3_exp_lower > 3
    gamma1_lower = F(1, 3)-F(18, 25)
    assert gamma1_lower == F(-29, 75)
    k_lower = 2*gamma1_lower + weight2*F(2, 3)**2 + weight3
    assert k_lower == F(479, 900) > 0
    correction_lower = k_lower/8
    assert correction_lower == F(479, 7200)
    assert F(16, 25) < F(2, 3)
    assert F(1, 2)+F(14, 3*30**3) < 1
    assert F(2, 30) < 1
    assert 7*3+3001+5700 < 10000
    # Fixed true-source family; all predecessor fees are negative powers.
    r, w = F(3, 4), F(1, 16)
    exponents = {
        "continuous_energy_first": 2*w+3*r-3,
        "continuous_energy_second": 3*w+5*r-4,
        "period_error": (w-r)/4,
        "integer_U_root_fee": r+w-F(3, 2),
        "integer_V_integral_root_fee": 2*r+2*w-F(5, 2),
        "integer_V_endpoint_root_fee": 2*r+2*w-2,
    }
    assert all(v < 0 for v in exponents.values())
    assert exponents["continuous_energy_second"] == F(-1, 16)
    assert exponents["period_error"] == F(-11, 64)
    assert exponents["integer_U_root_fee"] == F(-11, 16)
    assert exponents["integer_V_integral_root_fee"] == F(-7, 8)
    assert exponents["integer_V_endpoint_root_fee"] == F(-3, 8)
    return {
        "Euler_weight_numerator_coefficients": {str(k): str(v) for k, v in sorted(numerator.items())},
        "p2_weight": str(weight2), "p3_weight": str(weight3),
        "exp_6_over_5_four_term_lower": str(log3_exp_lower),
        "strict_gamma1_lower": str(gamma1_lower),
        "strict_k_lower": str(k_lower),
        "strict_density_at_zero_lower": "1/8",
        "strict_second_order_coefficient_lower": str(correction_lower),
        "low_frequency_factor_upper": "16/25 < 2/3",
        "high_frequency_compensation_bound": str(F(1, 2)+F(14, 3*30**3)),
        "high_frequency_prefactor": 3**8,
        "true_source_family_exponents": {k: str(v) for k, v in exponents.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", required=True, type=Path,
                        help="Frozen Round19 package root (read only)")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("second_order_structure_certificate.json"))
    args = parser.parse_args()
    dependencies = {}
    for name, expected in EXPECTED_PREVIOUS.items():
        actual = sha256((args.previous/name).read_bytes()).hexdigest()
        assert actual == expected, (name, actual, expected)
        dependencies[name] = actual
    probe = finite_cumulant_check()
    structure = rational_structure_checks()
    here = Path(__file__).resolve().parent
    proof = here/"DICKMAN_SECOND_ORDER_AND_TRUE_SOURCE_CONSTANTS.md"
    result = {
        "schema": "EM_R20_ACTUAL_DIVISOR_SECOND_ORDER_STRUCTURE_V1",
        "status": "PASS_EXACT_RATIONAL",
        "scientific_predecessor": "enterprise-math@d2fc8b90e253be1a6e9740e826b3bbb4d9fa4ac4",
        "verified_read_only_dependencies": dependencies,
        "independent_finite_probe": probe,
        "rational_structure": structure,
        "cost": {
            "fixed_predecessor_files_read": len(dependencies),
            "distinct_ordered_divisor_pairs": 64,
            "pair_moment_evaluations": 128,
            "moment_coefficient_updates": probe["moment_coefficient_updates"],
            "cumulant_product_updates": probe["cumulant_product_updates"],
            "Dickman_integrals_evaluated": 0,
            "new_prime_logarithms": 0,
            "new_ordinary_prime_G_queries": 0,
            "new_zeta_zero_queries": 0,
            "archived_main_programs_executed": 0,
        },
        "proof_sha256": sha256(proof.read_bytes()).hexdigest(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "Exact finite divisor moments, polynomial Euler identity, rational sign bounds and source-family exponent payments; analytic Fourier estimates remain proved in the accompanying manuscript",
    }
    payload = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2)+"\n"
    args.output.write_text(payload)
    print(json.dumps({"status": result["status"], "cost": result["cost"],
                      "strict_second_order_coefficient_lower": structure["strict_second_order_coefficient_lower"],
                      "certificate_sha256": sha256(payload.encode()).hexdigest()}))


if __name__ == "__main__":
    main()
