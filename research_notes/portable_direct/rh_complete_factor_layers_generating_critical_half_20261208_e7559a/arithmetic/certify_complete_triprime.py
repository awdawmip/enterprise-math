#!/usr/bin/env python3
"""Exact rational certificate for the complete triprime leading coefficient.

No prime queries and no floating arithmetic are used. The analytic proof in
COMPLETE_TRIPRIME_COEFFICIENT.md supplies the simplex-to-integral identity.
All finite-series remainders are explicit, positive rational upper bounds.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import combinations
import json
from math import comb
from pathlib import Path


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(a, q):
    p = [a[0] * q, a[1] * q]
    return min(p), max(p)


def mul(a, b):
    p = [x * y for x in a for y in b]
    return min(p), max(p)


def rational_string(q):
    return f"{q.numerator}/{q.denominator}"


def fixed_integer_decimal(n, places):
    sign = "-" if n < 0 else ""
    s = str(abs(n)).rjust(places + 1, "0")
    return sign + s[:-places] + "." + s[-places:]


def box(interval, places=42):
    lo, hi = interval
    assert lo <= hi
    unit = 10**places
    low_int = (lo * unit).__floor__()
    high_int = (hi * unit).__ceil__()
    return {
        "exact_lower": rational_string(lo),
        "exact_upper": rational_string(hi),
        "decimal_lower": fixed_integer_decimal(low_int, places),
        "decimal_upper": fixed_integer_decimal(high_int, places),
        "decimal_digits": places,
    }


def log_rational(x, terms):
    """For x>=1, log x = 2 atanh((x-1)/(x+1))."""
    assert x >= 1 and terms >= 1
    u = (x - 1) / (x + 1)
    s = 2 * sum((u ** (2*k + 1) / (2*k + 1) for k in range(terms)), F(0))
    rem = 2*u**(2*terms + 1) / ((2*terms + 1)*(1-u*u))
    return s, s + rem


def zeta_two(terms):
    # DLMF 25.6.8: zeta(2)=3 sum_{k>=1} 1/[k^2 binom(2k,k)].
    # Consecutive positive term ratio is k^2/[2(k+1)(2k+1)] < 1/4.
    s = 3*sum((F(1, k*k*comb(2*k, k)) for k in range(1, terms + 1)), F(0))
    k = terms + 1
    first = F(3, k*k*comb(2*k, k))
    return s, s + F(4, 3)*first


def atanh_square_integral(a, terms):
    # Integrate the square of S_N(u)=sum_{i<N}u^(2i+1)/(2i+1).
    p = sum((
        a**(2*i+2*j+3) / ((2*i+1)*(2*j+1)*(2*i+2*j+3))
        for i in range(terms) for j in range(terms)
    ), F(0))
    # 0<=atanh(u)-S_N(u)<=u^(2N+1)/[(2N+1)(1-u^2)] and
    # atanh(u)<=u/(1-u^2), so the squared difference integrates to at most:
    rem = 2*a**(2*terms+3) / ((2*terms+1)*(2*terms+3)*(1-a*a)**2)
    return p, p + rem


def subset_value(alpha, r):
    return sum((
        (-1)**size * max(F(0), r-sum((alpha[i] for i in subset), F(0)))
        for size in range(len(alpha) + 1)
        for subset in combinations(range(len(alpha)), size)
    ), F(0))


def certificate():
    expected = [
        ((F(1, 12), F(1, 4), F(2, 3)), F(0)),
        ((F(1, 12), F(1, 3), F(7, 12)), -F(1, 12)),
        ((F(1, 4), F(1, 3), F(5, 12)), -F(1, 4)),
    ]
    probes = []
    for alpha, want in expected:
        raw = subset_value(alpha, F(2, 3))
        sorted_formula = -max(F(0), min(alpha[0], F(2, 3)-alpha[2]))
        assert raw == sorted_formula == want
        probes.append({"alpha": list(map(rational_string, alpha)),
                       "subset_sum": rational_string(raw),
                       "sorted_formula": rational_string(sorted_formula),
                       "predetermined_expected": rational_string(want)})

    log2 = log_rational(F(2), 80)
    log3 = log_rational(F(3), 80)
    zeta2 = zeta_two(100)
    integral = atanh_square_integral(F(1, 3), 48)
    entropy = add(log3, scale(log2, -F(2, 3)))
    triprime = add(integral, scale(zeta2, -F(1, 6)))
    tail4 = add((F(1, 3), F(1, 3)), scale(add(entropy, triprime), -1))
    log2sq = mul(log2, log2)
    mixed3 = scale(mul(log2sq, triprime), -2)
    mixed4 = scale(mul(log2sq, tail4), -2)
    composite34 = scale(mul(log2sq, mul(triprime, tail4)), 6)
    cross_group_positive = add(add(mixed3, mixed4), composite34)

    assertions = {
        "triprime_coefficient_lt_minus_261_over_1000": triprime[1] < -F(261, 1000),
        "tail_ge4_coefficient_lt_minus_41_over_1000": tail4[1] < -F(41, 1000),
        "prime_triprime_mixed_coefficient_gt_1_over_4": mixed3[0] > F(1, 4),
        "prime_tail_ge4_mixed_coefficient_gt_1_over_25": mixed4[0] > F(1, 25),
        "composite_3_ge4_mixed_coefficient_positive": composite34[0] > 0,
        "disjoint_three_cross_group_budget_coefficient_gt_8_over_25": cross_group_positive[0] > F(8, 25),
        "all_displayed_intervals_width_lt_1e_minus_44": all(
            a[1]-a[0] < F(1, 10**44) for a in
            [log2, log3, zeta2, integral, entropy, triprime, tail4, mixed3, mixed4, composite34,
             cross_group_positive]),
    }
    assert all(assertions.values())
    return {
        "schema": "EM_R22_COMPLETE_TRIPRIME_RATIONAL_CERTIFICATE_V1",
        "status": "PASS",
        "arithmetic": "fractions.Fraction; no floating arithmetic",
        "scope": "finite constants and predeclared geometry probes; asymptotic arithmetic is a written proof dependency",
        "scientific_predecessor": "e9bc54b41c00bf6def246ab8fcdaa30d30e6338d",
        "formula": "c3(2/3)=integral_0^(1/3) atanh(u)^2 du-zeta(2)/6",
        "series_terms": {"log2": 80, "log3": 80, "zeta2_binomial": 100,
                         "atanh_polynomial": 48, "atanh_square_integral_terms": 48**2},
        "geometry_probes": probes,
        "primitive_intervals": {"log2": box(log2), "log3": box(log3),
                                "zeta2": box(zeta2), "atanh_square_integral": box(integral)},
        "coefficient_intervals": {"semiprime_entropy": box(entropy),
                                  "triprime_c3": box(triprime),
                                  "remaining_ge4": box(tail4),
                                  "prime_triprime_mixed": box(mixed3),
                                  "prime_remaining_ge4_mixed": box(mixed4),
                                  "triprime_remaining_ge4_mixed": box(composite34),
                                  "three_disjoint_cross_group_positive_budget": box(cross_group_positive)},
        "assertions": assertions,
        "external_constant_identity": {
            "url": "https://dlmf.nist.gov/25.6#E8", "equation": "25.6.8",
            "use": "positive binomial series for zeta(2)"},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("complete_triprime_certificate.json"))
    args = parser.parse_args()
    obj = certificate()
    args.output.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "assertions": obj["assertions"],
                      "coefficients": {k: [v["decimal_lower"], v["decimal_upper"]]
                                       for k, v in obj["coefficient_intervals"].items()}},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
