#!/usr/bin/env python3
"""Replay only the three Round 19 certificates using frozen predecessor files."""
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


OLD17 = "previous/riemann_composite_blocks_power_windows_two_box_20261203"
GENERATORS = [
    ("integer_diagonal.py", "integer_diagonal_certificate.json"),
    ("diagonal/certify_dickman_dispersion.py", "diagonal/dickman_dispersion_certificate.json"),
    ("sampling/certify_integral_negative_budget.py", "sampling/integral_negative_budget_certificate.json"),
]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path,
                        default=here / "previous/riemann_joint_wheel_period_mass_three_box_20261205")
    args = parser.parse_args()
    previous = args.previous.resolve()
    frozen = json.loads((here / "REPLAY_DEPENDENCIES.json").read_bytes())
    verified = []
    for item in frozen["files"]:
        if digest((previous / item["path"]).read_bytes()) != item["sha256"]:
            raise ValueError("Frozen dependency changed: " + item["path"])
        verified.append(dict(item, status="VERIFIED"))

    results, comparisons = {}, []
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="em-r19-replay-") as temporary:
        for index, (generator, certificate) in enumerate(GENERATORS):
            output = Path(temporary) / (str(index) + ".json")
            argv = [sys.executable, "-B", str(here / generator), "--output", str(output)]
            if not generator.startswith("diagonal/"):
                argv += ["--previous", str(previous)]
            if generator.startswith("sampling/"):
                argv += ["--round17", str(previous / OLD17)]
            execution = subprocess.run(argv, cwd=here, env=environment,
                                       capture_output=True, text=True)
            if execution.returncode:
                raise RuntimeError(generator + "\n" + execution.stdout + "\n" + execution.stderr)
            generated = output.read_bytes()
            if generated != (here / certificate).read_bytes():
                raise ValueError("Certificate byte mismatch: " + certificate)
            results[certificate] = json.loads(generated)
            comparisons.append({
                "generator": generator,
                "generator_sha256": digest((here / generator).read_bytes()),
                "certificate": certificate,
                "certificate_sha256": digest(generated),
                "comparison": "BYTE_EXACT",
            })
            print(json.dumps(comparisons[-1]), flush=True)

    integer = results["integer_diagonal_certificate.json"]
    dickman = results["diagonal/dickman_dispersion_certificate.json"]
    sampling = results["sampling/integral_negative_budget_certificate.json"]
    assert integer["status"] == "PASS_EXACT_INTERVAL"
    assert dickman["status"] == "PASS_INTEGER_INTERVAL"
    assert sampling["status"] == "PASS_EXACT_RATIONAL"
    assert integer["script_sha256"] == digest((here / "integer_diagonal.py").read_bytes())
    assert dickman["script_sha256"] == digest((here / "diagonal/certify_dickman_dispersion.py").read_bytes())
    assert dickman["proof_sha256"] == digest((here / "diagonal/PRIMORIAL_DICKMAN_DISPERSION.md").read_bytes())
    assert sampling["script_sha256"] == digest((here / "sampling/certify_integral_negative_budget.py").read_bytes())
    assert sampling["module_sha256"] == digest((here / "sampling/integral_negative_budget.py").read_bytes())

    negative_composite_rows = 0
    for row in integer["actual_bad_source_rows"]:
        assert F(row["bad_closed_energy"]) - F(row["bad_closed_diagonal"]) == F(row["bad_closed_off_diagonal"])
        assert F(row["bad_closed_off_diagonal"]) < 0
        negative_composite_rows += 1
    constant = dickman["constant"]
    constant_lower = F(int(constant["lower_numerator"]), int(constant["denominator"]))
    constant_upper = F(int(constant["upper_numerator"]), int(constant["denominator"]))
    assert F("0.38934248") < constant_lower < constant_upper < F("0.38934253")
    assert dickman["difference_moments_0_to_6"][4] == "7/2"
    assert dickman["difference_moments_0_to_6"][6] == "137/6"
    actual = sampling["actual_original_G"]
    assert actual["input_certificates"] == 12
    assert all(row["active_certificates"] == 0 for row in actual["threshold_results"])
    synthetic = sampling["saved_synthetic_negative_return"]
    deep = next(row for row in synthetic["threshold_results"] if F(row["threshold"]) == 60)
    assert deep["root_only_count_lower"] == 0 and deep["deep_integer_count_lower"] == 6
    assert F(deep["root_only_energy_lower"]) == 0 < F(deep["integer_shifted_negative_energy_lower"])
    assert sampling["large_coordinate_no_enumeration"]["integer_domain_enumerated_by_transfer"] == 0

    r, w = F(1, 2), F(1, 4)
    hard_powers = [3*r+2*w-2, 3*r+2*w-3, 5*r+3*w-4]
    assert hard_powers == [0, -1, F(-3, 4)]
    r, w = F(2, 3), F(1, 12)
    positive_powers = [4*r+3*w-3, 3*r+2*w-3, 5*r+3*w-4]
    assert positive_powers == [F(-1, 12), F(-5, 6), F(-5, 12)]
    r, w = F(3, 4), F(1, 16)
    assert 5*r+3*w-4 == F(-1, 16)
    assert 4*r+3*w-3 > 0  # This bad-block family is not a mixed-term family.

    proofs = [
        "INTEGER_DIAGONALS_AND_ORIGINAL_CORRELATIONS.md",
        "arithmetic/MIXED_CORRELATIONS_AND_FIRST_PRIMITIVE.md",
        "arithmetic/POSITIVE_WINDOWS_AND_SECOND_PRIMITIVE.md",
        "diagonal/PRIMORIAL_DICKMAN_DISPERSION.md",
        "sampling/CERTIFIED_INTEGRALS_TO_INTEGER_NEGATIVE_BUDGETS.md",
    ]
    proof_bindings = [{"path": path, "sha256": digest((here / path).read_bytes())} for path in proofs]
    result = {
        "schema": "EM_R19_UNIFIED_REPLAY_V1", "status": "PASS",
        "frozen_dependency_count": len(verified), "frozen_dependencies": verified,
        "certificate_count": len(comparisons), "certificates": comparisons,
        "proof_bindings": proof_bindings,
        "cross_branch_bindings": {
            "integer_actual_composite_energy_minus_diagonal_rows": negative_composite_rows,
            "dickman_current_proof_and_generator": "BYTE_IDENTITY_VERIFIED",
            "dickman_constant_strict_interval": ["0.38934248", "0.38934253"],
            "sampling_current_module_and_generator": "BYTE_IDENTITY_VERIFIED",
            "saved_actual_G_integral_records": 12,
            "actual_negative_G_claimed": False,
            "synthetic_depth60_root_only_and_combined_count": [0, 6],
            "hard_family_powers_first_with_log_minus2": [str(q) for q in hard_powers],
            "positive_window_family_powers": [str(q) for q in positive_powers],
            "closed_bad_block_family_max_squared_power": "-1/16",
            "bad_block_family_distinguished_from_mixed_term_family": True,
        },
        "this_replay_cost": {
            "new_main_programs_executed": 3, "archived_main_programs_executed": 0,
            "integer_diagonal": integer["cost"],
            "dickman_dispersion": dickman["cost"],
            "integral_postprocessing": sampling["costs"],
        },
        "scope": "Byte-exact replay of new finite certificates, with frozen computational and mathematical inputs. Written infinite-parameter proofs and author checks are separate evidence; no independent formal Review is claimed.",
    }
    (here / "REPLAY_RESULT.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status": "PASS", "certificate_count": len(comparisons),
                      "frozen_dependency_count": len(verified),
                      "archived_main_programs_executed": 0}), flush=True)


if __name__ == "__main__":
    main()
