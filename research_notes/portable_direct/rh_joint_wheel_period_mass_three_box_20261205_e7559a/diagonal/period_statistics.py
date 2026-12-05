#!/usr/bin/env python3
"""Exact source-square period statistics for the joint wheel decomposition.

Uses the accepted joint-coefficient interface and frozen pure arithmetic helpers.
This does not run an archived main or evaluate ordinary-prime G observations.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import gcd, lcm
from pathlib import Path


def log_vector(n, primes):
    return {p: F(int(n % p == 0)) for p in primes}


def dispersion_vectors(W, phi, divisors, primes):
    P = F(phi[W], W)
    ds = divisors(W)
    probabilities = {t: P / phi[t] for t in ds}
    assert sum(probabilities.values(), F(0)) == 1
    half_absolute = {p: F(0) for p in primes}
    max_minus_mean = {p: -F(1, p) for p in primes}
    for t in ds:
        for u in ds:
            weight = probabilities[t] * probabilities[u]
            v = log_vector(max(t, u), primes)
            for p in primes:
                max_minus_mean[p] += weight * v[p]
            if t < u:
                vt, vu = log_vector(t, primes), log_vector(u, primes)
                for p in primes:
                    half_absolute[p] += weight * (vu[p] - vt[p])
    assert half_absolute == max_minus_mean
    return probabilities, half_absolute


def statistics(R, W, lam, mu, phi, divisors, joint_coefficients,
               prime_divisors, enumerate_limit=50000):
    P = F(phi[W], W)
    factors = divisors(W)
    h = sum((F(mu[q] ** 2, phi[q]) for q in range(1, R + 1)), F(0))
    good_formula = P * sum(
        (F(mu[r] ** 2, phi[r]) * sum(
            (F(1, phi[t]) for t in factors if r * t <= R), F(0)) ** 2
         for r in range(1, R + 1) if gcd(r, W) == 1), F(0))
    bad_formula = h - good_formula
    bad_coefficients, _ = joint_coefficients(R, W, mu, phi, divisors)
    bad_parseval = sum((b * b * phi[q] for q, b in bad_coefficients.items()), F(0))
    active = [d for d in range(1, R + 1) if lam[d]]
    whole_lcm = sum((lam[d] * lam[e] / lcm(d, e)
                     for d in active for e in active), F(0))
    good_lcm = P * sum((lam[d] * lam[e] / lcm(d, e)
                        for d in active for e in active
                        if gcd(d * e, W) == 1), F(0))
    assert whole_lcm == h
    assert good_formula == good_lcm
    assert bad_formula == bad_parseval == whole_lcm - good_lcm
    assert bad_formula >= 0
    singleton_rows = []
    union = F(0)
    primes = prime_divisors(W)
    for p in primes:
        band = sum((F(mu[q] ** 2, phi[q]) for q in range(1, R + 1)
                    if q * p > R and gcd(q, p) == 1), F(0)) / p
        good_p = F(p - 1, p) * sum(
            (lam[d] * lam[e] / lcm(d, e) for d in active for e in active
             if d % p and e % p), F(0))
        assert band == h - good_p
        union += band
        singleton_rows.append({"p": p, "exact_band_mean": str(band)})
    assert bad_formula <= union
    probabilities, coefficients = dispersion_vectors(W, phi, divisors, primes)
    if W == 6:
        assert coefficients == {2: F(5, 36), 3: F(2, 9)}
    if len(primes) == 1:
        p = primes[0]
        assert coefficients[p] == F(p - 1, p * p)
    period = W
    for d in active:
        period = lcm(period, d)
    direct = None
    updates = 0
    if period <= enumerate_limit:
        values = [F(0)] * (period + 1)
        for d in active:
            for n in range(d, period + 1, d):
                values[n] += lam[d]
                updates += 1
        good_direct = sum((values[n] ** 2 for n in range(1, period + 1)
                           if gcd(n, W) == 1), F(0)) / period
        bad_direct = sum((values[n] ** 2 for n in range(1, period + 1)
                          if gcd(n, W) > 1), F(0)) / period
        assert good_direct == good_formula and bad_direct == bad_formula
        direct = {"period": period, "source_entries": period,
                  "divisor_updates": updates, "status": "EXACT_MATCH"}
    return {
        "R": R, "W": W, "P": str(P), "h_R": str(h),
        "good_square_period_mean": str(good_formula),
        "bad_square_period_mean": str(bad_formula),
        "independent_lcm_quadratic_form": "EXACT_MATCH",
        "joint_bad_coefficient_parseval": "EXACT_MATCH",
        "singleton_band_means": singleton_rows,
        "singleton_union_upper": str(union),
        "union_slack": str(union - bad_formula),
        "divisor_probabilities": {str(t): str(p) for t, p in probabilities.items()},
        "b_infinity_coefficients_of_log_primes": {str(p): str(c) for p, c in coefficients.items()},
        "two_dispersion_formulas": "EXACT_MATCH",
        "complete_period_enumeration": direct,
        "status": "PASS_EXACT_RATIONAL",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", required=True, type=Path,
                        help="Frozen Round17 full package root")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("period_statistics_certificate.json"))
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    import importlib.util
    path = here.parent / "arithmetic/joint_wheel.py"
    spec = importlib.util.spec_from_file_location("accepted_joint_wheel_interface", path)
    joint = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(joint)
    old16 = args.previous / "previous/riemann_lattice_fifth_diagonal_gaussian_limits_20261203"
    old15 = old16 / "previous/riemann_divisor_gram_critical_height_20261201"
    lattice = joint.load_module("period_statistics_lattice", old16 / "arithmetic/sieve_lattice.py")
    primitive = lattice.load_previous(old15)
    blocks = joint.load_module("period_statistics_blocks", args.previous / "arithmetic/composite_blocks.py")
    settings = [(1, 2), (2, 2), (3, 1), (3, 2), (5, 3), (6, 6),
                (7, 6), (10, 6), (13, 30), (16, 6), (30, 30),
                (32, 30), (40, 35), (64, 30)]
    limit = max(R * W for R, W in settings)
    mu, phi = primitive.sieve_mu_phi(limit)
    rows = [statistics(R, W, lattice.weights(R, mu, phi), mu, phi,
                       blocks.divisors, joint.joint_coefficients, lattice.prime_divisors)
            for R, W in settings]
    enumerated = [row["complete_period_enumeration"] for row in rows
                  if row["complete_period_enumeration"] is not None]
    proof = here / "ROUGH_SQUARE_MEAN_AND_RETAINED_DIAGONAL.md"
    result = {
        "schema": "EM_R18_ROUGH_SOURCE_SQUARE_STATISTICS_V1",
        "status": "PASS_EXACT_RATIONAL",
        "scientific_predecessor": "enterprise-math@ff0bc590165c4e3859a48123c66cb1131a02ab4c",
        "rows": rows,
        "cost": {"coefficient_sets": len(rows), "mu_phi_sieves": 1,
                 "mu_phi_sieve_limit": limit,
                 "complete_periods_enumerated": len(enumerated),
                 "period_source_entries": sum(row["source_entries"] for row in enumerated),
                 "period_divisor_updates": sum(row["divisor_updates"] for row in enumerated),
                 "new_ordinary_prime_G_queries": 0, "new_prime_logarithms": 0,
                 "new_zeta_zero_queries": 0, "archived_main_programs_executed": 0},
        "accepted_joint_module_sha256": sha256(path.read_bytes()).hexdigest(),
        "proof_sha256": sha256(proof.read_bytes()).hexdigest(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "Exact finite period means, direct divisor quadratic forms, joint Ramanujan Parseval, singleton union bounds and divisor-dispersion identities; not a numerical threshold for Hooley transport",
    }
    payload = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    args.output.write_text(payload)
    print(json.dumps({"status": result["status"], "cost": result["cost"],
                      "certificate_sha256": sha256(payload.encode()).hexdigest()}))


if __name__ == "__main__":
    main()
