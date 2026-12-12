"""Observer calculation by event index for the fixed R11 preparation.
No physical tick transition here. See README.md for the argument.
"""
from collections import Counter
from dataclasses import dataclass

V = tuple(range(8))
J = (0, 1, 2)
WALL = ((0,) * 9,) * 8
DIRECTIONS = (4, 2, 1)


def neighbor(v, j):
    return v ^ DIRECTIONS[j]


def received_slots(phase, extra):
    """The output names are *source*, port, type, absolute relative deadline."""
    assert type(phase) is int and 0 <= phase < 6
    template = ((1, 1), (2, 2)) if not phase % 2 else ((0, 1), (1, 2), (2, 1), (2, 3))
    src = {(v, j, r) for v in V for j, r in template}
    if not set(extra) <= src or any(type(d) is not int or d < 0 for d in extra.values()):
        raise ValueError("bad delayed slot")
    return tuple((v, j, j, r + extra.get((v, j, r), 0)) for v, j, r in sorted(src))


@dataclass(frozen=True)
class Case:
    name: str
    phase: int
    slots: tuple

    @property
    def M(self):
        return max(s[-1] for s in self.slots)

    @property
    def alpha(self):
        return 1 + (self.phase % 2)

    def base(self, k):
        return self.alpha + 2 * (k - 1)


def lag_cost(j, m):
    return (j + 1 - 2 * m + 2) // 3


def matvec(mat, z):
    return tuple(max(a + y for a, y in zip(row, z) if a is not None) for row in mat)


def square(mat):
    product = []
    for row in mat:
        r = [None] * 16
        for a, factor in zip(row, mat):
            if a is None:
                continue
            for i, b in enumerate(factor):
                if b is not None and (r[i] is None or r[i] < a + b):
                    r[i] = a + b
        product.append(r)
    return product


def operator(stock):
    mat = [[None] * 16 for _ in range(16)]
    for v in V:
        mat[v][v] = mat[8 + v][v] = 0
        for j, m in enumerate(stock[v]):
            if m:
                mat[v][8 * (m - 1) + neighbor(v, j)] = lag_cost(j, m)
    # A zero-stock edge always has j=2 and is isolated if its reverse is positive.
    for v in V:
        if stock[v][2] == 0:
            u = neighbor(v, 2)
            assert stock[u][2] > 0
            for i, w in enumerate(mat[u]):
                if w is not None and (mat[v][i] is None or w + 1 > mat[v][i]):
                    mat[v][i] = w + 1
    return mat


def edge_bound(g):
    assert all(abs(g[v] - g[neighbor(v, j)]) <= 2 for v in V for j in J)


