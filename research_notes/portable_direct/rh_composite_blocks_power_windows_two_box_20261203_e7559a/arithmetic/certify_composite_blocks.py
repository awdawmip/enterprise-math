#!/usr/bin/env python3
"""Bounded exact checks for complete composite blocks; no new prime logs."""

import argparse
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import importlib.util
import json
from math import gcd, lcm
from pathlib import Path
import sys

from composite_blocks import (
    divisors, restriction_coefficients, rational_budgets,
    omega, prefix, observation, source_diagonal_at, background_Z,
)

sys.dont_write_bytecode = True
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rat(v):
    v = F(v)
    return f"{v.numerator}/{v.denominator}"


def interval(v, digits=32):
    v = F(v)
    scale = 10 ** digits
    lo = v.numerator * scale // v.denominator
    hi = -((-v.numerator * scale) // v.denominator)

    def fmt(n):
        sign = "-" if n < 0 else ""
        n = abs(n)
        return f"{sign}{n // scale}.{n % scale:0{digits}d}"

    return {"lo": fmt(lo), "hi": fmt(hi)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", required=True, type=Path,
                        help="Frozen Round 16 package directory")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("composite_blocks_certificate.json"))
    args = parser.parse_args()
    lattice_path = args.previous / "arithmetic/sieve_lattice.py"
    lattice = load("round16_lattice_for_composite_blocks", lattice_path)
    round15_path = args.previous / "previous/riemann_divisor_gram_critical_height_20261201"
    old = lattice.load_previous(round15_path)
    primitive_path = round15_path / "arithmetic/certify_divisor_projection.py"

    R_values = [2, 3, 5, 6, 10, 16, 30, 32, 64]
    mu, phi = old.sieve_mu_phi(max(R_values))
    weights = {R: lattice.weights(R, mu, phi) for R in R_values}
    checks = {"zero_means": 0, "restriction_identities": 0,
              "low_denominators_cancelled": 0, "merged_means": 0,
              "scaled_background_endpoints": 0,
              "direct_source_endpoints": 0, "integer_energy_budgets": 0,
              "direct_unordered_gram_pairs": 0}

    @lru_cache(None)
    def ram(q, n):
        return lattice.ramanujan(q, n, mu)

    restrictions = []
    for R in R_values:
        lam = weights[R]
        for a in (2, 3, 5, 6, 10, 15, 30):
            if a > R:
                continue
            mean = sum((lam[d] / lcm(d, a) for d in range(1, R + 1)), F(0))
            assert mean == 0
            checks["zero_means"] += 1
            coeff = restriction_coefficients(R, a, mu, phi)
            for q in range(1, R // a + 1):
                assert coeff[q] == 0
                checks["low_denominators_cancelled"] += 1
            for m in range(1, 2 * R + 4):
                direct = sum((lam[d] for d in range(1, R + 1) if a * m % d == 0), F(0))
                spectral = sum((coeff[q] * ram(q, m) for q in range(1, R + 1)), F(0))
                assert direct == spectral
                checks["restriction_identities"] += 1
            restrictions.append({"R": R, "a": a,
                                 "nonzero_denominators": sum(v != 0 for v in coeff),
                                 "coefficient_sha256": hashlib.sha256(
                                     "\n".join(rat(v) for v in coeff).encode()).hexdigest()})

    settings = [(8, 2, 2), (16, 3, 2), (32, 6, 6),
                (64, 16, 6), (128, 32, 30), (256, 64, 30)]
    rows = []
    nodes = source_positions = divisor_updates = 0
    for X, R, wheel in settings:
        assert 1 < wheel <= R < X and mu[wheel] != 0
        lam = weights[R]
        limit = 8 * X
        L = [F(0)] * (limit + 1)
        for d in range(1, R + 1):
            for n in range(d, limit + 1, d):
                L[n] += lam[d]
                divisor_updates += 1
        bad = [F(0)] + [L[n] if gcd(n, wheel) > 1 else F(0)
                          for n in range(1, limit + 1)]
        p0, p1 = prefix(bad), prefix(bad, 1)
        squares = [v * v for v in bad]
        q0, q1, q2 = prefix(squares), prefix(squares, 1), prefix(squares, 2)
        harmonic = prefix([F(0)] + [F(1)] * limit, 1)
        budget = rational_budgets(X, R, wheel, lam, mu, phi, lattice.prime_divisors)
        merged = budget["merged"]
        assert sum((v / ell for ell, v in merged.items()), F(0)) == 0
        checks["merged_means"] += 1
        E = D = F(0)
        for x in range(X, 2 * X + 1):
            value = observation(x, p0, p1)
            E += value * value / (x * x)
            D += source_diagonal_at(x, q0, q1, q2) / (x * x)
            nodes += 1
        assert E >= 0 and D >= 0
        assert E <= budget["integer_upper"]
        checks["integer_energy_budgets"] += 1
        for x in (X, 2 * X):
            value = observation(x, p0, p1)
            scaled = sum((v * background_Z(F(x, ell), harmonic)
                          for ell, v in merged.items()), F(0))
            direct = sum((bad[n] * omega(x, n) for n in range(X + 1, 8 * X)), F(0))
            assert value == scaled == direct
            checks["scaled_background_endpoints"] += 1
            checks["direct_source_endpoints"] += 1

        active_bad = [n for n in range(X + 1, 8 * X) if gcd(n, wheel) > 1]
        source_positions += len(active_bad)
        if (X, R, wheel) == (16, 3, 2):
            vectors = [[bad[n] * omega(x, n) / x for x in range(X, 2 * X + 1)]
                       for n in active_bad]
            direct_D = sum((sum((v * v for v in vector), F(0)) for vector in vectors), F(0))
            direct_C = F(0)
            for i, first in enumerate(vectors):
                for second in vectors[i + 1:]:
                    direct_C += 2 * sum((v * w for v, w in zip(first, second)), F(0))
                    checks["direct_unordered_gram_pairs"] += 1
            assert direct_D == D and direct_C == E - D
        C = E - D
        rows.append({
            "X": X, "R": R, "W": wheel,
            "coprime_fraction": rat(F(phi[wheel], wheel)),
            "active_composite_source_positions": len(active_bad),
            "closed_integer_nodes": X + 1,
            "restriction_spectral_masses": {str(a): rat(v) for a, v in budget["masses"].items()},
            "merged_lcm_terms": len(merged), "U_W": rat(budget["U"]), "V_W": rat(budget["V"]),
            "continuous_squared_fee_upper": rat(budget["continuous_upper"]),
            "closed_integer_squared_fee_upper": rat(budget["integer_upper"]),
            "actual_closed_integer_energy_exact": rat(E),
            "actual_closed_integer_diagonal_exact": rat(D),
            "actual_closed_integer_off_diagonal_exact": rat(C),
            "actual_closed_integer_energy": interval(E),
            "actual_closed_integer_diagonal": interval(D),
            "actual_closed_integer_off_diagonal": interval(C),
            "off_diagonal_nonpositive": C <= 0,
            "status": "PASS_EXACT_RATIONAL",
        })

    # Pure rational checks of the universal wheel coefficient.
    assert F(16, 6) < 4
    assert F(7, 8) * F(10, 3) ** 2 == F(175, 18) < 10
    result = {
        "schema": "complete_composite_source_blocks_v1",
        "status": "PASS_EXACT_RATIONAL",
        "arithmetic": "fractions.Fraction; no floating point acceptance",
        "dependencies": {
            "round16_sieve_lattice_sha256": hashlib.sha256(lattice_path.read_bytes()).hexdigest(),
            "round15_divisor_primitive_sha256": hashlib.sha256(primitive_path.read_bytes()).hexdigest(),
        },
        "constants": {"universal_wheel_coefficient": "175/18 < 10",
                      "continuous_pi_replacement": "pi^2/80 < 1/8"},
        "checks": checks,
        "cost": {"mu_phi_sieve_limit": max(R_values), "coefficient_sets": len(R_values),
                 "new_prime_logarithms": 0, "new_G_queries": 0, "new_zero_queries": 0,
                 "ordinary_prime_sieves": 0, "archived_main_programs_executed": 0,
                 "maximum_complete_integer_source_prefix": max(8 * X for X, _, _ in settings),
                 "complete_divisor_source_updates": divisor_updates,
                 "active_composite_source_occurrences": source_positions,
                 "closed_integer_observation_occurrences": nodes},
        "restriction_cases": restrictions,
        "rows": rows,
        "scope": "Actual rational divisor weights on complete composite source blocks. Discrete Gram examples; no actual prime-log G observations, no continuous finite-energy value claimed.",
    }
    payload = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    args.output.write_text(payload, encoding="utf-8")
    print(json.dumps({"status": result["status"],
                      "sha256": hashlib.sha256(payload.encode()).hexdigest(),
                      "checks": checks, "cost": result["cost"],
                      "last": {key: rows[-1][key] for key in (
                          "X", "R", "W", "actual_closed_integer_energy",
                          "actual_closed_integer_diagonal", "actual_closed_integer_off_diagonal")}},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()

