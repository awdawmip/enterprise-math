"""Small checks of the direction bound, using direct integer fibre counts."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path


def require(ok, issue):
    if not ok:
        raise ValueError(issue)


def direction_count(rows, p):
    # The x-coordinate direction is uniform by construction.
    size = len(rows[0])
    return sum(any(v != size for v in counts(rows, p, a)) for a in range(p))


def counts(rows, p, a):
    hist = [0] * p
    for x, ys in enumerate(rows):
        for y in ys:
            hist[(y + a*x) % p] += 1
    return hist


def lower(p, r):
    return 2 + (p-1) // (min(r, p-r)+1)


def small(p, r):
    choices = list(combinations(range(p), r))
    if p == 7:
        require(r == 1, "normalization")
        inputs = (((0,), (0,)) + rows for rows in product(choices, repeat=p-2))
    else:
        inputs = product(choices, repeat=p)
    hist = Counter(direction_count(rows, p) for rows in inputs)
    require(min(k for k in hist if k > 1) >= lower(p, r), (p, r, hist))
    print(f"p={p} r={r} sets={sum(hist.values())} histogram={dict(sorted(hist.items()))}")


def read_minima():
    path = Path(__file__).with_name("weights.txt")
    rows = [list(map(int, line.split())) for line in path.read_text().splitlines()[1:]]
    require([row[0] for row in rows] == list(range(1, 8)), "degree range")
    for degree, bases, mean, *a in rows:
        powers = {pow(h, degree, 61) for h in range(1, 61)}
        require(bases * len(powers) == 60 * 61**max(0, degree-2), "base count")
        require(len(a) == degree+1 and a[-1] and mean > 12, "polynomial")
        require(sum(sum(x**k * c for k, c in enumerate(a)) % 61 for x in range(61)) == 61*mean,
                "witness mean")
    print(f"bases={sum(row[1] for row in rows)} witnesses_ok=7")


if __name__ == "__main__":
    for p, r in [(3,1), (5,1), (5,2), (7,1)]:
        small(p, r)
    read_minima()
    print("component_bounds", [max(10, lower(61, r), lower(61, 61-5*r)) for r in range(1, 13)])
