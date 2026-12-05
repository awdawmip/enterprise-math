#!/usr/bin/env python3
"""Joint wheel Ramanujan coefficients and exact finite energy payments."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import gcd, lcm
from pathlib import Path
import sys

sys.dont_write_bytecode = True
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rat(v):
    v = F(v)
    return f"{v.numerator}/{v.denominator}"


def joint_coefficients(R, W, mu, phi, divisors):
    """Exact coefficients of 1_(gcd(n,W)>1) L_R(n)."""
    P = F(phi[W], W)
    factors = divisors(W)
    coeff, h_values = {}, {}
    for r in range(1, R + 1):
        if gcd(r, W) != 1 or mu[r] == 0:
            continue
        h = P * sum((F(1, phi[t]) for t in factors if r * t <= R), F(0))
        assert 0 <= h <= 1
        h_values[r] = h
        for s in factors:
            q = r * s
            value = F(mu[q], phi[q]) * (int(q <= R) - h)
            if value:
                coeff[q] = value
    return coeff, h_values


def spectral_mass(coeff, prime_divisors):
    value = F(0)
    for q, b in coeff.items():
        term = b * b * q**4
        for p in prime_divisors(q):
            term *= 1 - F(1, p**4)
        value += term
    return value


def rational_payment(X, R, W, mass, U, V):
    continuous = F(X + W * R * R, 8 * X**4) * mass
    integer = (3 * continuous + (4 * U + V / (2 * X))**2 / X**3
               + F(3, 64) * V * V / X**4)
    return continuous, integer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", required=True, type=Path,
                        help="Frozen Round 17 package directory")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("joint_wheel_certificate.json"))
    args = parser.parse_args()
    previous = args.previous.resolve()
    old16 = previous / "previous/riemann_lattice_fifth_diagonal_gaussian_limits_20261203"
    old15 = old16 / "previous/riemann_divisor_gram_critical_height_20261201"
    lattice = load_module("joint_wheel_frozen_lattice", old16 / "arithmetic/sieve_lattice.py")
    primitive = lattice.load_previous(old15)
    blocks = load_module("joint_wheel_frozen_blocks", previous / "arithmetic/composite_blocks.py")
    old_certificate_path = previous / "arithmetic/composite_blocks_certificate.json"
    old_cert = json.loads(old_certificate_path.read_bytes())
    old_rows = {(row["R"], row["W"]): row for row in old_cert["rows"]}
    settings = [(2, 2), (3, 2), (5, 3), (6, 6), (7, 6), (10, 6),
                (16, 6), (30, 30), (32, 30), (40, 35), (64, 30)]
    max_denominator = max(R * W for R, W in settings)
    mu, phi = primitive.sieve_mu_phi(max_denominator)
    checks = {"coefficient_identities": 0, "zero_means": 0,
              "low_r_cancellations": 0, "denominator_pairs": 0,
              "direct_source_samples": 0, "universal_mass_bounds": 0,
              "frozen_energy_bindings": 0, "closed_integer_payments": 0}
    cost = {"mu_phi_sieve_limit": max_denominator,
            "new_G_queries": 0, "new_prime_logarithms": 0, "new_zero_queries": 0,
            "ordinary_prime_sieves": 0, "archived_main_programs_executed": 0,
            "new_complete_source_prefixes": 0, "coefficient_sets": len(settings),
            "divisor_coefficient_updates": 0}
    rows = []
    for R, W in settings:
        assert 2 <= W <= R and mu[W] != 0
        lam = lattice.weights(R, mu, phi)
        coeff, h_values = joint_coefficients(R, W, mu, phi, blocks.divisors)
        merged = blocks.merged_background_coefficients(lam, W, mu)
        transformed = {}
        for ell, value in merged.items():
            for q in blocks.divisors(ell):
                transformed[q] = transformed.get(q, F(0)) + value / ell
                cost["divisor_coefficient_updates"] += 1
        for q in set(transformed) | set(coeff):
            assert transformed.get(q, F(0)) == coeff.get(q, F(0)), (R, W, q)
            checks["coefficient_identities"] += 1
        assert coeff.get(1, F(0)) == sum((v / ell for ell, v in merged.items()), F(0)) == 0
        checks["zero_means"] += 1
        for r, h in h_values.items():
            if r * W <= R:
                assert h == 1 and all(coeff.get(r * s, F(0)) == 0 for s in blocks.divisors(W))
                checks["low_r_cancellations"] += 1
        max_lcm = 1
        for q in coeff:
            for q2 in coeff:
                value = lcm(q, q2)
                assert value <= W * R * R
                max_lcm = max(max_lcm, value)
                checks["denominator_pairs"] += 1
        for n in range(1, 2 * R + 5):
            source = sum((lam[d] for d in range(1, R + 1) if n % d == 0), F(0))
            if gcd(n, W) == 1:
                source = F(0)
            spectral = sum((v * lattice.ramanujan(q, n, mu) for q, v in coeff.items()), F(0))
            assert source == spectral
            checks["direct_source_samples"] += 1
        mass = spectral_mass(coeff, lattice.prime_divisors)
        bound = F(259375, 6144) * W * W * R**3
        assert 0 <= mass < bound
        checks["universal_mass_bounds"] += 1
        U = sum((abs(v) for v in merged.values()), F(0))
        V = sum((ell * abs(v) for ell, v in merged.items()), F(0))
        row = {"R": R, "W": W, "active_denominators": len(coeff),
               "maximum_actual_lcm": max_lcm, "universal_lcm_bound": W * R * R,
               "exact_spectral_mass": rat(mass), "universal_mass_upper": rat(bound),
               "U": rat(U), "V": rat(V), "coefficients": {str(q): rat(v) for q, v in sorted(coeff.items())}}
        if (R, W) in old_rows:
            old = old_rows[R, W]
            X = old["X"]
            assert U == F(old["U_W"]) and V == F(old["V_W"])
            E = F(old["actual_closed_integer_energy_exact"])
            continuous, integer = rational_payment(X, R, W, mass, U, V)
            assert E <= integer
            old_cont = F(old["continuous_squared_fee_upper"])
            old_int = F(old["closed_integer_squared_fee_upper"])
            row["frozen_window"] = {
                "X": X, "actual_energy_exact": rat(E),
                "actual_energy": old["actual_closed_integer_energy"],
                "old_continuous_upper": rat(old_cont), "new_continuous_upper": rat(continuous),
                "old_closed_integer_upper": rat(old_int), "new_closed_integer_upper": rat(integer),
                "continuous_fee_ratio_new_over_old": rat(continuous / old_cont) if old_cont else "both_zero",
                "new_bound_is_smaller": continuous <= old_cont,
                "source_values_recomputed": False,
            }
            checks["frozen_energy_bindings"] += 1
            checks["closed_integer_payments"] += 1
        rows.append(row)

    assert F(3125, 512) * F(83, 12) == F(259375, 6144)
    assert F(259375, 49152) < 6
    r, w = F(3, 4), F(1, 16)
    family_exponents = {
        "continuous_X_term": 2*w + 3*r - 3,
        "continuous_spacing_term": 3*w + 5*r - 4,
        "integer_U_squared": 2*r + 2*w - 3,
        "integer_V_derivative_squared": 4*r + 4*w - 5,
        "integer_closed_endpoint_squared": 4*r + 4*w - 4,
        "original_background_squared": 5*r - 4,
    }
    assert max(family_exponents.values()) == F(-1, 16)
    assert F(25, 4) > 6 and F(49, 16) > 3
    assert 2 + F(27, 2)*F(7, 4) + F(9, 8) < 27
    result = {
        "schema": "joint_wheel_frequency_payment_v1", "status": "PASS_EXACT_RATIONAL",
        "arithmetic": "fractions.Fraction; no floating point acceptance",
        "checks": checks, "cost": cost, "rows": rows,
        "constants": {"C0": "3125/512", "mass_constant": "259375/6144",
                      "continuous_constant": "259375/49152 < 6",
                      "spacing": "1/(W R^2)"},
        "polynomial_family": {"r": rat(r), "w": rat(w),
            "squared_exponents": {key: rat(value) for key, value in family_exponents.items()},
            "bad_root_constant": 27, "original_background_root_constant": 27,
            "total_root_constant": 54, "total_squared_constant": 2916,
            "small_prime_threshold": "log(X)/80", "all_fixed_p_in": "0 < p <= 2"},
        "dependencies": {
            "arithmetic/composite_blocks.py": hashlib.sha256((previous / "arithmetic/composite_blocks.py").read_bytes()).hexdigest(),
            "arithmetic/composite_blocks_certificate.json": hashlib.sha256(old_certificate_path.read_bytes()).hexdigest(),
            "previous/riemann_lattice_fifth_diagonal_gaussian_limits_20261203/arithmetic/sieve_lattice.py": hashlib.sha256((old16 / "arithmetic/sieve_lattice.py").read_bytes()).hexdigest(),
            "previous/riemann_lattice_fifth_diagonal_gaussian_limits_20261203/previous/riemann_divisor_gram_critical_height_20261201/arithmetic/certify_divisor_projection.py": hashlib.sha256((old15 / "arithmetic/certify_divisor_projection.py").read_bytes()).hexdigest(),
        },
        "scope": "Exact joint coefficients; finite complete coefficient identities and denominator-pair coverage; six inherited actual composite energies bounded by new payments. No new prime-log G observations.",
    }
    payload = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    args.output.write_text(payload, encoding="utf-8")
    print(json.dumps({"status": result["status"], "sha256": hashlib.sha256(payload.encode()).hexdigest(),
                      "checks": checks, "cost": cost,
                      "window_ratios": [{"R": r["R"], "W": r["W"],
                                         "ratio": r["frozen_window"]["continuous_fee_ratio_new_over_old"]}
                                        for r in rows if "frozen_window" in r]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
