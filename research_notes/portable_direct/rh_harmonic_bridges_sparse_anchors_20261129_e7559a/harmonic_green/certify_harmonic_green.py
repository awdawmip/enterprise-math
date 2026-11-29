#!/usr/bin/env python3
"""Exact rational author checks for harmonic coarse Green transfer.

This checks new identities and finite boundary cases, not the preceding round's
suite. Analytic statements and their scope are in HARMONIC_COARSE_GREEN.md.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def green(a, b, n, m):
    return (min(n, m) - a) * (b - max(n, m)) / F(b - a)


def hat(a, c, b, m):
    if m <= a or m >= b:
        return F(0)
    if m <= c:
        return F(m - a) / (c - a)
    return F(b - m) / (b - c)


def cell(partition, n):
    for a, b in zip(partition, partition[1:]):
        if a <= n <= b:
            return a, b
    raise ValueError("point outside partition")


def interpolate(xs, ys, n):
    if n in ys:
        return ys[n]
    a, b = cell(xs, n)
    return ((b - n) * ys[a] + (n - a) * ys[b]) / (b - a)


def antitonic_projection(w, lengths):
    """Weighted PAVA; only increasing adjacent block means are merged."""
    blocks = []
    for i, (value, length) in enumerate(zip(w, lengths)):
        blocks.append([i, i + 1, F(length), F(length) * value])
        while len(blocks) > 1:
            left, right = blocks[-2:]
            if left[3] / left[2] >= right[3] / right[2]:
                break
            blocks[-2:] = [[left[0], right[1], left[2] + right[2],
                           left[3] + right[3]]]
    result = [F(0)] * len(w)
    for start, end, weight, total in blocks:
        result[start:end] = [total / weight] * (end - start)
    assert all(a >= b for a, b in zip(result, result[1:]))
    # Exact KKT conditions certify that this feasible vector is the minimizer.
    prefix = F(0)
    for i, (value, fitted, length) in enumerate(zip(w, result, lengths)):
        prefix += length * (value - fitted)
        assert prefix <= 0
        if i + 1 < len(w):
            assert prefix * (result[i] - result[i + 1]) == 0
    assert prefix == 0
    return result


def squared_root_sum_bound(value, first, second):
    """Equivalent to sqrt(value) <= sqrt(first)+sqrt(second)."""
    assert min(value, first, second) >= 0
    gap = value - first - second
    return gap <= 0 or gap * gap <= 4 * first * second


def positive(value):
    return max(value, F(0))


def energy(vals, a, b, positive_part=False):
    return sum((F(positive(vals[n]) if positive_part else vals[n]) / n) ** 2
               for n in range(a, b + 1))


def rational_string(value):
    value = F(value)
    return f"{value.numerator}/{value.denominator}"


def source_variants(partition):
    a, b = partition[0], partition[-1]
    interior = range(a + 1, b)
    result = {
        "unit": {m: F(1) for m in interior},
        "zero": {m: F(0) for m in interior},
        "negative": {m: F(-3, 2) for m in interior},
        "oscillating": {m: F((m * m + 5 * m) % 13 - 6, 7) for m in interior},
        "negative_spike": {m: F(-100003 if m == (a + b) // 2 else 1)
                           for m in interior},
    }
    hidden = {m: F(1) for m in interior}
    knots = set(partition[1:-1])
    for j, x in enumerate(partition[1:-1], 1):
        hidden[x] = -x * sum(hat(partition[j - 1], x, partition[j + 1], m) / m
                            for m in interior if m not in knots)
    result["invisible_bubbles"] = hidden
    return result


def main_certificate(inputs):
    counts = Counter()
    records = []
    for p in inputs["partitions"]:
        a, b = p[0], p[-1]
        h = b - a
        lengths = [v - u for u, v in zip(p, p[1:])]
        maximum_length = max(lengths)
        m_count = len(lengths)
        harmonic = {0: F(0)}
        for n in range(1, b + 1):
            harmonic[n] = harmonic[n - 1] + F(1, n)
        remainder = {}
        for n in range(a, b + 1):
            ca, cb = cell(p, n)
            remainder[n] = sum(green(ca, cb, n, m) / m
                               for m in range(ca + 1, cb))
            closed = ((cb - n) * ca * harmonic[ca]
                      + (n - ca) * cb * harmonic[cb]) / (cb - ca) - n * harmonic[n]
            assert closed == remainder[n]
            assert 0 <= remainder[n] <= F((n - ca) * (cb - n), 2 * ca)
            assert remainder[n] <= F(maximum_length ** 2, 8 * a)
            counts["harmonic_closed_forms"] += 1

        # Probe genuinely continuous rational locations, including knot sides.
        probes = sorted({F(a), F(b), *map(F, p),
                         *(F(3 * u + v, 4) for u, v in zip(p, p[1:])),
                         *(F(u + v, 2) for u, v in zip(p, p[1:])),
                         *(F(u + 3 * v, 4) for u, v in zip(p, p[1:]))})
        for n in probes:
            ca, cb = cell(p, n)
            for t in probes:
                kernel = green(a, b, n, t) / t
                minorant = sum(green(a, b, n, p[j]) / t
                                * hat(p[j - 1], p[j], p[j + 1], t)
                                for j in range(1, m_count))
                expected = green(ca, cb, n, t) / t if ca <= t <= cb else F(0)
                assert kernel - minorant == expected
                assert 0 <= minorant <= kernel
                counts["continuous_rational_kernel_probes"] += 1
                for j in range(1, m_count):
                    left, peak, right = p[j - 1:j + 2]
                    if left < t <= peak:
                        psi = (F(1, left) - 1 / t) / (F(1, left) - F(1, peak))
                    elif peak < t < right:
                        psi = (1 / t - F(1, right)) / (F(1, peak) - F(1, right))
                    else:
                        psi = F(0)
                    assert psi == peak * hat(left, peak, right, t) / t
                    counts["harmonic_hat_identifications"] += 1

        remainder_energy = energy(remainder, a, b)
        refined_budget = sum(F(r * (r ** 4 - 1), 120 * x ** 4)
                             for x, r in zip(p, lengths))
        assert remainder_energy <= refined_budget
        uniform = len(set(lengths)) == 1
        if uniform:
            r = lengths[0]
            low = F(h * (r ** 4 - 1), 120 * b ** 4)
            assert remainder_energy >= low
            counts["invisible_lower_energy_bounds"] += 1
            if b == 2 * a:
                leading = F(7 * (r ** 4 - 1), 2880 * a ** 3)
                factor = (1 + F(r, a)) ** 4
                assert leading / factor <= remainder_energy <= leading * factor
                counts["sharp_constant_sandwiches"] += 1

        grids = [list(range(a, b + 1)), p, [a, b],
                 sorted({a, b, *range(a + 1, b, 3)}),
                 sorted({*p, *range(a + 1, b, 2)}),
                 sorted({a, b, (a + b) // 2})]
        grids = [list(xs) for xs in dict.fromkeys(tuple(xs) for xs in grids)]
        for label, source in source_variants(p).items():
            assert all(v <= 1 for v in source.values())
            cumulative = {a: F(0)}
            for k in range(a + 1, b):
                cumulative[k] = cumulative[k - 1] + source[k] / k
            means = [F(a, r) * sum(cumulative[k] for k in range(x, x + r))
                     for x, r in zip(p, lengths)]
            projection = antitonic_projection(means, lengths)
            dist = sum(r * (w - v) ** 2 for r, w, v in zip(lengths, means, projection))
            potential = {n: sum(green(a, b, n, m) * source[m] / m
                                for m in range(a + 1, b))
                         for n in range(a, b + 1)}
            mean_of_means = sum(r * w for r, w in zip(lengths, means)) / h
            reconstructed = F(0)
            for j, (x, r) in enumerate(zip(p, lengths)):
                assert reconstructed == potential[x]
                reconstructed += r * (mean_of_means - means[j]) / a
                assert reconstructed == potential[p[j + 1]]
                counts["linear_time_coarse_reconstructions"] += 1
            assert reconstructed == 0
            for j in range(1, m_count):
                moment = sum(hat(p[j - 1], p[j], p[j + 1], m) * source[m] / m
                             for m in range(a + 1, b))
                assert moment == (means[j] - means[j - 1]) / a
                counts["weighted_mean_hat_identities"] += 1
            for n in range(a, b + 1):
                coarse = sum(green(a, b, n, p[j]) * (means[j] - means[j - 1]) / a
                             for j in range(1, m_count))
                coarse_interpolant = interpolate(p, {x: potential[x] for x in p}, F(n))
                assert coarse == coarse_interpolant
                ca, cb = cell(p, n)
                bubble = sum(green(ca, cb, n, m) * source[m] / m
                             for m in range(ca + 1, cb))
                assert potential[n] - coarse == bubble
                assert bubble <= remainder[n]
                gradient = sum((green(a, b, n, y) - green(a, b, n, x)) ** 2 / r
                               for x, y, r in zip(p, p[1:], lengths))
                assert gradient <= green(a, b, n, n)
                assert positive(coarse) ** 2 <= dist * green(a, b, n, n) / a ** 2
                counts["original_coarse_reconstructions"] += 1
                counts["local_bubble_identities"] += 1
                counts["weighted_cone_point_bounds"] += 1
            if label == "invisible_bubbles":
                assert len(set(means)) == 1
                assert dist == 0
                assert potential == remainder
                counts["exact_invisible_sources"] += 1

            for grid in grids:
                values = {n: interpolate(grid, {x: potential[x] for x in grid}, F(n))
                          for n in range(a, b + 1)}
                residual = {n: interpolate(grid, {x: remainder[x] for x in grid}, F(n))
                            for n in range(a, b + 1)}
                for n in range(a, b + 1):
                    assert positive(values[n] - residual[n]) ** 2 <= (
                        dist * green(a, b, n, n) / a ** 2)
                    counts["actual_grid_point_bounds"] += 1
                first = F(h ** 2 - 1, 6 * a ** 4) * dist
                second = energy(residual, a, b)
                actual = energy(values, a, b, positive_part=True)
                assert squared_root_sum_bound(actual, first, second), (p, label, grid, actual, first, second)
                coarse_values = {x: interpolate(p, {y: potential[y] for y in p}, F(x))
                                 for x in grid}
                coarse_output = {n: interpolate(grid, coarse_values, F(n))
                                 for n in range(a, b + 1)}
                coarse_energy = energy(coarse_output, a, b, positive_part=True)
                assert squared_root_sum_bound(actual, coarse_energy, second)
                counts["direct_coarse_energy_bounds"] += 1
                assert second <= F(maximum_length ** 4 * (h - 1), 64 * a ** 4)
                if set(p).issubset(grid):
                    assert all(residual[n] <= remainder[n] for n in range(a, b + 1))
                    assert second <= remainder_energy
                    counts["refined_grid_residual_bounds"] += 1
                if grid == p:
                    assert second == 0
                    counts["zero_coarse_grid_residuals"] += 1
                counts["actual_grid_energy_bounds"] += 1
            counts["source_instances"] += 1
        records.append({"partition": p,
                        "geometry_residual_squared_energy": rational_string(remainder_energy),
                        "refined_residual_squared_budget": rational_string(refined_budget)})
        counts["geometries"] += 1

    return {"schema": "EM_HARMONIC_GREEN_AUTHOR_CERTIFICATE_V1",
            "date": "2026-11-29", "arithmetic": "exact fractions.Fraction",
            "scope": "New harmonic coarse Green identities, input means and output phase payments; author checks only",
            "counts": dict(sorted(counts.items())), "geometries": records,
            "inputs_sha256": hashlib.sha256((ROOT / "harmonic_green_inputs.json").read_bytes()).hexdigest(),
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    options = parser.parse_args()
    inputs = json.loads((ROOT / "harmonic_green_inputs.json").read_text())
    result = main_certificate(inputs)
    text = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    target = ROOT / "harmonic_green_certificate.json"
    if options.check:
        assert target.read_text() == text, "certificate differs"
        print("Harmonic Green certificate reproduced exactly.")
    else:
        target.write_text(text)
        print("Harmonic Green certificate written.")
    print(json.dumps(result["counts"], sort_keys=True))


if __name__ == "__main__":
    run()
