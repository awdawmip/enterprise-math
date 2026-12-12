"""Compute the normalized JT2 remainder via one-variable finite differences."""
from argparse import ArgumentParser
from math import factorial, isqrt
import json


def differences(values, modulus):
    result = []
    a = values
    while a:
        result.append(a[0])
        a = [(y-x) % modulus for x, y in zip(a, a[1:])]
    return result


def evaluate(coeff, n, modulus):
    """All divisions are exact in Z, even when k! is a nonunit."""
    guard = modulus * factorial(len(coeff)-1)
    value, product, den = 0, 1, 1
    for k, c in enumerate(coeff):
        if k:
            product = product * (n-k+1) % guard
            den *= k
        assert product % den == 0
        value = (value + c * (product // den)) % modulus
    return value


def transform(p, width, mod):
    """One scan, constructing the unscaled block on the binomial basis."""
    mat, phi = [], [1]
    pascal = [1] + [0] * (width-1)
    skip36 = pow(36, 1-p, mod)
    inv36 = pow(36, -1, mod)
    for y in range(width):
        row = [0] * width
        scaled = phi[y]
        unit = skip36
        for i in range(p):
            n = p*y+i
            row = [(z+scaled*k) % mod for z, k in zip(row, pascal)]
            pascal = [1] + [(x+z) % mod for x, z in zip(pascal, pascal[1:])]
            top = (2*n+1, 3*n+1, 3*n+2)
            for x in top:
                if x % p:
                    unit = unit * x % mod
            if i != p-1:
                inv = pow(n+1, -3, mod)
                unit = unit * inv % mod
                scaled = scaled * top[0] * top[1] * top[2] * inv * inv36 % mod
        mat.append(row)
        assert unit % p == 1
        phi.append(phi[-1]*unit % mod)
    return mat, phi


def solve(p, depth, extra=0):
    if p <= 3 or any(p % k == 0 for k in range(2, isqrt(p)+1)):
        raise ValueError("p must be prime and greater than three")
    if depth < 1 or extra < 0:
        raise ValueError("depth must be positive and extra nonnegative")
    sign = 1 if p % 3 == 1 else -1
    width = 4*depth + extra
    mod = p**width
    mat, phi = transform(p, width, mod)
    assert all(c % p**j == 0 for j, c in enumerate(differences(phi, mod)))
    unit_coeff = differences(phi[:depth], p**depth)
    w = [1+6*y for y in range(width)]
    vals = w
    beta, prev = 1, 0
    rows = []
    for a in range(1, depth+1):
        coeff = differences(vals, mod)
        assert all(c % p**max(k-3, 0) == 0 for k, c in enumerate(coeff))
        row = [sum(x*y for x, y in zip(t, coeff)) for t in mat]
        if a == 1:
            row = [x-sign*p*y for x, y in zip(row, w)]
        assert all(x % p**3 == 0 for x in row)
        vals = [(x % mod) // p**3 for x in row]
        mod //= p**3
        beta = beta * evaluate(unit_coeff, p**(a-1), p**depth) % (p**depth)
        assert beta % p == 1
        ca = vals[0]*pow(beta, -1, p**depth) % (p**depth)
        assert (ca-prev) % p**(a-1) == 0
        rows.append((ca % (p**a), vals[0] % (p**depth), beta))
        prev = ca
    return rows


if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("p", type=int)
    ap.add_argument("depth", type=int)
    args = ap.parse_args()
    answer = solve(args.p, args.depth)[-1]
    print(json.dumps(dict(p=args.p, precision=args.depth, c_infty=answer[0],
                          D_scaled=answer[1], b_scaled=answer[2]), sort_keys=True))
