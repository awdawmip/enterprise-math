"""Primitive points on locally soluble diagonal ternary conics, with prime support."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("run without -O")


def root(a, p):
    # Tonelli-Shanks on a nonzero square modulo the given prime.
    a %= p
    assert a
    if p == 2:
        return 1
    assert pow(a, (p-1)//2, p) == 1
    t, s = p-1, 0
    while t % 2 == 0:
        t //= 2
        s += 1
    x, u = pow(a, (t+1)//2, p), pow(a, t, p)
    if u != 1:
        z = 2
        while pow(z, (p-1)//2, p) != p-1:
            z += 1
        b = pow(z, t, p)
        while u != 1:
            i, w = 0, u
            while w != 1:
                w = w*w % p
                i += 1
            assert i < s
            d = pow(b, 1 << (s-i-1), p)
            x, b, s = x*d % p, d*d % p, i
            u = u*b % p
    assert (x*x-a) % p == 0
    return min(x, p-x)


def dot(a, u, v):
    return a[0]*u[0]*v[0] + a[1]*u[1]*v[1] + a[2]*u[2]*v[2]


def combine(x, k, y):
    return [a+k*b for a, b in zip(x, y)]


def impose(B, p, value):
    # Restrict the lattice with row basis B by one linear congruence.
    f = [value(v) % p for v in B]
    if not any(f):
        return
    j = next(i for i in range(3) if f[i])
    inv = pow(f[j], -1, p)
    for i in range(3):
        if i != j:
            B[i] = combine(B[i], -((f[i]*inv) % p), B[j])
    B[j] = [p*x for x in B[j]]
    assert all(value(v) % p == 0 for v in B)


def delta(B):
    u, v, w = B
    return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3])
               for i in range(3))


def reduce_lll(B, a):
    # Weighted Gram matrix with positive weights |a|. Exact delta=3/4.
    weights = tuple(map(abs, a))
    def g(i, j):
        return dot(weights, B[i], B[j])
    k = 1
    while k < 3:
        for j in range(k-1, -1, -1):
            if j == 0:
                num, den = g(k, 0), g(0, 0)
            else:
                num = g(2, 1)*g(0, 0) - g(2, 0)*g(1, 0)
                den = g(1, 1)*g(0, 0) - g(1, 0)**2
            assert den > 0
            t = (2*num+den)//(2*den)
            if t:
                B[k] = combine(B[k], -t, B[j])
        if k == 1:
            ok = 4*g(1, 1) >= 3*g(0, 0)
        else:
            ok = 4*(g(2, 2)*g(0, 0)-g(2, 0)**2) >= 3*(g(1, 1)*g(0, 0)-g(1, 0)**2)
        if ok:
            k += 1
        else:
            B[k], B[k-1] = B[k-1], B[k]
            k = max(1, k-1)


def solve_reduced(a, primes):
    M = abs(prod(a))
    B = [[1,0,0], [0,1,0], [0,0,1]]
    for p in primes:
        if M % p:
            continue
        i, j = [h for h in range(3) if a[h] % p]
        r = root(-a[j]*pow(a[i], -1, p), p)
        impose(B, p, lambda x: x[i]-r*x[j])
    assert abs(delta(B)) == M
    assert all(dot(a, u, v) % M == 0 for u in B for v in B)
    impose(B, 2, lambda x: dot(a, x, x)//M)
    assert abs(delta(B)) == 2*M
    reduce_lll(B, a)
    assert abs(delta(B)) == 2*M
    assert all(dot(a, x, x) % (2*M) == 0 for x in B)
    for x in B:
        if dot(a, x, x) == 0:
            return x
    for i, j, k in product(range(-3,4), range(-2,3), range(-2,3)):
        if (k, j, i) <= (0,0,0):
            continue
        x = [i*u+j*v+k*w for u, v, w in zip(*B)]
        if dot(a, x, x) == 0:
            return x
    raise ArithmeticError(("cylinder bound violated", a))


def point(original, primes):
    """Input primes include every prime factor of the three coefficients."""
    a = list(original)
    assert len(a) == 3 and all(a) and min(a) < 0 < max(a)
    scale = [F(1)]*3
    for p in primes:
        for i in range(3):
            while a[i] % (p*p) == 0:
                a[i] //= p*p
                scale[i] /= p
        zeros = [i for i in range(3) if a[i] % p == 0]
        if len(zeros) == 2:
            k = 3-sum(zeros)
            scale[k] *= p
            a[k] *= p*p
        if len(zeros) >= 2:
            a = [x//p for x in a]
    assert prod(primes) % prod(a) == 0
    assert len({original[i]*scale[i]**2/a[i] for i in range(3)}) == 1
    x = solve_reduced(a, primes)
    L = lcm(*(u.denominator for u in scale))
    v = [int(L*s)*y for s, y in zip(scale, x)]
    assert any(v) and dot(original, v, v) == 0
    c = gcd(*v)
    if next(t for t in v if t) < 0:
        c = -c
    return tuple(t//c for t in v)
