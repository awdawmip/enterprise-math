"""Exact CP31 selector rows in fixed small examples, Python 3.10+."""
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify import kernel, det


def vp(n, p):
    assert n
    i = 0
    while n % p == 0:
        i += 1
        n //= p
    return i


def example(case, p):
    a = {"A": (3, 34, 120), "B": (1, 8, 20), "C": (1, 14, 76, 168)}[case]
    c = len(a)-1
    sign = (-1)**((p-1)//2) if c == 3 else 1
    b = [Q(comb(2*n, n)**7, 2**(20*n)) if c == 3 else kernel(case, n)
         for n in range(3*p**2)]
    def moments(n):
        d = max(y.denominator.bit_length()-1 for y in b[:n])
        scaled = [y.numerator << (d+1-y.denominator.bit_length()) for y in b[:n]]
        return [Q(sum(v*i**j for i, v in enumerate(scaled)), 1 << d)
                for j in range(c+1)]
    rows = []
    for k in range(1, c+1):
        rows.append([v-sign*p**c*u for v, u in zip(moments(k*p), moments(k))])
    assert all(y.denominator & (y.denominator-1) == 0 for row in rows for y in row)
    ints = [[int(max(y.denominator for y in row)*v) for v in row] for row in rows]
    minors = [(-1)**j*det([row[:j]+row[j+1:] for row in ints]) for j in range(c+1)]
    s = vp(minors[0], p)
    assert s < 2*c+1 and a[0] % p
    m = p**(2*c+1-s)
    assert all(v % p**s == 0 for v in minors)
    unit = a[0] * pow(minors[0]//p**s, -1, m) % m
    x = [unit*(v//p**s) % m for v in minors]
    assert x == [y % m for y in a]
    checks = []
    for scale in (1, 2):
        for n in (1, 2, 3):
            small = n*p**(scale-1)
            big = p*small
            diff = [v-sign*p**c*u for v, u in zip(moments(big), moments(small))]
            t = sum(i*j for i, j in zip(a, diff))
            assert t.denominator % p
            d = vp(t.numerator, p)
            assert d >= scale*(2*c+1)
            checks.append([scale, n, d])
    return {"case": case, "p": p, "s": s, "modulus": m, "ray": x,
            "integer_rows": ints, "oriented_minors": minors,
            "a_N_depth": checks}


def report(case):
    a = [example(case, p) for p in (7, 11, 13, 17, 19)]
    h = {"A": 120, "B": 20, "C": 168}[case]
    q = a[0]["modulus"]*a[1]["modulus"]
    assert q > 2*h*h
    return {"case": case, "height": h, "first_pair": q, "cases": a}


if __name__ == "__main__":
    print(json.dumps({"examples": [report(k) for k in "ABC"]}, indent=2))
