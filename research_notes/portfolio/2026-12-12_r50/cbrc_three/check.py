"""Verify the signed F7 identity and finite-box inequalities using integer coefficients."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

source = Path(__file__).with_name("rows.txt")
rows = [tuple(map(int, line.split())) for line in source.read_text().splitlines()]
assert len(rows) == 19 and all(len(r) == 5 and abs(r[4]) == 1 for r in rows)


def expand(table):
    terms = Counter()
    mass = radius = 0
    for a, b, c, d, h in table:
        mass += abs(h)
        radius = max(radius, abs(a), abs(b), abs(c), abs(d))
        k = a - 2*b - c + 2*d
        for x, y, coefficient in ((a+k, b+k, h), (c-k, d-k, h),
                                  (a, b, -h), (c, d, -h)):
            # Only reflection in x is allowed, even when t < 0.
            terms[abs(x), y] += coefficient
    assert sum(terms.values()) == 0
    return terms, mass, radius


def scale(t):
    return [(a*t, b*t, c*t, d*t, h) for a, b, c, d, h in rows]


def add_S(v, t, h):
    for m in (t, -t):
        for i in (2*m, 6*m, 9*m):
            v[abs(2*i), i] += h
        for i in (36*m, 38*m):
            v[abs(i), -i] += h


def identity(t):
    v, mass, B = expand(scale(t))
    assert mass == 19 and B == 152*abs(t)
    assert v[0, 0] == -10
    assert sum(h for (x, y), h in v.items() if not y and x) == 10
    yterms = sorted([x, y, h] for (x, y), h in v.items() if y and h)
    add_S(v, 3*t, -1)
    add_S(v, t, 1)
    assert all(not y or h == 0 for (x, y), h in v.items())
    return yterms


def boundary(pinned):
    for t in (-1, 1):
        for m in (t, 3*t):
            yield m, -m, 0, 0, 1
        for m, h in ((t, 2), (-3*t, 2), (-9*t, 1)):
            yield -2*m, m, 0, 0, h
        yield 38*t, 0, 0, 0, 1
        if t == -1 or not pinned:
            yield t, 0, 0, 0, 2


def verify_nonnegative(v, pinned, want, offset=0):
    # Rewrite in the variables q(x,y) - 1/2 for y != 0.
    twice_constant = 2*offset
    for (x, y), h in v.items():
        if y == 0:
            twice_constant += (2 if x else 0)*h
        else:
            twice_constant += h
            if not (pinned and (x, y) in ((2, 1), (1, -1))):
                assert h >= 0
    assert twice_constant == 2*want


def finite(n, pinned):
    end = list(boundary(pinned))
    v, m, r = expand(end)
    assert m == (18 if pinned else 20) and r == 38
    # This checks a single n-independent boundary argument. To test
    # D_end - S(1), subtract ten q variables and add the constant 5.
    w = v.copy()
    add_S(w, 1, -1)
    verify_nonnegative(w, pinned, 7, offset=5)
    table = end + [r for j in range(n) for r in scale(3**j)]
    v, mass, B = expand(table)
    assert mass == 19*n + m and B == 152*3**(n-1)
    verify_nonnegative(v, pinned, 10*n + 7)
    return {"radius": B, "weight": mass, "lower": str(Fraction(10*n+7, mass))}


if __name__ == "__main__":
    lhs = identity(1)
    for t in [-13, -1, 2, 3, 5, 3**60]:
        identity(t)
    assert Fraction(14, 27) < Fraction(10, 19) < Fraction(11, 20)
    print(json.dumps({
        "rows_sha256": sha256(source.read_bytes()).hexdigest(),
        "off_axis_at_one": lhs,
        "finite": [{"n": n, "with_pins": finite(n, True),
                    "without_pins": finite(n, False)}
                   for n in (1, 5, 7, 8, 16, 64, 256)],
        "global_lower": "10/19"
    }, indent=2))
