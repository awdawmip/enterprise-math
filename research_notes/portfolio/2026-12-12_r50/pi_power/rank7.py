"""Finite obstruction for WZ deformations and finite-depth rank-seven proofs."""
from math import comb
from hashlib import sha256
import json


def weight(n):
    return 1 + n*(14+n*(76+168*n))


def rank(a, p):
    pivots = []
    for row in a:
        row = row[:]
        for k, u in pivots:
            row = [(y-row[k]*v) % p for y, v in zip(row, u)]
        j = next((k for k, v in enumerate(row) if v % p), None)
        if j is not None:
            pivots.append((j, [v*pow(row[j], -1, p) % p for v in row]))
    return len(pivots)


def deformation(upper, lower, r, p):
    half = pow(2, -1, p)
    x = (r+half) % p
    a, b, c = upper
    d, e, f = lower
    val = [0]*4
    cur = 1
    for n in range(r+1):
        for k in range(4):
            val[k] = (val[k] + cur*n**k) % p
        num = (n-r)**a * (n+half)**b * (n+r+1)**c
        den = 64*(n+1-x)**d * (n+1)**e * (n+1+x)**f
        cur = cur*num*pow(den, -1, p) % p
    t = (2*r+1)*comb(2*r, r)*pow(4, -r, p) % p
    return [sum(v*w for v, w in zip(val, (1, 14, 76, 168))) % p] + [
        x**i * val[j] % p for i in (1, 2, 3) for j in range(4-i)] + [(-t**3) % p]


def obstruction():
    p = 65537
    assert all(p % k for k in range(2, 257))
    triples = [(a, b, 7-a-b) for a in range(8) for b in range(8-a)]
    tested, bad = 0, []
    for upper in triples:
        if upper[0] == 0:
            continue
        for lower in triples:
            if lower[1] == 0:
                continue
            tested += 1
            a = [deformation(upper, lower, r, p) for r in range(10)]
            if rank(a, p) != 8:
                bad.append((upper, lower))
    return {"modulus": p, "tested": tested, "exceptions": bad}


def valuation_factorial(n, p):
    ans = 0
    while n:
        n //= p
        ans += n
    return ans


def step(n, p, m, unit, valuation):
    # b_(n+1)/b_n = ((2n+1)/(n+1))^7 / 2^13.
    top, bot = 2*n + 1, n+1
    while top % p == 0:
        top //= p
        valuation += 7
    while bot % p == 0:
        bot //= p
        valuation -= 7
    unit = unit * pow(top, 7, m) * pow(8192*pow(bot, 7, m), -1, m) % m
    assert valuation >= 0
    return unit, valuation


def values(p, d, size, poly=None):
    # g(q) = sum_(i<p) b_(pq+i) w(pq+i)/b_q - chi p^3 w(q)
    m = p**(d + valuation_factorial(size-1, p))
    unit = big = 1
    v = w = 0
    sign = (-1)**((p-1)//2)
    samples = []
    for q in range(size):
        assert w == v
        row = 0
        for n in range(p*q, p*q+p):
            assert w >= v
            if poly is None:
                val = weight(n)
            else:
                val = 0
                for t in reversed(poly):
                    val = (val*n + t) % m
            row += big * pow(p, w-v, m) * val
            big, w = step(n, p, m, big, w)
        sub = sign*p**3*weight(q) if poly is None else 0
        samples.append((row*pow(unit, -1, m) - sub) % m)
        unit, v = step(q, p, m, unit, v)
    return samples, m


def interpolate(p, d, size, poly=None):
    data, m = values(p, d, size, poly)
    target = p**d
    coeff = [0]*size
    term = [1]
    unit = pp = 1
    for k in range(size):
        if k:
            u = k
            while u % p == 0:
                pp *= p
                u //= p
            unit = unit*u % target
        assert data[0] % pp == 0
        scalar = data[0] // pp * pow(unit, -1, target) % target
        if scalar:
            for j, v in enumerate(term):
                coeff[j] = (coeff[j]+scalar*v) % target
        if k+1 != size:
            term = [(x-k*y) % target for x, y in zip([0]+term, term+[0])]
            data = [(y-x) % m for x, y in zip(data, data[1:])]
    return coeff


def divide(g, p, d):
    # D(Y^j) = z(Y+1/2)^7 (Y+1)^j - Y^(j+7)
    m = p**d
    z = pow(64, -1, m)
    unit = pow(z-1, -1, m)
    poly = [z * comb(7, i) * pow(2, i-7, m) % m for i in range(8)]
    last = len(g)-8
    series = [comb(last, i) % m for i in range(last+1)]
    h = [0]*(last+1)
    for j in range(last, -1, -1):
        top = g[j+7]*unit % m
        h[j] = top
        if top:
            g[j+7] = (g[j+7]+top) % m
            for k, a in enumerate(poly):
                t = a*top % m
                for i, b in enumerate(series):
                    g[i+k] = (g[i+k]-t*b) % m
        assert g[j+7] == 0
        if j:
            for i in range(1, j):
                series[i] = (series[i]-series[i-1]) % m
            series.pop()
    return h, g[:7]


def digest(coeff):
    return sha256(",".join(map(str, coeff)).encode("ascii")).hexdigest()


def profile(p, a):
    assert p >= 5 and p != 7 and all(p % k for k in range(2, p))
    d = 7*a
    coeff = interpolate(p, d, 4*d)
    assert all(t % (p**7) == 0 for t in coeff)
    check = digest(coeff)
    h, rem = divide(coeff, p, d)
    assert not any(rem), (p, rem)
    assert all(t % (p**7) == 0 for t in h)
    return {"p": p, "max_a": a, "digits": d, "grid": 4*d,
            "g_sha256": check, "preimage_sha256": digest(h),
            "preimage_mod_p8_first": h[0] % (p**8),
            "remainder": rem}


def iterate(p, a):
    d = 7*a
    grid = d*(6 if p == 3 else 4)
    g = None
    seq = []
    for j in range(1, a+1):
        g = interpolate(p, d, grid, g)
        assert not any(v % p**(7*j) for v in g)
        seq.append(digest(g))
    return {"p": p, "max_a": a, "digits": d, "grid": grid,
            "iteration_sha256": seq}


if __name__ == "__main__":
    tests = [profile(p, 24 if p in (5, 11) else 12)
             for p in (5, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)]
    bad = obstruction()
    assert not bad["exceptions"]
    singular = [iterate(p, 8 if p in (3, 7) else 3) for p in (3, 5, 7, 11)]
    print(json.dumps({"obstruction": bad, "depths": tests,
                      "direct_iterations": singular}, indent=2))
