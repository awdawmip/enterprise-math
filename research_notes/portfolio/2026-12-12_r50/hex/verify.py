"""Checks for the two independent reductions and the multiplicative counts."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from math import comb, gcd, isqrt, prod
from pathlib import Path
from random import Random
import sys

from count import count, count_polygon, floor_sum, height, mul, norm, points, star, UNITS
from hex_ring import HexRing

if not __debug__:
    raise RuntimeError("assertions must be enabled")


def eisenstein_exponents(z):
    """Extract the unordered exponents of prime factors from norm and content."""
    n, c = norm(z), gcd(*z)
    if not n:
        raise ValueError("zero has no finite factorization")
    p = 2
    while n > 1:
        if p*p > n:
            p = n
        if n % p == 0:
            a = b = 0
            while n % p == 0:
                n //= p
                a += 1
            while c % p == 0:
                c //= p
                b += 1
            if p == 3:
                assert b == a//2
                yield a
            elif p % 3 == 1:
                assert 2*b <= a
                yield b
                yield a-b
            else:
                assert 2*b == a
                yield b
        p += 1


def decompositions(z, k=2):
    return 6**(k-1)*prod(comb(e+k-1, k-1) for e in eisenstein_exponents(z))


def trace_digest(values):
    data = json.dumps(values, sort_keys=True, separators=(",", ":")).encode()
    return sha256(data).hexdigest()


def test_pairs(m):
    r = HexRing(m)
    H = list(points(r.s))
    assert len(H) == r.K
    assert all(r.representative(r.ell(z)) == r.reduce_by_adjugate(z) == z for z in H)
    inv = {x for x in range(r.K) if gcd(x, r.K) == 1 and
           r.J(pow(x, -1, r.K))*r.J(x) % r.K == 1}
    assert inv == set(map(r.ell, UNITS))
    products = Counter()
    for z, w in product(H, repeat=2):
        x, y = r.ell(z), r.ell(w)
        u = z[0]+w[0], z[1]+w[1]
        v = mul(z, w)
        assert r.add(z, w) == r.reduce_by_adjugate(u) == r.representative(x+y)
        reduced = r.multiply(z, w)
        assert reduced == r.reduce_by_adjugate(v) == r.representative(x*y)
        a, b = r.other(z), r.other(w)
        assert r.recover_product(x*y, a*b) == v
        assert ((a*b-r.J(x*y)) % r.K == 0) == (v == reduced)
        if v == reduced:
            products[x*y % r.K] += 1
    assert products[0] == 2*r.K-1
    for x in range(1, r.K):
        assert products[x] == decompositions(r.representative(x))
    assert sum(products.values()) == count(r.s)["all_pairs"]
    return dict(m=m, K=r.K, pairs=r.K**2, inverse_success=sorted(inv),
                multiplicative=sum(products.values()), output_counts_sha256=trace_digest(
                    [products[x] for x in range(r.K)]))


def test_centering(m):
    ring = HexRing(m)
    missed = 0
    for z in points(m-1):
        q, r = z
        d = q+m*r
        failed = abs(2*d) >= ring.K
        assert failed == (2*abs(r) > ring.s)
        assert ring.representative(d) == z
        missed += failed
    n = (ring.s//3+1)//2
    assert missed == 3*n*n-n
    return [m, missed]


def test_addresses(m):
    r = HexRing(m)
    boundary = retained = 0
    addresses = set()
    for n in range(m*m):
        rec = r.ports(n)
        sites = [(d["q"], d["r"]) for d in rec["sites"]]
        assert all(r.identity(z) == n for z in sites)
        assert not addresses.intersection(sites)
        addresses.update(sites)
        if rec["status"] == "retained":
            retained += 1
            site, = rec["sites"]
            assert r.dual_label(site["ell"]) == dict(n=n, **site)
        else:
            boundary += 1
            a, b = sites
            assert norm((a[0]-b[0], a[1]-b[1])) == m*m and r.ell(a) != r.ell(b)
    assert addresses == set(points(m))
    assert (retained, boundary) == (r.K, m-1)
    return dict(m=m, retained=retained, excluded=boundary, sites=len(addresses))


def test_triples(m):
    r = HexRing(m)
    H = [z for z in points(r.s) if norm(z)]
    products = Counter()
    aliases = 0
    lookup = {z: r.ell(z) for z in H}
    for z, w, u in product(H, repeat=3):
        v = mul(mul(z, w), u)
        inside = height(v) <= r.s
        if inside:
            assert max(height(mul(a, b)) for a, b in ((z,w),(w,u),(u,z))) <= r.s
            products[lookup[v]] += 1
        elif r.other(v) == r.J(r.ell(v)):
            aliases += 1
    assert all(products[x] == decompositions(r.representative(x), 3) for x in range(1, r.K))
    return dict(m=m, nonzero_triples=len(H)**3, inside=sum(products.values()),
                final_only_aliases=aliases)


def first_alias(m):
    r = HexRing(m)
    if m == 4:
        seq = [(1, 1)]*6
    elif m == 7:
        seq = [(3, 0), (2, 0), (1, 2), (3, -2)]
    elif m == 10:
        seq = [(-5, 1), (-5, 1), (3, 2)]
    elif m < 64:
        z = [(2,5), (4,5), (2,8), (3,9), (5,9), (3,12), (5,12), (3,15),
             (4,16), (3,18), (4,19), (3,21), (4,22), (3,24), (4,25), (5,26),
             (4,28)][(m-13)//3]
        seq = [z, star(z), (4, 0)]
    else:
        h = isqrt(m//3)
        t = h if (h-r.s) % 2 == 0 else h+1
        z = ((r.s-t)//2, t)
        seq = [z, star(z), (4, 0)]
    v = 1, 0
    for z in seq:
        assert 0 < height(z) <= r.s
        v = mul(v, z)
    t = r.reduce(v)
    assert height(v) > r.s and t != (0, 0) and r.other(v) == r.other(t)
    assert (v[0]-t[0]) % r.K == (v[1]-t[1]) % r.K == 0
    return dict(m=m, z=seq, raw=v, reduced=t)


def random_checks():
    rng = Random(52261212)
    vals = []
    for t in [1, 2, 3, 4, 8, 19, 64, 128, 512]:
        m = 4**t
        ring = HexRing(m)
        for _ in range(100):
            z = tuple(rng.randrange(-m**3, m**3) for _ in range(2))
            w = tuple(rng.randrange(-m**3, m**3) for _ in range(2))
            a, b = ring.reduce(z), ring.reduce(w)
            assert a == ring.reduce_by_adjugate(z)
            assert b == ring.reduce_by_adjugate(w)
            assert ring.multiply(z, w) == ring.reduce_by_adjugate(mul(a, b))
            assert ring.add(z, w) == ring.add(a, b)
            assert ring.recover_product(ring.ell(a)*ring.ell(b), ring.other(a)*ring.other(b)) == mul(a,b)
            orig = ring.identity(a)
            assert ring.ports(orig)["sites"] == [dict(q=a[0], r=a[1], ell=ring.ell(a))]
            vals.append([orig, ring.ell(a), norm(b)])
    for _ in range(10000):
        n, den = rng.randrange(81), rng.randrange(1, 200)
        a, b = rng.randrange(-1000, 1000), rng.randrange(-1000, 1000)
        assert floor_sum(n, a, b, den) == sum((a*j+b)//den for j in range(n))
    return dict(seed=52261212, input_pairs=len(vals), floor_sums=10000, sample_digest=trace_digest(vals))


def polygon_checks():
    rows = []
    for s in range(3, 64, 3):
        fast = count(s)
        H = [z for z in points(s) if norm(z)]
        assert len(H)+1 == fast["K"]
        assert sum(map(decompositions, H)) == fast["nonzero_pairs"]
        b = fast["cutoff"]
        if s <= 24:
            for z in points(b):
                if norm(z):
                    for h in (None, b):
                        direct = sum(height(mul(z,w)) <= s and
                                     (h is None or height(w) <= h) for w in H)
                        assert count_polygon(z, s, h) == direct
        rows.append([s, fast["nonzero_pairs"]])
    return rows


def scales(full):
    lines = Path(__file__).with_name("scales.jsonl").read_bytes().splitlines()
    assert len(lines) == 11
    for t, line in enumerate(lines, start=1):
        row = json.loads(line)
        assert row["m"] == 4**t and row["K"] == HexRing(4**t).K
        assert row["nonzero_pairs"] == 2*row["first_small"] - row["both_small"]
        assert row["all_pairs"] == row["nonzero_pairs"] + 2*row["K"] - 1
        if full or t <= 7:
            assert count(4**t-1) == row
    return trace_digest(list(map(json.loads, lines)))


def main():
    if sys.argv[1:] not in ([], ["--all"]):
        raise SystemExit("usage: verify.py [--all]")
    r = HexRing(256)
    a, b = r.representative(97), r.representative(673)
    assert 97*673 == r.K and r.multiply(a,b) == (0,0) and r.other(mul(a,b)) != 0
    example = r.ports(15017)
    assert [(z["q"],z["r"]) for z in example["sites"]] == [(-149,42),(107,42)]
    results = dict(pairs=[test_pairs(m) for m in (4,7,16)],
                   centered_misses=[test_centering(m) for m in [*range(4, 101, 3),256]],
                   addresses=[test_addresses(m) for m in (4,16,64,256)],
                   zero_divisors=dict(K=r.K, representatives=[a,b], raw=mul(a,b),
                                      product=r.multiply(a,b), mirror_product=r.other(mul(a,b))),
                   boundary_example=example, random_checks=random_checks(),
                   triples=[test_triples(4),test_triples(7)],
                   aliases=[first_alias(m) for m in [*range(4, 65, 3), *[4**t for t in range(4, 12)]]],
                   nonzero_by_divisors=polygon_checks(),
                   scale_digest=scales("--all" in sys.argv))
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
