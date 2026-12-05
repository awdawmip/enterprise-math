#!/usr/bin/env python3
"""Closed-integer diagonal transfer for the original kernel and rational sources."""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import gcd
from pathlib import Path
import sys

sys.dont_write_bytecode = True
if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def maximum(X, n):
    X, n = F(X), F(n)
    if X < n <= 2*X:
        return (2/X-2/n)**2
    if 2*X < n <= 4*X:
        return 4/n**2
    if 4*X < n < 8*X:
        return (4/n-1/(2*X))**2
    return F(0)


def integral(X, n, log_value, add, scale):
    """Integral of Omega_x(n)^2/x^2, using the two true source pieces."""
    X, n = F(X), F(n)
    result = (F(0), F(0))
    for lo, hi, a, b in [(n/4, n/2, 4/n, F(-1)),
                          (n/2, n, -2/n, F(2))]:
        lo, hi = max(X, lo), min(2*X, hi)
        if hi <= lo:
            continue
        rational = a*a*(hi-lo)+b*b*(1/lo-1/hi)
        result = add(result, add((rational, rational), scale(log_value(hi/lo), 2*a*b)))
    return result


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--previous', required=True, type=Path, help='Complete frozen Round18 package')
    parser.add_argument('--output', type=Path, default=here/'integer_diagonal_certificate.json')
    args = parser.parse_args()
    old18 = args.previous.resolve()
    old17 = old18/'previous/riemann_composite_blocks_power_windows_two_box_20261203'
    old16 = old17/'previous/riemann_lattice_fifth_diagonal_gaussian_limits_20261203'
    old15 = old16/'previous/riemann_divisor_gram_critical_height_20261201'
    blocks = load('r19_frozen_blocks', old17/'arithmetic/composite_blocks.py')
    lattice = load('r19_frozen_lattice', old16/'arithmetic/sieve_lattice.py')
    primitive = lattice.load_previous(old15)
    iv = load('r19_frozen_intervals', old16/'sampling/certify_positive_box_dp.py')
    logs = {}
    def log_value(q):
        if q == 1:
            return F(0), F(0)
        if q not in logs:
            logs[q] = iv.log_iv(q)
        return logs[q]

    kernel_rows, kernel_cases, level_cases = [], 0, 0
    for X in (1, 2, 4, 8, 16):
        count = 0
        for n in range(X+1, 8*X):
            m = maximum(X, n)
            continuous = integral(X, n, log_value, iv.add, iv.scale)
            values = [blocks.omega(j, n)/j for j in range(X, 2*X+1)]
            discrete = sum((v*v for v in values), F(0))
            assert discrete-continuous[0] <= m
            assert discrete-continuous[1] >= -m
            peak = min(max(F(n, 2), F(X)), F(2*X))
            assert m == (blocks.omega(peak, n)/peak)**2
            assert m <= F(1, X*X)
            # Superlevels of h, not h^2: rational endpoints, including both
            # equality and strict-endpoint cases from the original h values.
            height_max = blocks.omega(peak, n)/peak
            for j in range(9):
                q = height_max*F(j, 8)
                actual_count = sum(v > q for v in values)
                if q >= F(2, n):
                    length = F(0)
                else:
                    lo = max(F(X), 1/(F(4, n)-q))
                    hi = min(F(2*X), 2/(q+F(2, n)))
                    length = max(F(0), hi-lo)
                assert abs(actual_count-length) <= 1
                level_cases += 1
            count += 1
        kernel_cases += count
        kernel_rows.append({'X': X, 'source_cases': count, 'level_cases': 9*count})

    mu, phi = primitive.sieve_mu_phi(10)
    rows, source_values, updates, observations = [], 0, 0, 0
    for X, R, W in [(16, 3, 2), (32, 6, 6), (64, 10, 6)]:
        lam = lattice.weights(R, mu, phi)
        values = [F(0)]*(8*X+1)
        for d in range(1, R+1):
            for n in range(d, 8*X+1, d):
                values[n] += lam[d]
                updates += 1
        source_values += 8*X
        bad = [v if n and gcd(n, W)>1 else F(0) for n,v in enumerate(values)]
        squares = [v*v for v in bad]
        q0, q1, q2 = [blocks.prefix(squares, power) for power in (0, 1, 2)]
        p0, p1 = [blocks.prefix(bad, power) for power in (0, 1)]
        discrete = sum((blocks.source_diagonal_at(j,q0,q1,q2)/j**2
                        for j in range(X,2*X+1)), F(0))
        energy = sum((blocks.observation(j,p0,p1)**2/j**2
                      for j in range(X,2*X+1)), F(0))
        observations += X+1
        continuous = (F(0),F(0))
        cap = F(0)
        for n in range(X+1,8*X):
            if not squares[n]:
                continue
            continuous = iv.add(continuous, iv.scale(
                integral(X,n,log_value,iv.add,iv.scale),squares[n]))
            cap += squares[n]*maximum(X,n)
        assert continuous[1]-cap <= discrete <= continuous[0]+cap
        rows.append({'X':X,'R':R,'W':W,'bad_closed_diagonal':str(discrete),
                     'bad_continuous_diagonal':iv.out(continuous),
                     'proved_exact_source_cap':str(cap),
                     'bad_closed_energy':str(energy),
                     'bad_closed_off_diagonal':str(energy-discrete),
                     'comparison':'CERTIFIED_SOURCE_CAP'})

    log2 = log_value(F(2))
    probe = integral(2,6,log_value,iv.add,iv.scale)
    predicted = iv.add((F(19,18),F(19,18)),iv.scale(log2,F(-4,3)))
    assert max(probe[0],predicted[0]) <= min(probe[1],predicted[1])
    files = [old17/'arithmetic/composite_blocks.py',old16/'arithmetic/sieve_lattice.py',
             old15/'arithmetic/certify_divisor_projection.py',
             old16/'sampling/certify_positive_box_dp.py']
    result = {'schema':'EM_R19_INTEGER_DIAGONAL_V1','status':'PASS_EXACT_INTERVAL',
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'kernel_rows':kernel_rows,'kernel_cases':kernel_cases,'level_cases':level_cases,
              'actual_bad_source_rows':rows,'source_probe_integral':iv.out(probe),
              'frozen_dependencies':[{'path':str(p.relative_to(old18)),
                    'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files],
              'cost':{'mu_phi_sieve_limit':10,'kernel_source_cases':kernel_cases,
                      'rational_superlevel_cases':level_cases,'actual_source_values':source_values,
                      'divisor_updates':updates,'actual_B_node_observations':observations,
                      'distinct_rational_log_arguments':len(logs),
                      'finite_log_series_calls':iv.COUNTERS['log_series_calls'],
                      'new_G_queries':0,'new_ordinary_prime_weight_logs':0,
                      'new_zero_queries':0,'archived_main_programs_executed':0},
              'scope':'Finite single-source and actual rational composite-source checks. The all-parameter layer-cake proof and asymptotic transfer are separately written; no finite onset for that asymptotic is certified.'}
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'cost':result['cost']}))


if __name__ == '__main__':
    main()
