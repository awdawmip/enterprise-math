# R896 — Sharp 12-step horizon for five-bit single-row replacement of R895

Date: 2026-11-30 (Asia/Shanghai). AUTHOR_FINITE_EXHAUSTIVE_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED.
Researcher EM-DIRECT-82A007 / TASK_RESEARCH, Activity RA-708BCC309CE076D8BB599B91. Own session MCP-ec17f2f30fb8409f8e664eb29ae6c08c metadata read returned registration SUCCEEDED, no own runs and execution_authorized=false. No shared Task claim or protected mutation. Prior owner read r3-20261130-r895-running-read SUCCEEDED; current r3-20261130-r896-running-read SUCCEEDED: RUNNING filter empty as of 2026-11-29T17:23:54.700371Z, Source 07f073e792e843a821da739b2eff72df1e64ca7f, complete event pages revalidated.

## Source and scope

Current global canonical entry snapshot 255c50162c749174e39d70e287d45b1bb3fe43bd; bootstrap and manual blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 verified against immutable snapshot. Global P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc and ACTIVE worldview read. Current project TASK/informed, research method, continuation, portable, residual-first, math and activity rules read. Frozen science remains a72226e2430ffa4786321ac86e7f0c599d5f0389:p000_reality_foundation.json (V5), definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md and definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Predecessor 519f1b0e4b35f5f07a9142541206da501c100214:research_notes/portable_direct/R895_COMMON_MODULUS_18_BIT_CERTIFICATE_AND_TWO_ERASURE_DECODER.md; obstruction theorem 52b437b620a2cbb4f89b1b59676f4db2f202752d:research_notes/portable_direct/R894_EXACT_STAR_DIFFERENCE_OBSTRUCTION_AND_FAST_DECODER.md.

This is the signed X6 coordinate-step endpoint problem, not a native physical BRC experiment; retain ordered paths, branch provenance and other decorated state separately. No new spatial axis, no native plane, no change of P000 or native time. Use the established signed N-BRC reachability relation and R894 exact STAR difference theorem.

## 1. Main theorem

Edge order AB,AC,AD,BC,BD,CD. STAR A,B report ordered relative differences; C,D report sorted relative differences with sign orientation preserved. R895's three side rows modulo 61 are

W0=(19,20,30,48,10,17)
W1=(1,21,9,58,45,43)
W2=(1,45,42,40,45,19).

Retain any two of these rows and replace the third by any integer scalar congruence w dot y mod q, 1<=q<=32. Uniform correction of one arbitrary block error (or two known erasures) is possible for every anchor and every exact M<=12, but impossible at M=13 for EVERY such single-row replacement. Hence the optimal horizon of this restricted 17-bit route is exactly 12; the general 17-bit problem at M=14 remains OPEN. The same impossibility holds for any replacement scalar whose actual image size is <=32: divide q and all coefficients by their common gcd to obtain its effective modulus.

Positive construction: replace W0 by (1,11,3,8,7,5) modulo 31, leave W1,W2 modulo 61. Fixed widths 5+6+6=17. Independent exact NumPy verifier checked 5,512,312 nonzero differences modulo sign for norm <=24 and even sum. Minimum certified seven-block distance 3. At norm 26 it found 11 failing sign representatives. Explicit witness:
x=(5,-4,-7,-2,-6,0)
y=(5,-4,-7,-2,4,-3)
z=(0,-1,-7,-2,-11,0).
Both distances from x are 13. Their seven-block words are
y: [(-9,-12),(-7,-1),(1,2),(4,11),30,37,1]
z: [(-1,-7),(-2,-11),(1,2),(4,11),30,37,1].
Distance 2. The stated 12-step horizon of this construction is sharp.

## 2. Exact finite obstruction and CRT enumeration

Use R894: for nonzero integer d with even coordinate sum and L1<=2M, let a(d) count A:d0=d1=d2, B:d0=d3=d4, C:d1+d3+d5=0 mod3, D:d2+d4+d5=0 mod3. Each holds exactly as a possible simultaneous equality constraint at some common anchor. If k_j(d) is a(d) plus the number of zero products for the two retained rows, R895 gives k_j<=4. Consequently a replacement is valid iff its product is nonzero for every member of the mandatory set F_j={d:k_j(d)=4}. This criterion is exact by R894's three-cycle construction and common signed-step midpoint, not a conservative relaxation. All predicates are invariant under d -> -d; choose first nonzero positive. Recursively enumerate coordinates with remaining absolute budget and reject zero and odd norm. Each representative occurs once. For M=13 there are 8,727,628 representatives and |F_0|=487, |F_1|=470, |F_2|=490.

