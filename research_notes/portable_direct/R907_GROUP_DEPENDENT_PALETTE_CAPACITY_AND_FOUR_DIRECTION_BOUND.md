# R907 — Group-dependent palette capacity and the four-direction bound

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

Continuation of immutable R906@f467801237598a674d7b83818fc3d5b4be3b525c, R905@87a751b29adb929d90cb6ff838fff37b3784df3d, R904@737a186195725cb0a0a896121f13cafd6504ca9e and R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02. Own session recovered via r3-20261130-r907-own-recovery: original registration SUCCEEDED, no own runs, execution_authorized=false; EM-DIRECT-82A007 / TASK_RESEARCH, RA-708BCC309CE076D8BB599B91. r3-20261130-r907-running-read SUCCEEDED, empty RUNNING list as of 2026-11-30T04:26:26.534616Z, Source ad9f8be1611b85a10cbabf042a6ac088a043433b; complete event pages revalidated. No Task mutation. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389, P000 V5, signed X6 torsor, centered slice and joint observer read; generated foundation startup 404. Global entry pair verified main@396b02ceb5379eeb33c1e3fd5d09e286749d9147, global P000 V4 and ACTIVE worldview read. Auxiliary graph coloring of an existing endpoint-observation model, not a native Port/BRC dynamics or physical residual experiment.

## 1. New theorem

Fix the exact 26-group translation-pattern graph Q of R904 on (j,h), h in H=F_61^2. Consider a proper coloring c(j,h)=f_j(lambda_j(h)+t_j), with arbitrary individual output maps f_j, linear forms lambda_j and offsets t_j. If at most 32 colors are used, the number of distinct projective directions [lambda_j] is AT MOST FOUR. In particular, no five-direction or higher split-palette construction can complete the 14-step, 17-bit code in this class.

Proof. Every group has a nonzero self-pattern, hence its lambda_j must be nonzero. R906 proves that distinct projective directions have disjoint palettes (the independent linear forms map H onto F_61^2; a common color would violate the zero-displacement edge between the groups). For each common direction, choose a representative lambda_t(u,v)=u+t*v, 0<=t<61, or lambda_61=v. Absorb all nonzero scalar multipliers and offsets in the separate f_j. The group's color function is therefore arbitrary on F_61.

For any direction t and subset J of groups assigned to it, define G(t,J) on J times F_61, with edge (i,x)->(j,x+s) whenever an R904 pattern (i,j,a,b) projects to s=lambda_t(a,b). A self-loop excludes that group for the direction. Otherwise a valid palette of k colors must properly color every one-group and two-group induced graph. Let A_i(t)=alpha(G(t,{i})), and B_ij(t)=alpha(G(t,{i,j})), with zero assigned to a looped group. The necessary conditions are
k*A_i(t)>=61,
k*B_ij(t)>=122,
and |J|<=k (the zero-displacement clique).
The last inequality holds independently of all projected nonzero patterns.

Define C(t,k) as the graph of eligible groups (k*A_i>=61), joining i,j iff k*B_ij>=122. Then J is a clique, so |J|<=min(k,omega(C(t,k))). This is a reusable integer capacity bound using exact two-group restrictions, not a sufficient condition for a full coloring.

The exact calculation below gives A_i(t)<=12 for every admissible group and direction; thus k>=ceil(61/12)=6. In particular, the previous R906 universal three-color minimum improves to six, with group 7 requiring at least seven (max alpha=10). The maxima of omega(C(t,6)) and omega(C(t,7)) over ALL 62 directions are 4 and 5, respectively. Hence a six-color palette can support at most four groups, and a seven-color palette at most five.

Six or more directions cost at least 36 colors. With five directions, the sum of palette capacities is at most 32; pad capacities if necessary to sum 32. The only sorted possibilities are (6,6,6,6,8) and (6,6,6,7,7). Their maximum group counts are respectively 4*4+8=24 and 3*4+2*5=22, strictly below 26. This proves the theorem. No assumption of a shared phase partition or of affine output maps is made. QED.

