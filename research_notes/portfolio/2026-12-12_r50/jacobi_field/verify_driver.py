"""Small finite tests of the elementary splitter and full driver."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from driver import factor
from verify import POOL, irreducible, mul


def run():
    count = Counter()
    peaks = Counter()
    digest = sha256()
    examples = []

    def trial(p, f, sample=False):
        stats = Counter()
        c, pieces = factor(p, f, POOL.get(p, {}), stats)
        assert c == f[-1] and stats["nodes"] <= max(1, 2*(len(f)-1)-1)
        residue = [c]
        for g, exponent in sorted(pieces.items()):
            assert exponent > 0
            irreducible(g, p)
            for _ in range(exponent):
                residue = mul(residue, g, p)
        assert residue == list(f)
        digest.update(f"{p} {tuple(f)} {c} {sorted(pieces.items())}\n".encode())
        if sample:
            examples.append(dict(p=p, degree=len(f)-1, factors=len(pieces), stats=stats))
        count["inputs"] += 1
        count["distinct_factors"] += len(pieces)
        for key, value in stats.items():
            if key in ("depth", "largest_cycle_prime", "largest_minimal"):
                peaks[key] = max(peaks[key], value)
            else:
                count[key] += value

    for p, n in ((2, 7), (3, 5), (5, 4), (7, 4)):
        for d in range(n+1):
            for coeffs in product(range(p), repeat=d):
                trial(p, coeffs+(1,))
    for p, degrees in ((7, (3,)), (11, (5,)), (13, (3, 6)),
                       (17, (4, 8)), (19, (3, 9)), (31, (5, 15)),
                       (47, (23,)), (59, (29,)), (107, (2,)), (191, (5,))):
        for d in degrees:
            trial(p, (p-1,)+(0,)*(d-1)+(1,), True)
    for p in (2, 3, 5, 13, 19, 53):
        f = [p-1]
        for a in ([1, 1], [1, 1], [2 % p, 1], [1, 1, 1], [0, 1]):
            f = mul(f, a, p)
        trial(p, f)
    try:
        factor(5, [0, 0], {}, Counter())
    except ValueError:
        count["invalid_zero_rejected"] += 1
    else:
        raise AssertionError
    return dict(counts=count, maxima=peaks, examples=examples, sha256=digest.hexdigest())


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
