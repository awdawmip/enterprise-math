#!/usr/bin/env python3
"""Exact rational certificate for the existing G_2 kernel's zero-density tail.

All root enclosures are proved by integer power comparisons. The external
analytic inputs are identified in ZERO_DENSITY_TAIL.md; this program certifies
their numerical substitution, not the imported analytic theorems.
"""
from fractions import Fraction as F
from pathlib import Path
import json

H = 3 * 10**12
R = F(3, 10**12)
SCALE = 10**60
DELTA = F("0.21997921744308347363772603210364505")
ROWS = [
    ("0.60", "2.177", "5.663"),
    ("0.65", "2.963", "5.249"),
    ("0.70", "3.983", "4.824"),
    ("0.75", "5.277", "4.403"),
    ("0.80", "6.918", "3.997"),
    ("0.85", "8.975", "3.588"),
    ("0.86", "9.441", "3.514"),
    ("0.87", "9.926", "3.430"),
    ("0.88", "10.431", "3.346"),
    ("0.89", "10.955", "3.262"),
    ("0.90", "11.499", "3.186"),
    ("0.91", "12.063", "3.102"),
    ("0.92", "12.646", "3.017"),
    ("0.93", "13.250", "2.941"),
    ("0.94", "13.872", "2.856"),
    ("0.95", "14.513", "2.772"),
    ("0.96", "15.173", "2.694"),
    ("0.97", "15.850", "2.609"),
    ("0.98", "16.544", "2.532"),
    ("0.99", "17.253", "2.446"),
]


