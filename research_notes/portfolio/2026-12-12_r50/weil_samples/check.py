"""Finite exact checks and outward-rounded enclosure of the first central sample."""
import json
from fractions import Fraction as F
from math import comb, factorial, isqrt, prod

if not __debug__:
    raise RuntimeError("Use normal Python assertions")

S = 10**40


def up(n, d):
    assert d > 0
    return -(-n // d)


class Ball:
    """Closed interval [lo / S, hi / S]. All products and divisions round out."""
    def __init__(self, lo, hi):
        assert type(lo) is type(hi) is int and lo <= hi
        self.lo = lo
        self.hi = hi

    def __neg__(self):
        return Ball(-self.hi, -self.lo)

    def __add__(self, y):
        y = box(y)
        return Ball(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return box(y) + (-self)

    def __mul__(self, y):
        y = box(y)
        w = [a * b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return Ball(min(w) // S, up(max(w), S))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        assert y.lo > 0
        return self * Ball(S*S // y.hi, up(S*S, y.lo))

    def __rtruediv__(self, y):
        return box(y) / self

    def extend(self, r):
        n = box(r).hi
        return Ball(self.lo - n, self.hi + n)

    def record(self):
        assert self.hi - self.lo < S // 10**15
        return [self.lo, self.hi]


def box(x):
    if isinstance(x, Ball):
        return x
    x = F(x)
    return Ball(x.numerator*S // x.denominator, up(x.numerator*S, x.denominator))


def atan_inv(q):
    v = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(40))
    return box(v).extend(F(1, 81*q**81))


PI = 16*atan_inv(5) - 4*atan_inv(239)
assert 3*S < PI.lo <= PI.hi < 4*S


def log_small(x):
    y = (x-1)/(x+1)
    assert F(0) <= y <= F(1, 3)
    a = sum(2*y**(2*i+1)/(2*i+1) for i in range(48))
    return box(a).extend(2*y**97/(97*(1-y*y)))


def log_int(n):
    j = n.bit_length()-1
    return log_small(F(n, 2**j)) + j*log_small(F(2))


def root(n):
    m = isqrt(n*S*S)
    return Ball(m, m+1)


def exp(x):
    z = box(x)/128
    assert -S <= z.lo <= z.hi <= S
    b = box(1)
    for j in range(40, 0, -1):
        b = 1 + b*z/j
    b = b.extend(F(3, factorial(41)))
    for _ in range(7):
        b = b*b
    return b


def cos(x):
    x = box(x)
    assert -9*S <= x.lo <= x.hi <= 9*S
    b = box(1)
    for j in range(50, 0, -1):
        b = 1 - b*x*x/((2*j-1)*(2*j))
    return b.extend(F(9**102, factorial(102)))


def transform(g):
    """Trapezoid with mesh 1/8 and 33 nonnegative nodes."""
    amplitudes = []
    for j in range(33):
        u = box(F(j, 8))
        amplitudes.append(exp(-g*(exp(u)+exp(-u))/2))

    def evaluate(v):
        assert -2*S <= v.lo <= v.hi <= 2*S
        a = sum(amplitudes[j]*cos(j*v/8) for j in range(1, 33))
        return ((amplitudes[0]+2*a)/(16*PI)).extend(F(1, 10**18))
    return evaluate


def sample():
    assert exp(1).lo*10 > 27*S and exp(1).hi < 3*S
    assert 54*S < exp(4).lo <= exp(4).hi < 55*S
    q = F(27, 10)
    alias = 18/(q**48 - 1)
    tails = 2*q**(-54)/(1-q**(-6))
    assert alias+tails < F(1, 10**18)
    kernel = transform(box(2))
    a = box(0)
    terms = []
    for p in range(2, 55):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        n = p
        while n <= 54:
            h = kernel(2-log_int(n))
            a += log_int(p) / root(n)*h*h
            terms.append(n)
            n *= p
    g = 4*cos(F(1, 4))
    assert 2*S < g.lo < g.hi < 4*S
    main = exp(1)*transform(g)(box(0))
    return dict(t=2, prime_powers=sorted(terms), denominator=S,
                finite=a.record(), main=main.record(), difference=(a-main).record())


def interpolation():
    rows = []
    total = 0
    for j in range(1, 13):
        h, n = 2**j, 128*(j+1)
        first, last = 1-h, h*n+h-1
        total += last-first+1
        assert total <= 2*h*(n+2)
        assert 2*h+2 <= 2**(j+2) and 8*2*(j+1)*8 <= n
        rows.append([j, first, last, total])
    cases = 0
    for h in (2, 4, 8, 16, 32):
        ds = range(1-h, h+1)
        for x in (F(0), F(2, 7), F(1, 2), F(10, 11), F(1)):
            lag = [prod((x-i)/(d-i) for i in ds if d != i) for d in ds]
            assert sum(map(abs, lag)) <= 3*(1+sum(F(1, i) for i in range(1, h)))
            assert abs(prod(x-i for i in ds)) <= factorial(h)**2
            for k in range(2*h):
                assert sum(w*d**k for d, w in zip(ds, lag)) == x**k
                cases += 1
            assert comb(2*h, h) == factorial(2*h)//factorial(h)**2
    return dict(blocks=rows, exact_monomial_checks=cases)


if __name__ == "__main__":
    print(json.dumps({"A": sample(), "interpolation": interpolation()}, indent=2))