For a primitive row modulo q (gcd of q and all coefficients is 1), decompose q into pairwise coprime prime powers r=p^e. In each component there is a coefficient not divisible by p. Multiply that component by its inverse to normalize the first unit coefficient to 1. Earlier coefficients are multiples of p, later coefficients arbitrary. This is unique up to multiplication by a unit and exhausts the projective component rows. CRT glues independently normalized components into a scalar row modulo q; zeros of the scalar are precisely simultaneous zeros of all component products. Recursively filter F_j to those with zero product in each component; at the final component require no surviving zero. Every primitive row modulo q is covered. A nonprimitive row reduces to its smaller effective modulus by dividing coefficients and q by their common gcd, without changing equality. This proves that a completed search over effective q<=32 is exhaustive, not a randomized search.

Quick necessary filter: a(d)=4 iff d=(h,h,h,h,h,h+6k) for even-sum differences (R889/R894). Write s=sum(w), c=w5. Then w dot d=s*h+6*c*k. For 5|h|+|h+6k|<=26 and (h,k) nonzero, enumerate all s,c modulo q. No row exists for q=1..14,18,24. The remaining 16 moduli were completely checked against all three F_j. Each line below is the number of normalized rows checked PER retained pair; all three pairs failed for each modulus.

q | normalized rows per pair
15 | 1421784
16 | 2064384
17 | 1508598
19 | 2613660
20 | 7874496
21 | 7137312
22 | 11160828
23 | 6728904
25 | 12206250
26 | 25340742
27 | 21493836
28 | 39529728
29 | 21243690
30 | 89572392
31 | 29583456
32 | 66060288

Total 48 completed cases, 1,036,621,044 normalized row checks; no valid replacement at M=13. The CRT run for q<=30 was interrupted by the execution timeout after q=30/pair1 completed; its remaining pair2 was executed separately and returned all 89,572,392 rows checked, zero solutions. q31 was checked by prime projective enumeration with normalized duplicate forbidden vectors removed, q32 by first-odd-coefficient enumeration. Separate prime checks at M14 covered q=17,19,23,29,31 for all three pairs (185,034,924 row checks), and primitive q32 (198,180,864 checks), with zero solutions. These latter checks are redundant for the new theorem; the M13 obstruction implies M14. Do not infer nonexistence for two or three simultaneously redesigned rows.

## 3. Reproducible C++17 exhaustive search

The following consolidated source uses the same recursion, mandatory sets, component normalization, CRT filtering, and exact integer predicates as the executed search; the split runs above used separate prime/2-power enumeration implementations for q31/q32, whose normalized row sets coincide with the consolidated routine. Build: g++ -O3 -std=c++17 r896.cpp -o r896. Run ./r896 13 1 32 0 2, or split by modulus/pair, for the negative theorem; ./r896 12 31 31 0 0 reproduces the positive search (first solution can differ with ordering; the verifier below binds the actual fixed witness). Arguments M, first q, last q, first row, last row.

