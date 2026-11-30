# R903 — Weighted fiber obstruction for a single affine output block

2026-11-30 Asia/Shanghai. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.
Researcher EM-DIRECT-82A007 / TASK_RESEARCH; own session recovery r3-20261130-r903-own-recovery confirms original registration SUCCEEDED, no own runs, execution_authorized=false. RA-708BCC309CE076D8BB599B91 latest checkpoint R902. Original R902 owner read SUCCEEDED, as_of 2026-11-29T23:27:08.812425Z, complete event pages revalidated, empty RUNNING filter; current r3-20261130-r903-running-read initially QUEUED, no new claim or control mutation. Independent portable research only.

## Inputs
Immutable R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02, research_notes/portable_direct/R902_TRUE_STAR_HIGHER_MASKS_AND_AFFINE_LINE_FIBER_OBSTRUCTION.md; R901 exact affine masks and R900 translation correction are used at their original scope. Frozen scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389: P000 V5, signed X6 Cell torsor, centered slice, joint observer contract read. Global entry pair verified at main@a85253df00b4dca32e5ee3804592736a9fb19a84; global P000 V4 projection canonical blob matched, ACTIVE worldview read. Current continuation, research method and portable research rules read. Auxiliary finite-field calculation on a spatial endpoint observer, not a native physical BRC simulation, path provenance quotient, force law or time bridge.

Let V=F_61^3, T(y)=Wy mod 61 for R895 W (see code), and g=(15,34,47). L(x)=g·x. At exact signed coordinate horizon M<=14, define G_k for k=2,3,4 by the true STAR collisions of R902. B_k(r)[L] indicates an edge from x to x+r when L(x)=L. All 26,751,368 oriented, nonzero even L1 differences through 28 regenerated R902's exact masks, not the stronger incorrect arbitrary-translation model. G2/G3/G4 full/partial/empty counts respectively 226712/268/0, 6198/11146/209636, 8/44/226928; eligible difference counts 3044612,17628,52; reversal symmetry and nesting checked.

## 1. A weighted necessary condition for one affine block

Suppose one output of an otherwise arbitrary three-block recoder is affine-linear, x -> n·x+b, with nonzero n in F_61^3. Its 61 symbols require at least 6 bits. In any 17-bit recoder the other two blocks have at most 2^11=2048 joint symbols. This applies to every bit allocation with one affine F_61-valued output, including 5+6+6 and 4+6+7 when the affine block is the 6-bit block. (A 7-bit allocation cannot increase the available remaining product.) Rescaling n and shifting b do not change fibers or equality.

First, if any nonzero r with B4(r) nonempty satisfies n·r=0, the affine block collides at a real G4 edge. This is impossible even regardless of bit budget. Exactly 1038 of the 3783 projective normals fail this condition, including n proportional to g. In particular a pure layer readout L cannot be a valid individual block, nor can any function solely of L: at least one G4 edge lies within a level.

For each remaining n, the affine fiber P_c={x:n·x=c} has 61 vertices at each level L, since g,n are linearly independent. A pair of remaining output symbols must properly color the graph G2 induced by P_c. Every color class is a clique in the complement H2 of G2 restricted to P_c. For each n define the collection Q_n of multisets of levels of every 2- and 3-vertex clique of H2 in a fiber. Include multiplicities, including equal levels. There is no K4 in H2: one may exhaustively check every rooted neighborhood on the 61 levels; the enumeration below yields 66 triangles rooted at the normalized origin (30 with independent differences) and no K4. This reproduces the R901/R902 clique bound; 66*61^2/3=81862 actual triangles globally.

For any nonnegative weights w_L <= 1 satisfying sum_{L in Q} w_L <= 1 for each Q in Q_n, with multiplicity, each color class has weight <=1. Each P_c has total weight 61 sum_L w_L. Consequently its chromatic number satisfies
  chi(G2 restricted P_c) >= ceil(61 sum_L w_L).
If this exceeds 2048, no 17-bit recoder with that affine block exists, regardless of nonlinear dependence of the other two blocks and regardless of G3.

The finite pattern construction is exact: enumerate the 268 incomplete directions r; for each missing level L record the pair (L,L+g·r) for all 62 normals perpendicular to r. For each two distinct missing directions r,s at L, test the edge between x+r and x+s with the mask at L+g·r. A triangle then occurs in every fiber for which n annihilates both r and s. When r,s are independent, their cross product gives the unique projective normal; otherwise use the same 62 normals. A translation in ker g maps between origin points of the same level; when n,g are independent, it can also shift to any desired fiber. Thus the patterns are exhaustive. These are auxiliary affine fibers, not native two-dimensional planes.

