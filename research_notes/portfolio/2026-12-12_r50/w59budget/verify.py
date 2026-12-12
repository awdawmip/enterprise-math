"""Rational checks of the inequalities in the allocation proof.

This script does not generate the spectral sequence or evaluate a target.
"""
from fractions import Fraction as Q
import json


def moments():
    m = [Q(1), Q(1, 3), Q(8, 45), Q(4, 35)]

    def test(p, start=0):
        return sum(x*y for x, y in zip(p, m[start:], strict=False))

    f, g, t = Q(8, 15), Q(7, 30), Q(20, 49)
    assert test([-f, 1], 1) == 0
    assert test([-g, 1]) == test([-g, 1], 1)
    assert test([-t, 1], 1) == test([-t, 1], 2)
    u, v = Q(52, 63), Q(92, 945)
    assert test([v, -u, 1]) == test([v, -u, 1], 1) == 0
    p2 = (m[2]-m[1]**2)/(m[1]-m[1]**2)
    assert p2 == Q(3, 10)
    return f, g, t, u, v, p2


def bounds():
    f, g, t, u, v, q = moments()
    assert 2*(16**2) < (32-9)**2
    assert 2*(16**2) > (32-Q(47, 5))**2
    assert 1-Q(3, 16) > Q(9, 10)**2
    assert Q(5, 47)-Q(5, 912) > Q(1, 10)

    def D3(x):
        return (1-x)*(1-f*x)*(1-g*x)

    x = Q(5, 128)
    upper = {
        'n>=3, M<=n-2': Q(5, 32)/(1-Q(5, 32))**3,
        'n=3, M=2': Q(5, 8)*4*q*(1-q)*(1-Q(9, 256))**3/D3(Q(5, 32)),
        'n=4, M=3': Q(5, 8)*(1-Q(9, 1024))**4/((1-x)*(1-u*x)*(1-t*x)),
        'n>=5, M=n-1': Q(5, 8)/(1-Q(5, 512))**5,
    }
    assert Q(32, 55) > Q(3, 4)**2
    lower = {
        'n>=4, M>=n': 9*q*(1-q)*(1-Q(5, 512))**10,
        'n=3, M=3': 9*Q(15, 64)*(1-x)**8,
        'n=3, M>=4': 36*q*(1-q)*(1-x)**10,
        'n=2, M>=3': 36*q*(1-q)*(1-Q(5, 32))**8,
        'n=2, M=2': 9*q*(1-q)*(1-Q(5, 32))**6*Q(3, 4)/D3(Q(1, 2)),
    }
    assert max(upper.values()) < Q(100, 151)
    assert min(lower.values()) > Q(151, 100)
    assert 4*Q(27, 32)**2 > 1
    return dict(upper=upper, lower=lower, low_order_coefficients=[f, g, t, u, v, q])


def isolation():
    # Isolate the smaller root of X^2-8X+8 and three square roots.
    h = Q(1, 10**5)
    a, b, c, d = (v*h for v in (117157, 108239, 115470, 109544))
    assert a*a-8*a+8 > 0 > (a+h)**2-8*(a+h)+8
    assert b*b < a and (b+h)**2 > a+h
    assert c*c < Q(4, 3) < (c+h)**2
    assert d*d < Q(6, 5) < (d+h)**2
    first = Q(15, 2)*(a-b-h)*(c+d)
    ratio = (c+d+2*h)/(a+b)
    last = Q(15, 2)*(a+h)*(a+h-1)
    assert first > Q(3, 2) and ratio < 1 and last < Q(151, 100)
    assert 2 < (5*(Q(1, 2)-Q(1, 64))-1)**2
    return dict(first_lower=first, ratio_upper=ratio, second_upper=last)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be active")
    print(json.dumps(dict(**bounds(), exceptional=isolation()), default=str,
                     sort_keys=True, indent=2))
