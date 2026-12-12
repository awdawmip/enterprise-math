"""Finite checks for the positive-offset POWER note. Python >= 3.10."""

from collections import Counter
from itertools import combinations
from math import comb
import json


def require(ok, label):
    if not ok:
        raise ValueError(label)


def blocks(e, s):
    """The uniform construction for all s >= 0, as ordered marks."""
    E = e + 1
    N = 3 * e + s + 1
    if s < 2:
        return list(range(N))
    P = e + (s + 2) // 3
    return [*range(E), *range(P, P + E), *range(N - P, N)]


def extra(e):
    """One more hole at the first departure, s = 3e + 10 and e >= 3."""
    E = e + 1
    return [*range(E), *range(E + 1, 2 * E), 3 * E,
            *range(3 * E + 4, 4 * E + 3), 4 * E + 4,
            *range(5 * E + 4, 6 * E + 5)]


def upper(e, s):
    """Joint boundary count, with both endpoints possibly absent."""
    t, a = divmod(s, 3)
    u = max(0, t + a - 2)
    bound = [0]
    for d in range(1, t + 1):
        bound.append(d + bound[max(0, d - e - 1)] // 2)
    return t + (bound[t] + bound[u]) // 2


def match(marks, r):
    """Pick the earliest free edge of each run, directly on the path graph."""
    free = set(marks)
    found = 0
    for x in marks:
        if x in free and x + r in free:
            free.remove(x)
            free.remove(x + r)
            found += 1
    return found


def prime_cuts(marks, H):
    """Literal coarse/fine residue counts, also testing 2r above the span."""
    A = marks[-1]
    primes = []
    for p in range(2, A + 1):
        if all(p % q for q in primes if q * q <= p):
            primes.append(p)
    for r in range(1, H + 1):
        for p in primes:
            if p != 2 and p * r > A:
                break
            fine = Counter(x % (p * r) for x in marks)
            largest = [0] * r
            for c, size in fine.items():
                largest[c % r] = max(largest[c % r], size)
            yield r, p, len(marks) - sum(largest)


def audit(e, s, case, totals):
    H = 2 * e + s
    A = H + e
    E = e + 1
    target = max(0, 2 * s // 3 - 1)
    if case == "extra":
        require(e >= 3 and s == 3 * e + 10, (case, e, s))
        target += 1
        marks = extra(e)
    else:
        marks = blocks(e, s)
    require(marks == sorted(set(marks)), ("repeated", e, s))
    require((marks[0], marks[-1], A + 1 - len(marks)) == (0, A, target),
            ("size", case, e, s))
    require(target <= upper(e, s), ("bound", case, e, s))
    if s <= 3 * e + 9 or case == "extra":
        require(target == upper(e, s), ("sharp", case, e, s))
    totals[case + "_cases"] += 1
    for r in range(1, H + 1):
        require(match(marks, r) >= E, ("matching", case, e, s, r))
        totals["match_lags"] += 1
    if e <= 10 or case == "extra" and e <= 32:
        for r, p, cost in prime_cuts(marks, H):
            require(cost >= E, ("cut", case, e, s, r, p))
            totals["prime_labels"] += 1


def reject_boundary(e):
    """Exhaust all hole choices at the only still possible excessive size."""
    s = 3 * e + 10
    E = e + 1
    H = 2 * e + s
    N = H + E
    h = 2 * s // 3
    require(upper(e, s) == h, ("candidate size", e))
    masks = {}
    for r in range(H - 1, 0, -1):
        masks[r] = [(sum(1 << x for x in range(c, N, 2 * r)),
                     sum(1 << x for x in range(c + r, N, 2 * r)))
                    for c in range(r)]
    hist = Counter()
    for holes in combinations(range(E, H), h):
        support = ((1 << N) - 1) ^ sum(1 << x for x in holes)
        for r, pairs in masks.items():
            parity = sum(min((support & odd).bit_count(), (support & even).bit_count())
                         for odd, even in pairs)
            if parity <= e:
                hist[r] += 1
                break
        else:
            raise ValueError(("unexcluded", e, holes))
    require(hist.total() == comb(H - E, h), ("coverage", e))
    return dict(e=e, s=s, holes=h, total=hist.total(),
                first_failing_parity_lag=dict(sorted(hist.items())))


def signature(marks, r):
    """A named equality partition, with no use of cut or matching formulas."""
    first = {}
    return tuple(first.setdefault(x % r, x) for x in marks)


def direct():
    cases = erased_sets = 0
    for e in (1, 2, 3):
        for s in range(9):
            H = 2 * e + s
            A = H + e
            marks = blocks(e, s)
            cases += 1
            for size in range(e + 1):
                for erased in combinations(marks, size):
                    live = [x for x in marks if x not in erased]
                    seen = {}
                    for r in range(1, A + 2):
                        label = min(r, H + 1)
                        key = signature(live, r)
                        require(seen.setdefault(key, label) == label,
                                ("alias", e, s, erased, r))
                    erased_sets += 1
    live = [x for x in range(12) if x not in (4, 5, 6, 7)]
    require(signature(live, 4) == signature(live, 8), "4/8")
    require(signature([0, 3, 6], 1) == signature([0, 3, 6], 3), "1/3")
    require(min(sum(x % 2 == c for x in (0, 1, 3, 6)) for c in (0, 1)) == 2,
            "parity alone misses 1/3")
    return dict(cases=cases, erased_sets=erased_sets, preserved_aliases=["4/8", "1/3"])


def main():
    totals = Counter()
    for e in range(1, 33):
        for s in range(3 * e + 16):
            audit(e, s, "blocks", totals)
    for e in (1, 4, 11, 32, 64):
        for s in (12 * e + 29, 12 * e + 30, 12 * e + 31):
            audit(e, s, "blocks", totals)
    for e in (*range(3, 65), 100, 200):
        audit(e, 3 * e + 10, "extra", totals)
    print(json.dumps(dict(constructions=totals, direct=direct(),
                          first_departure=[reject_boundary(1), reject_boundary(2)]),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
