"""PFSS frozen geometry. No q-primality inputs, null samples or residuals."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import json


SCALES = (10**6, 3 * 10**6, 10**7, 3 * 10**7, 10**8)
MILLI = (10, 3, 1)
WHEEL = 210
Q = 1 << 60
N = 18
DIM = len(SCALES) * len(MILLI) * 32


def require(test, reason):
    if not test:
        raise ArithmeticError(reason)


def series(x):
    # 2 atanh(x), with 0 <= x <= 1/3.
    require(0 <= x <= F(1, 3), "log input")
    y = x * x
    s = F(0)
    for i in reversed(range(N)):
        s = s * y + F(1, 2 * i + 1)
    s *= 2 * x
    return s, s + 2 * x ** (2 * N + 1) / ((2 * N + 1) * (1 - y))


LOG2 = series(F(1, 3))


@lru_cache(None)
def log_bounds(n):
    e = n.bit_length() - 1
    y = 1 << e
    lo, hi = series(F(n - y, n + y))
    return (int(Q * (lo + e * LOG2[0])),
            1 + int(Q * (hi + e * LOG2[1])))


def bin_of(X, p):
    x, X1 = log_bounds(X)
    y, Y1 = log_bounds(p)
    require(0 < y < Y1 < x, "log enclosure")
    bottom, top = y ** 32, Y1 ** 32
    den_min, den_max = (x - Y1) ** 32, (X1 - y) ** 32
    for b in range(1, 32):
        power = 3 ** (32 - b)
        if top * power < den_min:
            return b - 1
        require(bottom * power > den_max, ("bin ambiguity", X, p, b))
    return 31


def prime_factor(p):
    return p >= 2 and all(p % t for t in range(2, isqrt(p) + 1))


def design(p_mode):
    events = {}
    channels = []
    counts = [0] * DIM
    maxima = []
    for i, X in enumerate(SCALES):
        xmax = 0
        for p in range(2, 1 + isqrt(X * 101 // 100)):
            if p ** 4 <= X or gcd(p, WHEEL) > 1:
                continue
            if p_mode == "prime" and not prime_factor(p):
                continue
            b = bin_of(X, p)
            for t, a in enumerate(MILLI):
                U = X * (1000 + a) // 1000
                if p * p > U:
                    continue
                row = (3 * i + t) * 32 + b
                counts[row] += 1
                channels.append((row, p, X, U))
                l, r = max(p + 1, X // p + 1), U // p
                if l <= r:
                    events.setdefault(l, Counter())[row] += 1
                    events.setdefault(r + 1, Counter())[row] -= 1
                    xmax = max(xmax, r)
        maxima.append(xmax)
    return events, counts, maxima, channels


def cuts(maximum, exponent, step):
    power = 1
    j = 0
    values = [0]
    while values[-1] <= maximum:
        v = step * (power >> (exponent * j))
        if v > values[-1]:
            values.append(v)
        j += 1
        power *= (1 << exponent) + 1
    return values


def same(values, q):
    return values[bisect_right(values, q) - 1] <= q - WHEEL


def clean(V):
    return {i: x for i, x in V.items() if x}


class UnitMinor:
    """Use only integer operations, discarding a trial column if it needs division."""
    def __init__(self):
        self.support = set()
        self.basis = {}
        self.address = {}

    def add(self, q, column):
        if not column:
            return
        self.support.update(column)
        v = dict(column)
        while v:
            i = min(v)
            a = v[i]
            if i not in self.basis:
                if abs(a) == 1:
                    self.basis[i] = {j: a * x for j, x in v.items()}
                    self.address[i] = q
                return
            for j, x in self.basis[i].items():
                v[j] = v.get(j, 0) - a * x
                if v[j] == 0:
                    del v[j]

    def check(self, mode, direct, A, B):
        require(set(self.basis) == self.support, ("missing unit pivots", mode))
        rows = sorted(self.support)
        addresses = [self.address[i] for i in rows]
        # Rebuild the minor from the original product inequalities. No event
        # sweep or simultaneous column updates are used in this verification.
        columns = []
        for q in addresses:
            if mode != "all_q":
                require(gcd(q, WHEEL) == 1, "wheel eligibility")
            v = direct(q).copy()
            if mode in ("A", "B", "A_and_B"):
                for cells in ([A] if mode == "A" else [B] if mode == "B" else [A, B]):
                    require(bisect_right(cells, q) == bisect_right(cells, q - WHEEL),
                            "pivot crosses quota")
                for i, x in direct(q - WHEEL).items():
                    v[i] = v.get(i, 0) - x
            v = clean(v)
            require(set(v) <= self.support, "active direction outside support")
            columns.append(v)
        # Integer row elimination on the transpose, no swaps or rescaling.
        det = 1
        for pos, i in enumerate(rows):
            pivot = columns[pos]
            require(min(pivot) == i and abs(pivot[i]) == 1, ("direct pivot", i))
            det *= pivot[i]
            for target in columns[pos + 1:]:
                factor = target.get(i, 0) * pivot[i]
                if factor:
                    for j, x in pivot.items():
                        target[j] = target.get(j, 0) - factor * x
                        if not target[j]:
                            del target[j]
        zeros = set(range(DIM)) - self.support
        return {
            "determinant": det, "dimension": len(rows),
            "fixed_count_by_scale": [sum(i + j in zeros for j in range(96))
                                     for i in range(0, DIM, 96)],
            "fixed_bin_masks_hex": masks(zeros),
            "q_for_ascending_active_rows": addresses
        }


def masks(rows):
    return [[format(sum(1 << b for b in range(32) if i + j + b in rows), "08x")
             for j in (0, 32, 64)] for i in range(0, DIM, 96)]


def compute(p_mode):
    events, counts, maxima, channels = design(p_mode)
    maximum = max(maxima) + WHEEL + 1
    A = cuts(maximum, 10, 1)
    B = cuts(maximum, 6, WHEEL)
    points = set(events) | set(A) | set(B)
    points.update(v + WHEEL for v in list(points))
    points = sorted(v for v in points if 0 < v <= maximum) + [maximum + 1]
    results = {mode: UnitMinor() for mode in ("all_q", "wheel_q", "A", "B", "A_and_B")}
    now = Counter()
    prev = Counter()
    for x, y in zip(points, points[1:]):
        if x in events:
            now.update(events[x])
            now = Counter(clean(now))
        if x - WHEEL in events:
            prev.update(events[x - WHEEL])
            prev = Counter(clean(prev))
        require(all(v > 0 for v in now.values()), "negative incidence")
        results["all_q"].add(x, now)
        w = next((z for z in range(x, min(y, x + WHEEL)) if gcd(z, WHEEL) == 1), None)
        if w is None:
            continue
        results["wheel_q"].add(w, now)
        a, b = same(A, w), same(B, w)
        if a or b:
            change = clean({j: now[j] - prev[j] for j in set(now) | set(prev)})
            if a:
                results["A"].add(w, change)
            if b:
                results["B"].add(w, change)
            if a and b:
                results["A_and_B"].add(w, change)
    require(not now and not prev, "last jump")

    @lru_cache(None)
    def direct(q):
        tally = {}
        for i, p, X, upper in channels:
            if p < q and X < p * q <= upper:
                tally[i] = tally.get(i, 0) + 1
        return tally

    empty = {i for i, n in enumerate(counts) if not n}
    require(empty == ({0, 13, 32, 45, 64, 77} if p_mode == "prime" else {0, 32, 64}),
            "empty factor bins")
    require(results["all_q"].support == results["wheel_q"].support == set(range(DIM)) - empty,
            "raw support")
    require(results["A"].support == results["A_and_B"].support, "joint support")
    return {
        "largest_queried_q": maxima,
        "channels_including_empty_intervals": sum(counts),
        "empty_p_bin_masks_hex": masks(empty),
        "event_intervals": len(points) - 1,
        "spaces": {k: v.check(k, direct, A, B) for k, v in results.items()}
    }


def main():
    require((37 ** 27 > 10 ** 42 and 3 ** 31 * 7 ** 32 > 20 ** 32
             and 113 ** 73 < 10 ** 150 and 3 ** 19 * 25 ** 32 < 48 ** 32
             and 127 ** 97 > 10 ** 204 and 3 ** 18 * 34 ** 32 > 63 ** 32),
            "elementary log witnesses")
    require(all(gcd(n, 210) > 1 for n in range(32, 37)), "first wheel obstruction")
    require(all(not prime_factor(n) for n in range(114, 127)), "second gap")
    require(50189 == 31 * 1619 and (50189 - 419) % 210 == 0, "symmetry witness")
    result = {
        "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "Frozen discovery geometry only. No q primality input, samples or residual tests.",
        "scales": list(SCALES), "width_thousandths": list(MILLI),
        "bins_zero_based": 32, "log_series_terms": N, "log_fixed_point": Q,
        "fixed_prime_p": compute("prime"), "fixed_wheel_p": compute("wheel")
    }
    # Compact multiline arrays for long integer certificates.
    out = json.dumps(result, indent=2)
    for table in (result["fixed_prime_p"], result["fixed_wheel_p"]):
        for info in table["spaces"].values():
            values = info["q_for_ascending_active_rows"]
            old = json.dumps(values, indent=2).replace("\n", "\n        ")
            lines = [", ".join(map(str, values[i:i + 12])) for i in range(0, len(values), 12)]
            new = "[\n          " + ",\n          ".join(lines) + "\n        ]"
            out = out.replace(old, new)
    require(json.loads(out) == result, "serialized certificate")
    print(out)


if __name__ == "__main__":
    main()
