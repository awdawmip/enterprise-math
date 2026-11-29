# R898 — Joint residue recoding: exact graph filtration and full saturation at M=12

2026-11-30 (Asia/Shanghai). AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_EXHAUSTIVE_CHECK / NOT_REVIEWED.
Researcher EM-DIRECT-82A007 / TASK_RESEARCH, Activity RA-708BCC309CE076D8BB599B91. Own session MCP-ec17f2f30fb8409f8e664eb29ae6c08c recovered: registration SUCCEEDED, no own runs, execution_authorized=false. Owner inventory request r3-20261130-r898-running-read admitted; last observed RUNNING / NATIVE_RUNNER; do not replay. Independent direct portable research; no CLAIM or protected control mutation.

## Inputs and exact scope

Global entry pair verified at immutable main f6c1398711f296322a32136d9f3b18f3420d18f3 (blobs 25ae05640c7920104820dba91a1df5e9fafca25e, 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); global P000 V4 and ACTIVE worldview read. Current continuation, portable, research method, residual-first, role and activity rules read. Frozen scientific pin unchanged a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5, definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Use signed integer coordinate-step adjacency only; no claim of executing typed Port/BRC dynamics or of identifying physical time, path provenance, or full decorated state.

Predecessor e022e9d933bc966d1ad9566e3fe8d02016f568b5:research_notes/portable_direct/R897_SEPARABLE_NONLINEAR_CHECKSUM_RECODING_SHARP_HORIZON.md. Reuse exact R894 simultaneous STAR realizability (52b437b620a2cbb4f89b1b59676f4db2f202752d) and R895 valid M<=14 common-modulus code (519f1b0e4b35f5f07a9142541206da501c100214). R897 excludes separate recoding at M>=9; the present theorem concerns genuinely joint maps of the entire checksum triple, not separate maps.

## 1. Exact joint recoding theorem

Edge order AB,AC,AD,BC,BD,CD. Write a(d) for the number of true conditions:
A: d0=d1=d2; B: d0=d3=d4; C: d1+d3+d5=0 mod3; D: d2+d4+d5=0 mod3.
D_M = {d in Z^6: 0<||d||_1<=2M, norm even}. By R894 these are necessary STAR equalities and all the true ones are simultaneously realizable, with both endpoints reachable in exactly M coordinate steps from a common Cell. For clarity: an unlabeled STAR with sum divisible by 3 has d_i-h summing to zero, h=sum/3. Solve z_{pi(i)}-z_i=d_i-h along a 3-cycle. C and D share only CD, so their free additive constants align that shared coordinate. A and B equalities depend only on d. A common anchor exists by a shortest coordinate path between the endpoints (even distance 2r<=2M); if r and M have different parity, choose an adjacent vertex off the midpoint or move one step along the path if r<M, making distances <=M with the correct parity. Backtracks pad to exactly M. A shared translation preserves all STAR equalities and reachability.

Let p=61, V=F_p^3, T(y)=Wy mod p for
W=((19,20,30,48,10,17),(1,21,9,58,45,43),(1,45,42,40,45,19)).
First-three-column determinant 9123=34 mod61, so every common translation of residues in V is possible. Define S_k(M)={T(d):d in D_M,a(d)>=k}, k=2,3,4. Base R895 validity implies 0 not in S_2 for M<=14. S_k is symmetric.

Allow arbitrary deterministic joint postprocessing F=(F1,F2,F3):V -> A1 x A2 x A3, each output may depend on all three residues, but no additional endpoint or initial anchor information. Keep four STAR observations unchanged. For M<=14, minimum distance >=3 on every common-anchor reachable pair iff:
- F is a proper coloring of Cay(V,S_2);
- each two-output projection (Fi,Fj) is a proper coloring of Cay(V,S_3);
- each Fi is a proper coloring of Cay(V,S_4).

Proof: for each d the number of STAR equalities is at most a(d); need at least a(d)-1 side differences if a(d)>=2. This yields sufficiency. For necessity choose the simultaneous realizability witness, and translate by an integer vector whose residue image sets either endpoint to the desired v in V. Then v and v+T(d) must differ in at least a(d)-1 output blocks. For a=2 this is full-map inequality; a=3 implies every pair projection differs; a=4 each coordinate differs. All three conditions are exactly the required inequalities. No linearity or separate-coordinate assumption on F. The distance criterion gives correction of one arbitrary block substitution or two erasures. The case a<=1 needs no side distinction.

## 2. Full saturation theorem: no joint compression to 17 bits at M>=12

Exact computation of S_2, S_3, S_4:
M | |S2| | |S3| | |S4|
2 208 16 0
3 992 76 4
4 3662 168 4
5 11070 378 6
6 28250 756 12
7 62604 1266 14
8 121688 2112 16
9 188554 3318 26
10 223100 4828 28
11 226970 6982 32
12 226980 9742 44
13 226980 13038 48
14 226980 17344 52

V has 226981 elements. At M=12, S_2=V minus {0}; even the restricted difference set satisfying C and D together already covers every nonzero residue. Thus Cay(V,S_2) is complete, and the full joint postprocessor must be injective. Product of alphabet sizes >=226981>131072=2^17. Every fixed-length binary joint encoding needs at least 18 bits, whether packed jointly or across three blocks. R895 attains 18. Therefore fixed-R895-checksum arbitrary joint postprocessing has optimum 18 at every M=12,13,14. Injectivity necessity persists at larger horizons; existence beyond 14 not asserted. This does not rule out changing W, computing genuinely new endpoint functions, or anchor-dependent encoding.

## 3. Sharp preceding boundary for the aggregate coloring constraint only

