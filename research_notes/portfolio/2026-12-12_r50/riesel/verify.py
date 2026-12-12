"""Exact coordinate and phase certificates for the full R4 thresholds through 15.

No external software, network, primality conjecture or factoring heuristic required.
"""
import argparse
import importlib.util
import json
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from math import gcd, lcm, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
R45 = HERE.parents[1] / '2026-12-05_r45' / 'riesel'
R12 = ROOT / 'research_notes/portable_direct/riesel_r4_twelve_observer_exact_20261125'
L = 1680
B = {0, 3, 5, 8, 10, 15, 21, 23, 26, 28, 30, 31, 33}
TYPES = (0, 336, 960)
FIX = ((2, 1), (3, 1), (4, 2))
P = (2, 3, 5, 7, 11)


def val(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def weight(n):
    total = 0
    for p in P:
        while n % p == 0:
            n //= p
            total += p-1
    return total if n == 1 else 12  # every remaining prime >= 13


def free(h):
    return h >= 7 and h not in (8, 10)


K = [h for h in range(1, 35*2**10+1) if free(h) and weight(h//gcd(h, 35)) <= 10]
COMMON = lcm(L, *K)
MAXPOW = {p:p**val(COMMON, p) for p in P}
IDEMP = {p:(COMMON//v)*pow(COMMON//v, -1, v) for p, v in MAXPOW.items()}
assert prod(MAXPOW.values()) == COMMON


def category(x):
    assert x % 35 in B
    if x % 7 in (1, 2):
        assert x % 5 in (0, 3)
        return 960
    assert x % 7 in (0, 3, 5) and x % 5 in (0, 1, 3)
    return 336 if x % 5 == 1 else 0


def hits(point, row):
    h, t = row
    return point % h == t


def separate(x, tests, periods):
    for row in FIX:
        assert not hits(x, row) and sum(hits(y, row) for y in tests) <= 1
    for k in periods:
        other = [y % k for y in tests if (y-x) % k]
        assert len(set(other)) == len(other), (x, tests, k)


def paired_bounds():
    low = [k for k in range(1, L+1) if L % k == 0]
    domain = [y for y in range(L) if y % 35 in B]
    assert len(domain) == 624 and all(category(x) == x and x % 48 == 0 for x in TYPES)
    pairs = {}
    for x, a, cover, tests in json.loads((HERE / 'pairs.json').read_text()):
        assert (x, a) not in pairs
        cover = list(map(tuple, cover))
        holes = {y for y in domain if (y-x) % a}
        assert len(cover) == len(set(tests)) == len(tests) and set(tests) <= holes
        for k, r in cover:
            assert k in low and 0 <= r < k and (free(k) or (k, r) in FIX) and x % k != r
        assert all(any(hits(y, row) for row in cover) for y in holes)
        separate(x, tests, [k for k in low if free(k)])
        pairs[x, a] = (cover, tests)
    assert set(pairs) == {(x, a) for x in TYPES for a in low}
    return pairs


def high_rows(x, h):
    return [(p**j, (x+c*p**(j-1)) % p**j, p)
            for p in P for j in range(val(L, p)+1, val(h, p)+1) for c in range(1, p)]


def lift(x, h, tests):
    probes = [(x+(r-x)*IDEMP[p]) % COMMON for k, r, p in high_rows(x, h)]
    assert len(probes) == weight(h//gcd(h, L)) <= 10
    n = min(11, len(tests)+len(probes))
    seen = Counter()
    for i, y in enumerate(tests[:n-len(probes)]):
        z = 0
        for p in P:
            a = p**val(L, p)
            r = y % a
            if p == 11:
                u = x+i
            elif x % a == r:
                u = x
            elif p in (3, 5):
                u = r + p*seen[p, r]
                seen[p, r] += 1
            else:
                u = r
            z += u*IDEMP[p]
        assert z % L == y
        probes.append(z % COMMON)
    assert len(probes) == len(set(probes)) == n
    assert all(y % 35 in B and (y-x) % h for y in probes)
    separate(x, probes, K)
    return probes


def geometric_costs(pairs):
    costs, cover_map = {}, {}
    histogram = Counter()
    digest = sha256()
    for h in K:
        for x in TYPES:
            a = gcd(h, L)
            cover, tests = pairs[x, a]
            probes = lift(x, h, tests)
            digest.update(f'{h} {x} {probes}\n'.encode())
            histogram[len(probes)] += 1
            if len(probes) == 11:
                continue
            others = cover + [(k, t) for k, t, p in high_rows(x, h)]
            assert len(others) == len(probes)
            assert all((k in K or (k, t) in FIX) and x % k != t for k, t in others)
            assert all((y-x) % h == 0 or any(hits(y, row) for row in others)
                       for y in range(lcm(h, L)) if y % 35 in B)
            costs[x, h] = len(others)+5
            cover_map[x, h] = [(h, x % h)] + others
    report = dict(upper_bound=35*2**10, relaxed_periods=len(K), common_period=COMMON,
                  histogram=dict(sorted(histogram.items())), low_pairs=len(pairs),
                  lifted_tests_sha256=digest.hexdigest())
    return costs, cover_map, report


def authenticated(path, digest):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == digest, path
    return raw


DATA = json.loads(authenticated(R45 / 'input.json', 'f7aed948d0a414485c61ce9eab78c4709def028df762f17de807cdbce48ce24f'))
A4, S4 = DATA['A4'], DATA['S4']
OLD, FROZEN = set(DATA['P']), set(DATA['fixed'])
EXTRA = {19:(9,4), 73:(9,1), 38737:(36,34), 246241:(54,34), 487824887233:(72,52)}


def recover_shared():
    source = R45 / 'verify.py'
    authenticated(source, '34736bd671aefd6665f4f6b97374022c898656d066910bc8b54a56ef6df78461')
    spec = importlib.util.spec_from_file_location('shared', source)
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    saved = authenticated(R45 / 'verification.json', '6ec78b117cf3564d0e4721aeb7243f9bccc5f902c8f92547e9e77263a85d1ec4')
    report = old.compute()
    assert json.loads(json.dumps(report)) == json.loads(saved)
    return report


@cache
def factors(n):
    out = []
    k = 2
    while k*k <= n:
        if n % k == 0:
            out.append(k)
            while n % k == 0:
                n //= k
        k += 1
    if n > 1:
        out.append(n)
    return out


@cache
def prime(n):
    # Lucas via the complete factorization of n-1 by trial division.
    if n < 3:
        return n == 2
    return any(pow(a, n-1, n) == 1 and all(gcd(pow(a, (n-1)//p, n)-1, n) == 1
                                          for p in factors(n-1))
               for a in range(2, min(n, 1000)))


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


@cache
def carrier(d):
    m = 2**d-1
    for bad in [2**(d//p)-1 for p in factors(d)] + [S4]:
        while (v := gcd(m, bad)) > 1:
            m //= v
    return m


@cache
def orders(h, step=36):
    return [h*g for g in divisors(step) if gcd(h*g, step) == g and carrier(h*g) > 1]


COUNTED = {11:[23, 89], 13:[8191], 22:[683], 26:[2731], 33:[599479],
           39:[79, 121369], 44:[397, 2113], 52:[53, 157, 1613], 66:[67, 20857],
           78:[22366891], 80:[4278255361], 132:[312709, 4327489],
           156:[313, 1249, 3121, 21841], 240:[394783681, 46908728641]}


def bank_size(h, step):
    primes = []
    for d in orders(h, step):
        bank = COUNTED[d]
        assert all(prime(p) for p in bank) and prod(bank) == carrier(d)
        primes.extend(bank)
    return len(set(primes))


def geometry():
    assert len(FROZEN) == 74 and all(prime(q) for q in FROZEN)
    assert len(OLD) == 20 and OLD <= FROZEN and S4 == 6*prod(FROZEN) and 2 < A4 < S4
    assert A4 % 3 == 0 and all(A4 % q == 0 for q in FROZEN-OLD-{5,13}-EXTRA.keys())
    assert all(2*A4*A4-1 > p and pow(2, 6720, p) == 1 for p in OLD|{5,13})

    def struck(p, n):
        return (A4*A4*pow(2, n, p)-1) % p == 0

    holes = [n for n in range(1, 6721) if not any(struck(p, n) for p in OLD)]
    base = {n//2 % 105 for n in holes}
    assert len(base) == 36 and holes == [n for n in range(1, 6721) if n % 2 == 0 and n//2 % 105 in base]
    for p, (d, a) in {5:(2,1),13:(6,0), **EXTRA}.items():
        assert pow(2, 2*d, p) == 1
        assert [u for u in range(d) if struck(p, 2*u)] == [a]
    remain = [n for n in holes if not struck(5, n) and not struck(13, n)]
    cols = {1, 2, 10, 11, 12, 16, 17, 22, 25, 26, 30, 31, 32}
    assert remain == [n for n in range(1, 6721) if n % 12 == 8 and (n-8)//12 % 35 in cols]
    assert B == {w for w in range(35) if (2+3*w) % 35 in cols}
    for p, f, r in [(19,3,0), (73,3,1), (38737,6,5), (246241,9,5), (487824887233,12,8)]:
        assert f % 3 == 0 and pow(2, 12*f, p) == 1
        assert [v for v in range(f) if struck(p, 8+12*v)] == [r]
    for p, (k, r) in zip((38737, 246241, 487824887233), FIX):
        assert pow(2, 36*k, p) == 1
        assert [w for w in range(k) if struck(p, 32+36*w)] == [r]
    assert all(not orders(h) for h in range(1, 11) if not free(h))
    return base, cols


def prefix(base, step, parity):
    from fractions import Fraction as F
    fixed = list(EXTRA.values())
    stock = {11:3, 13:2, 33:3} if step == 2 else {11:5, 13:5, 20:1}
    assert all(bank_size(h, step) == n for h, n in stock.items())

    def u(z):
        return parity+(step//2)*z

    worst = F(0)
    for mask in range(32):
        paid = [row for i, row in enumerate(fixed) if mask >> i & 1]
        period = lcm(105, *(d//gcd(d, step//2) for d, a in paid))
        live = [z for z in range(period) if u(z) % 105 in base and
                all(u(z) % d != a for d, a in paid)]
        assert live and period % 11
        bounds = {(0, False):F(1, 20), (0, True):F(1, 20)}
        for g in divisors(period):
            mass = max(Counter(z % g for z in live).values())
            for r in range(1, 20):
                h = g*r
                if gcd(h, period) != g or h == 11 or (h <= 150 and not orders(h, step)):
                    continue
                key = (h if h in stock else 0, h % 11 == 0)
                bounds[key] = max(bounds.get(key, 0), F(mass, len(live)*r))
        for j in range(stock[11]+1):
            slots = 15-len(paid)-(step == 4)-j
            masses = [cap*(F(11, 11-j) if mult else 1)
                      for (key, mult), cap in bounds.items() for _ in range(stock.get(key, 15))]
            assert slots > 0
            worst = max(worst, sum(sorted(masses, reverse=True)[:slots]))
    assert worst < 1
    return str(worst)


def shared_shapes(cols):
    from fractions import Fraction as F
    assert (bank_size(11, 12), bank_size(13, 12), bank_size(20, 12)) == (10, 12, 3)
    count = Counter(v % 5 for v in cols)
    assert set(count) == {0, 1, 2} and sorted(count.values()) == [3, 5, 5]

    def mass(h, equal_columns=False):
        g = gcd(h, 35)
        bucket = Counter()
        for v in cols:
            bucket[v % g] += F(1, 3*count[v % 5]) if equal_columns else F(1, 13)
        return max(bucket.values())*g/h

    for f in range(1, 1051):
        if f % 3 == 0:
            continue
        if f <= 35 and not orders(f, 12):
            continue
        if f != 11 and f % 11 == 0:
            assert mass(f//11) <= F(1, 2) and (f == 22 or mass(f//11) < F(1, 2))
        elif f not in (11, 20):
            assert mass(f) <= F(1, 13)
        if f != 13 and f % 13 == 0:
            assert mass(f//13, True) <= F(1, 2)
        elif f not in (11, 13, 20):
            assert mass(f, True) <= F(1, 15)
    assert mass(20) == F(5, 52) and mass(20, True) == F(1, 12)
    assert mass(2) == mass(2, True) == F(1, 2)
    for g in range(3, 526):
        assert mass(g) < F(1, 2) and mass(g, True) <= F(1, 2)
        if g not in (3, 5):
            assert mass(g) <= F(1, 4)
    assert all(gcd(35, *(v-u for v in cols if v % 5 == u % 5)) == 5 for u in cols)
    possible = {}
    for j in range(11):
        for z in range(min(3, 13-j)+1):
            score = z*F(5, 52)+(13-j-z)*max(F(1, 13), F(1, 2*(11-j)))
            if score >= 1:
                possible[j, z] = score
    assert {j for j, z in possible} == {0, 9, 10}
    assert [(z, v) for (j, z), v in possible.items() if j == 9] == [(0, 1)]
    worst = max(z*F(1, 12)+(13-k-z)*max(F(1, 15), F(1, 2*(13-k)))
                for k in range(13) for z in range(min(3, 13-k)+1))
    assert worst < 1
    return str(worst)


KNOWN = json.loads(authenticated(R12 / 'known-factors.json', '2a48202d77c1d4bf50c19bd3ff92350b877b42cb641450cb9b35b220d08675df'))


@cache
def chunks(d):
    if d in (63, 126, 252, 432, 192, 576, 864):
        rows = list(map(int, KNOWN[str(d)]))
    elif d in orders(11, 12):
        rows = [int(p)**e for p, e in DATA['factors']['11'][str(d)].items()]
    else:
        rows = [carrier(d)]
    assert all(v > 1 for v in rows)
    assert prod(rows) == carrier(d) and all(gcd(v, carrier(d)//v) == 1 for v in rows)
    return rows


def slots(h):
    return [(d, i) for d in orders(h) for i in range(len(chunks(d)))]


@cache
def stripe(length, k):
    assert length % k == 0
    return ((1 << length)-1)//((1 << k)-1)


def valid(x):
    return x % 35 in B and all(not hits(x, row) for row in FIX)


def transport(x, y, row):
    # Coordinate automorphism taking representative x to a fixed-safe witness y.
    k, t = row
    out = 0
    for p in factors(k):
        q = p**val(k, p)
        if p in (5, 7):
            low = {x % p:y % p, y % p:x % p}.get(t % p, t % p)
            z = low + p*(t//p + y//p - x//p)
        elif p == 3 and y % 3 == 2:
            z = y-(t-x)
        else:
            z = y+(t-x)
        out += z*(k//q)*pow(k//q, -1, q)
    return k, out % k


def phases(cost, covers):
    required = Counter()
    all_h = sorted({h for x, h in cost})
    assert [h for h in all_h if h % 11 == 0] == [11]
    for (x, h), rows in covers.items():
        use = Counter(k for k, r in rows if k >= 7)
        required |= use
        if h != 11:
            assert all(k % 11 for k in use)
        else:
            assert use == {11:11}
    assert set(required) == set(all_h)
    assert all(required[h] <= len(slots(h)) for h in all_h)
    onset, rows, contexts = {}, [], 0
    changes = 0
    digest = sha256()
    for h in all_h:
        best = {}
        for y in range(lcm(h, 420)):
            if valid(y) and (category(y), h) in cost:
                t, x = y % h, category(y)
                best[t] = min((cost[x, h], x, y), best.get(t, (16,)))
        assert best
        # Rebuild the mask explicitly for each phase, without deriving it from best.
        g = gcd(h, 420)
        code = []
        for t in range(g):
            cells = [v for v in B if (v-t) % gcd(h, 35) == 0]
            b = min((cost.get((category(v), h), 16) for v in cells), default=16)
            if any(h % k == 0 and t % k == r for k, r in FIX):
                b = 16
            code.append(b if b <= 15 else 0)
        assert [v for t in range(h) if (v := code[t % g])] == [best[t][0] for t in sorted(best)]
        assert {t for t in range(h) if code[t % g]} == set(best)
        onset[h] = code
        rows.append([h, [cost.get((x, h), 0) for x in TYPES],
                     required[h], len(slots(h)), orders(h), code])
        length = lcm(L, h)
        domain = sum(stripe(length, 35) << v for v in B)
        for t, (b, x, y) in sorted(best.items()):
            chosen = [transport(x, y, row) for row in covers[x, h]]
            assert chosen[0] == (h, t) and len(chosen) == b-4
            off_mask, on_mask = 0, 0
            for k, r in FIX:
                off_mask |= stripe(length, k) << r
            for i, (k, r) in enumerate(chosen):
                mask = stripe(length, k) << r
                on_mask |= mask
                if i:
                    off_mask |= mask
                assert k in all_h or (k, r) in FIX
            assert domain & ~on_mask == 0 and (domain & ~off_mask) >> y & 1
            # Any other phase at period h misses the same point y.
            digest.update(f'{t} {y} {chosen}\n'.encode())
            contexts += 1
            changes += h
    return onset, rows, dict(contexts=contexts, directed_changes=changes,
                             contexts_sha256=digest.hexdigest())


def integer_summary(n):
    return [n.bit_length(), sha256(n.to_bytes((n.bit_length()+7)//8, 'big')).hexdigest()]


def spectrum(onset, shared):
    reference = json.loads(authenticated(R12 / 'observer.json', '7893a6f8938b0f5a9e3193858072dbce3fe87cdeb7b2d1780ab8adc928a01557'))
    shared_rows = []
    shared_orders = {}
    for f, entry in shared['phase_classes'].items():
        f = int(f)
        valid_u = [u for u in range(f) if f != 55 or u % 5 in (0, 1, 2)]
        assert entry['active_classes'] == valid_u
        first = 14 if f in (11, 22) else 15
        assert entry['winning_cost_histogram'] == {first:len(valid_u)}
        shared_orders[f] = orders(f, 12)
        assert all(d//gcd(d, 36) == f for d in shared_orders[f])
        code = [first if (2+3*t) % f in valid_u else 0 for t in range(gcd(f, 5))]
        shared_rows.append([f, shared_orders[f], code])
    summary, first_order = [], {}
    for b in range(9, 16):
        hs = [h for h, code in onset.items() if any(0 < v <= b for v in code)]
        tail = {d for h in hs for d in orders(h)}
        if b == 12:
            assert hs == reference['groups']
            assert {str(h):[[d, str(carrier(d))] for d in orders(h)] for h in hs} == reference['orders']
        extra = {d for f, ds, code in shared_rows if any(0 < v <= b for v in code) for d in ds}
        all_orders = tail | extra
        for d in all_orders:
            first_order.setdefault(d, b)
        modulus = prod(carrier(d) for d in all_orders)
        summary.append([b, len(hs), len(tail), len(extra), len(tail & extra),
                        len(all_orders), max(hs), max(all_orders), *integer_summary(modulus)])
    ledger, checked = [], S4
    for d, first in sorted(first_order.items()):
        c, h, f = carrier(d), d//gcd(d, 36), d//gcd(d, 12)
        assert c > 1 and gcd(c, checked) == 1
        checked *= c
        full = []
        for t in range(h):
            tail = onset.get(h, [0])
            v = tail[t % len(tail)]
            options = [v] if v else []
            if f in shared_orders:
                assert d in shared_orders[f] and h == f
                if f != 55 or (2+3*t) % 5 in (0, 1, 2):
                    options.append(14 if f in (11, 22) else 15)
            full.append(min(options, default=0))
        assert min(v for v in full if v) == first
        counts = [1+sum(0 < v <= b for v in full) for b in (13, 14, 15)]
        ledger.append([d, h, f, first, *counts, *integer_summary(c)])
    return summary, shared_rows, ledger


def root_pair(covers, ledger):
    ds = [row[0] for row in ledger]
    hs = [row[1] for row in ledger]
    x, h = 336, 2240
    assert max(ds) == 80640 and max(hs) == h and all(d not in ds for d in (17920, 53760))
    assert 80640 in orders(h) and all(d in orders(2*h) for d in (17920, 53760))
    assert next(row[3] for row in ledger if row[0] == 80640) == 15
    # An entire primitive block realizes one phase, regardless of its factorization.
    chosen = {(80640, 0):x, (17920, 0):x, (53760, 0):x+h}
    use = Counter()
    activated = []
    rows = covers[x, h]
    assert rows[0] == (h, x) and len(rows) == 11
    for k, r in rows[1:]:
        if (k, r) in FIX:
            continue
        slot = slots(k)[use[k]]
        use[k] += 1
        assert slot[0] in ds and slot not in chosen
        chosen[slot] = r
        activated.append([*slot, k, r])
    assert all(d % 11 for d, i in chosen)
    replacement = [(2*h, x), (2*h, x+h)]
    assert all(any(hits(w, row) for row in rows[1:]+replacement)
               for w in range(lcm(L, 2*h)) if w % 35 in B)
    assert valid(x) and all(not hits(x, row) for row in rows[1:])
    moduli = {(d, i):m for d in ds+[17920, 53760] for i, m in enumerate(chunks(d))}
    inactive = prod(m for slot, m in moduli.items() if slot not in chosen)

    def join(left, right):
        a, m = left
        b, n = right
        return a+m*((b-a)*pow(m, -1, n) % n), m*n

    common = (0, inactive)
    for slot, t in chosen.items():
        if slot[0] != 80640:
            m = moduli[slot]
            common = join(common, (pow(2, -16-18*t, m), m))
    common = join(common, (A4, S4))
    target = moduli[80640, 0]
    on, modulus = join(common, (pow(2, -16-18*x, target), target))
    off, second = join(common, (0, target))
    assert modulus == second == prod(moduli.values())*S4
    assert 0 < on < modulus and 0 < off < modulus and on % S4 == off % S4 == A4
    assert gcd(on-off, modulus)*target == modulus
    for slot, m in moduli.items():
        if slot in chosen:
            t = chosen[slot]
            assert (pow(on, 2, m)*pow(2, 32+36*t, m)-1) % m == 0
            assert (off % m == 0 if slot[0] == 80640 else on % m == off % m)
        else:
            assert off % m == on % m == 0
    return dict(on=integer_summary(on), off=integer_summary(off),
                common_congruence_modulus=integer_summary(common[1]),
                whole_crt_modulus=integer_summary(modulus), target_order=80640,
                whole_target_block=integer_summary(target), target_tail_phase=x,
                tail_channels=rows, activated_other_chunks=activated, repair_orders=[17920, 53760])


def main():
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    base, cols = geometry()
    omissions = [prefix(base, step, parity) for step, parity in [(2,0), (4,0), (4,1)]]
    shared = recover_shared()
    costs, covers, lower = geometric_costs(paired_bounds())
    onset, groups, checked = phases(costs, covers)
    summary, common, ledger = spectrum(onset, shared)
    return dict(prefix_omission_bounds=omissions, shared_no_11_bound=shared_shapes(cols),
                dual_tests=lower, tail_contexts=checked, thresholds=summary,
                high_root_pair=root_pair(covers, ledger), shared_groups=common,
                tail_groups=groups, orders=ledger)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = main()
    text = '{\n' + ',\n'.join(
        '  '+json.dumps(k)+': '+('[\n'+',\n'.join('    '+json.dumps(r) for r in v)+'\n  ]'
                                 if isinstance(v, list) else json.dumps(v))
        for k, v in output.items()) + '\n}\n'
    if args.check:
        if (HERE / 'verification.json').read_text() != text:
            raise SystemExit('saved file differs')
        print('PASS: all tail certificates, shared contexts, spectra and high-order root pair')
    else:
        print(text, end='')
