"""Rational enclosure for the fourfold transform and a polynomial identity."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "weil" / "verify.py"
spec = spec_from_file_location("weil_log", SOURCE)
base = module_from_spec(spec)
spec.loader.exec_module(base)
log = base.log_bounds
S = base.S


def floor(y):
    return y.numerator//y.denominator


def ceil(y):
    return -floor(-y)


def pi_lower():
    # Machin: truncate atan(1/5) after a negative term, atan(1/239) above.
    x = sum(F((-1)**i, (2*i+1)*5**(2*i+1)) for i in range(6))
    assert 16*x-F(4, 239) > F(314159, 100000)
    return log(314159, 100000)[0]


def transform_bound():
    # gamma_E <= H_n-log n-1/(2(n+1))
    n = 1024
    gam = (F(sum(-(-S//j) for j in range(1, n+1)), S)
           - log(n)[0] - F(1, 2*(n+1)))
    # eta(2) ends with a positive term, eta'(2) with a negative one.
    eta, prime = 0, 0
    for j in range(1, 2050):
        sign = 1 if j % 2 else -1
        eta += ceil(F(S*sign, j*j))
        value = log(j)[1 if sign == 1 else 0]
        prime += floor(value*(-sign)*S/(j*j))
    assert 0 < prime < eta
    diff = (1+F(4, 3)*gam-F(4, 3)*log(2)[0]
            -F(2, 3)*pi_lower()-F(2, 3)*F(prime, eta))
    assert 0 < diff < F(16, 100000)
    assert log(20)[1] < 3
    upper = F(21, 20)**4*diff/2
    assert upper < F(1, 10000)
    return dict(precision=S, euler_upper_ppt=ceil(gam*10**12),
                eta_upper_ppt=ceil(F(eta*10**12, S)),
                eta_prime_lower_ppt=floor(F(prime*10**12, S)),
                diff_upper_ppt=ceil(diff*10**12),
                sum_upper_ppt=ceil(upper*10**12))


def splines():
    # On each integer cell, check h=g*g before multiplying by exp(-7x/2).
    # Four interior samples suffice for a polynomial of degree at most three.
    def tent(x):
        return max(F(0), min(x, 2-x))

    def conv(x):
        cuts = sorted(set([F(0), F(1), F(2), x, x-1, x-2]))
        total = F(0)
        for s, t in zip(cuts, cuts[1:]):
            mid = (s+t)/2
            total += (t-s)*(tent(s)*tent(x-s)
                            +4*tent(mid)*tent(x-mid)+tent(t)*tent(x-t))/6
        return total

    for j in range(4):
        for i in range(1, 5):
            x = j+F(i, 5)
            val = sum((-1)**k*comb(4, k)*max(F(0), x-k)**3
                      for k in range(5))/6
            assert 0 < conv(x) == val
    return dict(cells=4, points=16, degree=3)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    files = [Path(__file__).resolve(), SOURCE]
    hashes = {str(f.relative_to(HERE.parent)): sha256(f.read_bytes()).hexdigest()
              for f in files}
    print(json.dumps(dict(sha256=hashes, splines=splines(),
                          analytic=transform_bound()), indent=2))
