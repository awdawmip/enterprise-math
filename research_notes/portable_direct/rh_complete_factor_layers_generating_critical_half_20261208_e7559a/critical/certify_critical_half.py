"""Exact new algebra for the critical-cutoff proof; no predecessor execution."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path


def mu(n: int) -> int:
    rem, sign = n, 1
    for p in range(2, isqrt(n) + 1):
        if rem % p:
            continue
        rem //= p
        sign = -sign
        if rem % p == 0:
            return 0
    return -sign if rem > 1 else sign


def make_certificate() -> dict:
    phi = {n: sum(gcd(k, n) == 1 for k in range(1, n + 1))
           for n in range(1, 31)}
    weights = {n: F(mu(n)**2, phi[n]) for n in range(1, 31)}

    def h(y: int, d: int = 1) -> F:
        return sum((weights[n] for n in range(1, y + 1)
                    if gcd(n, d) == 1), F())

    # Construct the inverse from local geometric coefficients, independently
    # of the direct coprimality predicate.
    inverse_terms = []
    p3, e3 = 1, 0
    while p3 <= 30:
        p5, e5 = 1, 0
        while p3*p5 <= 30:
            inverse_terms.append((p3*p5, F(-1, 2)**e3 * F(-1, 4)**e5))
            p5 *= 5
            e5 += 1
        p3 *= 3
        e3 += 1
    inverse_terms.sort()
    inverse = sum((coef*h(30//m) for m, coef in inverse_terms), F())
    direct = h(30, 15)
    assert direct == inverse == F(160733, 55440)
    assert [m for m, _ in inverse_terms] == [1, 3, 5, 9, 15, 25, 27]
    compressed = h(30)-h(10)/2-h(6)/4+h(3)/4+h(2)/8-h(1)/16
    assert compressed == direct

    rows = []
    for alpha, expected_const, expected_logs in [
        ((F(1, 5), F(7, 20), F(9, 20)), -2, [1, 1, 1]),
        ((F(1, 10), F(1, 5), F(7, 10)), 0, [0, 0, 0]),
    ]:
        active, constant, log_coefficients = [], 0, [0]*3
        for size in range(4):
            for subset in combinations(range(3), size):
                if sum((alpha[i] for i in subset), F()) < F(1, 2):
                    active.append(list(subset))
                    sign = (-1)**size
                    constant += sign
                    for i in subset:
                        log_coefficients[i] -= sign
        assert constant == expected_const and log_coefficients == expected_logs
        leading = F(constant, 2) + sum(
            (alpha[i]*log_coefficients[i] for i in range(3)), F())
        assert leading == 0
        rows.append({"alpha": list(map(str, alpha)), "active": active,
                     "constant_coefficient": constant,
                     "factor_log_coefficients": log_coefficients,
                     "critical_log_X_coefficient": str(leading)})

    # Represent each logarithmic integral by (rational, coefficient of log2).
    poly = {0: F(-4), 1: F(12), 2: F(-9), 3: F(2)}
    psi_mass = 1 + sum((c*F(2**(k+1)-1, k+1)
                       for k, c in poly.items()), F())
    psi_log_constant = -1 + sum(
        (-c*F(2**(k+1)-1, (k+1)**2) for k, c in poly.items()), F())
    psi_log_s = sum((c*F(2**(k+1), k+1) for k, c in poly.items()), F())
    assert psi_mass == F(3, 2)
    assert (psi_log_constant, psi_log_s) == (F(-7, 8), F())
    chi_mass = psi_mass/2
    chi_log_constant = psi_log_constant/2
    chi_log_s = psi_log_s/2 + psi_mass/2
    assert chi_mass == F(3, 4)
    assert (chi_log_constant, chi_log_s) == (F(-7, 16), F(3, 4))

    # integral chi*p1 has coordinates (s*cS, s, s^2).
    integrated_p1 = (2*chi_mass,
                     chi_mass-chi_log_constant,
                     -F(5, 2)*chi_mass-chi_log_s)
    assert integrated_p1 == (F(3, 2), F(19, 16), F(-21, 8))
    exp_lower = 1 + F(3, 4) + F(3, 4)**2/2
    assert exp_lower == F(65, 32) > 2
    point_bracket_lower = 2*1 + 1 - F(7, 2)*F(3, 4)
    mixed_bracket_lower = F(3, 2)*1 + F(19, 16) - F(21, 8)*F(3, 4)
    assert point_bracket_lower == F(3, 8)
    assert mixed_bracket_lower == F(23, 32)
    log2_lower = 2*(F(1, 3)+F(1, 3)**3/3)
    pi_lower = 4*sum((F((-1)**k, 2*k+1) for k in range(8)), F())
    assert log2_lower == F(56, 81) > F(69, 100)
    assert pi_lower > 3
    mixed_coefficient_lower = F(23, 96)*9*F(69, 100)**2
    assert mixed_coefficient_lower == F(985527, 960000) > 1

    return {
        "schema": "CRITICAL_HALF_EXACT_ALGEBRA_V1",
        "scope": "Finite new algebra only; asymptotic theorem is the written proof",
        "local_inverse": {
            "d": 15, "y": 30, "direct": str(direct), "inverse": str(inverse),
            "terms": [{"m": m, "coefficient": str(c)} for m, c in inverse_terms]},
        "critical_subset_rows": rows,
        "outer_window": {
            "psi_mass": str(psi_mass),
            "psi_log": [str(psi_log_constant), str(psi_log_s)],
            "chi_mass": str(chi_mass),
            "chi_log": [str(chi_log_constant), str(chi_log_s)],
            "integrated_p1_coordinates_s_cs_s_s_squared": list(map(str, integrated_p1))},
        "strict_sign_payments": {
            "exp_3_over_4_lower": str(exp_lower),
            "assumed_predecessor_cs_strict_lower": "1",
            "point_bracket_strict_lower": str(point_bracket_lower),
            "mixed_bracket_strict_lower": str(mixed_bracket_lower),
            "log2_strict_lower": str(log2_lower),
            "pi_strict_lower": str(pi_lower),
            "mixed_coefficient_strict_lower": str(mixed_coefficient_lower)},
        "result": "PASS",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = json.dumps(make_certificate(), ensure_ascii=False, sort_keys=True, indent=2)+"\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
