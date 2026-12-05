#!/usr/bin/env python3
"""Replay only the new Round18 three-box extension, with frozen imports."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import json

from three_box_positive_cubic import (
    FROZEN_ROUND17, PREVIOUS_SOURCE, QuadraticPrefix, ThreeBoxIntegral,
    convolve_cubic, cubic_kernel, load_context, sum_fp,
)


def small_probe():
    delta, q = F(1, 2), F(5, 2)
    first = cubic_kernel(q, delta)
    actual = {str((i-first["radius"])*delta): F(v, first["denominator"])
              for i, v in enumerate(first["integers"]) if v}
    expected = {str(F(i, 2)): F(v, 1440)
                for i, v in zip((-4, -2, -1, 0, 1, 2, 4),
                                (13, 227, 384, 192, 384, 227, 13))}
    assert actual == expected

    def uniform_moment(width, degree):
        # Independent real-interval polynomial antiderivative.
        return ((width/2)**(degree+1)-(-width/2)**(degree+1))/(width*(degree+1))

    def discrete_moment(kernel, degree):
        return sum((F(value, kernel["denominator"])*
                    ((i-kernel["radius"])*delta)**degree
                    for i, value in enumerate(kernel["integers"])), F(0))

    assert [discrete_moment(first, j) for j in range(4)] == [uniform_moment(q, j) for j in range(4)]
    assert discrete_moment(first, 4) == F(51, 80)
    assert uniform_moment(q, 4) == F(125, 256)
    second = cubic_kernel(F(1, 2), delta)
    counts, denominator, radius, ops = convolve_cubic([first, second])
    m2 = sum((F(c, denominator)*((i-radius)*delta)**2 for i, c in enumerate(counts)), F(0))
    m4 = sum((F(c, denominator)*((i-radius)*delta)**4 for i, c in enumerate(counts)), F(0))
    continuous4 = sum((comb(4, j)*uniform_moment(q, j)*uniform_moment(F(1, 2), 4-j)
                       for j in range(5)), F(0))
    assert (m2, m4, continuous4, m4-continuous4) == (F(13, 24), F(463, 640), F(133, 240), F(65, 384))
    # Independent Cartesian convolution includes m=0, a partial residual,
    # and exact divisibility with no residual.
    kernels = [second, first, cubic_kernel(F(4), delta)]
    fast, norm, R, _ = convolve_cubic(kernels)
    slow = [0]*len(fast)
    tuples = 0
    for indices in product(*(range(len(k["integers"])) for k in kernels)):
        slow[sum(indices)] += prod(k["integers"][i] for k, i in zip(kernels, indices))
        tuples += 1
    assert fast == slow and sum(slow) == norm
    # Independent exact integrals of C^{2,1} hinge cubics, each with
    # Lip(f'')=1, stress residuals and knots without using a Taylor formula.
    hinge_cases = 0
    for width in map(F, (F(1, 8), F(1, 2), 2, F(5, 2), F(15, 4), 4)):
        kernel = cubic_kernel(width, delta)
        for knot in map(F, (-3, -1, F(-1, 8), 0, F(1, 3), 1, 3)):
            def primitive(x):
                return (x-knot)*abs(x-knot)**3/24
            integral = (primitive(width/2)-primitive(-width/2))/width
            discrete = sum((F(c, kernel["denominator"])*
                            abs((i-kernel["radius"])*delta-knot)**3/6
                            for i, c in enumerate(kernel["integers"])), F(0))
            assert abs(discrete-integral) <= kernel["error_coefficient"]
            hinge_cases += 1
    return {
        "predeclared_case": {"q": str(q), "delta": str(delta)},
        "weights": {key: str(value) for key, value in actual.items()},
        "fourth_moments": {"discrete_one_box": "51/80", "continuous_one_box": "125/256",
                           "discrete_two_box": str(m4), "continuous_two_box": str(continuous4)},
        "two_box_second_moment": str(m2), "cartesian_tuples": tuples,
        "cartesian_equals_parity_convolution": True,
        "independent_C21_hinge_cubic_error_cases": hinge_cases,
        "status": "PASS",
    }


def independent_J4(ctx, prefix, y, left, right):
    """Direct 16-subset density and local antiderivatives; no Phi query."""
    old, fp = ctx.helper, ctx.fp
    thresholds = [(F(y), 1)]
    for ratio in ctx.ratios[:4]:
        thresholds += [(t*ratio, -sign) for t, sign in list(thresholds)]
    cuts = {left, right}
    cuts.update(F(k, 4) for k in range(ctx.r17.ceil(4*left), ctx.r17.ceil(4*right))
                if left < F(k, 4) < right)
    cuts.update(t for t, _ in thresholds if left < t < right)
    total = (F(0), F(0))

    def power(logarithm, degree):
        assert logarithm[0] >= 0
        return logarithm[0]**degree, logarithm[1]**degree

    def exponential_polynomial(logarithm):
        value = (F(0), F(0))
        for degree in range(4):
            coefficient = F((-1)**(3-degree)*factorial(3), factorial(degree))
            value = old.add(value, old.scale(power(logarithm, degree), coefficient))
        return value

    ordered = sorted(cuts)
    for a, b in zip(ordered, ordered[1:]):
        index = ctx.r17.floor(4*a)-prefix.q0
        Araw, Craw = prefix.coefficients[index]
        A, C = fp.fractions(Araw), fp.fractions(Craw)
        for threshold, sign in thresholds:
            if threshold > a:
                continue
            la, lb = old.log_iv(a/threshold), old.log_iv(b/threshold)
            ap = old.mul(A, old.scale(old.add(power(lb, 4), old.scale(power(la, 4), F(-1))), F(1, 4)))
            cp = old.mul(C, old.add(old.scale(exponential_polynomial(lb), b),
                                   old.scale(exponential_polynomial(la), -a)))
            total = old.add(total, old.scale(old.add(ap, cp), F(sign)))
    denominator = (F(6), F(6))
    for ratio in ctx.ratios[:4]:
        denominator = old.mul(denominator, old.log_iv(ratio))
    return old.divide(total, denominator)


def original_case(ctx, y, J, prefix):
    engine = ThreeBoxIntegral(ctx, y, J, prefix, F(1, 500), label=f"original_G_J{J}_y{y}")
    a, b = engine.a, engine.b
    width = b-a
    ranges = [("full", a, b), ("left_half", a, a+width/2),
              ("middle_half", a+width/4, a+3*width/4),
              ("right_eighth", b-width/8, b)]
    saved = next(c for c in ctx.round17_certificate["actual_prime_G_cases"] if c["J"] == 40)
    saved_queries = {q["label"]: q for q in saved["queries"]}
    results = []
    for label, left, right in ranges:
        iv, details = engine.integral(left, right)
        item = {"label": label, "physical_interval": [str(left), str(right)], **details}
        reference = None
        if J == 3:
            reference = ctx.independent_J3(ctx, y, prefix.base, left, right)
        elif J == 4:
            reference = independent_J4(ctx, prefix.base, y, left, right)
        if reference is not None:
            # The independent exact J=3 interval can be a little wider than
            # our more stable centered prefix interval; certified overlap is
            # then the appropriate numerical consistency check.
            assert max(iv[0], reference[0]) <= min(iv[1], reference[1])
            if J == 4:
                assert iv[0] <= reference[0] <= reference[1] <= iv[1]
            item["independent_continuous_reference"] = ctx.r17.interval_out(reference)
            item["independent_reference_relation"] = "OVERLAP" if J == 3 else "CONTAINED"
        if J == 40:
            prior = saved_queries[label]["continuous_integral"]
            prior_iv = F(prior["lower"]), F(prior["upper"])
            assert max(iv[0], prior_iv[0]) <= min(iv[1], prior_iv[1])
            assert iv[1]-iv[0] < prior_iv[1]-prior_iv[0]
            item["round17_continuous_integral"] = prior
            item["strictly_narrower_and_compatible_with_round17"] = True
        results.append(item)
    if J == 40:
        assert engine.operations["mesh_positions"] < saved["positive_hat_DP"]["mesh_positions"]
    return {"input_kind": "ACTUAL_ORDINARY_PRIME_ORIGINAL_G",
            **engine.report(), "queries": results, "status": "PASS"}


def precision_guard(ctx, prefix):
    before = (len(ctx.third_integrators), ctx.helper.COUNTERS["exp_series_calls"])
    try:
        ThreeBoxIntegral(ctx, 16, 4, prefix, F(1, 10**30))
    except ValueError as error:
        message = str(error)
        assert "fixed tail-width/log-enclosure budget" in message
    else:
        raise AssertionError("Unattainable fixed width did not fail immediately.")
    assert before == (len(ctx.third_integrators), ctx.helper.COUNTERS["exp_series_calls"])
    return {"requested_width": "1/1000000000000000000000000000000",
            "exception": "ValueError", "message": message,
            "integrator_or_exponential_expansion": 0, "status": "PASS"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", type=Path, required=True, help="Frozen Round17 root")
    parser.add_argument("--round16", type=Path, required=True, help="Frozen Round16 helper root")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("three_box_positive_cubic_certificate.json"))
    args = parser.parse_args()
    probe = small_probe()
    ctx = load_context(args.previous, args.round16)
    high_b = 512*prod(ctx.ratios)
    ctx.prepare_prime_sources(ctx.r17.ceil(4*high_b))
    low_base = ctx.r17.AffinePrefix(ctx, F(16), 16*prod(ctx.ratios[:4]),
                                   ctx.prime_affine, sum_fp(ctx.fp, ctx.h[:4]), "original_G_y16_J3_J4")
    high_base = ctx.r17.AffinePrefix(ctx, F(512), high_b, ctx.prime_affine,
                                    sum_fp(ctx.fp, ctx.h), "original_G_y512_J40")
    low, high = QuadraticPrefix(low_base), QuadraticPrefix(high_base)
    guard = precision_guard(ctx, low)
    cases = [original_case(ctx, 16, 3, low),
             original_case(ctx, 16, 4, low),
             original_case(ctx, 512, 40, high)]
    prior_high = next(c for c in ctx.round17_certificate["actual_prime_G_cases"] if c["J"] == 40)
    prior_prefix = next(p for p in ctx.round17_certificate["prefix_tables"]
                        if p["label"] == "prime_G_y512_J40")
    new_high = cases[-1]
    prime_blob = (",".join(map(str, ctx.prime_sources.primes))+"\n").encode()
    for relative, expected in FROZEN_ROUND17.items():
        assert sha256((args.previous/relative).read_bytes()).hexdigest() == expected
    for relative, expected in ctx.r17.FROZEN_FILES.items():
        assert sha256((args.round16/relative).read_bytes()).hexdigest() == expected
    result = {
        "schema": "EM_THREE_CONTINUOUS_BOX_POSITIVE_CUBIC_V1",
        "status": "PASS", "scientific_predecessor": PREVIOUS_SOURCE,
        "frozen_previous_files": ctx.round17_bindings+ctx.bindings,
        "frozen_main_program_executions": 0, "frozen_files_rechecked_unchanged": True,
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "engine_sha256": sha256(Path(__file__).with_name("three_box_positive_cubic.py").read_bytes()).hexdigest(),
        "arithmetic": "Python integers/Fraction, 96-bit outward fixed point, frozen finite log/exp tail helpers",
        "new_task_probe": probe, "precision_guard": guard,
        "actual_prime_G_cases": cases,
        "prefix_tables": [p.report() for p in ctx.third_prefixes],
        "same_target_comparison": {
            "J": 40, "y": 512, "requested_width": "1/500",
            "round17_positions": prior_high["positive_hat_DP"]["mesh_positions"],
            "round18_positions": new_high["positive_cubic_DP"]["mesh_positions"],
            "round17_thresholds_prepared": prior_high["two_box_thresholds_prepared"],
            "round18_thresholds_prepared": new_high["three_box_thresholds_prepared"],
            "round17_coefficient_updates": prior_high["positive_hat_DP"]["coefficient_updates"],
            "round18_coefficient_updates": new_high["positive_cubic_DP"]["coefficient_updates"],
            "round17_normalizer_bits": prior_high["positive_hat_DP"]["normalizing_integer_bits"],
            "round18_normalizer_bits": new_high["positive_cubic_DP"]["normalizing_integer_bits"],
            "round17_high_cached_scalar_prefix_intervals": 2*(prior_prefix["Phi0_Phi1_boundary_pairs"]+
                                                               prior_prefix["additional_cached_prefix_points"]),
            "round18_high_cached_scalar_prefix_intervals": 3*len(high.base.cache),
            "all_four_intervals_strictly_narrower": True,
            "round17_saved_certificate_read_only": True,
            "qualification": "New third primitive and eight terms replace two primitives and four terms; fewer grid positions do not imply proportional total work reduction.",
        },
        "costs": {
            **ctx.stats, **ctx.third_stats,
            "ordinary_prime_source_count": len(ctx.prime_sources.primes),
            "ordered_prime_list_sha256": sha256(prime_blob).hexdigest(),
            "finite_log_series_evaluations_including_references": ctx.helper.COUNTERS["log_series_calls"],
            "finite_exp_series_evaluations": ctx.helper.COUNTERS["exp_series_calls"],
            "cached_rational_logarithm_inputs": len(ctx.log_cache),
            "positive_cubic_coefficient_updates": sum(e.operations["coefficient_updates"] for e in ctx.third_integrators),
            "kernel_constructions_including_grid_search": sum(e.report()["kernel_builds_including_grid_search"]
                                                               for e in ctx.third_integrators),
            "probe_kernel_constructions": 9,
            "internal_positive_grid_positions": sum(e.operations["positive_positions"] for e in ctx.third_integrators),
            "actual_G_external_point_oracle_queries": 0,
            "actual_G_complete_source_and_affine_data_used": True,
            "independent_J3_continuous_reference_queries": 4,
            "independent_J4_continuous_reference_queries": 4,
            "high_J_subset_terms_generated": 0, "old_certificate_generations": 0,
            "zeta_zero_queries": 0,
        },
        "scope": "Positive cubic-exact grid evaluation of the same original-G finite positive-box integrals; no actual negative prime-G witness or unbounded prime estimate is asserted.",
        "formal_status": "Author theorem and exact finite replay; no independent Review or formal Result.",
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status": "PASS", "old_positions": result["same_target_comparison"]["round17_positions"],
                      "new_positions": result["same_target_comparison"]["round18_positions"],
                      "new_high_full": new_high["queries"][0]["continuous_integral"],
                      "new_high_right_eighth": new_high["queries"][3]["continuous_integral"],
                      "source_prefix": ctx.prime_sources.upper}, ensure_ascii=False))


if __name__ == "__main__":
    main()
