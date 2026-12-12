"""Cullen rank-nine certificate. Python 3.10+, python-flint and g++."""
from hashlib import sha256
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from finite import direct, roots, three, wz
from kernel import kernel
from quotients import singular


def check():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    files = ["finite.py", "kernel.py", "quotients.py", "saturate.cpp", "verify.py"]
    hashes = {name: sha256((HERE/name).read_bytes()).hexdigest() for name in files}
    cases = [(3, 8), (5, 5), (7, 4), (11, 3), (13, 3),
             (17, 2), (19, 2), (23, 2), (29, 2), (31, 2), (37, 2)]
    examples = [direct(p, d) for p, d in cases]
    return dict(sha256=hashes, wz=wz(), three=three(), kernel=kernel(),
                singular=[singular(p) for p in (3, 5, 7, 13)],
                direct=examples, roots=[roots(r) for r in examples[-2:]])


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
