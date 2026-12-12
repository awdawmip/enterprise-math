"""Exact integer checks of thresholds, color placement and finite matchings."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
import sys
from math import comb, isqrt, prod


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p)+1))


def small(p):
    s = (1+isqrt(1+8*p))//2+1
    assert comb(s-1, 2) <= p < comb(s, 2) < 2*(p-1)
    d, n, m = s-1, p, 0
    while n:
        n -= (d*n+p-1)//p
        m += 1
    num = (6*p**6+p**7+3*p**8) * (p*p-s*p+comb(s, 2))**(2*(p-3))
    den = 6*(p*p)**(2*(p-3))
    assert num < den
    bound = p//(m+2)
    return dict(s=s, d=d, m=m, B=bound, q_at_most=p*bound,
                upper_millionths=(10**6*num+den-1)//den)


def overlap(p, m, D):
    assert 0 < D <= m <= p//3
    num = (p**8*comb(p, 3)*(p-2*D+1)**(p-3)*p**(p-1) +
           p**7*comb(p, 2)*max((p-m)*p, (p-D)**2)**(p-2))
    den = p**(2*(p-2))
    return num < den


def saturation(p, m):
    old = [1]*(m+1)
    for t in range(m-1, -1, -1):
        f = p-t
        old = [(f*f-f-max(0, t-j-2)*(p-2*t))*old[j]+f*old[j+1]
               for j in range(t+1)]
        assert all(a <= b for a, b in zip(old, old[1:]))
    return old[0]


def matching(p, ell):
    m = p//ell
    D = (3*m+6)//7
    if m < 7 or not overlap(p, m, D):
        return False
    falling = prod(range(p-m+1, p+1))
    E = ell*p*comb(p, D-1)*(D-1)**m
    if E >= falling:
        return False
    C = ell*p*p*saturation(p, m)
    return C+falling*E < falling*falling


def perm(p, i):
    return sorted(range(p), key=lambda j: sha256(f"{p}/0/{i}/{j}".encode()).digest())


def check_set(p, S):
    """Input in (s,t) coordinates. Excluded lines are t-s constant."""
    R = [((b-a) % p, a) for a, b in S]
    assert len(R) == len(set(R))
    lines = set()
    for (x, y), (u, v) in combinations(R, 2):
        if x != u:
            r = (v-y)*pow(x-u, -1, p) % p
            lines.add((r, (r*x+y) % p))
    covered = bytearray(p*p)
    for x, y in R:
        covered[x*p+y] = 1
    for r, t in lines:
        for x in range(p):
            covered[x*p+(t-r*x) % p] = 1
    assert all(covered)
    return [len(S), len(lines), min(len({(r*x+y) % p for x, y in R}) for r in range(p))]


def check_matching(p, groups):
    whole = sum(groups, [])
    assert sorted(x for x, _ in whole) == sorted(y for _, y in whole) == list(range(p))
    rows = [check_set(p, group) for group in groups]
    assert overlap(p, min(row[0] for row in rows), min(row[2] for row in rows))
    return rows


def direct(p):
    m = p//3
    pairs = list(zip(perm(p, 0), perm(p, 1)))
    return check_matching(p, [pairs[:m], pairs[m:2*m], pairs[2*m:]])


def threshold(p):
    assert prime(p)
    assert overlap(p, p//3, (3*(p//3)+6)//7)
    ell = next((i for i in range(p//7, 2, -1) if matching(p, i)), 0)
    if not ell:
        assert p < 239
        ell = 3
    m = p//ell
    return dict(p=p, pure=small(p), ell=ell, match_min=m, q_at_least=p*((p+ell-1)//ell))


def colored(p, q):
    assert q > p*p//4 and q % p
    e = 2 if (p+2) % 3 == 1 else 3
    slope = [(0, 1, -1)[j % 3] if j < q-q % 3 else 0 for j in range(q)]
    assert sorted((h+slope[h]) % q for h in range(q)) == list(range(q))
    seen = bytearray(q)
    lengths, minimum, max_span = Counter(), 45, 0
    for a in range(p):
        H = [p*j+(a+e*j) % p for j in range(q//p+1)]
        H = [h for h in H if h < q]
        L = len(H)
        lengths[L] += 1
        assert q//p <= L <= (q+p-1)//p
        for h in H:
            assert not seen[h]
            seen[h] = 1
        assert len({h % p for h in H[:51]}) == 51
        assert sum(slope[h] == 1 for h in H[:20]) >= 6
        assert sum(slope[h] == 0 for h in H[20:46]) >= 8
        assert any(slope[h] == -1 for h in H[46:51])
        ext = H+[h+q for h in H[:45]]
        for i in range(L):
            S = ext[i:i+45]
            counts = Counter(slope[h % q] for h in S)
            minimum = min(minimum, counts[-1], counts[0], counts[1])
            max_span = max(max_span, ext[i+45]-ext[i])
            for s in (-1, 0, 1):
                rows = [h % p for h in S if slope[h % q] == s]
                assert len(set(rows[:9])) >= 5 and len(set(rows[-9:])) >= 5
    assert all(seen) and minimum >= 12 and 2*max_span < p*p
    return dict(p=p, q=q, e=e, sizes=sorted(lengths.items()), min_count_in_45=minimum,
                max_45_step_span=max_span, distinct_endpoints=True)


def four_groups():
    p = 211
    H = [pow(34, i, p) for i in range(21)]
    base = [(a*x % p, b*pow(4*x, -1, p) % p) for x in H for a, b in ((1, 1), (2, 131))]
    tails = [
        [(7, 208), (29, 156), (36, 36), (96, 114), (109, 169), (114, 89),
         (127, 72), (164, 201), (186, 71), (192, 198), (201, 205)],
        [(0, 29), (17, 82), (37, 109), (78, 164), (82, 45), (89, 49),
         (99, 37), (106, 7), (156, 53), (169, 0), (208, 98)],
        [(27, 119), (45, 192), (71, 195), (74, 191), (93, 127), (119, 90),
         (142, 96), (167, 27), (189, 203), (195, 189), (198, 93)],
        [(49, 74), (53, 186), (72, 167), (90, 78), (98, 17),
         (120, 150), (150, 106), (191, 99), (203, 120), (205, 142)]]
    shifts = (2, 3, 4, 0)
    return [[(4**i*u % p, 4**(i+shifts[i])*v % p) for u, v in base]+tails[i]
            for i in range(4)]


def direct_size(groups, n, x0):
    p = 211
    S = set()
    for i, group in enumerate(groups):
        x = (x0+i) % p
        for y in range(p):
            for u, v in group:
                Y = (u+y*y) % p
                X = (v-(x+y)//p-Y) % p
                S.add(((x+p*X)*n + (y+p*Y)) % (p*p))
    return len(S)


def all_columns(groups):
    """Compute all p^3 sizes via exact bitsets and sums on arithmetic progressions."""
    p = 211
    F = range(p)
    best = p*p+1
    full = (1 << p)-1
    intervals, checked, sum_sizes = 0, 0, 0

    def rotate(bits, i):
        return ((bits << i) | (bits >> (p-i))) & full

    for r in F:
        P = [sum(1 << s for s in {(u+r*(v-u)) % p for u, v in group}) for group in groups]
        A, B, C = [[rotate(k, i) for i in F] for k in P[1:]]
        saved = {}
        K = 2*r*(r-1) % p
        step = K or 1
        inv = pow(step, -1, p)
        for x0 in F:
            slots = [(x0+i) % p for i in range(4)]
            cuts = sorted({0, p, *[r*x % p for x in slots], *[(r-1)*x % p for x in slots]})
            total = [0]*p
            for t, end in zip(cuts, cuts[1:]):
                intervals += 1
                Z = []
                for x in slots:
                    y = (t-r*x) % p
                    Z.append(((r*x+y)//p-r*((x+y)//p)+(1-r)*y*y) % p)
                a = (Z[1]-Z[0]) % p
                b = (Z[2]-Z[0]-2*a) % p
                c = (Z[3]-Z[0]-3*a) % p
                if (b, c) not in saved:
                    hits = [(P[0] | A[j] | B[(2*j+b) % p] | C[(3*j+c) % p]).bit_count()
                            for j in F]
                    if K:
                        prefix = [0]
                        for i in range(3*p):
                            prefix.append(prefix[-1]+hits[(i*K) % p])
                        saved[b, c] = prefix
                    else:
                        saved[b, c] = hits
                T = saved[b, c]
                length = end-t
                # Slot j in total means actual column r+p*((step*j) mod p).
                if K:
                    start = a*inv % p
                    total = [q+u-v for q, u, v in
                             zip(total, T[start+length:start+length+p], T[start:start+p])]
                else:
                    total = [q+u*length for q, u in zip(total, T[a:]+T[:a])]
            sum_sizes += sum(total)
            minimum = min(total)
            if minimum < best:
                best = minimum
                witness = (r+p*((step*total.index(best)) % p), x0)
            if r in (0, 1):
                assert total[0] == p*p
            if x0 in (0, 209, 210) and r in (0, 1, 2, 105, 107, 210):
                for j in (0, 1, 73, 210):
                    assert total[j] == direct_size(groups, r+p*((step*j) % p), x0)
                    checked += 1
    assert best == direct_size(groups, *witness)
    common = 2*best-p*p
    assert common > 4*p
    return dict(q_at_least=p*((p+3)//4), slots=check_matching(p, groups),
                sizes_checked=p**3, carry_intervals=intervals, sum_sizes=sum_sizes,
                direct_checks=checked+1, minimum=best, witness_n_x=witness,
                intersection_at_least=common, same_word_hits_at_least=(common+p-1)//p)


def main():
    assert (211**11+3*211**9)*3**208 < 6*4**208
    primes = [p for p in range(211, 260) if prime(p)] + [307, 503, 1009, 2003, 3001]
    return dict(integer_bound_examples=[threshold(p) for p in primes],
                three_direct=[[p, direct(p)] for p in primes if p < 239],
                colors=[colored(p, q) for p in (211, 227) for q in
                        (p*p//4+1, p*p//4+2, p*p//4+3, 2*p*p+1)],
                four_explicit=all_columns(four_groups()))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    if sys.argv[1:] == ['--emit-four']:
        for group in four_groups():
            print(len(group))
            for u, v in group:
                print(u, v)
    elif sys.argv[1:]:
        raise SystemExit('Unsupported option')
    else:
        print(json.dumps(main(), indent=2, sort_keys=True))