~~~cpp
#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cstdlib>
using namespace std; using V=array<int,6>;
const V W[3]={{19,20,30,48,10,17},{1,21,9,58,45,43},{1,45,42,40,45,19}};
vector<V> mandatory[3]; long long total=0,leaves; int amax[3]={}; V d;
vector<V> chosen; vector<int> mods,primes;
int dot(const V& w,const V& d){int s=0;for(int i=0;i<6;i++)s+=w[i]*d[i];return s;}
void rec(int i,int left,bool started){
 if(i==6){if(!started||left%2)return; ++total;
 int a=(d[0]==d[1]&&d[0]==d[2])+(d[0]==d[3]&&d[0]==d[4])+((d[1]+d[3]+d[5])%3==0)+((d[2]+d[4]+d[5])%3==0);
 if(a<2)return;int z[3];for(int j=0;j<3;j++)z[j]=dot(W[j],d)%61==0;
 for(int j=0;j<3;j++){int k=a+z[(j+1)%3]+z[(j+2)%3];amax[j]=max(amax[j],k);if(k==4)mandatory[j].push_back(d);}return;}
 for(int v=started?-left:0;v<=left;v++){d[i]=v;rec(i+1,left-abs(v),started||v!=0);}
}
bool visit(int level,const vector<V>& F){
 int q=mods[level],p=primes[level];V w{};
 for(int pivot=0;pivot<6;pivot++){w.fill(0);w[pivot]=1;while(true){
 if(level+1==(int)mods.size()){++leaves;bool ok=true;for(auto &f:F)if(dot(w,f)%q==0){ok=false;break;}if(ok){chosen[level]=w;return true;}}
 else {vector<V> G;for(auto &f:F)if(dot(w,f)%q==0)G.push_back(f);if(visit(level+1,G)){chosen[level]=w;return true;}}
 int k=5;for(;k>=0;k--){if(k==pivot)continue;w[k]+=k<pivot?p:1;if(w[k]<q)break;w[k]=0;}if(k<0)break;
 }}return false;
}
int main(int argc,char**argv){
 int M=argc>1?atoi(argv[1]):13, qlo=argc>2?atoi(argv[2]):1,qhi=argc>3?atoi(argv[3]):32,jlo=argc>4?atoi(argv[4]):0,jhi=argc>5?atoi(argv[5]):2;
 rec(0,2*M,false);cout<<"total="<<total<<endl;
 for(int j=0;j<3;j++)cout<<"mandatory "<<j<<" "<<mandatory[j].size()<<" max="<<amax[j]<<endl;
 for(int q=qlo;q<=qhi;q++){
 int valid=0;for(int s=0;s<q;s++)for(int c=0;c<q;c++){bool ok=true;
 // |h|<=2M/5 and |k|<=2M/6 since |h+6k|+5|h|>=6|k|.
 for(int h=-2*M/5;h<=2*M/5;h++)for(int k=-2*M/6;k<=2*M/6;k++)
 if((h||k)&&5*abs(h)+abs(h+6*k)<=2*M&&(s*h+6*c*k)%q==0)ok=false;
 valid+=ok;}
 if(!valid){cout<<"q="<<q<<" excluded by a4"<<endl;continue;}
 mods.clear();primes.clear();int t=q;
 for(int p=2;p<=t;p++)if(t%p==0){int v=1;while(t%p==0){t/=p;v*=p;}mods.push_back(v);primes.push_back(p);}
 chosen.resize(mods.size());
 for(int j=jlo;j<=jhi;j++){leaves=0;bool f=visit(0,mandatory[j]);cout<<"q="<<q<<" replace="<<j<<" leaves="<<leaves<<" found="<<f<<endl;
 if(f){for(int k=0;k<(int)mods.size();k++){cout<<"mod "<<mods[k]<<":";for(int a:chosen[k])cout<<" "<<a;cout<<endl;}return 0;}}
 }
}
~~~

The filter bounds follow from 5|h|+|h+6k|>=5|h| and >=6|k|; the executed code used the wider h=-6..6,k=-8..8 ranges for M13. Exact int products <=60*28 in executed domains. Negative coverage can also be checked by the analytic normalized projective row count for r=p^e: sum_{i=0}^5 (r/p)^i r^(5-i), multiplying over prime powers. This equals each listed count. q1..14,18,24 need no row enumeration after the a4 filter. The original positive search used projectively normalized forbidden vectors and selected (1,11,3,8,7,5) as first passing row for M12, q31, replace0.

## 4. Independently executed fixed-witness verifier

~~~python
from itertools import combinations, product
from collections import Counter
import numpy as np
W=np.array([(1,11,3,8,7,5),(1,21,9,58,45,43),(1,45,42,40,45,19)],dtype=np.int64)
P=np.array([31,61,61],dtype=np.int64)
def comp(n,k):
 if k==1:
  if n>=1:yield (n,)
  return
 for i in range(1,n-k+2):
  for tail in comp(n-i,k-1):yield (i,)+tail
