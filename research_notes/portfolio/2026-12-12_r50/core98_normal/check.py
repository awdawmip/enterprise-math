"""P11 local-label, restricted-matrix and finite linear-map checks."""
from collections import Counter
from hashlib import sha256
import json
from math import gcd
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("run without -O")
OLD = Path(__file__).resolve().parent.parent/"core98"/"census.py"
if sha256(OLD.read_bytes()).hexdigest() != "4dbd23594c3b097854edcfbf7a758878a518a2c77494f85f667008cbf244b400":
    raise ValueError("different vertical computation")
C = runpy.run_path(str(OLD))
pack,rank,kernel,nonresidue = (C[k] for k in ("pack","rank","kernel","nonsquare"))


def parity(x,y):
    return (x&y).bit_count() % 2


def transpose(rows,n):
    return [pack(u >> j for u in rows) for j in range(n)]


def projected(matrix,basis):
    return [pack(parity(x,pack(parity(y,z) for z in matrix)) for y in basis) for x in basis]


def local_labels():
    checks, pairs, lifts = 0,0,0
    for p in range(3,102,2):
        if C["factors"](p) != ((p,1),):
            continue
        checks += 1
        freq = Counter()
        for r in range(p):
            for s in range(p):
                if r == s == 0:
                    continue
                a,b = r*r-s*s,2*r*s
                tags = [a%p==0,b%p==0,(a+b)%p==0,(a-b)%p==0]
                assert sum(tags) <= 1
                for j,t in enumerate(tags):
                    freq[j] += int(t)
                pairs += 1
        expected = 2*(p-1)
        assert freq[0] == freq[1] == expected
        assert freq[2] == freq[3] == (expected if p%8 in (1,7) else 0)
        for sign in (-1,1):
            for r in range(p):
                if (r*r+2*sign*r-1) % p == 0:
                    assert sum((z*z+2*sign*z-1) % (p*p) == 0
                               for z in (r+k*p for k in range(p))) == 1
                    lifts += 1
    return dict(primes=checks,pairs=pairs,lifted_roots=lifts)


def finite_cores():
    digest = sha256()
    count = Counter()
    for r in range(2,97):
        for s in range(1,r):
            if (r,s) in C["EXCLUDED"] or gcd(r,s) != 1 or (r-s)%2 == 0:
                continue
            C["require_core"](r,s)
            a,b = r*r-s*s,2*r*s
            P,Q = a+b,abs(a-b)
            ma,mb,mp,mq = (dict(C["factors"](x)) for x in (a,b,P,Q))
            A0,B0 = list(ma),[p for p in mb if p != 2]
            C0,F0 = [[p for p in mp|mq if p%8 == j] for j in (1,7)]
            all_primes = A0+B0+C0+F0
            assert len(all_primes) == len(set(all_primes))
            BB = C["selmer_basis"](P,Q,A0+B0,mp,mq)[0]
            n,v = len(BB),sum(x==y for x,y in BB)
            sigma = [p for p,h in C["factors"](P+Q) if p!=2 or h>=3]
            def old(x,y):
                return len(C["negative_places"](x,y,y,sigma,mp,mq)) % 2
            h = rank([pack(old(x,y) for y,_ in BB[:v]) for x,_ in BB[:v]],v)
            count["cores"] += 1
            count["a_lt_b"] += a < b
            count["v2D_ge5"] += (P*P-Q*Q)%32 == 0
            for limit in (0,1,2):
                def included(p):
                    return limit == 0 or (p <= 19 if limit == 1 else 5 <= p <= 97)
                A,B,J,F = [[p for p in L if included(p)] for L in (A0,B0,C0,F0)]
                D = A+B
                Z = len(D)-len(J)
                T = sum(not included(p) for p in all_primes)
                T += sum((mp|mq)[p]>=2 for p in F)
                L = [pack(nonresidue(x,p) for x in D) for p in J]
                K = kernel(L,len(D))
                alpha = len(J)-rank(L,len(D))
                U = [pack(nonresidue(q,p) for q in B) for p in A]
                Y = [pack(nonresidue(q,p) for q in D) for p in F]
                e = pack(p%4==3 for p in A)
                H = [row<<len(A) for row in U]+transpose(U,len(B))
                for row in [e]+Y:
                    for i in range(len(H)):
                        if row >> i & 1:
                            H[i] ^= row
                HK = projected(H,K)
                beta = len(K)-rank(HK,len(K))
                assert n-v <= alpha+T
                assert n <= Z+2+2*alpha+3*T
                assert h >= Z+alpha-beta-3*T
                Kp = kernel(L+[pack(nonresidue(x,p) for x in D)
                               for p in C0 if p not in J],len(D))
                blocks = [C["product"](x,D) for x in Kp]
                true_block = [pack(old(x,y) for y in blocks) for x in blocks]
                # Check the entrywise formula with exact prime multiplicities.
                changes = [p for p in F0 if ((mp|mq)[p] % 2) != int(p in F)]
                for p in changes:
                    y = pack(nonresidue(x,p) for x in D)
                    for i in range(len(H)):
                        if y >> i & 1:
                            H[i] ^= y
                assert projected(H,Kp) == true_block
                count["windows"] += 1
                count["places_corrected"] += len(changes)
                count["restricted_entries"] += len(Kp)**2
                digest.update(C["line"]([r,s,limit,n,v,h,alpha,beta,T,Z,true_block]).encode())
    return dict(counts=count,sha256_jsonl=digest.hexdigest())


def random_matrices():
    # Exhaust all full-row-rank J_A,J_B and all additive offsets on K
    # when A,B <= 2 and 1 <= C <= min(A,B).
    totals = Counter()
    for a in (1,2):
        for b in (1,2):
            n = a+b
            for c in range(1,min(a,b)+1):
                for u in range(1 << (c*n)):
                    J = [(u >> (n*i)) % (1 << n) for i in range(c)]
                    if rank([x % (1 << a) for x in J],a) < c:
                        continue
                    if rank([x >> a for x in J],b) < c:
                        continue
                    totals["J"] += 1
                    K = kernel(J,n)
                    d = len(K)
                    assert d == n-c
                    sweep = []
                    for t in range(1 << (a*b)):
                        U = [(t >> (b*i)) % (1 << b) for i in range(a)]
                        rows = [x << a for x in U]+transpose(U,b)
                        sweep.append(projected(rows,K))
                    # Bound the expected radical size, keeping powers of two integral.
                    for y in range(1 << (d*d)):
                        offset = [(y >> (d*i)) % (1 << d) for i in range(d)]
                        weight = sum(1 << (d-rank([x^w for x,w in zip(t,offset)],d)) for t in sweep)
                        assert weight*(1 << n) <= len(sweep)*(
                            3*(1 << n)+(1 << (2*a-c))+(1 << (2*b-c)))
                        totals["offsets"] += 1
                        totals["matrices"] += len(sweep)
    return totals


if __name__ == "__main__":
    print(json.dumps(dict(labels=local_labels(),finite=finite_cores(),matrix=random_matrices()),
                     sort_keys=True, indent=2))
