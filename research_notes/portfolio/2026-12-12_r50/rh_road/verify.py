"""Exact finite checks for collision identities and lower bounds on analytic coefficients."""
from fractions import Fraction as F
from itertools import product
from math import comb
import json


def floor_scaled(x, scale):
    return (x.numerator*scale)//x.denominator


def log_bounds(u):
    n, scale = 22, 10**14

    def atanh_log(x):
        assert 1 <= x <= 2
        r = (x-1)/(x+1)
        y = 2*sum(r**(2*k+1)/(2*k+1) for k in range(n))
        return y, y+2*r**(2*n+1)/((2*n+1)*(1-r*r))

    v, k = F(u), 0
    assert v >= 1
    while v >= 2:
        v /= 2
        k += 1
    low, high = atanh_log(v)
    a, b = atanh_log(F(2))
    return F(floor_scaled(low+k*a, scale), scale), F(1+floor_scaled(high+k*b, scale), scale)


def pi_bounds():
    def atan(n):
        r = F(1, n)
        partial = sum((-1)**k*r**(2*k+1)/(2*k+1) for k in range(12))
        return partial, partial+r**25/25

    a, b = atan(5)
    c, d = atan(239)
    return 16*a-4*d, 16*b-4*c


def enclosure():
    n = 2048
    pi0, pi1 = pi_bounds()
    assert F(314159, 100000) < pi0 < pi1 < F(314160, 100000)
    bounds = [log_bounds(i) for i in range(1, n+1)]
    l0, l1 = bounds[-1]
    # For decreasing positive f on [n,infinity), the sum-minus-integral
    # error after n is between -f(n) and zero.
    harmonic = sum(F(1, i) for i in range(1, n+1))
    g0, g1 = harmonic-l1-F(1, n), harmonic-l0
    t0 = sum(a/i for i, (a, b) in enumerate(bounds, 1))-l1*l1/2-l1/n
    t1 = sum(b/i for i, (a, b) in enumerate(bounds, 1))-l0*l0/2
    lpi0, lpi1 = log_bounds(4*pi0)[0], log_bounds(4*pi1)[1]
    assert g0 > 0 and 0 < 2+g0-lpi1 < 2+g1-lpi0 < F(1, 20)
    d0, d1 = g0+lpi0, g1+lpi1
    a0 = d0*d0/2+7*pi0*pi0/24-2-4*g1*g1-6*t1-2*g1
    a1 = d1*d1/2+7*pi1*pi1/24-2-4*g0*g0-6*t0-2*g0
    assert a0 > F(18, 5)
    assert log_bounds(F(8))[1] < F(21, 10)
    assert log_bounds(6/pi0)[1] < F(7, 10)
    assert log_bounds(pi0)[0] > 1
    f_int = F(3, 128)+(1+log_bounds(6/pi0)[1])/16
    assert f_int < F(13, 100)
    q = a0-(3+log_bounds(8)[1])/20-f_int
    dis = q+F(1, 3)-pi1*pi1/72
    assert q > F(16, 5) and dis > F(339, 100)

    def out(l, u):
        return [floor_scaled(l, 10**6), 1+floor_scaled(u, 10**6)]

    return dict(n=n, scale=10**6, gamma=out(g0, g1), gamma1=out(t0, t1),
                scalar=out(a0, a1), trace=out(2+g0-lpi1, 2+g1-lpi0),
                log_trace_tail_upper=out(0, f_int)[1], regular_Q2_lower=floor_scaled(q, 10**6),
                regular_D2_lower=floor_scaled(dis, 10**6))


