# T6: coupled binary valuation layers eliminate every denominator divisible by 64

2026-11-29, informed Driver EM-DVR-DEBB5E, shared nonblind context. Frozen taskbook d84bd940cfb093cdc60e569f15cad58772a51dca:research_tasks/T6_SHAPE_MOMENT_GLOBAL_LOWER_BOUND_20260909.md. Preserve original T6 contributors, including EM-T6SM-B134BD, EM-T6-BFF294 and EM-X6-FB6990. Driver-authored extension, not independent decisive review of own evidence. Previous layer-injectivity result a19c44a5f9a36faac52264b45d668f19f95c9c11:research_notes/driver/2026-11-29_t6_small_prime_high_valuation_signature_injectivity.md establishes v2>=8 vanishing and reports a local a=7 collision; this note eliminates a=7 and a=6 by coupling adjacent layers, without relying on odd-prime filters.

## Proposition

For A,B multisets of positive integer exponents, each mass <=2331, with equal H_j=sum (1-1/d)^j, d=e+1, j=1..6, let z_d be signed denominator multiplicity after common atoms are canceled. Then z_d=0 whenever 64 divides d. No H0 equality or maximal-prime restriction. Exact observer only; no approximate envelope implication.

Proof: inverse binomial gives Delta S_k=Delta H0 in Z, k=1..6. Assume higher binary layers above a have canceled. At top layer a, write d=2^a*m, m odd; multiply each reciprocal identity by 2^(a*k). For any prefix of layers a down to b, its signed sum must vanish modulo 2^((a-b+1)*k), since lower layers have this factor and the integer RHS also does for b>=1. If the prefix above b is admissible, divide its residual by 2^((a-b)*k), negate, and reduce modulo 2^k to obtain the required difference of the b-layer signatures. This is a necessary condition; the next layer may be empty. Each side has its own residual budget; no common atom survives on opposite sides at any layer. Restrict to disjoint top rosters without loss after common cancellation; choose one orientation by global swap symmetry. All subsequent roster lists below use the entire odd cofactor domain (no smoothness or other prime guard).

For a=7, 253 top rosters, 227 signatures, 26 distinct unordered equal-signature pairs, of which six have disjoint support. The six (positive, negative, both residual mass, required next-layer difference) are:
- (1,1,11)/(3,5,5), 670, (0,0,0,0,27,47)
- (1,1,15)/(5,5,7), 158, (0,0,0,8,13,10)
- (1,7,7)/(3,3,9), 414, (0,0,0,8,15,20)
- (1,13)/(5,9), 541, (0,0,0,8,14,27)
- (1,17)/(9,9), 29, (0,0,0,0,4,22)
- (3,15)/(7,11), 29, (0,0,0,8,18,27)
Orientation in this table follows enumeration. The full next-layer roster sizes per side are 43,3,14,25,1,1 respectively. Exact signature differences yield zero feasible pairs even allowing common atoms at layer 6. Hence layer 7 vanishes.

Now a=6: 4979 top rosters, 1529 signatures, 11353 unordered equal-signature distinct pairs, 702 disjoint. At layer 5 there are 411813 rosters and 2048 signatures. Minimize cost independently on each signature, a necessary relaxation for joint disjointness. Only six top pairs permit any such signature match, with 138 feasible signature-pair choices summed over them. Exact expansion of these six into disjoint layer-5 rosters gives 109 prefixes (70,3,22,7,1,6 by top pair order in the execution output). At layer 4, compute exact minimum mass to reach each signature by shortest path on the finite additive residue group, with one edge of cost 16*m-1 and increment (m^(-k) mod 2^k)_k for each odd m<=145. Start at the zero signature. Paths correspond to multiset rosters; positive costs imply Dijkstra computes exact minima, and paths costing >2331 are irrelevant. There are 2048 reachable signatures within budget. None of the 109 prefixes has any pair of affordable layer-4 signatures meeting its required difference, even before requiring disjointness at layer 4. Thus layer 6 vanishes. This concludes the proposition by descent from the previous layer>=8 result. The next layer 5 is NOT eliminated here.

With prior odd-prime and high binary guards, the denominator universe d=2..2332 drops from 2171 to 2144 (27 additional candidates). This is a local necessary elimination, not global T6=2332, Result acceptance, or a completed Task.

## Exact reproducer

