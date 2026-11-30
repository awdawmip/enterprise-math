#!/usr/bin/env python3
"""Reproduce the four new round13 certificates, without running archived mains."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--previous", type=Path,
                        default=ROOT / "previous/riemann_finite_height_sign_exception_counts_20261130")
    parser.add_argument("--output", type=Path, default=ROOT / "REPLAY_RESULT.json")
    args = parser.parse_args()
    previous = args.previous.resolve()
    dependencies = json.loads((ROOT / "DEPENDENCIES.json").read_text())
    verified = []
    for entry in dependencies["pinned_input_files"]:
        path = previous / entry["path_in_previous"]
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual == entry["sha256"], path
        verified.append({"path_in_previous": entry["path_in_previous"], "sha256": actual})
    print("PASS: five fixed predecessor identities", flush=True)
    rows = []
    with tempfile.TemporaryDirectory(prefix="em-r13-replay-") as folder:
        temporary = Path(folder)
        commands = [
            ("smooth_sampling/certify_positive_quadrature.py", [],
             "quadrature.json", "smooth_sampling/positive_quadrature_certificate.json"),
            ("finite_smoothing/certify_finite_smoothing.py", ["--previous", str(previous)],
             "finite.json", "finite_smoothing/finite_smoothing_certificate.json"),
            ("geometric_smoothing/certify_geometric_smoothing.py", ["--previous", str(previous)],
             "geometric.json", "geometric_smoothing/geometric_smoothing_certificate.json"),
            ("certify_finite_return_parameters.py", [],
             "return.json", "finite_return_certificate.json"),
        ]
        for script, arguments, temporary_name, saved_name in commands:
            output = temporary / temporary_name
            print("Running", script, flush=True)
            completed = subprocess.run(
                [sys.executable, str(ROOT / script), *arguments, "--output", str(output)],
                cwd=ROOT, text=True, capture_output=True,
            )
            if completed.returncode:
                print(completed.stdout)
                print(completed.stderr, file=sys.stderr)
                raise SystemExit(completed.returncode)
            actual = output.read_bytes()
            assert actual == (ROOT / saved_name).read_bytes(), saved_name
            row = {"certificate": saved_name, "status": "BYTE_EXACT",
                   "bytes": len(actual), "sha256": hashlib.sha256(actual).hexdigest()}
            rows.append(row)
            print(json.dumps(row, ensure_ascii=False), flush=True)
    result = {
        "schema": "EM_R13_UNIFIED_REPLAY_V1", "status": "PASS",
        "verified_predecessors": verified, "certificates": rows,
        "actual_additional_execution": {
            "current_generators": 4, "archived_main_programs": 0,
            "finite_prime_sieve_upper": 311, "finite_prime_logarithms": 64,
            "new_rational_box_logarithms": 4,
            "total_atanh_logarithm_calls_including_import_log2": 68,
            "terms_per_atanh_series": 100,
            "helper_import_harmonic_prefix_lengths": [256, 256],
            "helper_import_Bernoulli_max_order": 48,
            "exponential_calls_in_finite_source_calculation": 0,
            "zero_queries": 0, "thickness_queries": 0,
            "large_tail_Gauss_rules_generated": 0,
        },
        "scope": "Author byte-exact replay, not independent Review or an infinite-window arithmetic proof.",
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("PASS: four current certificates reproduced byte for byte; no archived main executed.")


if __name__ == "__main__":
    main()
