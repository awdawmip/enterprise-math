"""Integer verification of point sets and the two finite ranges in covers.md."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from math import comb, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def prime(p):
    return all(p % t for t in range(2, p) if t*t <= p)


def coverage(p, points, strong=False):
    S = set(map(tuple, points))
    assert len(S) == len(points) and all(0 <= x < p and 0 <= y < p for x, y in S)
    multiplicity = [[0]*p for _ in range(p)]
    lines = set()
    for (x, y), (a, b) in combinations(S, 2):
        if x == a:
            continue
        r = (b-y)*pow(x-a, -1, p) % p
        t = (y+r*x) % p
        if not strong and (r, t) in lines:
            continue
        lines.add((r, t))
        if strong:
            excluded = {(2*x-a) % p, (2*a-x) % p, ((x+a)*((p+1)//2)) % p}
        else:
            excluded = set()
        for z in range(p):
            if z not in excluded:
                multiplicity[z][(t-r*z) % p] += 1
    counts = Counter(multiplicity[x][y] for x in range(p) for y in range(p) if (x, y) not in S)
    return len(lines), sorted(counts.items())


def cyclic():
    p = 211
    subgroup = [pow(34, i, p) for i in range(21)]
    assert len(set(subgroup)) == 21 and pow(34, 21, p) == 1
    points = [(a*x % p, a*pow(x, -1, p) % p) for a in (1, 85) for x in subgroup]
    count, hist = coverage(p, points)
    assert count == comb(42, 2) and hist[0][0] >= 1
    directions = [len({(r*x+y) % p for x, y in points}) for r in range(p)]
    return dict(p=p, generator=34, order=21, scales=[1, 85], size=len(points), secants=count,
                histogram=hist, projection_sizes=sorted(Counter(directions).items()),
                tests_at_k2=len(points)*p*p)


def strong_bound(p):
    n = p//4
    v = [comb(p-1, i) for i in range(n+1)]
    b = 3*(p-1)//2
    for _ in range(p):
        for i in range(n, 1, -1):
            v[i] += (p-1)*v[i-1]+b*v[i-2]
        v[1] += p-1
    num, den = p*p*v[n], comb(p*p, n)
    assert num < den
    return (10**9*num+den-1)//den


def matched_bound(p):
    m = p//3
    v = [1]*(m+1)
    for t in range(m-1, -1, -1):
        f = p-t
        v = [(f*f-f-max(0, t-j-2)*(p-2*t))*v[j]+f*v[j+1] for j in range(t+1)]
        assert all(a <= b for a, b in zip(v, v[1:]))
    num, den = 3*p*p*v[0], prod(range(p-m+1, p+1))**2
    assert num < den
    return (10**9*num+den-1)//den


def permutation(p, seed, label):
    return sorted(range(p), key=lambda i: sha256(f"{p}/{seed}/{label}/{i}".encode()).digest())


def partials(p):
    m = p//3
    for seed in range(500):
        a, b = permutation(p, seed, 0), permutation(p, seed, 1)
        groups, minimum = [], []
        for j in range(3):
            # n=0 and n=1 projections are the two coordinates of the matching.
            S = [((b[i]-a[i]) % p, a[i]) for i in range(j*m, (j+1)*m)]
            n, hist = coverage(p, S)
            if hist[0][0] == 0:
                break
            groups.append(n)
            minimum.append(min(len({(r*x+y) % p for x, y in S}) for r in range(p)))
        if len(groups) == 3 and min(minimum) >= 3:
            return dict(p=p, seed=seed, base_size=m, secants_by_group=groups,
                        minimum_projections=minimum)
    raise ValueError(p)


def main():
    primes = [p for p in range(211, 1000) if prime(p)]
    file = HERE/"strong.json"
    sets = json.loads(file.read_bytes())
    assert sorted(map(int, sets)) == [p for p in primes if p < 367]
    direct = []
    for name, R in sets.items():
        p = int(name)
        lines, hist = coverage(p, R, True)
        assert hist[0][0] >= 1 and len(R) <= p//4
        direct.append([p, len(R), lines])
    strong = [(strong_bound(p), p) for p in primes if p >= 367]
    matched = [(matched_bound(p), p) for p in primes if p >= 239]
    small = [partials(p) for p in primes if p < 239]
    return dict(cyclic=cyclic(), strong_sets_sha256=sha256(file.read_bytes()).hexdigest(),
                strong_direct=direct, matched_direct=small, strong_primes=len(strong),
                matched_primes=len(matched), max_strong_bound_billionths_and_p=max(strong),
                max_matched_bound_billionths_and_p=max(matched))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(main(), indent=2, sort_keys=True))