The following consolidates the executed integer roster/hash/min-cost algorithms; the observed counts are included as assertions. No floating point or approximate hashing is used. Python tuple equality compares exact full signatures. Sorted multiset recursion is exhaustive and unique; positive costs justify budget pruning. Matching both signatures by target difference preserves every feasible pair. The minimum-cost calculation relaxes disjointness only for exclusion; surviving prefixes are then expanded exactly.

```python
from collections import defaultdict
import heapq
C=2331
mods=tuple(2**k for k in range(1,7))
def roster(a,cap=C):
    ms=list(range(1,(cap+1)//2**a+1,2))
    cs=[2**a*m-1 for m in ms]
    vs=[tuple(pow(m,-k,b) for k,b in enumerate(mods,1)) for m in ms]
    def walk(i,c,r,s):
        yield r,c,s
        for j in range(i,len(ms)):
            d=c+cs[j]
            if d>cap:break
            yield from walk(j,d,r+(ms[j],),tuple((x+y)%b for x,y,b in zip(s,vs[j],mods)))
    yield from walk(0,0,(),(0,)*6)
def groups(a,cap=C):
    G=defaultdict(list)
    for r,c,s in roster(a,cap):G[s].append((r,c))
    return G
def top(a):
    G=groups(a);raw=0;P=[]
    for rr in G.values():
        for i,(r,c) in enumerate(rr):
            for s,d in rr[i+1:]:
                raw+=1
                if set(r).isdisjoint(s):P.append((r,s,C-c,C-d))
    print(a,sum(map(len,G.values())),len(G),raw,len(P))
    return P,(sum(map(len,G.values())),len(G),raw,len(P))
def target(left,right):
    # left and right contain rosters from highest layer downwards;
    # the next layer scale is (2^k)^len(left).
    T=[]
    for k,b in enumerate(mods,1):
        scale=b**len(left);mod=scale*b
        v=sum(b**j*(sum(pow(m,-k,mod) for m in l)-sum(pow(m,-k,mod) for m in r))
              for j,(l,r) in enumerate(zip(left,right)))%mod
        assert v%scale==0
        T.append((-v//scale)%b)
    return tuple(T)
def partner(x,t):return tuple((u-v)%b for u,v,b in zip(x,t,mods))
P7,N7=top(7);assert N7==(253,227,26,6)
for r,s,A,B in P7:
    t=target((r,),(s,));L=groups(6,A);R=groups(6,B)
    print(r,s,A,B,t,sum(map(len,L.values())),sum(map(len,R.values())))
    assert not any(partner(x,t) in R for x in L)
P6,N6=top(6);assert N6==(4979,1529,11353,702)
G=groups(5)
assert (sum(map(len,G.values())),len(G))==(411813,2048)
M={x:min(c for r,c in ls) for x,ls in G.items()}
S=[];N=0
for r,s,A,B in P6:
    t=target((r,),(s,))
    pairs=sum(c<=A and M.get(partner(x,t),C+1)<=B for x,c in M.items())
    if pairs:S.append((r,s,A,B,t));N+=pairs
assert (len(S),N)==(6,138)
E=[]
for r,s,A,B,t in S:
    n=0
    for x,ls in G.items():
        for l,c in ls:
            if c>A:continue
            for q,d in G.get(partner(x,t),[]):
                if d>B or not set(l).isdisjoint(q):continue
                E.append((r,s,l,q,A-c,B-d));n+=1
    print('expand',r,s,n)
assert len(E)==109
ms=list(range(1,(C+1)//16+1,2))
vs=[tuple(pow(m,-k,b) for k,b in enumerate(mods,1)) for m in ms]
cs=[16*m-1 for m in ms]
D={(0,)*6:0};Q=[(0,(0,)*6)]
while Q:
    c,x=heapq.heappop(Q)
    if D[x]!=c:continue
    for v,e in zip(vs,cs):
        d=c+e
        if d>C:break
        y=tuple((u+w)%b for u,w,b in zip(x,v,mods))
        if d<D.get(y,C+1):D[y]=d;heapq.heappush(Q,(d,y))
assert len(D)==2048
for r,s,l,q,A,B in E:
    t=target((r,l),(s,q))
    assert not any(c<=A and D.get(partner(x,t),C+1)<=B for x,c in D.items())
print('all 109 prefixes excluded')
```

The original executed computations used separate scripts for a7 and a6, with per-signature minimum representative rosters and the same modular target rule; both completed. The consolidated reproducer above is equivalent by the displayed identities. No claim of priority, formal proof-checker result or independence of Driver-authored evidence. Continue at layer 5 only after considering the size of the disjoint pair domain and more powerful signature/cost compression.
