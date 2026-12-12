"""Signed original F7 rows. Python 3 stdlib, no solver or floating point."""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O")


def verify(name, expected):
    moment = Counter()
    inputs = set()
    mass = 0
    for line in (HERE / name).read_text().splitlines():
        a, b, c, d, w = map(int, line.split())
        assert w and (a, b, c, d) not in inputs
        inputs.add((a, b, c, d))
        mass += abs(w)
        k = a - 2*b - c + 2*d
        for x, y, u in ((a, b, -w), (c, d, -w), (a+k, b+k, w), (c-k, d-k, w)):
            moment[abs(x), y] += u
    radius = max(abs(t) for row in inputs for t in row)
    assert radius == 128 and sum(moment.values()) == 0
    fixed = 0
    free = []
    for (x, y), w in sorted(moment.items()):
        if not y:
            fixed += 2*w*int(x > 0)
        elif (x, y) in {(2, 1), (1, -1)}:
            fixed += w
        elif w:
            assert w > 0
            free.append([x, y, w])
    floor = sum(w for x, y, w in free)
    assert (len(inputs), mass, fixed, floor, len(free)) == expected
    bound = Fraction(fixed + floor, 2*mass)
    gap = bound - Fraction(1, 2)
    assert gap > 0
    return dict(file=name, radius=radius, rows=len(inputs), absolute_mass=mass,
                twice_fixed=fixed, twice_free_minimum=floor, positive_terms=free,
                lower=str(bound), gap=str(gap))


if __name__ == "__main__":
    print(json.dumps([
        verify("box128.txt", (179, 99164, 51610, 47555, 29)),
        verify("tight.txt", (115, 4869, 2560, 2310, 24)),
        verify("deep.txt", (155, 11894, 6193, 5705, 27))], indent=2))
