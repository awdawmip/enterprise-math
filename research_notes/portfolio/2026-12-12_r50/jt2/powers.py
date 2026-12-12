"""Small-prime integral matrix tests and exact prime-power regressions."""
from fractions import Fraction
from pathlib import Path
from math import comb, isqrt
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify import W, b, det, eps, relation, zmod


def integers(p, r):
    x = Fraction(-2*r-1, 2)
    v = [b(q, x) for q in range(r+1)]
    assert sum(c*relation(x, q) for q, c in enumerate(v)) == 0
    e = 0
    for coeff in v:
        d, k = coeff.denominator, 0
        while d % p == 0:
            d //= p
            k += 1
        e = max(k, e)
    scaled = [p**e*t for t in v]
    assert all(t.denominator % p for t in scaled)
    basis = [(i-j, j) for i in range(4) for j in range(i+1)]
    return e, [sum(t*x**i*q**j for q, t in enumerate(scaled)) for i, j in basis]


def small_matrices():
    tests = {
        5: ([0, 1, 2, 3, 4, 5, 13, 14, 19], [0, 0, 0, 1, 0, 0, 3, 2, 1], 2),
        7: ([0, 1, 2, 3, 4, 5, 6, 7, 12], [0, 0, 0, 0, 2, 1, 0, 0, 1], 2),
        11: (list(range(9)), [0, 0, 0, 0, 0, 0, 2, 1, 1], 1),
        13: (list(range(8))+[9], [0, 0, 0, 0, 0, 0, 0, 2, 1], 3),
        17: (list(range(9)), [0]*9, 10),
        19: (list(range(9)), [0]*9, 10),
    }
    out = {}
    for p, (indices, expected, d) in tests.items():
        vals = [integers(p, r) for r in indices]
        assert [e for e, row in vals] == expected
        A = [row[:9] for e, row in vals]
        assert zmod(det(A), p) == d
        e6 = zmod(det([row[:6] for row in A[:6]]), p)
        assert e6
        out[p] = {"rows": indices, "clearing_exponents": expected,
                  "minor6_mod_p": e6, "minor9_mod_p": d}
    return out


def prefix(p, limit, prec, wanted):
    # Track the valuation and unit separately in the recurrence for b_n.
    M = p**prec
    u, valuation, total = 1, 0, 0
    out = {}
    for n in range(limit+1):
        assert valuation >= 0
        coeff = u*pow(p, valuation, M) % M
        if n in wanted:
            out[n] = (total, coeff)
        if n == limit:
            break
        total = (total+(1+6*n)*coeff) % M
        x, y = (2*n+1)*(3*n+1)*(3*n+2), 36*(n+1)**3
        while x % p == 0:
            x //= p
            valuation += 1
        while y % p == 0:
            y //= p
            valuation -= 1
        u = u*x*pow(y, -1, M) % M
    return out


def verify_powers(p, height, Nmax):
    assert all(p % k for k in range(2, isqrt(p)+1))
    wanted = {k*p**a for a in range(height+1) for k in range(1, Nmax+1)}
    terms = prefix(p, max(wanted), 4*height, wanted)
    m = p**(4*height)
    for n in sorted(wanted):
        if n <= 120:
            assert terms[n][0] == W(n, m)
        if n <= 5000:
            assert terms[n][1] == comb(2*n, n)**2*comb(3*n, n)*pow(216, -n, m) % m
    levels = []
    for a in range(1, height+1):
        step, mod = p**a, p**(4*a)
        unit = 18*terms[step][1]
        assert unit % p == 1
        for N in range(1, Nmax+1):
            prev = terms[N*step//p][0]
            now, bEnd = terms[N*step]
            error = (now-p*eps(p)*prev) % mod
            assert error % (p**(3*a)) == 0
            if N == 1:
                c = (error//(p**(3*a))*pow(unit, -1, step)) % step
                if a > 1:
                    assert c % (step//p) == levels[-1]["c_mod_p_to_a"]
                assert now % step == 0
                assert (now//step-eps(p)**a) % (p*p) == 0
                levels.append({"a": a, "c_mod_p_to_a": c,
                               "W_mod_p_to_4a": now % mod,
                               "b_end_mod_p_to_a": bEnd % step})
            assert (error//(p**(3*a))-18*c*N**3*bEnd) % step == 0
    return {"max_terms": max(wanted), "multipliers_1_through": Nmax,
            "levels": levels}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. Assertions are required.")
    plan = [(5, 6, 6), (7, 5, 8), (11, 4, 4), (13, 4, 3), (17, 3, 5),
            (19, 3, 5), (23, 3, 4), (31, 3, 3), (37, 3, 2), (61, 2, 4),
            (239, 2, 2), (373, 2, 2)]
    result = {"small_prime_matrices": small_matrices(),
              "powers": {p: verify_powers(p, a, N) for p, a, N in plan},
              "term_steps": sum(N*p**a for p, a, N in plan),
              "level_multiplier_pairs": sum(N*a for p, a, N in plan)}
    print(json.dumps(result, sort_keys=True, indent=2))