def polynomial_checks():
    for m in range(1, 129):
        d = sum((-1)**(j+1)*comb(m,j)*F(comb(2*j-2,j-1), 2**(2*j-1))
                for j in range(1, m+1))
        assert d == F(m*comb(2*m, m), 4**m)
        assert m <= 4*d*d <= 4*m
        # At t=i/2, Re[(i/2-lambda)^-2] = W-W^2/2.
        u = F(m, 13)
        w = 1/(u*u+F(1,4))
        assert (u*u-F(1,4))/(u*u+F(1,4))**2 == w-w*w/2
    # Laurent expansion of the actual radial gamma prefactor.
    for a, t in product(map(F, ('1/16','1/8','1/3','1/2')), range(100)):
        s, v = F(1, 2), t*t+F(1, 4)
        r = ((s+a)**2+t*t)*((s-a)**2+t*t)/(v*v)
        assert r == 1+a*a*(2*t*t-F(1,2)+a*a)/(v*v)
    return dict(multiplicities=128, gamma_factors=400)


def collisions():
    patterns = 0
    for digits in product(range(5), repeat=5):
        probabilities = [F(v, 4) for v in digits]
        none = F(1)
        loss = F(0)
        for i, u in enumerate(probabilities):
            loss += u*(1-none)
            none *= 1-u
        assert loss == none-1+sum(probabilities)
        assert loss <= sum(u*v for i, u in enumerate(probabilities) for v in probabilities[:i])
        proxy = sum(u*min(1, sum(probabilities)-u) for u in probabilities)
        assert proxy/4 <= loss <= proxy
        patterns += 1
    # Finite arithmetic for the pointwise width comparisons, with varying multiplicities.
    widths = 0
    for m, n, t, lam, mu in product((1,2,5,10), (1,4,9), range(-8,9), range(-5,6), range(-5,6)):
        if lam == mu:
            continue
        u, v = m+(t-lam)**2, n+(t-mu)**2
        q = F(m, u)
        e = 1-F((t-lam)**2, 1+(t-lam)**2)**m
        p = F(n, (lam-mu)**2+m+n)
        assert q <= e <= 2*q
        if u <= v:
            assert F(n, v) <= 4*p
        if (t-lam)**2 <= m:
            assert F(n, v) >= p/2
        widths += 1
    return dict(bernoulli_cases=patterns, radial_cases=widths)


def cell_check():
    # Integer substitutions for formal logarithms and derivatives of c.
    n, depth = 160, 8
    logs = [0]*(n+2)
    fact = [[] for _ in logs]
    mu = [1]*len(logs)
    for p in range(2, n+2):
        if fact[p]:
            continue
        for k in range(p, n+2, p):
            fact[k].append(p)
            mu[k] *= 0 if k % (p*p) == 0 else -1
            j = k
            while j % p == 0:
                logs[k] += p
                j //= p
    c = [0]+[(-1)**(k+1)*(k+2) for k in range(1,depth+1)]
    values = [0]*(depth+1)
    checks = 0
    for j in range(1, n+1):
        e = [1]+[0]*depth
        for p in fact[j]:
            e = [-sum(comb(k,l)*e[k-l]*(-p)**l for l in range(1,k+1))
                 for k in range(depth+1)]
        for k, v in enumerate(e):
            values[k] += v
            assert values[k] == sum(mu[d]*(-logs[d])**k*(j//d) for d in range(1,j+1))
        v = [values[k]-(k == 0) for k in range(depth+1)]
        b = [v[k]-c[k]*F(2*j+1,2) for k in range(depth+1)]
        for k in range(depth+1):
            def conv(u, w):
                return sum(comb(k,l)*u[l]*w[k-l] for l in range(k+1))
            vv, vc, cc = conv(v,v), conv(v,c), conv(c,c)
            # The two unit-cell integrals use an identical formal log((j+1)/j).
            direct = F(vv, j*(j+1))-2*vc*(logs[j+1]-logs[j])+cc
            unweighted = vv-(2*j+1)*vc+F(3*j*j+3*j+1, 3)*cc
            err = unweighted/(j*j)-direct
            assert conv(b,b)/(j*j)-direct == err-F(cc, 12*j*j)
            checks += 1
    return dict(cells=n, derivative_order=depth, signed_checks=checks)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    print(json.dumps(dict(constants=enclosure(), algebra=polynomial_checks(),
                          collisions=collisions(), formal_cells=cell_check()),
                     sort_keys=True, indent=2))
