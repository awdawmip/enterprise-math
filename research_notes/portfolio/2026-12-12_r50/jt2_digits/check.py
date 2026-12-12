"""Regression checks for the finite-difference method. No numerical libraries."""
import hashlib
import json
from math import comb
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from digits import differences, evaluate, solve, transform


def exact(n, modulus):
    return (comb(2*n, n)**2 * comb(3*n, n) * pow(216, -n, modulus)) % modulus


def tests():
    source = (here.parent / "jt2/powers.json").read_bytes()
    previous = json.loads(source)["powers"]
    comparisons = entries = 0
    for key, row in previous.items():
        p = int(key)
        levels = row["levels"]
        d = len(levels)
        seen = solve(p, d)
        last = 1
        for ((c, value, beta), level) in zip(seen, levels, strict=True):
            a = level["a"]
            assert level["c_mod_p_to_a"] == c
            old = level["W_mod_p_to_4a"]
            # These first two fields check the raw observed normalization.
            assert beta % (p**a) == 18*level["b_end_mod_p_to_a"] % (p**a)
            assert (value-c*beta) % (p**a) == 0
            # The low layer has W_1 = 1. Subsequent saved W have 4
            # digits fewer, so test only their joint absolute precision.
            bits = 4*a if a == 1 else 4*a-3
            sign = 1 if p % 3 == 1 else -1
            assert (old-p*sign*last-p**(3*a)*value) % (p**bits) == 0
            last = old
            comparisons += 1
    exact_checks = 0
    for p, depth in [(5, 4), (7, 3), (11, 2), (13, 2), (17, 2), (19, 2)]:
        result = solve(p, depth)
        sign = 1 if p % 3 == 1 else -1
        last = 1
        for j, (c, v, beta) in enumerate(result, 1):
            mod = p**(4*depth)
            W = sum((6*n+1)*exact(n, mod) for n in range(p**j)) % mod
            assert (W-p*sign*last-p**(3*j)*v) % (p**(depth+3*j)) == 0
            assert (beta-18*exact(p**j, mod)) % (p**depth) == 0
            assert (beta*c-v) % (p**j) == 0
            last = W
            exact_checks += 1
    for p in (5, 7, 11, 13, 17, 19):
        d = 10
        rows, phi = transform(p, d, p**d)
        for y in range(d):
            # Multiply through by b_y so a nonunit never needs inversion.
            # Extra digits detect differences even when p | b_y.
            b = exact(y, p**(d+12))
            m = p**d
            while b % p == 0:
                assert b
                b //= p
                m *= p
            b = exact(y, m)
            assert (b*phi[y]-exact(p*y, m)) % m == 0
            for k in range(d):
                target = sum(exact(n, m)*comb(n, k) for n in range(p*y, p*y+p))
                assert (b*rows[y][k]-target) % m == 0
                entries += 1
        assert evaluate(differences(phi[:d], p**d), d, p**d) == phi[d]
    # Independently check evaluation on large arguments without inverses.
    count = 0
    for p in (5, 7, 11):
        d = 21
        c = [p**k*(k+2) for k in range(d)]
        for i in range(19):
            n = p**i
            assert evaluate(c, n, p**d) == sum(x*comb(n, k) for k, x in enumerate(c)) % p**d
            count += 1
    precisions = {}
    for p, d in [(5, 48), (7, 48), (11, 32), (13, 32), (23, 25),
                 (31, 24), (97, 24), (239, 16), (373, 16)]:
        result = solve(p, d)
        assert result == solve(p, d, extra=3)
        c, v, beta = result[-1]
        precisions[p] = {"precision": d, "c": c, "D_over_p_3a": v, "18b": beta,
                         "direct_terms": p**d, "block_terms": 4*d*p,
                         "low_digits_first": [c//p**i % p for i in range(d)]}
    return {"source_sha256": hashlib.sha256(source).hexdigest(),
            "old_levels": comparisons, "matrix_entries": entries, "binomial_levels": exact_checks,
            "newton_checks": count, "answers": precisions}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(tests(), indent=2, sort_keys=True))
