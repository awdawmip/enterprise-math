#!/usr/bin/env python3
"""Exact continuous original-kernel energy and source-diagonal certificates.

The source population is computed once. All logarithms use the frozen finite
atanh interval primitive. Affine integration and an independent small-window
double Gram sum are compared. No floating point decides an inequality.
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
HELPER_SHA256 = "d1c3201cfe08d770d3b7de48548b7ab575860c984fa823ce9e9ba42765be1377"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=here / "gram_energy_certificate.json")
    args = parser.parse_args()
    matches = list(args.previous.rglob("certify_fast_harmonic_energy.py"))
    assert len(matches) == 1
    helper = matches[0]
    assert sha(helper) == HELPER_SHA256
    spec = importlib.util.spec_from_file_location("gram_intervals", helper)
    iv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(iv)
    N = 32768

    spf = list(range(N + 1))
    spf[1] = 1
    for p in range(2, isqrt(N) + 1):
        if spf[p] == p:
            for n in range(p*p, N+1, p):
                if spf[n] == n:
                    spf[n] = p
    primes = [n for n in range(2, N+1) if spf[n] == n]
    logs = {p: iv.LOG_TWO if p == 2 else iv.log_int(p) for p in primes}
    logn = [iv.ZERO]*(N+1)
    for n in range(2, N+1):
        p = spf[n]
        logn[n] = logs[p] if p == n else iv.add(logs[p], logn[n//p])
    bs = [iv.ZERO] + [iv.sub(iv.ONE, logs.get(n, iv.ZERO)) for n in range(1, N+1)]
    pref0, pref1 = [iv.ZERO], [iv.ZERO]
    for n in range(1, N+1):
        pref0.append(iv.add(pref0[-1], bs[n]))
        pref1.append(iv.add(pref1[-1], iv.qmul(bs[n], 1, n)))

    def log_rat(x):
        x = F(x)
        return iv.sub(logn[x.numerator], logn[x.denominator])

    def log_ratio(left, right):
        return iv.sub(log_rat(right), log_rat(left))

    def coefficients(j):
        low, mid = j//4, j//2
        a = iv.total([iv.qmul(pref0[mid], 3), iv.qmul(pref0[low], -2), iv.neg(pref0[j])])
        c = iv.total([iv.qmul(pref1[low], 2), iv.qmul(pref1[mid], -6), iv.qmul(pref1[j], 4)])
        return a, c

    def integrate_square(a, c, left, right):
        return iv.total([
            iv.qmul(iv.square(a), 1/left-1/right),
            iv.qmul(iv.mul(iv.mul(a, c), log_ratio(left, right)), 2),
            iv.qmul(iv.square(c), right-left),
        ])

    def source_affine(n, x):
        if F(n, 4) < x < F(n, 2):
            return F(-1), F(4, n)
        if F(n, 2) < x < n:
            return F(2), F(-2, n)
        return F(0), F(0)

    def gram(m, n, X):
        lo, hi = F(X), F(2*X)
        points = sorted({lo, hi} | {v for d in (m, n)
                        for v in (F(d,4), F(d,2), F(d))
                        if lo < v < hi})
        terms = []
        for a, b in zip(points, points[1:]):
            am, bm = source_affine(m, (a+b)/2)
            an, bn = source_affine(n, (a+b)/2)
            if (am == bm == 0) or (an == bn == 0):
                continue
            value = iv.total([
                iv.rat(am*an*(1/a-1/b) + bm*bn*(b-a)),
                iv.qmul(log_ratio(a,b), am*bn+an*bm),
            ])
            assert value[0] > 0
            terms.append(value)
        return iv.total(terms)

    # A genuinely different coefficient construction for small windows:
    # sum every active source pair instead of first summing their affine values.
    rows, point_values = [], {}
    pair_count = 0
    for k in range(1,13):
        X = 2**k
        energy = iv.ZERO
        for j in range(4*X, 8*X):
            left, right = F(j,4), F(j+1,4)
            a, c = coefficients(j)
            vl = iv.add(a, iv.qmul(c, left))
            vr = iv.add(a, iv.qmul(c, right))
            assert vl[0] > 0 and vr[0] > 0
            if j % 4 == 0:
                point_values[j//4] = vl
            value = integrate_square(a, c, left, right)
            assert value[0] > 0
            energy = iv.add(energy, value)
        a, c = coefficients(8*X)
        point_values[2*X] = iv.add(a, iv.qmul(c, 2*X))
        diagonal = iv.ZERO
        background_diagonal = iv.ZERO
        prime_correction = iv.ZERO
        for n in range(X+1,8*X):
            w = gram(n,n,X)
            diagonal = iv.add(diagonal, iv.mul(iv.square(bs[n]),w))
            background_diagonal = iv.add(background_diagonal,w)
            if n in logs:
                correction = iv.sub(iv.square(logs[n]),iv.qmul(logs[n],2))
                prime_correction = iv.add(prime_correction,iv.mul(correction,w))
        diagonal_alt = iv.add(background_diagonal,prime_correction)
        assert iv.overlap(diagonal,diagonal_alt)
        off = iv.sub(energy,diagonal)
        row = {
            "k":k,"X":X,"x_interval":[X,2*X],
            "affine_segments":4*X,
            "active_source_count":7*X-1,
            "continuous_energy":iv.record(energy),
            "source_diagonal":iv.record(diagonal),
            "off_diagonal_ordered_pair_sum":iv.record(off),
            "diagonal_alternate_decomposition":iv.record(diagonal_alt),
        }
        if k <= 4:
            direct_e, direct_off = iv.ZERO, iv.ZERO
            for m in range(X+1,8*X):
                for n in range(m,8*X):
                    kern = gram(m,n,X)
                    term = iv.mul(iv.mul(bs[m],bs[n]),kern)
                    if m < n:
                        term = iv.qmul(term,2)
                        direct_off = iv.add(direct_off,term)
                    direct_e = iv.add(direct_e,term)
                    pair_count += 1
            assert iv.overlap(energy,direct_e)
            assert iv.overlap(off,direct_off)
            row["direct_double_sum"]={"energy":iv.record(direct_e),
                "off_diagonal":iv.record(direct_off),"overlaps_affine_path":True}
        if X >= 8:
            logX = logn[X]
            I = iv.sub(iv.rat(12),iv.qmul(iv.LOG_TWO,16))
            d = iv.mul(I,iv.LOG_TWO)
            d0 = iv.mul(I,iv.sub(iv.qmul(iv.square(iv.LOG_TWO),F(3,2)),iv.LOG_TWO))
            asymptote = iv.add(iv.mul(d,logX),d0)
            # An outward bound for 1/X + 15.86 log2 *
            # [1/logX + (1-log2)/log^2 X].
            llo = F(logX[0],iv.S)
            error = iv.add(iv.rat(F(1,X)),
                iv.qmul(iv.LOG_TWO,F(793,50)*(1/llo+(1-F(iv.LOG_TWO[0],iv.S))/llo**2)))
            diff = iv.sub(diagonal,asymptote)
            assert max(abs(diff[0]),abs(diff[1])) <= error[1]
            row["diagonal_asymptote"]=iv.record(asymptote)
            row["explicit_diagonal_error_upper"]=iv.record(error)
            row["actual_minus_asymptote"]=iv.record(diff)
        rows.append(row)

    old_path = args.previous/"sampling/arbitrary_power_grid_certificate.json"
    old = json.loads(old_path.read_text())
    comparisons = 0
    for g in old["grids"]:
        for row in g["rows"]:
            for node in row["nodes"]:
                assert iv.overlap(point_values[node["n"]],iv.decode(node["G"]))
                comparisons += 1
    assert comparisons == 80
    I = iv.sub(iv.rat(12),iv.qmul(iv.LOG_TWO,16))
    d = iv.mul(I,iv.LOG_TWO)
    d0 = iv.mul(I,iv.sub(iv.qmul(iv.square(iv.LOG_TWO),F(3,2)),iv.LOG_TWO))
    result = {
        "schema":"EM_R15_REAL_SOURCE_GRAM_ENERGY_V1","status":"PASS",
        "arithmetic":"80-digit outward integer intervals; exact rational segment endpoints; finite atanh logarithm remainder",
        "frozen_helper_sha256":HELPER_SHA256,
        "prior_grid_certificate_sha256":sha(old_path),
        "constants":{"I":iv.record(I),"logarithmic_diagonal_coefficient":iv.record(d),
                     "diagonal_constant":iv.record(d0)},
        "rows":rows,
        "checks":{"old_point_interval_overlaps":comparisons,
            "diagonal_two_decompositions":12,
            "independent_double_sum_windows":4,
            "unordered_pairs_evaluated_in_independent_path":pair_count,
            "explicit_diagonal_asymptotic_bounds":10},
        "execution_accounting":{
            "prime_sieves":1,"prime_sieve_upper":N,
            "prime_logarithm_intervals":len(primes),
            "atanh_series_calls_including_import_log2":len(primes),
            "terms_per_atanh_series":iv.LOG_TERMS,
            "composite_logarithms":"Derived by exact prime factorization and interval addition; no extra logarithm series",
            "affine_segments_integrated":sum(r["affine_segments"] for r in rows),
            "source_diagonal_integrals":sum(r["active_source_count"] for r in rows),
            "helper_initialization_harmonic_prefixes":[256,256],
            "helper_initialization_Bernoulli_max_order":48,
            "archived_main_programs_executed":0,
            "zero_evaluations":0,
            "meaning":"This is new finite source recomputation and integration, not reuse-only zero-cost sampling"
        },
        "scope":"Finite continuous energy and exact real-source Gram decomposition; no unbounded correlation estimate is inferred",
    }
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":"PASS","windows":12,"last_window":{k:rows[-1][k] for k in
         ("X","continuous_energy","source_diagonal","off_diagonal_ordered_pair_sum")},
         "checks":result["checks"],"cost":result["execution_accounting"]},ensure_ascii=False))


if __name__ == "__main__":
    main()
