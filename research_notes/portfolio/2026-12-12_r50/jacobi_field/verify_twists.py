"""Finite checks of shifts, transferred markers and the sharp support bound."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from fields import Table
from twists import Twist, profile, primes
from verify import POOL, irreducible, mul, rem, power, has_order


def candidates(d):
    steps = [d//r for r in primes(d) if d % r == 0]
    h = [0]*d
    for bits in product([0, 1], repeat=len(steps)):
        i = sum(x*y for x, y in zip(steps, bits)) % d
        assert not h[i]
        h[i] = (-1)**(len(steps)-sum(bits))
    assert sum(h) == 0 and sum(abs(x) for x in h) == 2**len(steps)
    for j in steps:
        assert all(sum(h[a::j]) == 0 for a in range(j))
    return h


def support_check():
    count = 0
    for d in range(2, 121):
        h = candidates(d)
        if d > 12:
            continue
        for size in range(1, sum(abs(c) for c in h)):
            for S in combinations(range(d), size):
                assert any(1 in Counter(i % (d//r) for i in S).values()
                           for r in primes(d) if d % r == 0)
                count += 1
    return count


def independent_values(t):
    """Evaluate the sparse signed product, independently of H(p) powering."""
    p, K = t.p, t.K
    if t.d == 1:
        return [pow(i, t.T, p) for i in range(p)]
    h = candidates(t.d)
    conjugates = [(power([0, 1], p**i, K.g, p), s) for i, s in enumerate(h) if s]
    vals = []
    for x in range(p):
        a, b = [1], [1]
        for v, sign in conjugates:
            linear = [(v[0]+x) % p]+v[1:]
            if sign == 1:
                a = rem(mul(a, linear, p), K.g, p)
            else:
                b = rem(mul(b, linear, p), K.g, p)
        z = rem(mul(a, power(b, p**K.d-2, K.g, p), p), K.g, p)
        value = tuple(power(z, t.T, K.g, p))
        assert value == K.power(K.add(K.x, K.number(x)), t.exponent)
        vals.append(value)
    return vals


def run():
    digest = sha256()
    stats = Counter(impossible_supports=support_check())
    examples = []
    triples = [(p, min(p-1, 31), d) for p in sorted(POOL) if p <= 59
               for d in range(1, min(p-1, 6)+1)]
    triples += [(19, 3, 1), (19, 3, 2), (31, 19, 6), (47, 19, 4), (67, 31, 3),
                (107, 7, 1), (107, 7, 2), (163, 31, 3), (191, 31, 3),
                (191, 31, 4), (307, 31, 4), (653, 19, 3)]
    for p, n, d in triples:
        pool = {r: ell for r, ell in POOL[p].items() if r <= n}
        N, T, _, _, width = profile(p, n, d)
        if d > 1 and 2*width*T-1 > p:
            stats["outside_shift_bound"] += 1
            continue
        table = Table(p, pool)
        tw = Twist(table, n, d, stats)
        irreducible(tw.K.g, p)
        for r, (s, v) in tw.markers.items():
            has_order(v, r**s, tw.K.g, p)
            stats["markers"] += 1
        vals = independent_values(tw)
        stats["profiles"] += 1
        stats["points"] += p
        worst, pair = -1, None
        for step in range(1, p):
            bad = [x for x in range(p) if vals[x] == vals[(x+step) % p]]
            assert len(bad) < tw.bound(2)
            stats["nonzero_differences"] += 1
            if len(bad) > worst:
                worst = len(bad)
                start = bad[0] if bad else 0
                pair = [start, (start+step) % p]
        paid_list = []
        for roots in (pair, list(range(min(5, n))), list(range(min(8, n)))):
            F = [1]
            for x in roots:
                F = mul(F, [-x, 1], p)
            before = stats["shifts"]
            G = tw.split(tuple(F))
            paid = stats["shifts"]-before
            assert 1 <= paid <= tw.bound(len(roots))
            assert 1 < len(G) < len(F) and not rem(F, G, p)
            stats["split_checks"] += 1
            paid_list.append(paid)
            digest.update(f"{p} {n} {d} {F} {G} {paid}\n".encode())
        assert all(r <= n for r in table.entries)
        if p > 59 or (n, d) in ((19, 4), (19, 6)):
            examples.append(dict(p=p, n=n, d=d, N=N, T=T, cap=tw.cap,
                                 bad_max=worst, shifts_used=paid_list))
    return dict(counts=stats, examples=examples, sha256=digest.hexdigest())


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
