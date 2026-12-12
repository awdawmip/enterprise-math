"""Prime-power and composite tests for a signed matching kernel in Smith coordinates."""
from functools import lru_cache
from math import gcd, lcm


@lru_cache(None)
def factors(n):
    assert n >= 1
    result = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result.append(n)
    return tuple(result)


def valuation(x, p):
    assert x
    result = 0
    while x % p == 0:
        result += 1
        x //= p
    return result


def threshold(diag, vals, p):
    # Nonunit, nonzero pivots only. No test on the free gcd is included here.
    h = 2 if p == 2 else 1
    best = h
    for a, b in zip(diag, vals):
        if b % (p**h):
            best = max(best, valuation(a, p)+h-valuation(b, p))
    return best


@lru_cache(None)
def signature(diag, vals, free_gcd):
    """Empty tuple: integral solution. Negative -R: soluble precisely on divisors of R.
    Otherwise: prime powers, any one of which dividing m suffices for a rejection.
    """
    assert len(diag) == len(vals) and all(x > 1 for x in diag)
    if free_gcd in (1, 2):
        return ()
    if free_gcd == 0:
        R = 1
        for p in sorted({2}.union(*(factors(x) for x in diag))):
            R *= p**(threshold(diag, vals, p)-1)
        return (-R,)
    return tuple(p**threshold(diag, vals, p) for p in factors(free_gcd)
                 if free_gcd % (4 if p == 2 else p) == 0)


def killed(sig, modulus):
    if not sig:
        return False
    if sig[0] < 0:
        return (-sig[0]) % modulus != 0
    return any(modulus % x == 0 for x in sig)


def direct(diag, vals, free_gcd, modulus):
    g = gcd(modulus, free_gcd)
    for a, b in zip(diag, vals):
        g = gcd(g, b*(modulus//gcd(a, modulus)))
    return 2 % g != 0


def incomparable(seq, maximal=False):
    values = []
    for x in sorted(set(seq), reverse=maximal):
        if not any((y % x == 0 if maximal else x % y == 0) for y in values):
            values.append(x)
    return sorted(values)


def complete(sigs):
    sigs = sorted(set(sigs)-{()})
    req = [1]
    for clause in sorted((x for x in sigs if x[0] > 0), key=lambda x: (len(x), x)):
        req = incomparable(lcm(y, z) for y in req for z in clause)
    bad = incomparable((-x[0] for x in sigs if x[0] < 0), True)
    # Exclude only divisors that could meet the positive requirements.
    bad = [x for x in bad if any(x % y == 0 for y in req)]
    return dict(required_one_of=req, forbidden_divisors_of=bad)
