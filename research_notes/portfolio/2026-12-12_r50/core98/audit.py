"""Alternate arithmetic route for the census, by the same informed author."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json
from math import gcd, isqrt
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("run without -O")

HERE = Path(__file__).resolve().parent


@lru_cache(maxsize=32768)
def support(n):
    primes = set()
    for d in range(2, isqrt(n)+1):
        if d*d > n:
            break
        if n % d == 0:
            primes.add(d)
            while n % d == 0:
                n //= d
    if n != 1:
        primes.add(n)
    return frozenset(primes)


def split(n,p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return n, v % 2


def jacobi(u,n):
    # Additive sign. Do not use the Euler test in census.py.
    assert n % 2 and n > 0
    out = 0
    u %= n
    while u:
        u, power = split(u, 2)
        out ^= power & (n % 8 in (3,5))
        out ^= (u % 4 == n % 4 == 3)
        u, n = n % u, u
    assert n == 1
    return out


def symbol(a,b,p):
    x, j = split(a,p)
    y, k = split(b,p)
    if p != 2:
        return (k & jacobi(x,p)) ^ (j & jacobi(y,p)) ^ (k & j & (p % 4 == 3))
    return int((x % 4 == y % 4 == 3) ^ (j and y % 8 in (3,5)) ^ (k and x % 8 in (3,5)))


@lru_cache(maxsize=32768)
def root(b,p):
    # Tonelli-Shanks for odd primes at which b is a square.
    assert p > 2 and jacobi(b,p) == 0
    t, m = p-1, 0
    while not t & 1:
        t //= 2
        m += 1
    z = 2
    while not jacobi(z,p):
        z += 1
    c, x, y = pow(z,t,p), pow(b,(t+1)//2,p), pow(b,t,p)
    while y != 1:
        j = next(i for i in range(1,m) if pow(y,1<<i,p) == 1)
        r = pow(c,1<<(m-j-1),p)
        m, x, y, c = j, x*r % p, y*r*r % p, r*r % p
    assert x*x % p == b % p
    return x


def rank(vectors):
    # Sweep low to high, using the least set bit as pivot.
    A = [v for v in vectors if v]
    r = 0
    while A:
        t = min(v & (-v) for v in A)
        pivot = next(v for v in A if t & v)
        A = [v ^ pivot if t & v else v for v in A if v != pivot]
        r += 1
    return r


def encode(x, S):
    mask = int(x < 0)
    x = abs(x)
    for i,p in enumerate(S[1:], 1):
        x, bit = split(x,p)
        mask |= bit << i
    assert x == 1
    return mask


def mask(chars):
    return sum((1 << i) for i,v in enumerate(chars) if v)


def direct_rows(P,Q,S):
    # Two full signed S-unit variables lambda and mu.
    n = len(S)
    both = lambda b: b | (b << n)
    rows = [both(1),both(2)]
    mod4 = mask(x % 4 == 3 for x in S)
    mod8 = mask(x % 8 in (3,5) for x in S)
    rows += [both(mod4)]
    if (P*P-Q*Q) % 32:
        rows += [2]  # lambda odd at valuation four
    else:
        rows += [both(mod8)]
    for i,p in enumerate(S[2:],2):
        val = 1 << i
        if P*Q % p == 0 and p % 4 == 3:
            rows += [val, val << n]
            continue
        unit = mask(x != p and jacobi(x,p) for x in S)
        for b in (val,unit):
            rows += [b << n if P % p == 0 else b if Q % p == 0 else both(b)]
    return rows


def local_pairs(b,P,Q,S):
    # One representative per local coset. Include 5 at dyadic valuation four.
    for p in S[1:]:
        if p == 2:
            f = b if (P+Q) % 4 == 0 else 1
            if (P*P-Q*Q) % 32:
                f *= 5
            yield p, f, 1
        elif P*Q % p:
            yield p, b if (P+Q) % p == 0 else 1, 1
        elif p % 4 == 1:
            w = root(b % p,p)
            yield p,w,w
        elif jacobi(b,p):
            yield p,p**split(P,p)[1],p**split(Q,p)[1]
        else:
            yield p,1,1


def recheck_exception(sample):
    # Reflect two conic points and replace the third by a different affine one.
    d, N, P, Q, D = 5617, 275233, 39319, 8633, 1471455072
    y, z, t = 12577266, -944672598, 1621
    assert d*y*y-z*z+D*t*t == 0
    assert (N+4)**2-(N-4)**2 == N*16
    assert d*Q*Q-(-24*Q)**2 == (71*Q)**2
    data = []
    for rec in sample["residual"]:
        p = rec["p"]
        if p in (7,41,137):
            X,Y,T = N+16,16-N,8
        else:
            X,Y,T = 1,-1,0
        assert d*(X*X-Y*Y) == P*P*T*T
        W = d*X*X-Q*Q*T*T
        assert W % p and (W-rec["Z"]**2) % (p**6*(1+(p==2))) == 0
        for Z in [-rec["Z"],rec["Z"]]:
            forms = [d*y*Y-z*Z+D*t*T,d*X+24*Z-71*Q*T,(N+4)*X-(N-4)*Y-4*N*T]
            if all(x % (p**(4 if p == 2 else 6)) for x in forms):
                signs = [symbol(x,a,p) for x,a in zip(forms,(137*89*97,27537,1735233))]
                data.append([p,Z,signs])
                break
        else:
            raise ValueError("precision", p)
    assert [p for p,_,_ in data] == [2,3,7,37,41,67,89,97,137,229]
    assert sum(sum(s) for p,z,s in data) % 2 == 1
    return data


def check(d):
    r,s = d["core"]
    assert (r,s) not in ((9,8),(11,8))
    A,B = r*r-s*s,2*r*s
    P,Q = d["PQ"]
    assert P == A+B and Q == abs(A-B)
    S = [-1] + sorted(support(A) | support(B) | support(P) | support(Q))
    assert S[1] == 2
    z, n, v, q = len(S),d["n"],d["v"],d["q"]
    constraints = direct_rows(P,Q,S)
    assert n == 2*z-rank(constraints)
    assert v == 2*z-rank(constraints + [((1 << z)+1) << i for i in range(z)])
    assert q == n-v
    C = d["classes"]
    cols = [encode(x,S) + (encode(y,S) << z) for x,y in C]
    assert len(cols) == rank(cols) == n
    assert all(not ((a & b).bit_count() % 2) for a in constraints for b in cols)
    assert all(x == y for x,y in C[:v])
    rows = []
    for b,_ in C[:v]:
        pairs = list(local_pairs(b,P,Q,S))
        rows.append(mask(sum(symbol(f,y,p) + symbol(g,x,p)
                             for p,f,g in pairs) % 2 for x,y in C))
    assert rows == d["rows"][:v]
    h = rank([w & ((1 << v)-1) for w in rows])
    k = rank(rows)-h
    assert (h,k) == (d["h"],d["k"])
    # Complete every alternating q-by-q block when the final rank is forced.
    assert 0 <= q <= 2
    possibilities = set()
    for bit in ([1] if (r,s)==(148,81) else range(2 if q == 2 else 1)):
        other = [mask((w >> i) & 1 for w in rows) for i in range(v,n)]
        if bit:
            other[0] |= 1 << (v+1)
            other[1] |= 1 << v
        possibilities.add(rank(rows + other))
    assert possibilities == {d["first_rank"]}
    assert n-2-d["first_rank"] == d["rank_bound"]
    return len(constraints), n*v


def main():
    summary = json.loads((HERE/"census.json").read_bytes())
    raw = check_output([sys.executable,"-BI",str(HERE/"census.py"),"--all"])
    digest = sha256(raw).hexdigest()
    assert digest == summary["sha256_jsonl"]
    expected = {(r,s) for s in range(1,256) for r in range(s+1,257,2)
                if gcd(r,s) == 1} - {(9,8),(11,8)}
    dim, pairings, constraints = Counter(), 0, 0
    for record in raw.splitlines():
        d = json.loads(record)
        expected.remove(tuple(d["core"]))
        size, cost = check(d)
        constraints += size
        pairings += cost
        dim[d["rank_bound"]] += 1
    assert not expected
    assert {str(x):n for x,n in dim.items()} == summary["rank_bound"]
    for d in summary["examples"]:
        check(d)
    extra = recheck_exception(next(d for d in summary["examples"] if d["residual"]))
    out = dict(cases=sum(dim.values()), cells=pairings, local_rows=constraints,
               jsonl_bytes=len(raw), sha256_jsonl=digest, alternate_tangents=extra)
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
