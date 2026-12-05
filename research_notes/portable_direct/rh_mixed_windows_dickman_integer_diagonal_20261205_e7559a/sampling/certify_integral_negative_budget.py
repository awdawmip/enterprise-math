#!/usr/bin/env python3
"""New rational postprocessing of frozen positive-integral certificates."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json

from integral_negative_budget import (
    analyze, capacity_count, cell_shape, decimal_lower, envelope_runs, rat, shape_inner,
)


FROZEN = {
    "round18": ("sampling/three_box_positive_cubic_certificate.json",
                "139c1f75c5b1e742a73c56270d3aaec3d0f46c1f5a7dc536d14fe6d714848ad1"),
    "round17": ("sampling/two_box_hat_certificate.json",
                "f51a70cac880ea4144ac31a360cf910d810ea3558d4423ad7944624be8337ee4"),
}


def read_fixed(root, label):
    relative, expected = FROZEN[label]
    blob = (root/relative).read_bytes()
    assert sha256(blob).hexdigest() == expected, (label, relative)
    return json.loads(blob), {"path": "previous/"+label+"/"+relative,
                              "sha256": expected, "status": "MATCH"}


def record(name, left, right, upper, sigma=F(9), mass_upper=None):
    left, right = F(left), F(right)
    if mass_upper is None:
        mass_upper = min(F(1), sigma*(right-left)/left)
    return {"name": name, "left": left, "right": right, "upper": F(upper),
            "mass_upper": F(mass_upper)}


def direct_small_probe():
    intervals = [(F(3, 2), F(7, 2)), (F(5, 2), F(9, 2)),
                 (F(7, 4), F(13, 4))]
    weights = [F(2), F(3), F(4)]
    shapes = [cell_shape(a, b) for a, b in intervals]
    direct = [[max(F(0), min(b, F(n)+F(1, 2))-max(a, F(n)-F(1, 2)))
               for n in (2, 3, 4)] for a, b in intervals]
    expected = [[F(1), F(1), F(0)], [F(0), F(1), F(1)],
                [F(3, 4), F(3, 4), F(0)]]
    assert direct == expected
    gram = [[shape_inner(a, b) for b in shapes] for a in shapes]
    assert gram == [[sum((u*v for u, v in zip(a, b)), F(0)) for b in direct]
                    for a in direct]
    assert gram == [[F(2), F(1), F(3, 2)], [F(1), F(2), F(3, 4)],
                    [F(3, 2), F(3, 4), F(9, 8)]]
    runs = envelope_runs(shapes, weights)
    expanded = {n: value for a, b, value in runs for n in range(a, b)}
    assert expanded == {2: F(5), 3: F(8), 4: F(3)}
    square = sum((F(b-a)*v*v for a, b, v in runs), F(0))
    assert square == 98
    assert capacity_count(runs, F(1), F(6))[0] == 2
    assert capacity_count(runs, F(1), F(7))[0] == 3
    energy = F(38)**2/(F(4, 3)**2*square)
    assert energy == F(3249, 392)
    one = record("same", F(3, 2), F(7, 2), -10, mass_upper=1)
    single = analyze([one], 0, 9, 20, [0])
    duplicate = analyze([one, {**one, "name": "duplicate"}], 0, 9, 20, [0])
    assert single["threshold_results"][0]["integer_shifted_negative_energy_lower"] == duplicate["threshold_results"][0]["integer_shifted_negative_energy_lower"]
    assert single["threshold_results"][0]["deep_integer_count_lower"] == duplicate["threshold_results"][0]["deep_integer_count_lower"]
    return {
        "predeclared_vector": ["5", "8", "3"], "quadratic": "98",
        "gram": [[rat(v) for v in row] for row in gram],
        "capacity_for_6": 2, "capacity_for_7": 3,
        "energy_example": rat(energy),
        "integer_cells_enumerated_in_independent_probe": 3,
        "duplicate_certificate_does_not_multiply_budget": "PASS",
        "status": "PASS_EXACT_RATIONAL",
    }


def actual_original_g(saved):
    records = []
    for case in saved["actual_prime_G_cases"]:
        for query in case["queries"]:
            a, b = map(F, query["physical_interval"])
            records.append(record(f"J{case['J']}_{query['label']}", a, b,
                                  query["continuous_integral"]["upper"]))
    H = max(F(p["local_absolute_value_upper"]) for p in saved["prefix_tables"])
    answer = analyze(records, 48, 9, H+24, [0, 1, 10])
    assert all(row["active_certificates"] == 0 for row in answer["threshold_results"])
    return {
        "input_kind": "ACTUAL_ORDINARY_PRIME_G_FROZEN_POSITIVE_INTEGRALS",
        "saved_physical_height_upper": rat(H),
        "frozen_source_prefix_upper": saved["costs"]["complete_integer_source_prefix_upper"],
        "frozen_ordinary_prime_source_count": saved["costs"]["ordinary_prime_source_count"],
        "source_recomputed": False, "new_G_point_queries": 0,
        "interpretation": "No negative budget is certified; this is not a certificate that all original integer values are positive.",
        **answer,
    }


def synthetic_saved_return(saved):
    witness = saved["synthetic_negative_witness"]
    assert witness["function"] == "g(t)=abs(t-1160)-80"
    a, b = map(F, witness["engine"]["physical_support"])
    records = [record("root", a, b, witness["root_integral"]["continuous_integral"]["upper"],
                      mass_upper=1)]
    for row in witness["trace"]:
        left, right = map(F, row["parent_interval"])
        middle = (left+right)/2
        for side, lo, hi in (("left", left, middle), ("right", middle, right)):
            records.append(record(f"level{row['level']}_{side}", lo, hi,
                                  row[side+"_integral"]["continuous_integral"]["upper"]))
    thresholds = [0, 20, 40, 60]
    answer = analyze(records, 1, 9, F(161, 2), thresholds)
    baseline = analyze(records[:1], 1, 9, F(161, 2), thresholds)
    visited = set()
    for row, base in zip(answer["threshold_results"], baseline["threshold_results"]):
        depth = F(row["threshold"])
        indices = set()
        for run in row.get("integer_envelope_runs", []):
            indices.update(range(run["start"], run["stop_exclusive"]))
        visited.update(indices)
        exact = sum((max(F(0), F(80-abs(n-1160))-depth)**2/(n*n)
                     for n in indices), F(0))
        count_indices = set()
        for run in row["count_certificate"]["integer_envelope_runs"]:
            count_indices.update(range(run["start"], run["stop_exclusive"]))
        visited.update(count_indices)
        deep = sum(80-abs(n-1160) > depth for n in count_indices)
        assert F(row["integer_shifted_negative_energy_lower"]) <= exact
        assert row["deep_integer_count_lower"] <= deep
        assert F(row["integer_shifted_negative_energy_lower"]) >= F(base["integer_shifted_negative_energy_lower"])
        row["independent_synthetic_integer_check"] = {
            "integers_in_reported_support": len(indices),
            "actual_shifted_negative_energy_exact": rat(exact),
            "actual_shifted_negative_energy_lower_decimal": decimal_lower(exact),
            "integers_in_count_certificate_support": len(count_indices),
            "actual_strict_deep_count": deep, "status": "PASS_EXACT_RATIONAL",
        }
        row["root_only_energy_lower"] = base["integer_shifted_negative_energy_lower"]
        row["root_only_energy_lower_decimal"] = decimal_lower(F(base["integer_shifted_negative_energy_lower"]))
        row["root_only_count_lower"] = base["deep_integer_count_lower"]
        assert row["deep_integer_count_lower"] >= base["deep_integer_count_lower"]
    return {
        "input_kind": "FROZEN_SYNTHETIC_RETURN_NOT_PRIME_G",
        "function": witness["function"], "saved_integrals_consumed": len(records),
        "old_integrals_regenerated": 0,
        "independent_synthetic_integer_values_enumerated": len(visited),
        **answer,
    }


def large_coordinate_case():
    X = 1 << 200
    one = record("uniform_synthetic", F(X), F(2*X), -100, mass_upper=1)
    answer = analyze([one], 0, 9, 100, [0, 50])
    assert answer["cell_length_runs"] == 3
    assert answer["integer_domain_enumerated_by_transfer"] == 0
    for row in answer["threshold_results"]:
        assert row["deep_integer_count_lower"] > X//10
        assert len(row["integer_envelope_runs"]) == 3
    return {
        "input_kind": "SYNTHETIC_CONSTANT_FUNCTION_AND_UNIFORM_POSITIVE_MEASURE",
        "function": "g(t)=-100", "measure": "dt/X on [X,2X]",
        "density_verification": "1/X <= 9/t for X<=t<=2X",
        "X_exact": str(X), "coordinate_bits": X.bit_length(),
        "actual_original_G_claimed": False, **answer,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", required=True, type=Path, help="Frozen Round18 root")
    parser.add_argument("--round17", required=True, type=Path, help="Frozen Round17 root")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("integral_negative_budget_certificate.json"))
    args = parser.parse_args()
    probe = direct_small_probe()
    old18, binding18 = read_fixed(args.previous, "round18")
    old17, binding17 = read_fixed(args.round17, "round17")
    actual = actual_original_g(old18)
    synthetic = synthetic_saved_return(old17)
    large = large_coordinate_case()
    result = {
        "schema": "EM_CERTIFICATE_ONLY_INTEGER_NEGATIVE_BUDGET_V1",
        "status": "PASS_EXACT_RATIONAL",
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "module_sha256": sha256(Path(__file__).with_name("integral_negative_budget.py").read_bytes()).hexdigest(),
        "fixed_input_certificates": [binding18, binding17],
        "new_task_probe": probe,
        "actual_original_G": actual,
        "saved_synthetic_negative_return": synthetic,
        "large_coordinate_no_enumeration": large,
        "costs": {
            "frozen_certificates_read": 2,
            "actual_G_integral_certificates_consumed": actual["input_certificates"],
            "synthetic_integral_certificates_consumed": synthetic["input_certificates"],
            "new_prime_sieves": 0, "new_prime_logarithms": 0,
            "new_G_values": 0, "new_source_prefixes": 0,
            "old_main_program_executions": 0, "old_integral_queries": 0,
            "independent_small_probe_integer_cells": 3,
            "independent_synthetic_integer_values": synthetic["independent_synthetic_integer_values_enumerated"],
            "large_integer_domain_enumerated": 0,
            "note": "Original source costs remain in the fixed predecessor certificates; this postprocessor neither regenerates nor hides them.",
        },
        "scope": "Conditional finite transfer from accepted positive integral certificates to original integer one-sided budgets and counts; actual G inputs are all positive. Synthetic negative data and the large-coordinate test are explicitly separate.",
        "formal_status": "Author theorem and exact finite validation; no formal Result or independent Review.",
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({
        "status": result["status"], "new_sources": 0,
        "synthetic_bounds": [{"threshold": r["threshold"], "count": r["deep_integer_count_lower"],
                              "root_only_count": r["root_only_count_lower"],
                              "energy_lower_decimal": r["integer_shifted_negative_energy_lower_decimal"]}
                             for r in synthetic["threshold_results"]],
        "huge_domain_enumerated": 0,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
