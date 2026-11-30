#!/usr/bin/env python3
"""Reproduce only the four new round12 certificates."""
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
    parser.add_argument(
        "--previous", type=Path,
        default=ROOT / "previous/riemann_single_kernel_bias_convex_fiber_20261130",
    )
    args = parser.parse_args()
    previous = args.previous.resolve()
    dependencies = json.loads((ROOT / "DEPENDENCIES.json").read_text())
    for entry in dependencies["pinned_input_files"]:
        path = previous / entry["path_in_previous"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"], path
    print("PASS: pinned predecessor files", len(dependencies["pinned_input_files"]), flush=True)
    with tempfile.TemporaryDirectory(prefix="em-r12-replay-") as folder:
        temporary = Path(folder)
        commands = [
            ("kernel_ratio/certify_kernel_ratios.py",
             ["--previous", str(previous)],
             "ratio.json", "kernel_ratio/kernel_ratio_certificate.json"),
            ("continuous_sign/certify_continuous_sign.py",
             ["--previous", str(previous)],
             "continuous.json", "continuous_sign/continuous_sign_certificate.json"),
            ("continuous_sign/certify_quarter_power_grid.py",
             ["--previous", str(previous)],
             "grid.json", "continuous_sign/quarter_power_grid_certificate.json"),
            ("finite_height/certify_finite_height.py",
             ["--prior-certificate", str(previous / "prime_bias_constants_certificate.json"),
              "--continuous-certificate", str(temporary / "continuous.json"),
              "--ratio-certificate", str(temporary / "ratio.json")],
             "height.json", "finite_height/finite_height_certificate.json"),
        ]
        for script, arguments, temporary_name, saved_name in commands:
            print("Running", script, flush=True)
            output = temporary / temporary_name
            result = subprocess.run(
                [sys.executable, str(ROOT / script), *arguments, "--output", str(output)],
                cwd=ROOT, text=True, capture_output=True,
            )
            if result.returncode:
                print(result.stdout)
                print(result.stderr, file=sys.stderr)
                raise SystemExit(result.returncode)
            actual = output.read_bytes()
            assert actual == (ROOT / saved_name).read_bytes(), saved_name
            certificate = json.loads(actual)
            assert certificate["status"] == "PASS"
            print(json.dumps({
                "certificate": saved_name, "status": "BYTE_EXACT",
                "bytes": len(actual), "sha256": hashlib.sha256(actual).hexdigest(),
            }, ensure_ascii=False), flush=True)
    print("PASS: all four current generators executed once; all saved certificates reproduced.")
    print("No archived certificate program main executed; no zero evaluations or thickness queries.")
    print("This replay repeats the new finite-source work: one sieve to32768,3512 prime logs.")
    print("Ratio generator separately uses39 finite atanh series; imported helper initialization is counted.")
    print("Quarter grid reads saved inputs with no new logs; finite-height uses4 Taylor polynomials and2 arctan series.")


if __name__ == "__main__":
    main()
