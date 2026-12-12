"""Probe banks chosen before the first read, with all intermediate reads hidden."""
from itertools import product
from terminal import ceildiv, cover, length, validate, vectors


def signature(x, y, T):
    """Unordered pair, same initial read, oriented by the initial sign."""
    if min(x) > min(y):
        x, y = y, x
    kappa = int(sum(x) > 0)
    if kappa:
        x, y = tuple(-v for v in y), tuple(-v for v in x)
    w = y[0]-x[0]
    assert w > 0 and all(b-a == w for a, b in zip(x, y)) and sum(y) <= -kappa
    return kappa, min(T, w), min(T+1, 1-kappa-sum(y)), x, y


def pair_row(x, y, H, T):
    k, w, p, x, y = signature(x, y, T)
    return k, w, p, tuple(min(T, H+v) for v in x), tuple(min(T, H-v) for v in y)


def separates(row, d):
    k, w, p, a, b = row
    if k:
        d = tuple(-v for v in d)
    lower = upper = False
    for vi, ai, bi in zip(d, a, b):
        if vi < -ai-w or vi > bi+w:
            return False
        lower |= vi < -ai
        upper |= vi > bi
    if lower or upper:
        return lower != upper
    return p <= sum(d) < p+len(a)*w


def rows(n, H, T, M):
    """All distinguishable pair types, plus one actual witness pair per type."""
    validate(n, H, T, M)
    if T == 0 or H < M:
        return
    last = H//M
    # Above T, when H >= 2T, handle w by two linear inequalities.
    head = min(last, T//M) if H >= 2*T else last
    ranges = [(j, j) for j in range(1, head+1)]
    if head < last:
        ranges.append((head+1, last))
    seen = set()
    for start, end in ranges:
        span = 2*H-start*M
        values = ([(j, T) for j in range(T)] + [(T, j) for j in range(T)] + [(T, T)]
                  if span >= 2*T else
                  [(min(j, T), min(span-j, T)) for j in range(span+1)])
        for pairs in product(values, repeat=n):
            a, b = zip(*pairs)
            locked = [u if u < T else 2*H-v if v < T else None for u, v in pairs]
            free = locked.count(None)
            c = sum(t for t in locked if t is not None) - n*H
            coeff = n-sum(u == T and v < T for u, v in pairs)
            for k in (0, 1):
                for p in range(1, T+2):
                    if min(a) == min(b) == T and p == T+1:
                        continue
                    key = k, min(T, start*M), p, a, b
                    if key in seen:
                        continue
                    limit = 1-k-p
                    # sum(y) varies over [c + free*T + coeff*w,
                    #    c + free*(2*H-T) + (coeff-free)*w].
                    bound = limit - c - free*T
                    j = min(end, bound//(coeff*M)) if coeff else end
                    if j < start or (coeff == 0 and bound < 0):
                        continue
                    w = j*M
                    top = c + free*(2*H-T) + (coeff-free)*w
                    if p <= T and top < limit:
                        continue
                    extra = bound - coeff*w if p <= T else 0
                    x = []
                    for u, v in pairs:
                        if u < T:
                            val = u
                        elif v < T:
                            val = 2*H-w-v
                        else:
                            fill = min(2*H-w-2*T, extra)
                            val = T+fill
                            extra -= fill
                        x.append(val-H)
                    assert extra == 0
                    x = tuple(x)
                    y = tuple(t+w for t in x)
                    if k:
                        x, y = tuple(-v for v in y), tuple(-v for v in x)
                    assert pair_row(x, y, H, T) == key
                    seen.add(key)
                    yield key, (x, y)


def exact(n, H, T, M):
    """Exact search for small T. Collapse duplicate requirements and probes."""
    classes = list(rows(n, H, T, M))
    if not classes:
        return 0, [], []
    tests = [d for d in vectors(n, T) if length(d)]
    clauses = set()
    for key, _ in classes:
        allowed = tuple(j for j, d in enumerate(tests) if separates(key, d))
        assert allowed
        clauses.add(allowed)
    masks = [0]*len(tests)
    for z, clause in enumerate(sorted(clauses)):
        for j in clause:
            masks[j] |= 1 << z
    counts = []
    for prices in (None, list(map(length, tests))):
        cost, indices = cover(masks, prices)
        design = [tests[i] for i in indices]
        assert cost == (len(design) if prices is None else sum(map(length, design)))
        counts.append(design)
    return len(classes), *counts


def grouped(n, T, M):
    """A bank giving minimum total length if (n+1)*T <= n*(H-M)."""
    validate(n, 0, T, M)
    result = []
    for j, a in enumerate(range(T, 0, -M)):
        width = min(n, T//a)
        axes = list(range(n))
        blocks = []
        if j % n == 0 and width > 1 and n % width != 1:
            blocks.append([axes.pop()])
        blocks.extend(axes[k:k+width] for k in range(0, len(axes), width))
        for block in blocks:
            for s in (1, -1):
                result.append(tuple(s*a if i in block else 0 for i in range(n)))
    return result


def letters_min(n, H, T, M):
    validate(n, H, T, M)
    if (n+1)*T > n*(H-M):
        raise ValueError("outside compression regime")
    m = ceildiv(T, M)
    return n*m*(2*T-(m-1)*M)


def large_box(n, T, M):
    return M + T + ceildiv(M+T, n-2)


def short_frontier(n, H, T, M):
    """(minimum count, total length, realizing bank) on each Pareto vertex.

    Large-box condition is a sufficient one, not asserted necessary.
    """
    validate(n, H, T, M)
    if H < large_box(n, T, M) or T > 3*M:
        raise ValueError("requires H>=large_box(n,T,M), T<=3M")
    base = letters_min(n, H, T, M)
    if T <= 2*M:
        result = grouped(n, T, M)
        assert sum(map(length, result)) == base
        return [(len(result), base, result)]
    u, r = T-M, T-2*M

    def step(*legs):
        z = [0]*n
        for i, value in legs:
            assert z[i] == 0
            z[i] = value
        assert length(z) <= T
        return tuple(z)

    def chain(s):
        return [step((0, s*r))] + [step((i, s*u), (i+1, s*r)) for i in range(n-1)]

    def cycle(s, mixed=False):
        return [step((i, s*u), ((i+1) % n, s*r),
                     *([(2, -s*r)] if mixed and i == 0 else [])) for i in range(n)]

    pure = [step((i, s*T)) for s in (1, -1) for i in range(n)]
    joint = [chain(1) + chain(-1) + [step((n-1, u)), step((n-1, -u))],
             chain(1) + [step((n-1, u), (0, -r))] + cycle(-1)]
    if 2*r <= M:
        joint.append(cycle(1, True) + cycle(-1, True))
    ans = []
    for j, probes in enumerate(joint):
        design = pure + probes
        assert len(design) == 4*n+2-j and sum(map(length, design)) == base+j*r
        ans.append((len(design), base+j*r, design))
    return ans[::-1]


def economy(n, H, T, M):
    """Minimum number of tests among all minimum-letter banks for H>=large_box(n,T,M).

    Use the same optimal inclusion-maximal schedule separately for each sign.
    The integer state counts how many levels each axis has already visited.
    """
    from functools import lru_cache
    from itertools import combinations

    validate(n, H, T, M)
    if H < large_box(n, T, M):
        raise ValueError("outside the large-box theorem")
    if not T:
        return [], 1
    m = ceildiv(T, M)
    r = T - (m-1)*M

    @lru_cache(None)
    def go(state):
        if min(state) == m:
            return (0, ())
        price = [a*M+r for a in state]
        active = tuple(j for j, a in enumerate(state) if a < m)
        successors = {}
        for width in range(len(active), 0, -1):
            for group in combinations(active, width):
                cost = sum(price[j] for j in group)
                if cost > T or any(cost + price[j] <= T for j in active if j not in group):
                    continue
                child = tuple(sorted(a+(j in group) for j, a in enumerate(state)))
                successors.setdefault(child, group)
        return min((1+go(s)[0], g) for s, g in successors.items())

    actual = [0]*n
    size = go(tuple(actual))[0]
    positive = []
    while min(actual) < m:
        order = sorted(range(n), key=actual.__getitem__)
        _, group = go(tuple(actual[j] for j in order))
        row = [0]*n
        for a in group:
            j = order[a]
            row[j] = actual[j]*M+r
            actual[j] += 1
        positive.append(tuple(row))
    assert len(positive) == size
    weights = sorted({0, *(sum(d) for d in positive)})
    assert weights[-1] == T and max(b-a for a, b in zip(weights, weights[1:])) <= n*M
    design = positive + [tuple(-v for v in d) for d in positive]
    assert sum(map(length, design)) == letters_min(n, H, T, M)
    visited = go.cache_info().currsize
    go.cache_clear()
    return design, visited


def three_count(T, M):
    """Closed count for n=3, minimum letters, H>=2*(M+T)."""
    validate(3, 0, T, M)
    if T == 0:
        return 0
    m = ceildiv(T, M)
    c = (m + int(2*(T-(m-1)*M) <= M))//3
    return 2 * (2*m + ceildiv(m-2*c, 8))


def three_economy(T, M):
    """Linear-output construction attaining the closed count on the two signs."""
    target = three_count(T, M)
    if not target:
        return []
    m = ceildiv(T, M)
    r = T-(m-1)*M
    c = (m+int(2*r <= M))//3
    L = m-2*c
    have = [0]*3
    groups = []

    def append(axes):
        groups.append(tuple(axes))
        for j in axes:
            have[j] += 1

    for _ in range(c):
        append((0, 1, 2))
    done = 0
    for pair in ((0, 1), (0, 2), (1, 2)):
        for _ in range((L-done)//2):
            append(pair)
            done += 1
    for j in range(3):
        for _ in range(m-have[j]):
            append((j,))
    # This schedule itself has no sign-test gaps. Also checked directly.
    levels = [0]*3
    positive = []
    for group in groups:
        row = [0]*3
        for j in group:
            row[j] = levels[j]*M+r
            levels[j] += 1
        assert length(row) <= T
        positive.append(tuple(row))
    assert 2*len(positive) == target
    weights = sorted({0, *(sum(d) for d in positive)})
    assert weights[-1] == T and max(b-a for a, b in zip(weights, weights[1:])) <= 3*M
    return positive + [tuple(-v for v in d) for d in positive]
