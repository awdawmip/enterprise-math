"""Cross-check the middle-interval proof and the optional recurrence simplification."""
from itertools import combinations
from collections import Counter
import json


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def remove(e):
    h = (e - 1) // 2
    allowed = [x for x in range(1, e) if x % 3]
    return allowed[:h // 2] + [3 * e - x for x in allowed[:h - h // 2]]


def matched(marks, r):
    used = set()
    for x in marks:
        if x not in used and x + r in marks:
            used.add(x + r)
    return len(used)


def interval(e, holes):
    L = max([x for x in holes if x < e] + [0])
    R = min([x for x in holes if x > 2 * e] + [3 * e])
    return R - L - 1


def cuts(marks, H):
    primes = []
    A = max(marks)
    for p in range(2, A + 1):
        if all(p % q for q in primes if q * q <= p):
            primes.append(p)
    for r in range(1, H + 1):
        for p in primes:
            if p != 2 and p * r > A:
                break
            fine = Counter(x % (p * r) for x in marks)
            largest = [0] * r
            for k, n in fine.items():
                largest[k % r] = max(largest[k % r], n)
            yield r, p, len(marks) - sum(largest)


def check(e, holes, s, totals):
    H = 2 * e - s
    A = 3 * e
    marks = dict.fromkeys(x for x in range(A + 1) if x not in holes)
    require(len(marks) == A + 1 - min(s, (e - 1) // 2), ("size", e, holes))
    if e >= 4:
        require(interval(e, holes) >= A - 3 * (e // 4) - (e % 4 == 3),
                ("middle interval", e, holes))
    totals["layouts"] += 1
    for r in range(1, H + 1):
        require(matched(marks, r) > e, ("matching", e, holes, r))
        totals["lags"] += 1
    if e < 25 and len(holes) == (e - 1) // 2:
        for r, p, cut in cuts(marks, H):
            require(cut > e, ("cut", e, holes, r, p))
            totals["prime_labels"] += 1


def main():
    totals = Counter()
    for e in (*range(2, 121), 180, 256, 511):
        holes = remove(e)
        check(e, holes, max(1, len(holes)), totals)
        if e <= 18:
            for s in range(1, len(holes)):
                for subset in combinations(holes, s):
                    check(e, subset, s, totals)
    for E in range(2, 101):
        seq = [0]
        for d in range(1, 30 * E + 1):
            seq.append(d + seq[max(0, d - E)] // 2)
            q, v = divmod(d, E)
            require(seq[-1] == 2 * (d - E) + ((2 * E - v) >> q), ("closed", d, E))
            totals["closed_form_checks"] += 1
    print(json.dumps(totals, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
