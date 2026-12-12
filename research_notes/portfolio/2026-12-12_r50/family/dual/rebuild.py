"""Rebuild the nine plain JSONL streams or audit an existing copy without PySAT."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from check_dual import BASE, PARTS, ROOT, controls, name, report, verify_part


def segments(source, spec, stats):
    """Bind exact boundaries and the canonical numeric format, independently of RUP."""
    for segment in spec:
        h = sha256()
        size = 0
        for _ in range(segment["count"]):
            line = source.readline()
            row = json.loads(line)
            if (json.dumps(row, separators=(",", ":")) + "\n").encode("ascii") != line:
                raise ValueError("noncanonical JSONL")
            i, H, A, cuts, proof = row
            if type(i) is not int or any(type(x) is not int for x in H + A):
                raise ValueError("unexpected assignment")
            for kind, args in cuts:
                if kind != "cycle" or any(type(x) is not int for x in args):
                    raise ValueError("unexpected cut")
            if any(type(x) is not int or not x for clause in proof for x in clause):
                raise ValueError("unexpected literal")
            stats["cycle"] += len(cuts)
            stats["proof_clauses"] += len(proof)
            stats["literals"] += sum(map(len, proof))
            stats["rows"] += 1
            h.update(line)
            size += len(line)
        if size != segment["bytes"] or h.hexdigest() != segment["sha256"]:
            raise ValueError("segment mismatch")
        stats["parts"] += 1
        stats["bytes"] += size
    if source.read(1):
        raise ValueError("extra data")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    if not args.verify_only:
        args.directory.mkdir()
    manifest = json.loads((ROOT / "numeric_segments.json").read_bytes())
    if set(manifest["parts"]) != set(map(name, PARTS)):
        raise ValueError("wrong branch list")
    stats = Counter()
    results = {}
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "rup"
        subprocess.run(
            ["c++", "-std=c++17", "-O2", BASE / "rup.cc", "-o", exe], check=True,
        )
        controls(exe)
        for part in PARTS:
            key = name(part)
            path = args.directory / (key + ".jsonl")
            if not args.verify_only:
                with path.open("xb") as out:
                    subprocess.run(
                        [sys.executable, "-B", ROOT / "prove_dual.py", key],
                        stdout=out, check=True,
                    )
            with path.open("rb") as source:
                segments(source, manifest["parts"][key], stats)
                source.seek(0)
                results[key] = verify_part(exe, part, source)
            print(key, "verified", file=sys.stderr, flush=True)
    value = report(results)
    if stats != manifest["stats"] or value != json.loads((ROOT / "certificate.json").read_bytes()):
        raise ValueError("aggregate mismatch")
    print(json.dumps(value, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