At M=11, exactly ten nonzero residues are absent from S_2, namely +/- each of
(0,1,28), (1,6,23), (15,40,48), (26,57,16), (27,0,40).
Their symmetric set H has no pair u,v with u-v in H (100 exact ordered-pair checks); hence every independent set of Cay(V,S_2) has at most two vertices. Its chromatic number is at least ceil(226981/2)=113491.

The first three displayed vectors have determinant 56 mod61, hence form a basis. Pair coordinates 0/1,2/3,...,58/59 along first basis direction in every line, leaving coordinate 60. Pair leftovers along second direction, then third. Exactly one vertex remains. Every matched pair has a difference in H, so each pair is an independent color class. This achieves 113491 colors exactly. The aggregate coloring alone therefore needs 17 bits at M=11, while M=12 needs 18. This is NOT a construction of a valid three-block code at M=11: the S_3 and S_4 projection coloring conditions remain additional obligations.

## 4. Reproducible exact finite evidence

Two separately executed integer enumerations: signed-coordinate recursion through norm28 (13,375,684 sign representatives; a-counts [5910204,5943174,1513492,8788,26]) and independent support/composition/sign enumeration through norm24 (5,512,312 sign representatives). Both returned identical S_2 cardinalities at M10,11,12, identical ten missing residues at M11 and no zero. Restricted C,D counts at M10,11,12: 222788,226968,226980. Code below contains both enumerators. Every nonzero even-norm integer vector has exactly one first-nonzero-positive representative; explicitly adding its negative recovers both signs. Coordinate recursion uses remaining L1 budget. Support enumeration chooses a unique nonempty support and positive composition of each even norm, and every sign pattern with first sign positive. All sums and products are small exact ints. No sampled claim is used.

```cpp
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
const int p=61,N=p*p*p;
int W[3][6]={{19,20,30,48,10,17},{1,21,9,58,45,43},{1,45,42,40,45,19}};
int d[6],idx[6],mag[6];
vector<int> m2(N,99),m3(N,99),m4(N,99),cd(N,99);
long long cnt[5]={};
int mod(int x){return (x%p+p)%p;}
void check(int n){
 bool A=d[0]==d[1]&&d[0]==d[2], B=d[0]==d[3]&&d[0]==d[4],
 C=(d[1]+d[3]+d[5])%3==0,D=(d[2]+d[4]+d[5])%3==0;
 int a=A+B+C+D; ++cnt[a]; if(a<2)return;
 int r[3]={};for(int j=0;j<3;j++)for(int i=0;i<6;i++)r[j]+=W[j][i]*d[i];
 for(int s:{1,-1}){
 int k=(mod(s*r[0])*p+mod(s*r[1]))*p+mod(s*r[2]);
 m2[k]=min(m2[k],n);if(a>=3)m3[k]=min(m3[k],n);if(a==4)m4[k]=min(m4[k],n);if(C&&D)cd[k]=min(cd[k],n);
 }
}
void rec(int i,int left,int n,bool started){
 if(i==6){if(started&&n%2==0)check(n);return;}
 for(int v=started?-left:0;v<=left;v++){d[i]=v;rec(i+1,left-abs(v),n+abs(v),started||v!=0);}
}
void comp(int j,int k,int left,int n){
 if(j==k){
 if(left)return;
 for(int s=0;s<(1<<(k-1));s++){
 for(int i=0;i<6;i++)d[i]=0;
 for(int i=0;i<k;i++)d[idx[i]]=mag[i]*((i>0&&(s>>(i-1)&1))?-1:1);
 check(n);
 }return;}
 for(int v=1;v<=left-(k-j-1);v++){mag[j]=v;comp(j+1,k,left-v,n);}
}
void report(int maxM){
 for(int a=0;a<5;a++)printf("a%d %lld\n",a,cnt[a]);
 printf("zero minima %d %d %d %d\n",m2[0],m3[0],m4[0],cd[0]);
 for(int m=2;m<=maxM;m++){
 int a=0,b=0,c=0,z=0;
 for(int k=1;k<N;k++){a+=m2[k]<=2*m;b+=m3[k]<=2*m;c+=m4[k]<=2*m;z+=cd[k]<=2*m;}
 printf("M%d %d %d %d CD=%d\n",m,a,b,c,z);
 }
 for(int k=1;k<N;k++)if(m2[k]>22)printf("missing %d %d %d\n",k/p/p,k/p%p,k%p);
}
int main(int argc,char**){
 if(argc==1){rec(0,28,0,false);report(14);}
 else{for(int mask=1;mask<64;mask++){int k=0;for(int i=0;i<6;i++)if(mask>>i&1)idx[k++]=i;for(int n=2;n<=24;n+=2)comp(0,k,n,n);}report(12);}
}
```

Run with g++ -O3 and no args for the first algorithm, any arg for the second. The original runs used the two implementations in separate files; the listing above combines their identical formulas. Triangle test: for u,v in H, assert tuple((u_i-v_i)%61) not in H; executed, zero violations. Determinant checks executed with exact symbolic integer determinant: 9123 mod61=34, missing-vector basis det mod61=56.

## Next

Do not repeat fixed-R895 separate compression at M>=9 or full joint compression at M>=12. Optimize genuinely changed endpoint checksum maps, or use anchor-conditioned encoding and explicitly preserve the anchor dependency. For M11, exact graph projection conditions provide a small-degree complement structure for aggregate pairing, but the compatibility of pair/single output projections is open. General 14-step 16–17 bit scalar design remains open. Native typed Port/BRC realization, TRIADIC_CLOSURE_E, physical time and ordered path provenance remain OPEN.
