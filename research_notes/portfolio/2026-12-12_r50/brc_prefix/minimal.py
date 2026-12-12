"""Deterministic existence certificates, disjoint from timing and selection.

For each primitive multiplier choose the least rational slope, then construct
one 48-bit product with this multiplier as its only immediate hit in 1..1000.
No search over prefix policies.
"""
import hashlib
from fractions import Fraction
from math import gcd, isqrt

from laws import primitives
from prefix import M, T, sanity


def divisors():
    primes = []
    for n in range(2, 32769):
        if all(n % r for r in primes if r * r <= n):
            primes.append(n)
    return primes


DIVISORS = divisors()


def prime(n):
    assert 2 <= n <= 2 ** 30
    for r in DIVISORS:
        if r * r > n:
            break
        if n % r == 0:
            return False
    return True


def above(n):
    while not prime(n):
        n += 1
    return n


def construct(m, ratio):
    u, v = ratio.numerator, ratio.denominator
    d = 1 if u * v % 2 else 2
    assert d * d * u * v == m
    # Aim inside the interval where h=1 passes but h=2 fails.
    coeff = 24 if d == 1 else 17
    p = isqrt(7 * T * v // (5 * u))
    for trial in range(1, 1001):
        p = above(p + 1)
        radius = isqrt(u * p * coeff ** 2) // 10
        q = above((u * p + (radius if u == v else -radius)) // v)
        if q <= p or q > max(u, 2) * p or not (T <= p * q < 2 * T):
            continue
        if u != v and v * q > u * p:
            continue
        gap2 = (d * (u * p - v * q)) ** 2
        denom = 4 * d * (u * p + v * q)
        if gap2 < denom - 4 and 4 * gap2 >= 2 * denom - 4:
            return p, q, trial
    raise ArithmeticError((m, ratio))


def direct(N):
    hits = []
    for j in range(1, M + 1):
        x = isqrt(j * N - 1) + 1
        z = isqrt(x * x - j * N)
        if x * x - j * N == z * z:
            assert 1 < gcd(x - z, N) < N
            hits.append(j)
    return hits


def main():
    full = primitives()
    minimal = {}
    for pair, (_, m) in full.items():
        a = Fraction(*pair)
        minimal[m] = min(a, minimal.get(m, a))
    assert len(minimal) == 625
    cert = {}
    lines = []
    trials = 0
    for m, ratio in sorted(minimal.items()):
        x, y, count = construct(m, ratio)
        assert prime(x) and prime(y) and x < y and (x * y).bit_length() == 48
        assert direct(x * y) == [m]
        cert[m] = (x, y)
        lines.append(f"{m},{ratio.numerator},{ratio.denominator},{x},{y}\n")
        trials += count
    print("singleton certificates", len(cert), "construction tries", trials)
    print("sha256(m,u,v,p,q)", hashlib.sha256("".join(lines).encode()).hexdigest())
    plans = sanity()
    print("integer A, necessary multipliers, included by S1 L20 K98 B134")
    last_count = -1
    for A in range(2, M + 1):
        needed = {m for m, ratio in minimal.items() if ratio <= A}
        assert all(cert[m][1] <= cert[m][0] * A for m in needed)
        assert len(needed) >= last_count
        last_count = len(needed)
        if A in (2, 3, 4, 5, 6, 10, 20, 50, 100, 1000):
            print(A, len(needed), *(len(needed & set(seq[:b])) for seq, b in plans.values()))


if __name__ == "__main__":
    main()
