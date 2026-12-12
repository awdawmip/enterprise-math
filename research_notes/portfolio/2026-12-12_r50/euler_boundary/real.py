#!/usr/bin/env python3
"""Integer interval proof on [0,1] for the first 1,024 pure angular L-functions."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from json import dumps
from math import factorial, isqrt
from pathlib import Path

B = 1024
D = 1 << 72
LIMIT = 2 * B + 32
LO = 3627598728468435
HI = LO + 1
BASE = 10**15


def constants():
    def atan(q):
        a = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(20))
        return a, a + F(1, 41*q**41)
    l, u = atan(5)
    r, s = atan(239)
    low, high = 16*l-4*s, 16*u-4*r
    assert 3 * F(LO, BASE)**2 < 4*low**2 < 4*high**2 < 3 * F(HI, BASE)**2
    assert 2*F(181, 100) < F(LO, BASE)
    assert sum(F(181, 100)**i / factorial(i) for i in range(9)) > 6
    n = LIMIT + 1
    assert D * 2*n*2**(3*B) < 6**n


def ceildiv(x, y):
    return -((-x) // y)


def weights(n):
    """Bounds for exp(-x) x^j/j! up to a common normalizing constant."""
    a, b = LO*n, HI*n
    m = a // BASE
    last = max(3*B, 2*ceildiv(b, BASE))
    l, u = [0]*(last+1), [0]*(last+1)
    l[m] = u[m] = D
    for j in range(m, 0, -1):
        l[j-1] = l[j]*j*BASE // b
        u[j-1] = ceildiv(u[j]*j*BASE, a)
    for j in range(m+1, last+1):
        l[j] = l[j-1]*a // (BASE*j)
        u[j] = ceildiv(u[j-1]*b, BASE*j)
    tail = u[-1]
    for j in range(1, last+1):
        l[j] += l[j-1]
        u[j] += u[j-1]
    return l, u, l[-1], u[-1]+tail


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c-b*d


def angular(pairs, n):
    """Lower bounds for D times the real angular coefficients."""
    out = [0]*(B+1)
    for pair in pairs:
        unit = (1, 0)
        for _ in range(6):
            unit = mul(unit, pair)
        assert mul(unit, (unit[0]-unit[1], -unit[1])) == (n**6, 0)
        z = (D, 0)
        for b in range(1, B+1):
            x, y = mul(z, unit)
            z = (x//(n**3), y//(n**3))
            out[b] += (2*z[0]-z[1])//2 - 2*b
    return out


def coefficients():
    reps = defaultdict(list)
    for i in range(1, isqrt(4*LIMIT//3)+1):
        for j in range(i):
            n = i*i-i*j+j*j
            if n <= LIMIT:
                reps[n].append((i, j))
    assert reps[1] == [(1, 0)]
    result = [[] for _ in range(B+1)]
    for n in sorted(reps):
        l, u, total_lo, total_hi = weights(n)
        a = angular(reps[n], n)
        for b, v in enumerate(a[1:], 1):
            val = v*l[3*b-1]//total_hi if v >= 0 else v*u[3*b]//total_lo
            if val:
                result[b].append((n, val))
    return result, len(reps), sum(map(len, reps.values()))


def powers(q, num, den):
    """Bounds for D * (num/den)^(j/q), j=0,...,q and q a power of two."""
    assert q > 0 and not q & (q-1)
    a, b = D*num//den, ceildiv(D*num, den)
    for _ in range(q.bit_length()-1):
        a, b = isqrt(D*a), isqrt(D*b)+1
    lo, hi = [D], [D]
    for _ in range(q):
        lo.append((lo[-1]*a)//D)
        hi.append(ceildiv(hi[-1]*b, D))
    return lo, hi


def certify(b, row, q, cache):
    lower = [-D]*q  # scale D^2; this pays for all n > LIMIT
    for n, val in row:
        if n not in cache:
            lo, hi = powers(q, 1, n)
            cache[n] = lo[1:], hi[:-1]
        array = cache[n][val < 0]
        for i, multiplier in enumerate(array):
            lower[i] += val*multiplier
    if b == 1:
        assert min(lower) > 0
        return min(lower)*D
    _, hi = powers(q, HI, BASE*(3*b-1))
    return min(D*lower[j] + min(0, lower[q-j-1])*hi[2*j-q] for j in range(q//2, q))


def run():
    rows, represented, ideals = coefficients()
    margins, schedule = {}, {}
    remaining = list(range(1, B+1))
    for q in (64, 128, 256, 512, 1024, 2048):
        cache, keep = {}, []
        for b in remaining:
            bound = certify(b, rows[b], q, cache)
            if 100*bound > D**3:
                margins[b] = 10**9*bound//D**3
                schedule[b] = q
            else:
                keep.append(b)
        remaining = keep
        if not remaining:
            break
    assert not remaining
    worst = min(margins, key=margins.get)
    table = [(b, schedule[b], margins[b]) for b in range(1, B+1)]
    return {
        "angular_exponents_b": [1, B],
        "norm_cutoff": LIMIT,
        "represented_norms": represented,
        "ideals": ideals,
        "dyadic_denominators": dict(sorted(Counter(schedule.values()).items())),
        "minimum_lower_bound_times_1e9_floor": margins[worst],
        "minimizing_b_for_test": worst,
        "table_b_grid_bound_sha256": sha256(dumps(table).encode()).hexdigest(),
        "higher_resolution": [row for row in table if row[1] > 128],
    }


def root_threshold():
    a, d = 2*B+3, 6*B+7
    assert 6*a-2*d == 4

    def sign(p):
        Q = p*p
        e = 1 << 48
        lo, hi = 0, e
        target = e**d
        while hi-lo > 1:
            j = (lo+hi)//2
            if Q*j**d < target:
                lo = j
            else:
                hi = j
        def h(j):
            return (Q-1)*j**a + Q*j**4*e**(a-4) - Q*e**a
        assert h(lo)*h(hi) > 0
        return 1 if h(lo) > 0 else -1
    assert sign(1145) == 1 and sign(1146) == -1
    inert = [p for p in range(5, 1146) if p % 3 == 2
             and all(p % j for j in range(2, isqrt(p)+1))]
    assert len(inert) == 95
    return {"real_cutoff": [a, d], "last_integer_square_root": 1145,
            "inert_count_for_minimal_S": len(inert), "inert": inert}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    constants()
    result = {"script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              **root_threshold(), **run()}
    print(dumps(result, ensure_ascii=False, indent=2))
