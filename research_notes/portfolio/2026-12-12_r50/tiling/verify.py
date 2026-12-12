"""Check the explicit parameter-plane certificates using Python integers."""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

P = 211
R = (
    (133, 175), (158, 203), (156, 62), (131, 34), (41, 154), (37, 83),
    (150, 14), (1, 165), (159, 205), (163, 181), (122, 43), (78, 25),
    (207, 0), (85, 172), (123, 64), (155, 130), (112, 34), (53, 94),
    (179, 10), (10, 110), (206, 130), (169, 116), (127, 160), (57, 115),
    (12, 137), (177, 72), (106, 31), (176, 45), (101, 210), (129, 44),
    (192, 126), (139, 151), (185, 4), (188, 29), (5, 92), (113, 186),
    (170, 209), (50, 123), (39, 4), (25, 44), (147, 128), (108, 150),
    (68, 164), (83, 9), (38, 45), (1, 178), (124, 50),
)

if not __debug__:
    raise RuntimeError("use assertions")


def secants(p, points):
    """Enumerate all nonvertical lines with at least two selected points."""
    assert len(points) == len(set(points))
    assert all(0 <= x < p and 0 <= y < p for x, y in points)
    lines = set()
    for (x, y), (a, b) in combinations(points, 2):
        if x != a:
            r = (b - y) * pow(x - a, -1, p) % p
            lines.add((r, (r*x + y) % p))
    degrees = [[0] * p for _ in range(p)]
    for r, t in lines:
        for x in range(p):
            degrees[x][(t - r*x) % p] += 1
    selected = set(points)
    histogram = Counter(degrees[x][y] for x in range(p) for y in range(p)
                        if (x, y) not in selected)
    assert min(histogram) > 0 and sum(histogram.values()) == p*p - len(points)
    return dict(size=len(points), distinct_nonvertical_secants=len(lines),
                external_incidence_sorted=sorted(histogram.items()))


def check_coverage(p, points):
    """Use R[u,v]={(x,y+u^2)} at every parent. Bit i denotes row digit i."""
    full = (1 << p) - 1
    projection_sizes = []
    visited = 0
    for r in range(p):
        t = {int((x*r+y) % p) for x, y in points}
        projection_sizes.append(len(t))
        mask = sum(1 << digit for digit in t)
        rotations = [((mask << a) | (mask >> (p-a))) & full for a in range(p)]
        terms = [((r*u) % p, (u*u + r*u // p) % p, u) for u in range(p)]
        for j in range(p):
            # At n=r+p*j and low row digit m0, v=(m0-r*u) mod p.
            # The carry is floor(r*u/p) + [r*u mod p > m0].
            raw = [0] * p
            for cutoff, shift, u in terms:
                raw[cutoff] |= rotations[(shift + j*u) % p]
            suffix = [0] * (p+1)
            for k in range(p-1, -1, -1):
                suffix[k] = suffix[k+1] | raw[k]
            prefix = 0
            for m0, same in enumerate(raw):
                prefix |= same
                after = suffix[m0+1]
                reached = prefix | ((after << 1) & full) | (after >> (p-1))
                assert reached == full, (r, j, m0, full ^ reached)
            visited += p*p
    assert visited == p**4
    return dict(covered_column_row_pairs=visited,
                projection_sizes=sorted(Counter(projection_sizes).items()),
                transforms="(x, y+u^2) for parent (u,v)",
                tests_at_k_2=p*p*len(points))


def run():
    p = P
    assert all(p % i for i in range(2, p))
    assert (p-3)**3 > 192*p*p
    start = next(s for s in range(p) if s + (p-2)*s*(s-1)//2 >= p*p)
    # Intersection count at the boundary in cover.md, section 2.
    assert start == 22
    external = p*p - start
    max_lines = start*(start-1)//2
    half = start//2
    bounds = [half*(p-2)*l - l*(l-half) + start*(start-1)*(start-2)
              for l in range(max_lines+1)]
    assert all(a < b for a, b in zip(bounds, bounds[1:]))
    assert bounds[-1] == half*external
    # Exact confirmation of the fixed exponential comparison in cover.md.
    x = Fraction(2193, 100)
    term = total = Fraction(1)
    for i in range(1, 51):
        term *= x/i
        total += term
    assert total > 240**4
    hyper = tuple(((pow(u, -1, p) - u) % p, u) for u in range(1, p))
    first = hyper + ((0, 0),)
    assert all(len({(x*r + y) % p for x, y in first}) == p for r in (0, 1))
    return dict(p=p, elementary_count=start,
                intersection_count_forces_equality_at=dict(points=start, lines=max_lines,
                                                           external_points=external),
                lower_after_derivative_argument=start+1, k1_exact=p,
                hyperbola=secants(p, hyper), sparse=secants(p, R),
                sparse_lift=check_coverage(p, R),
                script_sha256=sha256(Path(__file__).read_bytes()).hexdigest())


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
