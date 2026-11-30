# R904 — Non-affine transversal fibers with exactly 26 aggregate classes and the remaining small-block graph

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.
Researcher EM-DIRECT-82A007 / TASK_RESEARCH; RA-708BCC309CE076D8BB599B91. Own recovery r3-20261130-r904-own-recovery returned original registration SUCCEEDED, no own runs, execution_authorized=false. R903 owner read SUCCEEDED; fresh r3-20261130-r904-running-read SUCCEEDED with empty RUNNING filter at 2026-11-30T01:25:03.714358Z, Source 267f0d1b42508852ef3030bec0b1d30649524069. Independent portable research, no claim or shared Task mutation.

## Inputs and scientific scope

Frozen scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389 (P000 V5, signed X6 torsor, centered three-axis slice, joint observer); generated foundation startup file returned 404, constituent inputs read. Global entry pair verified by immutable main@1015ebf065d8f8276fdca6af21dda170afa6e56b (both blobs matched), global P000 V4, ACTIVE worldview, current research method/continuation/portable protocols read. Exact prior R903@b7a1d02e038e4f1ec9ca8ac17e564d00ccef1995, R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02. The auxiliary finite-field calculation concerns signed-coordinate endpoint recovery with four mixed STAR observers, not native typed Port/BRC dynamics, time, path provenance or TRIADIC_CLOSURE_E. No change to scientific pins or protected worldview.

Let p=61, V=F_p^3, T(y)=Wy with R895 W, g=(15,34,47), L(x)=g*x. Reuse true masks B_k(r)[L] for G_k (k=2,3,4) from R902: an edge is an actually realizable pair of distinct endpoints with at least k equal STARs at M<=14. The exact R902 difference enumeration was rerun: 26,751,368 oriented nonzero even-L1 differences through 28, eligible counts 3,044,612 / 17,628 / 52, full/partial/empty direction counts 226712/268/0, 6198/11146/209636, 8/44/226928. Reversal and nesting assertions passed.

## 1. New non-affine fiber construction

Choose one point S_l in each level l, g*S_l=l. Every x in V decomposes uniquely as x=S_l+h, h in ker(g). Since g_3=47 is invertible, the two coordinates u=h_1, v=h_2 are independent coordinates for ker(g). Define retained six-bit outputs U(x)=u and V(x)=v. Their joint fibers are translates by ker(g) of the 61-point transversal {S_l}. Unlike the affine-line fibers obstructed by R902, these need not be affine.

For i<j let D_ij be all r with g*r=j-i and B_2(r)[i]=0. For each G4 edge direction r' from level i to j, forbid r_1=r'_1 and r_2=r'_2 when choosing the section difference r=S_j-S_i; this ensures neither retained single output collides on ANY G4 edge between these levels. For i=j the relevant G4 directions all have nonzero first and second coordinates. For all level pairs additionally require B_3(S_j-S_i)[i]=0, which ensures the retained pair distinguishes G3 edges. These conditions suffice by translation in ker(g), not arbitrary translation.

A same-group fold of levels is allowed when all its pairwise section differences are in D_ij after the G4 filter. An exact search found 1,037 eligible level pairs, 22 liftable triples (one displacement pair per triple) and a maximum of 9 disjoint triples. The global G2-complement no-K4 theorem of R901/R903 bounds every same-group fold by size 3. If t<=9 triples and c classes cover 61 levels, 61<=2c+t, so c>=26. The bound applies to this transversal class with retained coordinate outputs and G4 compatibility, not unrestricted codes.

We found 156 packings of 9 disjoint triples; every one admitted a perfect matching on its remaining 34 levels (one computed matching per packing). A deterministic seeded greedy placement of group translations, with exact pairwise checks, produced a section and partition with 9 triples and 17 pairs, 26 classes. The explicit witness below is independent of the search heuristic. Thus 26 is the exact minimum aggregate classes for this restricted transversal folding problem with both retained single G4 and retained-pair G3 conditions. The first proposed construction used 30 pairs and one singleton (31 classes), then the triple packing reduced it to 26, leaving six of 32 small-block symbols unused at each retained pair fiber.

The 26 class label alone is NOT a legal third block (e.g. G4 edges within a level). It gives a proper aggregate G2 triple coloring, correct G3 projection (U,V), and correct G4 projections U and V. No claim of complete 17-bit correction.