## 2. Further exact restrictions on four directions

For k=6 the unique direction attaining four groups is t=61 (lambda=v); all other directions have capacity at most three. For k=7 exactly t=12,36 attain five groups, and all other directions have capacity at most four. Therefore the following three sorted padded palette allocations summing to 32 are impossible for FOUR distinct directions:
- (6,6,6,14): capacity <=4+3+3+14=24.
- (6,6,7,13): capacity <=4+3+5+13=25.
- (7,7,7,11): capacity <=5+5+4+11=25.

Of the 15 padded sorted allocations with each k>=6 and total 32, these three are eliminated by the distinct-direction bound. The remaining twelve are not certified feasible. The same exclusion applies to any actual palette capacities that can only be padded into an excluded allocation; it does not claim every smaller allocation is infeasible. No change to the overall fixed-W true full-code optimum interval 17..18 bits.

## 3. Exact evidence and coverage

Recomputed R902 integer masks with 26,751,368 oriented differences; eligible counts 3,044,612 / 17,628 / 52. Regenerated R904 quotient patterns from G3/G4 and the previously certified 650 zero-displacement edges: 12,670 distinct patterns, reversal checked. Used the exact R904 section and groups, not randomized new sections.

Across all 62 projective directions and 26 groups (1612 combinations), 74 group-direction instances have self-loops; 1538 loop-free instances were solved exactly. All group independence numbers were at most 12. Histogram of alpha (0 means self-loop): {0:74,4:3,5:21,6:21,7:34,8:175,9:315,10:293,11:480,12:196}. Max alpha per group in order 0..25: 12,12,12,12,11,12,11,10,12,12,12,12,12,12,12,11,12,11,12,12,12,12,12,12,12,12.

There were 19,181 admissible direction/unordered-group-pair instances, all solved exactly. Alpha histogram: {8:3,9:105,10:350,11:1224,12:2915,13:3058,14:3128,15:2459,16:2287,17:1515,18:1147,19:469,20:298,21:83,22:119,23:10,24:11}. Exact branch calls: singles 141148; pairs 145124984. No cutoffs or heuristic substitution for upper bounds. Both algorithms use the complement and a greedy proper coloring of each candidate set for an upper bound on clique size. Translation allows any nonempty clique to be shifted to contain vertex 0 of one of its occupied groups. For pairs, branch separately from both roots. Reverse greedy-color order gives the bound size+color[i] on any remaining extension. If this is at most the incumbent, the branch cannot improve it. Otherwise including the vertex restricts the remaining set to its neighbors; excluding it advances the loop. This enumerates every potentially improving clique and proves exactness.

Compatibility-graph omega histograms across the 62 directions:
k=6: {0:4,1:4,2:50,3:3,4:1}, unique maximum t=61.
k=7: {0:2,2:2,3:32,4:24,5:2}, maxima t=12,36.
k=8: {0:2,4:2,5:10,6:25,7:19,8:4}, maxima t=12,18,43,58.
The k=8 table is supplementary, not needed to prove the four-direction bound. For compatibility graphs we used complete maximal-clique enumeration with NetworkX; below includes a direct verifier for the maxima using the same finite graph. This is author computation, not independent review.

## 4. Reproduction

Run the R902 C++ mask listing and R904 Python quotient generator at the immutable refs above. The executed variant reused R904's certified 650 zero-displacement patterns directly and computed the remaining patterns exactly from the G3/G4 masks. Convert r904_quotient.json patterns to patterns.txt (one row i j a b per pattern). The following unified version of the executed single and pair searches reproduces the mathematical values; the 128-bit representation replaces the 64-bit one used for singles, and root normalization is unchanged.

