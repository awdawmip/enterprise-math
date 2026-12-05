"""Exact contact and square-window checks for the 30-degree bicrystal; d = 1."""

from collections import Counter
from math import isqrt


STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1))


def in_grain(grain, i, j):
    return j <= -1 if grain == "lower" else i + 2 * j >= 1


def in_square(grain, i, j, halfwidth):
    bound = 2 * halfwidth
    if grain == "lower":
        return abs(2 * i + j) <= bound and 3 * j * j <= bound * bound
    return 3 * i * i <= bound * bound and abs(i + 2 * j) <= bound


def points(halfwidth):
    # In either displayed lattice the square constraints imply |i|,|j| <= 2L.
    span = range(-2 * halfwidth, 2 * halfwidth + 1)
    return [(grain, i, j) for grain in ("lower", "upper") for i in span for j in span
            if in_grain(grain, i, j) and in_square(grain, i, j, halfwidth)]


def contacts(point):
    grain, i, j = point
    return sum(in_grain(grain, i + di, j + dj) for di, dj in STEPS)


def coordinates(point):
    # Twice (x,y) in the basis (1,sqrt(3)) in each coordinate.
    grain, i, j = point
    return (2 * i + j, 0, 0, j) if grain == "lower" else (0, i, i + 2 * j, 0)


def sign_quadratic(a, b):
    """Sign of a + b sqrt(3), for integers a and b."""
    if not a or not b or (a > 0) == (b > 0):
        return (a + b > 0) - (a + b < 0)
    delta = a * a - 3 * b * b
    return ((delta > 0) - (delta < 0)) * (1 if a > 0 else -1)


def squared_distance4(first, second):
    a, b, c, d = (x - y for x, y in zip(first, second))
    return a * a + c * c + 3 * (b * b + d * d), 2 * (a * b + c * d)


def check_metric(halfwidth):
    # A margin of two contains every neighbor within 9/8 of a center in Q.
    centers = points(halfwidth)
    cloud = [(p, coordinates(p)) for p in points(halfwidth + 2)]
    comparisons = 0
    for center in centers:
        position = coordinates(center)
        near = []
        for other, xyz in cloud:
            if other == center:
                continue
            a, b = squared_distance4(position, xyz)
            assert sign_quadratic(a - 4, b) >= 0
            comparisons += 1
            if sign_quadratic(16 * a - 81, 16 * b) <= 0:
                assert (a, b) == (4, 0)
                near.append(other)
        assert len(near) == contacts(center)
    return comparisons


def check():
    comparisons = sum(check_metric(halfwidth) for halfwidth in range(1, 6))
    print(f"Independent squared-distance comparisons: {comparisons}")
    print("L total degree3 degree4 degree5 degree6 bad")
    for halfwidth in (1, 2, 3, 4, 8, 16, 32, 64, 128):
        tally = Counter(map(contacts, points(halfwidth)))
        max_i = isqrt((4 * halfwidth * halfwidth) // 3)
        odd_count = 2 * ((max_i + 1) // 2)
        even_count = 2 * (max_i // 2) + 1
        assert set(tally) <= {3, 4, 5, 6}
        assert (tally[3], tally[4], tally[5]) == (odd_count, 2 * halfwidth, even_count)
        bad = sum(tally[k] for k in (3, 4, 5))
        assert bad == 2 * halfwidth + 2 * max_i + 1
        print(halfwidth, sum(tally.values()), *(tally[k] for k in (3, 4, 5, 6)), bad)


if __name__ == "__main__":
    check()
