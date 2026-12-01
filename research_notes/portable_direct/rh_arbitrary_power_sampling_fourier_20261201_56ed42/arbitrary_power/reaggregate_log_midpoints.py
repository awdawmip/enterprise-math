#!/usr/bin/env python3
"""Reweight existing R11 G intervals at integer-selected log midpoints.

Only integer powers and Fraction arithmetic are used. The original generator,
prime sieve, logarithm routines and G evaluator are never imported or run.
With --source-certificate, verify the pinned original and create/check the
small input excerpt. Without it, replay from that saved excerpt alone.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json

ROOT = Path(__file__).resolve().parent
SOURCE = {
    "repository": "awdawmip/enterprise-math",
    "commit": "26e4da82e916de0191dc55181ff70de1b92e7fdf",
    "path": "research_notes/portable_direct/rh_single_kernel_bias_convex_fiber_20261130_e7559a/prime_trapezoid/prime_trapezoid_certificate.json",
    "git_blob_sha1": "16308188384b6d45fa6bdd2428104514d743a762",
    "sha256": "9bed9ef6da3cbd533bfca52b1141735a7cbcb4814b37a84245131e86d681de00",
}
PARAMETERS = {
    "epsilon": "1/16",
    "m": "2^ceil(k/16)",
    "ideal_center": "X*2^((2*j+1)/(2*m))",
    "rounding_grid_step": "2^floor(k/2)",
    "rounding": "nearest old grid point; exact midpoint ties choose the lower point",
    "positive_weight": "1/m",
    "budget": "(1/m)*sum_j G(n_j)_sign^2/n_j",
}


def outward(q, places=80, upper=False):
    n = q.numerator * 10**places
    return -((-n)//q.denominator) if upper else n//q.denominator


def decimal(z, places):
    sign = "-" if z < 0 else ""
    z = abs(z)
    return sign + str(z//10**places) + "." + str(z % 10**places).zfill(places)


def interval(lo, hi):
    return {
        "exact_fraction_bounds": [str(lo), str(hi)],
        "integer_bounds": [str(outward(lo)), str(outward(hi, upper=True))],
        "denominator_power_of_10": 80,
        "lower": decimal(outward(lo, 35), 35),
        "upper": decimal(outward(hi, 35, True), 35),
    }


def choose_node(X, h, m, j):
    """Binary search the exact arithmetic midpoints of the old linear grid."""
    power = 2*m
    target = (2*X)**power * 2**(2*j+1)
    low, high = 0, X//h
    while low < high:
        mid = (low+high)//2
        boundary = 2*(X+mid*h)+h
        if target <= boundary**power:
            high = mid
        else:
            low = mid+1
    n = X+low*h
    lower = (2*n-h)**power if n > X else None
    upper = (2*n+h)**power if n < 2*X else None
    assert lower is None or lower < target
    assert upper is None or target <= upper
    witness = {
        "power": power,
        "target_integer": str(target),
        "lower_boundary_power": None if lower is None else str(lower),
        "upper_boundary_power": None if upper is None else str(upper),
        "upper_boundary_tie": upper == target,
    }
    return n, witness


def extract_input(original):
    windows = []
    for row in original["rows"]:
        k, X, h = row["k"], row["X"], row["r"]
        assert X == 2**k and h == 2**(k//2)
        old_nodes = {item["n"]: item["G"] for item in row["nodes"]}
        assert sorted(old_nodes) == list(range(X, 2*X+1, h))
        m = 2**((k+15)//16)
        observations = []
        for j in range(m):
            n, witness = choose_node(X, h, m, j)
            observations.append({
                "j": j, "n": n, "G": old_nodes[n],
                "selection_witness": witness,
            })
        windows.append({
            "k": k, "X": X, "m": m, "old_grid_step": h,
            "old_node_count": len(old_nodes), "observations": observations,
        })
    return {
        "schema": "RH_LOG_MIDPOINT_OLD_INTERVAL_EXCERPT_V1",
        "source": SOURCE, "parameters": PARAMETERS,
        "source_membership": "each copied G record was selected from its original row.nodes",
        "windows": windows,
    }


def aggregate(excerpt):
    if excerpt["source"] != SOURCE or excerpt["parameters"] != PARAMETERS:
        raise ValueError("The excerpt does not match the fixed source and parameters.")
    rows, used = [], {}
    occurrences = 0
    for win in excerpt["windows"]:
        k, X, m, h = win["k"], win["X"], win["m"], win["old_grid_step"]
        assert X == 2**k and m == 2**((k+15)//16) and h == 2**(k//2)
        assert len(win["observations"]) == m
        low_p = high_p = low_n = high_n = Q(0)
        selected, multiplicities, signs = [], {}, []
        for j, item in enumerate(win["observations"]):
            n, witness = choose_node(X, h, m, j)
            assert item["j"] == j and item["n"] == n
            assert item["selection_witness"] == witness
            g = item["G"]
            den = 10**g["denominator_power_of_10"]
            lo, hi = (Q(int(v), den) for v in g["integer_bounds"])
            assert lo <= hi
            low_p += max(lo, Q(0))**2 / (m*n)
            high_p += max(hi, Q(0))**2 / (m*n)
            low_n += max(-hi, Q(0))**2 / (m*n)
            high_n += max(-lo, Q(0))**2 / (m*n)
            if n in used:
                assert used[n] == g
            used[n] = g
            selected.append(n)
            multiplicities[n] = multiplicities.get(n, 0)+1
            signs.append("strictly_positive" if lo > 0 else
                         "strictly_negative" if hi < 0 else "contains_zero")
        occurrences += m
        rows.append({
            "k": k, "X": X, "m": m, "old_grid_step": h,
            "old_node_count": win["old_node_count"],
            "selected_nodes_with_multiplicity": selected,
            "multiplicities": [{"n": n, "count": count}
                               for n, count in sorted(multiplicities.items())],
            "weight_per_occurrence": str(Q(1, m)),
            "interval_signs": signs,
            "positive_square_budget": interval(low_p, high_p),
            "negative_square_budget": interval(low_n, high_n),
        })
    return {
        "schema": "RH_ARBITRARY_POWER_LOG_MIDPOINT_REAGGREGATION_V1",
        "status": "PASS",
        "source": SOURCE,
        "arithmetic": "integer-power node comparisons; exact Fraction interval endpoints",
        "parameters": PARAMETERS,
        "counts": {
            "windows": len(rows), "node_occurrences": occurrences,
            "distinct_centers": len(used),
            "strictly_positive_distinct_centers": sum(
                int(g["integer_bounds"][0]) > 0 for g in used.values()),
            "maximum_window_node_occurrences": rows[-1]["m"],
            "maximum_window_distinct_centers": len(rows[-1]["multiplicities"]),
            "new_sieves": 0, "new_logarithms": 0, "new_G_evaluations": 0,
            "old_generator_runs": 0, "floating_point_node_decisions": 0,
        },
        "rows": rows,
        "scope": (
            "Finite reaggregation of the retained twelve R11 windows. "
            "Here every m equals 2 because k<=12; m grows beyond this range. "
            "This certificate is not an unbounded sign or arithmetic estimate."
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-certificate", type=Path)
    parser.add_argument("--input", type=Path, default=ROOT/"fixed_input_excerpt.json")
    parser.add_argument("--output", type=Path, default=ROOT/"certificate.json")
    args = parser.parse_args()
    if args.source_certificate is not None:
        raw = args.source_certificate.read_bytes()
        if hashlib.sha256(raw).hexdigest() != SOURCE["sha256"]:
            raise ValueError("Original R11 certificate bytes do not match the pinned SHA256.")
        extracted = extract_input(json.loads(raw))
        if args.input.exists():
            if json.loads(args.input.read_text()) != extracted:
                raise ValueError("Saved excerpt differs from the selected original intervals.")
        else:
            args.input.parent.mkdir(parents=True, exist_ok=True)
            args.input.write_text(json.dumps(extracted, ensure_ascii=False, indent=2)+"\n")
    excerpt = json.loads(args.input.read_text())
    result = aggregate(excerpt)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(result["counts"], indent=2))
    for row in result["rows"]:
        b = row["positive_square_budget"]
        print(row["X"], row["selected_nodes_with_multiplicity"], b["lower"], b["upper"])


if __name__ == "__main__":
    main()
