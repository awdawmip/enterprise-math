"""Finite controls for the shifted determinant and actual folded binomial support."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import comb, gcd, isqrt, prod
from pathlib import Path
import json
import runpy

if not __debug__:
    raise RuntimeError("assertions required")
PROFILE = Path(__file__).resolve().parent.parent / "x6fac" / "profile.py"
assert sha256(PROFILE.read_bytes()).hexdigest() == (
    "6966b8176b70c38bc2e850b3a899503a390fe73e746f01a6be75156abdf6c748")
prior = runpy.run_path(str(PROFILE))
rows, phi, divs = (prior[name] for name in ("rows", "phi", "divs"))


def det(a, p):
    n = len(a)
    ans = 1
    for j in range(n):
        k = next((i for i in range(j, n) if a[i][j] % p), None)
        if k is None:
            return 0
        if j != k:
            a[k], a[j] = a[j], a[k]
            ans = -ans
        ans = ans * a[j][j] % p
        v = pow(a[j][j], -1, p)
        for i in range(j+1, n):
            c = a[i][j] * v % p
            for t in range(j+1, n):
                a[i][t] = (a[i][t] - c * a[j][t]) % p
    return ans


def leading():
    # Interpolate the numerator determinant by finite differences over F_101.
    p = 101
    count = Counter()
    for m in range(2, 6):
        for seq in combinations(range(1, 8), m-1):
            s = (0,) + seq
            w = s[-1]
            for d in (m-1, m, 11, 73, 97):
                for base in (1, 11, 47):
                    c = [i * base % p for i in range(m)]
                    v = prod((s[j]-s[i]) * (c[j]-c[i]) for i, j in combinations(range(m), 2))
                    v *= (-1)**comb(m, 2) * prod(comb(d, i) for i in range(m))
                    assert v % p
                    vals = []
                    for x in range(m*w+1):
                        a = [[prod(x+z+k+(d if k <= u else 0)
                                   for k in range(1, w+1)) % p for z in c] for u in s]
                        vals.append(det(a, p))
                    degree = m * (w-m+1)
                    count["zero_values"] += vals.count(0)
                    assert vals.count(0) <= degree
                    for _ in range(degree):
                        vals = [(b-a) % p for a, b in zip(vals, vals[1:])]
                    assert all(x == v * prod(range(1, degree+1)) % p for x in vals)
                    count["determinants"] += 1
    return count


@lru_cache(None)
def bound(length, m):
    if m <= 1:
        return 0
    return min([length] + [(m-1) + (m-1)*(length-1)//(h+1)
                           + m*(m-1)*comb(h, m)
                           for h in range(m-1, length)])


def cyclic(n, r):
    # Input is only N and R. Direct integer multiplication, no hidden factors.
    v = [1] + [0]*(r-1)
    for bit in bin(n)[2:]:
        w = [0] * r
        for i, a in enumerate(v):
            for j, b in enumerate(v):
                w[(i+j) % r] += a*b
        v = [(w[i] + (w[i-1] if bit == "1" else 0)) % n for i in range(r)]
    return v


def fine_fold(prime, other, r, count):
    low = other % prime
    d = prime - 1 - low
    rows = [0]*r
    active = defaultdict(list)
    zero_active = 0
    for j in range(r):
        value = 0
        offsets = []
        high = []
        for i in range(j, other+1, r):
            exact = comb(other, i) % prime
            sign = (-1)**(i+i//prime)
            assert exact == sign * comb(i+d, d) % prime
            assert bool(exact) == (i % prime <= low)
            high.append(i // prime)
            if exact:
                offsets.append(i-j)
            value += exact
        rows[prime*j % r] = value % prime
        if offsets:
            assert len({u % prime for u in offsets}) == len(offsets)
            active[tuple(offsets), tuple(high)].append((j, not (value % prime)))
            zero_active += not (value % prime)
    for (offsets, high), items in active.items():
        m = len(offsets)
        # Positions in this stratum can split into multiple intervals.
        length = 0
        last = -2
        for j, zero in items + [(-1, False)]:
            if j != last+1 and length > 0:
                if d >= m-1:
                    assert zeros <= bound(length, m)
                    count["determinant_segments"] += 1
                elif (other < prime or d >= 2) and len(high) < prime:
                    assert zeros <= d
                    count["short_degree_segments"] += 1
                length = 0
            if not length:
                zeros = 0
            zeros += zero
            length += 1
            last = j
    if other == 2*prime-1:
        k, a = divmod(prime, r)
        if r % 2 == 0:
            expect = r-2*min(a, r-a)
        else:
            expect = max(0, (-1)**k * (r-2*a))
        assert rows.count(0) == expect
        count["edge_cases"] += 1
    return rows, zero_active


def remainder(a, mod, p):
    a = list(a)
    for i in range(len(a)-1, len(mod)-2, -1):
        x = a[i] % p
        for j in range(len(mod)):
            a[i+1-len(mod)+j] -= x*mod[j]
    return [x % p for x in a[:len(mod)-1]]


def multi(prime, other, standard, r, count):
    # Verify all cyclotomic slots by exponent grouping, independent long division.
    s = gcd(r, 30)
    h = r // s
    assert (len(phi(s))-1)*h == len(phi(r))-1
    recovered = [None] * (len(phi(r))-1)
    classes = defaultdict(list)
    low = other % prime
    d = prime-1-low
    for t in range(h):
        b, u = divmod(prime*t, h)
        indices = tuple(j for j in range(t, other+1, h) if j % prime <= low)
        buckets = [(j-t)//h for j in indices]
        for i, row in enumerate(rows(s)):
            support = [(j, row[(b+prime*k) % s]) for j, k in zip(indices, buckets)
                       if row[(b+prime*k) % s] % prime]
            val = sum(comb(other, j)*weight for j, weight in support) % prime
            recovered[u+i*h] = val
            count["cyclotomic_slots"] += 1
            if support:
                key = tuple((j-t, w) for j, w in support)
                if len(key) <= d+1 and len({v % prime for v, _ in key}) == len(key):
                    classes[i, b % s, key].append((t, not val))
    assert recovered == remainder(standard, phi(r), prime)
    for (_, _, key), seq in classes.items():
        length = seq[-1][0]-seq[0][0]+1
        if length >= len(key) and all(
            0 <= c+t <= other and (c+t) % prime <= low
            and (c+seq[0][0])//prime == (c+seq[-1][0])//prime
            for c, _ in key for t in (seq[0][0], seq[-1][0])):
            assert sum(z for _, z in seq) <= bound(length, len(key))
            count["cyclotomic_determinant_groups"] += 1


def small():
    primes = [p for p in range(3, 158, 2) if all(p%i for i in range(2, isqrt(p)+1))]
    count, bad = Counter(), []
    for p in primes:
        if p > 79:
            break
        for q in primes:
            if not p < q < 2*p:
                continue
            for r in range(2, p):
                raw = cyclic(p*q, r)
                a, lost_a = fine_fold(p, q, r, count)
                b, lost_b = fine_fold(q, p, r, count)
                assert a == [x % p for x in raw] and b == [x % q for x in raw]
                size = q - p + 1
                holes = max(0, r - min(2*size, size+min(p % r, -p % r)))
                assert a.count(0) == holes + lost_a and b.count(0) == lost_b
                exact = sum(1 < gcd(v, p*q) < p*q for v in raw)
                assert abs(exact-holes) <= lost_a + lost_b
                if holes and not exact:
                    bad.append([p, q, r, holes, raw])
                if r // prod(k**(next(i for i in range(20) if r % k**(i+1)))
                             for k in (2, 3, 5)) == 1:
                    multi(p, q, raw, r, count)
                    multi(q, p, raw, r, count)
                count["cases"] += 1
                count["holes_positive"] += bool(holes)
    return dict(counts=count, finite_exceptions=bad)


if __name__ == "__main__":
    print(json.dumps(dict(leading=leading(), folded=small()), sort_keys=True, indent=2))
