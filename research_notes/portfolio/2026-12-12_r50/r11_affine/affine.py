"""Analytical observer for the six fixed R11 preparations. No physical kernel."""
from collections import Counter, namedtuple


V = tuple(range(8))
PORTS = (0, 1, 2)
ZERO = (0,) * 8
WALL = ((0,) * 9,) * 8
DETECT = 1371


def need(ok):
    if not ok:
        raise ValueError("R11 input or invariant")


def labels(phase):
    need(type(phase) is int and 0 <= phase < 6)
    tags = ((0, 1), (1, 2), (2, 1), (2, 3)) if phase % 2 else ((1, 1), (2, 2))
    return tuple((v, j, r) for v in V for j, r in tags)


def other(u, j):
    return u ^ (4 >> j)


class Case(namedtuple("Prepared", "phase dates")):
    __slots__ = ()

    def __new__(cls, phase, dates):
        ids = labels(phase)
        dates = tuple(dates)
        need(len(ids) == len(dates))
        need(all(type(t) is int and t >= row[2] for row, t in zip(ids, dates)))
        return super().__new__(cls, phase, dates)

    @property
    def slots(self):
        return tuple((v, j, j, t) for (v, j, _), t in zip(labels(self.phase), self.dates))

    @property
    def alpha(self):
        return 1 + self.phase % 2

    @property
    def M(self):
        return max(self.dates)

    def base(self, k):
        return self.alpha + 2 * (k - 1)


def initial(c):
    return ((-c.alpha) % 3, ZERO, ZERO, ZERO, ZERO)


def receipts(c, first):
    m = [[2, 2, 2] for _ in V]
    for u, j, _, date in c.slots:
        if date > first:
            m[other(u, j)][j] -= 1
    return tuple(tuple(r) for r in m)


def tick(state, m):
    """One analytical step of the projected count recurrence at fixed receipts."""
    phi, now, one, two, _ = state
    after = tuple(x + int((phi + 1 - 2 * x) % 3 == 0
                          and x < now[v ^ 4] + a
                          and x < one[v ^ 2] + b
                          and x < two[v ^ 1] + d)
                  for v, (x, (a, b, d)) in enumerate(zip(now, m)))
    gain = min(after)
    rows = (after, now, one, two)
    if gain:
        rows = tuple(tuple(x - gain for x in row) for row in rows)
    return ((phi + 1 - 2 * gain) % 3,) + rows, gain


class Block:
    """Scan only up to the first exact repeated normalized state or a short horizon."""

    def __init__(self, start, m, length=DETECT):
        need(type(length) is int and length >= 0)
        seen = {start: 0}
        self.records = [(start, 0)]
        self.cycle = None
        state, total = start, 0
        for i in range(1, min(length, DETECT) + 1):
            state, gain = tick(state, m)
            total += gain
            self.records.append((state, total))
            if state in seen:
                j = seen[state]
                self.cycle = (j, i - j, total - self.records[j][1])
                return
            seen[state] = i
        need(length < DETECT)

    @property
    def steps(self):
        return len(self.records) - 1

    def at(self, length):
        need(type(length) is int and length >= 0)
        if length <= self.steps:
            return self.records[length]
        need(self.cycle is not None)
        j, period, step = self.cycle
        q, r = divmod(length - j, period)
        state, height = self.records[j + r]
        return state, height + step * q


def sample(c, h, work=None):
    """Normalized state and common offset at a single query time."""
    need(type(h) is int and h >= 0)
    state, total = initial(c), 0
    cuts = sorted({1, h + 1} | {d for d in c.dates if d <= h})
    for a, b in zip(cuts, cuts[1:]):
        block = Block(state, receipts(c, a), b - a)
        state, gain = block.at(b - a)
        total += gain
        if work is not None:
            work["blocks"] += 1
            work["bounded_steps"] += block.steps
            work["skipped_steps"] += b - a - block.steps
    return state, total


def fields(c, h, state):
    """Lossless material rows and the one repeated background contact."""
    phi, now = state[:2]
    pending = Counter()
    for u, j, role, date in c.slots:
        if date > h:
            pending[u, j, role, date - h] += 1
    for age in PORTS:
        for u in V:
            if state[1 + age][u] != state[2 + age][u]:
                for j in range(age, 3):
                    pending[u, j, j, j + 1 - age] += 1
    outstanding = Counter()
    for (u, j, _, _), amount in pending.items():
        outstanding[u, j] += amount
    q = tuple(tuple(2 + now[other(v, j)] - now[v] - outstanding[other(v, j), j]
                    for j in PORTS) for v in V)
    need(min(map(min, q)) >= 0 and sum(map(sum, q)) + sum(pending.values()) == 48)
    contacts = tuple((phi + x) % 3 for x in now)
    return q, dict(pending), contacts, (c.phase + 1 + h) % 3


def recover(c, h, state, total):
    q, pending, contacts, bg = fields(c, h, state)
    need((h - c.alpha - 2 * total) % 3 == state[0])
    b = [bg] * 5832
    b[728:736] = contacts
    balance = Counter((u, j) for u, j, _, _ in c.slots)
    for (u, j, _, _), count in pending.items():
        balance[u, j] -= count
    ledger = {}
    for u, x in enumerate(state[1]):
        amount = x + total
        ledger[f"groups:{u}:0"] = amount
        for j in PORTS:
            ledger[f"commit:{u}:{j}:{j}"] = amount
            ledger[f"handoff:{u}:{j}:{j}"] = amount + balance[u, j]
    need(len(ledger) == 56 and min(ledger.values()) >= 0)
    return (q, pending, WALL, tuple(b)), {k: v for k, v in ledger.items() if v}


def observation(c, h):
    """All material and background fields and all named cumulative observations."""
    return recover(c, h, *sample(c, h))


def terminal(c):
    """First full entry, two eventual lag levels, and counts just before the last date."""
    first = max(0, c.M - 3)
    state, total = sample(c, first)
    window = []
    for h in range(first, c.M + 31):
        if h > first:
            state, gain = tick(state, receipts(c, h))
            total += gain
        if h == c.M - 1:
            g = tuple(total + y for y in state[1])
        window.append(fields(c, h, state))
    entry = next(first + i for i in range(len(window) - 18) if window[i] == window[i + 18])
    a, b = ((c.M - c.base(1 + min(g[i:i + 4])) + 2) // 3 for i in (0, 4))
    return entry, (max(a, b - 1), max(b, a - 1)), g


def reduce_dates(c):
    """Remove complete projected cycles from inter-date gaps, keeping a three-tick margin."""
    cuts = sorted({1} | set(c.dates))
    renamed = {1: 1}
    state = initial(c)
    dropped = gain = 0
    proof = []
    for a, b in zip(cuts, cuts[1:]):
        d = b - a
        block = Block(state, receipts(c, a), d)
        keep = d
        if block.cycle is not None:
            tau, period, step = block.cycle
            if d >= tau + 3:
                times, tail = divmod(d - tau - 3, period)
                keep = tau + 3 + tail
                dropped += times * period
                gain += times * step
        state, dh = block.at(d)
        small, dh_small = block.at(keep)
        need(small == state and keep <= DETECT + 2)
        proof.append((d, keep, block.cycle, dh - dh_small))
        renamed[b] = b - dropped
    need(sum(x[-1] for x in proof) == gain and (dropped - 2 * gain) % 3 == 0)
    reduced = Case(c.phase, (renamed[d] for d in c.dates))
    need(reduced.M <= 1 + 32 * (DETECT + 2))
    return reduced, dropped, gain, proof
