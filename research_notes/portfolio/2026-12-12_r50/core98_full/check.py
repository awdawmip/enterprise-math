"""First Cassels pairing over the P11 family. CPython 3.10+, no external services."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import gcd, prod
from pathlib import Path
import runpy
import sys

if not __debug__:
    raise RuntimeError("run without -O")

HERE = Path(__file__).resolve().parent
OLD = HERE.parent/"core98"/"census.py"
if sha256(OLD.read_bytes()).hexdigest() != "4dbd23594c3b097854edcfbf7a758878a518a2c77494f85f667008cbf244b400":
    raise ValueError("unexpected vertical-pairing dependency")
C = runpy.run_path(str(OLD))
require_core, factors, strip, rank, pack, hilbert, nonsquare = (
    C[k] for k in "require_core factors strip rank pack hilbert nonsquare".split())
conic = runpy.run_path(str(HERE/"conic.py"))
point, root = conic["point"], conic["root"]


def residue_split(p):
    assert p % 4 == 3
    n = p-1
    while True:
        A, B = n//2, (n+1)//2
        if nonsquare(A, p):
            n = A
        elif nonsquare(B, p):
            n = B
        else:
            assert nonsquare(A+B, p)
            return A, B


def square_unit(d, p):
    return d % 8 == 1 if p == 2 else d % p != 0 and not nonsquare(d, p)


def local(P, Q, d, p):
    # Return the four *squares*. The real place is p=0.
    u, v, w = d
    D = P*P-Q*Q
    def make(V, t=1):
        return F(V, u), F(V-P*P*t, v), F(V-Q*Q*t, w), F(t)
    if not p or all(square_unit(i, p) for i in d):
        return make(1, 0)
    if p == 2:
        assert u % 8 == 1 and v % 8 == w % 8
        return {3: make(4*u), 5: make(v+4*P*P, 4), 7: make(0)}[v % 8]
    if D % p == 0:
        assert square_unit(u, p)
        if v % p == 0 or D % (p*p) == 0:
            a = 1 if v % p == 0 else p
            Y = (a-F(D, v*a))/2
            return make(P*P+v*Y*Y)
        if p % 4 == 3:
            return make(0)
        Y = F(2*P, 1-v)
        return make(P*P+v*Y*Y)
    I, J, b, c = (P, Q, v, w) if P % p == 0 else (Q, P, w, v)
    assert I % p == 0 and J % p != 0
    if p % 4 == 1:
        assert square_unit(c, p)
        a = 1 if b % p == 0 else p
        return make(b*((a+F(I*I, b*a))/2)**2)
    if nonsquare(b, p) and nonsquare(c, p):
        return make(0)
    A, B = residue_split(p)
    return make(F((I if nonsquare(c, p) else J)**2*A, A+B))


def root_unit(y, p):
    if not y:
        return None
    a, j = strip(y.numerator, p)
    b, k = strip(y.denominator, p)
    assert (j-k) % 2 == 0
    if p == 2:
        r = a*pow(b, -1, 32) % 32
        x = next(t for t in range(1,16,2) if t*t % 32 == r)
    else:
        x = root(a*pow(b, -1, p), p)
    return (j-k)//2, x


def finite(a, v, u, p):
    # One unit digit at odd primes, four bits at 2, even on a zero tangent.
    terms = []
    for i, (b, y, z) in enumerate(zip(a, v, u)):
        if y and z is not None:
            c, h = strip(b*y, p)
            terms.append((h+z[0], i, c*z[1]))
    w, k, lead = min(terms)
    mod = 16 if p == 2 else p
    L = sum(c*pow(p, h-w, mod) for h, _, c in terms) % mod
    threshold = 4 if p == 2 else p
    flip = L % threshold == 0
    factor = 1
    if flip:
        L = (L-2*lead) % mod
        factor = -(prod(a)//a[k])
    assert L % threshold
    t, j = strip(L, p)
    return factor*t*p**((w+j) % 2), flip


def real(a, v, u):
    # The real local point has T=0. We use the two positive roots.
    def sign(x):
        return (x > 0)-(x < 0)
    x, y = a[0]*v[0], a[1]*v[1]
    assert u[0] > 0 and u[1] > 0 and not u[2] and (x or y)
    if x*y >= 0:
        return sign(x+y), False
    diff = x*x*u[0]-y*y*u[1]
    if diff:
        return sign(x*diff), False
    return sign((-a[1]*a[2])*(-x)), True


def symbol(s, t, p):
    if not p:
        return int(s < 0 and t < 0)
    return hilbert(s, t, p)


def omit(seq, i):
    return seq[:i]+seq[i+1:]


def triple(x, y):
    return x*y//gcd(x, y)**2, x, y


def equation(P, Q, d):
    u, v, w = d
    return ((v, -w, P*P-Q*Q), (u, -w, -Q*Q), (u, -v, -P*P))


def row(P, Q, B, i, primes, audit=None, upper=False):
    T = [triple(x, y) for x, y in B]
    d = T[i]
    if upper:
        T = T[i+1:]
    forms = equation(P, Q, d)
    pts = [point(a, primes) for a in forms]
    rec = dict(source=i, tangencies=pts, places=[])
    loc = {p: local(P, Q, d, p) for p in [0]+primes}
    result = 0
    for p, sq in loc.items():
        roots = tuple(root_unit(y, p) for y in sq) if p else sq
        pairs = []
        for j, (a, v) in enumerate(zip(forms, pts)):
            assert sum(x*y for x,y in zip(a, omit(sq, j))) == 0
            u = omit(roots, j)
            pairs.append(finite(a, v, u, p) if p else real(a, v, u))
        lines, flips = zip(*pairs)
        masks = [pack(symbol(x, y[j], p) for y in T) for j, x in enumerate(lines)]
        result ^= masks[0]^masks[1]^masks[2]
        rec["places"].append(dict(p=p, flips=pack(flips), lines=lines, masks=masks))
    if audit:
        audit(primes, forms, pts, loc, rec, T, result)
    return result, rec


def evaluate(r, s, expected=None, audit=None):
    require_core(r,s)
    a, b = r*r-s*s, 2*r*s
    P, Q = a+b, abs(a-b)
    D = P*P-Q*Q
    assert D == 4*a*b and D % 16 == 0 and gcd(P,Q) == 1 and P > Q > 0
    mP, mQ = dict(factors(P)), dict(factors(Q))
    T = [p for p in dict(factors(a)) | dict(factors(b)) if p != 2]
    B, M, Jp, Jq = C["selmer_basis"](P, Q, T, mP, mQ)
    n, v = len(B), sum(x == y for x,y in B)
    q, m = n-v, len(Jp)+len(Jq)
    z = m-rank([t >> len(T) for t in M[:len(T)]], m)
    if expected is not None:
        assert expected == [z,m,len(T)]
    assert q <= z and (z-q) % 2 == 0
    info = dict(core=[r,s], PQ=[P,Q], n=n, v=v, q=q, z=z, classes=B)
    if q < 2:
        return info
    assert all(x == y for x,y in B[:v])
    sigma = [p for p,e in factors(P+Q) if p != 2 or e >= 3]
    rows = [pack(len(C["negative_places"](t,x,y,sigma,mP,mQ)) for x,y in B)
            for t,_ in B[:v]]
    h = rank([x % (1 << v) for x in rows], v)
    k = rank(rows, n)-h
    assert h % 2 == 0 and 0 <= k <= q and h+k <= v-2
    info.update(h=h, k=k, bound=n-h-2*k-2, rows=rows)
    if q-k < 2:
        return info
    primes = sorted(set(T) | set(mP) | set(mQ) | {2})
    reduced = residual(P, Q, B, rows, primes)
    assert len(reduced["block"]) == q-k
    if not audit:
        e = rank(reduced["block"], q-k)
        info.update(classes=B, rows=rows, first_rank=h+2*k+e,
                    full_bound=n-h-2*k-e-2, extra=e, reduced=reduced)
        return info
    traces = []
    for i in range(v,n):
        bits, trace = row(P, Q, B, i, primes, audit)
        rows.append(bits)
        traces.append(trace)
    assert rows[0] == 0
    assert all(rows[i] >> i & 1 == 0 for i in range(n))
    assert all((rows[i] >> j ^ rows[j] >> i) & 1 == 0 for i in range(n) for j in range(i))
    for i, x in enumerate(reduced["lifts"]):
        assert pack(pairing(rows, x, y) for y in reduced["lifts"]) == reduced["block"][i]
    full = rank(rows, n)
    assert full == h+2*k+rank(reduced["block"], q-k)
    assert h+2*k <= full <= min(n-2, h+q+k) and full % 2 == 0
    info.update(classes=B, rows=rows, first_rank=full, full_bound=n-full-2,
                extra=full-h-2*k, traces=traces, reduced=reduced)
    return info


def pairing(rows, x, y):
    assert x < 1 << len(rows)
    return sum((b & y).bit_count() for i,b in enumerate(rows) if x >> i & 1) % 2


def residual(P, Q, B, R, primes):
    """Use only the vertical rectangle and one symbol per upper-triangle position."""
    v, n = len(R), len(B)
    cells = []
    for x in C["kernel"](R, n):
        if rank([c >> v for c in cells+[x]], n-v) > len(cells):
            cells.append(x)
    # Drop vertical components before constructing strictly positive odd representatives.
    def combine(mask, j):
        a = 1
        for i in range(v,n):
            if mask >> i & 1:
                b = B[i][j]
                a = a*b//gcd(a,b)**2
        return a
    U = [(combine(x,0), combine(x,1)) for x in cells]
    assert all(0 < a != b > 0 and a*b % 2 for a,b in U)
    vert = [x % (1 << v) for x in cells]
    block, bare = [0]*len(cells), [0]*len(cells)
    traces = []
    for i in range(len(U)-1):
        bits, rec = row(P, Q, U, i, primes, upper=True)
        traces.append(rec)
        for j in range(i+1, len(U)):
            e = bits >> (j-i-1) & 1
            if e:
                bare[i] |= 1 << j
                bare[j] |= 1 << i
            if e ^ pairing(R, vert[i], vert[j]):
                block[i] |= 1 << j
                block[j] |= 1 << i
    return dict(lifts=cells, projected_classes=U, bare=bare, block=block, traces=traces)


SELECTED = ((4802,4799), (8379,622), (8537,8366))
FILTER_SHA = "449c41a8d86f3cead2106a01b5adfd1944bace4933f98390f55db8959e36d978"


def sample():
    data = sys.stdin.buffer.read()
    if sha256(data).hexdigest() != FILTER_SHA:
        raise ValueError("use the exact output of filter.cpp on stdin")
    *points, last = data.decode("ascii").splitlines()
    tag, R, total, rich, retained = last.split()
    assert tag == "totals" and int(R) == 3200 and len(points) == int(retained)
    rows = [list(map(int, line.split())) for line in points]
    assert all(2 <= r <= int(R) and z >= 2 for r,s,z,m,t in rows)
    assert [row[:2] for row in rows] == [list(x) for x in sorted(set(tuple(row[:2]) for row in rows))]
    return dict(limit=int(R), cores=int(total), m_ge_2=int(rich), z_ge_2=int(retained),
                sha256=FILTER_SHA, excluded=sorted(C["EXCLUDED"])), rows


def report(stream):
    case, rows = sample()
    dims, transition, gains, digest = Counter(), Counter(), Counter(), sha256()
    details, winner, totals = dict(), [], Counter()
    for r,s,*expected in rows:
        d = evaluate(r, s, expected)
        data = C["line"](d).encode()
        if stream:
            sys.stdout.buffer.write(data)
        digest.update(data)
        dims[f'{d["q"]},{d.get("k","*")}'] += 1
        if "extra" not in d:
            continue
        before, after = d["bound"], d["full_bound"]
        transition[f"{before},{after}"] += 1
        gains[f'{int(any(d["reduced"]["bare"]))},{int(bool(d["extra"]))}'] += 1
        totals["residual"] += 1
        totals["improved"] += before != after
        totals["rank_zero"] += after == 0
        if not after:
            winner.append([r, s, d["n"]-2])
        if (r,s) in ((148,81), (422,421), (567,26), (837,224), (2389,188)):
            details[f"{r},{s}"] = d
    if stream:
        return
    result = dict(sample=case, quotient_k=dims, rectangle_to_full=transition,
                  residual_stats=totals, bare_to_corrected=gains,
                  rank_zero_core_sha2dim=winner, sha256_jsonl=digest.hexdigest(),
                  examples=details, outside_sample=[evaluate(r,s) for r,s in SELECTED])
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    opts = ap.add_mutually_exclusive_group()
    opts.add_argument("--all", action="store_true", help="stream the filter survivors as JSONL")
    opts.add_argument("--core", nargs=2, type=int, metavar=("r","s"), help="one record")
    args = ap.parse_args()
    if args.core:
        r,s = args.core
        if r > 3200 and (r,s) not in SELECTED:
            ap.error("outside the documented inputs")
        require_core(r,s)
        print(json.dumps(evaluate(r,s), indent=2, sort_keys=True))
    else:
        report(args.all)