## 2. Exact exclusion census

Actual enumeration of all 3783 projective normals gives:
- 1038 fail G4 directly.
- Of the remaining 2745, 1531 have a validated weight certificate with lower bound strictly above 2048.
- 1214 remain unexcluded by these tests. They are NOT feasible constructions.
- Total 2569/3783 excluded (about 67.9%). Smallest certified bound among the 1531 excluded is 2074; largest 3721. All excluded LP certificates used only weights 0,1/2,1. Thus every exclusion is an exact integer inequality, not a numerical LP assertion. The 1214 survivors are not claimed to have exact minimum chromatic number. Smallest lower bound found among them was 1586.
- Independent exact combinatorial certificate generator: construct a bipartite double cover of the level pair graph (including loops), find a maximum matching and its alternating-path vertex cover. For each level take w'_L=2 - indicator(left copy in cover) - indicator(right copy in cover). This satisfies all pair constraints with denominator 2. Repair triangle inequalities by decreasing weights as needed. Check all weights and all pattern inequalities using integers. This separately excludes 1525 of the 2745 G4-allowed normals, leaving 1220 (433 unit repairs in total); 6 additional exclusions by the LP-suggested, exact-verified certificates. Both generators are sufficient certificates, neither asserts the exact chromatic number. Their remaining sets need not be assumed identical merely from counts.

This substantially restricts the single-affine-block route, which R902 did not cover (it excluded two affine blocks). No new 14-step 17-bit full construction, no general 18-bit lower bound. Fixed-map complete encoding remains 17..18 bits. General new W, initial Cell conditioning and entirely nonlinear outputs remain open. Next: on surviving normals exploit G3 within-fiber single-color constraints and G4 across-fiber constraints; or use non-affine partition with the 3 spare 6-bit symbols and evaluate all three true masks. Preserve typed Port/BRC observer, path provenance, TRIADIC_CLOSURE_E and physical time correspondence as open.

## 3. Reproduction
Use the R902 C++ listing at the immutable input above. Immediately before the closing brace of main add:
```cpp
ofstream binary("masks.bin",ios::binary);
binary.write((char*)masks,sizeof masks);
```
Compile with g++ -O3 -std=c++17 on a little-endian host (uint64_t). Run to generate masks.bin. The actual execution used the same R902 mask recursion and symmetry/nesting checks, omitting the now-unneeded line-packing enumeration. Expected mask rows:
```
26751368
2 3044612 226712 268 0 8024
3 17628 6198 11146 209636 13423594
4 52 8 44 226928 13845116
```
Then run the following Python program (numpy, scipy, standard library); the matching portion is exact, LP is used ONLY to find proposed weights and all certificates are independently checked with integers. This is author verification, not independent review.

