"""P11 first Cassels pairing. CPython 3.10+ standard library, no input or network."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json
from math import gcd, prod

if not __debug__:
    raise RuntimeError("run without -O")

# No census or rank calculation on either reserved core.
EXCLUDED = {(9, 8), (11, 8)}
SPECIAL = (148, 81)
EXAMPLES = ((21, 4), SPECIAL, (189, 32), (353, 10), (593, 490))


def require_core(r, s):
    if (r, s) in EXCLUDED or not (r > s > 0 and gcd(r, s) == 1 and (r-s) % 2):
        raise ValueError((r, s))


@lru_cache(32768)
def factors(n):
    assert n > 0
    d, parts = 2, []
    while d*d <= n:
        if n % d == 0:
            n, power = strip(n, d)
            parts.append((d, power))
        d += 1 if d == 2 else 2
    if n > 1:
        parts.append((n, 1))
    return tuple(parts)


def strip(n, p):
    assert n
    h = 0
    while n % p == 0:
        h += 1
        n //= p
    return n, h


def nonsquare(value, p):
    t = pow(value, (p-1)//2, p)
    assert t in (1, p-1)
    return int(t != 1)


def hilbert(x, y, p):
    a, u = strip(x, p)
    b, v = strip(y, p)
    if p == 2:
        return (((a-1)//2)*((b-1)//2) + u*((b*b-1)//8) + v*((a*a-1)//8)) % 2
    return (u*v*((p-1)//2) + u*nonsquare(b, p) + v*nonsquare(a, p)) % 2


def pack(bits):
    return sum((b & 1) << i for i, b in enumerate(bits))


def basis(vectors, n):
    pivots = {}
    for z in vectors:
        assert 0 <= z < (1 << n)
        while z:
            i = z.bit_length()-1
            if i not in pivots:
                pivots[i] = z
                break
            z ^= pivots[i]
    return pivots


def rank(vectors, n):
    return len(basis(vectors, n))


def kernel(rows, n):
    pivots = basis(rows, n)
    out = []
    for i in range(n):
        if i in pivots:
            continue
        z = 1 << i
        for j in sorted(pivots):
            z |= ((z & pivots[j]).bit_count() % 2) << j
        assert all((z & a).bit_count() % 2 == 0 for a in rows)
        out.append(z)
    return out


def product(mask, primes):
    return prod(t for i, t in enumerate(primes) if (mask >> i) & 1)


def selmer_basis(P, Q, T, mP, mQ):
    # Ordered (lambda, mu), representing (lambda*mu, lambda, mu).
    Jp = [p for p in mP if p % 8 == 1]
    Jq = [p for p in mQ if p % 8 == 1]
    J = Jp + Jq
    assert all(p % 8 in (1, 7) for p in mP | mQ)
    d, m = len(T), len(J)
    rows = [pack([0]*d + [nonsquare(t, j) for j in J]) for t in T]
    for j in J:
        cross = [nonsquare(i, j) if (i in Jp) != (j in Jp) else 0 for i in J]
        rows.append(pack([nonsquare(t, j) for t in T] + cross))
    v = kernel([z % (1 << d) for z in rows], d)
    # Start with the vertical subspace, then extend to a basis.
    for x in kernel(rows, d+m):
        if rank(v+[x], d+m) > len(v):
            v.append(x)
    v.sort(key=lambda z: z >> d)
    assert len(v) + rank(rows, d+m) == d+m
    result = [(-1, -1)]
    if (P*P-Q*Q) % 32 == 0:
        result.append((2, 2))
    for z in v:
        c = product(z, T)
        result.append((c*product(z >> d, Jp), c*product(z >> (d+len(Jp)), Jq)))
    return result, rows, Jp, Jq


def negative_places(b, lam, mu, sigma, mP, mQ):
    # Primitive P11. This never evaluates a higher pairing.
    bad = [p for p in sigma if hilbert(b, lam, p)]
    for p, m in (mP | mQ).items():
        direct, opposite = (lam, mu) if p in mP else (mu, lam)
        if p % 4 == 3:
            bit = m*nonsquare(opposite, p)*nonsquare(b, p)
        else:
            quartic = pow(b, (p-1)//4, p)
            assert quartic in (1, p-1)
            bit = strip(direct, p)[1] * (quartic != 1)
        if bit % 2:
            bad.append(p)
    return sorted(bad)


def exceptional_pair(B):
    # Genuine first pairing, two nonvertical classes at a new core.
    d, P, Q = 5617, 39319, 8633
    D = P*P-Q*Q
    N = 49*d
    assert d*N == P*P
    assert B == [(-1, -1), (2, 2), (7437, 7437), (687, 687),
                 (5617, 1), (27537, 1735233)]
    z0, y0, t0 = 944672598, 12577266, 1621
    assert z0*z0-d*y0*y0 == D*t0*t0 and gcd(z0, y0, t0) == 1
    a, c = (N+1)//2, (N-1)//2
    assert a*a-c*c == N and 24*24+71*71 == d
    target = [1182721, B[-1][0], B[-1][1]]
    assert target[0]*201**2 == target[1]*target[2]
    support = sorted(set(dict(factors(2*P*Q))) | set(dict(factors(D))))
    assert support == [2, 3, 7, 37, 41, 67, 89, 97, 137, 229]
    detail, sign = [], 0
    for p in support:
        if p in (7, 41, 137):
            X, Y, T = 16+N, 16-N, 8
        else:
            X, Y, T = 1, 1, 0
        n = d*X**2-Q**2*T**2
        assert X*X-Y*Y == N*T*T and n == d*Y**2+D*T*T and n % p
        # For odd p lift roots modulo p^6. For 2 demand modulo 2^7,
        # which guarantees an actual 2-adic root with the chosen low six bits.
        roots = [0]
        for power in range(6):
            m = p**power
            roots = [z+i*m for z in roots for i in range(p)
                     if ((z+i*m)**2-n) % (p*m) == 0]
        valid = []
        for Z in roots:
            if p == 2 and (Z*Z-n) % 128:
                continue
            L = [d*y0*Y-z0*Z+D*t0*T, d*X-24*Z-71*Q*T, a*X-c*Y-N*T]
            if 0 in L:
                continue
            unit, valuation = zip(*(strip(x, p) for x in L))
            if max(valuation) > (3 if p == 2 else 5):
                continue
            bits = [hilbert(x, y, p) for x, y in zip(L, target)]
            valid.append(dict(p=p, Z=Z, valuation=valuation,
                              unit=[t % (8 if p == 2 else p) for t in unit], bits=bits))
        assert valid and len({sum(z["bits"]) % 2 for z in valid}) == 1
        detail.append(valid[0])
        sign ^= sum(valid[0]["bits"]) % 2
    assert sign == 1
    return sign, detail


def evaluate(r, s, verbose=False):
    require_core(r, s)
    a, b = r*r-s*s, 2*r*s
    P, Q = a+b, abs(a-b)
    D = P*P-Q*Q
    assert gcd(P, Q) == 1 and P > Q > 0 and D == 4*a*b
    mP, mQ = dict(factors(P)), dict(factors(Q))
    T = [p for p in dict(factors(a)) | dict(factors(b)) if p != 2]
    B, M, Jp, Jq = selmer_basis(P, Q, T, mP, mQ)
    sigma = [p for p, e in factors(P+Q) if p != 2 or e >= 3]
    n = len(B)
    v = sum(x == y for x, y in B)
    q = n-v
    assert all(x == y for x, y in B[:v])
    places = [[negative_places(t, x, y, sigma, mP, mQ) for x, y in B]
              for t, _ in B[:v]]
    rows = [pack(map(len, row)) for row in places]
    assert all(((rows[i] >> i) & 1) == 0 for i in range(v))
    assert all((rows[i] >> j ^ rows[j] >> i) & 1 == 0
               for i, j in combinations(range(v), 2))
    assert rows[0] == 0
    assert all(len(negative_places(D, x, y, sigma, mP, mQ)) % 2 == 0 for x,y in B)
    h = rank([row % (1 << v) for row in rows], v)
    k = rank(rows, n)-h
    assert h % 2 == 0 and 0 <= k <= q and h+k <= v-2
    full = h+2*k
    details = None
    if q-k >= 2:
        assert (r,s) == SPECIAL and q == 2
        bit, details = exceptional_pair(B)
        col0, col1 = (pack(row >> i for row in rows) for i in (v, v+1))
        rows += [col0 | bit << (v+1), col1 | bit << v]
        full = rank(rows, n)
        assert full == 2
    assert full % 2 == 0 and h+2*k <= full <= n-2
    data = dict(core=[r,s], PQ=[P,Q], n=n,v=v,q=q,h=h,k=k,
                first_rank=full, rank_bound=n-full-2, classes=B, rows=rows)
    if verbose:
        data.update(T=T, Jp=Jp, Jq=Jq, matrix=M, sigma=sigma, negatives=places,
                    residual=details)
    return data


def cases():
    for r in range(2, 257):
        for s in range(1, r):
            if (r-s) % 2 and gcd(r,s) == 1 and (r,s) not in EXCLUDED:
                yield r,s


def line(record):
    return json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n"


def summary():
    digest = sha256()
    counts, ranks, sharp, quotient = (Counter() for _ in range(4))
    bounds, selmer, partial = (Counter() for _ in range(3))
    for r,s in cases():
        record = evaluate(r,s)
        digest.update(line(record).encode())
        q, k, h, z = (record[key] for key in ("q", "k", "h", "rank_bound"))
        counts["cores"] += 1
        counts["nonvertical"] += q != 0
        counts["strict_improvement"] += k != 0
        counts["residual_tangent"] += q-k >= 2
        counts["zero_bound"] += z == 0
        counts["zero_only_after_improvement"] += z == 0 and k != 0
        ranks[record["first_rank"]] += 1
        quotient[f"{q},{k}"] += 1
        selmer[record["n"]] += 1
        partial[record["n"]-2-h] += 1
        bounds[z] += 1
        if z == 0:
            sharp[record["first_rank"]] += 1
    return dict(counts=counts, n=selmer, q_k=quotient, first_rank=ranks,
                previous_vertical_bound=partial, rank_bound=bounds,
                sha2_dimension_at_zero_bound=sharp, sha256_jsonl=digest.hexdigest(),
                excluded=sorted(EXCLUDED), limit=256,
                examples=[evaluate(r,s,True) for r,s in EXAMPLES])


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    opts = p.add_mutually_exclusive_group()
    opts.add_argument("--all", action="store_true", help="stream all compact records")
    opts.add_argument("--core", type=int, nargs=2, metavar=("r","s"),
                      help="one detailed record inside the documented sample")
    args = p.parse_args()
    if args.all:
        for r,s in cases():
            print(line(evaluate(r,s)), end="")
    elif args.core:
        r,s = args.core
        if (r,s) not in EXAMPLES and (r,s) not in cases():
            p.error("core outside sample")
        print(json.dumps(evaluate(r,s,True), indent=2, sort_keys=True))
    else:
        print(json.dumps(summary(), indent=2, sort_keys=True))
