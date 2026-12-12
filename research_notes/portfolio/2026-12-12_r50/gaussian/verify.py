"""Arithmetic and unfolded witness checks for the Gaussian prime bound."""

from collections import deque
import csv
import json
from math import isqrt, prod
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PRIMES = (3, 5, 13, 17, 29, 37)
Q = prod(PRIMES)
T = (Q - 1) // 2
STEPS = [(u, v) for u in (-1, 0, 1) for v in (-1, 0, 1) if u or v]


def check(value):
    if not value:
        raise ArithmeticError("certificate mismatch")


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def gp(x, y):
    if x and y:
        return prime(x * x + y * y)
    p = abs(x or y)
    return p % 4 == 3 and prime(p)


def walk(start, steps, accept):
    check(accept(*start))
    component = {start}
    queue = deque([start])
    tested = {start}
    while queue:
        x, y = queue.popleft()
        for a, b in steps:
            v = (x + a, y + b)
            if v in tested:
                continue
            tested.add(v)
            if accept(*v):
                component.add(v)
                queue.append(v)
                check(len(component) <= 1000000)
    return component


def associates(x, y):
    return {(x, y), (-y, x), (-x, -y), (y, -x)}


def generators(bound):
    ideals = []
    for a in range(1, isqrt(bound) + 1):
        for b in range(isqrt(bound - a * a) + 1):
            if gp(a, b) and (a + b) % 2:
                ideals.append((a, b))
    return sorted(ideals, key=lambda v: (v[0]**2 + v[1]**2, v[0]))


def exceptional(bound):
    steps = [(x, y) for x in range(-2, 3) for y in range(-2, 3)
             if 0 < x * x + y * y <= 4]
    cluster = walk((1, 1), steps, gp)
    check(len(cluster) == 720)
    original = associates(1, 1)
    restored = set()
    for a, b in generators(bound):
        restored.update(associates(a, b))
        if any((a * a + b * b) % p == 0 for p in PRIMES):
            original.update(associates(a, b))
    check(bound >= 37 and len(original) == 48 and original <= cluster)
    max_r2 = max(x*x + y*y for x, y in cluster)
    check(max_r2 == 2053)
    outside = restored - cluster
    unseen = set(outside)
    sizes = {}
    while unseen:
        part = walk(min(unseen), steps, gp)
        check(part.isdisjoint(cluster))
        unseen -= part
        sizes[len(part)] = sizes.get(len(part), 0) + 1
    return {"size": len(cluster), "max_norm": max_r2,
            "base_exceptionals": len(original),
            "additional_exceptionals_outside_root": len(outside),
            "other_size_counts": dict(sorted(sizes.items())),
            "exceptional_maximum": max(len(cluster), max(sizes, default=0))}


def is_open(x, y):
    n = x*x + y*y
    return all(n % p for p in PRIMES)


def actual_witness(row, offset):
    start = (row[1], row[offset + 1])
    component = walk(start, STEPS, is_open)
    x, y = zip(*component)
    span = [max(x) - min(x), max(y) - min(y)]
    check(len(component) <= row[4] and max(span) <= row[6])
    check((len(component) if offset == 4 else max(span)) == row[offset])
    check(max(abs(u - start[0]) for u in x) <= row[8])
    return {"line": row[0], "seed": start, "size": len(component), "spans": span}


