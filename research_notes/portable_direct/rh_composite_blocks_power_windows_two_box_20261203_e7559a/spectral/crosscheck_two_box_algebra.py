#!/usr/bin/env python3
"""Author cross-check of the new two-box engine; no prime sieve or old main."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import prod
import argparse
import json
import types


def independent_hat_weights(q, delta):
    """Integrate conditional left/right barycentric probabilities directly."""
    m = q // delta
    weights = [F(0)] * (int(m) + 2)
    for i in range(int(m) + 1):
        left = i * delta
        right = min(q, (i + 1) * delta)
        if right <= left:
            continue
        mass = (right - left) / q
        right_mass = ((right * right - left * left) / (2 * delta)
                      - i * (right - left)) / q
        weights[i] += mass - right_mass
        weights[i + 1] += right_mass
    while weights and not weights[-1]:
        weights.pop()
    return weights


def naive_convolution(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("two_box_author_algebra_check.json"))
    args = parser.parse_args()
    r17 = args.root / "research_round17"
    engine_path = r17 / "sampling/two_box_hat.py"
    module = types.ModuleType("r17_two_box_author_check")
    module.__file__ = str(engine_path)
    exec(compile(engine_path.read_bytes(), str(engine_path), "exec"), module.__dict__)

    hat_cases = 0
    for delta in (F(1, 8), F(2, 7)):
        for m in range(7):
            for r in (F(0), F(1, 5), F(1, 2), F(4, 5)):
                q = delta * (m + r)
                if not q:
                    continue
                kernel = module.hat_kernel(q, delta)
                actual = [F(v, kernel["denominator"]) for v in kernel["integers"]]
                assert actual == independent_hat_weights(q, delta)
                hat_cases += 1
    delta = F(1, 11)
    kernels = [module.hat_kernel(delta * r, delta)
               for r in (F(1, 3), F(1), F(7, 5), F(13, 5))]
    naive, denominator = [1], 1
    for index, kernel in enumerate(kernels, 1):
        naive = naive_convolution(naive, kernel["integers"])
        denominator *= kernel["denominator"]
        counts, den, _ = module.convolve_hats(kernels[:index])
        assert counts == naive and den == denominator

    ctx = module.Context(args.root / "research_round16")
    y = 16
    a = F(y)
    b = y * prod(ctx.ratios[:3])
    end_log = ctx.fp.zero
    for h in ctx.h[:3]:
        end_log = ctx.fp.add(end_log, h)
    constant_prefix = module.AffinePrefix(
        ctx, a, b, lambda quarter: (ctx.fp.unit, ctx.fp.unit, 0, 0), end_log, "toy_constant_one")
    linear_prefix = module.AffinePrefix(
        ctx, a, b, lambda quarter: (0, 0, ctx.fp.unit, ctx.fp.unit), end_log, "toy_identity")
    output = []
    h1 = ctx.fp.fractions(ctx.h[0])
    h2 = ctx.fp.fractions(ctx.h[1])
    engine = module.TwoBoxIntegral(ctx, y, 2, constant_prefix, F(1, 100), label="author_constant_J2")
    constant_ranges = [
        ("full", a, engine.b, (F(1), F(1))),
        ("left_ramp", a, a * ctx.ratios[1], (h2[0] / (2 * h1[1]), h2[1] / (2 * h1[0]))),
        ("right_ramp", a * ctx.ratios[0], engine.b,
         (h2[0] / (2 * h1[1]), h2[1] / (2 * h1[0]))),
        ("middle", a * ctx.ratios[1], a * ctx.ratios[0],
         (1 - h2[1] / h1[0], 1 - h2[0] / h1[1])),
    ]
    for name, left, right, reference in constant_ranges:
        iv, data = engine.integral(left, right)
        assert max(iv[0], reference[0]) <= min(iv[1], reference[1])
        if name == "full":
            assert iv[0] <= 1 <= iv[1]
        output.append({"test": "constant_J2_" + name, "result": data["continuous_integral"],
                       "analytic_reference": [str(v) for v in reference]})
    engine3 = module.TwoBoxIntegral(ctx, y, 3, constant_prefix, F(1, 100), label="author_constant_J3")
    iv, data = engine3.integral(a, engine3.b)
    assert iv[0] <= 1 <= iv[1]
    output.append({"test": "constant_J3_full", "result": data["continuous_integral"],
                   "analytic_reference": ["1", "1"]})
    for J in (2, 3):
        engine_linear = module.TwoBoxIntegral(ctx, y, J, linear_prefix, F(1, 100),
                                             label=f"author_identity_J{J}")
        numerator = y * prod(r - 1 for r in ctx.ratios[:J])
        lower = numerator / prod(ctx.fp.fractions(h)[1] for h in ctx.h[:J])
        upper = numerator / prod(ctx.fp.fractions(h)[0] for h in ctx.h[:J])
        iv, data = engine_linear.integral(a, engine_linear.b)
        assert max(iv[0], lower) <= min(iv[1], upper)
        output.append({"test": f"identity_J{J}_full", "result": data["continuous_integral"],
                       "analytic_reference": [str(lower), str(upper)]})
    before_integrators = len(ctx.integrators)
    before_exp = ctx.helper.COUNTERS["exp_series_calls"]
    try:
        module.TwoBoxIntegral(ctx, y, 3, constant_prefix, F(1, 10**30), label="author_expected_rejection")
    except ValueError as error:
        assert "fixed tail-width/log-enclosure budget" in str(error)
    else:
        raise AssertionError("Expected fixed-precision rejection")
    assert len(ctx.integrators) == before_integrators
    assert ctx.helper.COUNTERS["exp_series_calls"] == before_exp
    assert ctx.stats["new_prime_sieves"] == 0 and ctx.prime_sources is None

    cert_path = r17 / "sampling/two_box_hat_certificate.json"
    cert = json.loads(cert_path.read_text())
    assert cert["engine_sha256"] == sha256(engine_path.read_bytes()).hexdigest()
    assert cert["script_sha256"] == sha256((r17 / "sampling/certify_two_box_hat_integrals.py").read_bytes()).hexdigest()
    cases = cert["actual_prime_G_cases"]
    high = next(row for row in cases if row["J"] == 40)
    assert high["positive_hat_DP"]["mesh_positions"] == 648
    assert high["two_box_continuous_values_used"] == 4 * 648
    for row in cases:
        assert row["two_box_thresholds_prepared"] == 4 * row["positive_hat_DP"]["mesh_positions"]
        for query in row["queries"]:
            iv = query["continuous_integral"]
            assert F(iv["upper"]) - F(iv["lower"]) < F(1, 500)
    witness = cert["synthetic_negative_witness"]
    assert witness["depth"] == 8 and witness["child_signed_integral_queries"] == 16
    assert witness["integer_witness"] == 1159
    assert abs(witness["integer_witness"] - 1160) - 80 == -79
    assert F(witness["exact_g_at_witness"]) < F(witness["required_strict_upper"])
    assert witness["conditional_mass_divisions"] == 0
    B, L, C = map(F, witness["B_L_C"])
    assert B >= 8 * L * C
    previous = -B
    for row in witness["trace"]:
        level = row["level"]
        epsilon = F(row["required_absolute_width"])
        assert epsilon == B / (8 * (witness["depth"] + 1) * 2**level)
        propagated = F(row["scaled_integral_propagated_upper"])
        assert propagated == previous + 2**level * epsilon
        previous = propagated
    assert previous < -7 * B / 8
    assert cert["frozen_main_program_executions"] == 0
    assert cert["frozen_files_rechecked_unchanged"]
    result = {
        "status": "PASS_AUTHOR_EXACT_AND_TOY_CHECKS",
        "scope": "Independent integrated-hat formulas, naive convolution, seven constant/identity two-box queries, early precision rejection, saved-certificate consistency; no prime G replay",
        "independent_hat_cases": hat_cases,
        "independent_convolution_prefixes": len(kernels),
        "toy_queries": output,
        "precision_guard_before_new_integrator_or_exponential": True,
        "new_prime_sieves": 0,
        "new_G_queries": 0,
        "old_main_programs_executed": 0,
        "new_engine_sha256": sha256(engine_path.read_bytes()).hexdigest(),
        "saved_new_certificate_sha256": sha256(cert_path.read_bytes()).hexdigest(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "hat_cases": hat_cases,
                      "toy_queries": len(output), "new_prime_sieves": 0,
                      "certificate_sha256": sha256(args.output.read_bytes()).hexdigest()}))


if __name__ == "__main__":
    main()
