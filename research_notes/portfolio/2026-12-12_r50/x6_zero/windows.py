"""Exact probabilities in the positive-width limit. m=0 means growing sample."""
from fractions import Fraction as F
import json
from math import comb

if not __debug__:
    raise RuntimeError("assertions required")


def piece(u, c):
    end = 2 - u
    dist = abs(u - c * round(u / c))
    return min(end, dist), min(end, c - dist), dist


def lines(c):
    knots = {F(1), F(2)}
    for k in range(1, 3 + 2 * (2 // c)):
        u = k * c / 2
        if 1 < u < 2:
            knots.add(u)
    grid = sorted(knots)
    for l, r in zip(grid, grid[1:]):
        dl, dr = piece(l, c)[-1], piece(r, c)[-1]
        for a, b in [(dl, dr), (c - dl, c - dr)]:
            left, right = 2 - l - a, 2 - r - b
            if left * right < 0:
                knots.add(l + (r - l) * left / (left - right))
    return sorted(knots)


def average_power(a, b, k):
    # Average kth power of a linear function with endpoint values a,b.
    return a**k if a == b else (b**(k+1) - a**(k+1)) / (k+1) / (b-a)


def probability(c, m):
    assert isinstance(c, F) and 0 < c <= 1 and m >= 0
    ans = F(0)
    knots = lines(c)
    for l, r in zip(knots, knots[1:]):
        a, b, d = piece(l, c)
        aa, bb, dd = piece(r, c)
        assert piece((l+r)/2, c) == ((a+aa)/2, (b+bb)/2, (d+dd)/2)
        term = (b + bb) / 2
        if m:
            term -= (2**m * average_power(a, aa, m+1)
                     + average_power(b+d, bb+dd, m+1)
                     - average_power(a+d, aa+dd, m+1)) / (m+1) / c**m
        ans += 2 * (r-l) * term
    assert 0 <= ans <= 1
    return ans


def difference(m, c):
    return (probability(c, m) - F(3, 10)) * c**m


def bernstein(m, k):
    # c = l + x*(r-l). Fixed knot topology implies degree <=m+2.
    n = m+2
    l, r = F(4, k+1), F(4, k)
    diff = [difference(m, l + (r-l) * i/n) for i in range(n+1)]
    coeff, basis = [F(0)] * (n+1), [F(1)]
    for j in range(n+1):
        for i, b in enumerate(basis):
            coeff[i] += diff[0] * b
        basis = [(-j * a + n * b) / (j+1)
                 for a, b in zip(basis + [F(0)], [F(0)] + basis)]
        diff = [b-a for a, b in zip(diff, diff[1:])]
    x = F(1, n+1)
    assert sum(v * x**i for i, v in enumerate(coeff)) == difference(m, l + x * (r-l))
    if m == 0 and k == 18:
        assert coeff == [22*l*l - 8*l + F(7, 10), (44*l - 8)*(r-l),
                         22*(r-l)**2]
    return [sum(coeff[i] * F(comb(j, i), comb(n, i)) for i in range(j+1))
            for j in range(n+1)]


def root(m):
    signs = {}
    for k in range(26, 3, -1):
        z = bernstein(m, k)
        assert all(z)
        s = "".join("+" if x > 0 else "-" for x in z)
        assert "+" not in s or "-" not in s or "+-" not in s
        signs[k] = s
    joined = "".join(signs.values())
    assert joined.startswith("-") and joined.endswith("+") and joined.count("-+") == 1
    scale = 10**9
    l, r = 100000000, scale
    while r - l > 1:
        k = (l+r)//2
        if difference(m, F(k, scale)) > 0:
            r = k
        else:
            l = k
    assert difference(m, F(l, scale)) < 0 < difference(m, F(r, scale))
    return dict(bracket_billionths=[l, r], signs=signs)


def main():
    args = (0, 1, 2, 4, 8, 16)
    grid = [F(15 * 2**j, 512) for j in range(5)] + [F(1, 4), F(1, 2), F(1)]
    values = {str(c): [str(probability(c, j)) for j in args] for c in grid}
    for c in grid:
        xs = [F(v) for v in values[str(c)]]
        assert xs[1:] == sorted(xs[1:]) and xs[-1] < xs[0]
    return dict(m=args, exact=values, crossings={m: root(m) for m in args})


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
