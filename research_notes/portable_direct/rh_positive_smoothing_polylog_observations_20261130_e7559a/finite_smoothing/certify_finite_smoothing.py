#!/usr/bin/env python3
"""Finite positive log-box averages, rigorous integer-interval certificate.

The archived helper is imported, never run as a program. All certified real
arithmetic uses outward integer endpoints divided by 10**80. Every source
kernel is evaluated in two different integral representations. No binary
floating-point value is used for a mathematical decision or certificate.
"""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
from math import factorial, comb
import argparse
import hashlib
import importlib.util
import json


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unique(root, name):
    paths = list(root.rglob(name))
    assert len(paths) == 1, (name, len(paths))
    return paths[0]


def sieve(limit):
    prime = [True] * (limit + 1)
    prime[0:2] = [False, False]
    p = 2
    while p * p <= limit:
        if prime[p]:
            for n in range(p*p, limit+1, p):
                prime[n] = False
        p += 1
    return prime, [p for p in range(2, limit+1) if prime[p]]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--previous', type=Path, required=True)
    parser.add_argument('--input', type=Path,
                        default=Path(__file__).with_name('fixed_input.json'))
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).with_name('finite_smoothing_certificate.json'))
    args = parser.parse_args()
    inp = json.loads(args.input.read_text())
    helper_path = unique(args.previous, 'certify_fast_harmonic_energy.py')
    spec = importlib.util.spec_from_file_location('archived_iv', helper_path)
    iv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(iv)
    assert iv.DIGITS == inp['precision_decimal_digits']
    max_j = max(inp['box_counts'])
    ratios = [Q(1) + Q(1, 4*j*(j+1)) for j in range(1, max_j+1)]
    rtotal = Q(1)
    for r in ratios:
        rtotal *= r
    top = 4 * max(inp['centers']) * rtotal
    limit = (top.numerator + top.denominator-1)//top.denominator
    isprime, primes = sieve(limit)
    logs = {2: iv.LOG_TWO}
    for p in primes:
        if p != 2:
            logs[p] = iv.log_int(p)
    # These are four genuinely new rational logarithm evaluations. They are
    # counted even though prime-factor expressions could also produce them.
    hlogs = [iv.log_unit(r.numerator, r.denominator) for r in ratios]
    counts = {'primitive_evaluations': 0, 'density_segments': 0,
              'source_kernel_evaluations': 0, 'source_cross_checks': 0,
              'rational_log_assemblies': 0, 'primitive_derivative_checks': 0,
              'source_hinge_checks': 0, 'wallis_product_checks': 0,
              'gaussian_constant_checks': 0, 'positive_sample_checks': 0}

    def inv(v):
        assert v[0] > 0
        return iv.S**2//v[1], iv.ceildiv(iv.S**2, v[0])

    def div(a, b):
        return iv.mul(a, inv(b))

    @cache
    def log_integer_factored(n):
        assert n >= 1
        remain = n
        ans = iv.ZERO
        for p in primes:
            if p*p > remain:
                break
            e = 0
            while remain % p == 0:
                e += 1
                remain //= p
            if e:
                ans = iv.add(ans, iv.qmul(logs[p], e))
        if remain != 1:
            assert remain in logs, (n, remain)
            ans = iv.add(ans, logs[remain])
        return ans

    @cache
    def logr(v):
        v = Q(v)
        assert v > 0
        counts['rational_log_assemblies'] += 1
        return iv.sub(log_integer_factored(v.numerator),
                      log_integer_factored(v.denominator))

    def powers(v, degree):
        out = [iv.ONE]
        for _ in range(degree):
            out.append(iv.mul(out[-1], v))
        return out

    # Verify the newly evaluated r_j logs overlap independently assembled
    # expressions in prime logs. Use the direct rational logs for denominators.
    for r, h in zip(ratios, hlogs):
        assert iv.overlap(h, logr(r))
        assert h[0] > 0

    def subsets(j):
        out = []
        for mask in range(1 << j):
            r, h, pop = Q(1), iv.ZERO, 0
            for i in range(j):
                if (mask >> i) & 1:
                    r *= ratios[i]
                    h = iv.add(h, hlogs[i])
                    pop += 1
            out.append((r, h, pop))
        return out

    def ej(v, lv, j):
        counts['primitive_evaluations'] += 1
        if v <= 1:
            return iv.ZERO
        ps = powers(lv, j)
        poly = iv.total(iv.qmul(ps[k], Q(1, factorial(k)))
                        for k in range(j+1))
        return iv.sub(iv.rat(v), poly)

    def source_kernel(x, n, j, subs, rj, hprod):
        counts['source_kernel_evaluations'] += 1
        if n <= x or n >= 4*x*rj:
            return iv.ZERO
        base = iv.sub(logr(x), logr(Q(n)))
        vals = []
        for rs, hs, pop in subs:
            value = iv.ZERO
            for scale, coefficient in ((4, 1), (2, -3), (1, 2)):
                v = Q(scale*x, n) * rs
                lv = iv.add(iv.add(base, hs),
                            iv.qmul(iv.LOG_TWO, {1:0, 2:1, 4:2}[scale]))
                value = iv.add(value, iv.qmul(ej(v, lv, j), coefficient))
            vals.append(iv.qmul(value, (-1)**(j-pop)))
        return div(iv.total(vals), hprod)

    def density_kernel(x, n, j, subs, rj, hprod):
        if n <= x or n >= 4*x*rj:
            return iv.ZERO
        d = j-1
        out = iv.ZERO
        for rs, hs, pop in subs:
            for left, right, ce, cc in (
                    (Q(n, 4*x), Q(n, 2*x), Q(4*x, n), Q(-1)),
                    (Q(n, 2*x), Q(n, x), Q(-2*x, n), Q(2))):
                # All order/clipping decisions use exact rational endpoints
                # e**v. The logarithm itself is never compared heuristically.
                a, b = max(Q(1), rs, left), min(rj, right)
                if a >= b:
                    continue
                counts['density_segments'] += 1

                def primitive(r):
                    # hs is separately certified log(rs); logr(r) is factored.
                    w = iv.sub(logr(r), hs)
                    ps = powers(w, d+1)
                    ep = iv.total(iv.qmul(ps[k],
                        Q((-1)**(d-k)*factorial(d), factorial(k)))
                        for k in range(d+1))
                    ep = iv.qmul(ep, r*ce)
                    cp = iv.qmul(ps[d+1], cc/Q(d+1))
                    return iv.add(ep, cp)

                val = iv.sub(primitive(b), primitive(a))
                out = iv.add(out, iv.qmul(val, (-1)**pop))
        return div(iv.qmul(out, Q(1, factorial(d))), hprod)

    # Exact formal derivative: (d/dw+1)P_d(w)=w**d.
    for d in range(inp['formula_checks_max_degree']+1):
        cs = [Q((-1)**(d-k)*factorial(d), factorial(k))
              for k in range(d+1)]
        for k in range(d+1):
            value = cs[k] + ((k+1)*cs[k+1] if k < d else 0)
            assert value == (1 if k == d else 0)
            counts['primitive_derivative_checks'] += 1

    # Exact source decomposition, including every breakpoint and phases outside.
    for denominator in range(1, 33):
        for numerator in range(1, 2*denominator+1):
            z = Q(numerator, denominator)  # x/n
            original = (2-2*z if Q(1,2) <= z < 1 else
                        4*z-1 if Q(1,4) < z < Q(1,2) else Q(0))
            hinge = max(4*z-1, 0)-3*max(2*z-1, 0)+2*max(z-1, 0)
            assert original == hinge
            counts['source_hinge_checks'] += 1

    rj, wj = Q(1), Q(1)
    for j in range(1, inp['wallis_product_checks']+1):
        rj *= Q((2*j+1)**2, 4*j*(j+1))
        wj *= Q(4*j*j, 4*j*j-1)
        assert rj*wj == Q(2*j+1, j+1)
        assert rj < Q(4,3)
        counts['wallis_product_checks'] += 1

    # Exact rational majorant algebra; this does NOT claim to compute the
    # infinite-tail Gaussian nodes or moments.
    for r in range(1, inp['gaussian_tail_constant_checks']+1):
        j = 4*r
        raw = Q(4,3) * 18**(2*r-1) * factorial(2*r-1)**2
        raw *= Q(2*factorial(r), 96**r*j**(3*r)*factorial(2*r))
        bound = Q(1, 27*r*r) * Q(27*r**3, 2*j**3)**r
        assert raw <= bound < Q(1, 27*r*r*4**r)
        counts['gaussian_constant_checks'] += 1

    samples, pulses = [], []
    max_kernel_width = 0
    max_sample_width = 0
    for j in inp['box_counts']:
        subs = subsets(j)
        rj = subs[-1][0]
        hprod = iv.ONE
        for h in hlogs[:j]:
            hprod = iv.mul(hprod, h)
        assert hprod[0] > 0
        for x in inp['centers']:
            source_top = 4*x*rj
            source_max = (source_top.numerator-1)//source_top.denominator
            kernels, prime_kernels = [], []
            for n in range(x+1, source_max+1):
                a = source_kernel(x, n, j, subs, rj, hprod)
                b = density_kernel(x, n, j, subs, rj, hprod)
                assert iv.overlap(a, b), (x, n, j, a, b)
                counts['source_cross_checks'] += 1
                # Both integral representations and analytic 0<=K<=1 hold.
                k = max(a[0], b[0], 0), min(a[1], b[1], iv.S)
                assert k[0] <= k[1]
                max_kernel_width = max(max_kernel_width, k[1]-k[0])
                kernels.append(k)
                if isprime[n]:
                    prime_kernels.append(iv.mul(k, logs[n]))
                pulses.append({'J':j, 'x':x, 'n':n,
                    'is_prime':isprime[n], 'kernel':iv.record(k),
                    'difference_between_formula_enclosures':iv.record(iv.sub(a,b))})
            z = iv.total(kernels)
            theta = iv.total(prime_kernels)
            result = iv.sub(z, theta)
            upper_z = iv.add(iv.qmul(iv.LOG_TWO, 2*x*rj), iv.rat(2))
            assert z[1] <= upper_z[0]
            assert result[0] > 0, (j,x,result)
            counts['positive_sample_checks'] += 1
            max_sample_width = max(max_sample_width, result[1]-result[0])
            samples.append({'J':j, 'x':x, 'R_J':str(rj),
                'first_source':x+1, 'last_source':source_max,
                'source_count':len(kernels),
                'prime_count_in_source_range':len(prime_kernels),
                'integer_background':iv.record(z), 'prime_mass':iv.record(theta),
                'F_J':iv.record(result), 'background_upper_bound':iv.record(upper_z)})

    out = {'schema':'em-positive-multiplicative-boxes-certificate-v1',
           'status':'AUTHOR_FINITE_CERTIFICATE_NOT_INDEPENDENT_REVIEW',
           'source_predecessor':inp['source_predecessor'],
           'dependencies':{'input_sha256':sha(args.input),
                           'script_sha256':sha(Path(__file__)),
                           'archived_helper_relative_path':str(helper_path.relative_to(args.previous)),
                           'archived_helper_sha256':sha(helper_path)},
           'arithmetic':{'kind':'outward integer intervals',
                         'denominator':str(iv.S),
                         'binary_floating_point_used':False,
                         'interval_intersection_with_proved_0_1':True,
                         'old_main_programs_run':False},
           'source_cost':{'sieve_limit':limit,'sieved_prime_count':len(primes),
                 'distinct_integer_prime_logs':len(primes),
                 'new_rational_logs':len(hlogs),
                 'log2_import_evaluation':1,
                 'other_log_unit_evaluations':len(primes)-1+len(hlogs),
                 'total_log_unit_evaluations_including_import':len(primes)+len(hlogs),
                 'terms_per_log_unit':iv.LOG_TERMS,
                 'helper_import_harmonic_prefix_terms_per_order':iv.ANCHOR,
                 'helper_import_harmonic_orders':2,
                 'helper_import_Bernoulli_max_order':2*iv.ORDER,
                 'exponential_evaluations':0,
                 'finite_kernel_terms_per_source':{str(j):3*(1<<j) for j in inp['box_counts']},
                 'all_integers_including_composites_retained':True},
           'counts':counts,
           'max_kernel_enclosure_width':str(Q(max_kernel_width,iv.S)),
           'max_FJ_enclosure_width':str(Q(max_sample_width,iv.S)),
           'box_parameters':[{'j':j,'r_j':str(r),'h_j':iv.record(h)}
                             for j,(r,h) in enumerate(zip(ratios,hlogs),1)],
           'samples':samples, 'source_pulses':pulses,
           'not_certified_here':['Infinite-tail Gaussian quadrature nodes or weights',
                 'Uniform unbounded-window arithmetic deficit estimate',
                 'Original-road anchor control',
                 'End-to-end polylogarithmic acquisition cost']}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'output':str(args.output),'counts':counts,
        'sieve_limit':limit,'prime_logs':len(primes),'new_rational_logs':len(hlogs),
        'max_FJ_enclosure_width':out['max_FJ_enclosure_width'],
        'samples':[{'J':v['J'],'x':v['x'],'lower':v['F_J']['lower'],
                    'upper':v['F_J']['upper']} for v in samples]},ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
