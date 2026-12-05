#!/usr/bin/env python3
"""Recompute the three new certificates against the complete frozen predecessor."""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


GENERATORS = [
    ("arithmetic/joint_wheel.py", "arithmetic/joint_wheel_certificate.json"),
    ("diagonal/period_statistics.py", "diagonal/period_statistics_certificate.json"),
    ("sampling/certify_three_box_positive_cubic.py", "sampling/three_box_positive_cubic_certificate.json"),
]
OLD16 = "previous/riemann_lattice_fifth_diagonal_gaussian_limits_20261203"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def phi(n):
    value, remaining, p = n, n, 2
    while p*p <= remaining:
        if remaining % p == 0:
            value -= value // p
            while remaining % p == 0:
                remaining //= p
        p += 1
    if remaining > 1:
        value -= value // remaining
    return value


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path,
                        default=here / "previous/riemann_composite_blocks_power_windows_two_box_20261203")
    args = parser.parse_args()
    previous = args.previous.resolve()
    dependencies = json.loads((here / "REPLAY_DEPENDENCIES.json").read_bytes())
    verified = []
    for item in dependencies["files"]:
        if digest((previous / item["path"]).read_bytes()) != item["sha256"]:
            raise ValueError("Frozen dependency changed: " + item["path"])
        verified.append(dict(item, status="VERIFIED"))
    certificates, comparisons = {}, []
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="em-r18-replay-") as tmp:
        for index, (generator, certificate) in enumerate(GENERATORS):
            output = Path(tmp) / (str(index) + ".json")
            argv = [sys.executable, "-B", str(here / generator),
                    "--previous", str(previous), "--output", str(output)]
            if generator.startswith("sampling/"):
                argv += ["--round16", str(previous / OLD16)]
            result = subprocess.run(argv, cwd=here, env=env, text=True, capture_output=True)
            if result.returncode:
                raise RuntimeError(generator + "\n" + result.stdout + "\n" + result.stderr)
            generated = output.read_bytes()
            if generated != (here / certificate).read_bytes():
                raise ValueError("Certificate byte mismatch: " + certificate)
            certificates[certificate] = json.loads(generated)
            comparisons.append({"generator": generator,
                                "generator_sha256": digest((here / generator).read_bytes()),
                                "certificate": certificate,
                                "certificate_sha256": digest(generated),
                                "comparison": "BYTE_EXACT"})
            print(json.dumps(comparisons[-1]), flush=True)

    joint = certificates["arithmetic/joint_wheel_certificate.json"]
    period = certificates["diagonal/period_statistics_certificate.json"]
    boxes = certificates["sampling/three_box_positive_cubic_certificate.json"]
    assert joint["status"] == period["status"] == "PASS_EXACT_RATIONAL"
    assert boxes["status"] == "PASS"
    period_rows = {(row["R"], row["W"]): row for row in period["rows"]}
    matched = 0
    for row in joint["rows"]:
        mean = sum((F(b)**2 * phi(int(q)) for q, b in row["coefficients"].items()), F(0))
        assert mean == F(period_rows[row["R"], row["W"]]["bad_square_period_mean"])
        matched += 1
    assert period["accepted_joint_module_sha256"] == digest((here / "arithmetic/joint_wheel.py").read_bytes())
    assert period["script_sha256"] == digest((here / "diagonal/period_statistics.py").read_bytes())
    assert period["proof_sha256"] == digest((here / "diagonal/ROUGH_SQUARE_MEAN_AND_RETAINED_DIAGONAL.md").read_bytes())
    assert boxes["script_sha256"] == digest((here / "sampling/certify_three_box_positive_cubic.py").read_bytes())
    assert boxes["engine_sha256"] == digest((here / "sampling/three_box_positive_cubic.py").read_bytes())
    assert boxes["frozen_main_program_executions"] == 0
    comparison = boxes["same_target_comparison"]
    assert comparison["all_four_intervals_strictly_narrower"]
    family = joint["polynomial_family"]
    assert max(map(F, family["squared_exponents"].values())) == F(-1, 16)
    result = {
        "schema": "EM_R18_UNIFIED_REPLAY_V1", "status": "PASS",
        "frozen_dependency_count": len(verified), "frozen_dependencies": verified,
        "certificate_count": len(comparisons), "certificates": comparisons,
        "cross_branch_bindings": {
            "joint_coefficients_to_period_square_means": matched,
            "diagonal_accepted_joint_module": "BYTE_IDENTITY_VERIFIED",
            "diagonal_current_proof": "BYTE_IDENTITY_VERIFIED",
            "sampling_current_engine_and_generator": "BYTE_IDENTITY_VERIFIED",
            "polynomial_family_max_squared_exponent": "-1/16",
            "same_target_grid_positions": [comparison["round17_positions"], comparison["round18_positions"]],
            "same_target_thresholds": [comparison["round17_thresholds_prepared"], comparison["round18_thresholds_prepared"]],
            "all_four_actual_integral_intervals_narrower": True,
        },
        "this_replay_cost": {
            "new_generators_executed": 3, "archived_main_programs_executed": 0,
            "joint_arithmetic": joint["cost"], "period_statistics": period["cost"],
            "sampling": boxes["costs"],
        },
        "scope": "New finite certificates regenerated byte exactly with frozen inputs. Written asymptotic proofs and author checks retain their separately stated scope; no formal independent Review is asserted.",
    }
    (here / "REPLAY_RESULT.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "certificate_count": len(comparisons),
                      "frozen_dependency_count": len(verified), "cross_branch_bindings": matched,
                      "archived_main_programs_executed": 0}), flush=True)


if __name__ == "__main__":
    main()
