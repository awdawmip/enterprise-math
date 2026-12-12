"""Integer and rational checks for the 239/80 Weil window, Python 3.10+."""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
# The base interval code gives rigorous log enclosures using 28 atanh terms.
sys.path.insert(0, str(HERE.parent / "weil"))
from importlib.util import module_from_spec, spec_from_file_location
SOURCE = HERE.parent / "weil" / "verify.py"
spec = spec_from_file_location("weil_base", SOURCE)
base = module_from_spec(spec)
spec.loader.exec_module(base)
S, log_bounds = base.S, base.log_bounds

L, A = F(239, 80), F(3031, 1000)
a = A-L
H, M, k = 3*10**12, 130_350_000_000, 10**6
eps, K, q = F(1, 1000), 32, 24
T = (1-eps)*M/A
R, D = F(566, 25), 16384
B = 44_000_000_000
delta, v0 = F(1, 10**65), F(7, 100000)


def upper(t):
    return -(-t.numerator//t.denominator)


def translations():
    assert log_bounds(429)[1] < 2*A < log_bounds(430)[0]
    assert log_bounds(393)[1] < 2*L < log_bounds(394)[0]
    out = []
    for p in range(2, 430):
        if any(p % i == 0 for i in range(2, 1+isqrt(p))):
            continue
        n = p
        while n <= 429:
            lo, hi = log_bounds(n)
            j = int(D*lo/(2*A))
            assert 0 <= j < D and D*hi < 2*A*(j+1)
            u = upper(S*S*log_bounds(p)[1]/isqrt(n*S*S))
            assert F(u, S)**2*n >= log_bounds(p)[1]**2
            out.append((n, j, u))
            n *= p
    return sorted(out)


def potential(i):
    # Cell i has x/A in [2i/D-1, 2(i+1)/D-1]. Use the endpoint nearer 0.
    t = max(0, abs(2*i+1-D)-1)
    w = max(D*D-t*t, D*D//(K*K))
    assert D % K == 0
    return int(S*log_bounds(D*D, w)[0]/2)


def candidate(shifts, pot):
    w = [10**10]*D
    scale = int(R*S)
    assert scale == R*S
    for _ in range(35):
        forward = [max(x, y) for x, y in zip(w, w[1:])]+[w[-1]]
        backward = [w[0]]+forward[:-1]
        row = [(scale-v)*x for x, v in zip(w, pot)]
        for _, j, u in shifts:
            for i in range(D-j):
                row[i] += u*forward[i+j]
                row[i+j] += u*backward[i]
        w = [x//(2*scale) for x in row]
    return w


def schur():
    shifts = translations()
    pot = [potential(i) for i in range(D)]
    w = candidate(shifts, pot)
    assert all(x > 0 for x in w)

    def at(i):
        return w[i] if 0 <= i < D else 0

    top = 0
    for i in range(D):
        row = sum(u*(max(at(i+j), at(i+j+1))+max(at(i-j), at(i-j-1)))
                  for _, j, u in shifts) - pot[i]*w[i]
        assert R.denominator*row < R.numerator*S*w[i]
        top = max(top, -(-10**9*row//(S*w[i])))
    return dict(cells=D, shifts=len(shifts), upper_in_billionths=top,
                weight_sha256=sha256(repr(w).encode()).hexdigest())


def scalars():
    assert a == F(87, 2000)
    assert M+k < (1-eps)*a*H
    # Cutoff approximation on x=A cos(theta).
    tail = (2*factorial(q)*3**13*(8*K/eps**2)**q /
            ((q-1)*(M-1)**(q-1)))
    assert tail < F(1, 10**23)
    assert 2*A*T*K*tail**2 < F(1, 10**30)
    assert 2*A*3**4*F(2**40, factorial(40))**2 < F(1, 10**40)
    assert log_bounds(7*T.numerator, 44*T.denominator)[0]-1/T > F(22645, 1000)
    assert T < 5*10**10 and log_bounds(5*10**10, 6)[1] < 23
    assert log_bounds(K)[1] < 4
    assert log_bounds(500, 499)[1] < F(21, 10000)
    assert F(22645, 1000)-F(21, 10000)-F(1, 10**10)-R > F(1, 500)
    # The complex contour for the modulated angular projection.
    eta = k/(a*H)
    assert eta < F(1, 100000) and 2*k*eta**2+a < 1
    gain = (k-2)*(eps-eps**2/4)
    assert gain > 998
    assert 4*(2*k+1)*2*(M+k) < 10**19
    assert F(10**19, 2**1990) < F(1, 10**60)
    # Auxiliary sinc mixture and the remaining unknown-zero tail.
    s = a/M
    assert (1-s**2/4)**(-2) < (s*H)**2
    assert s*s*M < F(1, 8)
    assert F(1, 10**60)+2*M*delta < F(1, 10**50)
    assert 72*A*3**4*H**2*F(1, 10**50) < F(1, 10**15)
    assert F(1, 500)-F(1, 10**15) > F(1, 1000)
    # Lower bound for the mixture's total energy.
    t = s*B
    assert 0 < t < 1 and 1-(1-t*t/6+t**4/120)**2 > v0
    assert log_bounds(100000, 7)[1] < F(957, 100)
    assert log_bounds(2000*10**65)[1] < 160
    assert 2*L*B+F(957, 100)*M+160 < 1_520_000_000_000
    return dict(radius=str(L), enlarged=str(A), T=str(T), cutoff_degree=q,
                log_lower_bound=-1_520_000_000_000, height=H)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    files = [Path(__file__).resolve(), SOURCE]
    hashes = {str(f.relative_to(HERE.parent)): sha256(f.read_bytes()).hexdigest()
              for f in files}
    print(json.dumps(dict(sha256=hashes, scalars=scalars(), schur=schur()), indent=2))