## 2. Exact remaining quotient coloring

Keep the found section and grouping j(l). Seek a small output f(x)=c(j(l),u,v) constant on every prescribed fold class. All remaining constraints reduce exactly to proper coloring of a graph Q on 26*p^2=96,746 vertices (j,u,v).

For an oriented true G_k edge x -> x+r at level l, put h=l+g*r, du=r_1-S_h,1+S_l,1, dv=r_2-S_h,2+S_l,2 modulo p. Add translation-invariant edge pattern (j(l),j(h),du,dv) iff:
- k=2 and du=dv=0 (aggregate injectivity);
- k=3 and at least one of du,dv is zero (small+one retained projection);
- k=4 (small block alone).

All patterns act at every u,v by exact ker(g) translation symmetry. G3 retained pair and G4 retained singles already verified; hence a 32-coloring of Q is necessary and sufficient for completing this particular section and prescribed folding to a 5+6+6-bit code. The actual quotient has 12,670 distinct oriented patterns (including all 650 ordered distinct-group edges at du=dv=0); 23,572,535 undirected edges; no loops; reversal checked. In particular, every retained-pair fiber requires 26 distinct small colors. Counts: 13,342 oriented G3 witnesses with at least one retained equality, 664 oriented G4 witnesses. The graph is stored implicitly by 12,670 patterns instead of enumerating its 23 million edges. The original 226,981 residue points have been reduced to 96,746 quotient vertices. No proper 32-coloring found or general impossibility proved in this turn.

Next: solve or bound Q's 32-colorability using its exact translation patterns, or search section/partition jointly with the small-block constraints. The unrestricted fixed-map optimum remains 17..18 bits. General W and initial-Cell-conditioned coding also remain open.

## 3. Reproduction / exact certificate

