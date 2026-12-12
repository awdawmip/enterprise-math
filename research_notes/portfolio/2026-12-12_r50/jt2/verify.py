"""Exact proof certificates for W216. Standard library, Python 3.10+."""
from fractions import Fraction as F
from itertools import permutations
from math import comb, gcd, lcm, prod
from pathlib import Path
import hashlib
import json
import sys


class Poly(dict):
    """Integral polynomials in H,n with the zero coefficients removed."""
    def __init__(self, entries):
        if isinstance(entries, int):
            entries = {(0, 0): entries}
        super().__init__({k: a for k, a in entries.items() if a})

    def __add__(self, other):
        other = Poly(other)
        return Poly({k: self.get(k, 0) + other.get(k, 0)
                     for k in self.keys() | other.keys()})

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-Poly(other))

    def __rsub__(self, other):
        return Poly(other) + (-self)

    def __mul__(self, other):
        tmp = {}
        for (i, j), a in self.items():
            for (k, ell), b in Poly(other).items():
                idx = i+k, j+ell
                tmp[idx] = tmp.get(idx, 0) + a*b
        return Poly(tmp)

    __rmul__ = __mul__


def verify_wz():
    h, n = Poly({(1, 0): 1}), Poly({(0, 1): 1})
    w = 6*n - 6*h - 2
    # Clear 9 (2n+1-2H)(n-2H)(n-2H+1) after cancelling n+1.
    common = 9*(2*n+1-2*h)*(n-2*h)*(n-2*h+1)
    left = common*w + 2*(h-n)*(36*h*h-1)*(w+6)
    right = ((n-h)*(3*n+1)*(3*n+2)*(12*h-12*n-14)
             -9*(2*n+1-2*h)*(n-2*h+1)*n*(12*h-12*n-2))
    assert left == right and left
    assert short_sum(0) == -2 and short_sum(1) == -F(70, 9)
    for H in range(2, 35):
        assert short_sum(H) == -2*prod(F(36*i*i-1, (6*i-3)**2)
                                      for i in range(1, H+1))
    return {"nonzero_monomials_each_side": len(left), "H_checked_in_Q": [0, 34]}


def rising(a, n):
    return prod(a+i for i in range(n))


def b(q, x):
    numer = prod(rising(a, q) for a in (F(1, 2)+x, F(1, 3), F(2, 3)))
    denom = prod(rising(a, q) for a in (1, 1+x, 1+2*x))
    return F(numer, 2**q * denom)


def short_sum(r):
    x = -r-F(1, 2)
    return sum(b(q, x)*(1+6*x+6*q) for q in range(r+1))


def relation(x, y):
    return 9*((x+y+F(1, 2))*(y+F(1, 3))*(y+F(2, 3))-2*y*(x+y)*(2*x+y))


def det(a):
    # Integer determinant by subset expansion in row order.
    d = [lcm(*(x.denominator for x in row)) for row in a]
    u = [[int(x*m) for x in row] for m, row in zip(d, a)]
    size = len(a)
    acc = {0: 1}
    for i in range(size):
        nxt = {}
        for used, v in acc.items():
            for j, x in enumerate(u[i]):
                if used >> j & 1:
                    continue
                mask = used | (1 << j)
                sign = (-1)**((used >> (j+1)).bit_count())
                nxt[mask] = nxt.get(mask, 0) + sign*v*x
        acc = nxt
    out = F(acc[(1 << size)-1], prod(d))
    if size == 6:
        exact = sum((-1)**sum(perm[i] > perm[j] for i in range(size)
                               for j in range(i+1, size))
                    * prod(u[i][j] for i, j in enumerate(perm))
                    for perm in permutations(range(size)))
        assert F(exact, prod(d)) == out
    return out


def rows():
    basis = [(d-j, j) for d in range(4) for j in range(d+1)]
    matrix = []
    for r in range(11):
        x = -r - F(1, 2)
        vals = [b(q, x) for q in range(r+1)]
        row = [sum(c*x**i*q**j for q, c in enumerate(vals)) for i, j in basis]
        assert sum(c*relation(x, q) for q, c in enumerate(vals)) == 0
        assert row[0] + 6*row[1] + 6*row[2] == short_sum(r)
        matrix.append(row)
    minors = {}
    for size, terminal in [(6, 6), (9, 10)]:
        ds = [det([row[:size] for row in matrix[:size-1]+[matrix[r]]])
              for r in range(size-1, terminal+1)]
        minors[str(size)] = [str(d) for d in ds]
        if size == 6:
            assert ds == [F(356382605312, 1453099965194745),
                          F(10454421864448, 15070722496162641)]
            assert [d.denominator for d in ds] == [3**25*5*7**3, 3**26*7**2*11**2]
            assert gcd(*(d.numerator for d in ds)) == 2**16
        else:
            assert [d.numerator for d in ds] == [
                146108530257476135821634437120,
                15579639266711309266032630169600,
                2655721819884018065724305047552000]
            assert gcd(*(d.numerator for d in ds)) == 5*2**43
    return {"basis_X_Y_exponents": basis, "rows_r_0_to_10": [[str(x) for x in row]
                                                             for row in matrix],
            "minor_values": minors}


