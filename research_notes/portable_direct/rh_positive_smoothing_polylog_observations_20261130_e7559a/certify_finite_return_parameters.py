#!/usr/bin/env python3
"""Exact parameter checks for the new finite-positive-observation theorem.

This is a small certificate of explicit constants, not a proof by finite testing
of the infinite-window theorem. No prime source or Gauss root is evaluated.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def generate(inputs_path):
    inputs = json.loads(inputs_path.read_text(encoding="utf-8"))
    rows = []
    for k in range(inputs["k_min"], inputs["k_max"] + 1):
        x = 2 ** k
        r = k + 1
        j = 4 * r
        outer = 4 * k * (k + 1)
        primitives = outer * r
        precision = 2 ** (8 * k + 10)
        variation = Fraction(4 * primitives, precision)
        assert variation <= Fraction(1, x ** 4)
        source_bound = Fraction(32 * x + 16, 3)
        assert source_bound <= 11 * x
        tail_base = Fraction(27 * r ** 3, 2 * j ** 3)
        assert tail_base == Fraction(27, 128) < Fraction(1, 4)
        tail_error_over_l0 = Fraction(2 * x, 27 * r ** 2) * tail_base ** r
        simple_tail_error_over_l0 = Fraction(1, 54 * r ** 2 * x)
        assert tail_error_over_l0 < simple_tail_error_over_l0
        assert j >= 2 * r
        assert 2 ** j == 16 * x ** 4
        rows.append({
            "k": k,
            "outer_observations": outer,
            "tail_atoms": r,
            "finite_observations": primitives,
            "box_layers": j,
            "weight_precision_bits": precision.bit_length(),
            "weight_denominator_upper_bits": (precision + 2 * primitives).bit_length(),
            "direct_subset_count_bits": (2 ** j).bit_length(),
            "weight_variation_bound_pass": True,
            "source_11X_after_rounding_pass": True,
            "tail_bound_pass": True,
        })
    comparison = []
    for k in inputs["comparison_k"]:
        comparison.append({
            "k": k,
            "old_G_quarter_grid_occurrences": 2 ** ((k + 3) // 4) + 1,
            "new_fixed_F_observations": 4 * k * (k + 1),
            "new_finite_FJ_observations": 4 * k * (k + 1) ** 2,
            "same_kernel_comparison": False,
        })
    assert 32 * 16 ** 8 < 25 ** 8
    return {
        "schema": "EM_FINITE_POSITIVE_SMOOTHING_RETURN_CERTIFICATE_V1",
        "status": "PASS",
        "inputs_sha256": sha(inputs_path),
        "script_sha256": sha(Path(__file__)),
        "window_parameter_count": len(rows),
        "outer_exponent_integer_comparison": {"left": 32 * 16 ** 8, "right": 25 ** 8},
        "rows": rows,
        "comparison": comparison,
        "actual_work": {
            "prime_sieves": 0,
            "prime_logarithms": 0,
            "exponential_evaluations": 0,
            "tail_Gauss_rules_numerically_generated": 0,
            "large_window_primitive_values": 0,
        },
        "scope": inputs["scope"],
    }


def main():
    parser = argparse.ArgumentParser()
    root = Path(__file__).resolve().parent
    parser.add_argument("--inputs", type=Path, default=root / "finite_return_inputs.json")
    parser.add_argument("--output", type=Path, default=root / "finite_return_certificate.json")
    args = parser.parse_args()
    result = generate(args.inputs)
    args.output.write_text(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "windows": result["window_parameter_count"],
                      "output_sha256": sha(args.output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
