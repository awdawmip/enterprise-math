#!/usr/bin/env python3
"""New exact author checks for sparse anchors and full-energy query costs."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def positive(v):
    return max(F(0), v)


def energy(values, left):
    return sum((positive(v) ** 2 / (left + j) ** 2 for j, v in enumerate(values)), F(0))


def root_upper(square, first, second):
    """Check sqrt(square) <= sqrt(first)+sqrt(second) exactly."""
    diff = square - first - second
    return diff <= 0 or diff * diff <= 4 * first * second


def interp(values, left, grid):
    out = []
    cell = 0
    for n in range(grid[0], grid[-1] + 1):
        while cell + 1 < len(grid) - 1 and n > grid[cell + 1]:
            cell += 1
        a, b = grid[cell], grid[cell + 1]
        out.append(F(b - n, b - a) * values[a - left] + F(n - a, b - a) * values[b - left])
    return out


def geometry(grid):
    left, right = grid[0], grid[-1]
    weights = [F(0) for _ in grid]
    envelope = [F(0) for _ in range(left, right + 1)]
    for i, (a, b) in enumerate(zip(grid, grid[1:])):
        for n in range(a, b):
            weights[i] += F(b - n, (b - a) * n * n)
            weights[i + 1] += F(n - a, (b - a) * n * n)
        for n in range(a + 1, b):
            envelope[n - left] = F((n - a) * (b - n), 2 * a)
    weights[-1] += F(1, right * right)
    rho2 = sum((v * v / (left + j) ** 2 for j, v in enumerate(envelope)), F(0))
    bound = sum((F((b - a) ** 5 - (b - a), 120 * a ** 4) for a, b in zip(grid, grid[1:])), F(0))
    assert sum(weights) == sum((F(1, n * n) for n in range(left, right + 1)), F(0))
    assert sum((n * w for n, w in zip(grid, weights)), F(0)) == sum((F(1, n) for n in range(left, right + 1)), F(0))
    assert rho2 <= bound
    return weights, envelope, rho2, bound


def fixed_grids():
    grids = set()
    for left in (2, 4, 8, 16, 32, 64):
        for gaps in (1, 2, 3, 4, 5, 7, 8, left // 2, left):
            if 1 <= gaps <= left:
                grids.add(tuple(left + i * left // gaps for i in range(gaps + 1)))
        grids.add(tuple(sorted({left, left + 1, left + left // 3, 2 * left - 1, 2 * left})))
    return [list(g) for g in sorted(grids)]


def sequence(left, mode, offset, slope):
    vals = [F(offset), F(offset) + F(slope)]
    for n in range(left + 1, 2 * left):
        if mode == 0:
            curvature = F(1, n)
        elif mode == 1:
            curvature = F(-11, 16 * n)
        elif mode == 2:
            curvature = F(11 * (n % 3 - 1), 16 * n)
        else:
            curvature = F(-9 if n % 4 == 0 else 1, n)
        vals.append(2 * vals[-1] - vals[-2] - curvature)
    return vals


def bump_values(grid):
    left, right = grid[0], grid[-1]
    a = F(1, 16)
    vals = {n: F(0) for n in range(left - 1, right + 2)}
    for lo, hi in zip(grid, grid[1:]):
        h = hi - lo
        for t in range(1, h):
            vals[lo + t] = a * F(t * t * (h - t) ** 2, left * h * h)
    return vals


def check(previous, output):
    previous_bytes = previous.read_bytes()
    saved = json.loads(previous_bytes)
    gamma = saved["constants"]["gamma"]
    log2 = saved["constants"]["log2"]
    gamma_lower = F(int(gamma["integer_bounds"][0]), 10 ** gamma["denominator_power_of_10"])
    log2_lower = F(int(log2["integer_bounds"][0]), 10 ** log2["denominator_power_of_10"])
    assert gamma_lower > F(1, 2)
    assert 5 * log2_lower > 3

    identity_terms = 0
    for h in range(1, 257):
        parabola = sum((t * t * (h - t) ** 2 for t in range(1, h)), 0)
        assert 30 * parabola == h ** 5 - h
        assert F(parabola, h ** 4) == (F(h) - F(1, h ** 3)) / 30
        assert F(h ** 3) - F(1, h) >= (h - 1) ** 3
        identity_terms += h - 1

    grids = fixed_grids()
    cases = points = two_sided = two_points = 0
    rows = []
    for grid in grids:
        left, right = grid[0], grid[-1]
        mu, env, rho2, bound = geometry(grid)
        for mode in range(4):
            for offset, slope in ((0, 0), (3, -1), (-5, 2)):
                vals = sequence(left, mode, offset, slope)
                linear = interp(vals, left, grid)
                target = energy(vals, left)
                approx = energy(linear, left)
                mass = sum((w * positive(vals[n - left]) ** 2 for n, w in zip(grid, mu)), F(0))
                assert approx <= mass
                for n, (v, p, e) in enumerate(zip(vals, linear, env), left):
                    assert v - p <= e
                residual = energy([v - p for v, p in zip(vals, linear)], left)
                assert residual <= rho2
                assert root_upper(target, mass, rho2)
                cases += 1
                points += right - left + 1
                if mode in (1, 2):
                    c = F(11, 16)
                    err2 = sum(((v - p) ** 2 / n ** 2 for n, v, p in zip(range(left, right + 1), vals, linear)), F(0))
                    assert err2 <= c * c * rho2
                    assert root_upper(target, approx, c * c * rho2)
                    assert root_upper(approx, target, c * c * rho2)
                    difference = abs(target - approx) - c * c * rho2
                    assert difference <= 0 or difference ** 2 <= 4 * approx * c * c * rho2
                    two_sided += 1
                    two_points += right - left + 1
        rows.append({"X": left, "anchors": grid, "rho_square": str(rho2), "polynomial_upper": str(bound)})

    hidden_rows = []
    bump_points = source_points = 0
    hidden_grids = []
    for left in (32, 64, 128, 256):
        for gaps in (1, 2, 3, 4, 7, 8, 16, left // 2, left):
            hidden_grids.append([left + i * left // gaps for i in range(gaps + 1)])
        hidden_grids.append(sorted({left, left + 1, left + 3, left + left // 3, left + left // 2, 2 * left - 1, 2 * left}))
    for grid in hidden_grids:
        left, right = grid[0], grid[-1]
        gaps = len(grid) - 1
        vals = bump_values(grid)
        for n in grid:
            assert vals[n] == 0
        corrections = {n: n * (vals[n + 1] - 2 * vals[n] + vals[n - 1]) for n in range(left, right + 1)}
        assert all(F(-1, 8) <= delta <= F(1, 4) for delta in corrections.values())
        assert all(F(9, 8) <= F(5, 4) + delta <= F(3, 2) for delta in corrections.values())
        assert sum(corrections.values(), F(0)) == 0
        assert sum((v / n for n, v in corrections.items()), F(0)) == 0
        # Exact original-road response to the source modification.
        for n in range(left - 1, right + 2):
            recovered = sum(((F(n, m) - 1) * delta for m, delta in corrections.items() if m <= n), F(0))
            assert recovered == vals[n]
        mass = sum(vals.values(), F(0))
        cubic = sum((F((b - a) ** 3) - F(1, b - a) for a, b in zip(grid, grid[1:])), F(0))
        assert mass == cubic / (480 * left)
        jensen = F((left - gaps) ** 3, gaps * gaps)
        assert cubic >= jensen
        # Normalized by log(X), using only the analytic lower Q0(n)>=n log(X)/8.
        normalized_cross = sum((v / (4 * n) for n, v in vals.items()), F(0))
        lower = F((left - gaps) ** 3, 3840 * left * left * gaps * gaps)
        assert normalized_cross >= mass / (8 * left) >= lower
        if gaps <= left // 2:
            assert lower >= F(left, 30720 * gaps * gaps)
        hidden_rows.append({"X": left, "anchors": grid, "source_range": [str(F(5, 4) + min(corrections.values())), str(F(5, 4) + max(corrections.values()))], "bump_mass": str(mass), "normalized_cross_lower": str(normalized_cross), "universal_difference_lower_over_log_X": str(lower)})
        source_points += len(corrections)
        bump_points += right - left + 3

    certificate = {
        "status": "PASS",
        "author_scope": "Author proof and focused exact finite checks; not independent Review or formal Result.",
        "arithmetic": "Integer and Fraction comparisons only. Saved gamma/log2 intervals read without replay.",
        "dependency": {"file": previous.name, "sha256": hashlib.sha256(previous_bytes).hexdigest()},
        "source_class": {"D1": "0", "bounds_for_n_ge_2": ["1/2", "27/16"], "baseline": "5/4", "bump_a": "1/16", "perturbed_bounds": ["9/8", "3/2"]},
        "polynomial_checks": {"h_range": [1, 256], "exact_summands": identity_terms, "identities": ["sum t^2(h-t)^2=(h^5-h)/30", "sum f(t/h)=(h-h^-3)/30", "h^3-h^-1 >= (h-1)^3"]},
        "sparse_checks": {"geometries": len(grids), "source_sequences": cases, "closed_integer_points": points, "two_sided_sequences": two_sided, "two_sided_closed_points": two_points, "rows": rows},
        "hidden_bump_checks": {"geometries": len(hidden_grids), "source_nodes": source_points, "complete_road_response_points": bump_points, "rows": hidden_rows},
        "results": {
            "sparse_positive_criterion": "RH iff fixed quarter-power-grid true positive anchor mass is subpolynomial on every sufficiently large dyadic block.",
            "full_energy_oracle_complexity": "Theta_epsilon(sqrt(X log X)) for deterministic integer-road-point queries over the stated bounded positive source class.",
            "lower_energy_difference": "log(X)*(X-M)^3/(3840*X^2*M^2)",
            "lower_when_M_le_X_over_2": "X*log(X)/(30720*M^2)",
            "uniform_estimator_error_upper": "2*c*L_X*sqrt(X*(X+1))/(sqrt(120)*M^2)+c^2*X/(120*M^4), c=11/16"
        },
        "calculation_cost": {"new_prime_sieve": False, "new_actual_prime_road_values": 0, "new_logarithm_series": 0, "new_exponential_calls": 0, "new_zeta_or_zero_calls": 0, "previous_main_executions": 0},
        "limits": ["Infinite statements are supported by the analytic proof, not extrapolated from these finite checks.", "Oracle lower bounds concern the stated general integer-source class and point observation model, not actual Lambda with extra arithmetic information.", "Normalized cross checks use the proved baseline lower bound; they are not reported as new actual-prime energy computations."]
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "geometries": len(grids), "sequences": cases, "closed_points": points, "hidden_geometries": len(hidden_grids), "hidden_source_nodes": source_points, "output": str(output)}, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", type=Path, default=Path("research_round9/bounded_source_anchors/bounded_source_anchors_certificate.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("sparse_anchor_certificate.json"))
    args = parser.parse_args()
    check(args.previous, args.output)
