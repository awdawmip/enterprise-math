"""Independent finite checks of abstract query costs. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import isqrt
import json

from four import (adaptive_centers, adaptive_near, consecutive, fixed_centers,
                  hits, predicted, signatures, verify_strategy)
from threshold import certificate, profile

if not __debug__:
    raise RuntimeError("Run without -O")


def primes(limit):
    return [p for p in range(5, limit+1) if all(p % d for d in range(2, isqrt(p)+1))]


def fibers(q):
    out = [[] for _ in range(q)]
    # Use representatives >=2, avoiding the two exceptional original shells.
    for x in range(2*q, 4*q):
        value = (1+(3*x*x+x % 2)//2) % q
        out[value].append(x % (2*q))
    return out


def ratio(shape, q):
    a = next(x for x in shape if x % 2 == 0) % q
    b = next(x for x in shape if x % 2) % q
    assert 3*(a*a-b*b) % q == 1
    return {(u*pow(v, -1, q)) % q for u, v in ((a, b), (b, a)) for u in (u, -u)}


def windows(n, f):
    """Brute comparison with every nonzero relative shift."""
    best = 0
    for s in range(1, n):
        a = sorted(set(f) ^ hits(n, f, s))
        if not a:
            return None
        best = max(best, n-a[-1]+a[0], *(b-a for a, b in zip(a, a[1:])))
    return best


def primary():
    counts = Counter()
    first = {}
    for q in primes(997):
        n = 2*q
        all_f = fibers(q)
        h = (5*pow(3, -1, q)) % q
        f = all_f[h]
        u = pow(3, -1, n)
        assert {(3*x) % n for x in f} == {1, 2, n-1, n-2}
        m, a, length = predicted(q)
        chosen = [(x*u) % n for x in fixed_centers(q)]
        assert len(chosen) == len(set(chosen)) == m
        words = signatures(n, f, chosen)
        assert len(set(words)) == n
        pre = [(x*u) % n for x in adaptive_centers(q)]
        depth, leaves = verify_strategy(n, f, pre)
        assert depth == a and leaves == n
        assert length == consecutive(n, f)
        counts["primes"] += 1
        counts["fixed_phases"] += n
        counts["adaptive_leaves"] += leaves
        if q <= 31:
            first[q] = {"target": h, "fixed_cost": m, "adaptive_cost": a,
                        "consecutive": length, "fixed_offsets": sorted((-x) % n for x in chosen),
                        "adaptive_prefix_offsets": [(-x) % n for x in pre]}
        if q <= 199:
            for g in all_f:
                if not g:
                    continue
                assert consecutive(n, g) == windows(n, g)
                counts["all_target_windows"] += 1
                counts["brute_shifts"] += n-1
                if len(g) == 4 and q % 5 in (3, 4):
                    code = ratio(g, q)
                    counts["arithmetic_four_tested"] += 1
                    if q % 5 == 3:
                        if 3 in code:
                            counts["ratio_3"] += 1
                    else:
                        if 2 in code:
                            counts["ratio_2"] += 1
                        if 4*pow(3, -1, q) % q in code:
                            counts["ratio_4_over_3"] += 1
    return {"counts": counts, "small": first}


def lower_check():
    """Exhaust all lower-bound fixed designs for q=13, h=5/3.

    The incidence equality forces exactly one zero signature. Translate it
    to phase 0. Every other offset subset of the required size is examined.
    """
    q = 13
    n = 2*q
    f = fibers(q)[5*pow(3, -1, q) % q]
    pairs = list(combinations(range(n), 2))
    masks = []
    for c in range(n):
        yes = hits(n, f, c)
        if 0 not in yes:
            masks.append(sum(1 << k for k, (x, y) in enumerate(pairs) if (x in yes) != (y in yes)))
    all_pairs = (1 << len(pairs))-1
    visited = valid = 0
    for design in combinations(masks, 10):
        covered = 0
        for v in design:
            covered |= v
        valid += int(covered == all_pairs)
        visited += 1
    assert visited == 646646 and valid == 0
    return {"q": q, "size": 10, "visited_after_translation": visited, "valid": valid}


def depth_brute(n, f):
    tests = [sum(1 << x for x in hits(n, f, c)) for c in range(n)]

    @lru_cache(None)
    def solve(mask):
        if mask.bit_count() <= 1:
            return 0
        best = n
        for t in tests:
            a, b = t & mask, mask & ~t
            if a and b:
                best = min(best, 1+max(solve(a), solve(b)))
        return best

    return solve((1 << n)-1)


def direct_prefix(q, d):
    """Independent test for the adaptive lower bound, no endpoint encoding."""
    n = 2*q
    f = (0, 1, d, d+1)
    tests = [sum(1 << x for x in hits(n, f, c)) for c in range(n)]
    full = (1 << n)-1
    for other in combinations(tests[1:], (q-3)//2):
        seen = tests[0]
        for t in other:
            seen |= t
        need = full ^ seen
        if need.bit_count() <= 3:
            return True
        if need.bit_count() == 4 and any((t & need).bit_count() == 2 for t in tests):
            return True
    return False


def adaptive():
    rows = []
    for q in primes(17):
        n = 2*q
        for d in range(3, q, 2):
            normalized = min(d, pow(d, -1, n), (-pow(d, -1, n)) % n)
            if normalized != d:
                continue
            centers = adaptive_near(q, d, 0)
            ok = centers is not None
            if q <= 13:
                assert ok == direct_prefix(q, d)
            if q <= 7:
                exact = depth_brute(n, (0, 1, d, d+1))
                assert ok == (exact == (q+3)//2)
            if d == 3:
                assert ok == (predicted(q)[1] == (q+3)//2)
            rows.append({"q": q, "d": d, "lower_attained": ok, "centers": centers})
    return rows


if __name__ == "__main__":
    print(json.dumps({"family": primary(), "fixed_13": lower_check(), "dual": certificate(),
                      "cyclic_equations": [profile(q) for q in primes(79) if q % 5 in (3, 4)],
                      "adaptive_lower": adaptive()}, indent=2, sort_keys=True))
