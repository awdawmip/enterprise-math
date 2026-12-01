#!/usr/bin/env python3
"""Replay this research increment against its frozen predecessor.

The three new certificate generators run in a temporary directory. Old source
certificates are read and hash-bound, never regenerated. Mathematical proofs
and external theorems retain their written scope; this is exact finite replay.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_json(path: Path) -> dict:
    return json.loads(path.read_text())


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def frozen_dependencies(previous: Path, manifest: dict) -> tuple[dict, list[dict]]:
    loaded = {}
    checked = []
    for entry in manifest["files"]:
        raw = (previous / entry["path"]).read_bytes()
        actual = digest(raw)
        require(actual == entry["sha256"], f"Frozen input changed: {entry['path']}")
        loaded[entry["path"]] = json.loads(raw) if entry["path"].endswith(".json") else raw.decode()
        checked.append({"path": entry["path"], "sha256": actual, "status": "VERIFIED"})
    return loaded, checked


def execute_generator(argv: list[str], cwd: Path) -> None:
    result = subprocess.run(argv, cwd=cwd, capture_output=True, text=True)
    if result.returncode:
        # Diagnostics may include a local temporary path; the persistent result
        # contains only deterministic relative labels and successful checks.
        raise RuntimeError(f"Generator failed ({Path(argv[1]).name}):\n{result.stdout}\n{result.stderr}")


def compare_certificate(base: Path, stage: Path, generator: str, certificate: str) -> tuple[dict, dict]:
    saved = (base / certificate).read_bytes()
    generated = (stage / certificate).read_bytes()
    require(generated == saved, f"Certificate mismatch: {certificate}")
    return json.loads(generated), {
        "generator": generator,
        "generator_sha256": digest((base / generator).read_bytes()),
        "certificate": certificate,
        "certificate_sha256": digest(generated),
        "comparison": "BYTE_EXACT",
    }


def check_density_bindings(module: dict, density: dict, old_cert: dict, old_inputs: dict) -> dict:
    old_stage = next(s for s in old_cert["stages"] if s["name"] == "large_theta_constant")
    old_input_stage = next(s for s in old_inputs["stages"] if s["name"] == "large_theta_constant")
    epsilon = F(old_input_stage["theta_eta"]) / F(old_input_stage["log_sqrt_x_lower"]) ** old_input_stage["theta_log_power"]
    require(epsilon == F(old_stage["epsilon_upper"]["rational"]) == F(1, 1280), "Inherited epsilon mismatch")
    H = old_inputs["verified_RH_height_used"]
    delta = F(old_cert["delta_lower"]["rational"])
    R = F(old_cert["zero_tail_upper_used"])
    require(module["H"] == int(density["H"]) == H == 3 * 10**12, "Density H mismatch")
    require(module["DELTA"] == F(density["delta_strict_lower"]) == delta == F(old_inputs["delta_lower"]), "Density DELTA mismatch")
    require(module["R"] == F(density["R_H_strict_upper"]) == R == F(old_inputs["zero_tail_upper"]), "Density R mismatch")
    require(F(old_cert["zero_tail_upper_derived"]["rational"]) < R, "Saved strict zero-tail inequality failed")
    sqrt2_upper = module["power_bounds"](2, F(1, 2))[1]
    outward = module["decimal_bound"]
    expected_square = outward(2 * sqrt2_upper * epsilon, upper=True)
    expected_low = outward(4 * sqrt2_upper * R, upper=True)
    sqrt_lower = old_input_stage["sqrt_x_lower"]
    expected_background = outward(F(2, sqrt_lower), upper=True)
    expected_names = [
        "KLN_body_sigma_0.9",
        "KLN_corrected_Ramare_1.5_twenty_layers",
        "KLN_Table1_twenty_layers",
        "KLN_Table1_uniform_18_6",
    ]
    require([c["name"] for c in density["cases"]] == expected_names, "Four-case density coverage changed")
    cases = []
    for case in density["cases"]:
        require(int(case["x_lower"]) == old_input_stage["x_lower"], "Density lower endpoint mismatch")
        require(case["square_error_upper"] == expected_square, "Density epsilon payment mismatch")
        require(case["low_recovery_error_upper"] == expected_low, "Density low-spectrum payment mismatch")
        require(case["background_error_upper"] == expected_background, "Density background payment mismatch")
        require(F(case["G_over_sqrt_x_lower"]) > F(case["required_strict_lower"]) == F(1, 50), "Density strict margin failed")
        require(case["proved"] is True, "Density generator did not report success")
        cases.append({
            "name": case["name"],
            "x_upper": case["x_upper"],
            "normalized_lower": case["G_over_sqrt_x_lower"],
            "inherited_payments": "MATCH",
        })
    return {
        "H": str(H),
        "delta": str(delta),
        "R_H_upper_used": str(R),
        "epsilon": str(epsilon),
        "sqrt_x_lower": str(sqrt_lower),
        "bindings": "MATCH_FROZEN_PREDECESSOR",
        "cases": cases,
    }


def exact_hat_crosscheck(sampling: dict, old_quarter: dict) -> dict:
    old_values = {}
    for row in old_quarter["rows"]:
        for node in row["nodes"]:
            interval = node["G"]
            value = (interval["denominator_power_of_10"], tuple(map(int, interval["integer_bounds"])))
            if node["n"] in old_values:
                require(old_values[node["n"]] == value, "Inconsistent saved original-G interval")
            old_values[node["n"]] = value
    hats = windows = 0
    rows_summary = []
    for grid in sampling["grids"]:
        for row in grid["rows"]:
            X, r = row["X"], row["r"]
            exact_weights = []
            energy_low = energy_high = F(0)
            for node in row["nodes"]:
                center = node["n"]
                weight = sum((F(r - abs(n - center), r * n * n)
                              for n in range(max(X, center-r), min(2*X, center+r)+1)), F(0))
                mu = node["mu"]
                mu_scale = 10 ** mu["denominator_power_of_10"]
                lo, hi = map(int, mu["integer_bounds"])
                require(F(lo, mu_scale) <= weight <= F(hi, mu_scale), "Exact hat weight outside saved enclosure")
                g = node["G"]
                g_digits = g["denominator_power_of_10"]
                g_bounds = tuple(map(int, g["integer_bounds"]))
                require((g_digits, g_bounds) == old_values[center], "Reused G interval changed")
                require(g_bounds[0] > 0, "Finite original-G interval is not strictly positive")
                g_scale = 10**g_digits
                energy_low += weight * F(g_bounds[0], g_scale)**2
                energy_high += weight * F(g_bounds[1], g_scale)**2
                exact_weights.append(weight)
                hats += 1
            require(sum(exact_weights) == sum((F(1, n*n) for n in range(X, 2*X+1)), F(0)), "Closed hat-mass identity failed")
            require(sum(mu * node["n"] for mu, node in zip(exact_weights, row["nodes"]))
                    == sum((F(1, n) for n in range(X, 2*X+1)), F(0)), "First-moment identity failed")
            energy = row["positive_node_energy"]
            e_scale = 10**energy["denominator_power_of_10"]
            e_lo, e_hi = map(int, energy["integer_bounds"])
            require(F(e_lo, e_scale) <= energy_low <= energy_high <= F(e_hi, e_scale), "Exact weighted-energy enclosure failed")
            require(row["negative_node_energy"]["integer_bounds"] == ["0", "0"], "Nonzero finite negative budget")
            windows += 1
        rows_summary.append({
            "alpha": grid["alpha"],
            "windows": grid["window_count"],
            "node_appearances": grid["node_appearances"],
            "distinct_reused_G_centers": grid["distinct_reused_G_centers"],
        })
    require((hats, windows) == (80, 24), "Unexpected finite-grid coverage")
    return {
        "exact_fraction_hat_enclosures": hats,
        "closed_window_mass_identities": windows,
        "first_moment_identities": windows,
        "exact_fraction_energy_enclosures": windows,
        "grids": rows_summary,
        "status": "PASS",
    }


def replay(base: Path, previous: Path) -> dict:
    manifest_path = base / "REPLAY_DEPENDENCIES.json"
    manifest = read_json(manifest_path)
    old, checked = frozen_dependencies(previous, manifest)
    old_cert = old["finite_height/finite_height_certificate.json"]
    old_inputs = old["finite_height/finite_height_inputs.json"]
    old_quarter = old["continuous_sign/quarter_power_grid_certificate.json"]
    require(old_cert["status"] == old_quarter["status"] == "PASS", "Predecessor certificate status is not PASS")
    require(old_cert["inputs_sha256"] == next(e["sha256"] for e in manifest["files"] if e["path"] == "finite_height/finite_height_inputs.json"), "Predecessor input binding mismatch")
    require(old_cert["conclusion"]["kernel_ratio"] == "2", "Wrong inherited kernel")
    comparisons = []
    with tempfile.TemporaryDirectory(prefix="em-fixed-kernel-replay-") as temp:
        stage = Path(temp)
        copies = [
            "sampling/certify_arbitrary_power_grids.py",
            "finite_tail/certify_reflected_tail.py",
            "finite_tail/reflected_tail_inputs.json",
            "exceptions/certify_density_tail.py",
        ]
        for relative in copies:
            target = stage / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(base / relative, target)
        execute_generator([
            sys.executable, str(stage / copies[0]),
            "--source", str(previous / "continuous_sign/quarter_power_grid_certificate.json"),
            "--output", str(stage / "sampling/arbitrary_power_grid_certificate.json"),
        ], stage)
        sampling, comparison = compare_certificate(base, stage, copies[0], "sampling/arbitrary_power_grid_certificate.json")
        comparisons.append(comparison)
        execute_generator([
            sys.executable, str(stage / copies[1]),
            "--prior-certificate", str(previous / "finite_height/finite_height_certificate.json"),
            "--inputs", str(stage / copies[2]),
            "--output", str(stage / "finite_tail/reflected_tail_certificate.json"),
        ], stage)
        reflected, comparison = compare_certificate(base, stage, copies[1], "finite_tail/reflected_tail_certificate.json")
        comparisons.append(comparison)
        execute_generator([sys.executable, str(stage / copies[3])], stage)
        density, comparison = compare_certificate(base, stage, copies[3], "exceptions/zero_density_tail_certificate.json")
        comparisons.append(comparison)
        # Load definitions only; run_name does not execute the guarded main.
        density_module = runpy.run_path(str(stage / copies[3]))
        density_bindings = check_density_bindings(density_module, density, old_cert, old_inputs)
        hats = exact_hat_crosscheck(sampling, old_quarter)
        require(sampling["source"]["sha256"] == checked[0]["sha256"], "Sampling source hash mismatch")
        require(F(reflected["delta_lower"]["rational"]) == F(old_cert["delta_lower"]["rational"]), "Reflection delta mismatch")
        require(reflected["prior_finite_height_certificate_sha256"] == checked[1]["sha256"], "Reflection source hash mismatch")
        reflected_inputs = read_json(stage / copies[2])
        require(reflected_inputs["verified_RH_height_used"] == old_inputs["verified_RH_height_used"], "Reflection H mismatch")
        require(reflected_inputs["verified_RH_height_published"] == old_inputs["verified_RH_height_published"], "Reflection published-height mismatch")
    return {
        "schema": "EM_FIXED_KERNEL_CONTINUATION_UNIFIED_REPLAY_V1",
        "status": "PASS",
        "dependencies_manifest_sha256": digest(manifest_path.read_bytes()),
        "previous_root_label": manifest["previous_root_label"],
        "frozen_dependencies": checked,
        "new_certificate_replays": comparisons,
        "density_input_bindings": density_bindings,
        "sampling_exact_fraction_crosscheck": hats,
        "reflection_input_bindings": {
            "H_and_published_height": "MATCH_FROZEN_PREDECESSOR",
            "delta": "MATCH_FROZEN_PREDECESSOR",
            "strict_normalized_lower": reflected["new_interval_normalized_lower_using_reflected_low_spectrum_bound"]["lower"],
        },
        "execution_accounting": {
            "new_certificate_generator_executions": 3,
            "new_density_cases": len(density["cases"]),
            "old_certificate_generator_executions": 0,
            "old_finite_source_program_executions": 0,
            "new_G_evaluations": 0,
            "new_prime_sieves": 0,
            "new_prime_logarithms": 0,
            "new_zeta_zero_evaluations": 0,
            "new_finite_constant_work": "Integer roots, rational tail payments, finite arctangent/exponential sums, and exact hat reweighting",
        },
        "scope": "Exact replay of three new finite certificates plus explicit inherited-constant bindings and independent Fraction hat calculations; written analytic proofs and external source theorems retain their stated scope",
        "formal_status": "Author-team reproducible verification; not independent Review or formal Result",
    }


def main() -> None:
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path, default=base / "previous/riemann_finite_height_sign_exception_counts_20261130")
    parser.add_argument("--output", type=Path, default=base / "REPLAY_RESULT.json")
    args = parser.parse_args()
    result = replay(base, args.previous.resolve())
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        "status": result["status"],
        "new_certificates": len(result["new_certificate_replays"]),
        "comparison": "BYTE_EXACT",
        "frozen_dependencies": len(result["frozen_dependencies"]),
        "fraction_hat_checks": result["sampling_exact_fraction_crosscheck"]["exact_fraction_hat_enclosures"],
        "fraction_window_checks": result["sampling_exact_fraction_crosscheck"]["closed_window_mass_identities"],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