Regenerate masks.bin from the R902 C++ listing (immutable source above): insert the following before the final brace of main, compile g++ -O3 -std=c++17, execute on a little-endian uint64_t host. The actual run omitted only the unrelated affine-line packing output.
```cpp
ofstream binary("masks.bin",ios::binary);
binary.write((char*)masks,sizeof masks);
```
Then run this Python verifier (numpy, networkx, standard library). It uses the explicit fixed section instead of relying on the successful randomized search. The maximum set packing is complete by the include/exclude recurrence. R901/R903 no-K4 can also be verified from these masks with the normalized-root triangle method in R903.
```python
import numpy as np, networkx as nx
from itertools import combinations, permutations
from collections import defaultdict, Counter
from functools import lru_cache
p=61; N=p**3; FULL=(1<<p)-1
m=np.fromfile('masks.bin',dtype='<u8').reshape(3,N)
def vec(r):return (r//p**2,r//p%p,r%p)
def rid(x):return ((int(x[0])%p)*p+int(x[1])%p)*p+int(x[2])%p
def lev(x):return sum(a*b for a,b in zip((15,34,47),x))%p
def sub(x,y):return tuple((a-b)%p for a,b in zip(x,y))
fa=[[set() for j in range(p)] for i in range(p)]
fb=[[set() for j in range(p)] for i in range(p)]
for rr in np.flatnonzero(m[2]):
    r=vec(int(rr));l=lev(r);b=int(m[2,rr])
    for i in range(p):
        if b>>i&1:
            j=(i+l)%p;fa[i][j].add(r[0]);fb[i][j].add(r[1])
assert all(0 not in fa[i][i] and 0 not in fb[i][i] for i in range(p))
D=defaultdict(list)
for rr in range(1,N):
    b=FULL^int(m[0,rr])
    if not b:continue
    r=vec(rr)
    for i in range(p):
        j=(i+lev(r))%p
        if i<j and b>>i&1 and r[0] not in fa[i][j] and r[1] not in fb[i][j]:
            D[i,j].append(r)
assert len(D)==1037
tri={}
for i,j,k in combinations(range(p),3):
    if not all(e in D for e in [(i,j),(i,k),(j,k)]):continue
    opts=[(r,t) for r in D[i,j] for t in D[i,k] if sub(t,r) in D[j,k]]
    if opts:tri[i,j,k]=opts
assert len(tri)==sum(map(len,tri.values()))==22
keys=list(tri);ms=[sum(1<<i for i in t) for t in keys]
@lru_cache(None)
def pack(k,used):
    if k==len(keys):return 0
    a=pack(k+1,used)
    if not ms[k]&used:a=max(a,1+pack(k+1,used|ms[k]))
    return a
assert pack(0,0)==9
opts9=[]
def enum(k,used,chosen):
    if len(chosen)==9:opts9.append(tuple(chosen));return
    if len(keys)-k+len(chosen)<9:return
    for h in range(k,len(keys)):
        if not used&ms[h]:enum(h+1,used|ms[h],chosen+[h])
enum(0,0,[])
assert len(opts9)==156
G=nx.Graph();G.add_nodes_from(range(p));G.add_edges_from(D)
for ix in opts9:
    used={i for h in ix for i in keys[h]}
    assert len(nx.max_weight_matching(G.subgraph(set(range(p))-used),maxcardinality=True))==17
S=[(23,52,42),(7,30,28),(41,47,49),(25,29,36),(8,14,51),(45,35,37),(56,16,20),(2,21,57),(6,40,42),(18,28,30),(13,34,13),(28,48,2),(16,47,52),(9,42,41),(29,32,25),(5,53,11),(37,26,45),(15,24,47),(58,8,28),(39,46,4),(52,58,47),(49,5,37),(27,29,15),(43,49,24),(50,50,60),(26,7,30),(1,2,52),(35,17,42),(18,26,2),(60,3,39),(36,5,5),(20,58,25),(22,53,28),(3,6,59),(33,43,11),(54,30,28),(13,6,39),(57,39,5),(39,44,37),(23,32,56),(33,33,56),(9,28,5),(43,10,2),(24,24,33),(42,27,29),(43,35,32),(28,6,50),(14,41,11),(26,41,2),(58,38,42),(35,11,4),(38,14,58),(3,28,37),(45,10,60),(41,19,47),(18,46,53),(24,17,2),(35,59,46),(55,34,11),(17,43,40),(27,56,43)]
groups=[(0,30),(1,11,21),(2,45),(3,49),(4,14,24),(5,15,56),(6,47,57),(7,20,40),(8,58),(9,19,29),(10,53),(12,55),(13,36),(16,51),(17,34),(18,28,38),(22,48),(23,33,43),(25,60),(26,39),(27,37),(31,44),(32,42,52),(35,50),(41,54),(46,59)]
assert sorted(i for t in groups for i in t)==list(range(p))
assert Counter(map(len,groups))=={2:17,3:9}
assert all(lev(x)==i for i,x in enumerate(S))
for i,j in combinations(range(p),2):
    r=sub(S[j],S[i])
    assert r[0] not in fa[i][j] and r[1] not in fb[i][j]
    assert not (int(m[1,rid(r)])>>i&1)
for t in groups:
    for i,j in combinations(t,2):
        assert sub(S[j],S[i]) in D[i,j]
group={l:j for j,t in enumerate(groups) for l in t}
patterns=set();counts=Counter()
for k in [1,2]:
    for r0 in np.flatnonzero(m[k]):
        r=vec(int(r0));b=int(m[k,r0]);dl=lev(r)
        while b:
            bit=b&-b;l=bit.bit_length()-1;b^=bit;h=(l+dl)%p
            du=(r[0]-S[h][0]+S[l][0])%p
            dv=(r[1]-S[h][1]+S[l][1])%p
            if k==1 and du and dv:continue
            patterns.add((group[l],group[h],du,dv));counts[k]+=1
for l,h in permutations(range(p),2):
    if int(m[0,rid(sub(S[h],S[l]))])>>l&1:
        patterns.add((group[l],group[h],0,0))
assert counts=={1:13342,2:664}
assert len(patterns)==12670
assert all((j,i,-a%p,-b%p) in patterns for i,j,a,b in patterns)
assert not any(i==j and a==b==0 for i,j,a,b in patterns)
assert sum(a==b==0 for i,j,a,b in patterns)==650
assert len(patterns)*p*p//2==23572535
print('verified',len(groups),len(patterns),len(groups)*p*p)
# Write exact compact Q input for subsequent solver.
import json
json.dump({'p':p,'section':S,'groups':groups,'patterns':sorted(patterns)},open('r904_quotient.json','w'))
```

Search and verification were author computations using exact integer masks. The explicit witness, pairwise checks, set packing and quotient construction are the reusable evidence. No independent review or formal Result freeze.
