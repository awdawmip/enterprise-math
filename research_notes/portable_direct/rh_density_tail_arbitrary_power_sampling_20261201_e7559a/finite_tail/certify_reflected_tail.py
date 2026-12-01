#!/usr/bin/env python3
"""Exact rational payments for the reflection-improved fixed-kernel tail.

Reuses the preceding finite-height certificate at its recorded scope.  This
script certifies constants and the overlap of intervals; the analytic pairing
argument is proved in REFLECTED_ZERO_TAIL.md.  No zero or prime is reevaluated.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def enclosure(q: F, digits: int = 50) -> dict[str, str]:
    scale = 10**digits
    z = q * scale
    lo = z.numerator // z.denominator
    hi = -((-z.numerator) // z.denominator)

    def decimal(n: int) -> str:
        sign = "-" if n < 0 else ""
        s = str(abs(n)).rjust(digits + 1, "0")
        return sign + s[:-digits] + "." + s[-digits:]

    return {"rational": str(q), "lower": decimal(lo), "upper": decimal(hi)}


def exp_interval(z: F, degree: int) -> tuple[F, F]:
    # Same finite Taylor/geometric-remainder primitive as round 12.
    assert z >= 0 and F(degree + 2) > z
    term = total = F(1)
    for j in range(1, degree + 1):
        term *= z / j
        total += term
    first_omitted = term * z / (degree + 1)
    return total, total + first_omitted / (1 - z / (degree + 2))


def atan_interval(z: F, terms: int) -> tuple[F, F]:
    assert 0 < z < 1 and terms >= 1
    total = sum(((-1) ** j * z ** (2*j + 1) / (2*j + 1)
                 for j in range(terms)), F(0))
    next_partial = total + (-1)**terms * z**(2*terms + 1)/(2*terms + 1)
    return min(total, next_partial), max(total, next_partial)


def main() -> None:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--prior-certificate", type=Path, required=True)
    parser.add_argument("--inputs", type=Path, default=here / "reflected_tail_inputs.json")
    parser.add_argument("--output", type=Path, default=here / "reflected_tail_certificate.json")
    args = parser.parse_args()
    inp = json.loads(args.inputs.read_text())
    prior_sha = sha256(args.prior_certificate)
    assert prior_sha == inp["prior_finite_height_certificate_sha256"]
    prior = json.loads(args.prior_certificate.read_text())
    assert prior["status"] == "PASS"
    assert prior["conclusion"]["kernel_ratio"] == "2"
    delta = F(inp["delta_lower"])
    assert delta == F(prior["delta_lower"]["rational"])

    H = inp["verified_RH_height_used"]
    assert H <= inp["verified_RH_height_published"]
    s2 = F(inp["sqrt2_upper"])
    assert s2 > 0 and s2*s2 > 2
    terms = inp["arctangent_terms"]
    a5 = atan_interval(F(1,5), terms)
    a239 = atan_interval(F(1,239), terms)
    pi_lower = 16*a5[0] - 4*a239[1]
    assert pi_lower > F(inp["pi_lower"])

    degree = inp["exponential_polynomial_degree"]
    logH = F(inp["log_height_upper"])
    log2pi = F(inp["log_two_pi_lower"])
    eH = exp_interval(logH, degree)
    e2pi = exp_interval(log2pi, degree)
    assert eH[0] > H
    assert e2pi[1] < 2*F(inp["pi_lower"])
    tail_main = (logH-log2pi+1)/(F(inp["pi_lower"])*H)
    tail_remainder = (F(58,25)*logH+F(1733,250))/H**2
    R = tail_main + tail_remainder

    stage = inp["new_interval"]
    left, right = stage["x_lower"], stage["x_upper"]
    L, U = stage["sqrt_x_lower"], stage["sqrt_x_upper"]
    assert L**2 <= left <= right <= U**2
    assert L > stage["theta_threshold_strict"]
    logL = F(stage["log_sqrt_x_lower"])
    eL = exp_interval(logL, degree)
    assert eL[1] < L
    epsilon = F(stage["theta_eta"])/logL**stage["theta_log_power"]
    square_payment = 2*s2*epsilon
    old_low_payment = 4*s2*R
    reflected_low_payment = s2*R/(6*H**2)
    reflected_high_payment = (6*U+F(3,L))*R
    background = F(2,L)
    simple_margin = delta-square_payment-old_low_payment-reflected_high_payment-background
    refined_margin = delta-square_payment-reflected_low_payment-reflected_high_payment-background
    target = F(stage["target_normalized_lower"])
    assert simple_margin > target
    assert refined_margin > simple_margin

    old_interval = prior["conclusion"]["all_real_x_in"]
    assert old_interval[0] == 1
    assert left <= old_interval[1] < right
    assert F(prior["conclusion"]["strict_G_over_sqrt_x_lower"]) >= target
    cert = {
        "schema": "EM_REFLECTED_ZERO_TAIL_CERTIFICATE_V1",
        "status": "PASS",
        "date": inp["date"],
        "scope": "Analytic all-real-x theorem plus exact constant payments, same original a=2 kernel",
        "arithmetic": "Python int and fractions.Fraction; decimals rounded outwards",
        "inputs_sha256": sha256(args.inputs),
        "script_sha256": sha256(Path(__file__)),
        "prior_finite_height_certificate_sha256": prior_sha,
        "pi_lower_from_Machin": enclosure(pi_lower),
        "exponential_bounds": {
            "exp_log_height_lower": enclosure(eH[0]),
            "exp_log_two_pi_upper": enclosure(e2pi[1]),
            "exp_log_sqrt_x_lower_upper": enclosure(eL[1])
        },
        "zero_tail_main_upper": enclosure(tail_main),
        "zero_tail_remainder_upper": enclosure(tail_remainder),
        "zero_tail_upper": enclosure(R),
        "delta_lower": enclosure(delta),
        "new_interval": [left,right],
        "epsilon_upper": enclosure(epsilon),
        "payments": {
            "prime_square": enclosure(square_payment),
            "low_spectrum_round12_formula": enclosure(old_low_payment),
            "low_spectrum_reflected_formula": enclosure(reflected_low_payment),
            "high_spectrum_reflected_formula": enclosure(reflected_high_payment),
            "integer_background": enclosure(background)
        },
        "new_interval_normalized_lower_using_old_low_spectrum_bound": enclosure(simple_margin),
        "new_interval_normalized_lower_using_reflected_low_spectrum_bound": enclosure(refined_margin),
        "surplus_over_target": enclosure(refined_margin-target),
        "prior_interval_reused": old_interval,
        "conclusion": {
            "kernel_ratio": "2",
            "all_real_x_in": [1,right],
            "strict_G_over_sqrt_x_lower": str(target)
        },
        "costs": {
            "new_prime_sieves": 0,
            "new_prime_logarithms": 0,
            "new_zero_evaluations": 0,
            "prior_certificate_programs_executed": 0,
            "arctangent_series": 2,
            "terms_each_arctangent": terms,
            "exponential_polynomials": 3,
            "degree_each_exponential": degree
        },
        "formal_status": "Author branch calculation; no independent Review or formal Result"
    }
    args.output.write_text(json.dumps(cert,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status": cert["status"], "R_H_upper": cert["zero_tail_upper"]["upper"],
                      "new_interval_lower": cert["new_interval_normalized_lower_using_reflected_low_spectrum_bound"]["lower"],
                      "conclusion": cert["conclusion"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
