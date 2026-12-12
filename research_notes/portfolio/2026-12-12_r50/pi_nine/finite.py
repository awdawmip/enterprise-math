"""Polynomial identities, integral p-adic power series and direct checks."""
from fractions import Fraction as Q
from math import comb, factorial, prod

# Entry [d][i] is the coefficient of X^i Y^(d-i) in 2F.
COEFFICIENTS = (
    (0,),
    (168, 42),
    (5408, 3124, 443),
    (78720, 71720, 20830, 1955),
    (674816, 846256, 377316, 70646, 4666),
    (3700480, 5969760, 3648280, 1044300, 137320, 6488),
    (13177856, 26329664, 20818480, 8226200, 1671160, 158672, 5248),
    (30078976, 72457088, 71426976, 36867600, 10507200, 1581888, 107104, 2288),
    (42270720, 120101120, 143428800, 92990240, 35094880, 7611264, 859968, 38752, 416),
    (33236992, 109340672, 154486912, 121932352, 58335872, 17069440, 2896000, 242240, 5760, 0),
    (11182080, 41932800, 68728320, 64371840, 37706880, 14148864, 3321600, 446080, 26240, 0, 0),
)


def F(x, y):
    return sum(c*x**i*y**(d-i) for d, row in enumerate(COEFFICIENTS)
               for i, c in enumerate(row)) * Q(1, 2)


def w(n):
    return 43680*n**4+20632*n**3+4340*n**2+466*n+21


def ratio(m, q):
    return Q(-(2*q+1)**5*(m+q+1)**5*(m-q)*prod(2*m+1+8*q+2*k for k in range(4)),
             512*(q+1)**5*(2*m+5+4*q)**5*(2*m+7+4*q)**5)


def wz():
    h = Q(1, 2)
    for x in range(17):
        assert F(0, x) == 4*x*(1+2*x)**5*w(x)
        assert F(x, 0) == x*(x+1)*(2*x+1)**4*Q(26*x*x+65*x+42, 2)
        for y in range(17):
            u = (y+x+h)**5*(x+4*y)*F(x+1, y)
            v = (x+h-y)*(x+2*y+2)**5*F(x, y)
            s = 32*(y+h)**5*(y+x+h)**5*(4*x+6*y+7)
            s *= prod(x+4*y+j for j in range(4))*(x+h-y)
            t = 32768*y**5*(4*x+6*y+1)*(x+2*y+1)**5*(x+2*y+2)**5
            assert u-v == s+t
    sums = []
    for m in range(15):
        x = m+h
        c = 1/(x*(1+x)**5)
        total = 0
        for q in range(m+1):
            total += c*F(x, q)
            c *= ratio(m, q)
        assert total == 128*Q((2*m+1)*comb(2*m, m), 4**m)**4
        sums.append(str(total))
    return dict(grid=17, sums=sums)


def mod(t, modulus):
    return t.numerator*pow(t.denominator, -1, modulus) % modulus


def power_sum(r):
    # P_r(y) = sum_{0<=i<y} i^r = (y^(r+1)-sum_{i<r} C(r+1,i) P_i)/(r+1)
    a = []
    for j in range(r+1):
        v = [Q(0)]*(j+1)+[Q(1)]
        for i, poly in enumerate(a):
            for k, c in enumerate(poly):
                v[k] -= comb(j+1, i)*c
        a.append([c/(j+1) for c in v])
    return a[-1]


