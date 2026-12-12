"""Rational checks of the second-order triprime calculation."""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import importlib.util
import json
from math import gcd, isqrt
from pathlib import Path

parent = Path(__file__).resolve().parents[1] / "verify.py"
if sha256(parent.read_bytes()).hexdigest() != "ab1ca94287a1e1c22f43ccb4fbaea6cbf958eb3c102dda93674bef6105e56736":
    raise ValueError("parent verifier differs")
spec = importlib.util.spec_from_file_location("odd_layers", parent)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
Bound, check = base.Bound, base.check


def abscissa():
    def arctan_inverse(n):
        terms = [Q((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(56)]
        return Bound(sum(terms), sum(terms[:-1]))

    pi = 16*arctan_inverse(5) - 4*arctan_inverse(239)
    zeta = pi**2/6
    partial = sum(Q(1, k*2**k) for k in range(1, 243))
    s = Bound(partial, partial + Q(1, 243*2**242))
    s0, z0 = base.primitives()
    for a, b in ((s, s0), (zeta, z0)):
        check(max(a.lo, b.lo) <= min(a.hi, b.hi))
    return s, zeta


def constants():
    s, zeta = abscissa()
    # N(z) = (4*4^z - 6*2^z + 2) / (z*(z+1)).
    n = [2*s]
    for k in range(1, 4):
        n.append((4*2**(k+1)-6)*s**(k+1)/(k+1) - k*n[-1])
    m = n[1]/n[0]
    var = n[2]/n[0] - m**2
    k1, k2 = n[2] - m*n[1], n[3] - m*n[2]

    # Mellin integral of chi at z = (1-2^(-1-z)) times
    # 6/(z+1) * integral from 1 to 2 of t^(1+z)(t-1)(2-t) dt.
    moments = [Bound(0), Bound(0), Bound(0)]
    for a, weight in ((4, -1), (3, 3), (2, -2)):
        t = [Bound(Q(2**a-1, a))]
        for k in range(1, 3):
            t.append((2**a*s**k-k*t[-1])/a)
        for k in range(3):
            moments[k] += 6*weight*t[k]
    r0 = moments[0]
    r1 = moments[1] - r0
    r2 = moments[2] - 2*r1
    m0, m1, m2 = r0/2, (r1+s*r0)/2, (r2+2*s*r1-s*s*r0)/2
    a = -Q(19, 24) + 7*s/4
    mean = m1/m0
    check((mean+m-2*a).lo <= 0 <= (mean+m-2*a).hi)
    # Integrate the source polynomials, before centering and simplifying.
    kavg = a*n[0]*m0 - (n[0]*m1+n[1]*m0)/2
    check(kavg.lo <= 0 <= kavg.hi)
    weighted = (a*(n[0]*m1+n[1]*m0)
                - (n[0]*m2+2*n[1]*m1+n[2]*m0)/2)
    square = ((a*n[0]-n[1]/2)**2*m0
              - (a*n[0]-n[1]/2)*n[0]*m1 + n[0]**2*m2/4)
    second3 = 60*n[0]*m0 + zeta*weighted
    double_p3 = 2*(-s*second3-zeta*square)
    double_d3 = 2*s*second3
    double_po = 2*(-s*weighted-square)
    second_p3 = 2*(-s)*(second3-weighted) + (1-zeta)**2*square
    shift = -double_p3/(4*zeta*s**2*m0)
    vchi = m2-m1**2/m0
    for diff in [var - (1-Q(23, 12)*s**2),
                 square - s**2*vchi,
                 double_p3 - 2*s**2*m0*(zeta*var-120),
                 double_d3 - 2*s**2*(120*m0-zeta*(vchi+m0*var)),
                 double_po - 2*s**2*m0*var,
                 second_p3 - s**2*((zeta**2-1)*vchi-240*m0+2*(zeta-1)*m0*var),
                 shift - (60/zeta-var/2)]:
        check(diff.lo <= 0 <= diff.hi)
    check(double_p3.hi < 0 and k1.lo > 0 and shift.lo > 0)
    out = dict(
        prime_triprime_double=double_p3,
        even_triprime_double=double_d3,
        prime_odd_ge_5_double=double_po-double_p3,
        prime_plus_triprime_energy_linear=m0*s**2,
        prime_plus_triprime_energy_second=second_p3,
        second_cutoff_shift=shift,
        center_distinct_second=-zeta*k1/2,
        center_distinct_third_log_z=4*k1,
        center_distinct_third_constant=zeta*k2/2,
        center_repeated_second=60*n[0],
        center_full_second=60*n[0]-zeta*k1/2,
    )
    return {key: value.endpoints() for key, value in out.items()}


def finite(nmax=30000):
    # Finite algebra with actual phi, mu, and the inner coprimality mask.
    primes = [p for p in range(2, nmax+1)
              if all(p % d for d in range(2, isqrt(p)+1))]
    phi = list(range(nmax+1))
    mu = [1]*(nmax+1)
    fac = [[] for _ in range(nmax+1)]
    for p in primes:
        for n in range(p, nmax+1, p):
            phi[n] -= phi[n]//p
            mu[n] *= -1
        for n in range(p*p, nmax+1, p*p):
            mu[n] = 0
        pp = p
        while pp <= nmax:
            for n in range(pp, nmax+1, pp):
                fac[n].append(p)
            pp *= p

    @lru_cache(None)
    def h(y, d=1):
        return sum((Q(mu[m]**2, phi[m]) for m in range(1, y+1) if gcd(d, m) == 1), Q(0))

    totals = []
    for cutoff in (13, 29, 101):
        counts = dict(cutoff=cutoff, distinct_center=0, distinct_exterior=0,
                      distinct_at_cutoff=0, repeated=0, repeated_at_cutoff=0,
                      repeated_only_1_p_active=0, cubes=0)
        for n in range(cutoff+1, nmax+1):
            if len(fac[n]) != 3 or min(fac[n]) < 5:
                continue
            p, q, r = sorted(fac[n])
            factors = sorted(set(fac[n]))
            divisors = [1]
            for l in factors:
                divisors += [d*l for d in divisors]
            active = [d for d in divisors if d <= cutoff]
            actual = sum(Q(mu[d]*d, phi[d])*h(cutoff//d, d) for d in active)
            if len(factors) != 3:
                counts["repeated"] += 1
                counts["cubes"] += int(p == r)
                counts["repeated_at_cutoff"] += int(cutoff in active)
                a = p if p == q else q
                b = n//(a*a)
                if a <= cutoff < b:
                    check(sorted(active) == [1, a])
                    check(actual == h(cutoff, a)-h(cutoff//a, a))
                    counts["repeated_only_1_p_active"] += 1
                continue
            inside = r*r < n
            counts["distinct_center" if inside else "distinct_exterior"] += 1
            counts["distinct_at_cutoff"] += int(cutoff in active)
            # Pair the exact h terms in (8), with the h_R remainder.
            # Check the constant and log coefficients separately.
            principal = sum(mu[d]*h(cutoff//d) for d in active)
            pairs = sum(h(cutoff//(n//a)) - h(cutoff//a) for a in factors)
            check(principal == h(cutoff)+pairs)
            signs = [1 if a*a > n else -1 for a in factors]
            check(sum(signs)+1 == -2*int(inside))
            for a in factors:
                check(sum(mu[d] for d in divisors if d % a == 0
                          and d*d < n) == -int(inside))
                check(sum(2*int(a == b)-1 for b in factors) == -1)
        check(all(value > 0 for value in counts.values()))
        totals.append(counts)
    return {"n_max": nmax, "prime_lower_bound": 5, "checks": totals}


if __name__ == "__main__":
    print(json.dumps(dict(outward=constants(), finite=finite()), indent=2, sort_keys=True))
