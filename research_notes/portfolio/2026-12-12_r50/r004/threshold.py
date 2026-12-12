"""Exhaustive small threshold tests and direct verification of constructions."""

from itertools import combinations, product
import json

from machine import Ring, require
from two import subgroups


def threshold(rows, p, k, e, t):
    """Secret is the first coordinate, in p^(k-e) R."""
    generator = p**(k-e)
    if generator not in {row[0] for row in rows}:
        return None
    active = [tuple(i for i, x in enumerate(row[1:]) if x == 0)
              for row in rows if row[0] != 0]
    level = 1 + max(map(len, active))
    if level > t:
        return None
    top = [set(i for i, x in enumerate(row[1:]) if x == 0)
           for row in rows if row[0] == generator]
    if any(not any(w.issuperset(a) for w in top) for a in combinations(range(t), level-1)):
        return None
    return level


def regenerate_dual(rows, ring, e, t):
    """Orthogonal in (R/p^e) x R^t, stored with both secrets in the ideal."""
    scale = ring.p**(ring.K-e)
    generators = ring.kernel(sorted(rows), t+1)
    out = set()
    for x in product(range(ring.q), repeat=len(generators)):
        values = tuple(sum(c*v for c, v in zip(x, col)) % ring.q
                       for col in zip(*generators)) if generators else (0,)*(t+1)
        out.add((scale*values[0] % ring.q,) + values[1:])
    return out


def enumerate_thresholds(p, k, t):
    ring = Ring(p, k)
    groups = subgroups(t+1, p, ring.q)
    counts = [[0]*t for _ in range(k)]
    duals = projections = 0
    for rows in groups:
        base = {v[0] for v in rows}
        if len(base) == 1:
            continue
        e = next(j for j in range(1, k+1) if p**j == len(base))
        h = threshold(rows, p, k, e, t)
        if h is None:
            continue
        counts[e-1][h-1] += 1
        dual = regenerate_dual(rows, ring, e, t)
        require(len(rows)*len(dual) == p**e * ring.q**t)
        require(threshold(dual, p, k, e, t) == t-h+1)
        duals += 1
        if e == k:
            require(len(rows) == ring.q**h)
            for coords in combinations(range(t+1), h):
                image = {tuple(z[i] for i in coords) for z in rows}
                require(len(image) == ring.q**h)
                projections += 1
    for h in range(1, t+1):
        require(bool(counts[k-1][h-1]) == (h in (1, t) or t <= p))
    for e in range(1, k+1):
        require(bool(counts[e-1][1]) == (t <= p**(k-e+1)))
    return {"p": p, "K": k, "probes": t, "modules": len(groups),
            "by_e_then_k": counts, "duals": duals, "full_projections": projections}


def pair(p, k, e):
    q = p**k
    t = p**(k-e+1)
    rows = {(p**(k-e)*v % q,)+tuple((a*v+y) % q for a in range(t))
            for v in range(q) for y in range(q)}
    require(threshold(rows, p, k, e, t) == 2)
    return {"p": p, "K": k, "e": e, "probes": t, "rows": len(rows)}


def full_family(p, k):
    """Use t=p, including the secret column as evaluation at infinity."""
    ring = Ring(p, k)
    total = 0
    for h in range(2, p):
        points = [tuple(i == h-1 for i in range(h))] + [
            tuple(pow(t, i, ring.q) for i in range(h)) for t in range(p)]
        for coordinates in combinations(points, h):
            require(not ring.kernel(coordinates, h))
            total += 1
    return {"p": p, "K": k, "probes": p, "minors": total}


def main():
    tests = [(2, 1, 2), (2, 1, 3), (2, 1, 4), (2, 1, 5),
             (2, 2, 2), (2, 2, 3), (2, 3, 2), (3, 1, 3), (3, 1, 4)]
    result = {"exhaustive": [enumerate_thresholds(*x) for x in tests],
              "pair": [pair(p, k, e) for p, k in ((2, 4), (3, 3), (5, 2))
                       for e in range(1, k+1)],
              "full_family": [full_family(p, 2) for p in (3, 5, 7, 11)]}
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
