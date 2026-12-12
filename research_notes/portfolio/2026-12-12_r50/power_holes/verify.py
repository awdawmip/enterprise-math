"""Negative offsets for POWER. Python standard library, all endpoints inclusive."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
import json
from math import isqrt

if not __debug__:
    raise RuntimeError("Assertions required")


def paired(e, s, a):
    return {x+d for x in range(a, a+s) for d in (0, 2*e-s)}


def uneven(e, s, t):
    return set(range(2*t+1, 2*t+s+1)) | set(range(2*e+t+1, 2*e+2*t+1))


def exceptional(s):
    e = 6*s-4
    return {1} | {x+d for x in range(2*s, 3*s-1) for d in (0, 2*e-s)}


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def cut(points, r, p):
    rows = defaultdict(Counter)
    for x in points:
        rows[x % r][x % (p*r)] += 1
    return len(points) - sum(max(v.values()) for v in rows.values())


def matching(points, r):
    pending = set(points)
    count = 0
    for x in points:
        if x in pending and x+r in pending:
            pending.remove(x)
            pending.remove(x+r)
            count += 1
    return count


def check(e, s, holes, h, with_primes=False):
    assert 0 < s < e and len(holes) == h and min(holes) >= 1 and max(holes) < 3*e
    points = sorted(set(range(3*e+1)) - holes)
    H = 2*e-s
    assert min(matching(points, r) for r in range(1, H+1)) == e+1, (e, s, holes)
    if with_primes:
        costs = [cut(points, r, p) for r in range(1, H+1)
                 for p in range(2, max(2, 3*e//r)+1) if prime(p)]
        assert min(costs) == e+1
        return len(costs)
    return 0


@cache
def masks(e, r):
    rows = []
    for start in range(r):
        a = sum(1 << k for k in range(start, 3*e+1, 2*r))
        b = sum(1 << k for k in range(start+r, 3*e+1, 2*r))
        if b:
            rows.append((a, b))
    return rows


def parity(bits, e, r):
    return sum(min((bits & a).bit_count(), (bits & b).bit_count())
               for a, b in masks(e, r))


def small_exclusion(e, s):
    """For h=2s-1 orient the larger side left. All X and single omissions."""
    assert e >= 2*s+1 and s >= 2
    H = 2*e-s
    early = [e+s-1, e+s, H-1, H-2, e+2*s-1, e+2*s-2]
    order = list(dict.fromkeys(x for x in early+list(range(1, H+1)) if 1 <= x <= H))
    full = (1 << (3*e+1)) - 1
    counts = Counter()
    for X in combinations(range(1, e), s):
        holes = sum(1 << x for x in X)
        for omitted in X:
            z = holes ^ (1 << omitted)
            if z & ((1 << (s+1)) - 1) or ((z >> s) & holes):
                counts["invalid_at_e"] += 1
                continue
            bits = full ^ holes ^ (z << H)
            for r in order:
                if parity(bits, e, r) <= e:
                    counts[r] += 1
                    break
            else:
                raise ValueError((e, s, X, omitted))
    return {"e": e, "s": s, "oriented_choices": sum(counts.values()),
            "invalid_at_e": counts["invalid_at_e"],
            "first_failed_lags": [[r, counts[r]] for r in order if counts[r]]}


def alias_checks():
    def signature(points, r):
        return tuple((a-b) % r == 0 for a, b in combinations(points, 2))

    a = sorted(set(range(12)) - {4, 5, 6, 7})
    b = [0, 3, 6]
    assert signature(a, 4) == signature(a, 8)
    assert signature(b, 1) == signature(b, 3) and signature(b, 1) != signature(b, 2)
    assert cut([0, 1, 3, 6], 1, 2) == 2 and cut([0, 1, 3, 6], 1, 3) == 1
    return True


def main():
    # These exclusions and the five exceptional constructions finish small cases.
    exclusions = [small_exclusion(e, s) for s in range(2, 6)
                  for e in range(2*s+1, 6*s-4 + int(s == 3))]
    edge = []
    for s in (2, 4, 5, 6, 7):
        e = 6*s-4
        holes = exceptional(s)
        labels = check(e, s, holes, 2*s-1, True)
        edge.append({"e": e, "s": s, "holes": sorted(holes), "prime_cuts": labels})

    # Supplementary checks. Include all admissible starts in several e ranges.
    layouts = labels = uneven_layouts = 0
    for s in range(1, 11):
        for e in sorted({6*s+1, 6*s+2, 7*s+2, 8*s+1, 10*s+3}):
            for a in range(1, e+1):
                b = e+1-a
                if min(a, b) < 2*s+1 or max(a, b) < 4*s+1:
                    continue
                labels += check(e, s, paired(e, s, a), 2*s, s <= 3)
                layouts += 1
        for t in range(s//2, s+1):
            for e in [2*s+4*t+1, 2*s+4*t+2, 6*s+3]:
                labels += check(e, s, uneven(e, s, t), s+t, s <= 4)
                uneven_layouts += 1
    for s in range(8, 41):
        labels += check(6*s-4, s, exceptional(s), 2*s-1, s <= 10)

    print(json.dumps({
        "small_exclusions": exclusions,
        "oriented_choices": sum(x["oriented_choices"] for x in exclusions),
        "small_exceptional_witnesses": edge,
        "supplementary_paired": layouts,
        "supplementary_uneven": uneven_layouts,
        "supplementary_exceptional": 33,
        "supplementary_prime_cuts": labels,
        "two_aliases": alias_checks(),
    }, indent=2))


if __name__ == "__main__":
    main()
