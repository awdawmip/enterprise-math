"""Finite arithmetic for the signed carry Gram estimates. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import prod
from pathlib import Path
import json


def require(value, where):
    if not value:
        raise ArithmeticError(where)


def anchors():
    items = {
        "rh_carry/shells.md": "e42273cd129a95e8cfb6db49beef25d9f9f1db398c243f3ae53057460a131999",
        "rh_carry/phase.md": "f23cb38daf82cba7b62e041f4474d2e66b635e8506415b69bea19a67c23eb934",
        "rh_carry/laguerre.md": "a78a86993daf624d8f0af9609138e93425f929f695b7fb2d7982ca2141586c12",
        "../../../research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md":
            "999b52824de253b4f1e26e37758d30489487846e674f3481677e8d376d1d3905",
        "../../RH_BRC_COUNT_CENTERED_CARRY_STATE_MACHINE_HANDOFF_20260909.md":
            "9751b705439d0744fc59b537ba4b1785600585b7b781a9f4ac57ee5e89633e56",
    }
    root = Path(__file__).resolve().parent.parent
    for name, digest in items.items():
        require(sha256((root/name).read_bytes()).hexdigest() == digest, name)
    return items


Q = 10**15
PI_LO, PI_HI = F(157, 50), F(22, 7)


def unit_log(x, y):
    """Return a lower enclosure in units of 1/Q, for 1 <= x/y <= 2."""
    require(y <= x <= 2*y, ("unit log", x, y))
    a, b = x-y, x+y
    power = Q * a // b
    aa, bb = a*a, b*b
    low = 0
    for j in range(1, 50, 2):
        low += 2*power // j
        power = power*aa // bb
    return low


L2 = unit_log(2, 1)
require(3*Q < 3**51 and 25*(2*F(9, 8)+1)+1 < 100, "log tail")


def scaled_log(x, y=1):
    require(x > 0 and y > 0, "log domain")
    if x < y:
        lo, hi = scaled_log(y, x)
        return -hi, -lo
    k = x.bit_length()-y.bit_length()
    if (y << k) > x:
        k -= 1
    lo = k*L2+unit_log(x, y << k)
    return lo, lo+100*(k+1)


def log_interval(x):
    x = F(x)
    return tuple(F(z, Q) for z in scaled_log(x.numerator, x.denominator))


def enclosure(pair, scale=10**8):
    lo, hi = pair
    require(lo <= hi, pair)
    return [lo*scale//1, -((-hi*scale)//1)]


def diagonal():
    limit = 65536
    tau = [0]*(limit+1)
    for k in range(1, limit+1):
        for i in range(k, limit+1, k):
            tau[i] += 1
    d = [0]*(limit+1)
    for k in range(1, limit+1):
        d[k] = d[k-1]+tau[k]
    l2, u2 = scaled_log(2)
    b_lo, b_hi = 2*(Q-u2), 2*(Q-l2)
    acc, checkpoints = 0, {}
    for j in range(2, limit):
        r = j//2
        scaled = (d[j]-2*d[r]-j)*Q
        lo, hi = scaled+b_lo*r, scaled+b_hi*r
        lower_K = max(lo, -hi, 0)
        log_lo = scaled_log(j, 2)[0]
        acc += 2*(log_lo*lower_K)**2 // (Q**3*j*(j+1))
        if j & (j+1) == 0 and j >= 255:
            checkpoints[(j+1)//2] = 6*acc*10**8//(PI_HI**2*Q)
    lower = 6*acc/(PI_HI**2*Q)
    require(lower > F(73, 10), "pointwise diagonal asymptotic constant")
    return dict(cells=limit-2, scale=Q, weighted_integral_lower=acc,
                lower_by_endpoint_times_10_to_8=checkpoints)


def strip_constants():
    S0 = sum(F(1, k) for k in range(1, 1001))-log_interval(1000)[0]+2-log_interval(4*PI_LO)[0]
    require(S0 < F(48, 1000), "xi sum")
    z3_denom = sum(F(1, k**3) for k in range(1, 65))
    z3_num = sum(log_interval(k)[1]/k**3 for k in range(1, 65))
    z3_num += (1+2*log_interval(64)[1])/(4*64**2)
    require(z3_num/z3_denom < F(17, 100), "zeta log derivative")
    C = F(5, 196)+F(9, 784)+PI_HI/56+F(17, 100)
    require(C < F(27, 100), "kernel bound")
    require(F(1415, 1000)**2 > 2 and F(1415, 1000)+2-2*log_interval(2)[0] < F(203, 100), "amplitude")
    require(log_interval(6/PI_LO)[1] < F(65, 100), "angular frequency")
    B = F(203, 100)**2*(F(48, 1000)*(F(27, 100)+F(325, 1000))+F(165, 4800)+F(3, 720))
    require(B < F(28, 100), "weighted positive kernel")
    dyadic_upper = F(14, 25)-F(66, 10)*log_interval(2)[0]
    require(dyadic_upper < -4, "doubling margin")
    out = {}
    for x in (F(7, 5), F(10, 7), F(14, 5)):
        psi = log_interval(2) if x > 2 else (F(0), F(0))
        pair = [psi[i]-x+log_interval(2*p)[i]+log_interval(1-1/x**2)[i]/2
                for i, p in enumerate((PI_LO, PI_HI))]
        if x < 2:
            require(x < F(6, 5)**2 and pair[0] > F(6, 5)*F(48, 1000), ("Z0", x))
        else:
            require(pair[1] < 0, ("Z0", x))
        out[str(x)] = enclosure(pair)
    return dict(kernel_B_upper=str(B), doubling_upper_times_10_to_8=enclosure((dyadic_upper,)*2),
                log_derivative_upper_times_10_to_8=enclosure((z3_num/z3_denom,)*2),
                Z0_numerators_times_10_to_8=out)

@lru_cache(maxsize=None)
def valuation(n):
    vals = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            vals[p] = vals.get(p, 0)+1
            n //= p
        p += 1
    if n > 1:
        vals[n] = 1
    return vals


def add_product(out, left, right, sign):
    for (p, i), a in left.items():
        for (q, j), b in right.items():
            out[min(p, q), max(p, q), i+j] += sign*a*b


def formal_test():
    # Independent variables g and log(p), with no floating arithmetic.
    pairs = 0
    signs = dict(positive=[], zero=[], negative=0)
    g0, g1 = (2*z-Q for z in scaled_log(2))
    for n in range(1, 257):
        direct = Counter()
        for m in range(2, n+1):
            if len(valuation(m)) == 1:
                p = next(iter(valuation(m)))
                direct[p, 0] += 2*n//m-2*(n//m)
                direct[p, 1] -= 1
        for p, e in valuation(n).items():
            direct[p, 1] -= e
        terms, total = [], Counter()
        Ylo = Yhi = Dlo = Dhi = 0
        for d in range(1, n+1):
            mu = prod(-1 if e == 1 else 0 for e in valuation(d).values())
            if not mu:
                continue
            r = n//d
            k0 = sum(2*n//(d*j)-2*(n//(d*j)) for j in range(1, r+1))
            ratio = Counter(valuation(n))
            ratio.subtract(valuation(d))
            term = {}
            for p, e in ratio.items():
                if e:
                    term[p, 0] = e*mu*k0
                    term[p, 1] = -e*mu*r
            terms.append(term)
            total.update(term)
            endpoints = [mu*(Q*k0-r*g)*z for g in (g0, g1) for z in scaled_log(n, d)]
            lo, hi = min(endpoints), max(endpoints)
            Ylo, Yhi = Ylo+lo, Yhi+hi
            Dlo += max(lo, -hi, 0)**2
            Dhi += max(hi, -lo)**2
        require(total == direct, ("log gauge", n))
        if n <= 64:
            diff = Counter()
            add_product(diff, total, total, +1)
            for a in terms:
                for b in terms:
                    add_product(diff, a, b, -1)
                    pairs += int(a is not b)
            require(not any(diff.values()), ("ordered pairs", n))
        if n <= 2:
            require(sum(any(t.values()) for t in terms) <= 1, ("zero", n))
            signs["zero"].append(n)
        elif max(Ylo, -Yhi, 0)**2 > Dhi:
            signs["positive"].append(n)
        else:
            require(max(Yhi, -Ylo)**2 < Dlo, ("sign undecided", n))
            signs["negative"] += 1
    return dict(checked_through=256, formal_product_through=64,
                ordered_pairs=pairs, sign_counts=signs)


def main():
    out = dict(sha256=anchors(), diagonal=diagonal(), constants=strip_constants(),
               formal=formal_test())
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
