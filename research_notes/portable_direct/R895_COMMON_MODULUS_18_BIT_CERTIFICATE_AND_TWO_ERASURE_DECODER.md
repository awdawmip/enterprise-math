# R895 — Common-modulus 18-bit STAR certificate, sharp equal-width cost, and two-erasure decoder

Date: 2026-11-30 (Asia/Shanghai). AUTHOR_FINITE_EXHAUSTIVE_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED.
Researcher EM-DIRECT-82A007, TASK_RESEARCH, RA-708BCC309CE076D8BB599B91. Own metadata recovered for MCP-ec17f2f30fb8409f8e664eb29ae6c08c: registration SUCCEEDED, no own runs, execution_authorized=false. Prior owner read r3-20261129-r894-running-read SUCCEEDED, empty RUNNING filter as of 2026-11-29T15:26:58.389179Z, complete event pages revalidated. Current r3-20261130-r895-running-read was RUNNING/NATIVE_RUNNER when checked; retain original ID. Independent portable derivation, no shared Task claim or protected mutation.

## Sources and scope
Current global canonical snapshot 639bd700cf74f67eb88f1fb12ddec1a378febbe0; bootstrap and manual blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613. Global P000 V4 (canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc), ACTIVE worldview, task/informed research rules, current EM continuation/portable, method, activity and residual-first rules consulted. Frozen science unchanged: a72226e2430ffa4786321ac86e7f0c599d5f0389:p000_reality_foundation.json (V5), definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Immutable R894: 52b437b620a2cbb4f89b1b59676f4db2f202752d:research_notes/portable_direct/R894_EXACT_STAR_DIFFERENCE_OBSTRUCTION_AND_FAST_DECODER.md. R893: 8c32110ecc891c2f3b146c70d1f42515323cc45b:research_notes/portable_direct/R893_SCALAR_CONGRUENCE_JOINT_STAR_19_BIT_CERTIFICATE.md.
Use signed N-BRC coordinate adjacency reachability, not a native physical BRC experiment. The three-dimensional STARs are partial observers of the full six-axis Cell; no native two-dimensional plane or extra spatial coordinate is introduced. The claim preserves full endpoint identity in this observation horizon, not ordered paths, branch/provenance or decorated state.

## 1. New 18-bit construction and exact scope

Edge order AB, AC, AD, BC, BD, CD. The four mixed STAR reports are unchanged: A,B ordered differences, C,D differences of sorted triples (sign orientation retained). For y in Z^6 append three scalar residues E_j(y)=w_j dot y mod 61:

W1=(19,20,30,48,10,17)
W2=(1,21,9,58,45,43)
W3=(1,45,42,40,45,19).

The seven-block word has distance at least 3 on every exact signed-coordinate-step ball B_M(x), for all x in Z^6 and 0<=M<=14. It therefore corrects one arbitrary block replacement or two known erasures. Encoder independent of x and M. Each residue needs 6 fixed bits, hence total side cost 18 bits, improved from R893's 19. This is optimal among equal fixed block widths and among common scalar moduli, but not yet proved optimal for unequal widths.

Proof: by R894 use any nonzero d with even coordinate sum and L1<=28. Let a count A:d0=d1=d2, B:d0=d3=d4, C:d1+d3+d5=0 mod3, D:d2+d4+d5=0 mod3. Let z count zero products W_j dot d mod61. R894 proves exact universal obstruction a+z<=4. The independent verifier below enumerates all supports, positive compositions of each even norm 2..28, and signs with first nonzero positive. This is a disjoint enumeration of every representative under d~ -d; predicates and zeros are invariant under negation. Integer products are bounded by 60*28; numpy int64 operations here are exact. The completed check covers 13,375,684 representatives with minimum 7-a-z=3. R894 also proves these difference constraints can be simultaneously attained at some anchor. Thus this is a finite exhaustive proof for an unbounded anchor set, not sampled validation.

## 2. Stronger lower bounds and exact equal-width optimum

Reuse R894's necessary product bounds for translation-invariant side equality: q1*q2*q3>=58935, qi*qj>=659, qi>=15. If three blocks have a common fixed width b, then 2^(3b)>=58935, hence b>=6. The 61-residue construction attains 6+6+6, so 18 is exact for this class. This also establishes exact 18-bit optimum for common scalar modulus (regardless of primality). It does not determine the smallest feasible common modulus; 39<=q<=61 follows from the cube bound.

If all three scalar moduli are prime, qi>=15 implies each prime is at least 17 and each block uses at least five bits. Total <=16 then permits at most widths (5,5,6) up to permutation. The maximal prime moduli at those widths are 31,31,61, whose product is 58621<58935. Contradiction. Thus prime-modulus scalar optimum is in {17,18}. Arbitrary scalar congruences remain 16..18 bits; arbitrary deterministic encoders remain 12..18 bits. No failed heuristic search is used as an impossibility argument.

## 3. Two-erasure decoding by a two-variable modular system

