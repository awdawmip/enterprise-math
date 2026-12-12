"""Regenerate the integer Chebyshev contractions from the public recurrence."""
from hashlib import sha256
from math import comb, factorial
from fractions import Fraction
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("keep assertions enabled")

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "portable_direct/2026-11-30_r6_prefix1206_moment.cpp"
SRC_DIGEST = "45834e277216f907a79960e076bf896adfe1a8c14a0f6e7f698838e6185ab805"


def grouped(shift, n):
    """Slow small check using the full multinomial sums as polynomial convolutions."""
    r = [Fraction(1)]
    for s in shift:
        r = [sum(z / (factorial(j-k)*factorial(j-k+s))
                 for k, z in enumerate(r) if k <= j) for j in range(n+1)]
    f = [z*factorial(j)*factorial(j+sum(shift)) for j, z in enumerate(r)]
    assert all(x.denominator == 1 for x in f)
    return f


def low():
    # Use the degree recurrence rather than the differential equation.
    n = 7
    f = [1] + [0]*n
    g = [37, -2] + [0]*(n-1)
    for _ in range(1, n):
        f, g = g, [74*g[j] - (4*g[j-1] if j else 0) - 35**2*f[j]
                    for j in range(n+1)]
    ans = [Fraction(sum(g),g[0])]
    for h in range(4):
        ans.append(sum(Fraction(2*x,g[0]*(2*j+h+2)) for j,x in enumerate(g)))
    for q in range(3):
        m = grouped([0]*4 + [int(q>0),q], n+3)
        for r in range(1 if q else 4):
            ans.append(sum(x*m[j+r]/(g[0]*(j+q+1 if q else 1)) for j,x in enumerate(g)))
    return [int((x * 2**128)//1) for x in ans]


def generate():
    data = SOURCE.read_bytes()
    assert sha256(data).hexdigest() == SRC_DIGEST
    program = data.split(b"\nZ beta(")[0] + b"\n" + (HERE / "kernel.cpp").read_bytes()
    with TemporaryDirectory() as tmp:
        src = Path(tmp) / "kernel.cpp"
        cmd = Path(tmp) / "kernel"
        src.write_bytes(program)
        subprocess.run(["g++", "-std=c++17", "-O2", str(src), "-lgmpxx", "-lgmp",
                        "-o", str(cmd)], check=True)
        values = list(map(int,subprocess.check_output([str(cmd)]).split()))
    assert len(values) == 22 and values[:11] == low()
    return {"source_sha256": SRC_DIGEST, "program_sha256": sha256(program).hexdigest(),
            "small_check": values[:11], "n": 8000, "bits": 6500,
            "edge": values[11], "integrals": values[12:16], "observations": values[16:]}


if __name__ == "__main__":
    print(json.dumps(generate(), sort_keys=True, indent=2))
