"""Exact scalar and arithmetic checks for a conditional local zero estimate."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "weil" / "verify.py"
spec = spec_from_file_location("weil_log", SOURCE)
base = module_from_spec(spec)
spec.loader.exec_module(base)
log = base.log_bounds


def bounds(x):
    return log(x.numerator, x.denominator)


def check():
    # Zero-count constants.
    assert log(2)[1]/4 + (log(2)[1]+1)/2 < F(11, 10)
    assert log(3)[0] > 1
    # Machin's identity, with the alternating arctangent bound.
    assert 16*(F(1, 5)-F(1, 375))-F(4, 239) > F(314, 100)
    assert 3*F(314, 100)/4 - F(1, 9) > F(20, 9)
    assert 1+F(1, 2)+F(11, 10)+F(1, 2)-F(1, 2) < 3
    # Circle separation and distance to the analytic window.
    r = F(3, 8)**2
    assert r/(6-r) < F(3, 100)
    assert log(22, 8)[0] > 1
    assert log(1056)[1] < 7 and 1056 == 2*3*8*22
    assert log(129, 100)[0] > F(1, 4)
    assert 2*F(129, 100)/(8*F(97, 100)) < F(1, 3)
    assert F(4+8**2, 8**2)*64 == 68
    # Sinc smoothing and the derivative bound.
    assert log(272, 100)[0] > 1 and log(27, 10)[1] < 1
    assert (F(272, 100)+F(10, 27))/2 < F(31, 20)
    assert 8*F(31, 20)**2 < 20
    assert F(1, 2)+log(2)[1] < 2
    assert log(2)[1]+2*log(8)[1]+1 < 8
    assert 40**2 < 4*8**3
    assert F(5, 6)**2 > F(2, 3)
    assert F(3, 2)*(7+2+20) < 44
    # Reduction to the uniform inequality, then the iteration.
    d0 = F(239, 100)
    assert log(11)[0] > d0 and 9*(3/d0+F(1, 2)) < 16
    assert 1+bounds(68*(3+d0/2))[1]/2 < 2*d0
    assert 7*16+2 <= 120 and 7*9+44+2 <= 120
    assert 16*log(8)[1] < 2*44
    assert 2-F(120, 128)-F(88, 256) > F(44, 64)
    assert 2 < F(27, 10) and log(2)[0] > F(1, 2)
    assert F(27, 10)**4 > 50
    assert 3+4*4 < F(27, 10)**4 and 2*50**3 < 2**50


def sample(t):
    # A sufficient radius if nonnegativity is to imply defect < 10^-10.
    lo, hi = log(22+2*t)
    b = bounds(lo)[0]
    req = max(128*hi, 256*hi*10*log(10)[1]/b)
    radius = int(req)+1
    assert radius >= 128*hi and radius*b > 256*hi*10*log(10)[1]
    return dict(height_bound=t, hypothetical_sufficient_radius=radius,
                defect_less_than="1/10000000000")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check()
    files = [Path(__file__).resolve(), SOURCE]
    hashes = {str(f.relative_to(HERE.parent)): sha256(f.read_bytes()).hexdigest()
              for f in files}
    print(json.dumps(dict(sha256=hashes, scalars="pass",
                          hypothetical=[sample(10**k) for k in (13, 30, 100)]),
                     indent=2))
