"""Check RUP acceptance and adversarial expiry hints on finite sign-cube proofs."""
from array import array
from itertools import product
import json
from pathlib import Path
import subprocess
import tempfile


def cube(d):
    return [[i * sign for i, sign in enumerate(signs, 1)] for signs in product((-1, 1), repeat=d)]


def test(exe, folder):
    def run(clauses, proof, through=None):
        size = max(abs(x) for c in clauses for x in c)
        buf = array("i", [size, len(clauses), len(proof)])
        for c in clauses + proof:
            buf.extend(c)
            buf.append(0)
        cmd = [exe]
        if through is not None:
            path = folder / "hint.keep"
            path.write_text("".join(f"{i}\n" for i in through), encoding="ascii")
            cmd.append(path)
        proc = subprocess.run(cmd, input=buf.tobytes(), capture_output=True)
        if proc.returncode == 0 and proc.stdout == b"accepted\n":
            return True
        if proc.returncode == 1 and b"invalid clause or invalid proof" in proc.stderr:
            return False
        raise ValueError("checker error", proc)

    out = []
    for d in range(4, 9):
        start = cube(d)
        proof = [c for k in range(d - 1, -1, -1) for c in cube(k)]
        # Deleting the entire first level before its children prevents RUP.
        a = 1 << (d - 1)
        keep = [a + a // 2] * a + [0] * (len(proof) - a)
        short = [a] * a + [0] * (len(proof) - a)
        checks = [
            run(start, proof),
            run(start, proof, keep),
            not run(start, proof, short),
            not run(start, proof[a:]),
            not run(start[:-1], proof),
            not run(start, proof, keep[:-1]),
            not run(start, proof, keep + [0]),
            not run(start, proof, [len(proof) + 1] + keep[1:]),
            not run(start, proof, [0, 1] + keep[2:]),
        ]
        if not all(checks):
            raise ValueError("unexpected result", d, checks)
        out.append(dict(variables=d, initial=len(start), steps=len(proof),
                        positive=2, negative=len(checks)-2))
    return out


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        exe = folder / "checker"
        src = Path(__file__).with_name("rup16.cc")
        subprocess.run(["c++", "-std=c++17", "-O2", src, "-o", exe], check=True)
        print(json.dumps(test(exe, folder), indent=2, sort_keys=True))
