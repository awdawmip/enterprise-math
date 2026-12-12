"""First vertical ranks in the P11 family. Python 3.10+, standard library."""
from collections import Counter
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import json
import runpy

if not __debug__:
    raise RuntimeError("run without -O")

HERE = Path(__file__).resolve().parent
PREV = HERE.parent/"core98_growth"/"check.py"
if sha256(PREV.read_bytes()).hexdigest() != "015a56bfaee1ec9e2192fc3d27789514214e7dfe090b465fcf825696110afb11":
    raise ValueError("different arithmetic dependency")
G = runpy.run_path(str(PREV))
A, C = G["A"], G["C"]
pack, kernel = C["pack"], C["kernel"]
T = runpy.run_path(str(HERE/"split.py"))
rank, cut = T["rank"], T["cut"]


def dot(x,y):
    return (x&y).bit_count() % 2


def bilinear(rows,x,y):
    return dot(x,pack(dot(row,y) for row in rows))


def inverse(matrix):
    n = len(matrix)
    rows = [r | (1 << (n+i)) for i,r in enumerate(matrix)]
    for j in range(n):
        a = next(i for i in range(j,n) if rows[i] >> j & 1)
        rows[a], rows[j] = rows[j], rows[a]
        for i in range(n):
            if i != j and rows[i] >> j & 1:
                rows[i] ^= rows[j]
    out = [r >> n for r in rows]
    for i,m in enumerate(matrix):
        assert pack(dot(m,pack(r >> j for r in out)) for j in range(n)) == 1 << i
    return out


def inspect(r,s,support=None):
    C["require_core"](r,s)
    a,b = r*r-s*s, 2*r*s
    P,Q = a+b,a-b
    assert a > b and r % 4 == 2 and s % 2 == 1
    assert P % 8 == Q % 8 == 7 and gcd(P,Q) == 1
    def factors(n):
        return G["factors"](n,support) if support else dict(C["factors"](n))
    ma,mb,mP,mQ = (factors(x) for x in (a,b,P,Q))
    assert mb[2] == 2
    left,right = list(ma),[p for p in mb if p != 2]
    labels = left+right
    d = len(labels)
    if support:
        assert sorted([2]+labels+list(mP)+list(mQ)) == support
    X = [pack(C["nonsquare"](q,p) for q in right) for p in left]
    e = pack(p%4 == 3 for p in left)
    delta = pack((ma|mb)[p] for p in labels)
    W = [x | (((e >> j)&1) << len(right)) for j,x in enumerate(X)]
    assert dot(e,delta) == 1
    S = [x << len(left) for x in X]+[pack(x >> j for x in X) for j in range(len(right))]
    U,V = [pack(A["jacobi"](p,n) for p in labels) for n in (P,Q)]
    assert V == pack(dot(row,delta) for row in S) and U == V^e
    base = [x ^ (e if V >> j & 1 else 0) ^ (V if e >> j & 1 else 0) for j,x in enumerate(S)]
    star = rank(base)
    assert star == 2*(rank(W)-1)

    K = kernel([pack(C["nonsquare"](t,p) for t in labels) for p in mP|mQ if p%4 == 1],d)
    c = d-len(K)
    v = [C["product"](x,labels) for x in K]
    rows = [pack(len(C["negative_places"](x,y,y,left,mP,mQ)) for y in v) for x in v]
    TP,TQ = [[p for p,h in m.items() if p%4 == 3 and h%2] for m in (mP,mQ)]
    assert len(TP)%2 == len(TQ)%2 == 1
    change = [U,V]+[pack(A["jacobi"](t,p) for t in labels) for p in TP+TQ]
    changed = [pack(bilinear(base,x,y)^sum(dot(x,z)*dot(y,z) for z in change)
                    for y in K) for x in K]
    assert changed == rows
    assert all(row >> j & 1 == 0 for j,row in enumerate(rows))
    assert all((row >> j ^ other >> i) & 1 == 0
               for i,row in enumerate(rows) for j,other in enumerate(rows))
    h = A["rank"](rows)
    err = len(TP)+len(TQ)-2
    assert h % 2 == 0 and star-2*c-err <= h <= star+err
    if not support:
        return [r,s,d,c,err,star,h]

    assert list(mP.items()) == [(P,1)] and list(mQ.items()) == [(Q,1)]
    assert v == labels and len(left)==len(right)+1 and rank(W)==len(left)
    B = [(-1,-1)]+[(x,x) for x in labels]
    H = [0]+[x<<1 for x in rows]
    n = len(B)
    places = [-1]+support
    z = len(places)
    constraints = A["direct_rows"](P,Q,places)
    assert n == 2*z-A["rank"](constraints)
    cols = [A["encode"](p,places)*(1+(1<<z)) for p,_ in B]
    assert rank(cols) == n
    assert all(not dot(x,y) for x in cols for y in constraints)
    for (p,_),row in zip(B,H):
        pairs = list(A["local_pairs"](p,P,Q,places))
        assert pack(sum(A["symbol"](f,y,l)^A["symbol"](g,x,l) for l,f,g in pairs)
                    for x,y in B) == row
    assert rank(H) == h == n-2
    return dict(core=[r,s],PQ=[P,Q],factors_a=list(ma.items()),factors_b=list(mb.items()),
                classes=[u for u,_ in B],augmented=W,inverse=inverse(W),rows=H,
                constraints=len(constraints),n=n,v=n,first_rank=h,
                rational_rank=0,sha2_dimension=n-2)


def sample(rec):
    m = rec["m"]
    primes = T["primes_3mod4"](2*m)
    candidates = [cut(primes[j:]+primes[:j]) for j in range(len(primes))]
    L,R = min(candidates,key=lambda pair:max(prod(pair[0]),prod(pair[1])))
    M,N = prod(R),prod(L)
    r,s = rec["core"]
    C["require_core"](r,s)
    assert r == M*rec["i"] and r-s == N*rec["j"]
    d = inspect(r,s,rec["primes"])
    d.update(M=M,N=N,forced_a=L,forced_b=R)
    return d


def short_checks():
    digest = sha256()
    tests = Counter()
    for r in range(2,129,4):
        for s in range(1,r,2):
            if (r,s) in C["EXCLUDED"] or gcd(r,s)!=1 or r*r-s*s <= 2*r*s:
                continue
            result = inspect(r,s)
            digest.update(C["line"](result).encode())
            tests["cores"] += 1
            tests["positive_codimension"] += bool(result[3])
            tests["nonzero_error_allowance"] += bool(result[4])
            tests["outside_exact_formula"] += result[5] != result[6]
    return dict(counts=tests,sha256_jsonl=digest.hexdigest())


if __name__ == "__main__":
    data = json.loads((HERE/"inputs.json").read_bytes())
    cert = G["certify"](data)
    records = [sample(rec) for rec in data["records"]]
    print(json.dumps(dict(primality=cert,records=records,small=short_checks()),
                     sort_keys=True,indent=2))
