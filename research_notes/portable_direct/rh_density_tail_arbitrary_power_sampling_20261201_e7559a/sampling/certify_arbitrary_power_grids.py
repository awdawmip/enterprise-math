#!/usr/bin/env python3
"""Reweight already certified original-G nodes on sparser fixed-power grids.

No prime sieve, new logarithm evaluation or G query is performed. Every real
arithmetic enclosure uses integers with a common decimal denominator.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


PRECISION = 80
SCALE = 10**PRECISION
SOURCE_LABEL = "previous/riemann_finite_height_sign_exception_counts_20261130/continuous_sign/quarter_power_grid_certificate.json"


def ceildiv(a: int, b: int) -> int:
    return -(-a // b)


def decimal_endpoint(numerator: int, upper: bool, digits: int = 35) -> str:
    step = 10 ** (PRECISION - digits)
    rounded = ceildiv(numerator, step) if upper else numerator // step
    sign = "-" if rounded < 0 else ""
    rounded = abs(rounded)
    q, r = divmod(rounded, 10**digits)
    return f"{sign}{q}.{r:0{digits}d}"


def interval(low: int, high: int) -> dict:
    assert low <= high
    return {
        "lower": decimal_endpoint(low, False),
        "upper": decimal_endpoint(high, True),
        "integer_bounds": [str(low), str(high)],
        "denominator_power_of_10": PRECISION,
    }


def weighted_square(mu: tuple[int, int], value: tuple[int, int]) -> tuple[int, int]:
    # All reused G enclosures in this finite prefix are strictly positive.
    lo, hi = value
    assert lo > 0
    denominator = SCALE * SCALE
    return mu[0] * lo * lo // denominator, ceildiv(mu[1] * hi * hi, denominator)


def grid_row(k: int, alpha_denominator: int, values: dict[int, tuple[int, int]]) -> dict:
    X = 2**k
    M = 2 ** ceildiv(k, alpha_denominator)
    r = X // M
    assert r * M == X
    centers = [X + i * r for i in range(M + 1)]
    weights = [[0, 0] for _ in centers]
    partition_checks = first_moment_checks = 0
    for n in range(X, 2 * X + 1):
        if n == 2 * X:
            contributions = [(M, r)]
        else:
            i, t = divmod(n - X, r)
            contributions = [(i, r - t), (i + 1, t)]
        assert sum(numerator for _, numerator in contributions) == r
        assert sum(centers[i] * numerator for i, numerator in contributions) == n * r
        partition_checks += 1
        first_moment_checks += 1
        for i, numerator in contributions:
            denominator = r * n * n
            weights[i][0] += SCALE * numerator // denominator
            weights[i][1] += ceildiv(SCALE * numerator, denominator)
    low = high = 0
    nodes = []
    for n, mu in zip(centers, weights):
        g = values[n]
        # The analytic upper bound mu <= 2/(M X) has ample slack here.
        assert mu[1] * M * X <= 2 * SCALE
        e_low, e_high = weighted_square(tuple(mu), g)
        low += e_low
        high += e_high
        nodes.append({"n": n, "G": interval(*g), "mu": interval(*mu)})
    return {
        "k": k,
        "X": X,
        "r": r,
        "M": M,
        "node_count": M + 1,
        "partition_checks": partition_checks,
        "first_moment_checks": first_moment_checks,
        "positive_node_energy": interval(low, high),
        "negative_node_energy": interval(0, 0),
        "negative_node_count": 0,
        "nodes": nodes,
    }


def build_certificate(source: Path) -> dict:
    raw = source.read_bytes()
    old = json.loads(raw)
    assert old["status"] == "PASS"
    values = {}
    for row in old["rows"]:
        for node in row["nodes"]:
            g = node["G"]
            assert g["denominator_power_of_10"] == PRECISION
            bounds = tuple(map(int, g["integer_bounds"]))
            if node["n"] in values:
                assert values[node["n"]] == bounds
            values[node["n"]] = bounds
    grids = []
    for denominator in (8, 16):
        rows = [grid_row(k, denominator, values) for k in range(1, 13)]
        distinct = {n["n"] for row in rows for n in row["nodes"]}
        grids.append({
            "alpha": f"1/{denominator}",
            "window_count": len(rows),
            "node_appearances": sum(row["node_count"] for row in rows),
            "distinct_reused_G_centers": len(distinct),
            "negative_node_appearances": 0,
            "rows": rows,
        })
    return {
        "schema": "EM_ORIGINAL_KERNEL_ARBITRARY_POWER_GRID_V1",
        "date": "2026-12-01",
        "status": "PASS",
        "source": {
            "path": SOURCE_LABEL,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "schema": old["schema"],
        },
        "arithmetic": "Exact integer hat geometry and 80-digit outward integer interval arithmetic",
        "grids": grids,
        "cost": {
            "new_G_evaluations": 0,
            "new_prime_sieves": 0,
            "new_logarithm_evaluations": 0,
            "old_certificate_main_executions": 0,
            "hat_weights": "Closed integer outputs are explicitly summed; this cost is not counted as a G query",
        },
        "proof": "ORIGINAL_KERNEL_ARBITRARY_POWER_SAMPLING.md",
        "scope": "Finite reuse confirms the new grid and budgets. Unbounded alpha>0 theorems follow from the written spectral-modulus proof and the inherited exact energy exponent.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("arbitrary_power_grid_certificate.json"))
    args = parser.parse_args()
    result = build_certificate(args.source)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        "status": result["status"],
        "output": str(args.output),
        "source_sha256": result["source"]["sha256"],
        "grids": [{k: g[k] for k in ("alpha", "window_count", "node_appearances", "distinct_reused_G_centers")} for g in result["grids"]],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
