"""Integer and rational endpoint tests for the additional-moment separation."""
from fractions import Fraction as Q
import json
from math import comb, factorial
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")


def coefficients():
    exact = json.loads((Path(__file__).parent/"results.json").read_text())
    shape = exact["conclusion"]
    out = {}
    for group, sign in (("heavy", 1), ("light", -1)):
        for value, count in shape[group]:
            d = value+1
            assert 360 % d == 0
            out[360//d] = sign*count
    for k in range(11):
        assert out.get(k, 0) == sum((-1)**i*comb(7, i)*comb(2, j)
                                     for i in range(8) for j in range(3) if i+j+1 == k)
    assert len(out) == 8
    return out


def gap(weights, n):
    return Q(sum(z*(360-k)**n for k, z in weights.items()), 360**n)


def local_box(weights, left, right, terms=18):
    # For left <= s <= right, bound the signed gap and its derivative.
    assert 674 <= left <= right <= 675
    low = high = dlo = dhi = Q(0)
    for k, z in weights.items():
        x = Q(k, 360)
        base = (1-x)**674
        tail = x**(terms+1)/(1-x)

        def power(endpoint):
            h = endpoint-674
            a = h
            val = Q(1)
            for j in range(1, terms+1):
                assert 0 <= a <= 1
                val -= a*x**j
                a *= (j-h)/(j+1)
            return val

        lo = base*(power(right)-tail)
        hi = base*power(left)
        assert 0 < lo <= hi < 1
        log = sum(x**j/j for j in range(1, terms+1))
        assert log > 0
        u, v = -hi*(log+tail/(terms+1)), -lo*log
        low += min(z*lo, z*hi)
        high += max(z*lo, z*hi)
        dlo += min(z*u, z*v)
        dhi += max(z*u, z*v)
    return low, high, dlo, dhi


def interval(lo, hi, digits):
    assert lo <= hi
    scale = 10**digits
    return [lo*scale//1, -(-hi*scale//1), digits]


def check():
    w = coefficients()
    assert all(gap(w, j) == 0 for j in range(7))
    assert gap(w, 7) == Q(4*factorial(7), 360**7)
    a = gap(w, 675)
    assert a > gap(w, 674) and a > gap(w, 676)
    assert 4*Q(6, 350)**7 < Q(1, 10**11) < Q(6, 100) < a
    left = Q("674.68094903699426")
    right = Q("674.68094903699427")
    dl = local_box(w, left, left)
    dr = local_box(w, right, right)
    assert dl[2] > 0 > dr[3]
    lo, hi, _, _ = local_box(w, left, right)
    assert Q("0.063821982477395") < lo <= hi < Q("0.063821982477396")
    assert Q("0.063821950571101") < a < Q("0.063821950571102")
    ratio = a/gap(w, 7)
    assert ratio > 2480830261647
    return {"enclosure_format": "[low, high, k] means [low, high] / 10**k",
            "integer_maximizer": 675,
            "integer_gap": interval(a, a, 18),
            "noise_radius_supremum": interval(a/2, a/2, 18),
            "gain_over_seventh": interval(ratio, ratio, 6),
            "real_nonnegative_maximizer": interval(left, right, 14),
            "derivative_at_left": interval(dl[2], dl[3], 26),
            "derivative_at_right": interval(dr[2], dr[3], 26),
            "real_max_gap": interval(lo, hi, 15)}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
