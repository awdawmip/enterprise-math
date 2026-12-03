#!/usr/bin/env python3
"""Regenerate only the four new certificates against the frozen Round 16 package."""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


GENERATORS = [
    ("certify_summable_background.py", "summable_background_certificate.json"),
    ("arithmetic/certify_composite_blocks.py", "arithmetic/composite_blocks_certificate.json"),
    ("spectral/certify_power_window_parameters.py", "spectral/power_window_certificate.json"),
    ("sampling/certify_two_box_hat_integrals.py", "sampling/two_box_hat_certificate.json"),
]
SUPPORT = [
    "arithmetic/composite_blocks.py",
    "spectral/POWER_WINDOWS_DEEP_COUNTS_AND_ERROR_THRESHOLD.md",
    "spectral/TARGETED_GRAM_CERTIFICATE.md",
    "sampling/two_box_hat.py",
    "sampling/REPLAY_DEPENDENCIES.json",
]
OLD15 = "previous/riemann_divisor_gram_critical_height_20261201"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path,
                        default=here / "previous/riemann_lattice_fifth_diagonal_gaussian_limits_20261203")
    args = parser.parse_args()
    previous = args.previous.resolve()
    deps = json.loads((here / "REPLAY_DEPENDENCIES.json").read_bytes())
    verified = []
    for item in deps["files"]:
        require(digest((previous / item["path"]).read_bytes()) == item["sha256"],
                "Frozen dependency changed: " + item["path"])
        verified.append(dict(item, status="VERIFIED"))
    certificates, comparisons = {}, []
    with tempfile.TemporaryDirectory(prefix="em-r17-replay-") as tmp:
        stage = Path(tmp)
        for rel in [row[0] for row in GENERATORS] + SUPPORT:
            target = stage / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(here / rel, target)
        routes = stage / "dependency_routes"
        routes.mkdir()
        (routes / "research_round16").symlink_to(previous, target_is_directory=True)
        (routes / "research_round15").symlink_to(previous / OLD15, target_is_directory=True)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        for generator, certificate in GENERATORS:
            argv = [sys.executable, str(stage / generator)]
            if generator.startswith("spectral/"):
                argv += ["--dependency-root", str(routes)]
            else:
                argv += ["--previous", str(previous), "--output", str(stage / certificate)]
            proc = subprocess.run(argv, cwd=stage, env=env, capture_output=True, text=True)
            require(proc.returncode == 0,
                    "Generator failed: " + generator + "\n" + proc.stdout + "\n" + proc.stderr)
            generated = (stage / certificate).read_bytes()
            require(generated == (here / certificate).read_bytes(),
                    "Certificate changed: " + certificate)
            certificates[certificate] = json.loads(generated)
            comparisons.append({
                "generator": generator, "generator_sha256": digest((here / generator).read_bytes()),
                "certificate": certificate, "certificate_sha256": digest(generated),
                "comparison": "BYTE_EXACT",
            })
            print(json.dumps(comparisons[-1]), flush=True)

    summable = certificates["summable_background_certificate.json"]
    composite = certificates["arithmetic/composite_blocks_certificate.json"]
    power = certificates["spectral/power_window_certificate.json"]
    boxes = certificates["sampling/two_box_hat_certificate.json"]
    require(summable["status"] == composite["status"] == power["status"] == "PASS_EXACT_RATIONAL",
            "Exact certificate status")
    require(boxes["status"] == "PASS", "Two-box status")
    for path, expected in summable["dependencies"].items():
        require(digest((previous / path).read_bytes()) == expected, "Summable dependency: " + path)
    for key, path in [
        ("round16_sieve_lattice_sha256", "arithmetic/sieve_lattice.py"),
        ("round15_divisor_primitive_sha256", OLD15 + "/arithmetic/certify_divisor_projection.py"),
    ]:
        require(composite["dependencies"][key] == digest((previous / path).read_bytes()),
                "Composite dependency: " + key)
    for path, expected in power["fixed_dependency_sha256"].items():
        rel = (path.removeprefix("research_round16/") if path.startswith("research_round16/")
               else OLD15 + "/" + path.removeprefix("research_round15/"))
        require(digest((previous / rel).read_bytes()) == expected, "Power-window dependency: " + path)
    for name, expected in power["proof_sha256"].items():
        require(digest((here / "spectral" / name).read_bytes()) == expected, "Power-window proof: " + name)
    for certificate, key, path in [
        (summable, "script_sha256", "certify_summable_background.py"),
        (boxes, "script_sha256", "sampling/certify_two_box_hat_integrals.py"),
        (boxes, "engine_sha256", "sampling/two_box_hat.py"),
    ]:
        require(certificate[key] == digest((here / path).read_bytes()), "New source binding: " + path)

    old_lattice = json.loads((previous / "arithmetic/lattice_energy_certificate.json").read_bytes())
    old_cases = {row["R"]: row for row in old_lattice["cases"]}
    matched = 0
    for row in summable["families"]:
        if row["R"] in old_cases:
            for key in ("J_R", "W_R", "A_R"):
                require(F(row[key]) == F(old_cases[row["R"]][key]), "Frozen rational mass: " + key)
            matched += 1
    for row in composite["rows"]:
        E = F(row["actual_closed_integer_energy_exact"])
        D = F(row["actual_closed_integer_diagonal_exact"])
        C = F(row["actual_closed_integer_off_diagonal_exact"])
        require(E >= 0 and D >= 0 and C == E - D, "Complete composite Gram identity")
        require(max(C, 0) <= E <= F(row["closed_integer_squared_fee_upper"]),
                "Complete composite upper payment")
    require(F(7, 8) * F(10, 3)**2 == F(175, 18) < 10, "Universal wheel constant")
    require(power["parameter_cases"] == 74, "Power-window cases")
    require(power["target_schur_example"]["rational_vectors_checked"] == 121, "Schur checks")
    require(summable["cost"]["family_window_occurrences"] == 24, "Summable family windows")
    require(boxes["costs"]["independent_J2_continuous_reference_queries"] == 4
            and boxes["costs"]["independent_J3_continuous_reference_queries"] == 4,
            "Independent low-box references")
    require(boxes["costs"]["high_J_subset_terms_generated"] == 0, "No high-box subset expansion")
    require(boxes["frozen_main_program_executions"] == 0, "No predecessor main execution")
    for item in verified:
        require(digest((previous / item["path"]).read_bytes()) == item["sha256"],
                "Frozen dependency changed during replay: " + item["path"])

    result = {
        "schema": "EM_R17_UNIFIED_REPLAY_V1", "status": "PASS",
        "frozen_dependency_count": len(verified), "frozen_dependencies": verified,
        "certificate_count": len(comparisons), "certificates": comparisons,
        "cross_branch_bindings": {
            "summable_family_rows_matching_frozen_rational_masses": matched,
            "complete_composite_Gram_identities_and_upper_payments": len(composite["rows"]),
            "wheel_constant": "175/18 < 10",
            "power_window_parameter_cases": 74, "target_Schur_rational_vectors": 121,
            "two_box_independent_reference_inclusions": 8,
            "spectral_and_integer_fees": "Bound to the same unchanged Round 16 proofs and helpers",
        },
        "this_replay_execution_cost": {
            "summable_background": summable["cost"], "composite_blocks": composite["cost"],
            "two_box_integration": boxes["costs"],
            "power_windows": {
                "rational_parameter_cases": 74, "rational_Gram_vectors": 121,
                "new_prime_G_or_zero_queries": 0,
            },
            "old_main_programs_executed": 0, "new_zeta_zero_evaluations": 0,
            "note": "One additional execution of each new generator. Initial generation and documented author checks are separate.",
        },
        "scope": "Finite byte-exact regeneration and dependency binding. Infinite assertions rest on written proofs. Synthetic negative witness and rational Gram model are not actual prime G or zeta observations. No independent Formal Review or new formal Result.",
    }
    (here / "REPLAY_RESULT.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "certificates": len(comparisons),
                      "frozen_dependencies": len(verified), "frozen_mass_matches": matched}), flush=True)


if __name__ == "__main__":
    main()