def integer_root(n: int, q: int) -> int:
    """Return floor(n**(1/q)), with an exact closing check."""
    if q == 1:
        return n
    v = 1 << ((n.bit_length() + q - 1) // q)
    while True:
        nxt = ((q - 1) * v + n // v**(q - 1)) // q
        if nxt >= v:
            break
        v = nxt
    while v**q > n:
        v -= 1
    while (v + 1)**q <= n:
        v += 1
    assert v**q <= n < (v + 1)**q
    return v


def power_bounds(base: int, exponent: F):
    exponent = F(exponent)
    if exponent < 0:
        lo, hi = power_bounds(base, -exponent)
        return 1 / hi, 1 / lo
    a, b = exponent.numerator, exponent.denominator
    if b == 1:
        v = F(base**a)
        return v, v
    target = base**a * SCALE**b
    lo = integer_root(target, b)
    hi = lo if lo**b == target else lo + 1
    return F(lo, SCALE), F(hi, SCALE)


def decimal_bound(v: F, places=38, upper=False):
    scale = 10**places
    n = (v.numerator * scale) // v.denominator
    if upper and F(n, scale) < v:
        n += 1
    sign = "-" if n < 0 else ""
    n = abs(n)
    return f"{sign}{n // scale}.{n % scale:0{places}d}"


def density_tail_bound(sigma: F, a: F, b: F):
    p = F(8, 3) * (1 - sigma)
    q = 5 - 2 * sigma
    denominator = 2 - p - q / 28
    assert denominator > 0
    h_power = power_bounds(H, p)[1]
    log_power = power_bounds(29, q)[1]
    first = a * h_power * log_power / (H**2 * denominator)
    second = b * 29**2 / (H**2 * (2 - F(2, 28)))
    return 4 * (first + second)


def pair_bound(x: int, beta: F):
    lower = upper = F(0)
    for multiplier, source_scale in ((3, 2), (1, 4), (2, 1)):
        for exponent in (beta, 1 - beta):
            lo, hi = power_bounds(source_scale * x, exponent)
            lower += multiplier * lo
            upper += multiplier * hi
    return lower, upper


def run_case(name, x_upper, rows, rounding=F(0)):
    x_lower = 10**14
    sqrt_lower = power_bounds(x_upper, F(1, 2))[0]
    sqrt2_upper = power_bounds(2, F(1, 2))[1]
    first_sigma = F(rows[0][0])
    total = pair_bound(x_upper, first_sigma)[1] * R / 2
    breakdown = []
    for i, (s, a, b) in enumerate(rows):
        sigma = F(s)
        next_sigma = F(rows[i + 1][0]) if i + 1 < len(rows) else F(1)
        density_bound = density_tail_bound(sigma, F(a) + rounding, F(b) + rounding)
        # Right-half-plane zeros inject into the full high tail with their
        # reflected left partners. Hence their reciprocal-square mass <= R/2.
        used_tail = min(density_bound, R / 2)
        difference = pair_bound(x_upper, next_sigma)[1] - pair_bound(x_upper, sigma)[0]
        assert difference >= 0
        contribution = difference * used_tail
        total += contribution
        breakdown.append({
            "sigma": str(sigma), "next_sigma": str(next_sigma),
            "A_used": str(F(a) + rounding), "B_used": str(F(b) + rounding),
            "density_tail_upper": decimal_bound(density_bound, 60, True),
            "used_tail_upper": decimal_bound(used_tail, 60, True),
            "normalized_layer_upper": decimal_bound(contribution / sqrt_lower, upper=True),
        })
    high_tail = total / sqrt_lower
    square_error = 2 * sqrt2_upper / 1280
    low_recovery_error = 4 * sqrt2_upper * R
    background_error = F(2, 10**7)
    lower = DELTA - square_error - low_recovery_error - background_error - high_tail
    assert lower > F(1, 50)
    return {
        "name": name,
        "x_lower": str(x_lower), "x_upper": str(x_upper),
        "high_tail_upper": decimal_bound(high_tail, upper=True),
        "square_error_upper": decimal_bound(square_error, upper=True),
        "low_recovery_error_upper": decimal_bound(low_recovery_error, upper=True),
        "background_error_upper": decimal_bound(background_error, upper=True),
        "G_over_sqrt_x_lower": decimal_bound(lower),
        "required_strict_lower": "1/50", "proved": True,
        "layers": breakdown,
    }


def main():
    # e < 11/4 follows from the Taylor series with a geometric tail;
    # e > 27/10 follows from its positive partial sum through degree 5.
    assert F(8, 3) + F(5, 96) < F(11, 4)
    assert F(163, 60) > F(27, 10)
    assert F(11, 4)**28 < H < F(27, 10)**29
    ramare_rows = []
    for sigma, _, _ in ROWS:
        p = F(8, 3) * (1 - F(sigma))
        a_upper = 965 * power_bounds(3, p)[1]
        ramare_rows.append((sigma, str(a_upper), "51.5"))
    cases = [
        run_case("KLN_body_sigma_0.9", 10**24, [("0.9", "12", "4")]),
        run_case("KLN_corrected_Ramare_1.5_twenty_layers", 10**26, ramare_rows),
        run_case("KLN_Table1_twenty_layers", 10**29, ROWS, F(1, 100)),
        run_case("KLN_Table1_uniform_18_6", 10**28, [(s, "18", "6") for s, _, _ in ROWS]),
    ]
    result = {
        "schema": "G2_REFLECTION_ZERO_DENSITY_FINITE_TAIL_V1",
        "arithmetic": "Exact fractions and integer root comparisons; no floating decisions",
        "H": str(H), "R_H_strict_upper": str(R),
        "log_H_bounds": [28, 29], "root_grid_denominator": str(SCALE),
        "delta_strict_lower": str(DELTA),
        "external_density_source": "Kadiri-Lumley-Ng 2018, corrected Ramare (1.5), body sigma=0.9 example, Lemma 4.14/(4.71) and Table 1, authors' May 2018 PDF",
        "inherited_inputs": "Round12 finite height proof, Q2 bound, background bound and verified zero tail",
        "cases": cases,
    }
    target = Path(__file__).with_name("zero_density_tail_certificate.json")
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    for case in cases:
        print(case["name"], case["x_upper"], case["G_over_sqrt_x_lower"])


if __name__ == "__main__":
    main()
