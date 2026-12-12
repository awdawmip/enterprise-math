"""Gourevitch WZ identity. The clearing grid is a finite algebraic proof."""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, factorial
from pathlib import Path
import json

HALF = Q(1, 2)


def w(x, y):
    u = x+y
    return 168*u**3 + 76*u**2 + 14*u + 1 - 16*x*x*(6*u+1)


def F(x, y):
    u = x+y
    value = ((1536*u+256)*x**4
             + (4608*u**2+4608*u+640)*x**3
             + (3840*u**3+8704*u**2+4416*u+512)*x**2
             + (128*u**4+3456*u**3+4736*u**2+1568*u+152)*x
             - 672*u**5-912*u**4+336*u**3+744*u**2+182*u+15)
    return -value*Q(1, 4)


def cleared(x, y):
    t, ell = x+y+HALF, x+y+1
    v, c, s = y-x-HALF, y+3*x+HALF, y+2*x+1
    left = t**3*(c*(c+1)*(c+2))**2*w(x+1, y)
    left -= 64*v*v*ell**3*s*s*(s+1)**2*w(x, y)
    right = v*v*t**3*c*c*F(x, y+1)
    right -= 64*ell**3*(s+1)**2*y*y*F(x, y)
    assert left == right
    return str(left)


def terms(m):
    """Exact terms b_0,...,b_m at X=m+1/2."""
    x = m+HALF
    b = [Q(1)]
    for j in range(m):
        ratio = ((j-m)**2*(j+m+1)**3*(j+3*m+2)**2 /
                 (64*(j+1)**2*(j+m+1+HALF)**3*(j+2*m+2)**2))
        b.append(b[-1]*ratio)
    value = sum(t*w(x, n) for n, t in enumerate(b))
    exact = Q(32*(2*m+1)**5*factorial(2*m)**5, factorial(m)**4*factorial(3*m+1)**2)
    assert value == exact
    return b


def atan_bounds(q, n):
    x = sum(Q((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n))
    y = x + Q((-1)**n, (2*n+1)*q**(2*n+1))
    return min(x, y), max(x, y)


def digits(places=90):
    # Machin's identity for pi and independent rational enclosures.
    a, b = atan_bounds(5, 80)
    c, d = atan_bounds(239, 30)
    plo, phi = 16*a-4*d, 16*b-4*c
    assert 3 < plo < phi < 4
    lo, hi = 32/phi**3, 32/plo**3
    term = lambda j: Q(comb(2*j, j)**7*w(0, j), 2**(20*j))
    # w(0,j+1) <= 8*w(0,j) for j>=1, giving a geometric bound 1/8.
    x = sum(term(j) for j in range(60))
    y = x + Q(8, 7)*term(60)
    assert x < hi and lo < y
    unit = 10**places
    q = int(lo*unit)
    assert int(hi*unit) == int(x*unit) == int(y*unit) == q
    return str(q//unit)+"."+str(q % unit).rjust(places, "0")


if __name__ == "__main__":
    grid = [cleared(x, y) for x in range(13) for y in range(13)]
    for m in range(64):
        terms(m)
    report = dict(source=sha256(Path(__file__).read_bytes()).hexdigest(),
                  exact_grid=len(grid), grid_values_sha256=sha256(
                      "\n".join(grid).encode("ascii")).hexdigest(),
                  terminating_checks=64, common_decimal_prefix=digits())
    print(json.dumps(report, indent=2))
