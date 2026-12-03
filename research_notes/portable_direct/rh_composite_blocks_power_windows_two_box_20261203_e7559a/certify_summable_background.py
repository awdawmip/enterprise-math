#!/usr/bin/env python3
"""Exact finite checks of two divisor families and their infinite-tail constants.

The infinite sums are bounded by the companion written proof. This program
checks finite rational instances and constants, and never evaluates prime G.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path


INPUTS = {
    "arithmetic/sieve_lattice.py": "699149c1318d8d57167f11aa3646ca423f1f657b75eb190de7b960f38f706cb0",
    "previous/riemann_divisor_gram_critical_height_20261201/arithmetic/certify_divisor_projection.py":
        "afe93077f54029db467e6d51f3309eeecc974503bfdb6fba023c1f710b0f3202",
}


def integer_root(n, degree):
    lo, hi = 0, 1 << ((n.bit_length() + degree - 1) // degree)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**degree <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def root_bounds(value, degree=2, digits=40):
    value = F(value)
    assert value >= 0
    scale = 10**digits
    n = integer_root(value.numerator * scale**degree // value.denominator, degree)
    lower = F(n, scale)
    return lower, lower if lower**degree == value else F(n + 1, scale)


def decimal_bound(value, upper=False, digits=28):
    scale = 10**digits
    n = value.numerator * scale // value.denominator
    if upper and F(n, scale) != value:
        n += 1
    whole, rem = divmod(n, scale)
    return str(whole) + "." + str(rem).zfill(digits)


def enclosure(lower, upper):
    return {"lower": decimal_bound(lower), "upper": decimal_bound(upper, True),
            "lower_rational": str(lower), "upper_rational": str(upper)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", required=True, type=Path)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("summable_background_certificate.json"))
    args = parser.parse_args()
    for path, expected in INPUTS.items():
        assert hashlib.sha256((args.previous / path).read_bytes()).hexdigest() == expected
    spec = importlib.util.spec_from_file_location("r16_lattice_for_summability",
                                                args.previous / "arithmetic/sieve_lattice.py")
    lattice = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lattice)
    prior = lattice.load_previous(args.previous / "previous/riemann_divisor_gram_critical_height_20261201")

    specifications = []
    for p in [1, 2]:
        for k in range(1, 13):
            m = integer_root(k, 2 * p)
            if m**(2 * p) < k:
                m += 1
            R = max(1, (1 << (4 * k // 5)) // m)
            X = 1 << k
            assert R < X
            assert R**(10 * p) * k**5 <= X**(8 * p)
            specifications.append((p, k, X, m, R))

    maximum = max(row[-1] for row in specifications)
    mu, phi = prior.sieve_mu_phi(maximum)
    cache = {}
    for R in sorted({row[-1] for row in specifications}):
        lam = lattice.weights(R, mu, phi)
        J = lattice.spectral_mass(R, mu, phi)
        W = sum((abs(v) for v in lam), F(0))
        A = sum((d * abs(lam[d]) for d in range(1, R + 1)), F(0))
        assert J < 7 * R**3 and W < 8 * R and A < 8 * R**2
        assert sum((lam[d] / d for d in range(1, R + 1)), F(0)) == 1
        cache[R] = (lam, J, W, A)

    rows = []
    sqrt3_lower = root_bounds(3)[0]
    for p, k, X, m, R in specifications:
        lam, J, W, A = cache[R]
        costs = lattice.correction_costs(X, lam, J)
        if R == 1:
            root_fee = F(0)
        else:
            sqrtX_lower = root_bounds(X)[0]
            root_fee = (root_bounds(costs["continuous_squared"])[1]
                        + (4 * (W + 1) + (A + 1) / (2 * X))
                        / (sqrt3_lower * X * sqrtX_lower)
                        + (A + 1) / (8 * X**2))
        main_lower, main_upper = root_bounds(F(1, k**5), 4 * p)
        geometric = F(217, 8) * F(7, 8)**k
        assert root_fee <= main_lower + geometric
        rows.append({"p": p, "k": k, "X": X, "denominator_integer": m, "R": R,
                     "J_R": str(J), "W_R": str(W), "A_R": str(A),
                     "continuous_squared_fee": str(costs["continuous_squared"]),
                     "closed_integer_root_fee_upper": str(root_fee),
                     "simple_root_majorant": enclosure(main_lower + geometric, main_upper + geometric),
                     "R_one_exact_zero_used": R == 1,
                     "status": "PASS_EXACT_RATIONAL"})

    assert F(25, 36) < F(3, 4)  # atanh upper bound for log 2.
    assert F(3, 5)**2 > F(1, 3)
    assert 7**10 > 8**9
    assert 1 + 22 + 3 + F(9, 8) == F(217, 8)
    assert F(217, 8) / (1 - F(7, 8)) == 217
    assert 2 * F(217, 8)**2 / (1 - F(49, 64)) == F(94178, 15)
    tails = []
    for K in [2, 8, 16, 32, 64, 256, 1024]:
        lower, upper = root_bounds(F(1, K - 1), 4)
        q1 = 217 * F(7, 8)**K
        q2 = F(94178, 15) * F(49, 64)**K
        tails.append({"K": K,
                      "linear_error_tail_upper_enclosure": enclosure(4 * lower + q1, 4 * upper + q1),
                      "squared_error_tail_upper_enclosure": enclosure(8 * lower + q2, 8 * upper + q2)})

    result = {
        "schema": "EM_R17_SUMMABLE_BACKGROUND_V1", "status": "PASS_EXACT_RATIONAL",
        "scientific_predecessor": "enterprise-math@27c758e11b3d34d8da630223b6b36fbc382b5c97",
        "arithmetic": "Python int and Fraction; integer-power root bracketing; no floating-point decisions",
        "dependencies": INPUTS, "families": rows, "tail_majorant_enclosures": tails,
        "constants": {"log_two_strict_upper": "25/36", "root_geometric_coefficient": "217/8",
                      "root_geometric_ratio": "7/8", "linear_tail_coefficient": "217",
                      "square_tail_coefficient": "94178/15", "square_geometric_ratio": "49/64",
                      "p_series_exponent": "5/4"},
        "cost": {"mu_phi_sieves": 1, "mu_phi_sieve_limit": maximum,
                 "distinct_exact_weight_sets": len(cache), "family_window_occurrences": len(rows),
                 "tail_start_points": len(tails), "new_G_queries": 0, "new_prime_logarithms": 0,
                 "new_zeta_zero_queries": 0, "old_main_programs_executed": 0},
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "Finite checks of declared integer families and upper-bound expressions. Infinite summability and RH equivalences are proved in the companion manuscript; no actual negative observation budget is proved finite.",
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "windows": len(rows), "sieve_limit": maximum,
                      "weight_sets": len(cache), "certificate_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest()}))


if __name__ == "__main__":
    main()