def zmod(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def block(p, X, Y, modulus):
    s, y = zmod(p*X, modulus), zmod(p*Y, modulus)
    total, coeff = 0, 1
    for i in range(p):
        total = (total + (1+6*i+6*s+6*y)*coeff) % modulus
        if i+1 == p:
            break
        top = (2*i+1+2*s+2*y)*(3*i+1+3*y)*(3*i+2+3*y)
        bottom = 36*(1+y+i)*(1+s+y+i)*(1+2*s+y+i)
        assert bottom % p
        coeff = coeff*top*pow(bottom, -1, modulus) % modulus
    return total


def orig(n, modulus):
    return comb(2*n, n)**2*comb(3*n, n)*pow(216, -n, modulus) % modulus


def W(N, modulus):
    return sum((1+6*n)*orig(n, modulus) for n in range(N)) % modulus


def eps(p):
    return 1 if p % 3 == 1 else -1


def main_samples():
    # p=5,7,11 are proof cases for (1). All others are regressions.
    data = {}
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 61, 73, 239, 373]:
        m = p**4
        w = W(p, m)
        assert w == block(p, 0, 0, m)
        assert (w-eps(p)*p) % p**3 == 0
        data[p] = {"W_mod_p3": w % p**3, "W_mod_p4": w,
                   "fourth_digit": ((w-eps(p)*p)//p**3) % p}
    assert [data[p]["W_mod_p3"] for p in [5, 7, 11]] == [120, 7, 1320]
    assert data[13]["fourth_digit"] != 0
    return data


def full_family():
    # Ten Newton nodes determine any bivariate polynomial of total degree <= 3.
    nodes = [(d-j, j) for d in range(4) for j in range(d+1)]
    assert all(comb(X, i)*comb(Y, j) == 0
               for k, (X, Y) in enumerate(nodes) for i, j in nodes[k+1:])
    values = {}
    for p in [5, 7, 11, 13, 17, 19, 23, 31, 37, 61, 373]:
        m = p**4
        w = W(p, m)
        out = []
        for X, Y in nodes:
            lhs = block(p, X, Y, m)
            E = pow(3, 3*(p-1)*X, m) * pow(6, 3*(p-1)*Y, m) % m
            rhs = eps(p)*p*(1+6*X+6*Y)*E+(w-eps(p)*p)*zmod(relation(X, Y), m)
            assert lhs == rhs % m
            out.append(lhs)
        values[p] = out
    return {"nodes": nodes, "F_mod_p4": values}


def check_blocks():
    # Check (5), (6), (9), (17) and their assembly, using exact prime-free factors.
    count = 0
    for p in [13, 17, 19, 23, 29, 37, 61, 373]:
        h = (p-1)//2
        m = p**4
        for r in range(min(10, h)+1):
            x, k = -r-F(1, 2), 2*r+1
            H, N = h+r*p, k*p
            factor = prod(1-zmod(F(4*N*N, u*u), m)
                          for u in range(1, N, 2) if u % p) % m
            assert factor % p**3 == 1
            original = -2
            valuation = 0
            for i in range(1, H+1):
                for c, e in [(6*i-1, 1), (6*i+1, 1), (6*i-3, -2)]:
                    while c % p == 0:
                        c //= p
                        valuation += e
                    original = original*pow(c, e, m) % m
            assert valuation >= 1
            original = original*p**valuation % m
            rhs = p*zmod(short_sum(r), m)*(-1)**(k*h)*pow(3, -3*k*h, m)*factor
            assert original == rhs % m
            scaled = 0
            for q in range(r+1):
                Kq = pow(6, -3*(p-1)*q, m)
                f = block(p, x, q, m)
                assert f % p == 0
                scaled += zmod(b(q, x), m) * Kq * f
            assert original == scaled % m
            count += 1
    return count


def check_full_cutoff():
    count = 0
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
        m = p**4
        w = W(p, m)
        for N in [1, 2, 3, p-1, p, p+1]:
            rhs = eps(p)*p*W(N, m)+18*N**3*orig(N, m)*(w-eps(p)*p)
            assert W(p*N, m) == rhs % m
            count += 1
    return count


def dump(obj):
    return json.dumps(obj, sort_keys=True, indent=2) + "\n"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. Assertions are required.")
    matrix = dump(rows())
    if sys.argv[1:] == ["--rows"]:
        print(matrix, end="")
    elif sys.argv[1:]:
        raise SystemExit("Usage: verify.py [--rows]")
    else:
        assert matrix == Path(__file__).with_name("rows.json").read_text()
        print(dump({"rational_WZ": verify_wz(), "principal_samples": main_samples(),
                    "rows_sha256": hashlib.sha256(matrix.encode()).hexdigest(),
                    "fourth_digit_nodes": full_family(), "block_tests": check_blocks(),
                    "rescaled_tests": check_full_cutoff()}), end="")
