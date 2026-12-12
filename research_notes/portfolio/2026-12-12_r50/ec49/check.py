"""EC49 finite checks, standard library only. No floating-point log decisions."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Run without -O to check assertions")

SLOPES = ({3}, {0, 3, 4, 5}, {2, 3, 4, 5}, {2, 3})
LOCAL = ({0, 1, 4}, {0, 2, 4})
SCALE = 1 << 48
K = 24
LEGACY = [(1, 2, 2, 0, 1, 447, 1919, 7), (1, 3, 2, 0, 1, 327, 1791, 8),
          (2, 3, 2, 1, 1, 394, 1983, 6), (3, 7, 8, 20, 27, 23, 2045, 1),
          (5, 11, 8, 34, 41, 211, 1535, 9), (8, 13, 8, 51, 32, 371, 2043, 2),
          (11, 37, 4, 30, 71, 287, 2039, 3)]


@lru_cache(None)
def divisors(m):
    out = set()
    for d in range(1, isqrt(m)+1):
        if m % d == 0:
            out.update((d, m//d))
    return sorted(out)


@lru_cache(None)
def phi(m):
    return m - sum(phi(d) for d in divisors(m) if d < m)


@lru_cache(None)
def mu(m):
    return 1 if m == 1 else -sum(mu(d) for d in divisors(m) if d < m)


def p10(h, n):
    if h % 5 == n % 5 == 0:
        return False
    slope = 5 if h % 5 == 0 else n * pow(h, -1, 5) % 5
    return slope in SLOPES[2 * (h % 2) + n % 2]


def accept(h, d):
    return p10(h, d-h) and (10*d-h) % 11 != 0


@lru_cache(None)
def h_classes(unit):
    assert gcd(unit, 110) == 1
    direct = {h for h in range(110) if accept(h, unit)}
    predicted = {h for h in range(110)
                 if h*pow(unit, -1, 5) % 5 in LOCAL[h % 2] and (10*unit-h) % 11}
    assert direct == predicted and len(direct) == 60
    return direct


@lru_cache(None)
def canonical(a, b):
    assert 0 < a < b and gcd(a, b) == 1
    # Lexicographic base from the frozen VERIFY.py, solving for n directly.
    h0 = next(h for h in range(-b, b+1) if ((b-a)*h+1) % a == 0 and
              abs(((b-a)*h+1)//a) <= b)
    n0 = ((b-a)*h0+1)//a
    x, y = next((x, y) for x, y in product(range(10), repeat=2)
                if ((b-a)*x-a*y+1) % 10 == 0)
    [phase] = [t for t in range(10) if (h0+a*t-x) % 10 == (n0+(b-a)*t-y) % 10 == 0]
    H, N = h0 + a*phase, n0 + (b-a)*phase
    U = sum(1 << t for t in range(10) if p10(H + a*t, N + (b-a)*t))
    last = 10*b-a
    hole = -(9*H + 10*N)*pow(last, -1, 11) % 11 if last % 11 else None
    V = 2047 if hole is None else 2047 ^ (1 << hole)
    good = []
    for t in range(110):
        h, n = H + a*t, N + (b-a)*t
        d = h + n
        assert b*h-a*d == -1
        allowed = ((U >> (t % 10)) & 1) and ((V >> (t % 11)) & 1)
        assert bool(allowed) == accept(h, d)
        if allowed and gcd(d, 110*b) == 1:
            good.append(d % (110*b))
    parities = [(a+1) % 2] if b % 2 else [0, 1]
    count10 = sum(3 - int(bool(b % 5) and a*pow(b, -1, 5) % 5 in LOCAL[e])
                  for e in parities)
    count11 = 10 if b % 11 == 0 or last % 11 == 0 else 9
    assert len(set(good)) == len(good) == count10*count11
    assert F(9, 20) <= F(phi(b)*len(good), phi(110*b)) <= F(3, 4)
    return (a, b, phase, H, N, U, V, hole), tuple(sorted(good))


def prime_list(lo, hi):
    sieve = [True]*(hi+1)
    sieve[0] = sieve[1] = False
    for i in range(2, isqrt(hi)+1):
        if sieve[i]:
            for j in range(i*i, hi+1, i):
                sieve[j] = False
    return [u for u in range(lo+1, hi) if sieve[u]]


def log_unit(q):
    # 1 <= q <= 2, 0 <= z <= 1/3.
    z = (q-1)/(q+1)
    assert 0 <= z <= F(1, 3)
    partial = 2*sum(z**(2*j+1)/(2*j+1) for j in range(K))
    return partial, partial + 2*z**(2*K+1)/((2*K+1)*(1-z*z))


@lru_cache(None)
def log_bounds(p):
    exponent = p.bit_length()-1
    lo, hi = log_unit(F(p, 1 << exponent))
    a, b = log_unit(F(2))
    down, up = SCALE*(lo+a*exponent), SCALE*(hi+b*exponent)
    lower, upper = down.numerator//down.denominator, -((-up.numerator)//up.denominator)
    assert lower <= down <= up <= upper <= lower+2
    return lower, upper


def energy(d, weights, baseline):
    sums = defaultdict(int)
    for p, value in weights.items():
        assert gcd(d, p) == 1
        sums[p % d] += value
    return phi(d)*sum(v*v for v in sums.values()) - 2*baseline*sum(sums.values()) + baseline**2


def conductor_check(rows, weights, baseline, B, D, ell):
    allmods = {d for b in rows for d in divisors(110*b)}
    primitive = {}
    for d in sorted(allmods):
        val = energy(d, weights, baseline)
        primitive[d] = val - sum(primitive[z] for z in divisors(d) if z < d)
        assert primitive[d] >= 0
    total = sum(rows.values())
    exact = 0
    for d, value in primitive.items():
        step = d//gcd(d, 110)
        count = (B+D)//step - B//step
        assert count == sum(110*b % d == 0 for b in rows)
        assert count*d <= min(220*B, 110*D+d)
        exact += count*value
    assert exact == total
    U = 2
    levels = 0
    while U <= 440*B:
        lhs = sum(F(d*P, phi(d)) for d, P in primitive.items() if 2 <= d <= U)
        # Check (11) on this subset of conductors, using 4*pi < 13.
        assert lhs <= (U*U + 13*(2*ell+1))*sum(v*v for v in weights.values())
        U *= 2
        levels += 1
    return dict(divisor_classes=len(primitive), exact_total=total,
                primitive_split_sha256=sha256(str(sorted(primitive.items())).encode()).hexdigest(),
                large_sieve_cutoffs=levels)


def window(B, D, x, ell):
    assert B <= x//5 and 1 <= D <= B and 1 <= ell <= x//2
    denom = ell*SCALE
    baseline = ell*denom
    primes = prime_list(x-ell, x+ell)
    weights = {p: tuple(w*(ell-abs(p-x)) for w in log_bounds(p)) for p in primes}
    lower = {p: bounds[0] for p, bounds in weights.items()}
    counts = Counter()
    row_energies = {}
    per_prime = Counter()
    collision_by_k = 0
    signed = sha256()
    for b in range(B+1, B+D+1):
        q = 110*b
        m = phi(q)
        residues = {}
        sizes = {}
        for a in range(1, b):
            if gcd(a, b) != 1:
                continue
            _, classes = canonical(a, b)
            sizes[a] = len(classes)
            for r in classes:
                assert r not in residues and a*r % b == 1
                residues[r] = a
        assert len(sizes) == phi(b)
        matches = defaultdict(list)
        for p in primes:
            by_unit = residues.get(p % q)
            h = -pow(b, -1, p) % p
            a = (b*h+1)//p
            assert 0 < a < b and a == pow(p, -1, b) and b*h-a*p == -1
            by_inverse = h % 110 in h_classes(p % 110)
            assert (by_unit == a) == by_inverse == accept(h, p)
            assert by_unit is None or by_unit == a
            if by_inverse:
                matches[a].append(p)
                per_prime[p] += 1
        projection = F(0)
        for a, s in sizes.items():
            hit = matches[a]
            X = sum(weights[p][0] for p in hit)
            Y = sum(weights[p][1] for p in hit)
            main = s * baseline
            projection += F((m * X - main)**2, m * s)
            counts["anchors"] += 1
            counts["covered"] += int(bool(hit))
            counts["incidences"] += len(hit)
            counts["pairs"] += len(hit)*(len(hit)-1)//2
            for j, p in enumerate(hit):
                for z in hit[j+1:]:
                    assert (z-p) % b == 0 and 1 <= (z-p)//b <= 2*ell//B
                    collision_by_k += 1
            if 2*m*Y <= main or 2*m*X >= 3*main:
                counts["bad_half"] += 1
            else:
                assert main < 2*m*X <= 2*m*Y < 3*main
            signed.update(f"{a} {b} {s} {X} {Y}\n".encode())
        row_energies[b] = energy(q, lower, baseline)
        assert projection <= row_energies[b]
    assert sum(per_prime.values()) == counts["incidences"]
    assert counts["incidences"] - counts["covered"] <= counts["pairs"] == collision_by_k
    if 2*ell < B:
        assert counts["pairs"] == 0
    moments = [per_prime[p] for p in primes]
    return dict(B=B, D=D, x=x, half_width=ell, primes=len(primes),
                counts=dict(counts), inverse_anchor_matches=len(primes)*D,
                min_per_prime=min(moments), max_per_prime=max(moments),
                exact_scaled_tent_sha256=signed.hexdigest(),
                energy=conductor_check(row_energies, lower, baseline, B, D, ell))


def check_selberg():
    checked = 0
    for k in range(1, 27):
        for z in (2, 5, 11, 23, 41):
            support = [d for d in range(1, z+1) if mu(d) and gcd(k, d) == 1]
            G = sum(F(1, phi(r)) for r in support)
            y = {r: F(mu(r), phi(r))/G for r in support}
            lam = {d: d*sum(mu(r//d)*y[r] for r in support if r % d == 0)
                   for d in support}
            assert lam[1] == 1 and all(abs(a) <= d for d, a in lam.items())
            assert sum(a*b*F(gcd(d, e), d*e) for d, a in lam.items()
                       for e, b in lam.items()) == 1/G
            assert G >= sum(F(1, m) for m in range(1, z+1) if gcd(m, k) == 1)
            assert G >= F(phi(k), k)*sum(F(1, m) for m in range(1, z+1))
            checked += 1
    return checked


def replay():
    for row in LEGACY:
        assert canonical(*row[:2])[0] == row
    for r in range(110):
        if gcd(r, 110) == 1:
            h_classes(r)
    tests = [(12, 12, 5003, 1600), (24, 24, 5003, 240), (96, 96, 5003, 240),
             (96, 96, 5003, 36), (96, 28, 5003, 960), (64, 64, 20011, 6400)]
    windows = [window(*args) for args in tests]
    return dict(legacy_phases=len(LEGACY), units_mod110=h_classes.cache_info().currsize,
                canonical_anchors=canonical.cache_info().currsize,
                square_weights=check_selberg(), log_terms=K, scale=SCALE, windows=windows)


if __name__ == "__main__":
    print(json.dumps(replay(), sort_keys=True, indent=2))
