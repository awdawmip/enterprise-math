"""Exact exponent margins and common-character coefficient checks."""
from fractions import Fraction as F
from math import lcm
from hashlib import sha256
from pathlib import Path
import json


def margins():
    c, lo, hi = F(1, 400), F(11, 20), F(21, 25)
    lower, upper = F(10, 13), F(15, 13)
    kappa = lambda s: F(30, 13)*(1-s)
    # A power can always reach the required interval of log_T lengths.
    assert 2*F(5, 13) == lower and lower+F(5, 13) == upper
    assert 2*F(14, 25) < upper
    assert F(1, 100)*80 > lower
    # Type II, including all primitive characters.
    raw = lambda s: 2*c+(1+c)*F(101, 100)+F(2, 100)+F(14, 25)*(2-4*s)
    relaxed = lambda s: F(217, 100)-F(224, 100)*s
    for s in (lo, F(1)):
        assert raw(s) < relaxed(s) <= kappa(s)-F(7, 100)
    # The first term of either large-values estimate, then the two end slopes.
    mid = F(7, 10)
    for s in (lo, F(1)):
        assert 2*upper*(1-s) == kappa(s)
    for s in (lo, mid):
        assert 1+lower*(1-2*s) <= kappa(s)
    for s in (mid, hi):
        assert 1+lower*(F(12, 5)-4*s) <= kappa(s)
        assert 30*s-17 < 13*(2*s-1)
        assert 0 < F(18, 5)-4*s
    for s in (F(0), F(1), F(2)):
        assert (30*(1-s)*(2*s-1)-(30*s-17)*(F(18, 5)-4*s)
                == F(2, 5)*(150*s*s-215*s+78))
    assert 215**2-4*150*78 == -575
    absorption = -(2*c+F(1, 2)+lower*(1-2*hi))
    assert absorption == F(47, 2600)
    # e ranges over (0,1/60], t=log_x T.
    assert F(1, 960) < F(17, 40)*c
    for e in (F(0), F(1, 60)):
        t = F(13, 30)-e/2
        assert t >= F(17, 40)
        assert 2*e/16+t+lo-1 <= -F(1, 60)
        assert F(17, 30)+e-(1-t+e/16) == 7*e/16
        assert F(1, 2)+e/16 < F(17, 30)+e
    gain = F(15, 13)*(1-hi)-F(1, 8)-F(13, 600)
    assert gain > F(1, 30)
    return dict(type_ii_minimum=str(kappa(F(1))-relaxed(F(1))),
                quadratic_discriminant=-575, gram_saving=str(absorption),
                medium_saving_over_e0=str(gain), truncation_saving_over_e0="7/16")


# In Z[z]/(z^4-z^2+1), z is a primitive twelfth root of unity.
def reduce12(v):
    z = list(v)
    for j in range(11, 3, -1):
        z[j-2] += z[j]
        z[j-4] -= z[j]
    return tuple(z[:4])


def mul(v, w):
    out = [0]*12
    for i, a in enumerate(v):
        for j, b in enumerate(w):
            out[(i+j) % 12] += a*b
    return out


def sample_characters():
    # The trivial conductor and all nontrivial primitive characters of these primes.
    chars = [(1, [0])]
    for p in (3, 5, 7, 13):
        g = next(a for a in range(2, p)
                 if len({pow(a, k, p) for k in range(p-1)}) == p-1)
        for j in range(1, p-1):
            table = [None]*p
            for k in range(p-1):
                table[pow(g, k, p)] = (12//(p-1)*k*j) % 12
            chars.append((p, table))
    return chars


def finite():
    chars = sample_characters()
    pairs = 0
    for i, (p, x) in enumerate(chars):
        for j, (q, y) in enumerate(chars):
            period = lcm(p, q)
            v = [0]*12
            for n in range(period):
                a, b = x[n % p], y[n % q]
                if a is not None and b is not None:
                    v[(a-b) % 12] += 1
            assert reduce12(v) == ((max(1, p-1) if i == j else 0), 0, 0, 0)
            pairs += 1

    def evaluate(coeffs, p, table):
        v = [0]*12
        for n, c in coeffs.items():
            exp = table[n % p]
            if exp is not None:
                v[exp] += c
        return v

    # Stand-in integer weights test exact coefficient independence, not analytics.
    coeffs = {n: (n*n+3) % 17-8 for n in range(32, 64)}
    common = {1: 1}
    cases = 0
    for k in range(1, 5):
        updated = {}
        for n, a in coeffs.items():
            for m, b in common.items():
                updated[n*m] = updated.get(n*m, 0)+a*b
        common = updated
        assert min(common) >= 32**k and max(common) < 64**k
        for p, table in chars:
            local = evaluate(coeffs, p, table)
            power = [1]+[0]*11
            for j in range(k):
                power = mul(power, local)
            assert power == evaluate(common, p, table)
            cases += 1
    return dict(primitive_samples=len(chars), ordered_gram_pairs=pairs,
                common_convolution_cases=cases, final_distinct_products=len(common))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    f = Path(__file__).resolve()
    print(json.dumps(dict(sha256={str(f.relative_to(f.parent.parent)):
                                  sha256(f.read_bytes()).hexdigest()},
                          exponent_margins=margins(), finite=finite()), indent=2))
