#!/usr/bin/env python3
"""Supplementary integer checks; no numerical Hecke zero search."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from json import dumps, loads
from math import comb, gcd, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCES = [
    'research_tasks/RS-OAI7-003-A-20261007-6F2A81.md',
    'research_task_records/RS-OAI7-003-A-20261007-6F2A81/TP2-0CB17104C1E8768229DA.json',
    'research_notes/portable_direct/2026-12-02_r1_oai003_euler_necklace_9449fdde.md',
    'research_notes/portable_direct/2026-12-02_r4_oai003_principal_divisor_ee0ab8c6.md',
    'research_notes/portfolio/2026-12-05_r48/mellin/README.md',
    'research_notes/portfolio/2026-12-05_r48/mellin/signal.md',
]


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def necklaces(limit):
    m, D = {}, {(0, 0): 1}
    for n in range(1, limit+1):
        for a in range(n+1):
            b = n-a
            p = comb(n, a)
            for r in range(2, gcd(a, b)+1):
                if a % r == 0 and b % r == 0:
                    p -= (n//r)*m[a//r, b//r]
            assert p % n == 0 and p >= 0
            c = m[a, b] = p//n
            if a == 0:
                assert c == int(b == 1)
            if a == 1:
                assert c == 1
            if a == 2:
                assert c == (b+1)//2
            if not c:
                continue
            E = defaultdict(int)
            for (u, v), val in D.items():
                for j in range(1+min(c, (limit-u-v)//n)):
                    E[u+j*a, v+j*b] += val * comb(c, j) * (-1)**j
            D = {k: v for k, v in E.items() if v}
    assert D == {(0, 0): 1, (1, 0): -1, (0, 1): -1}
    return {"total_degree": limit, "channels": sum(v > 0 for v in m.values())}


def local():
    count = 0
    for h in (F(1, 7), F(1, 25), F(-5, 9), F(2, 3)):
        for d in map(F, range(-7, 8)):
            for r in map(F, range(-7, 8)):
                if d == 1 or r == 1:
                    continue
                pstar = (((1-h)*r-(1-h)*d*h)/(1-h)-d+h*r)/(1-r)
                p = 1/(1-h)+h/(1-h)+pstar
                x = 1-(1-h)*d-h*r
                assert pstar == (1+h)*(r-d)/(1-r)
                assert p*(1-h)**2/(1-d) == (1-h*h)*x/((1-d)*(1-r))
                count += 1
    assert 6**6 > 5**5
    return {"specializations": count}


def tropical():
    def possible(a, b):
        out = []
        for x in {F(-a), F(-b, 6), F(a-b, 5)}:
            terms = [0, a+x, b+6*x]
            if terms.count(min(terms)) >= 2:
                out.append(x)
        return set(out)
    left, right, inert = possible(-1, -1), possible(-1, 5), possible(-2, 4)
    assert left == {0, 1} and right == {1, F(-6, 5)}
    assert {4+6*v for v in inert} == {16, F(-16, 5)}
    diff = {v-w for v in left for w in right}
    assert diff & {-d for d in diff} == {0}
    return {"split": sorted(map(str, left)), "conjugate": sorted(map(str, right)),
            "inert": sorted(map(str, inert))}


def lattice(limit):
    sieve = bytearray(b"\x01")*(limit+1)
    sieve[:2] = b"\0\0"
    for j in range(2, isqrt(limit)+1):
        if sieve[j]:
            sieve[j*j::j] = b"\0"*(1+(limit-j*j)//j)
    seen = {}
    for n in range(1, isqrt(limit)+1):
        for b in range(1, n):
            p = n*n+n*b+b*b
            if p > limit:
                break
            if sieve[p]:
                assert p not in seen and p % 3 == 1
                seen[p] = (n, b)
    assert set(seen) == {p for p in range(7, limit+1, 3) if sieve[p]}
    counts = [sum(b == j for n, b in seen.values()) for j in range(1, 9)]
    return {"norm_limit": limit, "split_primes": len(seen), "rows_1_to_8": counts}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    for stem in ("rightmost", "real"):
        assert digest(ROOT/(stem+".py")) == loads((ROOT/(stem+".json")).read_text())["script_sha256"]
    result = {"script_sha256": digest(Path(__file__)),
              "source_sha256": {p: digest(ROOT.parents[3]/p) for p in SOURCES},
              "necklaces": necklaces(40), "local": local(),
              "valuations": tropical(), "lattice": lattice(10**6)}
    print(dumps(result, ensure_ascii=False, indent=2))
