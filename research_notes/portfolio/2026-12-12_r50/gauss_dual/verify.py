"""Direct sums for the complementary-parameter and central congruences."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json


def valuation(x, p):
    assert x
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return x, v


def floor_log(n, p):
    v = 0
    while n >= p:
        n //= p
        v += 1
    return v


def sums(a, n, shift, p, mod):
    """Return C_n, p^shift S_n^+, p^shift B_n, all modulo mod.

    Keep the unit part of C separately so that later divisions by (k+1)^2
    are exact at the requested precision.  This uses no interpolation.
    """
    aa, den = a.numerator, a.denominator
    assert den % p
    unit = 1
    v = 0
    plus = minus = 0
    for k in range(n):
        assert v >= 0
        u, w = valuation(2*k+1, p)
        assert shift + v >= w
        plus = (plus + pow(p, shift+v, mod)*unit) % mod
        minus = (minus + pow(p, shift+v-w, mod)*unit*pow(u, -1, mod)) % mod
        num = (aa+k*den)*((k+1)*den-aa)
        if not num:
            return 0, plus, minus
        num, t = valuation(num, p)
        down, w = valuation((k+1)*den, p)
        v += t - 2*w
        unit = unit*num*pow(down, -2, mod) % mod
    assert v >= 0
    return pow(p, v, mod)*unit % mod, plus, minus


def residue(a, mod):
    return a.numerator*pow(a.denominator, -1, mod) % mod


def derivative(z, p, d):
    m = p**d
    return -sum(pow(i, -2, m) for i in range(1, residue(z, m)+1)
                if i % p) % m


def harmonic2(p, d):
    r = (d+2)//2
    n = p**r
    m = p**d*n*n
    s = 2*sum(pow(i, -1, m) for i in range(1, n) if i % p) % m
    assert s % (n*n) == 0
    return s//(n*n)


def check(p, d, m, a, h2):
    n = m*p**d
    assert m % p
    i = residue(-a, p)
    a1 = (a+i)/p
    shift = floor_log(2*n-1, p)
    scale = p**shift
    target = scale*p**(3*d)
    mod = target*p
    c, plus, minus = sums(a, n, shift, p, mod)
    _, plus1, minus1 = sums(a1, n//p, shift, p, mod)
    lplus = -(derivative(a/2-1, p, d)+derivative((1-a)/2-1, p, d))
    lplus = lplus*pow(2, -1, p**d) % (p**d)
    lminus = 2*derivative(-a, p, d) % (p**d)
    minus0 = minus*residue(1-2*a, mod) % mod
    m1 = minus1*residue(1-2*a1, mod) % mod
    assert plus % scale == minus0 % scale == m1 % scale == 0
    assert (plus - (-1)**i*plus1 - scale*n*n*c*lplus) % target == 0
    assert (minus0 - m1 - scale*n*n*c*lminus) % target == 0
    if a == Q(1, 2):
        assert minus1 % p == 0
        diff = (minus - minus1//p) % target
        assert diff == 7*h2*scale*n*n*c % target
        return diff//(scale*p**(2*d))
    return None


def main():
    tests = 0
    out = []
    for p, max_d in ((5, 5), (7, 4), (11, 3), (13, 3), (17, 2),
                     (19, 2), (23, 2), (29, 1), (31, 1), (37, 1),
                     (41, 1), (43, 1)):
        for d in range(1, max_d+1):
            h2 = harmonic2(p, d)
            assert h2 == harmonic2(p, d+1) % (p**d)
            cent = {}
            for m in (1, 2, 3, 4, p+1) if p**d < 130 else (1, 2):
                n = m*p**d
                params = [Q(1, 2), Q(1, 3), Q(1, 4), Q(-2, 3), Q(0),
                          Q(2), Q(1, 2)+p**(d+2),
                          Q(p**(3*d+2)-n//2), Q(-n+1), Q(-2*n)]
                if n < 120:
                    params.extend(Q(i, p+1) for i in range(p))
                for a in params:
                    val = check(p, d, m, a, h2)
                    tests += 1
                    if val is not None:
                        cent[str(m)] = val
            out.append(dict(p=p, d=d, H2=h2, central_over_p2d=cent))
    print(json.dumps(dict(sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                          parameter_cases=tests, layers=out), indent=2))


if __name__ == "__main__":
    main()