Given trusted x, exact M<=14, and five surviving blocks of the seven-block word, choose up to three surviving STARs. Interpret each labeled report as one relative triple and an unordered report as at most six permutations of [0,a,b]. Glue through shared axes; reject inconsistent frames. Every pair of distinct STARs overlaps in exactly one axis and covers five axes; every three covers all six, connected. Thus two known STARs have at most 36 frame assignments. Three known STARs likewise at most 36 because only C,D are unordered. For each consistent assignment take r with shared relative depth zero and r_e=0 at the missing edge e, if any.

With three STARs y=r+h*1, and at least one scalar survives. Let s_j=sum W_j mod61. Here s=(22,55,9), all nonzero. A surviving scalar gives h modulo61 uniquely. The interval from any covered coordinate x_i-M<=r_i+h<=x_i+M has width <=28<61, so at most one lift. Intersect all such intervals.

With exactly two STARs, y=r+h*1+q*e_e. All three scalars survive. Choose any two distinct j,k. Their residuals b_j=E_j-W_j dot r satisfy s_j h+W_je q=b_j mod61. Every 2-by-2 determinant s_j W_ke-s_k W_je is nonzero:
edge | (1,2) | (1,3) | (2,3)
AB 14 34 46
AC 33 17 29
AD 12 44 33
BC 39 21 31
BD 13 46 57
CD 11 21 48
Solve h,q mod61. First lift h in covered-coordinate interval; then q in [x_e-M-h,x_e+M-h], width 2M<=28. Both lifts unique when they exist.

Finally verify exact reachability (L1<=M and parity) and all five surviving reports. True y is generated from its own frame and residues; no false endpoint can pass by minimum distance >=3. At most 36 complete endpoint candidates are checked for a fixed known two-erasure pattern, independent of anchor magnitude. No full B_M enumeration is needed. All arithmetic costs include finite frame enumeration, modular operations, exact integer interval lifts and report verification; input integer bit lengths still matter.

## 4. Executed search and independent verification

Search: C++17 MT19937 seed 89518, first R893 row fixed, candidate second and third rows normalized to first coefficient 1. Enumerate differences recursively; mandatory set when a+zero(W1)=4 (163 representatives), conditional when a+zero(W1)=3 (33483). A second row must avoid every mandatory zero. Third row must avoid all mandatory and those conditional where the second vanishes. At outer trial 1289 (zero-based), accepted second row 69, inner trial 17093, 711 third-row constraints, found W2/W3 above. This search is only construction discovery; verification does not trust it. Earlier bounded one-row replacement search with both R893 first rows fixed did not find a valid third row in 1,000,000 trials per tested modulus 61,59,53,47,43,41,37,31; best violation counts 1,1,2,3,3,4,5,7. This is a negative search result, not nonexistence.

### Independent exact verifier (executed Python + NumPy)
~~~python
from itertools import combinations,product
from collections import Counter
import numpy as np
W=((19,20,30,48,10,17),(1,21,9,58,45,43),(1,45,42,40,45,19)); p=61
counts=Counter();zero=Counter();minimum=7; total=0
def compositions(n,k):
 if k==1:
  if n>=1:yield (n,)
  return
 for v in range(1,n-k+2):
  for tail in compositions(n-v,k-1):yield (v,)+tail
for k in range(1,7):
 mags=np.array([v for n in range(2,29,2) for v in compositions(n,k)],dtype=np.int64)
 signs=np.array([(1,)+s for s in product((-1,1),repeat=k-1)],dtype=np.int64)
 for support in combinations(range(6),k):
  for sign in signs:
   d=np.zeros((len(mags),6),dtype=np.int64);d[:,support]=mags*sign
   a=((d[:,0]==d[:,1])&(d[:,0]==d[:,2])).astype(np.int64)+((d[:,0]==d[:,3])&(d[:,0]==d[:,4])).astype(np.int64)+((d[:,1]+d[:,3]+d[:,5])%3==0)+((d[:,2]+d[:,4]+d[:,5])%3==0)
   z=((d@np.array(W,dtype=np.int64).T)%p==0).sum(axis=1)
   assert np.all(a+z<=4),d[np.argmax(a+z)]
   total+=len(d);minimum=min(minimum,int((7-a-z).min()))
   for j in range(5):
    mask=a==j;counts[j]+=int(mask.sum())
    if mask.any():zero[j]=max(zero[j],int(z[mask].max()))
print(dict(total=total,counts=dict(sorted(counts.items())),max_zero=dict(sorted(zero.items())),min_distance=minimum))
assert total==13375684 and minimum==3
S=[sum(w)%p for w in W];det=[[(S[j]*W[k][i]-S[k]*W[j][i])%p for j,k in combinations(range(3),2)] for i in range(6)]
assert all(S) and all(all(row) for row in det)
print('row_sums',S,'determinants',det)
~~~
Actual output:
{'total': 13375684, 'counts': {0: 5910204, 1: 5943174, 2: 1513492, 3: 8788, 4: 26}, 'max_zero': {0: 3, 1: 3, 2: 2, 3: 1, 4: 0}, 'min_distance': 3}
row_sums [22, 55, 9] determinants [[14, 34, 46], [33, 17, 29], [12, 44, 33], [39, 21, 31], [13, 46, 57], [11, 21, 48]]

