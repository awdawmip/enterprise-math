#!/usr/bin/env python3
"""Exact finite author checks for the harmonic-mean bridge theorem.

No prime sieve, transcendental evaluation, or previous certificate replay.
"""
from fractions import Fraction as Q
import json
from pathlib import Path
import random


def beta(a, b):
    return Q(1, a) - Q(1, b)


def weights(a, b):
    return [Q(1, n * (n + 1)) / beta(a, b) for n in range(a, b)]


def hmean(f, a, b):
    return sum((v * f[n] for n, v in zip(range(a, b), weights(a, b))), Q(0))


def omega(m, a, b, c, d):
    if m <= a or m >= d:
        return Q(0)
    if m < b:
        return (Q(1, a) - Q(1, m)) / beta(a, b)
    if m <= c:
        return Q(1)
    return (Q(1, m) - Q(1, d)) / beta(c, d)


def pos(x):
    return max(Q(0), x)


def statistic(vals, X):
    d = 1
    best = Q(0)
    while d < len(vals):
        best = max(best, sum((pos(vals[i+d] - vals[i]) ** 2
                             for i in range(len(vals) - d)), Q(0)) / (X*d))
        d *= 2
    return best


def outward_decimal(v, places=40):
    scale = 10**places
    lo = v.numerator*scale//v.denominator
    hi = -((-v.numerator*scale)//v.denominator)
    def display(n):
        return f'{n//scale}.{n%scale:0{places}d}'
    return [display(lo),display(hi)]


def main():
    rng = random.Random(20261129)
    counts = dict(weight_geometries=0, source_trapezoids=0,
                  nonnegative_coefficients=0, background_identities=0,
                  mean_comparisons=0, statistic_comparisons=0,
                  finite_road_identity=0, positive_source_parabola=0,
                  sawtooth_windows=0, sawtooth_bridges=0)
    for a in range(1, 25):
        for r in (1, 2, 3, 5, 8):
            b = a+r
            ww = weights(a, b)
            assert sum(ww, Q(0)) == 1
            assert all(v > 0 for v in ww)
            assert all(abs(r*v-1) <= Q(r-1, a) for v in ww)
            counts['weight_geometries'] += 1
            for gap, r2 in ((0, 1), (0, r), (2, 3), (7, 8)):
                c, d = b+gap, b+gap+r2
                bs = [Q(0)] + [Q(rng.randint(-9, 3), 3) for _ in range(d)]
                f = [Q(0)]
                for v in bs[1:]:
                    f.append(f[-1]+v)
                coeff = [omega(m, a, b, c, d) for m in range(1, d+1)]
                assert all(0 <= v <= 1 for v in coeff)
                counts['nonnegative_coefficients'] += len(coeff)
                assert hmean(f, c, d)-hmean(f, a, b) == sum(
                    (v*bs[m] for m, v in enumerate(coeff, 1)), Q(0))
                counts['source_trapezoids'] += 1
                left_pos = sum((Q(1, n+1) for n in range(a, b)), Q(0))/beta(a,b)
                right_pos = sum((Q(1, n+1) for n in range(c, d)), Q(0))/beta(c,d)
                assert sum(coeff, Q(0)) == right_pos-left_pos
                counts['background_identities'] += 1

    for k in range(1, 8):
        X = 2**k
        for sample in range(5):
            f = [Q(0)] * (2*X)
            f[X] = Q(rng.randint(-13, 13), 3)
            for n in range(X+1, 2*X):
                f[n] = f[n-1] + Q(rng.randint(-15, 3), 3)
            mx = max(abs(v) for v in f[X:2*X])
            for s in range(k):
                r = 2**s
                wh, wu = [], []
                for a in range(X, 2*X, r):
                    h = hmean(f, a, a+r)
                    u = sum(f[a:a+r], Q(0))/r
                    assert abs(h-u) <= Q(r-1, X)*mx
                    counts['mean_comparisons'] += 1
                    wh.append(h)
                    wu.append(u)
                ch, cu = statistic(wh, X), statistic(wu, X)
                assert ch <= 2*cu + Q(8*r, X*X)*mx*mx
                counts['statistic_comparisons'] += 1

    # Removing R_N from the exact road leaves this purely rational expression.
    # The constant 1+2*gamma cancels, so an arbitrary rational constant suffices.
    for sample in range(9):
        limit = 48
        D = [Q(0), Q(0)] + [Q(rng.randint(0, 15), 4) for _ in range(limit-1)]
        harm, ps = Q(0), Q(0)
        qbar, f = [Q(0)]*(limit+1), [Q(0)]*(limit+1)
        for n in range(1, limit+1):
            harm += Q(1, n)
            ps += D[n]
            f[n] = n-ps
            qbar[n] = n*(Q(7, 5)-harm) + sum(
                ((Q(n,m)-1)*D[m] for m in range(1,n+1)), Q(0))
        for N in range(1, limit):
            for T in (N+1, min(limit, N+5), limit):
                lhs = qbar[N] - Q(N,T)*qbar[T]
                rhs = N*sum((f[n]/(n*(n+1)) for n in range(N,T)), Q(0))
                assert lhs == rhs
                counts['finite_road_identity'] += 1

    # Exact rational model q'' = -1/X + nonnegative atoms. It checks the
    # source direction and sharp background coefficient in the comparison.
    for X in (2, 4, 8, 16, 32):
        for r in (1, 2, 3, 5):
            a, b = X, X+r
            D = {m: Q(rng.randint(0, 7), 3) for m in range(a+1,b)}
            def road(t):
                return -t*t/(2*X)+sum((dm*pos(t-m) for m, dm in D.items()), Q(0))
            qa, qb = road(Q(a)), road(Q(b))
            for v in range(8*r+1):
                t = Q(a)+Q(v,8)
                line = (b-t)*qa/r+(t-a)*qb/r
                assert road(t)-line <= (t-a)*(b-t)/(2*X)
                counts['positive_source_parabola'] += 1

    # This source has unit upper increments and a truly costly cross-window
    # bridge although all within-window harmonic statistics remain bounded.
    c = Q(0)
    rows = []
    previous = None
    for k in range(1, 13):
        X, r = 2**k, 2**(3*k//4)
        M = X//r
        f = [Q(0)]*(2*X)
        for n in range(X,2*X):
            f[n] = c+(n-X)%r
        hh = [hmean(f,a,a+r) for a in range(X,2*X,r)]
        cc = statistic(hh,X)
        assert cc <= Q(r**4,16*X**3) <= Q(1,16)
        counts['sawtooth_windows'] += 1
        if previous is not None:
            oldX, oldr, oldlast = previous
            bridge = pos(hh[0]-oldlast)**2/oldX
            assert bridge >= Q(oldr**2,4*oldX)
            counts['sawtooth_bridges'] += 1
        else:
            bridge = None
        rows.append({'k':k,'X':X,'r':r,'M':M,
                     'C_h_outward_interval':outward_decimal(cc),
                     'previous_bridge_outward_interval':outward_decimal(bridge) if bridge is not None else None})
        previous = X,r,hh[-1]
        c += r

    certificate = {
        'schema':'EM_HARMONIC_BRIDGE_AUTHOR_CHECK_V1',
        'date':'2026-11-29',
        'proof':'HARMONIC_MEANS_WITH_COHERENT_BRIDGES.md',
        'arithmetic':'fractions.Fraction; exact rational comparisons',
        'seed':20261129,
        'counts':counts,
        'sawtooth_samples':rows,
        'scope':'Finite author checks of identities, signs, normalization and endpoint indexing. Unbounded conclusions are proved analytically in the companion note.',
        'prime_sieve_calls':0,
        'logarithm_calls':0,
        'formal_result_or_independent_review':False,
    }
    out = Path(__file__).with_name('harmonic_bridge_certificate.json')
    out.write_text(json.dumps(certificate,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'certificate':str(out),'counts':counts},ensure_ascii=False))


if __name__ == '__main__':
    main()
