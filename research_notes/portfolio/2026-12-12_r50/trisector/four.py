"""Finite cyclic membership queries. A center c means a test x in F+c."""
from itertools import combinations

NORMAL = (-2, -1, 1, 2)


def ceildiv(a, b):
    return -(-a//b)


def predicted(q):
    """Minimum fixed, adaptive, and consecutive costs at h=5/3."""
    n = 2*q
    return q-q//5-int(q % 5 == 4), ceildiv(4*q+3, 7), 2*((n+1)//3)-1


def fixed_centers(q):
    """Normalized centers. At h=5/3 ask offsets -c/3 modulo 2q."""
    if q % 5 == 4:
        omit = {q-1, 1, *range(3, q-1, 5)}
        extra = [3]
    else:
        omit = set(range(0, 5*(q//5), 5))
        extra = []
    return [2*j for j in range(q) if j not in omit]+extra


def adaptive_centers(q):
    """Prefix on the all-negative branch. At most two further tests suffice."""
    n = 2*q
    k = predicted(q)[1]-2
    a = k//2
    if k == 2:
        gaps = [5, 5]
    elif k % 2:
        h = 7*a+9-n
        assert 0 <= h <= 3
        gaps = [2, 5]*(a-1)+[6-h, 5, 5]
    else:
        h = 7*a+5-n
        assert 0 <= h <= 2
        gaps = [2, 5]*(a-2)+[4, 5-h, 5, 5]
    assert len(gaps) == k and min(gaps) > 0 and sum(gaps) == n
    centers = [0]
    for gap in gaps[:-1]:
        centers.append(centers[-1]+gap)
    return centers


def hits(n, shape, c):
    return {(c+u) % n for u in shape}


def signatures(n, shape, centers):
    """Sparse signature of each possible initial phase."""
    labels = [[] for _ in range(n)]
    for c in centers:
        for x in hits(n, shape, c):
            labels[x].append(c)
    return [tuple(z) for z in labels]


def split(n, shape, states):
    """Find a test splitting a set of size at most 4 into groups of size <=2."""
    assert 2 <= len(states) <= 4
    for x in sorted(states):
        for f in shape:
            c = (x-f) % n
            m = len(states & hits(n, shape, c))
            if m and m < len(states) and max(m, len(states)-m) <= 2:
                return c
    return None


def verify_strategy(n, shape, centers):
    """Build every terminal subtree. Return worst depth and all leaf count."""
    def end(states, depth, remain):
        if not states:
            return 0, 0
        if len(states) == 1:
            return depth, 1
        assert remain > 0
        c = split(n, shape, states)
        assert c is not None
        positive = states & hits(n, shape, c)
        d, s = end(positive, depth+1, remain-1)
        e, t = end(states-positive, depth+1, remain-1)
        return max(d, e), s+t

    unknown = set(range(n))
    depth = leaves = 0
    for j, c in enumerate(centers, 1):
        positive = unknown & hits(n, shape, c)
        d, k = end(positive, j, 2)
        depth = max(depth, d)
        leaves += k
        unknown -= positive
    d, k = end(unknown, len(centers), 2)
    assert leaves+k == n
    return max(depth, d), leaves+k


def consecutive(n, shape):
    """Exact window length via difference shifts and disjoint gap alignments."""
    f = sorted({x % n for x in shape})
    assert f
    forbidden = {(x-y) % n for x in f for y in f}
    gaps = [(x, (f[i+1] if i+1 < len(f) else f[0]+n)-x-1)
            for i, x in enumerate(f)]
    best = 0
    for e in forbidden-{0}:
        diff = sorted(set(f) ^ hits(n, f, e))
        if not diff:
            return None
        best = max(best, max(b-a for a, b in zip(diff, diff[1:]+[diff[0]+n])))
    if len(forbidden) < n:
        for x, a in gaps:
            for y, b in gaps:
                j = 0
                while (x+j-y) % n in forbidden:
                    j += 1
                if a >= j:
                    best = max(best, 1+min(a-j, b))
    return best


def endpoint_cover(n, d, used):
    """Minimum edge cover on selected vertices of the step-d cycle."""
    if len(used) == n:
        return [(2*i*d) % n for i in range(n//2)]
    after_gap = next(x for x in range(n) if x not in used)
    result = []
    run = []
    for i in range(1, n+1):
        v = (after_gap+i*d) % n
        if v in used:
            run.append(v)
        elif run:
            if len(run) == 1:
                return None
            result.extend(run[:-1:2])
            if len(run) % 2:
                result.append(run[-2])
            run = []
    return result


def adaptive_near(q, d, excess):
    """Return suitable centers in the {0,1,d,d+1} chart, or None.

    Search all strategies of depth <= (q+3)/2 + excess via run boundaries.
    This exact decision method is meant for small excess.
    """
    n = 2*q
    shape = (0, 1, d, d+1)
    assert q >= 5 and d % 2 and d % q not in (0, 1, q-1) and excess >= 0
    k = (q-1)//2+excess
    for j in range(0, min(n, 4*excess+6)+1, 2):
        choices = combinations(range(1, n), j-1) if j else [()]
        for rest in choices:
            flat = {0, *rest} if j else set()
            v = False
            ones = set()
            for x in range(n):
                if v:
                    ones.add(x)
                v ^= x not in flat
            assert not v
            for s in (ones, set(range(n))-ones):
                if len(s) > 2*k or 2*len(s) < n-4:
                    continue
                u = {x for x in flat if x not in s}
                if len(u) > 4:
                    continue
                if len(u) == 4 and split(n, shape, {(x+1) % n for x in u}) is None:
                    continue
                centers = endpoint_cover(n, d, s)
                if centers is not None and len(centers) <= k:
                    assert verify_strategy(n, shape, centers)[0] <= k+2
                    return centers
    return None