def grid():
    with (ROOT / "lines.csv").open(newline="") as file:
        rows = []
        for num, items in enumerate(csv.reader(file)):
            check(len(items) == 10)
            r = list(map(int, items[:9]))
            check(r[0] == num and len(items[9]) == 16)
            check(0 <= int(items[9], 16) < 2**64)
            check(0 <= r[1] <= T and 0 < r[2] <= r[3])
            check(0 <= r[5] <= T and 0 <= r[7] <= T)
            check(0 < r[4] <= 2 * 2**20 and 0 <= r[8] <= 1054)
            rows.append(r)
    m = len(rows) - 1
    check(m > 0 and m & (m - 1) == 0)
    check(sorted(row[1] for row in rows) == [j * Q // (2*m) for j in range(m + 1)])
    positions = sorted({(sign * row[1]) % Q for row in rows for sign in (-1, 1)})
    gap = max(b - a for a, b in zip(positions, positions[1:] + [Q]))
    check(gap == (Q + 2*m - 1) // (2*m))
    size_winner = max(rows, key=lambda row: row[4])
    span_winner = max(rows, key=lambda row: row[6])
    return {"lines": len(rows), "distinct_residues": len(positions),
            "folded_components_with_repetitions": sum(r[2] for r in rows),
            "folded_visits_with_repetitions": sum(r[3] for r in rows),
            "max_size": size_winner[4], "max_span": span_winner[6],
            "largest_horizontal_excursion": max(r[8] for r in rows),
            "max_gap": gap, "unobserved_side": gap - 1,
            "size_witness": actual_witness(size_winner, 4),
            "span_witness": actual_witness(span_winner, 6)}


def small_squares(side):
    # Exhaustive translated charts for the full ideal list with norm <=13.
    # Rational norm divisibility is exact here because both split ideals occur.
    period = 3 * 5 * 13
    n = period + side
    prefix = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n):
        running = 0
        for j in range(n):
            v = i*i + j*j
            running += int(bool(v % 3 and v % 5 and v % 13))
            prefix[i + 1][j + 1] = prefix[i][j + 1] + running
    best = max(prefix[i + side][j + side] + prefix[i][j] -
               prefix[i + side][j] - prefix[i][j + side]
               for i in range(period) for j in range(period))
    return best


def load_counts():
    counts = {}
    with (ROOT / "sieve.txt").open() as f:
        for line in f:
            r = {k: int(v) for k, v in (pair.split("=") for pair in line.split())}
            check(len(generators(r["bound"])) == r["ideals"])
            check(0 <= r["survivors"] <= r["side"]**2)
            counts[r["side"], r["bound"]] = r["survivors"]
    return counts


def winding():
    with (ROOT / "wind.txt").open() as f:
        row = {k: int(v) for k, v in (pair.split("=") for pair in f.read().split())}
    width = row["width"]
    check(row["Q"] == Q and 0 < width < Q)
    good = []
    for p in PRIMES:
        good.append([sum(1 << y for y in range(width) if (x*x + y*y) % p)
                     for x in range(p)])
    a, b, c, d, e, f = good
    total = 0
    prev2 = prev = 0
    for x in range(T + 1):
        allowed = a[x % 3] & b[x % 5] & c[x % 13] & d[x % 17] & e[x % 29] & f[x % 37]
        active = (allowed if not x else
                  (prev2 | (prev << 1) | (prev >> 1) | prev) & allowed)
        fresh = active
        while fresh:
            old = active
            active |= allowed & ((fresh << 2) | (fresh >> 2) | (fresh << 1) | (fresh >> 1))
            fresh = active ^ old
        pop = active.bit_count()
        if x == 0:
            check(pop == row["first"])
        total += pop
        prev2, prev = prev, active
    check(0 < pop == row["final"] and total == row["total"])
    return row


def main():
    observed = grid()
    n = observed["unobserved_side"]
    counts = load_counts()
    small = {}
    for side in (1, 2, 4, 7, 13, 25, 64, 195):
        best = small_squares(side)
        upper = counts[side, 13]
        check(best <= upper)
        small[side] = {"observed": best, "upper": upper}
    candidates = [(max(count, exceptional(b)["exceptional_maximum"]), b)
                  for (m, b), count in counts.items() if m == n and b >= 37]
    size, bound = min(candidates)
    root = exceptional(bound)
    limit = max(size, root["size"], observed["max_size"])
    diameter = 2 * max(observed["max_span"], n - 1)
    check(diameter**2 >= 4 * root["max_norm"])
    result = {"winding": winding(), "grid": observed, "root": root, "ideal_bound": bound,
              "ideals": len(generators(bound)), "survivors": counts[n, bound],
              "small_shift_cases": 195**2 * len(small),
              "small_squares": small,
              "vertices_upper": limit, "physical_diameter_upper": diameter}
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
