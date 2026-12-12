"""Regenerate all requested proofs, or independently check proofs already saved."""
import argparse
from array import array
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from endmodel import BASE, EndModel, PARTS
from check import controls


def replay(exe, path, part, model=EndModel, use_hints=False):
    p = model(part)
    digest = sha256()
    if array("i").itemsize != 4:
        raise ValueError("native int must have four bytes")
    with path.open("rb") as proof, tempfile.TemporaryFile() as binary:
        first = proof.readline()
        digest.update(first)
        cuts = json.loads(first)
        if type(cuts) != list:
            raise ValueError("bad cycle list")
        for c in cuts:
            if type(c) != list or not c or any(type(x) != int for x in c):
                raise ValueError("bad clause")
            if c not in p.cycle([-x for x in c[:-1]]):
                raise ValueError("unsupported cycle clause")
        m = len(p.clauses) + len(cuts)
        array("i", [p.top, m, 0]).tofile(binary)
        buffer = array("i")
        for c in p.clauses + cuts:
            buffer.extend(c)
            buffer.append(0)
        buffer.tofile(binary)
        buffer = array("i")
        steps = 0
        for line in proof:
            digest.update(line)
            nums = list(map(int, line.split()))
            if not nums or nums[-1] or any(not 1 <= abs(x) <= p.top for x in nums[:-1]):
                raise ValueError("invalid proof literal")
            buffer.extend(nums)
            steps += 1
            if len(buffer) >= 1_000_000:
                buffer.tofile(binary)
                buffer = array("i")
        buffer.tofile(binary)
        binary.seek(0)
        array("i", [p.top, m, steps]).tofile(binary)
        binary.seek(0)
        command = [exe]
        hints = path.with_suffix(".keep")
        if use_hints and hints.is_file():
            command.append(hints)
        run = subprocess.run(command, stdin=binary, capture_output=True, check=True)
        if run.stdout != b"accepted\n":
            raise ValueError("RUP failed", part, run)
    return dict(variables=p.top, initial=len(p.clauses), cycle_clauses=len(cuts),
                proof_clauses=steps, proof_sha256=digest.hexdigest())


def main(models=PARTS, model=EndModel, generator=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--save", type=Path, help="save each new proof in this directory")
    mode.add_argument("--read", type=Path, help="read existing proofs without a SAT library")
    parser.add_argument("--original", action="store_true", help="use the earlier RUP checker from eleven")
    parser.add_argument("--keep-all", action="store_true", help="ignore any optional .keep file")
    parser.add_argument("parts", nargs="*", help=", ".join(models))
    args = parser.parse_args()
    parts = args.parts or models
    if not set(parts) <= set(models) or len(parts) != len(set(parts)):
        parser.error("unknown or duplicate part")
    report = {}
    with tempfile.TemporaryDirectory() as tmp:
        folder = args.read or args.save or Path(tmp)
        if args.save:
            folder.mkdir(parents=True, exist_ok=True)
        exe = Path(tmp) / "rup"
        checker = BASE / "rup.cc" if args.original else Path(__file__).with_name("rup16.cc")
        subprocess.run(["c++", "-std=c++17", "-O2", checker, "-o", exe], check=True)
        controls(exe)
        for part in parts:
            path = folder / f"proof-{part}.rup"
            if not args.read:
                source = generator or Path(__file__).with_name("produce16.py")
                subprocess.run([sys.executable, "-B", source, part, path], check=True)
            report[part] = replay(exe, path, part, model, not args.keep_all and not args.original)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