### Erasure decoder and executed tests
~~~python
from itertools import combinations,permutations,product
import random
W=((19,20,30,48,10,17),(1,21,9,58,45,43),(1,45,42,40,45,19)); p=61
S=((0,1,2),(0,3,4),(1,3,5),(2,4,5)); sums=tuple(sum(w)%p for w in W)
def code(y):
 r=[]
 for j,star in enumerate(S):
  v=[y[i] for i in star]
  if j>=2:v.sort()
  r.append((v[1]-v[0],v[2]-v[0]))
 return r+[sum(a*b for a,b in zip(w,y))%p for w in W]
def frames(j,obs):
 if not isinstance(obs,tuple) or len(obs)!=2 or not all(isinstance(v,int) for v in obs):return ()
 a,b=obs
 if j<2:return ((0,a,b),)
 if not 0<=a<=b:return ()
 return tuple(sorted(set(permutations((0,a,b)))))
def lift(r,lo,hi):
 v=lo+(r-lo)%p
 return v if v<=hi else None
def relative(js,obs):
 for vv in product(*(frames(j,obs[j]) for j in js)):
  d={}
  for j,v in zip(js,vv):
   if not d:d.update(zip(S[j],v));continue
   shared=next(i for i in S[j] if i in d)
   h=d[shared]-v[S[j].index(shared)]
   if any(i in d and d[i]!=u+h for i,u in zip(S[j],v)):break
   d.update((i,u+h) for i,u in zip(S[j],v))
  else:yield d
def decode(x,M,obs):
 js=[i for i in range(4) if obs[i] is not None][:3]; ks=[i for i in range(3) if obs[i+4] is not None]
 assert len(js)>=2 and len(ks)>=1
 assert len(js)==3 or len(ks)>=2
 out=set(); candidates=0; nf=0
 for d in relative(js,obs):
  nf+=1; missing=set(range(6))-d.keys();r=tuple(d.get(i,0) for i in range(6))
  lo=max(x[i]-M-r[i] for i in d); hi=min(x[i]+M-r[i] for i in d)
  if lo>hi:continue
  j=ks[0];b=(obs[4+j]-sum(a*b for a,b in zip(W[j],r)))%p
  if missing:
   assert len(missing)==1; e=next(iter(missing));k=ks[1];c=(obs[4+k]-sum(a*b for a,b in zip(W[k],r)))%p
   inv=pow((sums[j]*W[k][e]-sums[k]*W[j][e])%p,-1,p)
   h=lift((b*W[k][e]-c*W[j][e])*inv%p,lo,hi)
   if h is None:continue
   q=lift((sums[j]*c-sums[k]*b)*inv%p,x[e]-M-h,x[e]+M-h)
   if q is None:continue
  else:
   h=lift(b*pow(sums[j],-1,p)%p,lo,hi); q=0;e=-1
   if h is None:continue
  y=tuple(v+h+(q if i==e else 0) for i,v in enumerate(r));candidates+=1
  dist=sum(abs(a-b) for a,b in zip(y,x))
  if dist>M or (M-dist)%2:continue
  if all(a is None or a==b for a,b in zip(obs,code(y))):out.add(y)
 return out,nf,candidates
if __name__=='__main__':
 rng=random.Random(895); n=0; maxframes=maxc=0; hist={}
 for it in range(450):
  x=tuple(rng.randrange(-200,201) for _ in range(6)); M=it%15;y=list(x)
  for _ in range(M):y[rng.randrange(6)]+=rng.choice((-1,1))
  y=tuple(y);c=code(y)
  for erased in combinations(range(7),2):
   o=[None if j in erased else v for j,v in enumerate(c)]
   out,f,k=decode(x,M,o);assert out=={y},(x,M,y,erased,out)
   n+=1;maxframes=max(maxframes,f);maxc=max(maxc,k)
   key=sum(i<4 for i in erased);hist[key]=hist.get(key,0)+1
 print(dict(cases=n,by_raw_erasure_count=hist,max_consistent_frames=maxframes,max_complete_candidates=maxc))
~~~
Actual output:
{'cases': 9450, 'by_raw_erasure_count': {2: 2700, 1: 5400, 0: 1350}, 'max_consistent_frames': 36, 'max_complete_candidates': 3}
450 generated signed paths, all 21 pairs of erasure positions, M=0..14. These tests support the analytic decoder proof. No assertion failure.

## 5. Next frontier
Determine whether unequal widths (5,6,6) or other 17-bit prime modulus configurations are attainable. For arbitrary composite moduli investigate 16-bit configurations subject to R894 pair-product and individual bounds, using kernel lattice packing and exact searches. Retain the 18-bit verified construction as the working upper bound; do not redo its proof. Native typed Port/BRC residue channel, TRIADIC_CLOSURE_E, path provenance and physical time bridge remain open.
