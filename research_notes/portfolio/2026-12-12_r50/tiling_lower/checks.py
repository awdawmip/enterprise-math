"""Integer replay for the concentration and packing bounds. No third-party dependencies."""
from collections import Counter
from itertools import combinations
import json
from math import comb, gcd, isqrt, lcm


def floor_points(p):
    u = (1+isqrt(1+8*p))//2+1
    assert comb(u-1, 2) < p < comb(u, 2)
    return 1+u


def moment(n, p, count):
    h = n//2
    return h*((p-2)*count+n-p*p)-count*(count-h)+n*(n-1)*(n-2)


def finite(b):
    cost, ratio = 4-b, 2+b
    counters = Counter()
    worst = None
    for s in range(23, 256):
        p0 = comb(s-2, 2)+1
        for j in range(1, s):
            t, m = s+j, s-(ratio-1)*j-1
            if m <= 0:
                break
            counters['s_j'] += 1
            same = (t//m)*comb(m, 2)+comb(t % m, 2)
            for d in range(j+1):
                n = t-d
                available = comb(t, 2)-d
                heavy = d//(cost-1)
                assert 2*heavy <= n
                cheap = heavy*(n-heavy)
                counters['duplicate_counts'] += 1
                special = (cost == 2 and t == 2*m and d > 0)
                modified = same-(m-1 if special else 0)
                U = min(comb(n, 2),
                        (available+(cost-1)*modified)//cost,
                        (available+cost*modified+cheap)//(cost+1))
                if special:
                    counters['two_equal_case'] += 1
                    U = max(U, same)
                assert U <= s*s//2 and n < p0
                assert (p0-1)*(n//2) > 2*U
                if U < p0+2:
                    counters['line_count'] += 1
                else:
                    F = moment(n, p0, U)
                    assert F < 0, (b, s, j, d, n, m, U, F)
                    counters['moment'] += 1
                    item = (F, s, j, d, p0, U)
                    if worst is None or item > worst:
                        worst = item
    return dict(b=b, cost=cost, ratio=ratio, counts=dict(counters),
                largest_F_s_j_d_p0_U=worst)


def bounds(p, k, q):
    assert all(p % d for d in range(2, isqrt(p)+1)) and p > 200 and q % p and k >= 2
    s = floor_points(p)
    P = p**(k-1)
    M = p*P*q
    base = s*P*P
    parts = []
    for b in (1, 2):
        unit = gcd(q, lcm(*range(1, (p-1)//b+1)))
        Q = q//unit
        C = p*unit
        a, r = divmod(C, s)
        extra = max(0, (r*((a+1)*Q-P)+b+1)//(b+2))
        parts.append(dict(b=b, Q=Q, C=C, a=a, r=r, extra_per_low_row=extra,
                          lower=base+P*extra))
    new = max([M, base]+[x['lower'] for x in parts])
    return dict(p=p, k=k, q=q, s=s, P=P, M=M, base=base, by_color=parts, lower=new,
                gain_over_max_M_base=new-max(M, base))


def private_edges():
    p = 211
    H = [pow(34, i, p) for i in range(21)]
    R = [(a*x % p, a*pow(x, -1, p) % p) for x in H for a in (1, 85)]
    assert len(set(R)) == len({x for x, _ in R}) == 42
    secants = {}
    roots = {}
    for i, j in combinations(range(42), 2):
        x, y = R[i]
        u, v = R[j]
        r = (v-y)*pow(x-u, -1, p) % p
        w = (y+r*x) % p
        assert (r, w) not in secants
        secants[r, w] = (i, j)
        for a in range(p):
            roots.setdefault((a, (w-r*a) % p), []).append((i, j))
    assert len(roots) == p*p
    private = Counter(v[0] for key, v in roots.items() if key not in R and len(v) == 1)
    neighbors = [set() for _ in R]
    for i, j in private:
        neighbors[i].add(j)
        neighbors[j].add(i)
    reached = {0}
    while True:
        new = set.union(reached, *(neighbors[i] for i in reached))
        if new == reached:
            break
        reached = new
    assert len(reached) == 42
    witness = min(key for key, value in roots.items() if key not in R and len(value) == 1)
    i, j = roots[witness][0]
    return dict(two_hits=two_hits(p, R, witness, i, j),
                lines=len(secants), private_points=sum(private.values()), edges=len(private),
                connected=len(reached), degrees=sorted(Counter(map(len, neighbors)).items()))


def two_hits(p, R, point, i, j):
    """Concrete coloring blocked by the parent counterexample of colors.md."""
    q = 107
    assert q < p < 2*q and gcd(q, lcm(*range(1, (p+1)//2))) == 1
    a, c = point
    r = (c-R[i][1])*pow(R[i][0]-a, -1, p) % p
    assert ((R[j][0]-a)*r + R[j][1]-c) % p == 0
    Z, witnesses = {}, []
    collisions, seen, observations = [], set(), 0
    for idx, (x, y) in enumerate(R):
        slope = x-a
        if slope:
            root = (c-y)*pow(slope, -1, p) % p
            # Word i has a free first hit, word j a free second hit.
            want = -slope*q if idx == j else 0
            b = want*p-slope*root
        else:
            b = y-c
        assert (b-y+c) % p == 0
        witnesses.append((slope, b))
        if not slope:
            continue
        for u in range(p):
            n = root+p*u
            z = (n-r) % q if idx == j else 0
            if (n, z) in seen:
                collisions.append(u)
            seen.add((n, z))
            required = ((slope*n+b)//p) % p
            if required:
                assert Z.setdefault((n, z), required) == required
    assert collisions == [0, q]
    for idx, (x, y) in enumerate(R):
        A, B = witnesses[idx]
        for n in range(p*p):
            m = p*(x*n+y) % (p*p)
            z = (n-r) % q if idx == j else 0
            v = (m-p*(a*n+c)) % (p*p)
            actual = (v % p or v//p) if v else Z.get((n, z), 1)
            w = (A*n+B) % (p*p)
            assert actual and (not w or actual == (w % p or w//p))
            observations += 1
    return dict(k=2, q=q, missing=point, unique_pair=[i, j], root=r,
                hits=collisions, observations=observations)


def fixed_42(k, q):
    p = 211
    assert gcd(q, lcm(*range(1, 106))) == 1 and q % p
    P = p**(k-1)
    extra = P*max(0, (6*q-P+41)//42)
    return dict(p=p, k=k, q=q, base=42*P*P, gain=extra, lower=42*P*P+extra)


def main():
    return dict(concentration=[finite(1), finite(2)], private_42=private_edges(), restricted=fixed_42(3, 8861),
                samples=[bounds(*triple) for triple in
                         [(211, 3, 4831), (211, 4, 1023991), (211, 4, 1024*1009),
                          (223, 3, 5107), (1009, 3, 47339)]])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(main(), indent=2, sort_keys=True))
