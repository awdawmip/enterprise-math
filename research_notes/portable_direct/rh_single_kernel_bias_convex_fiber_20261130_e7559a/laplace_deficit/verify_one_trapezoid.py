#!/usr/bin/env python3
"""Exact new-kernel checks; no prime sieve, logarithm, or prior replay."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path


def omega(x: F, m: int) -> F:
    if m <= x or m >= 4 * x:
        return F(0)
    if m <= 2 * x:
        return 2 - 2 * x / m
    return 4 * x / m - 1


def pulse_mean(x: F, m: int) -> F:
    left = max(x, F(m))
    if left >= 2 * x:
        return F(0)
    return 2 * x / left - 1


def prefix(source: list[F]) -> list[F]:
    values = [F(0)]
    for value in source[1:]:
        values.append(values[-1] + value)
    return values


def mean_by_unit_cells(x: F, values: list[F]) -> F:
    total = F(0)
    first = x.numerator // x.denominator
    last = (2 * x).numerator // (2 * x).denominator
    for n in range(first, last + 1):
        left, right = max(x, F(n)), min(2 * x, F(n + 1))
        if left < right:
            total += 2 * x * values[n] * (1 / left - 1 / right)
    return total


def kernel_sum(x: F, source: list[F]) -> F:
    return sum((omega(x, m) * source[m] for m in range(1, len(source))), F(0))


def sources(n: int) -> list[list[F]]:
    return [
        [F(0)] + [F(1)] * n,
        [F(0)] + [F(0)] * n,
        [F(0)] + [F(1) if m % 5 else F(-7) for m in range(1, n + 1)],
        [F(0)] + [F((7 * m) % 13 - 8, 3) for m in range(1, n + 1)],
    ]


def power_integral(left: F, right: F, exponent: int) -> F:
    assert exponent != -1
    k = exponent + 1
    return (right**k - left**k) / k


def integer_mellin(m: int, s: int) -> F:
    assert s not in (0, 1)
    a, b, c = F(m, 4), F(m, 2), F(m)
    return (
        F(4, m) * power_integral(a, b, -s)
        - power_integral(a, b, -s - 1)
        + 2 * power_integral(b, c, -s - 1)
        - F(2, m) * power_integral(b, c, -s)
    )


def positive_square(x: F) -> F:
    return max(F(0), x) ** 2


def root_triangle_squared(total: F, first: F, remainder: F) -> bool:
    gap = total - first - remainder
    return gap <= 0 or gap * gap <= 4 * first * remainder


def certificate() -> dict:
    counts = dict(
        rational_geometries=0,
        single_source_pulses=0,
        full_sources=0,
        integer_backgrounds=0,
        mellin_integer_moments=0,
        sparse_source_windows=0,
        quarter_slope_segments=0,
        hat_mass_moments=0,
        lipschitz_integer_payments=0,
        sparse_energy_transfers=0,
    )
    xs = sorted({F(j, d) for d in range(1, 9) for j in range(1, 49)})
    for x in xs:
        counts["rational_geometries"] += 1
        extent = (4 * x).numerator // (4 * x).denominator + 1
        for m in range(1, extent + 1):
            w = omega(x, m)
            assert 0 <= w <= 1
            assert pulse_mean(2 * x, m) - pulse_mean(x, m) == w
            counts["single_source_pulses"] += 1
        for source in sources(extent):
            values = prefix(source)
            observed = mean_by_unit_cells(2 * x, values) - mean_by_unit_cells(x, values)
            assert observed == kernel_sum(x, source)
            counts["full_sources"] += 1
        if x.denominator == 1:
            n = x.numerator
            harmonic = [F(0)]
            for j in range(1, 4 * n + 1):
                harmonic.append(harmonic[-1] + F(1, j))
            background = sum((omega(x, m) for m in range(1, 4 * n + 1)), F(0))
            assert background == 2 * n * (2 * harmonic[4 * n] - 3 * harmonic[2 * n] + harmonic[n])
            counts["integer_backgrounds"] += 1

    for m in range(1, 33):
        for s in list(range(-6, 0)) + list(range(2, 10)):
            multiplier = 2 * (F(2) ** s - 1) * (F(2) ** (s - 1) - 1) / (s * (s - 1))
            assert integer_mellin(m, s) == F(m) ** (-s) * multiplier
            assert multiplier != 0
            counts["mellin_integer_moments"] += 1

    samples = []
    for k in range(1, 7):
        x, r = 2**k, 2 ** (k // 2)
        nodes = list(range(x, 2 * x + 1, r))
        mu = [F(0) for _ in nodes]
        for n in range(x, 2 * x + 1):
            cell = min((n - x) // r, len(nodes) - 2)
            t = n - nodes[cell]
            mu[cell] += F(r - t, r * n * n)
            mu[cell + 1] += F(t, r * n * n)
        assert sum(mu) == sum((F(1, n * n) for n in range(x, 2 * x + 1)), F(0))
        assert sum((weight * n for weight, n in zip(mu, nodes)), F(0)) == sum((F(1, n) for n in range(x, 2 * x + 1)), F(0))
        counts["hat_mass_moments"] += 2

        for si, source in enumerate(sources(8 * x)):
            quarter_values = [kernel_sum(F(j, 4), source) for j in range(4 * x, 8 * x + 1)]
            slopes = [4 * (b - a) for a, b in zip(quarter_values, quarter_values[1:])]
            # Every knot m/4, m/2, m lies on this quarter grid.
            lip = max(map(abs, slopes), default=F(0))
            counts["quarter_slope_segments"] += len(slopes)
            counts["sparse_source_windows"] += 1
            nodal_values = [quarter_values[4 * (n - x)] for n in nodes]
            residual_energy = F(0)
            actual_energies = [F(0), F(0)]
            interpolation_energies = [F(0), F(0)]
            for n in range(x, 2 * x + 1):
                cell = min((n - x) // r, len(nodes) - 2)
                t = n - nodes[cell]
                interp = (F(r - t) * nodal_values[cell] + F(t) * nodal_values[cell + 1]) / r
                actual = quarter_values[4 * (n - x)]
                radius = 2 * lip * t * (r - t) / r
                assert abs(actual - interp) <= radius
                counts["lipschitz_integer_payments"] += 1
                residual_energy += radius**2 / n**2
                for sign_index, sign in enumerate((1, -1)):
                    actual_energies[sign_index] += positive_square(sign * actual) / n**2
                    interpolation_energies[sign_index] += positive_square(sign * interp) / n**2
            explicit_bound = F(2, 15 * x) * lip**2 * (r**2 - F(1, r**2))
            assert residual_energy <= explicit_bound
            for sign_index, sign in enumerate((1, -1)):
                anchors = sum((weight * positive_square(sign * value) for weight, value in zip(mu, nodal_values)), F(0))
                assert interpolation_energies[sign_index] <= anchors
                assert root_triangle_squared(actual_energies[sign_index], anchors, residual_energy)
                counts["sparse_energy_transfers"] += 1
            if k == 6:
                samples.append({"source_index": si, "X": x, "r": r, "exact_lipschitz_constant": str(lip), "positive_energy": str(actual_energies[0]), "residual_energy": str(residual_energy)})

    return {
        "schema": "EM_SINGLE_HARMONIC_TRAPEZOID_EXACT_CHECK_V1",
        "input": {
            "rational_x": "sorted unique j/d; 1<=j<=48, 1<=d<=8",
            "source_families": "1; 0; 1 except multiples of5 give -7; ((7m mod13)-8)/3",
            "mellin_m": [1, 32],
            "mellin_s": list(range(-6, 0)) + list(range(2, 10)),
            "sparse_k": [1, 6],
            "sparse_r": "2^floor(k/2)",
        },
        "counts": counts,
        "samples": samples,
        "arithmetic": "fractions.Fraction, exact; no floating tolerance",
        "extra_prime_sieves": 0,
        "extra_logarithm_calls": 0,
        "old_certificate_reruns": 0,
        "scope": "Finite verification of the new kernel algebra and sparse transfer; unbounded statements use the analytic proof.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = args.output or Path(__file__).with_name("one_trapezoid_certificate.json")
    content = json.dumps(certificate(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        assert path.read_text(encoding="utf-8") == content
        print("Exact certificate byte-match:", path)
    else:
        path.write_text(content, encoding="utf-8")
        print(content)


if __name__ == "__main__":
    main()
