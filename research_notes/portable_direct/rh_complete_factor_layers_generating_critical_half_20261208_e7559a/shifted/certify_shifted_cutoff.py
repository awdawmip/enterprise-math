#!/usr/bin/env python3
"""Exact logarithmic window moments and optimal shifted-cutoff energy."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from math import factorial
from pathlib import Path


PRIMITIVE_SHA256 = "99ed3272971cb3b9c02ff6bdc06be626f509d1466ff2db79e3f59aade62f0983"


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(a, q):
    p = [q*a[0], q*a[1]]
    return min(p), max(p)


def mul(a, b):
    p = [x*y for x in a for y in b]
    return min(p), max(p)


def poly_add(a, b):
    return [(a[k] if k < len(a) else F(0)) + (b[k] if k < len(b) else F(0))
            for k in range(max(len(a), len(b)))]


def poly_mul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def monomial_antiderivative(n, k, t, log_sign):
    """Evaluate int t^n log(t)^k dt where log(t)=log_sign*log(2)."""
    q = n+1
    out = [F(0)]*(k+1)
    for ell in range(k+1):
        degree = k-ell
        out[degree] = (t**q * F((-1)**ell*factorial(k),
                               factorial(degree)*q**(ell+1)) * log_sign**degree)
    return out


def moment_piece(poly, k, lo, lo_sign, hi, hi_sign):
    out = [F(0)]*(k+1)
    for n, coefficient in enumerate(poly):
        upper = monomial_antiderivative(n, k, hi, hi_sign)
        lower = monomial_antiderivative(n, k, lo, lo_sign)
        for degree in range(k+1):
            out[degree] += coefficient*(upper[degree]-lower[degree])
    return out


def fixed_decimal(n, places):
    sign = "-" if n < 0 else ""
    s = str(abs(n)).rjust(places+1, "0")
    return sign+s[:-places]+"."+s[-places:]


def box(interval, places=40):
    lo, hi = interval
    assert lo <= hi
    scale10 = 10**places
    return {"exact_lower": str(lo), "exact_upper": str(hi),
            "decimal_lower": fixed_decimal((lo*scale10).__floor__(), places),
            "decimal_upper": fixed_decimal((hi*scale10).__ceil__(), places),
            "decimal_digits": places}


def evaluate(poly, x):
    result = (F(0), F(0))
    for coefficient in reversed(poly):
        result = add(mul(result, x), (coefficient, coefficient))
    return result


def generate(primitives):
    raw = primitives.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == PRIMITIVE_SHA256
    data = json.loads(raw)
    assert data["status"] == "PASS" and all(data["assertions"].values())
    pp = data["primitive_intervals"]
    s = (F(pp["log2"]["exact_lower"]), F(pp["log2"]["exact_upper"]))
    zeta2 = (F(pp["zeta2"]["exact_lower"]), F(pp["zeta2"]["exact_upper"]))

    predicted = [[F(3, 4)], [F(-7, 16), F(3, 4)],
                 [F(-35, 96), F(9, 8), F(-3, 4)]]
    moments = []
    for k in range(3):
        first = moment_piece([5, -24, 36, -16], k, F(1, 2), -1, F(1), 0)
        second = moment_piece([-4, 12, -9, 2], k, F(1), 0, F(2), 1)
        value = poly_add(first, second)
        assert value == predicted[k]
        moments.append(value)

    variance_poly = poly_add(moments[2],
                            [-x/moments[0][0] for x in poly_mul(moments[1], moments[1])])
    assert variance_poly == [F(-119, 192), F(2), F(-3, 2)]
    mean_poly = [x/moments[0][0] for x in moments[1]]
    assert mean_poly == [F(-7, 12), F(1)]
    optimal_shift_plus_cS = [F(-19, 24), F(7, 4)]

    variance = evaluate(variance_poly, s)
    mean = evaluate(mean_poly, s)
    shift = evaluate(optimal_shift_plus_cS, s)
    s_sq = mul(s, s)
    base = mul(mul(zeta2, zeta2), s_sq)
    minimum = mul(base, variance)
    quadratic = scale(base, 3)
    mixed_slope = scale(mul(zeta2, s_sq), 3)
    intervals = {"window_log_mean": mean, "window_log_variance_unnormalized": variance,
                 "optimal_shift_plus_cS": shift, "minimum_triprime_energy_coefficient": minimum,
                 "energy_quadratic_shift_coefficient": quadratic,
                 "mixed_block_shift_slope": mixed_slope}
    checks = {
        "three_moments_equal_predetermined_polynomials": moments == predicted,
        "variance_equals_2s_minus_3s2_over2_minus_119_over192": variance_poly == [F(-119, 192), F(2), F(-3, 2)],
        "variance_positive": variance[0] > 0,
        "minimum_energy_gt_59_over_1000": minimum[0] > F(59, 1000),
        "minimum_energy_lt_3_over_50": minimum[1] < F(3, 50),
        "all_exact_interval_widths_lt_1e_minus_43": all(hi-lo < F(1, 10**43) for lo, hi in intervals.values()),
    }
    assert all(checks.values())
    return {"schema": "EM_R22_SHIFTED_CRITICAL_CUTOFF_CERTIFICATE_V1", "status": "PASS",
            "arithmetic": "fractions.Fraction; no floating arithmetic",
            "primitive_source_sha256": PRIMITIVE_SHA256,
            "moments_coefficients_in_ascending_powers_of_log2": [list(map(str, p)) for p in moments],
            "variance_coefficients_in_ascending_powers_of_log2": list(map(str, variance_poly)),
            "mean_coefficients_in_ascending_powers_of_log2": list(map(str, mean_poly)),
            "optimal_shift_plus_cS_coefficients": list(map(str, optimal_shift_plus_cS)),
            "coefficient_intervals": {name: box(interval) for name, interval in intervals.items()},
            "assertions": checks,
            "scope": "exact moments and constants; shifted arithmetic uniformity is proved in the companion manuscript"}


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--primitives", type=Path,
                        default=here.parent/"arithmetic/complete_triprime_certificate.json")
    parser.add_argument("--output", type=Path, default=here/"shifted_cutoff_certificate.json")
    args = parser.parse_args()
    data = generate(args.primitives)
    args.output.write_text(json.dumps(data, sort_keys=True, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "assertions": data["assertions"],
                      "intervals": {key: [value["decimal_lower"], value["decimal_upper"]]
                                    for key, value in data["coefficient_intervals"].items()}}, indent=2))


if __name__ == "__main__":
    main()
