"""Internal JT2 cross-check by factorials and rational Gaussian elimination.

No imports from the main JT2 verification programs or saved output files.
Run with Python 3.10 or later, with assertions enabled.
"""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from math import factorial, gcd, isqrt, prod
import json


if not __debug__:
    raise SystemExit("Assertions required. Run without -O or -OO.")


@lru_cache(None)
def terminating_weight(r, q):
    """The short weight at x_r=-r-1/2, converted to ordinary factorials."""
    assert 0 <= q <= r
    num = (-1)**q * factorial(r) * factorial(3*q) * factorial(2*r-q)
    odds = prod(2*r-2*i-1 for i in range(q))
    den = factorial(r-q) * 27**q * factorial(q)**2 * odds * factorial(2*r)
    return Fraction(num, den)


@lru_cache(None)
def row(r):
    x = Fraction(-2*r-1, 2)
    terms = [terminating_weight(r, q) for q in range(r+1)]
    # Include both endpoints, in particular the cases r=0 and r=1.
    weighted = sum(t * (-2-6*r+6*q) for q, t in enumerate(terms))
    product = -2 * prod(Fraction(36*i*i-1, (6*i-3)**2) for i in range(1, r+1))
    assert weighted == product
    values = [sum(t*x**(i-j)*q**j for q, t in enumerate(terms))
              for i in range(4) for j in range(i+1)]
    return tuple(values)


def determinant(indices):
    width = len(indices)
    a = [list(row(i)[:width]) for i in indices]
    result = Fraction(1)
    for i in range(width):
        pivot = next(k for k in range(i, width) if a[k][i])
        if i != pivot:
            a[i], a[pivot] = a[pivot], a[i]
            result = -result
        result *= a[i][i]
        for k in range(i+1, width):
            c = a[k][i]/a[i][i]
            a[k] = [x-c*y for x, y in zip(a[k], a[i])]
    return result


def strip(n, p):
    assert n > 0
    count = 0
    while n % p == 0:
        count += 1
        n //= p
    return n, count


def minors():
    large = []
    for width, options, expected_gcd, max_prime in (
            (6, (5, 6), 2**16, 11), (9, (8, 9, 10), 5*2**43, 19)):
        values = [determinant([*range(width-1), last]) for last in options]
        common = gcd(*(z.numerator for z in values))
        assert common == expected_gcd
        for z in values:
            den = z.denominator
            for divisor in range(2, max_prime+1):
                den = strip(den, divisor)[0]
            assert den == 1
        large.append(dict(width=width, final_rows=options,
                          rational_values=[str(z) for z in values], numerator_gcd=common))
    small = []
    for p, indices, expected in (
            (5, [0, 1, 2, 3, 4, 5, 13, 14, 19], 2),
            (7, [0, 1, 2, 3, 4, 5, 6, 7, 12], 2),
            (11, list(range(9)), 1),
            (13, [*range(8), 9], 3),
            (17, list(range(9)), 10),
            (19, list(range(9)), 10)):
        exps = [max(strip(terminating_weight(r, q).denominator, p)[1]
                    for q in range(r+1)) for r in indices]
        out = []
        for width in (6, 9):
            z = determinant(indices[:width]) * p**sum(exps[:width])
            assert z.denominator % p != 0
            residue = z.numerator*pow(z.denominator, -1, p) % p
            assert residue
            out.append(residue)
        assert out[1] == expected
        small.append(dict(p=p, rows=indices, clearing=exps,
                          determinant6_mod_p=out[0], determinant9_mod_p=out[1]))
    return dict(large=large, small=small)


def check(p, a, m):
    assert p >= 5 and all(p % k for k in range(2, isqrt(p)+1))
    length, mod = p**a*m, p**(4*a)
    # units[i] = p-free part of i!, valuations[i] = v_p(i!).
    units, valuations = [1], [0]
    for i in range(1, 3*length+1):
        u, v = strip(i, p)
        units.append(units[-1]*u % mod)
        valuations.append(valuations[-1]+v)

    def term(n):
        k = valuations[2*n]+valuations[3*n]-5*valuations[n]
        assert k >= 0
        z = units[2*n]*units[3*n]*pow(units[n], -5, mod)
        return z*pow(p, k, mod)*pow(216, -n, mod) % mod

    sums = [0]
    for i in range(length):
        sums.append((sums[-1]+(6*i+1)*term(i)) % mod)
    epsilon = 1 if p % 3 == 1 else -1

    def defect(k, r):
        return sums[p**k*r] - p*epsilon*sums[p**(k-1)*r]

    digits, previous, digest = [], 0, sha256()
    for k in range(1, a+1):
        q = p**k
        assert (sums[q]-epsilon**k*q) % (q*p*p) == 0
        unit = 18*term(q)
        assert unit % p == 1 and defect(k, 1) % q**3 == 0
        c = (defect(k, 1)//q**3)*pow(unit, -1, q) % q
        assert (c-previous) % (q//p) == 0
        digits.append(c)
        previous = c
        for r in range(1, m+1):
            d = defect(k, r) % q**4
            end = term(q*r) % q
            assert d % q**3 == 0, (p, k, r, "3a")
            assert (d-18*q**3*c*r**3*end) % q**4 == 0, (p, k, r, "4a")
            digest.update(f"{p} {k} {r} {d} {end}\n".encode("ascii"))
    return dict(p=p, height=a, multipliers_through=m, terms=length,
                c_mod_p_to_a=digits, checks=a*m, sha256=digest.hexdigest())


def main():
    plans = [(5, 4, 83), (7, 3, 72), (11, 2, 121),
             (13, 2, 43), (29, 2, 31), (41, 2, 19)]
    rows = [check(*case) for case in plans]
    print(json.dumps(dict(matrices=minors(), powers=rows,
                          total_terms=sum(r["terms"] for r in rows),
                          total_checks=sum(r["checks"] for r in rows)),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
