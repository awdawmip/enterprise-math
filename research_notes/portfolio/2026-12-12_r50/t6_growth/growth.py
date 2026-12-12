"""Finite rational bounds for the normalized missing-count cost."""
from fractions import Fraction as Q
import json
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Assertions required")

# Fixed integer candidates. Their quality as quantile approximations is
# immaterial for these finite certificates.
TAILS = {
    6: [11, 80],
    7: [7, 16, 126],
    12: [11, 16, 28, 72, 625],
    13: [10, 13, 19, 35, 91, 794],
    24: [16, 18, 21, 26, 34, 45, 65, 106, 203, 557, 4984],
    25: [17, 20, 24, 29, 37, 51, 74, 119, 229, 629, 5633],
    48: [29, 31, 33, 36, 40, 44, 48, 54, 61, 70, 82, 97, 117, 144, 183, 242,
         336, 498, 819, 1600, 4433, 39847],
    49: [29, 31, 33, 35, 38, 42, 46, 51, 57, 65, 75, 87, 103, 124, 153, 195,
         257, 357, 530, 871, 1702, 4716, 42390],
}


def nodes(n):
    tail = TAILS[n]
    row = list(range(2, n-len(tail)+2))+tail
    assert len(row) == n and row == sorted(set(row)) and row[0] >= 2
    return row


def bounds(m):
    roots = nodes(m)
    # F(t) = product of d_i*t-1. For d > last, |F(1/d)| < 1.
    low, high = sorted([Q(0), Q((-1)**m, roots[-1]-1)])
    for d in range(2, roots[-1]+1):
        top = prod(i-d for i in roots)
        base = d**m*(d-1)
        if top*low.denominator < low.numerator*base:
            low = Q(top, base)
        if top*high.denominator > high.numerator*base:
            high = Q(top, base)
    lower = prod(x-1 for x in roots)/(high-low)

    ds = nodes(m+1)
    z = [prod(Q(d*(e-1), e-d) for e in ds if e != d) for d in ds]
    assert all(sum(x/d**j for d, x in zip(ds, z)) == 1 for j in range(m+1))
    upper = max(sum((d-1)*max(s*x, 0) for d, x in zip(ds, z)) for s in (-1, 1))
    assert 0 < lower <= upper
    scale = 2**m*factorial(m)
    return {"m": m, "lower": str(lower), "upper": str(upper),
            "scaled_lower_millionths": lower*10**6//scale,
            "scaled_upper_millionths": -(-upper*10**6//scale)}


if __name__ == "__main__":
    records = [bounds(m) for m in (6, 12, 24, 48)]
    assert Q(records[0]["lower"]) <= Q(13179234718, 20825) <= Q(records[0]["upper"])
    print(json.dumps(records, indent=2))
