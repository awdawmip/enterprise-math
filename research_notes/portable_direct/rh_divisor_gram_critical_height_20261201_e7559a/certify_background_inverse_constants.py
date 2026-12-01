#!/usr/bin/env python3
"""Exact constants supporting BACKGROUND_AND_INVERSE_WITNESSES.md.

This is a finite rational certificate. It computes no prime or zeta-zero data.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib
import json


def exp_lower(q, degree=40):
    return sum((F(q)**j / factorial(j) for j in range(degree + 1)), F(0))


def main():
    variation_terms = [F(2), F(3, 2), F(1, 4), F(3, 2), F(3, 4)]
    variation = sum(variation_terms)
    assert variation == 6
    bernoulli_factor = F(1, 2) * F(1, 6)
    assert variation * bernoulli_factor == F(1, 2)
    window_square_factor = F(1, 4) * (1-F(1, 8)) / 3
    assert window_square_factor == F(7, 96)
    assert exp_lower(9) > 4000
    assert exp_lower(6) > 200
    t0 = 4000
    logH_upper_slack = F(t0, 12) - F(3, 2)*9 - 6
    derivative_lower = F(1, 12) - F(3, 2*t0)
    assert logH_upper_slack > 0 and derivative_lower > 0
    inverse1_ratio = F(200**4 * 3**6, 10**12)
    assert inverse1_ratio == F(729, 625) > 1
    L_ratio = F(1, 4) - F(1, 200)
    assert L_ratio == F(49, 200) > F(1, 5)
    assert L_ratio * (5 * 10**24) >= 10**24
    assert F(1, 5) > F(1, 8)
    assert -F(1, 50) + F(1, 2)*F(1, 25) == 0
    out = {
        "schema": "EM_BACKGROUND_INVERSE_CONSTANTS_V1",
        "status": "PASS",
        "arithmetic": "Python integers and fractions.Fraction",
        "background": {
            "derivative_total_variation_times_y": str(variation),
            "variation_terms_times_y": [str(v) for v in variation_terms],
            "periodic_B2_factor": str(bernoulli_factor),
            "K_bound_times_y": "1/2",
            "window_root_error_square_coefficient": str(window_square_factor),
        },
        "inverse_log6": {
            "assumption": "log x >= 4000 and G(x) <= sqrt(x)/50",
            "zero_height_upper": "200 x^(1/4) (log x)^(3/2)",
            "logH_upper_slack_at_4000": str(logH_upper_slack),
            "slack_derivative_lower": str(derivative_lower),
            "forward_range_over_x_lower": str(inverse1_ratio),
        },
        "inverse_VK": {
            "assumption": "log x >= 5*10^24 and G(x) <= sqrt(x)/50",
            "zero_height_upper": "x^(1/4) exp(-(log x/log log x)^(1/3)/200)",
            "logH_over_logx_lower": str(L_ratio),
            "V_over_W_strict_lower": "1/2",
            "no_actual_counterexample_claimed": True,
        },
        "log_upper_proofs": [
            {"bound": 9, "argument": 4000, "positive_Taylor_degree": 40},
            {"bound": 6, "argument": 200, "positive_Taylor_degree": 40},
        ],
        "costs": {"new_prime_sieves": 0, "new_prime_queries": 0,
                  "new_zeta_zero_evaluations": 0, "finite_Taylor_polynomials": 2},
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "status_boundary": "Finite constant verification; written proof supplies infinite-domain claims; no formal Result or independent Review",
    }
    target = Path(__file__).with_name("background_inverse_certificate.json")
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "forward_ratio": str(inverse1_ratio),
                      "K_bound_times_y": "1/2"}))


if __name__ == "__main__":
    main()