```cpp
#include <bits/stdc++.h>
using namespace std;
using U=__uint128_t;
const int p=61,n=26,M=122;
U adj[M]; int best; long long nodes;
int mod(int x){return (x%p+p)%p;}
int low(U x){uint64_t a=x;return a?__builtin_ctzll(a):64+__builtin_ctzll(uint64_t(x>>64));}
void expand(U P,int size){
 ++nodes;
 if(!P){best=max(best,size);return;}
 int vs[M],cs[M],k=0,c=0;U rem=P;
 while(rem){++c;U q=rem;while(q){
  int v=low(q);U b=U(1)<<v;vs[k]=v;cs[k++]=c;
  rem^=b;q&=~(b|adj[v]);
 }}
 for(int i=k-1;i>=0;i--){
  if(size+cs[i]<=best)return;
  int v=vs[i];expand(P&adj[v],size+1);P^=U(1)<<v;
 }
}
int main(){
 vector<array<int,4>> P;ifstream in("patterns.txt");array<int,4>a;
 while(in>>a[0]>>a[1]>>a[2]>>a[3])P.push_back(a);
 assert(P.size()==12670);
 ofstream singles("alpha.csv"),pairs("pair.csv");
 long long sn=0,pn=0;
 for(int t=0;t<=p;t++){
  uint64_t D[n][n]={};
  for(auto [i,j,a,b]:P)D[i][j]|=1ULL<<mod(t==p?b:a+t*b);
  auto solve=[&](vector<int> grp){
   int m=p*grp.size();
   for(int x=0;x<m;x++){
    adj[x]=0;
    for(int y=0;y<m;y++)
     if(x!=y&&!(D[grp[x/p]][grp[y/p]]>>mod(y%p-x%p)&1))
      adj[x]|=U(1)<<y;
   }
   best=grp.size()==1?1:0;nodes=0;
   for(int i=0;i<(int)grp.size();i++)expand(adj[p*i],1);
   return best;
  };
  singles<<t;
  for(int i=0;i<n;i++){
   if(D[i][i]&1){singles<<",0";continue;}
   singles<<","<<solve({i});sn+=nodes;
  }
  singles<<"\n";
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
   if((D[i][i]|D[j][j])&1)continue;
   pairs<<t<<","<<i<<","<<j<<","<<solve({i,j})<<"\n";pn+=nodes;
  }
 }
 cerr<<"nodes "<<sn<<" "<<pn<<"\n";
}
```

```python
import json, numpy as np, networkx as nx
from collections import Counter
# Input preparation for C++:
P=json.load(open('r904_quotient.json'))['patterns']
assert len(P)==12670
open('patterns.txt','w').write('\n'.join(' '.join(map(str,x)) for x in P))
# After compiling/executing the C++:
A=np.loadtxt('alpha.csv',delimiter=',',dtype=int)[:,1:]
B=np.loadtxt('pair.csv',delimiter=',',dtype=int)
assert A.shape==(62,26) and len(B)==19181 and A.max()==12
assert Counter(A.ravel())=={0:74,4:3,5:21,6:21,7:34,8:175,9:315,10:293,11:480,12:196}
for k,expect,dirs in [(6,4,[61]),(7,5,[12,36]),(8,8,[12,18,43,58])]:
 vals=[]
 for t in range(62):
  G=nx.Graph()
  G.add_nodes_from(i for i in range(26) if k*A[t,i]>=61)
  G.add_edges_from((int(i),int(j)) for tt,i,j,a in B[B[:,0]==t]
                   if k*a>=122 and i in G and j in G)
  vals.append(max(map(len,nx.find_cliques(G)),default=0))
 assert max(vals)==expect and [i for i,v in enumerate(vals) if v==expect]==dirs
 print(k,Counter(vals))
```

## 5. Continuation

For remaining one-to-four projective directions, exploit the exact compatibility graphs as a prefilter for assigning disjoint palettes and then stronger three-group restrictions or genuine colorings. Prioritize the small number of potentially relevant distinct-direction allocations, or leave the phase family entirely and solve unrestricted Q / redesign section. The new capacity result does not rule out a common direction with separate arbitrary f_j, an unrestricted periodic coloring, or a general Q coloring. Native typed Port/BRC, path provenance, TRIADIC_CLOSURE_E and physical time remain unresolved. No formal Result or independent review.
