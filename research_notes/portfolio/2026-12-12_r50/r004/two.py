"""Check the two exterior equation characterization by subgroup enumeration."""

from functools import lru_cache
from itertools import product
import json


def require(ok):
    if not ok:
        raise ArithmeticError("two exterior tests mismatch")


def subgroups(n, p, q):
    """Adjoin subgroups of index p over each known one, avoiding repeated cosets."""
    all_points = list(product(range(q), repeat=n))
    times_p = {z: tuple(p*t % q for t in z) for z in all_points}
    zero = frozenset({(0,)*n})
    known, queue = {zero}, [zero]
    for h in queue:
        skip = set(h)
        for z in all_points:
            if z in skip or times_p[z] not in h:
                continue
            added = {tuple((x+a*y) % q for x, y in zip(v, z))
                     for a in range(1, p) for v in h}
            skip.update(added)
            new = h | added
            require(len(new) == p*len(h))
            if new not in known:
                known.add(new)
                queue.append(new)
    return queue


def one(p, k, b):
    q = p**k
    targets = subgroups(b, p, q)

    @lru_cache(None)
    def cyclic(u, v):
        if u == v:
            return True
        ratio = len(u)//len(v)
        # Some generator has order ratio modulo the denominator.
        return any(tuple((ratio//p)*x % q for x in z) not in v for z in u)

    edges = {u: {v for v in targets if v <= u and cyclic(u, v)} for u in targets}
    expected = set()
    fails_bound = fails_binary = 0
    for start in targets:
        for a in edges[start]:
            for b1 in edges[start]:
                common = a & b1
                for bottom in edges[a] & edges[b1]:
                    if len(common)*len(start) > q*len(bottom)*min(len(a), len(b1)):
                        fails_bound += 1
                        continue
                    if (p == 2 and len(start) == q*len(bottom) and cyclic(start, bottom)
                            and a == b1 and bottom < a < start):
                        fails_binary += 1
                        continue
                    expected.add((start, a, b1, bottom))
    observed = set()
    modules = subgroups(b+2, p, q)
    for relation in modules:
        four = tuple(frozenset(z[:b] for z in relation
                               if (not (mask & 1) or z[b] == 0)
                               and (not (mask & 2) or z[b+1] == 0)) for mask in range(4))
        observed.add(four)
    require(observed == expected)
    return {"p": p, "K": k, "b": b, "source_modules": len(modules),
            "admissible": len(observed), "rejected_height": fails_bound,
            "rejected_binary": fails_binary}


def main():
    params = [(2, 1, 1), (2, 1, 2), (2, 1, 3), (2, 2, 1), (2, 2, 2),
              (2, 3, 1), (3, 1, 1), (3, 1, 2), (3, 1, 3), (3, 2, 1), (5, 1, 2)]
    results = [one(*param) for param in params]
    print(json.dumps(results, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
