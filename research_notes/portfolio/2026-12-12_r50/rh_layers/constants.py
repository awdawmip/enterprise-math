"""Rational enclosures for the leading constant and first layer corrections."""
import json
from fractions import Fraction as F
from math import factorial


def require(condition):
    if not condition:
        raise ValueError("interval comparison failed")


def atan_bounds(q):
    steps = 42
    small = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(steps))
    return small, small+F(1, (2*steps+1)*q**(2*steps+1))


def grid(low, high):
    d = 10**45
    return F((low*d).__floor__(), d), F((high*d).__ceil__(), d)


def pi_and_log2():
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    pi = grid(16*a-4*d, 16*b-4*c)
    terms = 180
    s = sum(F(1, k*2**k) for k in range(1, terms+1))
    return pi, grid(s, s+F(1, (terms+1)*2**terms))


def show(low, high):
    d = 10**24
    a, b = (low*d).__floor__(), (high*d).__ceil__()
    require(0 <= b-a <= 2)
    return [a, b]


def main():
    (p, P), (s, S) = pi_and_log2()
    require(3 < p < P and 0 < s < S < 1 and P**2+S**2 < F(13, 4)**2)
    # d_m = Im((-log 2 + i pi)^m)/(pi m!). Bound the complex error
    # from replacing log 2 and pi by their lower endpoints via a^m-b^m.
    tau = F(13, 4)
    delta = P-p+S-s
    re, im = F(1), F(0)
    n = 52
    low, upper = F(0), F(0)
    first = []
    for m in range(1, n+1):
        re, im = -s*re-p*im, p*re-s*im
        error = m * tau**(m-1) * delta
        a = max(F(0), abs(im)-error)/(P*factorial(m))
        b = (abs(im)+error)/(p*factorial(m))
        low += a
        upper += b
        if m <= 5:
            first.append(dict(layer=m+1, scaled_absolute=show(2*s*a, 2*S*b)))
    tail = tau**(n+1) / (p*factorial(n+1)) / (1-tau/(n+2))
    lower, higher = 2*s*low, 2*S*(upper+tail)
    require(4*S < lower < higher < 20)
    print(json.dumps(dict(terms=n, denominator=10**24, first=first,
                          sharp_constant=show(lower, higher)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
