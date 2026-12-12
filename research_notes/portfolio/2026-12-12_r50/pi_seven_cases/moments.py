"""Signed moments, endpoint digits, and direct finite checks. Standard library."""
import json
from hashlib import sha256
from math import comb, isqrt


def chi(n):
    return (0, 1, 0, -1)[n % 4]


def primes(b):
    return [p for p in range(3, b+1, 2) if all(p % j for j in range(2, isqrt(p)+1))]


def euler(n):
    out = [1]
    for r in range(1, n+1):
        out.append(-sum(comb(r, j)*2**(r-j-1)*out[j] for j in range(r)))
        if not r % 2:
            assert out[-1] == 0
    return out


def series(p, d, k, half=False, length=None):
    """Integrate (a+Q*2t)^(-k), after partition by residues."""
    q = p if length is None else length
    u = q
    s = 0
    while u > 1:
        u, rem = divmod(u, p)
        assert rem == 0
        s += 1
    modulus = p**d
    n = (d-1)//s
    coef = [c*comb(k+r-1, r)*(-q)**r % modulus for r, c in enumerate(euler(n))]
    total = 0
    for j in range(1, q, 2 if half else 1):
        if j % p == 0:
            continue
        sign = chi(j) if half else (-1 if j & 1 else 1)
        inv = pow(j if half else 2*j, -1, modulus)
        y = 0
        for c in reversed(coef):
            y = (y*inv+c) % modulus
        total += sign*y*pow(inv, k, modulus)
    return total % modulus


def slope(p, d, k):
    assert k > 0 and k % 2 == 0
    return -(k//2)*series(p, d, k+1) % p**d


def finite(p, s, k, mod):
    return sum(chi(j)*pow(j, -k, mod) for j in range(1, p**s, 2) if j % p) % mod


def table(p):
    mod = p**4
    z = series(p, 4, 4, True)
    d = slope(p, 3, 4)
    third = -10*series(p, 1, 7) % p
    f = finite(p, 1, 4, mod)
    assert (z-f-chi(p)*p*(d+p*p*third)) % mod == 0
    assert ((z-f) % (p**2) == 0) == (d % p == 0)
    return [p, z, d, third]


def high(p, digits):
    q = p**digits
    h2 = series(p, digits, 2, True)
    h4 = series(p, digits, 4, True)
    assert h2 == series(p, digits, 2, True, p*p)
    assert h4 == series(p, digits, 4, True, p*p)
    for k, h in [(2, h2), (4, h4)]:
        for s in range(1, 5):
            a = p**s
            if a > 40000:
                break
            interval = sum(chi(j)*pow(j, -k, a**3) for j in range(a, 3*a, 2) if j % p)
            assert (interval-4*chi(a)*a*slope(p, 2*s, k)) % a**3 == 0
            if k == 4:
                lhs = sum(c*finite(p, s, r, a**7) for r, c in
                          [(4, 1), (5, 4*a), (7, -40*a**3), (9, 896*a**5)])
                assert (h-lhs) % a**7 == 0
            correction = 0
            for j in range(1, (digits-1)//s+1, 2):
                correction -= (comb(k+j-1, j)//2)*a**j*series(p, digits-s*j, k+j)
            assert (h-finite(p, s, k, q)-chi(a)*correction) % q == 0
    return [p, digits, h2, slope(p, digits, 2), h4, slope(p, digits, 4)]


def permutation(p, s):
    # Scan actual rational partial sums in increasing order, once each.
    delta = int(p == 37)
    m = p**s
    step = p**(1+delta)
    modulus = step*m
    z = series(p, s+1+delta, 4, True)
    partial = 0
    values = []
    signed = []
    for q in range(1, 2*p*m, 2):
        if q % p:
            partial = (partial + chi(q)*pow(q, -4, modulus)) % modulus
            continue
        rem, r = divmod((z-partial) % modulus, step)
        assert r == 0
        values.append(rem)
        signed.append(chi(q)*(q//p) % m)
    assert sorted(values) == sorted(signed) == list(range(m))
    # Verify the same tree of prefix partitions at every intermediate precision.
    for t in range(1, s):
        b = p**t
        pairs = {(u % b, v % b) for u, v in zip(values, signed)}
        assert len(pairs) == b
    return [p, s, m, sha256(json.dumps(values, separators=(",", ":")).encode()).hexdigest()]


def main():
    assert __debug__
    rows = [table(p) for p in primes(1601)]
    extra = [a for a in rows if a[2] % a[0] == 0]
    assert all(d % (p*p) for p, _, d, _ in rows)
    deep = [high(p, 40) for p in [3, 5, 7, 11, 31, 37, 101]]
    assert (-49152*deep[0][4]) % 3**7 == 1653
    print(json.dumps({
        "columns": ["prime", "Z4_mod_p4", "slope4_mod_p3", "cubic4_mod_p"],
        "num_primes": len(rows),
        "extra": extra,
        "permutation": [permutation(p, s) for p, s in
                        [(3, 8), (5, 6), (7, 4), (11, 3), (31, 2), (37, 2), (101, 1)]],
        "sample": rows[:13]+rows[-1:],
        "digest": sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest(),
        "deep_columns": ["prime", "digits", "Z2", "slope2", "Z4", "slope4"],
        "deep": deep,
    }, indent=2))


if __name__ == "__main__":
    main()