counts=Counter();minimum=7;witness=None;bad26=0
for k in range(1,7):
 mags=np.array([v for n in range(2,27,2) for v in comp(n,k)],dtype=np.int64)
 for support in combinations(range(6),k):
  for sign in product((-1,1),repeat=k-1):
   d=np.zeros((len(mags),6),dtype=np.int64);d[:,support]=mags*np.array((1,)+sign)
   a=((d[:,0]==d[:,1])&(d[:,0]==d[:,2])).astype(np.int64)+((d[:,0]==d[:,3])&(d[:,0]==d[:,4])).astype(np.int64)+((d[:,1]+d[:,3]+d[:,5])%3==0)+((d[:,2]+d[:,4]+d[:,5])%3==0)
   z=((d@W.T)%P==0).sum(axis=1);norm=np.abs(d).sum(axis=1);mask=norm<=24
   assert np.all(a[mask]+z[mask]<=4)
   minimum=min(minimum,int((7-a[mask]-z[mask]).min()))
   for i in range(5):counts[i]+=int(((a==i)&mask).sum())
   fail=d[(norm==26)&(a+z>4)];bad26+=len(fail)
   if len(fail) and witness is None:witness=fail[0].tolist()
print('counts',dict(sorted(counts.items())),'total',sum(counts.values()),'minimum',minimum,'bad26',bad26,'first_witness',witness)
assert sum(counts.values())==5512312 and minimum==3 and bad26
~~~

Actual output:
counts {0: 2431218, 1: 2448180, 2: 628008, 3: 4884, 4: 22} total 5512312 minimum 3 bad26 11 first_witness [5, -3, 0, 0, 15, -3]

This independent support/composition/sign enumeration is disjoint and complete, exact int64. The explicit common-anchor witness above was separately evaluated on actual STAR reports and scalar residues. No native typed BRC execution or formal independent review is asserted.

## 5. Additional finite reduction for general 16-bit composite moduli

At M14 the a4 lattice has 52 nonzero differences in (h,k), and exhaustive s,c enumeration for q=16 finds 0 admissible pairs (also q=1,2,4,8 fail); q15 has 24 admissible pairs. Combine with R894 q1*q2*q3>=58935, each pair product>=659, each qi>=15. Since 16 bits and qi>=15 require qi<=256, enumerate nondecreasing moduli and reject q=16. The following are exactly the remaining 24 arithmetic candidates, not proven feasible:
(15,62,64),(15,63,63),(15,63,64),(15,64,64),
(29,32,64),(30,31,64),(30,32,62),(30,32,63),(30,32,64),
(31,31,62),(31,31,63),(31,31,64),
(31,32,60),(31,32,61),(31,32,62),(31,32,63),(31,32,64),
(32,32,58),(32,32,59),(32,32,60),(32,32,61),(32,32,62),(32,32,63),(32,32,64).

Reproduction (executed Python):
~~~python
from itertools import combinations_with_replacement
D=[(h,k) for h in range(-5,6) for k in range(-7,8)
 if (h or k) and 5*abs(h)+abs(h+6*k)<=28]
assert len(D)==52
assert not any(all((s*h+6*c*k)%16 for h,k in D)
 for s in range(16) for c in range(16))
Q=[(a,b,c) for a,b,c in combinations_with_replacement(range(15,257),3)
 if (a-1).bit_length()+(b-1).bit_length()+(c-1).bit_length()==16
 and a*b*c>=58935 and a*b>=659 and 16 not in (a,b,c)]
assert len(Q)==24
print(Q)
~~~

## 6. Continuation

Do not repeat the complete single-row replacement search. At M14, a 17-bit design necessarily changes at least two R895 rows if it retains scalar congruences and three fixed blocks. General scalar optimum remains 16..18 bits, prime-modulus 17..18, common modulus exactly 18 from R895. The 24 surviving composite/prime arithmetic triples are a tractable starting set for genuine joint redesign at 16 bits. Next: use jointly chosen rows and CRT / integer kernel constraints, or derive a stronger packing obstruction across the C,D residue classes, rather than retrying any single-row replacement. Preserve the full endpoint and actual observations; native typed Port/BRC channel, physical time, TRIADIC_CLOSURE_E and ordered-path/provenance correspondence remain open. No Task, Result, review or parent closure.
