#!/usr/bin/env python3
"""Rational verification of the norm-seven roots and the two zero-free rectangles."""
from fractions import Fraction as F
from math import comb, factorial
from hashlib import sha256
from pathlib import Path
from json import dumps
from real import constants, LO, HI, BASE


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-3*b*d, a*d+b*c


def power(z, n):
    x = (F(1), F(0))
    for _ in range(n):
        x = mul(x, z)
    return x


def norm(z):
    a, b = z
    return a*a+3*b*b


def distance(z, w):
    return norm((z[0]-w[0], z[1]-w[1]))


def atanh(u):
    assert 0 < u < 1
    a = sum(u**(2*j+1)/(2*j+1) for j in range(48))
    return a, a + u**97/(97*(1-u*u))


def atan(u):
    assert 0 < u < 1
    a = sum((-1)**j*u**(2*j+1)/(2*j+1) for j in range(16))
    return a, a + u**33/33


def roots():
    centers = [
        (46079124138754, -8236430411030),
        (39256709497608, 17306870694672),
        (-6527042050891, 30661510253640),
        (-52241341650954, 11090074710058),
        (-40260555022879, -21787537359287),
        (13693105088362, -29034487888053),
    ]
    centers = [[F(t, 10**14) for t in z] for z in centers]
    radius = F(1, 10**11)
    b = tuple(t/7 for t in power((F(5, 2), F(1, 2)), 6))
    assert norm(b) == 49**2
    remainder = 49*sum(comb(6, j)*radius**j for j in range(2, 7))
    assert remainder < radius/2
    for i, z in enumerate(centers):
        assert norm(z) < 1
        assert all(distance(z, w) > (2*radius)**2 for w in centers[:i])
        u, v = mul(b, power(z, 6))
        assert norm((1-F(6, 7)*z[0]-u, -F(6, 7)*z[1]-v)) < (radius/2)**2
        u, v = mul(b, power(z, 5))
        assert norm((-F(6, 7)-6*u, -6*v)) > 1
        if i:
            assert norm(z)-3*radius > F(49, 100)**2
    assert F(49, 100)**500 * 7**187 > 1
    assert 13**187 * F(2, 5)**500 > 1
    assert 13**122 * F(11, 20)**500 > 1

    x, y = centers[0]
    u, v = norm((x, y))-3*radius, norm((x, y))+3*radius
    l, h = atanh(F(3, 4))
    lo = atanh((1-v)/(1+v))[0]/(2*h)
    hi = atanh((1-u)/(1+u))[1]/(2*l)
    assert F(37465508, 10**8) < lo < hi < F(37465510, 10**8)
    a = F(1732050807568, 10**12)
    b = a + F(1, 10**12)
    assert a*a < 3 < b*b and x > radius and y < -radius
    lo = atan((-a*y-radius)/(x+radius))[0]/(2*h)
    hi = atan((-b*y+radius)/(x-radius))[1]/(2*l)
    assert F(15429135, 10**8) < lo < hi < F(15429137, 10**8)
    x = F(187, 500)
    terms = [(a, b) for a in range(3) for b in range(1, 10)
             if (a or b == 1) and (a+6*b)*x-2*b <= 1]
    assert terms == [(0, 1), (1, 1), (1, 2), (2, 1)]
    assert 10*(6*x-2) > 1
    for a, b in terms:
        assert F(155, 1000)*(a+6*b) < HEIGHT[b]
    return {"Q": 7, "disks": len(centers), "disk_radius": str(radius),
            "sigma_times_1e8": [37465508, 37465510],
            "t_times_1e8": [15429135, 15429137], "channels_a_b": terms}


N = 32
HEIGHT = {1: F(5, 4), 2: F(101, 50)}
D = 1 << 144


def exponential():
    def t(num, last):
        return sum((-F(num, BASE*N))**j/factorial(j) for j in range(last+1))
    l, u = t(HI, 17), t(LO, 16)
    a, b = (l*D).__floor__(), (u*D).__ceil__()
    assert 0 < a < b < D
    low, high = [D], [D]
    for _ in range(8*N*7):
        low.append(a*low[-1]//D)
        high.append(-((-b*high[-1])//D))
    return low, high


def rectangles():
    lo, hi = exponential()
    bounds = {}
    assert (F(8, 7)**7)/36 < F(1, 2)
    for b, height in HEIGHT.items():
        k = 3*b
        assert F(3**k, 36**2)+F(4**k, 36**3)+F(2*7**(k+1), 36**6) < 1
        result = F(0)
        for j in range(N, 8*N):
            a = lo[j+1]
            z = hi[j]
            for n, sign in [(3, (-1)**b), (4, 1)]:
                a += sign*n**k*(lo[(j+1)*n] if sign > 0 else hi[j*n])
                z += sign*n**k*(hi[j*n] if sign > 0 else lo[(j+1)*n])
            err = 2*7**(k+1)*hi[j*7]
            a -= err
            z += err
            assert z >= a > 0
            l, r = F(j, N), F(j+1, N)
            w = height**2*(r-1)**2/r
            g = max(F(-1), 1-w/2+w*w/24-w**3/720)
            lower = 2*l**(k-1)*a if g >= 0 else (1+r)*r**(k-1)*z
            result += (g*lower)/(N*D)
        # At t>=8 the absolute integrand is at most 4*t^k*exp(-c*t).
        tail = 4*8**k*F(hi[8*N], D)/(F(LO, BASE)-F(k, 8))
        result -= tail
        assert result > F(1, 100)
        bounds[b] = {"height": str(height),
                     "lower_bound_times_1e9_floor": (result*10**9).__floor__()}
    return bounds


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    constants()
    path = Path(__file__)
    answer = {"script_sha256": sha256(path.read_bytes()).hexdigest(),
              "real_py_sha256": sha256(path.with_name("real.py").read_bytes()).hexdigest(),
              "local": roots(), "completed_real_part": rectangles()}
    print(dumps(answer, ensure_ascii=False, indent=2))
