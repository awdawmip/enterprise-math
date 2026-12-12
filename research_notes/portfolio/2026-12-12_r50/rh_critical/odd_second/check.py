"""Finite checks for the fixed odd layers and selector formulas."""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import importlib.util
from itertools import combinations, product
import json
from math import factorial, gcd, isqrt, prod
from pathlib import Path

parent = Path(__file__).resolve().parents[1] / "verify.py"
if sha256(parent.read_bytes()).hexdigest() != "ab1ca94287a1e1c22f43ccb4fbaea6cbf958eb3c102dda93674bef6105e56736":
    raise ValueError("parent verifier differs")
spec = importlib.util.spec_from_file_location("odd_layers", parent)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
Bound, check = base.Bound, base.check


def compact(interval, digits=54):
    d = 10**digits
    return Bound(Q((interval.lo*d)//1, d), Q(-((-interval.hi*d)//1), d))


def constants():
    s, zeta = [compact(a) for a in base.primitives()]
    pi2 = 6*zeta
    sigma2 = 1-Q(23, 12)*s**2
    v = 2*s-Q(3, 2)*s**2-Q(119, 192)
    check(pi2.hi < 10 and s.hi < Q(7, 10))
    check(((zeta-Q(1, 2))*s).hi < Q(7, 8))
    d = {2*k+1: compact((-pi2)**k/factorial(2*k+1)) for k in range(33)}
    # The next ratio and all subsequent ones are below 1/2.
    check(pi2.hi < 66*67//2)
    t = sum((-1)**k*d[2*k+1] for k in range(32))
    t = t+Bound(0, 2*d[65].hi)
    ratio = (1+(1-t/2)/zeta)**2
    check(0 < ratio.lo < ratio.hi < 1)
    p = Q(3, 2)*s**2
    total = p*sigma2
    absolute = p*((120-sigma2)*t+sigma2)
    mixed = {}
    for j in range(3, 18, 2):
        f = -p*(120*d[j-2] + sigma2*d[j])
        check(f.hi < 0 if j % 4 == 3 else f.lo > 0)
        mixed[j] = f.endpoints()
    return {
        "prime_mixed_doubled_by_odd_layer": mixed,
        "odd_selection_minimum_relative_energy": ratio.endpoints(),
        "odd_selection_minimum_energy_coefficient": (ratio*zeta**2*s**2*v).endpoints(),
        "all_odd_signed_prime_mixed_doubled": total.endpoints(),
        "all_odd_absolute_prime_mixed_doubled": absolute.endpoints(),
        "all_odd_positive_prime_mixed_doubled": ((total+absolute)/2).endpoints(),
        "absolute_to_signed_ratio": (absolute/total).endpoints(),
        "sinh_pi_over_pi": t.endpoints()
    }


def quadratic_projection():
    # Check the even projection with formal input coefficients represented
    # on a Cartesian rational grid. The grid covers each separate degree.
    def raw(w, g1, b1, g2, b2, lam):
        h01 = g1 - w*b1
        h11 = -w*b2
        h02 = (g2-w*b2+h01**2)/2
        return -2*w*lam**2-4*w*lam*h01+(2*w-1)*h11-4*w*h02
    checks = 0
    for values in product(range(4), range(3), range(3), range(2), range(2), range(3)):
        w, g1, b1, g2, b2, lam = map(Q, values)
        even = (raw(w, g1, b1, g2, b2, lam)+raw(-w, g1, b1, g2, b2, lam))/2
        check(even == 4*w**2*b1*(g1+lam))
        checks += 1
    return checks


def divisors(items):
    return [(prod(sub), (-1)**k) for k in range(len(items)+1)
            for sub in combinations(items, k)]


def arithmetic():
    primes = (5, 7, 11, 13, 17, 19, 23, 401, 65537)
    r = 401
    phi, mu = list(range(r+1)), [1]*(r+1)
    for p in range(2, r+1):
        if phi[p] == p:
            for n in range(p, r+1, p):
                phi[n] -= phi[n]//p
                mu[n] *= -1
            for n in range(p*p, r+1, p*p):
                mu[n] = 0

    @lru_cache(None)
    def h(y, d):
        return sum((Q(mu[k]**2, phi[k]) for k in range(1, y+1) if gcd(k, d) == 1), Q(0))

    @lru_cache(None)
    def weighted(d):
        return Q(d, phi[d])*h(r//d, d) if d <= r else Q(0)

    seen = []
    for j in (3, 5, 7):
        pairs, repeated, values = 0, 0, set()
        for factors in combinations(primes, j):
            n = prod(factors)
            div = divisors(factors)
            direct = sum(sign*h(r//d, 1) for d, sign in div)
            paired = sum(sign*(h(r//d, 1)-h(r//(n//d), 1)) for d, sign in div)
            check(2*direct == paired)
            mask = sum(sign for d, sign in div if d*d < n)
            check(sum(sign*(1 if d*d > n else -1) for d, sign in div) == -2*mask)
            for p in factors:
                check(sum(sign for d, sign in div if d % p == 0) == 0)
                rest = [q for q in factors if q != p]
                check(sum(sign for d, sign in divisors(rest) if d*d < n//p) == 0)
            values.add(mask)
            pairs += 1
        for p in primes:
            for rest in combinations([q for q in primes if q != p], j-2):
                # n = p^2 * product(rest), with actual inner coprimality.
                n = p*p*prod(rest)
                direct = sum(mu[d]*weighted(d) for d in range(1, r+1) if n % d == 0)
                split = sum(sign*(weighted(d)-weighted(d*p)) for d, sign in divisors(rest))
                check(direct == split)
                m = n//(p*p)
                check(isqrt(m)**2 != m)
                mask = sum(sign for d, sign in divisors(rest) if d*d < m)
                # The coefficient of the p correction comes from the p*d terms.
                check(sum(sign for d, sign in divisors((p, *rest))
                          if d % p == 0 and (d//p)**2 < m) == -mask)
                repeated += 1
        seen.append({"layer": j, "distinct": pairs, "one_square": repeated,
                     "observed_D_values": sorted(values)})
    return {"prime_list": primes, "R": r, "checks": seen}


if __name__ == "__main__":
    print(json.dumps({"outward": constants(), "quadratic_grid": quadratic_projection(),
                      "finite": arithmetic()}, indent=2, sort_keys=True))
