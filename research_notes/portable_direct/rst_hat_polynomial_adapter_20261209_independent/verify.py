#!/usr/bin/env python3
"""Independent polynomial-product adapter for the frozen R17 positive-hat convolution.

Author check for RS-RST-FINITE-RATIONAL-CERTIFICATES-20261204 (optional
box-kernel backend).  This verifier is decoupled from any candidate searcher:
it takes only frozen real widths and rebuilds every integer coefficient.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SAMPLING = ROOT / "research_notes" / "portable_direct" / "rh_composite_blocks_power_windows_two_box_20261203_e7559a" / "sampling"
WORK = Path(os.environ.get("RST_HAT_WORK", str(HERE / ".work")))
WORK.mkdir(exist_ok=True)

EXPECTED = {
    "two_box_hat.py": "cc57df0dfcc477c73b92f127e386447c71ab17e266ea6433fe2758e9f45c7633",
    "certify_two_box_hat_integrals.py": "71844b4ac74dcefa3eec87b837acf40bf549351337364955188d818b690c038e",
    "two_box_hat_certificate.json": "f51a70cac880ea4144ac31a360cf910d810ea3558d4423ad7944624be8337ee4",
}
HASHES = {}
for name, expected in EXPECTED.items():
    raw = (SAMPLING / name).read_bytes()
    digest = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
    HASHES[name] = {"bytes": len(raw), "sha256": digest, "matches_frozen": digest == expected}
    (WORK / name).write_bytes(raw)

spec = importlib.util.spec_from_file_location("frozen_two_box_hat", WORK / "two_box_hat.py")
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
CERT = json.loads((WORK / "two_box_hat_certificate.json").read_text(encoding="utf-8"))


def polymul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


cases = []
for case in CERT["actual_prime_G_cases"]:
    J, y = case["J"], case["y"]
    widths = [F(w) for w in case["rational_tail_widths"]]
    delta = F(case["delta"])
    kernels = [engine.hat_kernel(q, delta) for q in widths]
    counts, denom, stats = engine.convolve_hats(kernels)

    coeffs = [1]
    polynomial_updates = 0
    for kernel in kernels:
        coeffs = polymul(coeffs, kernel["integers"])
        polynomial_updates += len(coeffs)

    mass = sum(coeffs)
    mean = delta * F(sum(i * c for i, c in enumerate(coeffs)), denom)
    second = delta * delta * F(sum(i * i * c for i, c in enumerate(coeffs)), denom)
    expected_mean = sum((q / 2 for q in widths), F(0))
    expected_second = sum((q * q / 12 + k["variance_error"]
                           for q, k in zip(widths, kernels)), F(0))
    recorded = case["positive_hat_DP"]
    cases.append({
        "J": J, "y": y, "widths": len(widths),
        "mesh_positions": len(counts),
        "recorded_mesh_positions": recorded["mesh_positions"],
        "denominator_bits": denom.bit_length(),
        "recorded_normalizer_bits": recorded["normalizing_integer_bits"],
        "engine_coefficient_updates": stats["coefficient_updates"],
        "recorded_coefficient_updates": recorded["coefficient_updates"],
        "polynomial_coefficient_updates": polynomial_updates,
        "max_coefficient_bits": max(abs(c) for c in coeffs).bit_length(),
        "coefficients_equal": coeffs == counts,
        "mass_equal": mass == denom,
        "mean_equal": mean == expected_mean,
        "second_moment_equal": second == expected_second + expected_mean ** 2,
        "coefficient_sha256": hashlib.sha256(
            ("\n".join(map(str, coeffs)) + "\n").encode()).hexdigest(),
    })

checks = {
    "frozen_engine_hash": HASHES["two_box_hat.py"]["matches_frozen"],
    "frozen_replay_hash": HASHES["certify_two_box_hat_integrals.py"]["matches_frozen"],
    "frozen_certificate_hash": HASHES["two_box_hat_certificate.json"]["matches_frozen"],
    "three_real_cases": len(cases) == 3,
    "width_count_matches_J_minus_2": all(c["widths"] == c["J"] - 2 for c in cases),
    "polynomial_equals_native_convolution": all(c["coefficients_equal"] for c in cases),
    "mass_mean_second_ok": all(
        c["mass_equal"] and c["mean_equal"] and c["second_moment_equal"] for c in cases),
    "stats_match_published_certificate": all(
        c["mesh_positions"] == c["recorded_mesh_positions"]
        and c["denominator_bits"] == c["recorded_normalizer_bits"]
        and c["engine_coefficient_updates"] == c["recorded_coefficient_updates"]
        for c in cases),
    "no_false_speedup_claim": all(
        c["polynomial_coefficient_updates"] >= c["engine_coefficient_updates"] for c in cases),
}

print("frozen source hashes:", {k: v["matches_frozen"] for k, v in HASHES.items()})
for c in cases:
    print(f"  J={c['J']:>2} y={c['y']:>3}: mesh={c['mesh_positions']:>3} "
          f"coeff_equal={c['coefficients_equal']} mass/mean/second="
          f"{c['mass_equal'] and c['mean_equal'] and c['second_moment_equal']} "
          f"engine_updates={c['engine_coefficient_updates']:>5} "
          f"poly_updates={c['polynomial_coefficient_updates']:>5} "
          f"denom_bits={c['denominator_bits']}")
for name, ok in checks.items():
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")

payload = {
    "schema": "EM_RST_HAT_POLYNOMIAL_ADAPTER_V1",
    "task": "RS-RST-FINITE-RATIONAL-CERTIFICATES-20261204",
    "role": "INDEPENDENT_AUTHOR_CHECK_NOT_FORMAL_RESULT",
    "source_hashes": HASHES,
    "cases": cases,
    "checks": checks,
    "all_passed": all(checks.values()),
}
(HERE / "verification_output.json").write_text(
    json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
raise SystemExit(0 if all(checks.values()) else 1)