def segment(c, s, e, g, last, work):
    """Inclusive ticks s+1..e with constant total initial receipts after delivery."""
    stock = [[2, 2, 2] for _ in V]
    for u, j, role, h in c.slots:
        assert h <= s + 1 or h > e
        if h > e:
            stock[neighbor(u, j)][role] -= 1
    ice = {v for v in V if stock[v][2] == stock[v ^ 1][2] == 0}
    assert all(g[v] == 0 for v in ice)
    work["segments"] += 1
    if ice:
        work["blocked_pair_segments"] += 1
    if any(stock[v][2] == 0 and v not in ice for v in V):
        work["one_way_zero_segments"] += 1
    edge_bound(g)
    lo, hi = min(g), max(g)
    assert hi - lo <= 6
    limit = max(0, 1 + (e - c.alpha) // 2)
    n = min(limit, 6 if ice else hi + 2)
    out = list(g)
    tail = list(last)
    # None in this finite head means no release in the fixed-stock continuation.
    ell = {}
    for v in V:
        for i, t in enumerate(reversed(last[v])):
            k = g[v] - i
            ell[v, k] = (t - c.base(k)) // 3
            assert c.base(k) + 3 * ell[v, k] == t
    order = sorted(V, key=lambda v: stock[v][2] == 0)
    for k in range(lo + 1, n + 1):
        work["head_indices"] += 1
        for v in order:
            if k <= g[v]:
                continue
            if v in ice:
                ell[v, k] = None
                continue
            choices = [0, (s + 1 - c.base(k) + 2) // 3, ell.get((v, k - 1), 0)]
            for j, m in enumerate(stock[v]):
                u = neighbor(v, j)
                if k > m:
                    if (u, k - m) not in ell:
                        # At least two newer releases. Already delivered by s.
                        assert k - m <= g[u] - 2
                        continue
                    a = ell[u, k - m]
                    choices.append(None if a is None else a + lag_cost(j, m))
            if None in choices:
                ell[v, k] = None
                continue
            ell[v, k] = max(choices)
            t = c.base(k) + 3 * ell[v, k]
            if t <= e:
                assert out[v] == k - 1 and s < t
                out[v] = k
                tail[v] = (tail[v] + (t,))[-2:]
    if not ice and limit > n and max(out) == n:
        assert n == hi + 2
        start = tuple(ell[v, k] for k in (n, n - 1) for v in V)
        assert None not in start
        powers = [operator(stock)]
        work["operators"] += 1
        for _ in range((limit - n).bit_length() - 1):
            powers.append(square(powers[-1]))
            work["squares"] += 1
        for v in V:
            if out[v] < n:
                continue
            z = start
            k = n
            for i in reversed(range(len(powers))):
                if k + (1 << i) > limit:
                    continue
                y = matvec(powers[i], z)
                work["applications"] += 1
                if c.base(k + (1 << i)) + 3 * y[v] <= e:
                    k += 1 << i
                    z = y
            out[v] = k
            tail[v] = c.base(k - 1) + 3 * z[8 + v], c.base(k) + 3 * z[v]
    edge_bound(out)
    return tuple(out), tuple(tail)


def history(c, h, work=None):
    if work is None:
        work = Counter()
    assert type(h) is int and h >= 0
    g = (0,) * 8
    last = ((),) * 8
    bounds = sorted({1, h + 1} | {s[-1] for s in c.slots if s[-1] <= h})
    for start, end in zip(bounds, bounds[1:]):
        g, last = segment(c, start - 1, end - 1, g, last, work)
    return g, last


def observation(c, h):
    """Reconstruct the full positive field and all cumulative named readings."""
    g, last = history(c, h)
    pending = Counter()
    initial = Counter()
    for u, j, role, deadline in c.slots:
        initial[u, j] += 1
        if deadline > h:
            pending[u, j, role, deadline - h] += 1
    for u in V:
        for t in last[u]:
            for j in J:
                if t + j + 1 > h:
                    pending[u, j, j, t + j + 1 - h] += 1
    p = Counter()
    for (u, j, role, r), n in pending.items():
        assert j == role and r > 0 and n > 0
        p[u, j] += n
    q = tuple(tuple(2 + g[u] - g[v] - p[u, j]
                    for j in J for u in [neighbor(v, j)]) for v in V)
    assert min(map(min, q)) >= 0 and sum(map(sum, q)) + sum(p.values()) == 48
    b = [(c.phase + 1 + h) % 3] * 5832
    ledger = {}
    for u in V:
        b[728 + u] = (3 - c.alpha + h + g[u]) % 3
        if g[u]:
            ledger[f"groups:{u}:0"] = g[u]
        for j in J:
            if g[u]:
                ledger[f"commit:{u}:{j}:{j}"] = g[u]
            hand = initial[u, j] + g[u] - p[u, j]
            assert hand >= 0
            if hand:
                ledger[f"handoff:{u}:{j}:{j}"] = hand
    return (q, dict(pending), WALL, tuple(b)), ledger


def levels(c, work=None):
    g, _ = history(c, c.M - 1, work)
    a = [(c.M - c.base(min(g[i:i + 4]) + 1) + 2) // 3 for i in (0, 4)]
    return (max(a[0], a[1] - 1), max(a[1], a[0] - 1)), g


def entry(c):
    # The first comparison in each pair may have pending deadlines as large as 3.
    for h in range(max(0, c.M - 3), c.M + 13):
        if observation(c, h)[0] == observation(c, h + 18)[0]:
            return h
    raise AssertionError("sharp window not attained")
