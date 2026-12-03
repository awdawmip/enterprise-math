#!/usr/bin/env python3
"""Replay the Round17 two-continuous-box positive-hat integral module."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from math import prod
from pathlib import Path
from types import SimpleNamespace

from two_box_hat import (
    AffinePrefix, Context, FROZEN_FILES, PREVIOUS_SOURCE, TwoBoxIntegral,
    ceil, convolve_hats, decimal, floor, hat_kernel, interval_out,
)


def sum_intervals(fp, items):
    result = fp.zero
    for item in items:
        result = fp.add(result, item)
    return result


def affine_adapter(prefix: AffinePrefix) -> dict:
    return {floor(4*left): (*A, *C)
            for left, (A, C) in zip(prefix.edges, prefix.coefficients)}


def independent_J3(ctx: Context, y: int, prefix: AffinePrefix, left: F, right: F):
    """Direct 8-subset continuous density; no hat law or Phi prefix queries."""
    old = ctx.helper
    ratios = ctx.ratios[:3]
    points = [(F(y), 1)]
    for ratio in ratios:
        points += [(t*ratio, -sign) for t, sign in list(points)]
    cuts = {left, right}
    cuts.update(F(q, 4) for q in range(ceil(4*left), ceil(4*right))
                if left < F(q, 4) < right)
    cuts.update(t for t, _ in points if left < t < right)
    affines = affine_adapter(prefix)
    total = (F(0), F(0))
    for a, b in zip(sorted(cuts), sorted(cuts)[1:]):
        al, ah, cl, ch = affines[floor(4*a)]
        A, C = (F(al, ctx.fp.unit), F(ah, ctx.fp.unit)), (F(cl, ctx.fp.unit), F(ch, ctx.fp.unit))
        for threshold, sign in points:
            if threshold > a:
                continue
            la, lb = old.log_iv(a/threshold), old.log_iv(b/threshold)
            assert 0 <= la[0] <= la[1] and 0 <= lb[0] <= lb[1]
            a2, b2 = (la[0]**2, la[1]**2), (lb[0]**2, lb[1]**2)
            a3, b3 = (la[0]**3, la[1]**3), (lb[0]**3, lb[1]**3)
            cube_difference = old.add(b3, old.scale(a3, F(-1)))
            a_part = old.mul(A, old.scale(cube_difference, F(1, 3)))
            poly_a = old.add(old.add(a2, old.scale(la, F(-2))), (F(2), F(2)))
            poly_b = old.add(old.add(b2, old.scale(lb, F(-2))), (F(2), F(2)))
            c_part = old.mul(C, old.add(old.scale(poly_b, b), old.scale(poly_a, -a)))
            total = old.add(total, old.scale(old.add(a_part, c_part), F(sign)))
    denominator = (F(2), F(2))
    for ratio in ratios:
        denominator = old.mul(denominator, old.log_iv(ratio))
    return old.divide(total, denominator)


def small_hat_checks() -> dict:
    delta = F(1, 8)
    widths = [F(1, 16), F(1, 4), F(5, 16)]
    kernels = [hat_kernel(q, delta) for q in widths]
    counts, denominator, operations = convolve_hats(kernels)
    enumeration = [0]*len(counts)
    tuples = 0
    for indices in product(*(range(len(k["integers"])) for k in kernels)):
        weight = prod(k["integers"][i] for k, i in zip(kernels, indices))
        enumeration[sum(indices)] += weight
        tuples += 1
    assert enumeration == counts
    # m=0, exact grid divisibility r=0, and a genuine partial last cell.
    assert [k["m"] for k in kernels] == [0, 2, 2]
    assert kernels[1]["r"] == 0 and kernels[2]["r"] == F(1, 2)
    return {
        "delta": str(delta), "rational_widths": list(map(str, widths)),
        "integer_kernels": [k["integers"] for k in kernels],
        "normalizing_integers": [str(k["denominator"]) for k in kernels],
        "enumerated_tuples": tuples,
        "convolution_integer_coefficients": counts,
        "convolution_denominator": str(denominator),
        "operations": operations,
        "checks": ["positive mass", "mean q/2", "exact second moment",
                   "conditional rounding variance <= delta^2/4",
                   "m=0", "r=0", "fractional end cell", "Cartesian product agreement"],
        "status": "PASS",
    }


def precision_guard_check(ctx: Context, prefix: AffinePrefix) -> dict:
    """A fixed width error must fail before any indefinitely refined grid."""
    count_before = len(ctx.integrators)
    exp_before = ctx.helper.COUNTERS["exp_series_calls"]
    target = F(1, 10**30)
    try:
        TwoBoxIntegral(ctx, 16, 3, prefix, target, label="expected_precision_rejection")
    except ValueError as error:
        message = str(error)
        assert "fixed tail-width/log-enclosure budget" in message
    else:
        raise AssertionError("An unattainable fixed precision budget was not rejected.")
    assert len(ctx.integrators) == count_before
    assert ctx.helper.COUNTERS["exp_series_calls"] == exp_before
    return {
        "input": {"y": 16, "J": 3, "requested_width": str(target), "tail_width_bits": 44},
        "expected_exception": "ValueError",
        "message": message,
        "grid_refinement_started": False,
        "new_integrators_or_exponentials": 0,
        "status": "PASS",
    }


def original_case(ctx: Context, y: int, J: int, prefix: AffinePrefix) -> dict:
    engine = TwoBoxIntegral(ctx, y, J, prefix, F(1, 500), label=f"prime_G_J{J}_y{y}")
    a, b = engine.a, engine.b
    width = b-a
    ranges = [
        ("full", a, b),
        ("left_half", a, a+width/2),
        ("middle_half", a+width/4, a+3*width/4),
        ("right_eighth", b-width/8, b),
    ]
    old_high = next(c for c in ctx.old_certificate["actual_prime_G_box_cases"] if c["J"] == 40)
    old_queries = {q["label"]: q for q in old_high["integral_queries"]}
    results = []
    for label, left, right in ranges:
        iv, data = engine.integral(left, right)
        item = {"label": label, "physical_interval": [str(left), str(right)], **data}
        if J == 2:
            adapter = SimpleNamespace(J=2, y=y, ratios=ctx.ratios[:2],
                                      affines=affine_adapter(prefix))
            reference = ctx.helper.analytic_low_box(adapter, left, right)
        elif J == 3:
            reference = independent_J3(ctx, y, prefix, left, right)
        else:
            reference = None
        if reference is not None:
            assert iv[0] <= reference[0] <= reference[1] <= iv[1]
            item["independent_continuous_subset_reference"] = interval_out(reference)
            item["independent_reference_inclusion"] = "PASS"
        if J == 40:
            old = old_queries[label]["continuous_box_integral"]
            old_iv = F(old["lower"]), F(old["upper"])
            assert engine.operations["mesh_positions"] < old_high["positive_convolution"]["mesh_positions"]
            assert iv[1]-iv[0] < old_iv[1]-old_iv[0]
            assert max(iv[0], old_iv[0]) <= min(iv[1], old_iv[1])
            item["round16_continuous_interval"] = old
            item["strictly_narrower_than_round16"] = "PASS"
            item["compatible_with_round16"] = "PASS"
        results.append(item)
    return {
        "input_kind": "ACTUAL_ORDINARY_PRIME_ORIGINAL_G",
        **engine.report(), "queries": results, "status": "PASS",
    }


def synthetic_witness(ctx: Context) -> dict:
    y, J = 1024, 40
    a, b = F(y), y*prod(ctx.ratios[:J])
    prefix = AffinePrefix(ctx, a, b, ctx.synthetic_affine,
                          sum_intervals(ctx.fp, ctx.h[:J]), "synthetic_abs_kink")
    B, L, C = F(32), F(1), F(3)
    assert B >= 8*L*C
    depth = 0
    while (b-a)/2**depth > B/(8*L*C):
        depth += 1
    epsilon_min = B/(8*(depth+1)*2**depth)
    engine = TwoBoxIntegral(ctx, y, J, prefix, epsilon_min, label="synthetic_witness_J40")
    root, root_data = engine.integral(a, b)
    assert root[1] <= -B
    assert epsilon_min > B*B/(128*L*C*(b-a)*(depth+1))
    trace = []
    scaled_upper = -B
    left, right = a, b
    for level in range(1, depth+1):
        epsilon = B/(8*(depth+1)*2**level)
        middle = (left+right)/2
        iv_left, data_left = engine.integral(left, middle)
        iv_right, data_right = engine.integral(middle, right)
        assert iv_left[1]-iv_left[0] <= epsilon
        assert iv_right[1]-iv_right[0] <= epsilon
        choose_left = iv_left[1] <= iv_right[1]
        chosen = iv_left if choose_left else iv_right
        scaled_upper += 2**level*epsilon
        assert 2**level*chosen[1] <= scaled_upper
        trace.append({
            "level": level,
            "parent_interval": [str(left), str(right)],
            "required_absolute_width": str(epsilon),
            "left_integral": data_left,
            "right_integral": data_right,
            "chosen": "left" if choose_left else "right",
            "scaled_integral_propagated_upper": str(scaled_upper),
        })
        if choose_left:
            right = middle
        else:
            left = middle
    n = floor((left+right)/2+F(1, 2))
    value = F(abs(n-1160)-80)
    assert right-left <= B/(8*L*C)
    assert value < -B/(2*C)
    return {
        "input_kind": "SYNTHETIC_PIECEWISE_AFFINE_NOT_PRIME_G",
        "function": "g(t)=abs(t-1160)-80",
        "B_L_C": [str(B), str(L), str(C)],
        "root_integral": root_data,
        "depth": depth, "child_signed_integral_queries": 2*depth,
        "minimum_requested_absolute_width": str(epsilon_min),
        "trace": trace, "final_interval": [str(left), str(right)],
        "integer_witness": n, "exact_g_at_witness": str(value),
        "required_strict_upper": str(-B/(2*C)),
        "conditional_mass_divisions": 0,
        "engine": engine.report(), "status": "PASS",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", required=True, type=Path,
                        help="Frozen Round16 full package root containing sampling/")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("two_box_hat_certificate.json"))
    args = parser.parse_args()
    ctx = Context(args.previous)
    small = small_hat_checks()
    high_b = 512*prod(ctx.ratios)
    ctx.prepare_prime_sources(ceil(4*high_b))
    low_prefix = AffinePrefix(ctx, F(16), 16*prod(ctx.ratios[:3]), ctx.prime_affine,
                             sum_intervals(ctx.fp, ctx.h[:3]), "prime_G_y16_J2_J3")
    high_prefix = AffinePrefix(ctx, F(512), high_b, ctx.prime_affine,
                              sum_intervals(ctx.fp, ctx.h), "prime_G_y512_J40")
    precision_guard = precision_guard_check(ctx, low_prefix)
    cases = [
        original_case(ctx, 16, 2, low_prefix),
        original_case(ctx, 16, 3, low_prefix),
        original_case(ctx, 512, 40, high_prefix),
    ]
    witness = synthetic_witness(ctx)
    for relative, expected in FROZEN_FILES.items():
        assert sha256((args.previous/relative).read_bytes()).hexdigest() == expected
    old_high = next(c for c in ctx.old_certificate["actual_prime_G_box_cases"] if c["J"] == 40)
    new_high = cases[-1]
    old_mesh = old_high["positive_convolution"]["mesh_positions"]
    new_mesh = new_high["positive_hat_DP"]["mesh_positions"]
    prime_blob = (",".join(map(str, ctx.prime_sources.primes))+"\n").encode()
    result = {
        "schema": "EM_TWO_CONTINUOUS_BOX_POSITIVE_HAT_INTEGRALS_V1",
        "status": "PASS",
        "scientific_predecessor": PREVIOUS_SOURCE,
        "frozen_previous_files": ctx.bindings,
        "frozen_main_program_executions": 0,
        "frozen_files_rechecked_unchanged": True,
        "arithmetic": "Python integers and Fraction; 96-bit outward fixed-point intervals; frozen finite log/exp remainder helpers",
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "engine_sha256": sha256(Path(__file__).with_name("two_box_hat.py").read_bytes()).hexdigest(),
        "small_hat_crosscheck": small,
        "fixed_precision_budget_rejection": precision_guard,
        "actual_prime_G_cases": cases,
        "synthetic_negative_witness": witness,
        "prefix_tables": [p.report() for p in ctx.prefix_tables],
        "round16_high_box_comparison": {
            "J": 40, "y": 512,
            "old_positions": old_mesh, "new_positions": new_mesh,
            "position_reduction_ratio_lower": decimal(F(old_mesh, new_mesh), False),
            "all_four_continuous_integral_intervals_strictly_narrower": True,
            "old_coefficient_updates": old_high["positive_convolution"]["coefficient_updates"],
            "new_coefficient_updates": new_high["positive_hat_DP"]["coefficient_updates"],
            "old_normalizer_bits": old_high["positive_convolution"]["normalizing_integer_bits"],
            "new_normalizer_bits": new_high["positive_hat_DP"]["normalizing_integer_bits"],
            "note": "The new integer weights can have more bits; mesh reduction is not a same-cost-per-operation claim.",
        },
        "costs": {
            **ctx.stats,
            "ordinary_prime_source_count": len(ctx.prime_sources.primes),
            "ordered_prime_list_sha256": sha256(prime_blob).hexdigest(),
            "finite_log_series_evaluations_including_references": ctx.helper.COUNTERS["log_series_calls"],
            "finite_exp_series_evaluations": ctx.helper.COUNTERS["exp_series_calls"],
            "cached_rational_logarithm_inputs": len(ctx.log_cache),
            "hat_coefficient_updates": sum(e.operations["coefficient_updates"] for e in ctx.integrators),
            "internal_positive_hat_positions": sum(len(e.counts) for e in ctx.integrators),
            "actual_G_external_point_oracle_queries": 0,
            "actual_G_full_source_and_affine_data_used": True,
            "independent_J2_continuous_reference_queries": 4,
            "independent_J3_continuous_reference_queries": 4,
            "high_J_subset_terms_generated": 0,
            "old_certificate_generations": 0,
            "zeta_zero_queries": 0,
        },
        "scope": "Complete finite two-box/hat evaluation and synthetic unnormalized return; full integer and ordinary-prime inputs retained. No actual prime-G negative value or unbounded arithmetic bound is asserted.",
        "formal_status": "Author proof and exact finite replay; not independent Review or formal Result",
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({
        "status": "PASS",
        "old_high_positions": old_mesh, "new_high_positions": new_mesh,
        "high_integral": new_high["queries"][0]["continuous_integral"],
        "high_right_eighth": new_high["queries"][3]["continuous_integral"],
        "synthetic_depth": witness["depth"], "synthetic_integer": witness["integer_witness"],
        "source_prefix": ctx.prime_sources.upper,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
