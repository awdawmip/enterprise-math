#!/usr/bin/env python3
"""Replay six new certificates against immutable, hash-bound predecessors.

No old main program is executed. The old interval helper is imported by the
new Gram program; its initialization and the new finite source sieve are
explicitly charged in the output accounting.
"""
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
    ("gram/certify_gram_energy.py", "gram/gram_energy_certificate.json", True),
    ("arithmetic/certify_divisor_projection.py", "arithmetic/divisor_projection_certificate.json", False),
    ("height/crosscheck_divisor_projection.py", "height/divisor_projection_crosscheck.json", False),
    ("height/certify_height_constants.py", "height/height_constants_certificate.json", False),
    ("sampling/certify_witness_extraction.py", "sampling/witness_extraction_certificate.json", False),
    ("certify_background_inverse_constants.py", "background_inverse_certificate.json", False),
]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", type=Path,
                        default=here/"previous/riemann_density_tail_arbitrary_power_sampling_20261201")
    args = parser.parse_args()
    previous = args.previous.resolve()
    dependencies = json.loads((here/"REPLAY_DEPENDENCIES.json").read_bytes())
    verified = []
    for item in dependencies["files"]:
        raw = (previous/item["path"]).read_bytes()
        actual = digest(raw)
        require(actual == item["sha256"], "Frozen dependency changed: "+item["path"])
        verified.append({"path":item["path"],"sha256":actual,"status":"VERIFIED"})

    previous_r12 = previous/"previous/riemann_finite_height_sign_exception_counts_20261130"
    old_height = json.loads((previous_r12/"finite_height/finite_height_certificate.json").read_bytes())
    old_inputs = json.loads((previous_r12/"finite_height/finite_height_inputs.json").read_bytes())
    delta = F(old_height["delta_lower"]["rational"])
    require(delta == F(old_inputs["delta_lower"]), "Old delta mismatch")
    theta = next(v for v in old_inputs["stages"] if v["name"] == "large_theta_constant")
    epsilon = F(theta["theta_eta"])/F(theta["log_sqrt_x_lower"])**theta["theta_log_power"]
    require(epsilon == F(1,1280), "Old square error mismatch")

    comparisons = []
    certs = {}
    with tempfile.TemporaryDirectory(prefix="em-r15-replay-") as tmp:
        stage = Path(tmp)
        for generator, certificate, needs_previous in GENERATORS:
            source = here/generator
            target = stage/generator
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source,target)
            argv = [sys.executable,str(target)]
            if needs_previous:
                argv += ["--previous",str(previous)]
            proc = subprocess.run(argv,cwd=stage,capture_output=True,text=True)
            require(proc.returncode == 0,
                    "Generator failed: "+generator+"\n"+proc.stdout+"\n"+proc.stderr)
            saved = (here/certificate).read_bytes()
            generated = (stage/certificate).read_bytes()
            require(saved == generated,"Certificate differs: "+certificate)
            certs[certificate] = json.loads(generated)
            comparisons.append({
                "generator":generator,"generator_sha256":digest(source.read_bytes()),
                "certificate":certificate,"certificate_sha256":digest(generated),
                "comparison":"BYTE_EXACT",
            })
            print(json.dumps({"certificate":certificate,"comparison":"BYTE_EXACT"}),flush=True)

    gram = certs["gram/gram_energy_certificate.json"]
    require(gram["frozen_helper_sha256"] == dependencies["interval_helper_sha256"],"Helper binding")
    require(gram["prior_grid_certificate_sha256"] ==
            digest((previous/"sampling/arbitrary_power_grid_certificate.json").read_bytes()),"Grid binding")
    require(len(gram["rows"]) == 12,"Window count")
    for row in gram["rows"]:
        require(F(row["continuous_energy"]["lower"]) > 0,"Nonpositive finite energy")
        require(F(row["off_diagonal_ordered_pair_sum"]["upper"]) < 0,"Finite off diagonal sign")
    require(gram["checks"]["old_point_interval_overlaps"] == 80,"Saved-node overlap count")

    divisor = certs["arithmetic/divisor_projection_certificate.json"]
    independent = certs["height/divisor_projection_crosscheck.json"]
    independent_by_R = {v["R"]:v for v in independent["cases"]}
    shared = 0
    for row in divisor["cases"]:
        require(F(row["mean"]) == 1 and F(row["square_mean"]) == F(row["h_R"]),"Divisor identities")
        if row["R"] in independent_by_R:
            other = independent_by_R[row["R"]]
            for key in ["h_R","W_R","A_R"]:
                require(F(row[key]) == F(other[key]),"Independent divisor mismatch: "+key)
            shared += 1
    require(shared == 8,"Shared divisor cases")

    height = certs["height/height_constants_certificate.json"]
    for section in ["critical_log6","vinogradov_korobov"]:
        require(F(height[section]["high_segment_strict_lower"]["rational"]) > F(1,50),
                "Height margin")
    c6 = height["critical_log6"]
    payment_keys = ["main_density_payment","second_density_payment","baseline_payment",
                    "low_spectrum_payment","square_payment","background_payment"]
    require(delta-sum((F(c6[key]["rational"]) for key in payment_keys),F(0)) ==
            F(c6["high_segment_strict_lower"]["rational"]),"Height delta binding")
    require(F(c6["square_payment"]["rational"]) == 2*F(283,200)*epsilon,"Height epsilon binding")
    require(height["continuous_majorant_asymptotic"]["constant"] == "69480","Critical constant")

    inverse = certs["background_inverse_certificate.json"]
    require(inverse["background"]["K_bound_times_y"] == "1/2","Background coefficient")
    require(inverse["background"]["window_root_error_square_coefficient"] ==
            independent["root_error_square_constant"],"Root error coefficient binding")
    require(F(inverse["inverse_log6"]["forward_range_over_x_lower"]) == F(729,625),"Inverse ratio")

    witness = certs["sampling/witness_extraction_certificate.json"]
    require(witness["status"] == "PASS","Witness status")
    require(witness["witness_extraction"]["input_kind"] ==
            "SYNTHETIC_PIECEWISE_AFFINE_NOT_PRIME_G","Synthetic source boundary")

    result = {
        "schema":"EM_R15_UNIFIED_REPLAY_V1","status":"PASS",
        "frozen_dependency_count":len(verified),"frozen_dependencies":verified,
        "certificate_count":len(comparisons),"certificates":comparisons,
        "cross_branch_bindings":{
            "height_delta":"BOUND_TO_R12_FROZEN_INPUT",
            "square_epsilon":"1/1280",
            "finite_grid_point_overlaps":80,
            "shared_independently_derived_divisor_cases":shared,
            "background_window_root_error_square_coefficient":"7/96",
            "forward_inverse_range_ratio":"729/625",
        },
        "this_replay_execution_cost":{
            "new_original_G_source":gram["execution_accounting"],
            "divisor_projection":divisor["source_cost"],
            "independent_divisor_trial_factorizations":len(independent["cases"]),
            "independent_divisor_normal_equations":independent["matrix_equations_checked"],
            "old_main_programs_executed":0,
            "new_zeta_zero_evaluations":0,
            "note":"This unified replay is an additional actual execution beyond each saved certificate's initial generation.",
        },
        "scope":"Finite byte-exact replay and input bindings. Infinite-domain results rely on written proofs and cited theorems. Author-team checks are not an independent Review.",
    }
    (here/"REPLAY_RESULT.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":"PASS","certificates":len(comparisons),
                      "frozen_dependencies":len(verified)}),flush=True)


if __name__ == "__main__":
    main()
