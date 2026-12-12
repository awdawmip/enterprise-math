"""Exact checks for the high-order word-test construction. Python 3.10+."""
from collections import Counter
from itertools import combinations
import json
from math import comb, isqrt


def parameters(p):
    assert p > 200 and all(p % u for u in range(2, isqrt(p)+1))
    s = (1+isqrt(1+8*p))//2+2
    assert comb(s-2, 2) < p < comb(s-1, 2)
    num = p*p-s*p+comb(s, 2)
    den = p*p

    def allowed(n):
        return p**4*num**n < den**n

    low, high = 2, p
    assert allowed(high)
    while low+1 < high:
        r = (low+high)//2
        if allowed(r):
            high = r
        else:
            low = r
    return s, high


def capacity(p, L, t):
    if 2*L > p-3:
        return 0
    K = (15+8*L+p//2-1)//(p//2)
    return max(0, (p-L-3-2*K)//t)


def table(p):
    s, t = parameters(p)
    sizes = [capacity(p, L, t) for L in range(1, (p-1)//2)]
    levels = sum(x > 0 for x in sizes)
    assert sizes == sorted(sizes, reverse=True)
    return dict(p=p, s=s, t=t, max_L=levels, b_at_L1=sizes[0],
                b_at_L5=sizes[4], b_at_L9=sizes[8])


def bridge(p, q, b):
    """Return integer tracks (slope, intercept) with all mandated intersections."""
    D = 1+p*((p-1)//22)
    assert D % p == 1 and 3+22*D < p*p and 25*D >= p*p
    m = next(x for x in (4, 5) if q % p not in {x*i % p for i in range(-3, 4)})
    V = [2*m*i for i in range(4)]
    last = next(d for d in range(1, p)
                if len({(u*q+d*j+m*v) % p for u in range(2)
                        for j in range(4) for v in range(4)}) == 32)
    assert 1 <= b < p and q > 0 and q % p
    L = 1
    while (p*p-4*p)*D**(L-1) <= q:
        L += 1
    assert 2*L <= p-3
    # Primary horizontal tracks precede the remaining 15 starting tracks.
    horizontal = [(0, i) for i in range(max(b, 8))]
    plus = [(1, -i) for i in range(1, 7)]
    minus = [(-1, 8)]
    tracks = horizontal+plus+minus
    edges = [(x, y) for x in horizontal for y in plus]
    edges += [(x, minus[0]) for x in horizontal[:8]]
    left = right = [horizontal[2*i] for i in range(4)]
    z, slope, A, B, step = q, 0, 0, 0, 2
    digits = []
    for i in range(1, L+1):
        if i == L:
            w, base = z, last
            assert abs(w) < p*p-4*p+20
        else:
            w = next(z % D+u*D for u in range(-19, 19)
                     if 18 < (sum(digits)+z % D+u*D) % p < p-18)
            assert abs(w) <= 19*D
            base = D
        assert (z-w) % D == 0
        z = (z-w)//D
        digits.append(w)
        alpha = 3+max(0, -w)
        slope -= step
        A += alpha*step
        B += (alpha+w)*step
        step *= base
        assert step % p and (slope+2*i) % p == 0
        l2 = [(slope, A+j*step) for j in range(4)]
        r2 = [(slope, B+j*step) for j in range(4)]
        tracks.extend(l2+r2)
        for old, new in [(left, l2), (right, r2)]:
            for u in new:
                edges.extend((v, u) for v in old)
        left, right = l2, r2
    assert B-A == 2*q and sum(w*D**i for i, w in enumerate(digits)) == q
    assert len(tracks) == len({(d % p, a % p) for d, a in tracks})
    for l, r in zip(left, right):
        assert l[0] == r[0] and r[1]-l[1] == 2*q
    columns = []
    for (d, e), (a, c) in edges:
        assert (c-e) % (d-a) == 0
        n = (c-e)//(d-a)
        assert 0 <= n < p*p and d*n+e == a*n+c
        columns.append(n)
    return L, digits, tracks, edges, columns, V


def auxiliary(p, q, k, b):
    L, digits, tracks, edges, columns, V = bridge(p, q, b)
    s, t = parameters(p)
    assert 1 <= b <= capacity(p, L, t) and q <= b*p**(k-2)
    helpers = tracks[b:]
    slope_set = {d % p for d, e in helpers}
    K = (15+8*L+p//2-1)//(p//2)
    extras = sorted(set(range(p))-slope_set)[:2*K]
    assert len(extras) == 2*K
    used = set()
    anchor = {}
    for idx, (d, e) in enumerate(helpers):
        batch, row = divmod(idx, p//2)
        pts = [(d % p, (e+v) % p) for v in V]
        for x in extras[2*batch:2*batch+2]:
            pts += [(x, 2*row), (x, 2*row+1)]
        assert sorted(Counter(x for x, y in pts).values()) == [2, 2, 4]
        assert len(set(pts)) == 8 and not used.intersection(pts)
        used.update(pts)
        A = []
        for v in V:
            x, y = d % p, (e+v) % p
            X, Y = ((d-x)//p) % p, ((e+v-y)//p) % p
            A.append((x+p*X, y+p*Y))
        anchor[d, e] = A
    assert p-len(slope_set)-len(extras) >= b*t
    comparisons = 0
    for (u, v), n in zip(edges, columns):
        left = {(x*n+y) % (p*p) for x, y in anchor[u]} if u in anchor else None
        right = {(x*n+y) % (p*p) for x, y in anchor[v]} if v in anchor else None
        if left is not None and right is not None:
            assert left == right
            comparisons += 1
        subset = left if left is not None else right
        assert subset is not None and len({x % p for x in subset}) == 4
    assert all((b+i)-i == b and b+i < p*p for i in range(1, 7))
    return dict(p=p, q=q, k=k, b=b, L=L, digits=digits, lifts=V, helpers=len(helpers),
                auxiliary_pairs=len(used), integer_crossings=len(columns),
                auxiliary_crossings=comparisons, max_column=max(columns),
                unreserved_directions=p-len(slope_set)-2*K)


def explicit_211():
    """Use the 42-point set with 197 complete second-digit directions."""
    p = 211
    H = [pow(34, i, p) for i in range(21)]
    R = [(a*x % p, a*pow(x, -1, p) % p) for x in H for a in (1, 85)]
    lines = set()
    for (x, y), (u, v) in combinations(R, 2):
        r = (v-y)*pow(x-u, -1, p) % p
        lines.add((r, (r*x+y) % p))
    assert len(lines) == 861
    covered = bytearray(p*p)
    for r, t in lines:
        for x in range(p):
            covered[x*p+(t-r*x) % p] = 1
    assert all(covered)
    omitted = {0, 1, 2, 3, p-1, *(p-2*i for i in range(1, 10))}
    active = sorted(set(range(p))-omitted)
    assert len(active) == 197
    # The prefix/suffix bitset method is the one used in ../tiling/verify.py.
    full = (1 << p)-1
    projection = []
    cells = 0
    for r in range(p):
        values = {(r*x+y) % p for x, y in R}
        projection.append(len(values))
        bits = sum(1 << t for t in values)
        rotate = [((bits << i) | (bits >> (p-i))) & full for i in range(p)]
        inputs = [(r*x % p, x*x+r*x//p, x) for x in active]
        for j in range(p):
            raw = [0]*p
            for cut, high, x in inputs:
                raw[cut] |= rotate[(high+x*j) % p]
            after = [0]*(p+1)
            for i in range(p-1, -1, -1):
                after[i] = after[i+1] | raw[i]
            before = 0
            for t, current in enumerate(raw):
                before |= current
                late = after[t+1]
                reached = before | ((late << 1) & full) | (late >> (p-1))
                assert reached == full
            cells += p*p
    assert min(projection) >= 3 and cells == p**4
    return dict(points=len(R), secants=len(lines), min_projection=min(projection),
                omitted=sorted(omitted), active=len(active),
                main_tests=42*p*len(active), cells=cells)


def low_graph(p):
    def delta(v):
        return (v ^ 1)-v if v < 4 else 0

    all_pairs = {(a+delta(v), v) for a in range(p) for v in range(p)}
    assert len({(u % p, v) for u, v in all_pairs}) == p*p
    sizes = [len({(v+r*delta(v)) % p for v in range(p)}) for r in range(p)]
    assert sizes[:2] == [p, p] and min(sizes) >= p-4 and p-4*(p-min(sizes)) > 0
    return dict(p=p, low_pairs=p*p, min_projection=min(sizes),
                simultaneous_three_lower=p-4*(p-min(sizes)))


def main():
    samples = [auxiliary(211, 211**i-1, i+2, 1) for i in range(1, 14)]
    samples += [auxiliary(211, (211*211-4*211)*1900**8-1, 16, 1),
                auxiliary(2003, 2*2003**4-1, 6, 2),
                auxiliary(10007, 3*10007**3-1, 5, 3)]
    primes = [211, 223, 227, 229, 233, 239, 241, 251, 257, 307,
              503, 1009, 2003, 3001, 10007]
    for q in range(1, 211):
        bridge(211, (211*211-4*211)*1900**8-q, 1)
    for p in primes:
        assert parameters(p)[1] <= p-12
    return dict(residues_at_211=210, capacity=[table(p) for p in primes], examples=samples,
                main_211=explicit_211(), graph=low_graph(211))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(main(), indent=2, sort_keys=True))
