"""Integer section and volume checks for the C6 three-choice subfamily."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify import abstract, record_class, restrict, wt

CIRCLES = ("000000", "100000", "010000")
EMPTY = (0, 0, 0, 0, 0, 0)


def step(key, letter):
    a, b, c, i, j, k = key
    if letter == 0:
        return a+1, b, c, i, j, k
    if letter == 1:
        return a, b+1, c, i+a, j, k
    assert letter == 2
    return a, b, c+1, i, j+a, k+b


def cycle_test():
    seen = {}
    for n in range(2, 6):
        maps = {d: ({}, {}) for d in (4, 5)}
        for w in product(range(3), repeat=n):
            key = EMPTY
            for x in w:
                key = step(key, x)
            jet = abstract([CIRCLES[x] for x in w])
            for d in (4, 5):
                record_class(maps[d], key, tuple(sorted(restrict(jet, d, wt).items())))
        seen[n] = [len(maps[d][0]) for d in (4, 5)]
    return seen


def compare(u, v):
    if u <= v:
        return Q(1)
    return max(v/u, (1-u)/(1-v), 1-u*(1-v))


def integer_sections():
    states = {EMPTY}
    out = {}
    for n in range(1, 10):
        states = {step(key, x) for key in states for x in range(3)}
        grouped = defaultdict(set)
        for a, b, c, i, j, k in states:
            if a*b*c:
                grouped[a, b, c, i, j].add(k)
        assert len(grouped) == sum((a*b+1)*(a*(n-a-b)+1)
                                   for a in range(1, n) for b in range(1, n-a))
        worst = Q(0)
        for (a, b, c, i, j), ks in grouped.items():
            assert len(ks) == max(ks) - min(ks) + 1
            u, v = Q(i, a*b), Q(j, a*c)
            upper = b*c*compare(u, v)
            lower = b*c*(1-compare(v, u))
            err = Q(4*b*c, a) + 3*(b+c)
            assert upper-err <= max(ks) <= upper
            assert lower <= min(ks) <= lower+err
            worst = max(worst, upper-max(ks), min(ks)-lower)
        out[n] = {"classes": len(states), "positive_sections": len(grouped),
                  "largest_endpoint_gap": str(worst)}
    return out


def log_bounds(x):
    z = (x-1)/(x+1)
    assert 0 < z < Q(1, 8)
    k = 18
    s = sum(2*z**(2*j+1)/(2*j+1) for j in range(k))
    return s, s+2*z**(2*k+1)/(2*k+1)/(1-z*z)


def volume():
    # Check the antiderivative identity after clearing denominators.
    for x in range(1, 8):
        t = Q(x)
        assert ((-t**3+3*t-2+1/t-2/(1+t))*t*(1+t)
                == (1-t)*(t*t+t-1)**2)
    m = 10**32
    z = isqrt(5*m*m)
    lo, hi = Q(z, m), Q(z+1, m)
    assert lo*lo < 5 < hi*hi
    a = (11*lo-17)/4-6*log_bounds(hi-1)[1]
    b = (11*hi-17)/4-6*log_bounds(lo-1)[0]
    assert 0 < a < b < 1
    answer = {}
    for name, denom in [("fixed", 1), ("total", 5040)]:
        left, right = (int(x*10**20/denom) for x in (a, b))
        assert left == right
        answer[name + "_floor_scaled_by_1e20"] = left
    return answer


if __name__ == "__main__":
    examples = cycle_test()
    counts = integer_sections()
    assert all(v == [counts[n]["classes"]]*2 for n, v in examples.items())
    print(json.dumps({"all_words": counts, "formal_orders_4_5": examples,
                      "volume": volume()}, sort_keys=True, indent=2))
