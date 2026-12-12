#!/usr/bin/env python3
"""Reproduce the fixed R284 integer exclusion in a single process sequence."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from arithmetic import arithmetic
from finite import adjacent, small

HERE = Path(__file__).resolve().parent
KC = HERE.parents[2] / "portable_direct" / "R284KC_certificate.py"
KC_SHA = "c3ce1fb8f4056203d197bd2393ec0041abf257064208cdc66b37b0e57a34044c"


def cpp(name, temp, sanitize):
    output = temp / name
    flags = ["-O3"]
    if sanitize:
        flags = ["-O2", "-fsanitize=undefined", "-fno-sanitize-recover=all"]
    command = [os.environ.get("CXX", "g++"), "-std=c++17", "-Wall", "-Wextra",
               *flags, str(HERE / (name+".cpp")), "-o", str(output)]
    subprocess.run(command, check=True)
    return json.loads(subprocess.check_output([str(output)], text=True))


def main():
    if not __debug__:
        raise SystemExit("Assertions are required.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--sanitize", action="store_true", help="enable C++ UBSan")
    args = parser.parse_args()
    code = KC.read_bytes()
    assert hashlib.sha256(code).hexdigest() == KC_SHA
    kc = subprocess.check_output([sys.executable, "-I", "-c", code.decode("utf-8")], text=True)
    assert "d>=600" in kc
    report = {"KC": {"sha256": KC_SHA, "output": kc.strip().splitlines()}}
    report["arithmetic"] = arithmetic()

    low = small()
    assert [d for d, _ in low] == list(range(11, 81))
    report["small"] = {"d_range": [1, 80], "all_negative": [1, 10],
                       "brackets": len(low), "first": low[0], "last": low[-1]}
    endpoints, checks = adjacent()
    assert len(endpoints) == 5000-81
    encoded = ",".join(map(str, endpoints)).encode("ascii")
    report["adjacent"] = {"d_range": [81, 4999], "pairs": len(endpoints),
                          "checks": checks, "first": endpoints[0], "last": endpoints[-1],
                          "lower_endpoint_csv_sha256": hashlib.sha256(encoded).hexdigest()}
    with TemporaryDirectory() as folder:
        temp = Path(folder)
        report["strip"] = cpp("strip", temp, args.sanitize)
        cover = cpp("cover", temp, args.sanitize)
    assert cover["first_q"] == 4*5000**2//5
    assert cover["last_required_q"] == 4*800000**2//3 < cover["first_uncovered_q"]
    report["cover"] = cover
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
