"""Exact support-two Pareto filtration. Python 3.10+ standard library.

Run without options to emit the certificate through 2**1024 - 1.
--height 1000000 reproduces the older nine-point prefix.
"""
import argparse
from collections import Counter
from hashlib import sha256
from math import gcd, isqrt
import json


Q, TERMS = 1 << 80, 28
assert 9 * Q < 4 * (2 * TERMS + 1) * 3 ** (2 * TERMS + 1)
MAX_BITS = 1024
BASE = 2048

# h, 1000*T, b, a, k, p, m, j.  A strictly cheaper principal pair
# exists for all top bit lengths >= h and all budgets >= h+2.
LADDER = [
    (4, 1425, 2, 1, 1, 1, 2, 1),
    (5, 1101, 2, 1, 2, 1, 3, 2),
    (8, 820, 2, 1, 2, 1, 5, 3),
    (14, 749, 2, 1, 5, 3, 7, 4),
    (20, 674, 2, 1, 5, 3, 12, 7),
    (25, 586, 2, 1, 5, 3, 17, 10),
    (32, 523, 2, 1, 5, 3, 22, 13),
    (45, 497, 2, 1, 17, 10, 22, 13),
    (62, 491, 6, 1, 5, 1, 19, 4),
    (71, 467, 2, 1, 22, 13, 39, 23),
    (96, 425, 2, 1, 22, 13, 61, 36),
    (122, 375, 2, 1, 22, 13, 83, 49),
    (166, 366, 2, 1, 61, 36, 83, 49),
    (196, 362, 43, 34, 7, 6, 27, 23),
    (250, 356, 85, 12, 11, 2, 28, 5),
    (255, 346, 4, 1, 16, 5, 109, 34),
    (299, 338, 72, 41, 3, 2, 44, 29),
    (352, 322, 3, 2, 4, 3, 187, 140),
    (418, 297, 8, 1, 19, 3, 120, 19),
    (649, 294, 2, 1, 83, 49, 476, 281),
    (969, 274, 5, 4, 71, 61, 291, 250),
]
LIMIT = [10000] * (MAX_BITS + 3)
for h, cap, *_ in LADDER:
    LIMIT[h:] = [cap] * (len(LIMIT) - h)
