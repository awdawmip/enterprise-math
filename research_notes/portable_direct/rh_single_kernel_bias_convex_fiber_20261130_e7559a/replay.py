#!/usr/bin/env python3
"""Replay five new round11 certificates against fixed predecessor inputs."""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--previous", type=Path,
        default=ROOT / "previous/riemann_harmonic_bridges_sparse_anchors_20261129",
    )
    args = parser.parse_args()
    previous = args.previous.resolve()
    dependencies = json.loads((ROOT / "DEPENDENCIES.json").read_text())
    for entry in dependencies["pinned_input_files"]:
        path = previous / entry["path_in_previous"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"], path
    with tempfile.TemporaryDirectory(prefix="em-r11-replay-") as directory:
        temporary = Path(directory)
        commands = [
            ("dyadic_spectral/certify_dyadic_spectral.py", ["--check"], None),
            ("laplace_deficit/verify_one_trapezoid.py", ["--check"], None),
            ("certify_prime_bias_constants.py",
             ["--previous", str(previous), "--output", str(temporary / "bias.json")],
             ("bias.json", "prime_bias_constants_certificate.json")),
            ("adaptive_energy/certify_convex_fiber.py",
             ["--previous", str(previous), "--output", str(temporary / "fiber.json")],
             ("fiber.json", "adaptive_energy/convex_fiber_certificate.json")),
            ("prime_trapezoid/certify_prime_trapezoids.py",
             ["--previous", str(previous), "--output", str(temporary / "primes.json")],
             ("primes.json", "prime_trapezoid/prime_trapezoid_certificate.json")),
        ]
        for script, arguments, comparison in commands:
            print("Running", script, flush=True)
            result = subprocess.run(
                [sys.executable, str(ROOT / script), *arguments],
                cwd=ROOT, text=True, capture_output=True, check=True,
            )
            if comparison is not None:
                actual, expected = comparison
                assert (temporary / actual).read_bytes() == (ROOT / expected).read_bytes(), expected
            print(result.stdout.strip(), flush=True)
            print("PASS: exact saved certificate reproduced", flush=True)
    print(
        f"PASS: five new certificates; {len(dependencies['pinned_input_files'])} "
        "pinned predecessor files; no archived certificate program main executed."
    )
    print("Imported archived interval primitives initialize log2; this cost is included.")


if __name__ == "__main__":
    main()
