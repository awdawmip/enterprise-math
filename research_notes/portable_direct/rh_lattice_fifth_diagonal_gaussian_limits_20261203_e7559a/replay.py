#!/usr/bin/env python3
"""Replay this round's four frozen certificates; never run an old main program."""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


GENERATORS = [
    ("arithmetic/certify_lattice_energy.py", "arithmetic/lattice_energy_certificate.json", True),
    ("gram/divisor_gram.py", "gram/divisor_gram_certificate.json", True),
    ("sampling/certify_positive_box_dp.py", "sampling/positive_box_dp_certificate.json", False),
    ("spectral/certify_gaussian_constants.py", "spectral/gaussian_packet_certificate.json", False),
]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path,
                        default=here / "previous/riemann_divisor_gram_critical_height_20261201")
    args = parser.parse_args()
    previous = args.previous.resolve()
    deps = json.loads((here / "REPLAY_DEPENDENCIES.json").read_bytes())
    verified = []
    for item in deps["files"]:
        raw = (previous / item["path"]).read_bytes()
        require(digest(raw) == item["sha256"], "Frozen dependency changed: " + item["path"])
        verified.append({"path": item["path"], "sha256": item["sha256"], "status": "VERIFIED"})

    certificates, comparisons = {}, []
    with tempfile.TemporaryDirectory(prefix="em-r16-replay-") as tmp:
        stage = Path(tmp)
        for source_name in [g[0] for g in GENERATORS] + ["arithmetic/sieve_lattice.py"]:
            target = stage / source_name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(here / source_name, target)
        for generator, certificate, needs_previous in GENERATORS:
            argv = [sys.executable, str(stage / generator)]
            if needs_previous:
                argv += ["--previous", str(previous)]
            process = subprocess.run(argv, cwd=stage, capture_output=True, text=True)
            require(process.returncode == 0,
                    "Generator failed: " + generator + "\n" + process.stdout + "\n" + process.stderr)
            generated = (stage / certificate).read_bytes()
            require(generated == (here / certificate).read_bytes(), "Certificate changed: " + certificate)
            certificates[certificate] = json.loads(generated)
            comparisons.append({"generator": generator,
                                "generator_sha256": digest((here / generator).read_bytes()),
                                "certificate": certificate,
                                "certificate_sha256": digest(generated), "comparison": "BYTE_EXACT"})
            print(json.dumps({"certificate": certificate, "comparison": "BYTE_EXACT"}), flush=True)

    lattice = certificates["arithmetic/lattice_energy_certificate.json"]
    gram = certificates["gram/divisor_gram_certificate.json"]
    boxes = certificates["sampling/positive_box_dp_certificate.json"]
    gaussian = certificates["spectral/gaussian_packet_certificate.json"]
    require(lattice["status"] == gaussian["status"] == "PASS_EXACT_RATIONAL", "Exact certificates")
    require(gram["status"] == boxes["status"] == "PASS", "Finite source certificates")
    for key, dep_name in [("interval_helper_sha256", deps["interval_helper_path"]),
                          ("divisor_sieve_sha256", "arithmetic/certify_divisor_projection.py"),
                          ("old_gram_certificate_sha256", "gram/gram_energy_certificate.json")]:
        require(gram["dependencies"][key] == digest((previous / dep_name).read_bytes()), key)
    require(len(gram["rows"]) == 12, "Twelve complete real windows")
    rational_rows = {row["R"]: row for row in lattice["cases"]}
    shared = 0
    for row in gram["rows"]:
        X, R = row["X"], row["R"]
        require(F(row["divisor_off_diagonal"]["upper"]) < 0, "Finite correlation sign")
        require(row["closed_integer_negative_count"] == 0, "Finite transformed integer signs")
        J = F(row["J_R"])
        fee = F(X + R**2, 8 * X**4) * J
        require(fee == F(row["large_sieve_squared_fee_upper"]), "Accurate J_R payment")
        if R in rational_rows:
            for key in ["W_R", "A_R", "J_R"]:
                require(F(row[key]) == F(rational_rows[R][key]), "Independent rational divisor binding")
            shared += 1
    require(gram["checks"]["old_energy_and_diagonal_overlaps"] == 24, "Predecessor energy overlaps")
    require(gram["checks"]["independent_scaled_background_endpoints"] == 24, "Independent backgrounds")
    require(gram["checks"]["large_sieve_old_fee_and_integer_fee_checks"] == 36, "Three complete fees")
    require(gram["checks"]["root_triangle_checks"] == 12, "Root-energy triangle checks")
    require(lattice["constants"]["coefficient_square_sum"] == "J_R/180", "Fourier square normalization")

    require(boxes["script_sha256"] == digest((here / "sampling/certify_positive_box_dp.py").read_bytes()),
            "Positive box script binding")
    require(gaussian["script_sha256"] == digest((here / "spectral/certify_gaussian_constants.py").read_bytes()),
            "Gaussian script binding")
    require(boxes["costs"]["independent_low_box_continuous_integrals"] == 8, "Independent box formulas")
    require(boxes["costs"]["high_box_subset_terms_generated"] == 0, "No high-box subset expansion")
    require(gaussian["symbolic_identities_checked"] == 4, "Gaussian exponent identities")
    require(gaussian["C_star_check"]["derived_absolute_a_mass_strict_upper"] == "4/5", "Spectral mass")
    require(gaussian["uniform_budget_constants"]["integer_cumulative_root_error_strict_upper"] == 264,
            "Integer cumulative error")
    require(gaussian["new_G_queries"] == gaussian["new_zeta_zero_queries"] == 0, "No observed spectral inputs")

    result = {
        "schema": "EM_R16_UNIFIED_REPLAY_V1", "status": "PASS",
        "frozen_dependency_count": len(verified), "frozen_dependencies": verified,
        "certificate_count": len(comparisons), "certificates": comparisons,
        "cross_branch_bindings": {
            "shared_divisor_R_cases_in_twelve_windows": shared,
            "large_sieve_normalization": "J_R/180 -> pi^2/80 < 1/8",
            "all_twelve_J_R_fees": "EXACT_RATIONAL_EQUALITY",
            "predecessor_energy_and_diagonal_overlaps": 24,
            "independent_scaled_integer_backgrounds": 24,
            "three_fee_comparisons": 36,
            "root_triangle_checks": 12,
            "low_box_continuous_formula_inclusions": 8,
            "gaussian_cumulative_integer_root_error": 264,
        },
        "this_replay_execution_cost": {
            "finite_divisor_Gram": gram["cost"],
            "rational_lattice": lattice["cost"],
            "positive_box_integration": boxes["costs"],
            "gaussian_constants": {
                "symbolic_identities": 4, "harmonic_number_terms": 100,
                "constant_log_series": 2, "positive_exp_polynomials": 2,
                "declared_non_zeta_Gram_models": 1,
            },
            "old_main_programs_executed": 0, "new_zeta_zero_evaluations": 0,
            "note": "This replay is one additional actual execution of each new generator; initial generation and any documented author checks are separate executions.",
        },
        "scope": "Finite byte-exact regeneration and input bindings. Infinite results rely on the written proofs and cited theorems. The witness test and spectral model are declared synthetic. No independent Formal Review or new formal Result.",
    }
    (here / "REPLAY_RESULT.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "certificates": len(comparisons),
                      "frozen_dependencies": len(verified), "shared_divisor_cases": shared}), flush=True)


if __name__ == "__main__":
    main()
