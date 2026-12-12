"""Exact checkpoint records, low bit first. No pilot data or external tools."""
from collections import Counter
from itertools import product
from random import Random
import json

if not __debug__:
    raise RuntimeError("Run without -O.")

BLOCK = 64
W = 45


def need(ok):
    if not ok:
        raise ValueError("invalid record")


def lucas(n):
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a+b
    return a


def step(q, rho):
    f = [(x+r)//8 for x, r in zip(q, rho)]
    x = [v-f[i]+f[i-1] for i, v in enumerate(q)]
    r = [(v+rho[i]) % 8 for i, v in enumerate(q)]
    assert sum(x) == sum(q) and min(x) >= 0
    return x, r, f


def choices(x):
    n = len(x)
    M = max(x)
    L, P = 1, 7
    while P < M+4:
        L, P = L+1, P*7
    p = sum((-1)**k*7**(L-1-k)*(2*x[-k % n]-7) for k in range(L))
    Q = 2*P
    C = []
    for i in range(n):
        if i:
            p, rem = divmod(P*(2*x[i]-7)-p-(-1)**L*(2*x[(i-L) % n]-7), 7)
            assert rem == 0
        lo = max(0, -((3*Q-4*p)//(4*Q)))
        hi = (4*p+3*Q)//(4*Q)
        C.append(tuple(range(lo, hi+1)))
        assert len(C[-1]) <= 2
    return C


def edge(x, a, b, limit):
    r = x-7*b-a
    return 0 <= r <= 7 and (limit is None or 8*b+r <= limit)


def paths(x, C, anchor=None, limit=None):
    # None for anchor means an open block with no constraint at site zero.
    dp = [None]*len(x)
    dp[-1] = {a: int(anchor is None or edge(x[0], a, anchor, limit)) for a in C[-1]}
    for i in reversed(range(len(x)-1)):
        dp[i] = {a: sum(v for b, v in dp[i+1].items() if edge(x[i+1], a, b, limit))
                 for a in C[i]}
    return dp


def count_cyclic(x, C, limit=None):
    return sum(paths(x, C, a, limit)[0][a] for a in C[0])


def find(x, r, C, close):
    for a in C[0]:
        g = [a]
        for i in range(1, len(x)):
            b, rem = divmod(x[i]-r[i]-g[-1], 7)
            if rem or b not in C[i]:
                break
            g.append(b)
        else:
            if not close or x[0]-7*g[0]-g[-1] == r[0]:
                return g
    return None


def rank(x, C, g):
    dp = paths(x, C)
    out = 0
    for i, row in enumerate(dp):
        for b, v in row.items():
            if b < g[i] and (not i or edge(x[i], g[i-1], b, None)):
                out += v
    assert out < sum(dp[0].values()) < (1 << W)
    return out


def unrank(x, C, v):
    dp = paths(x, C)
    need(0 <= v < sum(dp[0].values()))
    g = []
    for i, row in enumerate(dp):
        for b, count in row.items():
            if i and not edge(x[i], g[-1], b, None):
                continue
            if v < count:
                g.append(b)
                break
            v -= count
        else:
            raise ValueError("rank is out of range")
    return g


class Writer:
    def __init__(self):
        self.data = bytearray()
        self.buf = self.width = 0

    def put(self, v, width):
        need(0 <= v < 1 << width)
        self.buf |= v << self.width
        self.width += width
        while self.width >= 8:
            self.data.append(self.buf & 255)
            self.buf >>= 8
            self.width -= 8

    def raw(self, r):
        for a in r:
            self.put(a, 3)

    def finish(self):
        if self.width:
            self.data.append(self.buf)
        return bytes(self.data)


class Reader:
    def __init__(self, data):
        self.data = data
        self.buf = self.width = self.pos = 0

    def take(self, width):
        while self.width < width:
            need(self.pos < len(self.data))
            self.buf |= self.data[self.pos] << self.width
            self.width += 8
            self.pos += 1
        v = self.buf & ((1 << width)-1)
        self.buf >>= width
        self.width -= width
        return v

    def raw(self, size):
        return [self.take(3) for _ in range(size)]

    def check(self):
        need(self.pos == len(self.data) and self.buf == 0)


def encode(x, r):
    n = len(x)
    need(n >= 2 and n == len(r) and min(x) >= 0 and min(r) >= 0 and max(r) <= 7)
    writer = Writer()
    if n % BLOCK == 0:
        C = choices(x)
        g = find(x, r, C, True)
        starts = range(0, n, BLOCK)
        if g is not None:
            writer.put(1, 2)
            for i in starts:
                block = slice(i, i+BLOCK)
                writer.put(rank(x[block], C[block], g[block]), W)
            return writer.finish(), len(starts)
        trials = []
        for i in starts:
            block = slice(i, i+BLOCK)
            gg = find(x[block], r[block], C[block], False)
            trials.append(None if gg is None else rank(x[block], C[block], gg))
        hits = sum(v is not None for v in trials)
        if len(starts)+48*hits+192*(len(starts)-hits) < 3*n:
            writer.put(2, 2)
            for i, v in zip(starts, trials):
                writer.put(int(v is not None), 1)
                if v is None:
                    writer.raw(r[i:i+BLOCK])
                else:
                    writer.put(r[i], 3)
                    writer.put(v, W)
            return writer.finish(), hits
    writer.put(0, 2)
    writer.raw(r)
    return writer.finish(), 0


def decode(x, data):
    n = len(x)
    reader = Reader(data)
    mode = reader.take(2)
    need(mode != 3 and n >= 2 and min(x) >= 0)
    if mode == 0:
        r = reader.raw(n)
    else:
        need(n % BLOCK == 0)
        C = choices(x)
        g, r = [], []
        for i in range(0, n, BLOCK):
            block = slice(i, i+BLOCK)
            if mode == 1:
                g.extend(unrank(x[block], C[block], reader.take(W)))
            elif reader.take(1):
                r.append(reader.take(3))
                b = unrank(x[block], C[block], reader.take(W))
                r.extend(x[i+k]-7*b[k]-b[k-1] for k in range(1, BLOCK))
            else:
                r.extend(reader.raw(BLOCK))
        if mode == 1:
            r = [v-7*g[i]-g[i-1] for i, v in enumerate(x)]
    reader.check()
    need(len(r) == n and min(r) >= 0 and max(r) <= 7)
    return r


def small():
    out = []
    for n in range(2, 6):
        counts = Counter()
        successors = set()
        for q in product(range(11), repeat=n):
            x, r, g = step(q, [0]*n)
            counts[tuple(x)] += 1
            if x == [7]*n:
                y, _, _ = step(x, r)
                assert tuple(y) == q
                successors.add(tuple(y))
        assert len(successors) == max(counts.values()) == lucas(n)
        for x, count in counts.items():
            C = choices(x)
            assert count == count_cyclic(x, C, 10)
            assert count <= count_cyclic(x, C) <= lucas(n)
        out.append(dict(n=n, input=11**n, fields=len(counts), max_fiber=max(counts.values())))
    return out


def predeclared(n):
    rng = Random(39039+n)
    yield "constant", [8]*n
    yield "alternating", [8, 6]*(n//2)
    yield "half", [8]*(n//2)+[8, 6]*(n//4)
    yield "slope", [32768+23*min(i, n-i)+17*i % 13 for i in range(n)]
    yield "jump", [131073 if n//4 <= i < n//2 else 3 for i in range(n)]
    yield "random", [rng.randrange(1, 256) for _ in range(n)]


def checkpoints():
    times = (0, 1, 2, 3, 7, 23, 64)
    summary = Counter()
    records = []
    for n in (64, 128, 192, 512, 8192):
        for name, q in predeclared(n):
            r = [0]*n
            values = []
            for t in range(65):
                if t in times:
                    record, hits = encode(q, r)
                    mode = record[0] & 3
                    rr = decode(q, record)
                    assert r == rr
                    size = (2 + (3*n if mode == 0 else
                                 45*(n//64) if mode == 1 else n//64+48*hits+192*(n//64-hits)))
                    assert len(record) == (size+7)//8
                    if t == 1:
                        assert mode == 1
                    if name == "alternating" and t == 2:
                        assert mode == 0
                    if name == "half" and n >= 128 and t == 2:
                        assert mode == 2
                    x1, x2, r1, r2 = q, q[:], r, rr
                    for _ in range(3):
                        x1, r1, f1 = step(x1, r1)
                        x2, r2, f2 = step(x2, r2)
                        assert (x1, r1, f1) == (x2, r2, f2)
                    values.append([mode, hits, len(record)])
                    summary.update([("raw", "global", "mixed")[mode]])
                if t < 64:
                    q, r, _ = step(q, r)
            records.append([n, name, values])
    return dict(times=times, mode_counts=summary, fields=["mode", "stored_rank_blocks", "bytes"],
                rows=records)


def negatives():
    x = [7]*BLOCK
    data, _ = encode(x, [7]*BLOCK)
    assert data[0] & 3 == 1
    wrong = [data[:-1], data+b"\0", bytes((3,)), (1+(((1 << 45)-1) << 2)).to_bytes(6, "little"),
             data[:-1]+bytes((data[-1] | 128,))]
    for msg in wrong:
        try:
            decode(x, msg)
        except ValueError:
            continue
        raise AssertionError("expected an invalid record")
    for n in (2, 7, 63, 64, 65, 128, 129):
        q = [2**31-100-i % 31 for i in range(n)]
        r = [0]*n
        for _ in range(4):
            q, r, g = step(q, r)
            assert max(q)+7 < 2**31
            assert decode(q, encode(q, r)[0]) == r
    return dict(invalid_rejected=len(wrong), wide_or_tail=28)


def main():
    assert 2*(lucas(63)+1) < (1 << W)
    sizes = []
    for n in (64, 512, 8192):
        sizes.append(dict(n=n, first_min_bits=(lucas(n)-1).bit_length(),
                          full_3bit_bytes=3*n//8, full_8bit_bytes=n,
                          first_record_bytes=(2+45*(n//BLOCK)+7)//8))
    print(json.dumps(dict(small=small(), checkpoints=checkpoints(), sizes=sizes,
                          negative=negatives()), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