def three():
    m = 3**6
    log2 = sum((-1)**(j+1)*Q(3**j, 2*j) for j in range(1, 12))
    j0 = [Q(0)]*12
    j0[1] = log2
    for r in range(1, 11):
        c = (-1)**(r+1)*Q(3**r, r)*(1+Q(1, 2**r))
        for j, v in enumerate(power_sum(r)):
            j0[j] += c*v
    jh = [(2**k-1)*v for k, v in enumerate(j0)]
    jh[1] -= 4*log2
    a = [mod(v, m) for v in j0]
    b = [mod(v, m) for v in jh]
    assert a == [0, 90, 0, 15, 0, 405, 0, 486, 0, 0, 0, 0]
    assert b == [0, 480, 0, 105, 0, 162, 0, 486, 0, 0, 0, 0]
    log_c = {}
    for n in range(len(a)):
        for i in range(n+1):
            j = n-i
            v = comb(n, i)*((5+(-1)**i)*b[n]+(4**j-5*2**j)*a[n])
            if i == 0:
                v += 5*(b[n]-a[n])
                if n == 1:
                    v -= 20*mod(log2, m)
            if v % m:
                log_c[i, j] = v % m
    assert all(c % 3 == 0 for c in log_c.values())
    # log(C) = L + L^3/3 + terms of higher valuation in degree 3.
    for i in range(4):
        v = comb(3, i)*log_c[1, 0]**i*log_c[0, 1]**(3-i)//3
        assert (log_c.get((i, 3-i), 0)-v) % 27 == 0
    result = {}
    power = {(0, 0): 1}
    for k in range(11):
        fac = mod(Q(3**k, factorial(k)), m)
        for key, v in power.items():
            result[key] = (result.get(key, 0)+fac*v) % m
        nxt = {}
        for (i, j), v in power.items():
            for (a1, b1), w1 in log_c.items():
                key = i+a1, j+b1
                nxt[key] = (nxt.get(key, 0)-v*(w1//3)) % m
        power = {key: v for key, v in nxt.items() if v}
    assert all(not c % (3**min(6, sum(key))) for key, c in result.items())
    def triples(poly):
        return [[i, j, c] for (i, j), c in sorted(poly.items()) if c]
    return dict(mod=m, log2=mod(log2, m), j0=a, jh=b,
                log_c=triples(log_c), inverse=triples(result))


def direct(p, d, width=6):
    modulus = p**(9*d+48)
    targets = {p**a*j for a in range(d+1) for j in range(1, width+1)}
    data = {}
    u, v, b = 1, 0, 0
    for k in range(1+max(targets)):
        if k in targets:
            data[k] = b, u, v
        b = (b+w(k)*u*pow(p, v, modulus)) % modulus
        c = (2*k+1)**7*(4*k+1)*(4*k+3)
        e = (k+1)**9*2**23
        while c % p == 0:
            c //= p
            v += 1
        while e % p == 0:
            e //= p
            v -= 1
        assert v >= 0
        u = u*c*pow(e, -1, modulus) % modulus

    report = []
    z = 9-(p == 5)
    for a in range(1, d+1):
        values = []
        for j in range(1, width+1):
            n = p**a*j
            full, unit, v = data[n]
            assert v == data[j][2]
            t = n//p
            e = v+z
            while t % p == 0:
                t //= p
                e += 9
            diff = (full-p**4*data[n//p][0]) % modulus
            assert modulus % (p**(e+6)) == 0 and diff % (p**e) == 0
            values.append(diff//p**e*pow(t**9*unit, -1, p**6) % p**6)
        report.append(values)
    assert len({x % p for row in report for x in row}) == 1
    return dict(p=p, depth=d, exponent=z, first_digit=report[0][0] % p, values=report)


def roots(rec):
    p = rec["p"]
    assert p in (31, 37)
    m = p**6
    vals = rec["values"][0]
    coeff = [0]*6
    for j, y in enumerate(vals, 1):
        a = [1]
        den = 1
        for k in range(1, 7):
            if j == k:
                continue
            a = [u-k*v for u, v in zip([0]+a, a+[0])]
            den *= j-k
        coeff = [(u+v*y*pow(den, -1, m)) % m for u, v in zip(coeff, a)]
    assert all(not c % (p**i) for i, c in enumerate(coeff))
    assert coeff[0] % p == 0 and coeff[1] % (p**2) != 0
    def value(x):
        return sum(c*x**i for i, c in enumerate(coeff)) % m
    for a, row in enumerate(rec["values"]):
        assert all(value(j*p**a) == c for j, c in enumerate(row, 1))
    digit = 0
    digits = []
    for k in range(5):
        good = [digit+i*p**k for i in range(p) if value(digit+i*p**k) % p**(k+2) == 0]
        assert len(good) == 1
        digit = good[0]
        digits.append(digit)
    return dict(p=p, coeff=coeff, roots=digits)
