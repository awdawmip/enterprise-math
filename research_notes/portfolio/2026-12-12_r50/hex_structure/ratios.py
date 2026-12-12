"""Checks on finite scales and a complete periodic truncation of the joint law."""
import json
from collections import Counter
from fractions import Fraction as Q
from math import gcd, isqrt, lcm, prod


def factors(n):
    ans = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            ans.append(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        ans.append(n)
    return ans


def mu_divisors(primes):
    arr = [(1, 1)]
    for p in primes:
        arr.extend([(d*p, -mu) for d, mu in arr])
    return arr


def scales(t):
    m = 4**t
    s, U = m-1, 2*m-1
    a = s//3
    # Number b of k >= 0 satisfying k(k+1) < a.
    b = (isqrt(4*(a-1)+1)+1)//2
    assert (b-1)*b < a <= b*(b+1)
    fs, fu = factors(s), factors(U)
    left = sum(mu*((2*a)//d - a//d) for d, mu in mu_divisors(fs))
    cyclic = sum(mu*(((2*b-1)//d+1)//2) for d, mu in mu_divisors(fu))
    if t <= 9:
        assert left == sum(gcd(q, s) == 1 for q in range(a+1, 2*a+1))
    if t <= 14:
        assert cyclic == sum(gcd(2*k+1, U) == 1 for k in range(b))
    X = Q(left, a)
    Y = Q(2*cyclic+3, 2*b+3)
    A = prod(Q(p-1, p) for p in fs)
    B = prod(Q(p-1, p) for p in fu)
    assert abs(X-A) <= Q(2**len(fs), a)
    assert abs(Y-B) <= Q(2*2**len(fu)+3, 2*b+3)
    return dict(t=t, m=m, s_primes=fs, U_primes=fu, b=b, cyclic_pairs=cyclic,
                old_left=str(X), cyclic_share=str(Y), A=str(A), B=str(B))


def order(g, p):
    y = g % p
    for i in range(1, p):
        if y == 1:
            return i
        y = y*g % p
    raise ArithmeticError


def truncated(limit):
    primes = [n for n in range(3, limit+1, 2) if factors(n) == [n]]
    d = {p: order(4, p) for p in primes}
    e = {p: order(2, p) for p in primes if order(2, p) % 2}
    period = lcm(*d.values(), *e.values())
    a, b = prod(d), prod(e)
    counts = Counter()
    for t in range(period):
        x = prod(p-int(t % h == 0) for p, h in d.items())
        y = prod(p-int((2*t+1) % h == 0) for p, h in e.items())
        counts[x, y] += 1
    mean_x = Q(sum(n*x for (x, y), n in counts.items()), period*a)
    mean_y = Q(sum(n*y for (x, y), n in counts.items()), period*b)
    mean_xy = Q(sum(n*x*y for (x, y), n in counts.items()), period*a*b)
    ratio = mean_xy / (mean_x * mean_y)
    assert ratio <= Q(399, 400)
    # Every pair of upper threshold events in this finite law.
    nx = sorted({x for x, _ in counts})
    ny = sorted({y for _, y in counts})
    for u in nx:
        for v in ny:
            both = sum(n for (x, y), n in counts.items() if x >= u and y >= v)
            one = sum(n for (x, y), n in counts.items() if x >= u)
            two = sum(n for (x, y), n in counts.items() if y >= v)
            assert both * period <= one * two
    return dict(primes_up_to=limit, d=d, e_odd=e, period=period, distinct_pairs=len(counts),
                thresholds_checked=len(nx)*len(ny), EX=str(mean_x), EY=str(mean_y),
                EXY=str(mean_xy), ratio=str(ratio))


if __name__ == "__main__":
    print(json.dumps(dict(frozen=[scales(t) for t in range(1, 21)],
                          truncations=[truncated(n) for n in (7, 23, 43)]), indent=2))
