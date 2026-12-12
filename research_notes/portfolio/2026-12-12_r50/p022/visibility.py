"""Exact finite arithmetic for the P022 row certificate.

No native state or external data is used. All divisibility decisions are over
integers. A residue equal to zero at the current precision triggers a rerun
at higher precision, never a guessed depth.
"""

from dataclasses import dataclass
from functools import cache


@cache
def factors(n):
    """Prime factors with repetitions."""
    if n < 1:
        raise ValueError("positive integer required")
    q = 2
    out = []
    while q * q <= n:
        while n % q == 0:
            n //= q
            out.append(q)
        q = 3 if q == 2 else q + 2
    if n != 1:
        out.append(n)
    return tuple(out)


def prime(n):
    return n >= 2 and factors(n) == (n,)


def target(p):
    return p > 5 and p % 24 in (5, 23) and prime(p)


def vp(n, p):
    if not n:
        raise ValueError("need a nonzero integer")
    z = 0
    while n % p == 0:
        z += 1
        n //= p
    return z


def franel_depths(p, stop, query=(), precision=2):
    """d_0..d_stop, residues of queried F_i at final precision, precision."""
    if not prime(p) or not 1 <= stop < p or precision < 1:
        raise ValueError("single prime digit and positive precision required")
    query = frozenset(query)
    if any(i < 0 or i > stop for i in query):
        raise ValueError("out-of-range query")
    # G_i = (i!)^2 F_i, so no division until a requested F_i is read.
    while True:
        mod = p**precision
        a, b, fac = 1, 2 % mod, 1
        if b == 0:
            precision *= 2
            continue
        values = {i: 1 if i == 0 else b for i in (0, 1) if i in query}
        depths = [0, vp(b, p)]
        for j in range(1, stop):
            jj = j * j
            a, b = b, ((7 * jj + 7 * j + 2) * b + 8 * jj * jj * a) % mod
            if b == 0:
                break
            depths.append(vp(b, p) if b % p == 0 else 0)
            if query:
                fac = (fac * (j + 1)) % mod
                if j + 1 in query:
                    values[j + 1] = b * pow(fac * fac, -1, mod) % mod
        else:
            return depths, values, precision
        precision *= 2


class Row:
    """Frozen triangular elimination in valuation coordinates."""

    def __init__(self, depths):
        self.d = depths
        self.memo = {1: 0, 2: 0}

    def s(self, v):
        if v not in self.memo:
            if prime(v):
                j = (v + 1) // 2
                self.memo[v] = self.s(j) + self.d[j] - self.d[j - 1]
            else:
                self.memo[v] = sum(self.s(q) for q in factors(v))
        return self.memo[v]

    def delta(self, i):
        if not 2 <= i < len(self.d):
            raise ValueError("segment out of range")
        return self.d[i] - self.d[i - 1] + self.s(i) - self.s(2 * i - 1)


@dataclass(frozen=True)
class Plan:
    branch: str
    sites: tuple
    source: int
    denominator: int


def plan(p, r):
    """Candidate sites depend on p and the first zero index r alone."""
    if not prime(p) or p <= 5 or not 4 <= r < p:
        raise ValueError("need prime p>5 and an actual first zero r>=4")
    if p < 6 * r - 1:
        if not target(p):
            raise ValueError("low-ratio theorem only in the forced sector")
        m = (p - 1) // 2
        if prime(m):
            return Plan("midpoint-prime", (m, (m - 1) // 2), m, 2)
        return Plan("midpoint-composite", (m,), m, 1)
    if not prime(2 * r - 1):
        return Plan("left-composite", (r,), r, 1)
    if not prime(2 * r + 1):
        return Plan("right-composite", (r + 1,), r, 1)
    assert r % 3 == 0
    if r == 6:
        assert p == 73
        return Plan("outside-sector-73", (11,), r, 1)
    if r % 2:
        if r % 5 == 0:
            return Plan("odd-0", (2 * r - 2, 2 * r - 1), r, 2)
        if r % 5 == 1:
            return Plan("odd-1", (3 * r - 1, 3 * r), r, 2)
        assert r % 5 == 4
        return Plan("odd-4", ((3 * r + 1) // 2, 3 * r + 1, 3 * r + 2), r, 3)
    x = 5 * r
    b = x // 3 + 1
    sites = (x - 2, x + 2, x + 3, b + 1, x + 5)
    if r % 4:
        return Plan("even-2", sites, r, 3)
    u = x // 4
    return Plan("even-0", sites + (2 * u - 2, 2 * u - 1, u), r, 5)


def certificate(p, depths):
    """Read the stated small set and return its exact witnesses."""
    r = next(i for i, d in enumerate(depths) if d)
    spec = plan(p, r)
    assert len(spec.sites) <= 8
    if p >= 6 * r - 1:
        assert max(spec.sites) <= 5 * r + 5
    else:
        assert max(spec.sites) <= (p - 1) // 2
    assert max(spec.sites) < p
    row = Row(depths)
    observed = []
    for i in sorted(spec.sites):
        if not prime(2 * i - 1):
            observed.append([i, row.delta(i)])
    if not observed:
        raise AssertionError("empty certificate")
    strength = max(abs(v) for _, v in observed)
    assert strength * spec.denominator >= depths[spec.source] > 0
    if p < 6 * r - 1:
        assert max(v for _, v in observed) * spec.denominator >= depths[spec.source]
    return dict(p=p, r=r, branch=spec.branch, source=spec.source,
                depth=depths[spec.source], denominator=spec.denominator,
                defects=observed, strength=strength)


def paired_jet(p):
    """Original harmonic pair and S mod p^2, via the a_j ratio."""
    if not target(p):
        raise ValueError("forced sector p>5 required")
    m, mod = (p - 1) // 2, p * p
    term = total = 1
    harmonic = odd = U = T = 0
    for j in range(1, m + 1):
        t = 2 * j - 1
        z = pow(2 * j, -1, mod)
        term = -term * pow(t * z % mod, 3, mod) % mod
        total = (total + term) % mod
        harmonic = (harmonic + 2 * z) % p
        odd = (odd + pow(t, -1, p)) % p
        U = (U + term * harmonic) % p
        T = (T + term * odd) % p
    assert total % p == 0
    return dict(S_mod_p2=total, C=total // p, T=T, U=U)
