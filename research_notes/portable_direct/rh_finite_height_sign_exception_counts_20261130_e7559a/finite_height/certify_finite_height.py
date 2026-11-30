#!/usr/bin/env python3
"""Exact rational payments for the finite-height sign transfer theorem.

This program checks constants, not the published finite-height RH computation.
It never evaluates a zeta zero, a prime source, or a thickness exponential.
The analytic transfer is proved in FINITE_HEIGHT_SIGN_TRANSFER.md.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fixed_decimal(n: int, digits: int) -> str:
    sign = "-" if n < 0 else ""
    s = str(abs(n)).rjust(digits + 1, "0")
    return sign + s[:-digits] + "." + s[-digits:]


def enclosure(q: F, digits: int = 40) -> dict:
    scaled = q * 10**digits
    lo = scaled.numerator // scaled.denominator
    hi = -((-scaled.numerator) // scaled.denominator)
    return {
        "rational": str(q),
        "lower": fixed_decimal(lo, digits),
        "upper": fixed_decimal(hi, digits),
    }


def exp_interval(z: F, degree: int) -> tuple[F, F]:
    """Positive Taylor series and a geometric majorant for its remainder."""
    assert z >= 0 and F(degree + 2) > z
    term = F(1)
    total = term
    for j in range(1, degree + 1):
        term *= z / j
        total += term
    first_omitted = term * z / (degree + 1)
    remainder = first_omitted / (1 - z / (degree + 2))
    return total, total + remainder


def atan_interval(z: F, terms: int) -> tuple[F, F]:
    """Alternating arctangent series with its first omitted term."""
    assert 0 < z < 1 and terms >= 1
    total = sum(((-1) ** j * z ** (2 * j + 1) / (2 * j + 1)
                 for j in range(terms)), F(0))
    next_partial = total + (-1) ** terms * z ** (2 * terms + 1) / (2 * terms + 1)
    return min(total, next_partial), max(total, next_partial)


def main() -> None:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--prior-certificate", type=Path, required=True)
    parser.add_argument("--continuous-certificate", type=Path, required=True)
    parser.add_argument("--ratio-certificate", type=Path, required=True)
    parser.add_argument("--inputs", type=Path, default=here / "finite_height_inputs.json")
    parser.add_argument("--output", type=Path, default=here / "finite_height_certificate.json")
    args = parser.parse_args()
    inp = json.loads(args.inputs.read_text())
    prior_sha = sha256(args.prior_certificate)
    assert prior_sha == inp["prior_certificate_sha256"]
    prior = json.loads(args.prior_certificate.read_text())
    assert prior["status"] == "PASS"
    delta = F(prior["constants"]["strict_positive_margin"]["lower"])
    assert delta == F(inp["delta_lower"])

    s2 = F(inp["sqrt2_upper"])
    assert s2 > 0 and s2 * s2 > 2
    terms = inp["arctan_terms"]
    a5 = atan_interval(F(1, 5), terms)
    a239 = atan_interval(F(1, 239), terms)
    pi_lower = 16 * a5[0] - 4 * a239[1]
    assert pi_lower > F(inp["pi_lower"])

    degree = inp["exponential_polynomial_degree"]
    H = inp["verified_RH_height_used"]
    assert H <= inp["verified_RH_height_published"]
    exp_checks = []
    e29 = exp_interval(F(inp["log_height_upper"]), degree)
    assert e29[0] > H
    exp_checks.append({"argument": inp["log_height_upper"],
                       "purpose": "log H < 29", "lower": enclosure(e29[0])})
    e18 = exp_interval(F(inp["log_two_pi_lower"]), degree)
    assert e18[1] < 2 * F(inp["pi_lower"])
    exp_checks.append({"argument": inp["log_two_pi_lower"],
                       "purpose": "log(2 pi) > 9/5", "upper": enclosure(e18[1])})

    # Rosser: |N(t)-F(t)| <= .137 log t + .443 log log t + 1.588.
    # Since log log t <= log t for t >= H, integrate .58 log t + 1.588.
    tail_main_upper = ((F(inp["log_height_upper"]) - F(inp["log_two_pi_lower"]) + 1)
                       / (F(inp["pi_lower"]) * H))
    tail_remainder_upper = (F(58, 25) * F(inp["log_height_upper"]) + F(1733, 250)) / H**2
    tail_upper = tail_main_upper + tail_remainder_upper
    R = F(inp["zero_tail_upper"])
    assert tail_upper < R

    stages = []
    target = F(inp["target_ratio_lower"])
    for stage in inp["stages"]:
        left, right = stage["x_lower"], stage["x_upper"]
        root_lower, root_upper = stage["sqrt_x_lower"], stage["sqrt_x_upper"]
        assert root_lower**2 <= left <= right <= root_upper**2
        assert root_lower > stage["theta_threshold_strict"]
        log_lower = F(stage["log_sqrt_x_lower"])
        exp_bound = exp_interval(log_lower, degree)
        assert exp_bound[1] < root_lower
        exp_checks.append({"argument": stage["log_sqrt_x_lower"],
                           "purpose": f"log(sqrt x) lower bound on {stage['name']}",
                           "upper": enclosure(exp_bound[1])})
        epsilon = F(stage["theta_eta"]) / log_lower**stage["theta_log_power"]
        square_payment = 2 * s2 * epsilon
        low_zero_payment = 4 * s2 * R
        high_zero_payment = 12 * root_upper * R
        background_payment = F(2, root_lower)
        margin = delta - square_payment - low_zero_payment - high_zero_payment - background_payment
        assert margin > target
        stages.append({
            "name": stage["name"],
            "real_x_interval": [left, right],
            "epsilon_upper": enclosure(epsilon),
            "square_payment_upper": enclosure(square_payment),
            "low_zero_payment_upper": enclosure(low_zero_payment),
            "high_zero_payment_upper": enclosure(high_zero_payment),
            "background_payment_upper": enclosure(background_payment),
            "normalized_G_lower": enclosure(margin),
            "surplus_over_target": enclosure(margin - target),
        })
    assert inp["stages"][0]["x_upper"] == inp["stages"][1]["x_lower"]

    # Read the current finite-source certificate without executing its program.
    continuous_sha = sha256(args.continuous_certificate)
    assert continuous_sha == inp["continuous_certificate_sha256"]
    continuous = json.loads(args.continuous_certificate.read_text())
    assert continuous["status"] == "PASS"
    initial_interval = [F(v) for v in continuous["real_interval"]]
    initial_margin = F(continuous["global_minimum_G_over_sqrt_x"]["lower"])
    assert initial_interval == [F(1), F(8192)] and initial_margin > target
    bridge_inp = inp["finite_bridge"]
    bridge = continuous["prime_square_bridge"]
    bridge_interval = [F(v) for v in bridge["real_interval"]]
    assert bridge_interval == [F(bridge_inp["x_lower"]), F(bridge_inp["x_upper"])]
    assert initial_interval[1] == bridge_interval[0]
    assert bridge_interval[1] == inp["stages"][0]["x_lower"]
    q2_lower = F(bridge["minimum_Q2_over_sqrt_x"]["lower"])
    assert q2_lower > F(bridge_inp["Q2_normalized_lower"])
    ct_upper = F(prior["constants"]["exact_spectral_coefficient_mass"]["upper"])
    assert ct_upper < F(bridge_inp["C_T_upper"])
    b_root_lower = bridge_inp["sqrt_x_lower_strict"]
    b_root_upper = bridge_inp["sqrt_x_upper"]
    assert b_root_lower**2 < bridge_interval[0]
    assert bridge_interval[1] <= b_root_upper**2
    bridge_tail = (4 * s2 + 12 * b_root_upper) * R
    assert bridge_tail < F(bridge_inp["spectral_tail_payment_upper"])
    bridge_margin = (F(bridge_inp["Q2_normalized_lower"]) - F(bridge_inp["C_T_upper"])
                     - F(2, b_root_lower) - F(bridge_inp["spectral_tail_payment_upper"]))
    assert bridge_margin > F(bridge_inp["safe_normalized_G_lower"]) > target

    # A separate a=16 comparison; it does not replace the original a=2 kernel.
    ratio_sha = sha256(args.ratio_certificate)
    assert ratio_sha == inp["ratio_certificate_sha256"]
    ratio = json.loads(args.ratio_certificate.read_text())
    assert ratio["status"] == "PASS"
    row16, = [row for row in ratio["rows"] if row["a"] == "16"]
    a16 = inp["auxiliary_ratio_16"]
    a = F(a16["a"])
    root_a = F(4)
    assert root_a**2 == a
    assert a16["sqrt_x_lower"]**2 <= a16["x_lower"]
    assert a16["x_upper"] <= a16["sqrt_x_upper"]**2
    assert a16["log_sqrt_x_lower"] == inp["stages"][0]["log_sqrt_x_lower"]
    assert a16["sqrt_x_lower"] == inp["stages"][0]["sqrt_x_lower"]
    delta16 = F(row16["strict_margin"]["lower"])
    epsilon16 = F(a16["theta_eta"]) / F(a16["log_sqrt_x_lower"])**2
    low16 = 2 * a * root_a / (a - 1)
    high16 = 2 * a * (a + 1) / (a - 1)
    assert high16 == F(row16["unverified_zero_tail_coefficient"])
    assert F(row16["low_spectrum_tail_adjustment_coefficient"]["lower"]) <= low16
    assert low16 <= F(row16["low_spectrum_tail_adjustment_coefficient"]["upper"])
    square16 = 2 * root_a * epsilon16
    low_payment16 = low16 * R
    high_payment16 = high16 * a16["sqrt_x_upper"] * R
    background16 = F(2, a16["sqrt_x_lower"])
    margin16 = delta16 - square16 - low_payment16 - high_payment16 - background16
    assert margin16 > F(a16["target_normalized_G_lower"])

    cert = {
        "schema": "EM_FINITE_HEIGHT_SIGN_CERTIFICATE_V1",
        "date": inp["date"],
        "status": "PASS",
        "scope": "Exact constant payments for a continuous-real-parameter analytic theorem; no finite zero verification or prime source computation is rerun.",
        "arithmetic": "Python integers and fractions.Fraction only; decimal endpoints rounded outwards by integer division.",
        "inputs_sha256": sha256(args.inputs),
        "script_sha256": sha256(Path(__file__)),
        "prior_certificate_sha256": prior_sha,
        "continuous_certificate_sha256": continuous_sha,
        "ratio_certificate_sha256": ratio_sha,
        "delta_lower": enclosure(delta),
        "pi_lower_from_Machin": enclosure(pi_lower),
        "constant_exponential_series_checks": exp_checks,
        "zero_tail_main_upper": enclosure(tail_main_upper),
        "zero_tail_remainder_upper": enclosure(tail_remainder_upper),
        "zero_tail_upper_derived": enclosure(tail_upper),
        "zero_tail_upper_used": str(R),
        "stages": stages,
        "initial_finite_source_interval": {
            "real_x_interval": [str(v) for v in initial_interval],
            "normalized_G_lower_read": enclosure(initial_margin),
        },
        "prime_square_bridge": {
            "real_x_interval": [str(v) for v in bridge_interval],
            "Q2_normalized_lower_read": enclosure(q2_lower),
            "Q2_normalized_lower_used": bridge_inp["Q2_normalized_lower"],
            "C_T_upper_used": bridge_inp["C_T_upper"],
            "spectral_tail_upper_derived": enclosure(bridge_tail),
            "spectral_tail_upper_used": bridge_inp["spectral_tail_payment_upper"],
            "background_upper": enclosure(F(2, b_root_lower)),
            "normalized_G_lower": enclosure(bridge_margin),
            "safe_normalized_G_lower": bridge_inp["safe_normalized_G_lower"],
        },
        "conclusion": {
            "kernel_ratio": "2",
            "all_real_x_in": [1, inp["stages"][-1]["x_upper"]],
            "strict_G_over_sqrt_x_lower": str(target),
        },
        "auxiliary_ratio_16": {
            "kernel_ratio": "16",
            "scope": "Separate ratio-16 kernel; same road, support [x,256x].",
            "all_real_x_in": [a16["x_lower"], a16["x_upper"]],
            "delta_lower_read": enclosure(delta16),
            "square_payment_upper": enclosure(square16),
            "low_zero_payment_upper": enclosure(low_payment16),
            "high_zero_payment_upper": enclosure(high_payment16),
            "background_payment_upper": enclosure(background16),
            "normalized_G_lower": enclosure(margin16),
            "strict_G_over_sqrt_x_lower": a16["target_normalized_G_lower"],
        },
        "costs": {
            "constant_arctangent_series": 2,
            "terms_per_arctangent_series": terms,
            "constant_exponential_Taylor_polynomials": len(exp_checks),
            "degree_per_exponential_polynomial": degree,
            "new_prime_sieves": 0,
            "new_prime_logarithms": 0,
            "new_zeta_zero_evaluations": 0,
            "new_thickness_exponential_queries": 0,
            "old_certificate_programs_executed": 0,
            "current_other_branch_certificate_programs_executed": 0,
        },
        "formal_status": "Author exact-arithmetic verification. Not an independent Review or formal Result.",
    }
    args.output.write_text(json.dumps(cert, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": cert["status"], "conclusion": cert["conclusion"],
                      "stage_margin_lower": [s["normalized_G_lower"]["lower"] for s in stages],
                      "bridge_margin_lower": cert["prime_square_bridge"]["normalized_G_lower"]["lower"],
                      "ratio16_margin_lower": cert["auxiliary_ratio_16"]["normalized_G_lower"]["lower"],
                      "zero_tail_upper": cert["zero_tail_upper_derived"]["upper"]}, indent=2))


if __name__ == "__main__":
    main()
