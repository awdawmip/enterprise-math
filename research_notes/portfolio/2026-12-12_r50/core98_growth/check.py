"""Two large P11 examples. Python 3.10+ standard library. Only first pairings."""
from collections import Counter
from hashlib import sha256
import json
from math import gcd, isqrt, prod
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("run without -O")

HERE = Path(__file__).resolve().parent
PREV = HERE.parent/"core98_full"
for name, digest in {
    "check.py":"c6c21cc28eafb6fb50b2ed10f05dc9e89058bfc5ae9d07a8e4274b8e41a2f247",
    "conic.py":"f6ce539d0b239cb015f40abe3bac249483dcfe851172ec099c5f4c9c3687aafa",
    "verify.py":"63c08d58c714f6b47547676b9611b8fac485d0bc3a672576610d2621a6526432",
}.items():
    if sha256((PREV/name).read_bytes()).hexdigest() != digest:
        raise ValueError("different predecessor file",name)

prev = runpy.run_path(str(PREV/"verify.py"))
M, A = prev["M"], prev["A"]
C = M["C"]
pack, rank, kernel, nonsquare = (C[k] for k in ("pack","rank","kernel","nonsquare"))
stats = Counter()


def certify(data):
    proved, used = set(), set()
    def prove(p):
        if p in proved:
            return
        assert type(p) is int and p >= 2
        if p < 10**6:
            assert all(p % d for d in range(2,isqrt(p)+1))
        else:
            used.add(str(p))
            g, fac = data["lucas"][str(p)]
            assert all(1 < q < p and 1 <= e < p.bit_length() for q,e in fac)
            assert prod(q**e for q,e in fac) == p-1
            assert 1 < g < p and pow(g,p-1,p) == 1
            for q,_ in fac:
                prove(q)
                assert gcd(pow(g,(p-1)//q,p)-1,p) == 1
        proved.add(p)
    for rec in data["records"]:
        for p in rec["primes"]:
            prove(p)
    assert used == set(data["lucas"])
    return dict(lucas=len(used), small=len(proved)-len(used))


def factors(n, primes):
    assert n > 0
    row = {}
    for p in primes:
        n,e = C["strip"](n,p)
        if e:
            row[p] = e
    assert n == 1
    return row


def pure(side, J, opposite, T, V, vertical_bit):
    # First require the full local Selmer equations, then orthogonality to V.
    constraints = [pack(nonsquare(x,p) for p in J) for x in T+opposite]
    vectors = kernel(constraints,len(J))
    def representative(x):
        u = C["product"](x,J)
        return (u,1) if side == "P" else (1,u)
    unknowns = [representative(x) for x in vectors]
    pairs = [pack(vertical_bit(t,x,y) for x,y in unknowns) for t,_ in V]
    out = []
    for mask in kernel(pairs,len(vectors)):
        x = 0
        for j,v in enumerate(vectors):
            if mask >> j & 1:
                x ^= v
        out.append(representative(x))
    assert max(0,len(J)-len(opposite)-len(T)) <= len(out) <= len(J)
    return out


def gaussian(alpha, support):
    a, b, rest = 1, 0, alpha
    for p in support:
        if rest % p:
            continue
        assert p % 8 == 1 and p <= 577  # the two selected nonzero subspaces
        z = next(i for i in range(1,isqrt(p)+1) if isqrt(p-i*i)**2 == p-i*i)
        w = isqrt(p-z*z)
        a, b = a*z-b*w, b*z+a*w
        rest //= p
    assert rest == 1 and a*a+b*b == alpha and a*b
    return a,b


def compressed(I, J, alpha, targets, roots, other, support):
    assert alpha > 1 and I % alpha == 0 and all(I % t == 0 for t in targets)
    D = I*I-J*J
    a,b = gaussian(alpha,roots)
    y,z,t = M["point"]((alpha,-1,D),support)
    assert z*z-alpha*y*y == D*t*t and gcd(y,z,t) == 1
    values = []
    H = alpha*y-a*z-b*J*t
    for p in roots:
        if alpha % p:
            if H % p:
                c, branch = 2*alpha*H, "unit_distinct"
            else:
                c, branch = y, "unit_same"
            assert c % p
        else:
            assert a*b*z*t % p
            u = b*pow(a,-1,p) % p
            assert (u*u+1) % p == 0
            h = (u*z+J*t) % p
            if h:
                c, branch = 2*b*h, "ramified_direct"
            else:
                c, branch = alpha*b*J*t, "ramified_flip"
            assert (c % p == 0) == (h == 0)
        stats[branch] += 1
        values.append((p,c))
    def sum_bit(beta):
        u = sum(A["symbol"](c,beta,p) for p,c in values)
        v = sum(e*A["jacobi"](alpha,p)*A["jacobi"](beta,p)
                for p,e in other.items() if p % 4 == 3)
        return (u+v) % 2
    row = pack(sum_bit(beta) for beta in targets)
    return dict(alpha=alpha, gaussian=[a,b], norm=[y,z,t], row=row)


def construct(primes, mask, side):
    # Multiply norm-p factors in Z[sqrt(2)], then reduce by a norm-one unit.
    x, y = 1, 0
    assert 0 <= mask < 1 << (len(primes)-1)
    for j,p in enumerate(primes):
        assert p <= 577
        b = next(t for t in range(1,p) if isqrt(p+2*t*t)**2 == p+2*t*t)
        a = isqrt(p+2*b*b)
        if j and mask >> (j-1) & 1:
            b = -b
        x, y = x*a+2*y*b, a*y+b*x
    y = abs(y)
    while x < 2*y:
        x, y = 3*x-4*y, abs(3*y-2*x)
    assert x*x-2*y*y == prod(primes) and x > 2*y > 0 and y % 2 == 0
    return (x-y if side == "P" else x+y),y


def evaluate(record):
    r,s = record["core"]
    C["require_core"](r,s)
    a,b = r*r-s*s,2*r*s
    P,Q = a+b,abs(a-b)
    D = P*P-Q*Q
    assert D == 4*a*b and D % 32 == 16 and gcd(P,Q) == 1
    S = record["primes"]
    assert S == sorted(set(S))
    mP,mQ,mD = (factors(n,S) for n in (P,Q,D))
    assert sorted(set(mP)|set(mQ)|set(mD)) == S
    T = [p for p in mD if p != 2]
    basis, _, Jp, Jq = C["selmer_basis"](P,Q,T,mP,mQ)
    n = len(basis)
    V = [(x,y) for x,y in basis if x==y]
    assert len(V) == 2
    sigma = [p for p,e in factors(P+Q,S).items() if p != 2 or e >= 3]
    def vertical_bit(t,x,y):
        return len(C["negative_places"](t,x,y,sigma,mP,mQ)) % 2
    U = pure("P",Jp,Jq,T,V,vertical_bit)
    W = pure("Q",Jq,Jp,T,V,vertical_bit)
    if record["focus"] == "P":
        assert not W and len(U) == 8
        I,J,roots,other,targets = P,Q,Jp,mQ,[x for x,_ in U]
    else:
        assert record["focus"] == "Q" and not U and len(W) == 15
        I,J,roots,other,targets = Q,P,Jq,mP,[y for _,y in W]
    assert prod(roots) == I
    assert construct(roots, record["mask"], record["focus"]) == (r,s)
    B = V+U+W
    places = [-1]+S
    N = len(places)
    def encode(pair):
        x,y = pair
        return A["encode"](x,places) + (A["encode"](y,places) << N)
    columns = list(map(encode,B))
    assert rank(columns,2*N) == len(B)
    for u in basis:
        x = encode(u)
        if rank(columns+[x],2*N) > len(B):
            columns.append(x)
            B.append(u)
    assert n == len(B) == A["rank"](columns)
    restrictions = A["direct_rows"](P,Q,places)
    assert n == 2*N-A["rank"](restrictions)
    assert 2 == 2*N-A["rank"](restrictions+[((1<<N)+1)<<i for i in range(N)])
    assert all((u&x).bit_count() % 2 == 0 for u in restrictions for x in columns)
    R = [pack(vertical_bit(t,x,y) for x,y in B) for t,_ in V]
    assert R == [0,0]
    for t,_ in V:
        local = list(A["local_pairs"](t,P,Q,places))
        assert all(sum(A["symbol"](c,y,p)+A["symbol"](e,x,p)
                       for p,c,e in local) % 2 == 0 for x,y in B)

    # One-conic formula on the pure part. Compute both orders and self-pairings.
    small = [compressed(I,J,alpha,targets,roots,other,S) for alpha in targets]
    block = [d["row"] for d in small]
    m = len(block)
    core_rank = rank(block,m)
    radical = kernel(block,m)
    assert n in (m+2,m+3) and len(radical) == n-m-2
    if n == m+3:
        # A single additional mixed row suffices in the second example.
        mixed, _ = M["row"](P,Q,B,n-1,S)
        assert not mixed % 4 and mixed < 1 << (n-1)
        assert (radical[0] & (mixed >> 2)).bit_count() % 2 == 1
        block = [x+((mixed>>(i+2)&1)<<m) for i,x in enumerate(block)]+[mixed>>2]
    assert rank(block,n-2) == n-2

    # All raw rows again, checking each tangent by reflection and direct lifts.
    rows, digest = R[:],sha256()
    for i in range(2,n):
        bits, trace = M["row"](P,Q,B,i,S,prev["audit"])
        digest.update(C["line"](trace).encode())
        rows.append(bits)
    assert rows == [0,0]+[z<<2 for z in block]
    assert all((x>>i&1)==0 for i,x in enumerate(rows))
    assert all((x>>j^y>>i)&1 == 0 for i,x in enumerate(rows) for j,y in enumerate(rows))
    assert A["rank"](rows) == n-2
    return dict(core=[r,s],PQ=[P,Q], m=[len(Jp),len(Jq)],d=len(T),
                factors_P=list(mP.items()),factors_Q=list(mQ.items()),factors_D=list(mD.items()),
                n=n,v=2,ell=n-2,rho=[len(U),len(W)],classes=B,rows=rows,block=block,
                one_conic=small,side_rank=core_rank,side_radical=radical,
                first_rank=n-2,rank_bound=0,sha2_dimension=n-2,
                restrictions=len(restrictions),sha256_raw_traces=digest.hexdigest())


def main():
    data = json.loads((HERE/"inputs.json").read_bytes())
    cert = certify(data)
    outputs = [evaluate(r) for r in data["records"]]
    print(json.dumps(dict(primes=cert,records=outputs,branches=stats,
                          reflection=prev["totals"]),sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
