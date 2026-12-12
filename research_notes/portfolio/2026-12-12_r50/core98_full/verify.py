"""Alternate checks of the sieve survivors and the first Cassels matrices."""
from collections import Counter
from hashlib import sha256
from itertools import count
import json
from math import gcd, prod
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("run without -O")

HERE = Path(__file__).resolve().parent
M = runpy.run_path(str(HERE/"check.py"))
OLD = HERE.parent/"core98"/"audit.py"
if sha256(OLD.read_bytes()).hexdigest() != "9558333e007f2113a239ec6b1c2c75413e2c25426f0ff6f4b6d2abc6245b63da":
    raise ValueError("unexpected local-test dependency")
A = runpy.run_path(str(OLD))
rank, mask, pair, hilbert = (A[k] for k in ("rank","mask","local_pairs","symbol"))
totals = Counter()


def scalar(a, x, y):
    return sum(b*u*v for b,u,v in zip(a,x,y))


def alternate(a, v, places):
    # Reflect v over a rational vector. Avoid all possible zero tangents.
    assert gcd(*v) == 1 and scalar(a,v,v) == 0
    for t in count(1):
        w = [1,t,t*t]
        q, b = scalar(a,w,w), 2*scalar(a,v,w)
        if not b:
            continue
        x = [q*j-b*k for j,k in zip(v,w)]
        if not all(x):
            continue
        c = gcd(*x)
        x = [j//c for j in x]
        if any(all(y*x[0]**2 == s[0]*h*h for y,h in zip(s,x)) for s in places):
            continue
        f = 2*prod(a)*scalar(a,v,x)
        assert f and scalar(a,x,x) == 0
        return x, f


def val(x, p):
    h = 0
    assert x
    while x % p == 0:
        x //= p
        h += 1
    return x, h


def lift(y, p, N):
    if not y:
        return None
    a, i = val(y.numerator,p)
    b, j = val(y.denominator,p)
    assert (i-j) % 2 == 0
    u = a*pow(b, -1, p**(N+1)) % (p**(N+1))
    if p == 2:
        x = next(r for r in range(16) if (r*r-u) % 32 == 0)
        m = 16
        while m < 2**N:
            if (x*x-u) % (4*m):
                x += m
            m *= 2
    else:
        r = A["root"](u % p,p)
        x = min(r,p-r)
        m = p
        while m < p**N:
            x -= (x*x-u)*pow(2*x,-1,m*m)
            m *= m
            x %= m
    assert (b*x*x-a) % p**(N+int(p == 2)) == 0
    return (i-j)//2, x


def check_class(x, p):
    if not p:
        assert x > 0
        return
    a, n = val(x,p)
    assert n % 2 == 0
    assert a % 8 == 1 if p == 2 else not A["jacobi"](a,p)


def project(seq, j):
    return [x for i,x in enumerate(seq) if j != i]


def finite_value(a, x, u, p, N):
    b = min(h for z in u if z is not None for h,t in [z])
    z = [0 if pair is None else pair[1]*p**(pair[0]-b) for pair in u]
    y = scalar(a, x, z) % p**N
    if not y:
        return None
    _, h = val(y,p)
    if h+1+2*(p==2) > N:
        return None
    return y*p**(b%2)


def literal(a, x, sq, p):
    if p == 0:
        # T=0, both other roots are positive. The third coordinate of x is nonzero.
        X, Y = a[0]*x[0], a[1]*x[1]
        delta = X*X*sq[0]-Y*Y*sq[1]
        assert delta
        return X if delta > 0 else Y
    N = 8
    while True:
        y = finite_value(a, x, [lift(u,p,N) for u in sq], p, N)
        if y is not None:
            totals["max_lift_digits"] = max(totals["max_lift_digits"],N)
            return y
        N *= 2


def audit(primes, forms, pts, loc, rec, T, expected):
    assert [x["p"] for x in rec["places"]] == [0]+primes
    result = 0
    for j, (a,v) in enumerate(zip(forms,pts)):
        x, f = alternate(a,v,[project(s,j) for s in loc.values()])
        totals["changed_points"] += 1
        for d in rec["places"]:
            p = d["p"]
            y = literal(a,x,project(loc[p],j),p)
            totals["direct_lines"] += 1
            totals["flip_lines"] += d["flips"] >> j & 1
            check_class(d["lines"][j]*f*y,p)
            result ^= mask((hilbert(y,t[j],p) if p else y < 0 and t[j] < 0) for t in T)
    assert result == expected
    totals["nonvertical_rows"] += 1
    totals["nonvertical_entries"] += len(T)


def vertical(d):
    r,s = d["core"]
    P,Q = d["PQ"]
    S = [-1]+sorted(set().union(*(A["support"](n) for n in [P,Q,r,s,r-s,r+s,2])))
    assert S[1] == 2
    K = A["direct_rows"](P,Q,S)
    totals["local_rows"] += len(K)
    n,v,z = d["n"], d["v"], len(S)
    assert n == 2*z-rank(K)
    assert v == 2*z-rank(K+[((1<<z)+1)<<i for i in range(z)])
    assert d["q"] == n-v
    B = d["classes"]
    cols = [A["encode"](u,S)+(A["encode"](w,S)<<z) for u,w in B]
    assert n == len(cols) == rank(cols)
    assert all((a&x).bit_count() % 2 == 0 for a in K for x in cols)
    if d["q"] < 2:
        return
    V = []
    for b,u in B[:v]:
        assert b == u
        H = list(pair(b,P,Q,S))
        V.append(mask(sum(hilbert(c,y,p)^hilbert(e,x,p) for p,c,e in H) % 2 for x,y in B))
    assert V == d["rows"][:v]
    assert d["h"] == rank([x % (1 << v) for x in V])
    assert d["h"]+d["k"] == rank(V)
    totals["vertical_entries"] += n*v


def compact(d):
    return {k:v for k,v in d.items() if k != "traces" and k != "reduced"}


def main():
    sample, rows = M["sample"]()
    assert sample["z_ge_2"] == len(rows)
    digest, examples, outside = sha256(), [], []
    for r,s,*expected in rows + [list(core) for core in M["SELECTED"]]:
        d = M["evaluate"](r, s, expected or None, audit)
        vertical(d)
        totals["cores_checked"] += 1
        if "extra" in d:
            assert rank(d["rows"]) == d["first_rank"]
            totals["full_matrices"] += 1
            totals["matrix_entries"] += d["n"]**2
        if not expected:
            outside.append(compact(d))
            continue
        if (r,s) in ((148,81), (422,421), (567,26), (837,224), (2389,188)):
            examples.append(compact(d))
        digest.update(M["C"]["line"](compact(d)).encode())
    print(json.dumps(dict(totals=totals, sha256_compact_jsonl=digest.hexdigest(),
                          examples=examples, outside_sample=outside), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
