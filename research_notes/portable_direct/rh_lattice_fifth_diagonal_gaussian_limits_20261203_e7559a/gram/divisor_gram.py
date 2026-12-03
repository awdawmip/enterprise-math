#!/usr/bin/env python3
"""Finite original-source divisor Gram calculations with outward intervals.

The previous logarithm and divisor-sieve primitives are imported unchanged.
Every actual source and every affine segment is included.  The output is
finite evidence for the new decomposition, not evidence for an infinite
prime-correlation estimate.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import isqrt
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HELPER_SHA = "d1c3201cfe08d770d3b7de48548b7ab575860c984fa823ce9e9ba42765be1377"


def import_path(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", required=True, type=Path)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("divisor_gram_certificate.json"))
    args = parser.parse_args()
    helpers = list(args.previous.rglob("certify_fast_harmonic_energy.py"))
    assert len(helpers) == 1
    helper = helpers[0]
    assert hashlib.sha256(helper.read_bytes()).hexdigest() == HELPER_SHA
    iv = import_path("divisor_gram_intervals", helper)
    divpath = args.previous / "arithmetic/certify_divisor_projection.py"
    div = import_path("divisor_gram_sieve", divpath)
    oldpath = args.previous / "gram/gram_energy_certificate.json"
    old = json.loads(oldpath.read_text())
    N = 32768
    spf = list(range(N + 1))
    for p in range(2, isqrt(N) + 1):
        if spf[p] == p:
            for n in range(p * p, N + 1, p):
                if spf[n] == n:
                    spf[n] = p
    primes = [p for p in range(2, N + 1) if spf[p] == p]
    logs = {p: iv.LOG_TWO if p == 2 else iv.log_int(p) for p in primes}
    logn = [iv.ZERO] * (N + 1)
    harmonic = [iv.ZERO] * (N + 1)
    for n in range(1, N + 1):
        harmonic[n] = iv.add(harmonic[n - 1], iv.rat(F(1, n)))
        if n > 1:
            p = spf[n]
            logn[n] = logs[p] if p == n else iv.add(logs[p], logn[n // p])
    b = [iv.ZERO] + [iv.sub(iv.ONE, logs.get(n, iv.ZERO))
                     for n in range(1, N + 1)]

    def prefix(values):
        p0, p1 = [iv.ZERO], [iv.ZERO]
        for n in range(1, len(values)):
            p0.append(iv.add(p0[-1], values[n]))
            p1.append(iv.add(p1[-1], iv.qmul(values[n], 1, n)))
        return p0, p1

    bg0, bg1 = prefix(b)

    def coefficients(j, p0, p1):
        low, mid = j // 4, j // 2
        return (
            iv.total([iv.qmul(p0[mid], 3), iv.qmul(p0[low], -2), iv.neg(p0[j])]),
            iv.total([iv.qmul(p1[low], 2), iv.qmul(p1[mid], -6), iv.qmul(p1[j], 4)]),
        )

    def log_ratio(left, right):
        def lr(x):
            x = F(x)
            return iv.sub(logn[x.numerator], logn[x.denominator])
        return iv.sub(lr(right), lr(left))

    def integrate_square(a, c, left, right):
        value = iv.total([
            iv.qmul(iv.square(a), 1 / left - 1 / right),
            iv.qmul(iv.mul(iv.mul(a, c), log_ratio(left, right)), 2),
            iv.qmul(iv.square(c), right - left),
        ])
        assert value[1] >= 0
        return max(0, value[0]), value[1]

    def diagonal_kernel(n, X):
        points = sorted({F(X), F(2 * X)} |
                        {y for y in (F(n, 4), F(n, 2), F(n))
                         if X < y < 2 * X})
        value = iv.ZERO
        for left, right in zip(points, points[1:]):
            x = (left + right) / 2
            if F(n, 4) < x < F(n, 2):
                a, c = F(-1), F(4, n)
            elif F(n, 2) < x < n:
                a, c = F(2), F(-2, n)
            else:
                continue
            value = iv.add(value, iv.total([
                iv.rat(a * a * (1 / left - 1 / right) + c * c * (right - left)),
                iv.qmul(log_ratio(left, right), 2 * a * c),
            ]))
        assert value[0] >= 0
        return value

    def Z(y):
        y = F(y)
        n1, n2, n4 = y.numerator // y.denominator, (2 * y).numerator // (2 * y).denominator, (4 * y).numerator // (4 * y).denominator
        return iv.total([
            iv.rat(3 * n2 - 2 * n1 - n4),
            iv.qmul(harmonic[n1], 2 * y),
            iv.qmul(harmonic[n2], -6 * y),
            iv.qmul(harmonic[n4], 4 * y),
        ])

    def sqrt_iv(v):
        assert v[0] >= 0
        lo, hi = isqrt(v[0] * iv.S), isqrt(v[1] * iv.S)
        return lo, hi if hi * hi == v[1] * iv.S else hi + 1

    def choose_R(X, logX):
        # floor(X^(4/5)/log X), with the small-window restriction R < X.
        r = 1
        while r + 1 < X and ((r + 1) * logX[1]) ** 5 <= X ** 4 * iv.S ** 5:
            r += 1
        if r + 1 < X:
            assert ((r + 1) * logX[0]) ** 5 > X ** 4 * iv.S ** 5
        return r

    settings = [(2 ** k, choose_R(2 ** k, logn[2 ** k])) for k in range(1, 13)]
    mu, phi = div.sieve_mu_phi(max(r for _, r in settings))
    rows = []
    segments = diagonals = endpoint_checks = integer_nodes = 0
    for oldrow, (X, R) in zip(old["rows"], settings):
        assert oldrow["X"] == X
        lam = [F(0)] + [
            d * sum((F(mu[j] * mu[d * j], phi[d * j])
                     for j in range(1, R // d + 1)), F(0))
            for d in range(1, R + 1)
        ]
        assert sum((lam[d] / d for d in range(1, R + 1)), F(0)) == 1
        L = [F(0)] * (8 * X + 1)
        for d in range(1, R + 1):
            for n in range(d, 8 * X + 1, d):
                L[n] += lam[d]
        correction = [iv.ZERO] + [iv.rat(L[n] - 1) for n in range(1, 8 * X + 1)]
        p0, p1 = prefix(correction)
        Eg, Ef, Edelta, integer_delta = iv.ZERO, iv.ZERO, iv.ZERO, iv.ZERO
        negatives = 0
        for j in range(4 * X, 8 * X):
            left, right = F(j, 4), F(j + 1, 4)
            ag, cg = coefficients(j, bg0, bg1)
            ad, cd = coefficients(j, p0, p1)
            af, cf = iv.add(ag, ad), iv.add(cg, cd)
            Eg = iv.add(Eg, integrate_square(ag, cg, left, right))
            Ef = iv.add(Ef, integrate_square(af, cf, left, right))
            Edelta = iv.add(Edelta, integrate_square(ad, cd, left, right))
            if j % 4 == 0:
                n = j // 4
                delta = iv.add(ad, iv.qmul(cd, n))
                integer_delta = iv.add(integer_delta, iv.qmul(iv.square(delta), 1, n * n))
                fv = iv.add(af, iv.qmul(cf, n))
                assert fv[0] > 0 or fv[1] < 0
                negatives += int(fv[1] < 0)
                integer_nodes += 1
            segments += 1
        ad, cd = coefficients(8 * X, p0, p1)
        delta_right = iv.add(ad, iv.qmul(cd, 2 * X))
        integer_delta = iv.add(integer_delta, iv.qmul(iv.square(delta_right), 1, 4 * X * X))
        ag, cg = coefficients(8 * X, bg0, bg1)
        f_right = iv.add(iv.add(ag, iv.qmul(cg, 2 * X)), delta_right)
        assert f_right[0] > 0 or f_right[1] < 0
        negatives += int(f_right[1] < 0)
        integer_nodes += 1
        for n in (X, 2 * X):
            ad, cd = coefficients(4 * n, p0, p1)
            direct = iv.add(ad, iv.qmul(cd, n))
            scaled = iv.sub(iv.total(iv.qmul(Z(F(n, d)), lam[d])
                                    for d in range(1, R + 1)), Z(n))
            assert iv.overlap(direct, scaled)
            endpoint_checks += 1
        Dr, Doriginal = iv.ZERO, iv.ZERO
        for n in range(X + 1, 8 * X):
            kern = diagonal_kernel(n, X)
            cr = iv.add(b[n], correction[n])
            Dr = iv.add(Dr, iv.mul(iv.square(cr), kern))
            Doriginal = iv.add(Doriginal, iv.mul(iv.square(b[n]), kern))
            diagonals += 1
        assert iv.overlap(Eg, iv.decode(oldrow["continuous_energy"]))
        assert iv.overlap(Doriginal, iv.decode(oldrow["source_diagonal"]))
        W = sum((abs(t) for t in lam), F(0))
        A = sum((d * abs(lam[d]) for d in range(1, R + 1)), F(0))
        T = sum((F(mu[q] ** 2 * q ** 4, phi[q] ** 2)
                 for q in range(2, R + 1)), F(0))
        J = F(0)
        for q in range(2, R + 1):
            if mu[q]:
                t, product = q, 1
                while t > 1:
                    p = spf[t]
                    product *= p ** 4 - 1
                    t //= p
                J += F(product, phi[q] ** 2)
        assert J <= T < 7 * R ** 3
        # The new analytic bound uses pi^2/80. 10/80 is a rational
        # upward replacement, so no numerical pi computation is needed.
        sieve_bound = F(X + R * R, 8 * X ** 4) * J
        old_bound = F(7, 96) * (A + 1) ** 2 / X ** 3
        integer_bound = (3 * sieve_bound
                         + (4 * (W + 1) + (A + 1) / (2 * X)) ** 2 / X ** 3
                         + F(3, 64) * (A + 1) ** 2 / X ** 4)
        assert F(Edelta[1], iv.S) <= sieve_bound or R == 1
        assert F(Edelta[1], iv.S) <= old_bound
        assert F(integer_delta[1], iv.S) <= integer_bound
        if R == 1:
            assert Ef == Eg and Edelta == iv.ZERO
        else:
            difference_roots = iv.sub(sqrt_iv(Ef), sqrt_iv(Eg))
            max_root_difference = max(abs(difference_roots[0]), abs(difference_roots[1]))
            assert max_root_difference <= sqrt_iv(Edelta)[1]
        off = iv.sub(Ef, Dr)
        rows.append({
            "X": X, "R": R, "h_R": div.rational(lam[1]),
            "W_R": div.rational(W), "A_R": div.rational(A),
            "T_R": div.rational(T),
            "J_R": div.rational(J),
            "original_energy": iv.record(Eg),
            "divisor_energy": iv.record(Ef),
            "original_diagonal": iv.record(Doriginal),
            "divisor_diagonal": iv.record(Dr),
            "divisor_off_diagonal": iv.record(off),
            "correction_continuous_energy": iv.record(Edelta),
            "correction_integer_energy": iv.record(integer_delta),
            "correction_continuous_root": iv.record(sqrt_iv(Edelta)),
            "large_sieve_squared_fee_upper": div.rational(sieve_bound),
            "large_sieve_root_fee_upper": iv.record(sqrt_iv(iv.rat(sieve_bound))),
            "closed_integer_squared_fee_upper": div.rational(integer_bound),
            "old_pointwise_squared_fee_upper": div.rational(old_bound),
            "old_pointwise_root_fee_upper": iv.record(sqrt_iv(iv.rat(old_bound))),
            "closed_integer_negative_count": negatives,
            "source_count": 7 * X - 1, "affine_segments": 4 * X,
            "old_certificate_overlap": True,
        })
    result = {
        "schema": "EM_DIVISOR_GRAM_REAL_SOURCE_V1", "status": "PASS",
        "arithmetic": "80-digit outward integer intervals and exact fractions; finite atanh remainders",
        "selection": "R=min(X-1,max(1,floor(X^(4/5)/log X))), with interval-certified floor",
        "dependencies": {
            "interval_helper_sha256": HELPER_SHA,
            "divisor_sieve_sha256": hashlib.sha256(divpath.read_bytes()).hexdigest(),
            "old_gram_certificate_sha256": hashlib.sha256(oldpath.read_bytes()).hexdigest(),
        },
        "checks": {"old_energy_and_diagonal_overlaps": 24,
                   "independent_scaled_background_endpoints": endpoint_checks,
                   "large_sieve_old_fee_and_integer_fee_checks": 36,
                   "root_triangle_checks": 12},
        "cost": {"prime_sieve_upper": N, "prime_sieves": 1,
                 "prime_log_intervals_including_import_log2": len(primes),
                 "atanh_terms": iv.LOG_TERMS,
                 "mu_phi_sieve_limit": max(r for _, r in settings),
                 "harmonic_prefix_terms": N,
                 "affine_segments": segments, "diagonal_integrals": diagonals,
                 "closed_integer_node_occurrences": integer_nodes,
                 "helper_initialization_harmonic_prefixes": [256, 256],
                 "helper_initialization_Bernoulli_max_order": 48,
                 "archived_main_programs_executed": 0},
        "rows": rows,
        "scope": "Finite actual ordinary-prime and complete integer-source checks; Hooley's asymptotic threshold is not assigned a finite numerical value",
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "rows": len(rows),
                      "last": rows[-1], "cost": result["cost"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
