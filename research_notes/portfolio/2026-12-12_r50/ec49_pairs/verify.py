"""Exact EC49 checks using integers and rational arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import comb, gcd, isqrt
from pathlib import Path
import json


H = 110
UNITS = [u for u in range(H) if gcd(u, H) == 1]
INVERSE = {u: pow(u, -1, H) for u in UNITS}


def phi(n):
    return sum(gcd(a, n) == 1 for a in range(n))


def raw(h, n):
    # The two projective slope lists, with infinity admitted in both.
    if (9*h+10*n) % 11 == 0:
        return False
    if h % 5 == 0:
        assert n % 5
        return True
    slope = (n*pow(h, -1, 5)) % 5
    return slope in ((0, 3, 4) if h % 2 == 0 else (2, 3, 4))


S = {y for y in range(H) if y % 11 != 10
     and y % 5 in ((0, 1, 4) if y % 2 == 0 else (0, 2, 4))}


def fibers():
    count = Counter()
    hits = Counter()
    first = {}
    total = 0
    for u in UNITS:
        inverse = INVERSE[u]
        for h in range(H):
            accepted = raw(h, u-h)
            assert accepted == (h*inverse % H in S)
            for v in range(H):
                alpha = (1+v*h)*inverse % H
                key = alpha, v
                count[key] += 1
                hits[key] += accepted
                first.setdefault(key, (u, h))
                total += 1
    moment = Q(0)
    for v in range(H):
        g = gcd(v, H)
        t = Q(g, phi(g))
        distinct = H/t
        local = Q(0)
        for a in range(H):
            key = a, v
            if gcd(a, g) > 1:
                assert key not in count
                continue
            assert count[key] == t*len(UNITS)
            u, h = first[key]
            orbit = {((u+k*v) % H, (h+k*a) % H) for k in range(H)}
            assert len(orbit) == H
            good = sum(r in INVERSE and s*INVERSE[r] % H in S for r, s in orbit)
            assert good == hits[key]
            ratio = Q(good, count[key])
            assert Q(9, 20) <= ratio <= Q(3, 4)
            local += ratio**2
        moment += t*local/distinct/H
    assert moment == Q(29, 50)*Q(101, 121)
    assert len(S) == 60 and (hits[1, 2], count[1, 2]) == (54, 80)
    return dict(classes=len(count), triples=total, orbit_points=H*len(count),
                local_mean_square_weighted=str(moment)), hits, count


def shifts():
    r = [sum((y+w) % H in S for y in S) for w in range(H)]
    pairs = 0
    mean = Q(0)
    for k in range(1, H+1):
        g = gcd(k, H)
        values = [r[k*INVERSE[p]*INVERSE[q] % H]
                  for p in UNITS for q in UNITS if (p-q) % g == 0]
        assert len(values)*phi(g) == len(UNITS)**2
        average = Q(sum(values), len(values)*H)
        w10 = {1: Q(7, 20), 2: Q(3, 10), 5: Q(2, 5), 10: Q(3, 5)}
        assert average == w10[gcd(k, 10)] * Q(10 if k % 11 == 0 else 9, 11)
        mean += average*g/phi(g)/H
        pairs += len(values)
    assert mean == Q(29, 50)*Q(101, 121)
    return dict(k=H, ordered_pairs=pairs, weighted_average=str(mean))


def progressions(hits, count):
    anchors = 0
    for b in range(2, 111):
        for a in range(1, b):
            if gcd(a, b) != 1:
                continue
            u0 = pow(a, -1, b)
            valid = yes = 0
            for t in range(H):
                p = u0+t*b
                if gcd(p, H*b) != 1:
                    continue
                h = (a*p-1)//b
                valid += 1
                yes += raw(h, p-h)
            assert (yes, valid) == (hits[a % H, b % H], count[a % H, b % H])
            anchors += 1
    return dict(max_b=110, anchors=anchors, lifts=anchors*H)


def window(x, ell, B):
    def prime(n):
        return n >= 2 and all(n % m for m in range(2, isqrt(n)+1))

    primes = [p for p in range(x-ell+1, x+ell) if prime(p)]
    assert min(primes) > max(H, 2*B, 2*ell//B)
    cover = Counter()
    for p in primes:
        for b in range(B+1, 2*B+1):
            a = pow(p, -1, b)
            h = (a*p-1)//b
            assert 0 < h < p
            if raw(h, p-h):
                cover[a, b] += 1

    coarse = Counter()
    for (a, b), n in cover.items():
        if n > 1:
            coarse[a % H, b] += comb(n, 2)

    separate = Counter()
    tested = 0
    by_k = Counter()
    for p, q in combinations(primes, 2):
        diff = q-p
        for k in range(1, (diff-1)//B+1):
            b, s = divmod(diff, k)
            if s or b > 2*B:
                continue
            tested += 1
            w = -k * pow(H*q, -1, p) % p
            y = -(H*w//p) % H
            yq = (y+k*pow(p*q, -1, H)) % H
            a = (b*y+INVERSE[p % H]) % H
            assert y == ((-pow(b, -1, p)) % p)*INVERSE[p % H] % H
            assert yq == ((-pow(b, -1, q)) % q)*INVERSE[q % H] % H
            if y in S and yq in S:
                separate[a, b] += 1
                by_k[k] += 1
    assert separate == coarse
    total = sum(cover.values())
    r2, r3 = (sum(comb(n, j) for n in cover.values()) for j in (2, 3))
    assert r2 == sum(by_k.values()) and total-r2 <= len(cover) <= total-r2+r3
    return dict(x=x, half_width=ell, B=B, primes=len(primes), tested=tested,
                T=total, R2=r2, R3=r3, covered=len(cover), max_count=max(cover.values()),
                pair_classes=len(separate), by_k=dict(sorted(by_k.items())))


def constants():
    # Machin, the alternating series for atan, and the atanh series for log 2.
    def atan(q):
        a = sum(Q((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(24))
        return a, a+Q(1, 49*q**49)

    a, b = atan(5)
    c, d = atan(239)
    pi0, pi1 = 16*a-4*d, 16*b-4*c
    log0 = sum(Q(2, (2*i+1)*3**(2*i+1)) for i in range(30))
    log1 = log0 + Q(2, 61*3**61)*Q(9, 8)
    N = 50000
    scale = 10**25
    u = sum(scale//i**3 for i in range(1, N+1))
    z0 = Q(u, scale)+Q(1, 2*(N+1)**2)
    z1 = Q(u+N, scale)+Q(1, 2*N**2)
    c10, c11 = Q(4, 33)*pi0**2, Q(4, 33)*pi1**2
    # Product over all primes = zeta(2) zeta(3) / zeta(6).
    removed = Q(3, 2)*Q(21, 20)*Q(111, 110)
    factor = Q(2, 9)*Q(29, 50)*Q(101, 121)*Q(315, 2)/removed
    c20, c21 = factor*log0*z0/pi1**2, factor*log1*z1/pi0**2
    assert c20 > c11**2/2 and Q(2929, 200)*log0/pi1**2 > 1

    def enclosure(lo, hi):
        scale = 10**10
        return [lo*scale//1, -(-hi*scale//1)]

    return dict(scale=10**10, c1=enclosure(c10, c11), c2=enclosure(c20, c21),
                poisson=enclosure(c10**2/2, c11**2/2))


def integer_test():
    checks = 0
    for j in range(1, 51):
        for n in range(251):
            a = n*(2*j+1-n)
            assert a <= bool(n)*j*(j+1)
            checks += 1
    for i in range(1, 1701):
        m = Q(i, 34)
        j = -(-i//34)
        value = m*(2*j-m)/(j*(j+1))
        assert value >= m/(1+m) and (value == m/(1+m)) == (m.denominator == 1)
        for k in range(1, 51):
            assert value >= m*(2*k-m)/(k*(k+1))
            checks += 1
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions needed.")
    f = Path(__file__).resolve()
    reference = {str(f.relative_to(f.parent.parent)): sha256(f.read_bytes()).hexdigest()}
    local, hits, count = fibers()
    results = dict(sha256=reference, fibers=local, shifts=shifts(),
                   progressions=progressions(hits, count), constants=constants(),
                   integer_inequalities=integer_test(),
                   windows=[window(2111, 1049, b) for b in (400, 200, 95, 73)]
                           +[window(5003, 455, 950), window(8191, 4095, 1110)])
    print(json.dumps(results, indent=2))
