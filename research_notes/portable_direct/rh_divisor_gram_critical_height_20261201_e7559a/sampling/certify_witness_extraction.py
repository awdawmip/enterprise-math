#!/usr/bin/env python3
"""Finite exact checks of the positive-average witness extractor.

The return test uses an explicitly synthetic piecewise-affine function with
the actual first box ratio 9/8. It is not a negative value of the prime G.
All decisions use Fraction enclosures. No old certificate is rerun.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from math import factorial
from pathlib import Path


def decimal(q: F, upper: bool, digits: int = 40) -> str:
    z = q * 10**digits
    v = -(-z.numerator // z.denominator) if upper else z.numerator // z.denominator
    sign = "-" if v < 0 else ""
    v = abs(v)
    a, b = divmod(v, 10**digits)
    return f"{sign}{a}.{b:0{digits}d}"


def interval(lo: F, hi: F) -> dict:
    assert lo <= hi
    return {"rational_bounds": [str(lo), str(hi)], "lower": decimal(lo, False), "upper": decimal(hi, True)}


def compact_interval(lo: F, hi: F) -> dict:
    assert lo <= hi
    return {"lower": decimal(lo, False), "upper": decimal(hi, True), "rounding": "Exact Fraction endpoints rounded outward"}


def log_interval(q: F, terms: int) -> tuple[F, F]:
    assert q >= 1
    z = (q - 1) / (q + 1)
    lower = 2 * sum((z**(2*j+1) / (2*j+1) for j in range(terms)), F(0))
    tail = 2 * z**(2*terms+1) / ((2*terms+1)*(1-z*z))
    return lower, lower + tail


def scale(value: tuple[F, F], c: F) -> tuple[F, F]:
    return (c*value[0], c*value[1]) if c >= 0 else (c*value[1], c*value[0])


def integral_interval(a: F, b: F, terms: int) -> tuple[F, F]:
    """Integral of (abs(t-1087)-48) dt/t on rational endpoints."""
    assert F(1024) <= a < b <= F(1152)
    cuts = sorted({a, b} | ({F(1087)} if a < 1087 < b else set()))
    lo = hi = F(0)
    for left, right in zip(cuts, cuts[1:]):
        if right <= 1087:
            A, C = F(1039), F(-1)
        else:
            A, C = F(-1135), F(1)
        term = scale(log_interval(right/left, terms), A)
        lo += term[0] + C*(right-left)
        hi += term[1] + C*(right-left)
    return lo, hi


def average_interval(a: F, b: F, tolerance: F) -> tuple[tuple[F, F], int]:
    terms = 1
    while True:
        mass = log_interval(b/a, terms)
        numerator = integral_interval(a, b, terms)
        if mass[0] > 0:
            quotients = [v / m for v in numerator for m in mass]
            bound = min(quotients), max(quotients)
            if bound[1] - bound[0] <= tolerance:
                return bound, terms
        terms *= 2


def witness_check() -> dict:
    a, b, B, L = F(1024), F(1152), F(12), F(1)
    assert b/a == F(9,8) and B >= 8*L
    root, root_terms = average_interval(a, b, B/4)
    assert root[1] <= -B
    depth = 0
    while (b-a)/2**depth > B/(8*L):
        depth += 1
    epsilon = B/(8*(depth+1))
    trace = []
    propagated = -B
    for level in range(depth):
        middle = (a+b)/2
        left, lterms = average_interval(a, middle, epsilon)
        right, rterms = average_interval(middle, b, epsilon)
        side = "left" if left[1] <= right[1] else "right"
        chosen = left if side == "left" else right
        assert chosen[1] <= propagated + epsilon
        propagated += epsilon
        trace.append({
            "level": level+1,
            "parent_interval": [str(a), str(b)],
            "left_average": interval(*left),
            "right_average": interval(*right),
            "left_log_terms": lterms,
            "right_log_terms": rterms,
            "chosen": side,
            "propagated_average_upper": str(propagated),
        })
        if side == "left":
            b = middle
        else:
            a = middle
    middle = (a+b)/2
    n = (middle + F(1,2)).numerator // (middle + F(1,2)).denominator
    value = F(abs(n-1087)-48)
    assert b-a <= B/(8*L)
    assert abs(F(n)-middle) <= F(1,2)
    assert value < -B/2
    return {
        "input_kind": "SYNTHETIC_PIECEWISE_AFFINE_NOT_PRIME_G",
        "function": "g(t)=abs(t-1087)-48",
        "box_ratio": "9/8",
        "root_interval": ["1024", "1152"],
        "B": str(B), "L": str(L),
        "root_average": interval(*root),
        "root_log_terms": root_terms,
        "depth": depth,
        "conditional_average_queries": 2*depth,
        "requested_absolute_width": str(epsilon),
        "trace": trace,
        "final_interval": [str(a), str(b)],
        "integer_witness": n,
        "exact_g_at_witness": str(value),
        "required_upper": str(-B/2),
        "status": "PASS",
    }


def bump_check(k: int) -> dict:
    assert k % 4 == 0
    X = 2**k
    M = 2 ** k.bit_length()
    assert X % M == 0
    h = X//M
    amplitude = F(2**(3*k//4), M)
    energy = [F(0), F(0)]
    zeros = 0
    for n in range(X, 2*X+1):
        if n == 2*X:
            value = F(0)
        else:
            i, t = divmod(n-X, h)
            u = F(t,h)
            value = (-1)**i * amplitude * 16*u*u*(1-u)*(1-u)
        if (n-X) % h == 0:
            assert value == 0
            zeros += 1
        if value:
            energy[value < 0] += value*value/(n*n)
    factor = F(2**(k//2), M*M)
    lower, upper = F(81,8192)*factor, 2*factor
    assert lower <= energy[0] <= upper and lower <= energy[1] <= upper
    return {
        "input_kind": "SYNTHETIC_MODULUS_COUNTERMODEL_NOT_PRIME_G",
        "k": k, "X": X, "tau": "3/4", "M": M, "gap": h,
        "zero_observed_nodes": zeros,
        "positive_integer_energy": compact_interval(energy[0], energy[0]),
        "negative_integer_energy": compact_interval(energy[1], energy[1]),
        "proved_common_lower": str(lower),
        "proved_common_upper": str(upper),
        "status": "PASS",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("witness_extraction_certificate.json"))
    args = parser.parse_args()
    # Certify the convenient global Lipschitz upper L=48 from old exact L0.
    exp_partial = sum((F(7,10)**j / factorial(j) for j in range(5)), F(0))
    assert exp_partial > 2
    assert 24*F(7,10)*(2+F(7,10)) < 48
    result = {
        "schema": "EM_POSITIVE_AVERAGE_ORIGINAL_WITNESS_CHECK_V1",
        "status": "PASS",
        "arithmetic": "Exact Fraction arithmetic with geometric-tail logarithm enclosures",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "L0_rational_upper": "48",
        "witness_extraction": witness_check(),
        "modulus_countermodel_checks": [bump_check(8), bump_check(12)],
        "cost": {
            "actual_prime_G_queries": 0,
            "old_certificate_generations": 0,
            "prime_sieves": 0,
            "zeta_zero_queries": 0,
            "synthetic_inputs_only": True,
        },
        "scope": "Checks the new extraction arithmetic and the explicit bounds-only countermodel; analytic unbounded claims are proved in the accompanying notes, and no actual negative prime-G value is claimed",
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status":result["status"], "witness":result["witness_extraction"]["integer_witness"], "conditional_average_queries":result["witness_extraction"]["conditional_average_queries"], "countermodel_windows":len(result["modulus_countermodel_checks"])}, ensure_ascii=False))


if __name__ == "__main__":
    main()
