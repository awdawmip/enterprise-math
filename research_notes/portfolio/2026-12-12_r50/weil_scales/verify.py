"""Rational enclosures for L=151/50. Python 3.10+, standard library."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import factorial, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "weil_packet" / "verify.py"
SPEC = spec_from_file_location("weil_packet", SOURCE)
packet = module_from_spec(SPEC)
SPEC.loader.exec_module(packet)
base, S, log_bounds = packet.base, packet.S, packet.log_bounds
L, A, C = F(151, 50), packet.A, F(78, 25)
a, c = A-L, C-L
J = L+a+c
H, M, k, eps, B = packet.H, packet.M, packet.k, packet.eps, packet.B
N = 299_400_000_000
x0, lower, upper = F(11, 50), F(8, 25), F(137, 100)
T2, R2 = H*x0, F(2536, 100)
D0, delta, leakage = F(2537, 100), F(1, 10**12), F(1, 10**30)
tiny = F(1, 10**15)
e_lo, e_hi = F(27, 10), F(272, 100)


def bounds(x):
    assert x >= 1
    return log_bounds(x.numerator, x.denominator)


def large_schur():
    assert log_bounds(512)[1] < 2*C < log_bounds(513)[0]
    # Reuse the original integer search and the separate direct row check.
    base.A, base.R, base.D = C, R2, 8192
    shifts = []
    for p in range(2, 513):
        if any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        n = p
        while n <= 512:
            lo, hi = log_bounds(n)
            j = int(base.D*lo/(2*C))
            assert 0 <= j < base.D and base.D*hi < 2*C*(j+1)
            u = packet.upper(log_bounds(p)[1]*S*S/isqrt(n*S*S))
            assert F(u, S)**2*n >= log_bounds(p)[1]**2
            shifts.append((n, j, u))
            n *= p
    shifts.sort()
    w = base.find_weight(shifts)
    top = base.audit_weight(w, shifts)
    return dict(cells=base.D, shifts=len(shifts), upper_in_billionths=top,
                weight_sha256=sha256(base.serialize(w)).hexdigest())


def scalars():
    assert log_bounds(419)[1] < 2*L < log_bounds(420)[0]
    assert A == F(3031, 1000) and M == 130_350_000_000
    assert H == 3*10**12 and B == 44*10**9
    assert a == F(11, 1000) and c == F(1, 10) and J < 4
    assert bounds(e_lo)[1] < 1 < bounds(e_hi)[0]
    # Real-axis lower estimate on J_M(ax).
    y = a*H/M
    assert y < 1 and e_lo*y/2*(1-y*y/2) > lower
    # Angular projection at the larger scale.
    assert k == 10**6 and eps == F(1, 1000)
    assert N+k < (1-eps)*c*H
    eta = k/(c*H)
    assert eta < F(1, 100000) and 2*k*eta**2+c < 1
    assert (k-2)*(eps-eps**2/4) > 998
    assert 4*(2*k+1)*2*(N+k) < 10**19
    assert F(10**19, 2**1990) < F(1, 10**60)
    assert e_hi*c*H/(2*N) < upper and upper*x0 < F(1, 2)
    assert c*T2/(2*N) < F(1, 2) and M < N
    small_log = (2*M*bounds(1/(lower*x0))[1]
                 -2*N*bounds(1/(upper*x0))[0])
    assert small_log < -26_000_000_000
    assert log_bounds(4*(2*k+1)*(3*M)**2*10**30)[1] < 200
    # Gamma, pole, prime and unknown-zero estimates.
    assert bounds(7*T2/44)[0]-1/T2 > D0
    assert 4*C*3**4*F(2**40, factorial(40))**2 < F(1, 10**39)
    assert 72*J*3**4*H**2*F(2, 10**60) < tiny
    assert (1-delta)*D0-R2-F(1, 10**39)-16*J*3**4*delta-tiny > F(1, 1000)
    assert delta*(F(1, 500)-tiny)-(D0+7)*leakage > delta/1000
    cost = (2*L*B+2*M*bounds(H/(lower*B))[1]
            +bounds(2000*(3*M)**2/delta)[1])
    assert cost < 1_670_000_000_000
    return dict(radius=str(L), small_radius=str(A), large_radius=str(C),
                height=H, low_moments=M, high_moments=N, threshold=int(T2),
                log_lower_bound=-1_670_000_000_000)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    files = [Path(__file__).resolve(), SOURCE, packet.SOURCE]
    hashes = {str(f.relative_to(HERE.parent)): sha256(f.read_bytes()).hexdigest()
              for f in files}
    packet.scalars()
    small = packet.schur()
    print(json.dumps(dict(sha256=hashes, scalars=scalars(),
                          schur_small=small, schur_large=large_schur()), indent=2))
