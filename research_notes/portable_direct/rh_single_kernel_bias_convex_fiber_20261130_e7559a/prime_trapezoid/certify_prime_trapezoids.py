#!/usr/bin/env python3
"""New single-trapezoid prime observations, using outward integer intervals.

The archived interval primitives are reused; no archived certificate generator
is run. One new sieve/log pass supplies these new observations. Complete
integer backgrounds and prime-power corrections remain explicit.
"""
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import isqrt
from pathlib import Path
import sys
sys.dont_write_bytecode = True


def locate(root, name):
    matches = list(root.rglob(name))
    if len(matches) != 1:
        raise ValueError((name, len(matches)))
    return matches[0]


def omega(N, m):
    if N < m <= 2*N:
        return F(2*(m-N), m)
    if 2*N < m < 4*N:
        return F(4*N-m, m)
    return F(0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--previous', type=Path, required=True)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('prime_trapezoid_certificate.json'))
    args = parser.parse_args()
    helper = locate(args.previous, 'certify_fast_harmonic_energy.py')
    spec = importlib.util.spec_from_file_location('r11_trapezoid_intervals', helper)
    iv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(iv)
    S = iv.S
    limit = 32768
    spf = list(range(limit+1))
    for p in range(2, isqrt(limit)+1):
        if spf[p] == p:
            for n in range(p*p, limit+1, p):
                if spf[n] == n:
                    spf[n] = p
    primes = [p for p in range(2, limit+1) if spf[p] == p]
    logs = {p: iv.LOG_TWO if p == 2 else iv.log_int(p) for p in primes}
    lam = [iv.ZERO]*(limit+1)
    for p in primes:
        n = p
        while n <= limit:
            lam[n] = logs[p]
            n *= p

    # Prefix pairs retain source zeroth and inverse-integer moments.
    integer0 = [iv.ZERO]
    integer1 = [iv.ZERO]
    prime0 = [iv.ZERO]
    prime1 = [iv.ZERO]
    power0 = [iv.ZERO]
    power1 = [iv.ZERO]
    harmonic_F = [iv.ZERO]
    for n in range(1, limit+1):
        pv = logs.get(n, iv.ZERO)
        integer0.append((n*S, n*S))
        integer1.append(iv.add(integer1[-1], iv.qmul(iv.ONE, 1, n)))
        prime0.append(iv.add(prime0[-1], pv))
        prime1.append(iv.add(prime1[-1], iv.qmul(pv, 1, n)))
        power0.append(iv.add(power0[-1], lam[n]))
        power1.append(iv.add(power1[-1], iv.qmul(lam[n], 1, n)))
        deficit = iv.sub(integer0[n], prime0[n])
        harmonic_F.append(iv.add(harmonic_F[-1], iv.qmul(deficit, 1, n*(n+1))))

    def kernel_sum(N, p0, p1):
        return iv.total([iv.qmul(p0[2*N], 3), iv.qmul(p0[N], -2), iv.neg(p0[4*N]),
                         iv.qmul(p1[N], 2*N), iv.qmul(p1[2*N], -6*N), iv.qmul(p1[4*N], 4*N)])

    checks = {'harmonic_mean_kernel_identities': 0, 'prime_power_decompositions': 0,
              'background_bounds': 0, 'single_source_full_road_identities': 0,
              'full_history_pulse_cancellations': 0, 'direct_prime_kernel_checks': 0,
              'nonnegative_direct_kernel_coefficients': 0, 'matching_envelope_checks': 0}
    gvalues, tvalues, kvals, qvals = {}, {}, {}, {}
    for N in range(2, limit//4+1):
        z = kernel_sum(N, integer0, integer1)
        prime_sum = kernel_sum(N, prime0, prime1)
        all_power_sum = kernel_sum(N, power0, power1)
        g = iv.sub(z, prime_sum)
        k = iv.sub(iv.qmul(iv.LOG_TWO, 2*N), z)
        q = iv.sub(all_power_sum, prime_sum)
        t = iv.sub(iv.qmul(iv.LOG_TWO, 2*N), all_power_sum)
        direct_H = iv.sub(iv.qmul(iv.sub(harmonic_F[4*N-1], harmonic_F[2*N-1]), 4*N),
                         iv.qmul(iv.sub(harmonic_F[2*N-1], harmonic_F[N-1]), 2*N))
        assert iv.overlap(g, direct_H)
        assert iv.overlap(t, iv.sub(iv.add(g, k), q))
        assert k[0] > 0 and k[1] < iv.qmul(iv.LOG_TWO, 1, 3*N)[0]
        assert z[1] < iv.qmul(iv.LOG_TWO, 2*N)[0]
        assert q[0] >= 0 or iv.overlap(q, iv.ZERO)
        checks['harmonic_mean_kernel_identities'] += 1
        checks['prime_power_decompositions'] += 1
        checks['background_bounds'] += 1
        gvalues[N], tvalues[N], kvals[N], qvals[N] = g, t, k, q

    # Rational single-source pulses independently verify the original road
    # kernel, including source positions before and at every boundary.
    for N in range(2, 67):
        for m in range(1, 4*N+2):
            road = lambda y: max(F(y-m, m), F(0))
            value = 3*road(2*N)-road(4*N)-2*road(N)
            assert value == -omega(N, m)
            checks['single_source_full_road_identities'] += 1
            if m <= N or m >= 4*N:
                assert value == 0
                checks['full_history_pulse_cancellations'] += 1
        for typ in range(5):
            errors = {m: F(((m*(typ+3)) % 17)-8, 8) for m in range(N+1, 4*N)}
            error = sum((omega(N,m)*v for m,v in errors.items()), F(0))
            mass = sum((omega(N,m) for m in errors), F(0))
            assert abs(error) <= mass
            checks['matching_envelope_checks'] += 1

    def energy(values, X):
        return iv.total(iv.qmul(iv.square(iv.positive(values[n])), 1, n*n) for n in range(X, 2*X+1))

    rows, node_set = [], set()
    for k in range(1, 13):
        X = 1 << k
        r = 1 << (k//2)
        nodes = list(range(X, 2*X+1, r))
        node_set.update(nodes)
        mus = [iv.ZERO for _ in nodes]
        interp_energy = iv.ZERO
        for i, (a,b) in enumerate(zip(nodes, nodes[1:])):
            for n in range(a,b):
                mus[i] = iv.add(mus[i], iv.rat(F(b-n, r*n*n)))
                mus[i+1] = iv.add(mus[i+1], iv.rat(F(n-a, r*n*n)))
                v = iv.add(iv.qmul(gvalues[a], b-n, r), iv.qmul(gvalues[b], n-a, r))
                interp_energy = iv.add(interp_energy, iv.qmul(iv.square(iv.positive(v)), 1, n*n))
        mus[-1] = iv.add(mus[-1], iv.rat(F(1, 4*X*X)))
        interp_energy = iv.add(interp_energy, iv.qmul(iv.square(iv.positive(gvalues[2*X])), 1, 4*X*X))
        anchor_g = iv.total(iv.mul(mu, iv.square(iv.positive(gvalues[n]))) for n,mu in zip(nodes,mus))
        anchor_t = iv.total(iv.mul(mu, iv.square(iv.positive(tvalues[n]))) for n,mu in zip(nodes,mus))
        assert interp_energy[0] <= anchor_g[1]
        max_g = (max(gvalues[n][0] for n in nodes), max(gvalues[n][1] for n in nodes))
        rows.append({'k':k,'X':X,'r':r,'M':X//r,'node_count':len(nodes),
                     'ordinary_prime_full_energy':iv.record(energy(gvalues,X)),
                     'all_prime_power_full_energy':iv.record(energy(tvalues,X)),
                     'ordinary_prime_sample_energy':iv.record(anchor_g),
                     'all_prime_power_sample_energy':iv.record(anchor_t),
                     'ordinary_prime_interpolant_energy':iv.record(interp_energy),
                     'max_positive_node_squared_over_X':iv.record(iv.qmul(iv.square(iv.positive(max_g)),1,X)),
                     'positive_integer_centers':sum(gvalues[n][0]>0 for n in range(X,2*X+1)),
                     'nonpositive_integer_centers':sum(gvalues[n][1]<=0 for n in range(X,2*X+1)),
                     'undecided_integer_signs':sum(gvalues[n][0]<=0<gvalues[n][1] for n in range(X,2*X+1)),
                     'nodes':[{'n':n,'G':iv.record(gvalues[n]),'T_star':iv.record(tvalues[n]),
                               'K':iv.record(kvals[n]),'Q_prime_powers':iv.record(qvals[n]),
                               'mu':iv.record(mu)} for n,mu in zip(nodes,mus)]})

    # Independent direct kernel accumulation at every new sparse observation.
    for N in sorted(node_set):
        direct = iv.ZERO
        for m in range(N+1,4*N):
            coeff = omega(N,m)
            assert 0 <= coeff <= 1
            src = iv.sub(iv.ONE, logs.get(m,iv.ZERO))
            direct = iv.add(direct, iv.qmul(src,coeff))
            checks['nonnegative_direct_kernel_coefficients'] += 1
        assert iv.overlap(direct,gvalues[N])
        checks['direct_prime_kernel_checks'] += 1

    dependencies = [{'path_in_previous':str(helper.relative_to(args.previous)),
                     'sha256':hashlib.sha256(helper.read_bytes()).hexdigest()}]
    out = {'schema':'EM_SINGLE_TRAPEZOID_PRIME_CERTIFICATE_V1','date':'2026-11-30',
           'status':'PASS','arithmetic':'80-digit outward integer intervals; archived finite-atanh primitives; no floating-point sign decisions',
           'dependencies':dependencies,'checks':checks,
           'counts':{'new_sieves':1,'largest_sieve_integer':limit,'prime_log_intervals':len(primes),
                     'new_log_int_calls_beyond_helper_initialization':len(primes)-1,
                     'helper_initialization_logarithm_arguments':[2],
                     'new_finite_atanh_series_count':len(primes),
                     'new_integer_G_values':len(gvalues),'closed_windows':len(rows),
                     'strict_positive_integer_G_values':sum(v[0]>0 for v in gvalues.values()),
                     'nonpositive_integer_G_values':sum(v[1]<=0 for v in gvalues.values()),
                     'undecided_integer_G_values':sum(v[0]<=0<v[1] for v in gvalues.values()),
                     'distinct_sparse_centers':len(node_set),'sparse_center_appearances':sum(z['node_count'] for z in rows),
                     'new_full_road_q_value_calls':0,'new_thickness_exponentials':0,'old_certificate_programs_executed':0},
           'rows':rows,'sample_at_8192':{'G':iv.record(gvalues[8192]),'T_star':iv.record(tvalues[8192]),
                                       'K':iv.record(kvals[8192]),'Q_prime_powers':iv.record(qvals[8192])},
           'scope':'Finite new single-kernel observations. All sources through32768 retained. The last complete center window is[4096,8192] because each center uses sources up to4N. No unbounded prime estimate or end-to-end sublinear algorithm follows.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(out['counts']))
    print(json.dumps(checks))
    for row in rows:
        print(row['X'],row['ordinary_prime_full_energy']['lower'],row['ordinary_prime_sample_energy']['lower'],row['all_prime_power_full_energy']['lower'])


if __name__ == '__main__':
    main()
