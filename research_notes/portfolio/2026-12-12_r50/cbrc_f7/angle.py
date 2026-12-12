"""Rational verification on all row-ratio types of the signed angular table."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")


def samples(events):
    """One point in each open gap (including tails) and each event itself."""
    a = sorted(set(events))
    yield a[0] - 1
    for i, x in enumerate(a):
        yield x
        if i + 1 < len(a):
            y = a[i + 1]
            yield F(x.numerator + y.numerator, x.denominator + y.denominator)
    yield a[-1] + 1


def verify():
    data = json.loads(Path(__file__).with_name("angular.json").read_text())
    S = list(map(F, data["cuts"]))
    assert S == sorted(set(S)) and S[0] == 0 and 1 in S and 2 in S
    H = data["denominator"]
    assert type(H) is int and H > 0
    for name in ("positive_y", "negative_y"):
        assert len(data[name]) == 2 * len(S)
        assert all(type(q) is int and 2 * q >= H for q in data[name])
    values = [0, H] + data["positive_y"] + data["negative_y"]

    def label(x, y):
        if y == 0:
            return int(x != 0)
        a = F(abs(x), abs(y))
        j = bisect_left(S, a)
        after = j == len(S) or S[j] != a
        # An open gap belongs to the cut immediately below it.
        return 2 + (y < 0) * (2 * len(S)) + 2 * j - int(after)

    forced = {0, 1, label(2, 1), label(-1, -1)}
    assert all(2 * values[k] == H for k in forced - {0, 1})

    def field(r, t):
        return values[label(2 * r - t, r - t)]

    T = {F(1)} | {(2 - c) / (1 - c) for u in S for c in (u, -u) if c != 1}
    W = {a / b for a in T for b in T if b}
    assert {0, 1} <= W
    spans = Counter()
    sample_count = 0
    for lam in samples(W):
        if lam == 1:
            continue
        for sign in (1, -1):
            r, s = lam.denominator * sign, lam.numerator * sign
            events = {h * t for h in (r, s) for t in T}
            diff = [field(s, t) - field(r, t) for t in samples(events)]
            sample_count += len(diff)
            spans[max(diff) - min(diff)] += 1
    E = F(max(spans), H)
    assert sum(spans.values()) == 4 * len(W) and E == F(11, 20)

    # Matching lower bound specifically for this partition, with arbitrary
    # admissible values on all unmarked cells.
    coefficients = Counter()
    mass = 0
    for a, b, c, d, weight in data["dual"]:
        assert all(type(x) is int for x in (a, b, c, d, weight)) and weight > 0
        k = a - 2 * b - c + 2 * d
        row = [(label(a + k, b + k), 1), (label(c - k, d - k), 1),
               (label(a, b), -1), (label(c, d), -1)]
        assert F(sum(values[i] * j for i, j in row), H) == E
        mass += weight
        for i, j in row:
            coefficients[i] += j * weight
    nonzero = {k: v for k, v in sorted(coefficients.items()) if v}
    assert nonzero.keys() == forced | {label(1, 1)}
    assert nonzero[label(1, 1)] > 0 and 2 * values[label(1, 1)] == H
    assert F(sum(values[k] * v for k, v in nonzero.items()), H * mass) == E
    return {"cuts": len(S), "events_per_nonzero_row": len(T),
            "critical_ratios": len(W), "nontrivial_signed_pairs": sum(spans.values()),
            "column_samples": sample_count, "span_numerators": dict(sorted(spans.items())),
            "denominator": H, "partition_optimum": str(E),
            "positive_dual_mass": mass, "dual_class_coefficients": nonzero}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