EITHER = [10000 // (7 * t) for t in LIMIT]
SMALLER = [20000 // (7 * t) for t in LIMIT]


def ceildiv(n, d):
    return -(-n // d)


def logpart(n, d):
    """Enclose log((d+n)/(d-n)) for 0 <= n/d <= 1/3."""
    assert 0 <= 3 * n <= d
    low, high = Q * n // d, ceildiv(Q * n, d)
    n, d = n * n, d * d
    left = right = 0
    for j in range(1, 2 * TERMS, 2):
        left += 2 * low // j
        right += ceildiv(2 * high, j)
        low = low * n // d
        high = ceildiv(high * n, d)
    return left, right + 1


LN2 = logpart(1, 3)
assert 10 * LN2[1] < 7 * Q
LOGUPS = [logpart(j + 1 - 256, j + 1 + 256)[1] for j in range(256, 512)]


def logbounds(b, a):
    d = b.bit_length() - a.bit_length()
    if a << d > b:
        d -= 1
    t = a << d
    lo, hi = logpart(b - t, b + t)
    return d * LN2[0] + lo, d * LN2[1] + hi


def lower(b, a):
    d = b.bit_length() - a.bit_length()
    if a << d > b:
        d -= 1
    j = (b << 8) // (a << d)
    return (Q * Q) // (d * LN2[1] + LOGUPS[j - 256])


def price(b, a):
    l, u = logbounds(b, a)
    assert l > 0
    return Q * Q // u, ceildiv(Q * Q, l)


def octant(x, y):
    # Inputs to this routine have no axis or diagonal powers.
    if x > 0:
        return int(y >= x) if y >= 0 else 6 + int(x >= -y)
    if y > 0:
        return 2 + int(-x >= y)
    return 4 + int(y <= x)


def floor_label(b, a, m):
    """Floor of m times the root angle in octants, by binary powering."""
    t = 0
    x, y = b, a
    for bit in bin(m)[3:]:
        x, y = x*x - y*y, 2*x*y
        t *= 2
        t += (octant(x, y) - t) % 8
        if bit == '1':
            x, y = b*x - a*y, a*x + b*y
            t += (octant(x, y) - t) % 8
    return t


def atom(b, a, m, j):
    """Explicit Gaussian power, optional conjugation and primitive fold."""
    t = floor_label(b, a, m)
    assert t == j or t + 1 == j
    x, y = 1, 0
    for _ in range(m):
        x, y = b*x - a*y, a*x + b*y
    x, y = max(abs(x), abs(y)), min(abs(x), abs(y))
    if j % 2:
        x, y = x + y, x - y
    assert 0 < y < x and gcd(x, y) == 1
    return x, y, 1 if t == j else -1


def describe(key):
    b, a, k, p, m, j = key
    x, y, s = atom(b, a, k, p)
    z, w, t = atom(b, a, m, j)
    g = gcd(k, m)
    det = (k*j - m*p) // g
    assert det % 2
    factor = (det + 4) % 8 - 4
    coeff = [factor * s * (m // g), -factor * t * (k // g)]
    l, u = price(x, y)
    r, v = price(z, w)
    return dict(key=key, height=max(x, z), bits=x.bit_length() + z.bit_length(),
                grid=[l + r, u + v], coefficients=coeff, lift=det * factor)


def validate():
    # Constants in the height ranges of the proof, all natural logarithms.
    for h, lim, *key in LADDER:
        d = describe(key)
        assert d['height'] < 1 << (h - 1) and d['bits'] <= h + 2
        assert d['lift'] == 1 and d['grid'][1] * 1000 < lim * Q
    for bound, b, a in [(674, 4, 1), (586, 16, 3), (497, 7, 1)]:
        assert bound * logbounds(b, a)[1] < 1000 * Q
    for h, bound, b, a in [(70, 491, 33, 4), (121, 467, 89, 10), (0, 375, 14, 1)]:
        if h:
            assert (7*h*bound - 10000) * logbounds(b, a)[1] < 7000*h*Q
        else:
            assert bound * logbounds(b, a)[1] < 1000*Q
    assert 63 * logbounds(8, 1)[0] > 130 * Q
    for h, slope_num, slope_den in [(70, 4, 33), (121, 10, 89), (MAX_BITS, 1, 14)]:
        m = (2*h + 1) // 22
        assert m*65*8*slope_den < BASE*64*(slope_den - 8*slope_num)
    assert 3*1*4 <= 3*4 and 4*3*4 <= 3*16 and 5*4 <= 3*7
    assert all(2*h + 1 <= 22*m for h, m in [(21, 2), (24, 4), (44, 5), (61, 6)])


def roots(height, stats):
    h = height.bit_length()
    # Include perfect powers. Parallel representations are deduplicated later.
    cap = 2 * height * height
    for b in range(2, min(BASE, isqrt(isqrt(cap))) + 1):
        for a in range(1 + (b & 1), b, 2):
            if gcd(b, a) == 1 and (a*a + b*b)**2 < cap:
                stats['small_roots'] += 1
                yield b, a
    for r in range(2, (2*h + 1) // 22 + 1):
        for j in range(1, r):
            if gcd(j, r) != 1:
                continue
            stats['paths'] += 1
            u, v, x, y = 0, 1, 1, 1
            count = 0
            while (b := v + y)**r < cap:
                a = u + x
                count += 1
                if b > BASE and (b + a) % 2:
                    stats['path_roots'] += 1
                    yield b, a
                if floor_label(b, a, r) < j:
                    u, v = a, b
                else:
                    x, y = a, b
            stats['path_steps'] += count
            stats['longest_path'] = max(count, stats['longest_path'])


def scan(height, stats):
    """Return all strict-threshold candidates, allowing multiple root codes."""
    hmax = height.bit_length()
    chosen = {}
    # Same-power pairs. Hutton excludes all but Euler at H >= 7.
    for b in range(2, 7):
        for a in range(1, b):
            if (a+b) % 2 and gcd(a, b) == 1 and a+b <= min(height, 7):
                chosen[(b, a, b+a, b-a)] = (b, a, 1, 0, 1, 1)
    n_layers = n_branches = n_tests = n_close = n_hits = 0
    for b, a in roots(height, stats):
        x, y, m, t = 1, 0, 0, 0
        previous, small = [], []
        while True:
            x, y = b*x - a*y, a*x + b*y
            c, d = abs(x), abs(y)
            if d > c:
                c, d = d, c
            h = c.bit_length()
            if h > hmax or (h == hmax and c > height):
                break
            m += 1
            n_layers += 1
            t += (octant(x, y) - t) % 8
            # At most two choices. The parity of j fixes the correct fold.
            if (d << EITHER[h]) >= c and ((c-d) << EITHER[h]) >= c+d:
                continue
            for e in (0, 1):
                if e:
                    c, d = c+d, c-d
                    h = c.bit_length()
                    if c > height:
                        break
                if d << EITHER[h] >= c:
                    continue
                n_branches += 1
                j = t + ((t-e) % 2)
                tiny = (d << SMALLER[h]) < c
                now = lower(c, d)
                bound = LIMIT[h]*Q
                if now * 1000 >= bound:
                    continue
                for k, p, f, g, before in previous if tiny else small:
                    if k == m:
                        continue
                    n_tests += 1
                    if (now + before) * 1000 >= bound:
                        continue
                    if not ((k*j - m*p) // gcd(k, m)) % 2:
                        continue
                    n_close += 1
                    if (price(c, d)[0] + price(f, g)[0]) * 1000 >= bound:
                        continue
                    n_hits += 1
                    key = (b, a, k, p, m, j)
                    sig = (f, g, c, d)
                    if sig not in chosen or key < chosen[sig]:
                        chosen[sig] = key
                row = (m, j, c, d, now)
                previous.append(row)
                if tiny:
                    small.append(row)
    stats.update(layers=n_layers, branches=n_branches, tests=n_tests,
                 near=n_close, passed=n_hits, unique_including_complements=len(chosen))
    return chosen


def frontier(chosen):
    """Sweep by activation height and compare full intervals, with ties checked."""
    ordered = []
    for sig, key in chosen.items():
        row = describe(key)
        b, a, k, p, m, j = key
        assert atom(b, a, k, p)[:2] + atom(b, a, m, j)[:2] == sig
        ordered.append(row)
    bycost = sorted(ordered, key=lambda row: row['grid'][0])
    for x, y in zip(bycost, bycost[1:]):
        assert x['grid'][1] < y['grid'][0], (x, y)
    ordered.sort(key=lambda row: (row['height'], row['bits'], row['grid']))
    live = []
    changes = []
    for row in ordered:
        if any(v['bits'] <= row['bits'] and v['grid'][1] < row['grid'][0]
               for v in live):
            continue
        assert row['lift'] == 1, row  # all endpoint frontier entries are principal
        removed = [v for v in live if row['bits'] <= v['bits'] and row['grid'][1] < v['grid'][0]]
        assert all(v['height'] < row['height'] for v in removed)
        live = [v for v in live if v not in removed]
        row['remove_bits'] = [v['bits'] for v in removed]
        changes.append(row)
        live.append(row)
    return ordered, changes, sorted(v['bits'] for v in live)


def result(height):
    assert 1 <= height < 1 << MAX_BITS
    validate()
    stats = Counter()
    ordered, changes, final = frontier(scan(height, stats))
    return dict(height_max=height, grid_denominator=Q, counts=dict(stats),
                candidate_sha256=sha256(json.dumps([r['key'] for r in ordered]).encode()).hexdigest(),
                distinct_activation_heights=len(set(v['height'] for v in changes)),
                entries=len(changes), exits=len(changes)-len(final), final_bits=final, changes=changes)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Do not use Python -O')
    parser = argparse.ArgumentParser()
    parser.add_argument('--height', type=int, default=(1 << MAX_BITS) - 1)
    args = parser.parse_args()
    print(json.dumps(result(args.height), sort_keys=True, indent=2))
