"""Exact terminal tests in signed X6, with the n=3 restriction embedded in X6.

A displacement is stored in signed coordinates. Realize it, for example, by
visiting axes in increasing order, one primitive step at a time. All probes
restart at the input. Neither intermediate exits nor path weights are read.
"""
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations


def ceildiv(x, y):
    return -(-x // y)


def length(d):
    return sum(map(abs, d))


def validate(n, H, T, M):
    if (any(type(z) is not int for z in (n, H, T, M)) or n not in (3, 6)
            or H < 0 or T < 0 or M < 1):
        raise ValueError("n=3 or 6, H,T>=0 and M>=1 required")


def vectors(n, T):
    if not n:
        yield ()
    else:
        for a in range(-T, T+1):
            for rest in vectors(n-1, T-abs(a)):
                yield (a,) + rest


def response(pattern, j):
    i, c, k = pattern
    return 0 if j < i or j >= k else (1 if j < c else 2)


def letters(d):
    for i, a in enumerate(d):
        for _ in range(abs(a)):
            yield (i, 1 if a > 0 else -1)


def pair_masks(words):
    """For small tests. One row per probe, one bit per unordered pair."""
    for word in words:
        yield sum(1 << t for t, (x, y) in enumerate(combinations(word, 2)) if x != y)


def cover(masks, costs=None):
    """Minimum cost to cover the union, returning cost and original row indices."""
    rows = {}
    if costs is None:
        costs = [1] * len(masks)
    for i, (mask, cost) in enumerate(zip(masks, costs, strict=True)):
        if mask and (mask not in rows or cost < rows[mask][0]):
            rows[mask] = (cost, i)
    kept = {}
    full = 0
    for mask in sorted(rows, key=lambda a: (rows[a][0], -a.bit_count())):
        if all(mask & ~big for big in kept):
            kept[mask] = rows[mask]
            full |= mask
    choices = {}
    bits = full
    while bits:
        bit = bits & -bits
        choices[bit] = [mask for mask in kept if mask & bit]
        bits -= bit

    @lru_cache(None)
    def go(need):
        if not need:
            return 0, ()
        options = kept
        w = need
        while w:
            bit = w & -w
            if len(choices[bit]) <= len(options):
                options = choices[bit]
            if len(options) == 1:
                break
            w -= bit
        best = None
        for mask in options:
            cost, i = kept[mask]
            total, path = go(need & ~mask)
            item = (cost + total, (i,) + path)
            if best is None or item < best:
                best = item
        return best

    answer = go(full)
    go.cache_clear()
    return answer


def adaptive(words, size, costs=None):
    """Minimum worst-path cost, returning an optimal decision tree (row indices)."""
    if costs is None:
        costs = [1] * len(words)
    parts = {}
    for j, (word, cost) in enumerate(zip(words, costs, strict=True)):
        if len(word) != size:
            raise ValueError("wrong word size")
        masks = tuple(sorted(sum(1 << i for i, z in enumerate(word) if z == a)
                             for a in set(word)))
        if len(masks) > 1 and (masks not in parts or cost < parts[masks][0]):
            parts[masks] = (cost, j)

    @lru_cache(None)
    def go(need):
        if need.bit_count() <= 1:
            return 0, None
        best = None
        for blocks, (cost, j) in parts.items():
            if any(need & b == need for b in blocks):
                continue
            branches = {}
            worst = 0
            for b in blocks:
                u = need & b
                if u:
                    price, tree = go(u)
                    branches[words[j][(u & -u).bit_length()-1]] = tree
                    worst = max(worst, price)
            if best is None or cost + worst < best[0]:
                best = (cost + worst, (j, branches))
        if best is None:
            raise ValueError("columns not separated")
        return best

    answer = go((1 << size)-1)
    go.cache_clear()
    return answer


@dataclass(frozen=True)
class Fibre:
    """Sorted-by-depth states after normalizing signs, original axis order."""
    H: int
    M: int
    x: tuple
    N: int
    kappa: int

    @staticmethod
    def from_point(H, M, point):
        n = len(point)
        validate(n, H, 0, M)
        if any(type(a) is not int or abs(a) > H for a in point):
            raise ValueError("point outside the raw box")
        k = int(sum(point) > 0)
        z = tuple(-a if k else a for a in point)
        drop = M * ((H + min(z)) // M)
        x = tuple(a-drop for a in z)
        N = 1 + min((H-max(x)) // M, (-k-sum(x)) // (n*M))
        return Fibre(H, M, x, N, k)

    def raw(self, j):
        scale = 1 - 2*self.kappa
        return tuple(scale*(a+j*self.M) for a in self.x)

    def lo(self, i):
        return self.H + min(self.x) + (i-1)*self.M + 1 if i else 0

    def hi(self, k):
        return self.H - max(self.x) - k*self.M + 1 if k < self.N else 0

    def sign(self, c):
        return 1 - self.kappa - sum(self.x) - len(self.x)*c*self.M

    def cuts(self, T):
        """Representatives, one per all-test class. No loop of length H."""
        validate(len(self.x), self.H, T, self.M)
        m = self.N - 1
        L = min(m, max(0, (T-self.lo(1))//self.M + 1))
        if not m:
            return (0,)
        U = max(0, (T-self.hi(m))//self.M + 1)
        V = max(0, (T-self.sign(m))//(len(self.x)*self.M) + 1)
        return tuple(range(L+1)) + tuple(range(max(L+1, self.N-max(U, V)), self.N))

    def optimal(self, pattern):
        """Shortest displacement with nonempty live interval and exact signs."""
        i, c, k = pattern
        if not (0 <= i <= c <= k <= self.N and i < k):
            raise ValueError("bad pattern")
        H, M, n = self.H, self.M, len(self.x)
        lo, hi = self.lo(i), self.hi(k)
        a, b = -H-i*M, H-(k-1)*M
        # The two pinned axes must be distinct even on the diagonal.
        left = self.x.index(min(self.x))
        right = n-1-self.x[::-1].index(max(self.x))
        assert left != right
        y = list(self.x)
        y[left] -= lo
        y[right] += hi
        low_sum = n*a if k == self.N else (n-1)*a + y[right]
        high_sum = n*b if i == 0 else (n-1)*b + y[left]
        if c < k:
            low_sum = max(low_sum, 1-self.kappa-n*c*M)
        if c > i:
            high_sum = min(high_sum, -self.kappa-n*(c-1)*M)
        if low_sum > high_sum:
            return None
        shift = min(high_sum, max(low_sum, sum(y))) - sum(y)
        positive = shift > 0
        todo = abs(shift)
        for h in range(n):
            if not todo:
                break
            if positive and (not i or h != left):
                delta = min(todo, b-y[h])
                y[h] += delta
            elif not positive and (k == self.N or h != right):
                delta = min(todo, y[h]-a)
                y[h] -= delta
            else:
                continue
            todo -= delta
        d = tuple((1-2*self.kappa)*(z-u) for z, u in zip(y, self.x))
        assert todo == 0 and length(d) == lo + hi + abs(shift)
        return d

    def catalogue(self, T):
        cuts = self.cuts(T)
        ends = cuts + (self.N,)
        for p, i in enumerate(cuts):
            for q in range(p+1, len(ends)):
                k = ends[q]
                for c in ends[p:q+1]:
                    pattern = i, c, k
                    values = tuple(response(pattern, j) for j in cuts)
                    if len(set(values)) <= 1:
                        continue
                    d = self.optimal(pattern)
                    if d is not None and length(d) <= T:
                        yield pattern, d, values

    def exact(self, T):
        reps = self.cuts(T)
        bank = list(self.catalogue(T))
        words = [item[2] for item in bank]
        lengths = [length(item[1]) for item in bank]
        masks = list(pair_masks(words))
        return bank, (cover(masks), cover(masks, lengths),
                      adaptive(words, len(reps)), adaptive(words, len(reps), lengths))

    def binary_design(self, T):
        """Closed small-horizon formula. Requires absence of ternary tests."""
        cuts = self.cuts(T)[1:]
        m = len(cuts)
        if not m:
            return []
        L = sum(self.lo(i) <= T for i in cuts)
        U = sum(self.hi(i) <= T for i in cuts)
        gap = ceildiv(2*self.H - (max(self.x)-min(self.x)) + 2 - self.M - T, self.M)
        p = max(0, min(L, U, (m-1)//2, self.N-1-gap))
        left = self.x.index(min(self.x))
        right = len(self.x)-1-self.x[::-1].index(max(self.x))
        scale = 1-2*self.kappa

        def step(l, u):
            d = [0] * len(self.x)
            d[left], d[right] = -scale*l, scale*u
            assert length(d) <= T
            return tuple(d)

        probes = [step(self.lo(cuts[i]), self.hi(cuts[m-p+i])) for i in range(p)]
        for i in cuts[p:m-p]:
            if self.lo(i) <= T:
                probes.append(step(self.lo(i), 0))
            else:
                probes.append(step(0, min(self.hi(i), self.sign(i))))
        return probes

    def partition(self, a, b):
        """A test implementing the prescribed two/three consecutive parts."""
        assert 0 < a < b <= self.N
        patterns = [(0, a, b)]
        if b < self.N:
            patterns.append((a, b, self.N))
        options = [(length(d), d) for p in patterns if (d := self.optimal(p)) is not None]
        price, d = min(options)
        assert price <= len(self.x)*(self.H-self.M) + 1
        return d

    def long_design(self):
        if self.N == 1:
            return []
        K = ceildiv(self.N, 3)
        result = [self.partition(K, min(2*K, self.N))]
        for i in range(1, K):
            d = self.optimal((i, i+K, min(i+2*K, self.N)))
            assert d is not None and length(d) <= len(self.x)*(self.H-self.M) + 1
            result.append(d)
        return result

    def long_adaptive(self, lo=0, hi=None):
        """Balanced ternary search, children listed in increasing depth order."""
        if hi is None:
            hi = self.N
        if hi-lo <= 1:
            return lo
        k = ceildiv(hi-lo, 3)
        a, b = lo+k, min(lo+2*k, hi)
        d = self.partition(a, b)
        parts = [(lo, a), (a, b)]
        if b < hi:
            parts.append((b, hi))
        return (d, tuple(self.long_adaptive(i, j) for i, j in parts))