```python
import numpy as np
from collections import defaultdict, Counter, deque
from itertools import combinations
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
p=61; N=p**3; FULL=(1<<p)-1
m=np.fromfile('masks.bin',dtype='<u8').reshape(3,N)
def vec(r):return (r//p**2,r//p%p,r%p)
def id(v):
    a,b,c=v
    return ((a%p)*p+b%p)*p+c%p
def diff(r,s):return id(tuple(a-b for a,b in zip(vec(r),vec(s))))
def dot(a,b):return sum(x*y for x,y in zip(a,b))%p
def cross(a,b):
    x,y,z=a;u,v,w=b
    return ((y*w-z*v)%p,(z*u-x*w)%p,(x*v-y*u)%p)
def canon(v):
    a=next(x for x in v if x)
    return tuple(x*pow(int(a),-1,p)%p for x in v)
g=(15,34,47); gn=canon(g)
normals=[(1,a,b) for a in range(p) for b in range(p)]+[(0,1,a) for a in range(p)]+[(0,0,1)]
R=[r for r in range(1,N) if int(m[0,r])!=FULL]
rv={r:vec(r) for r in R};rl={r:dot(g,rv[r]) for r in R}
missing={r:FULL^int(m[0,r]) for r in R}
planes={r:[n for n in normals if dot(n,rv[r])==0] for r in R}
assert len(R)==268 and all(len(v)==62 for v in planes.values())
nb=[[r for r in R if missing[r]>>l&1] for l in range(p)]
patterns=defaultdict(set)
for l in range(p):
    for r in nb[l]:
        pair=tuple(sorted((l,(l+rl[r])%p)))
        for n in planes[r]:patterns[n].add(pair)
tri_count=0;q4=0;independent=0
for l in range(p):
    neighbors=nb[l];adj={r:set() for r in neighbors}
    for r,s in combinations(neighbors,2):
        t=diff(s,r)
        if not (missing.get(t,0)>>((l+rl[r])%p)&1):continue
        tri_count+=1;adj[r].add(s);adj[s].add(r)
        pat=tuple(sorted((l,(l+rl[r])%p,(l+rl[s])%p)))
        n=cross(rv[r],rv[s]);ns=[canon(n)] if any(n) else planes[r]
        independent+=bool(any(n))
        for n in ns:patterns[n].add(pat)
    for r in neighbors:
        for s in adj[r]:q4+=len(adj[r]&adj[s])
assert (tri_count,independent,q4)==(66,30,0)
r4=[vec(r) for r in np.flatnonzero(m[2])]
bad4={n for n in normals if any(dot(n,r)==0 for r in r4)}
assert len(bad4)==1038 and gn in bad4
D=1000000;cut=2048;stats=Counter();certs=[];survivors=[]
for n in normals:
    if n in bad4:stats['G4']+=1;continue
    pats=sorted(patterns[n]);rr=[];cc=[];vv=[]
    for j,pat in enumerate(pats):
        for l,c in Counter(pat).items():rr.append(j);cc.append(l);vv.append(c)
    A=csr_matrix((vv,(rr,cc)),shape=(len(pats),p))
    if pats:
        lp=linprog(-np.ones(p),A_ub=A,b_ub=np.ones(len(pats)),bounds=(0,1),method='highs')
        assert lp.success
        w=[max(0,min(D,int(np.floor(x*D+1e-7)))) for x in lp.x]
        for pat in pats:
            while sum(w[l] for l in pat)>D:
                l=max(pat,key=lambda j:w[j]);w[l]-=1
    else:w=[D]*p
    assert all(0<=x<=D for x in w) and all(sum(w[l] for l in pat)<=D for pat in pats)
    lower=(61*sum(w)+D-1)//D
    if lower>cut:
        stats['aggregate']+=1;certs.append((n,w,lower))
    else:stats['survivor']+=1;survivors.append((n,lower))
print(stats)
assert stats=={'G4':1038,'aggregate':1531,'survivor':1214}
assert all(x in (0,D//2,D) for _,w,_ in certs for x in w)
assert min(v for _,_,v in certs)==2074
assert min(v for _,v in survivors)==1586
import json
json.dump({'D':D,'certs':certs,'survivors':survivors,'bad4':sorted(bad4)},open('plane_cert.json','w'),separators=(',',':'))
# Exact bipartite matching -> half-integral cover, followed by triangle repairs.
stats2=Counter();adjust=0
for n in normals:
    if n in bad4:stats2['G4']+=1;continue
    pats=sorted(patterns[n]);adj=[set() for _ in range(p)]
    for pat in pats:
        if len(pat)==2:
            a,b=pat;adj[a].add(b);adj[b].add(a)
    adj=[sorted(a) for a in adj];mr=[-1]*p
    def augment(a,seen):
        for b in adj[a]:
            if b in seen:continue
            seen.add(b)
            if mr[b]<0 or augment(mr[b],seen):mr[b]=a;return True
        return False
    for a in range(p):augment(a,set())
    ml=[-1]*p
    for b,a in enumerate(mr):
        if a>=0:ml[a]=b
    zl={a for a in range(p) if ml[a]<0};zr=set();q=deque(zl)
    while q:
        a=q.popleft()
        for b in adj[a]:
            if ml[a]==b or b in zr:continue
            zr.add(b)
            if mr[b]>=0 and mr[b] not in zl:zl.add(mr[b]);q.append(mr[b])
    w=[2-int(a not in zl)-int(a in zr) for a in range(p)]
    assert all(w[a]+w[b]<=2 for a in range(p) for b in adj[a])
    for pat in pats:
        if len(pat)==3:
            while sum(w[l] for l in pat)>2:
                l=max(pat,key=lambda j:(w[j],pat.count(j),-j));w[l]-=1;adjust+=1
    assert all(0<=x<=2 for x in w) and all(sum(w[l] for l in pat)<=2 for pat in pats)
    lower=(61*sum(w)+1)//2
    stats2['aggregate' if lower>2048 else 'survivor']+=1
print(stats2,'repairs',adjust)
assert stats2=={'G4':1038,'aggregate':1525,'survivor':1220} and adjust==433
```

Reproduction combines two executed Python scripts into a single listing; actual results of both runs recorded above. All weight verification and geometric coverage use exact integers. No solver success flag alone is counted as mathematical evidence.
