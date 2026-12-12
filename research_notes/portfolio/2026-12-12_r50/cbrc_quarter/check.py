"""Replay the weighted F7 inequalities by integer addition, no LP or SAT solver."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Assertions required")

HERE = Path(__file__).resolve().parent
U, V = (8, -4), (8, -8)
FIXED = {(2, 1), (1, -1)}


def check(name, coeff, expected):
    lines = (HERE / (name + ".txt")).read_text().splitlines()
    assert int(lines[0]) == expected
    c = Counter()
    mass = radius = 0
    seen = set()
    for line in lines[1:]:
        a, b, r, d, w = map(int, line.split())
        assert w and (a, b, r, d) not in seen
        seen.add((a, b, r, d))
        radius = max(radius, abs(a), abs(b), abs(r), abs(d))
        mass += abs(w)
        k = a - 2*b - r + 2*d
        for x, y, z in ((a+k, b+k, w), (r-k, d-k, w),
                        (a, b, -w), (r, d, -w)):
            c[abs(x), y] += z
    assert radius <= 88 and sum(c.values()) == 0
    constant = sum((2 if x else -2)*w for (x, y), w in c.items() if not y)
    assert (c[U], c[V]) == coeff
    spare = {k: w for k, w in c.items() if w and k[1] and k not in FIXED | {U, V}}
    assert all(w > 0 for w in spare.values())
    return dict(rows=len(seen), radius=radius, mass=mass,
                origin=c[0, 0], axis=sum(w for (x, y), w in c.items() if x and not y),
                fixed=[c[2, 1], c[1, -1]], constant=constant, UV=list(coeff),
                extra_count=len(spare), extra_mass=sum(spare.values()),
                rhs=[2*mass-constant, 4*mass])


def solve():
    tables = [check("u", (7, 0), 7), check("v", (0, 19), 19),
              check("joint", (-700, -650), 700)]
    assert [row["rhs"] for row in tables] == [[6, 516], [18, 1052], [-4, 70236]]
    e, d = F(1, 17559), F(1, 1350)
    assert (6+516*e)/7 < 1-4*d and (18+1052*e)/19 < 1-4*d
    assert 70236*e == 4 == (700+650)*4*d
    slopes = {F(2, 3), F(3, 4)}
    assert not slopes & {1/x for x in slopes}
    return dict(tables=tables, real_tradeoff=[17559, 1350, 1],
                lower_if_two_sites_quarter=str(F(1, 2)+e))


if __name__ == "__main__":
    print(json.dumps(solve(), indent=2))
