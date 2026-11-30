# R905 — Exact common-phase fold obstruction and periodic quotient reduction of the R904 graph

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.
Continuation of R904 at 737a186195725cb0a0a896121f13cafd6504ca9e, research_notes/portable_direct/R904_NONAFFINE_TRANSVERSAL_26_CLASS_AND_QUOTIENT_REDUCTION.md; R902 at f63f70b18cb3af4c12871c62450ccd6d29ea9e02. Researcher EM-DIRECT-82A007 / TASK_RESEARCH; own metadata recovery r3-20261130-r905-own-recovery returned the original registration SUCCEEDED, no own runs and execution_authorized=false. R904 owner read SUCCEEDED; fresh r3-20261130-r905-running-read SUCCEEDED, empty RUNNING filter as of 2026-11-30T02:21:14.965849Z (Source 2a1043e078675d9ce0a1983ad23a85578c68f923). Independent portable research; no shared Task mutation.

Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389: P000 V5, X6 signed Cell torsor, centered slice and joint observer read; generated foundation startup returned 404. Global entry pair matched immutable main@8165554e72d50dea6b0604b08225dff4aed818bf; global P000 V4 projection matched original blob, ACTIVE worldview and applicable portable/current normative rules read. This is exact finite-field auxiliary endpoint recovery with four mixed STAR observations and M<=14, not a native typed Port/BRC dynamics run.

## 1. Question and exact reproduction of Q

Keep the explicit R904 section S and its 26 groups, retained outputs u,v in F_61. The remaining small output is a proper 32-coloring of Q whose vertices (j,u,v) have edges specified by oriented patterns (i,j,a,b): (i,u,v) adjacent to (j,u+a,v+b), arithmetic modulo 61. R904 requires 12,670 patterns. We reran the R902 mask generator and R904 pattern generation with that same explicit section, obtaining 26,751,368 differences, eligible counts 3,044,612 / 17,628 / 52, and 12,670 patterns. G3/G4 witnesses contributing to Q: 13,342 / 664; pattern reversal and no self-loop checks passed. Q has 96,746 vertices and 23,572,535 undirected edges.

## 2. Exact obstruction for a common linear phase with arbitrary group offsets and consecutive folding

Theorem. There is no proper coloring of this fixed Q of the form

    c(j,u,v) = floor(((a*u+b*v+t_j) mod 61)/2),

for any a,b,t_0,...,t_25 in F_61. Thus the common-phase adjacent-fold family cannot complete R904 even though it uses only 31 symbols. More generally the same proof excludes replacing floor(r/2) by any partition of F_61 whose only nontrivial classes are consecutive pairs and which includes at least one consecutive pair. It does not exclude arbitrary partitions of phase symbols, group-dependent phases, or general 32-colorings.

Proof: for nonzero (a,b) the phase at the starting vertex ranges over all of F_61, for every fixed pattern. Two folded phases coincide at some start exactly when the difference belongs to {0,1,-1}. Indeed the identity difference always collides, a consecutive pair witnesses both signs, and no other difference is possible. For a pattern (i,j,d,e) the difference is a*d+b*e+t_j-t_i, so legality is equivalent to excluding these three residues for all patterns. Put s_j=-t_j; the allowed difference s_j-s_i must avoid a*d+b*e+{-1,0,1}. The common additive offset is immaterial; fix s_0=0. A zero phase cannot work because every group has a same-group nonzero displacement edge (actual self-pattern degrees 12..40). Reversal of both slope and offsets preserves the forbidden differences, so examine exactly (61^2-1)/2=1860 slopes.

For each slope, first reject if a same-group pattern forbids offset difference zero. Then reject if a group pair has no allowed difference. For all remaining cases, maintain exact domains for each offset. Delete an element of D_i only if it has no compatible element in D_j. This preserves every feasible assignment; recurse by fixing an element of a smallest nonsingleton domain until all branches are exhausted or a singleton assignment survives. The following results were obtained by two actual programs with distinct domain representations and arc propagation structures: 1597 slopes rejected by self constraints, 3 further by empty pair constraints, 260 remaining cases exhaustively UNSAT, zero unknown and zero SAT. C++ bitset AC + branching and Python set-based worklist AC both visited 389 total branch nodes, maximum 16 per case. The C++ run cap of 100,000 nodes per case was never hit; Python had no cap. No probabilistic criterion is used.

## 3. General translation-periodic reduction

Let H=F_61^2 act by translation of (u,v). A coloring invariant under one nonzero translation is invariant under its entire 61-point line K. It factors through the exact quotient Q/K with 26*61=1586 vertices. Each pattern becomes (i,j,lambda(d,e)), where lambda is a nonzero linear form with kernel K. A loop is an exact obstruction; otherwise proper colorings of the quotient correspond precisely to K-invariant colorings of Q, preserving all edges. This is a conditional descent certificate, not a replacement of the entire graph.

The union of directions of nonzero same-group patterns comprises exactly three projective directions K: span(1,0), span(0,1), span(1,33). There are 78 distinct nonzero same-group displacement vectors in their union. Thus three of 62 periods are impossible at any alphabet size, and the other 59 give loop-free quotients. Using lambda(u,v)=u+t*v, the valid t are all 0..60 except 0 and 24; the remaining projective form lambda=v is also impossible. Quotients have 11,506..11,828 distinct oriented patterns; smallest at t=58. Exact vertex reduction is 61-fold. A 32-coloring of any of these quotients suffices for R904. None was certified this round. Also, a coloring with a globally equivariant palette permutation action of H on at most 32 colors is impossible: each generator has order dividing 61, so its permutation on fewer than 61 symbols must be the identity. This forces every group constant along H and contradicts the same-group edges. This argument uses only genuine group action equivariance, not arbitrary colorings.

## 4. Reproduction and verification

Regenerate masks.bin and r904_quotient.json by the exact C++/Python listings in the immutable R902/R904 sources. Read patterns from that JSON. The verifier below is the set-based independent run, expressed with the JSON loader rather than the local A.npy intermediate used during execution; all subsequent operations are the executed arithmetic. For the local array version A[i,j,a,b]=1 on exactly those patterns. It requires Python and NumPy. All values and constraints are integers.

```python
import json
import numpy as np
from collections import Counter
p=61;n=26;Z=set(range(p))
q=json.load(open('r904_quotient.json'))
P=np.asarray(q['patterns'],dtype=int)
assert P.shape==(12670,4)
A=np.zeros((n,n,p,p),bool)
A[tuple(P.T)]=True
i,j,a,b=np.nonzero(A)
assert len(i)==12670
assert all(A[jj,ii,(-aa)%p,(-bb)%p] for ii,jj,aa,bb in P)
R=np.argwhere(np.diagonal(A,axis1=0,axis2=1).any(2))
assert len(R)==78
dirs={(1,int(v)*pow(int(u),-1,p)%p) if u else (0,1) for u,v in R}
assert dirs=={(0,1),(1,0),(1,33)}
sizes=[]
for t in range(p):
    C=np.zeros((n,n,p),bool)
    C[i,j,(a+t*b)%p]=True
    if np.any(np.diagonal(C[:,:,0])):continue
    sizes.append((int(C.sum()),t))
assert len(sizes)==59
assert min(sizes)==(11506,58) and max(s[0] for s in sizes)==11828
assert set(range(p))-{t for _,t in sizes}=={0,24}
C=Counter();nodes=0;maxnodes=0
for x in range(p):
  for y in range(p):
    if not(x or y) or (x,y)>((-x)%p,(-y)%p):continue
    C['slopes']+=1
    F=np.zeros((n,n,p),bool)
    F[i,j,(x*a+y*b)%p]=True
    F|=np.roll(F,1,axis=2)|np.roll(F,-1,axis=2)
    if np.any(np.diagonal(F[:,:,0])):
      C['self_reject']+=1;continue
    if np.any(F.all(2)):
      C['pair_reject']+=1;continue
    allowed=[[set(np.flatnonzero(~F[k,l]).tolist()) for l in range(n)] for k in range(n)]
    visits=[0]
    def solve(D):
      visits[0]+=1
      todo=[(k,l) for k in range(n) for l in range(n) if k!=l]
      while todo:
        k,l=todo.pop();dk,dl=D[k],D[l];al=allowed[k][l]
        if len(al)==p:continue
        keep={v for v in dk if any((w-v)%p in al for w in dl)}
        if not keep:return False
        if keep!=dk:
          D[k]=keep
          todo.extend((h,k) for h in range(n) if h!=k and h!=l)
      if all(len(s)==1 for s in D):return True
      k=min((k for k in range(n) if len(D[k])>1),key=lambda k:len(D[k]))
      for v in sorted(D[k]):
        D2=D.copy();D2[k]={v}
        if solve(D2):return True
      return False
    assert not solve([{0}]+[Z.copy() for _ in range(n-1)])
    C['unsat']+=1;nodes+=visits[0];maxnodes=max(maxnodes,visits[0])
assert C=={'slopes':1860,'self_reject':1597,'pair_reject':3,'unsat':260}
assert (nodes,maxnodes)==(389,16)
print(C,nodes,maxnodes)
```

C++ independent core (executed against patterns.txt, one i j a b per line, generated by numpy.nonzero of the same A):

```cpp
#include <bits/stdc++.h>
using namespace std;using U=uint64_t;const int p=61,n=26;
const U ALL=(1ULL<<p)-1; U allowed[n][n];
U rot(U x,int k){return ((x<<k)|(x>>(p-k)))&ALL;}
int pc(U x){return __builtin_popcountll(x);}
long long nodes;bool timeoutflag=false;const long long cap=100000;
bool ac(array<U,n>&D){
 bool change=true;while(change){change=false;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){
 U v=D[i],keep=0;while(v){int k=__builtin_ctzll(v);v&=v-1;
 if(rot(allowed[i][j],k)&D[j])keep|=1ULL<<k;}
 if(!keep)return false;if(keep!=D[i]){D[i]=keep;change=true;}}}return true;
}
bool dfs(array<U,n> D){
 if(++nodes>cap){timeoutflag=true;return false;}if(!ac(D))return false;
 int i=-1,best=62;for(int j=0;j<n;j++){int z=pc(D[j]);if(z>1&&z<best)best=z,i=j;}
 if(i<0)return true;U v=D[i];while(v){U b=v&-v;v^=b;auto E=D;E[i]=b;
 if(dfs(E))return true;if(timeoutflag)return false;}return false;
}
int main(){
 vector<array<int,4>> P;ifstream f("patterns.txt");array<int,4> z;
 while(f>>z[0]>>z[1]>>z[2]>>z[3])P.push_back(z);
 int self=0,pair=0,unsat=0,unknown=0,sat=0;long long total=0,maxnodes=0;
 for(int a=0;a<p;a++)for(int b=0;b<p;b++){
 if(!a&&!b)continue;if(make_pair(a,b)>make_pair((p-a)%p,(p-b)%p))continue;
 for(auto &r:allowed)for(auto &v:r)v=ALL;
 for(auto r:P){int s=(a*r[2]+b*r[3])%p;for(int k=-1;k<=1;k++)
 allowed[r[0]][r[1]]&=~(1ULL<<((s+k+p)%p));}
 bool ok=true;for(int i=0;i<n;i++)if(!(allowed[i][i]&1))ok=false;
 if(!ok)continue;self++;for(auto &r:allowed)for(auto v:r)if(!v)ok=false;
 if(!ok)continue;pair++;array<U,n>D;D.fill(ALL);D[0]=1;nodes=0;timeoutflag=false;
 bool yes=dfs(D);total+=nodes;maxnodes=max(maxnodes,nodes);
 if(yes)sat++;else if(timeoutflag)unknown++;else unsat++;
 }
 cout<<self<<" "<<pair<<" "<<unsat<<" "<<unknown<<" "<<sat<<" "<<total<<" "<<maxnodes<<endl;
 assert(self==263&&pair==260&&unsat==260&&unknown==0&&sat==0&&total==389&&maxnodes==16);
}
```

Actual C++ final line: self 263 pair 260 unsat 260 unknown 0 sat 0 nodes 389 max 16.
Actual Python output: Counter({'slopes': 1860, 'self_reject': 1597, 'unsat': 260, 'pair_reject': 3}) 389 16.
A heuristic DSATUR probe of eight lowest-pattern periodic quotients reached a 65th color before completion; that observation supplies no lower bound. No exhaustive periodic quotient coloring result is claimed.

Next: solve exact 32-colorability of the 59 smaller quotients, or exploit nonconsecutive partitions and group-dependent phases; avoid repeating common-phase consecutive-fold search. If periodic families are obstructed, revisit genuinely nonperiodic small output or the section itself. The full fixed-W 14-step optimum remains 17..18 bits. Typed Port/BRC, time, path provenance and TRIADIC_CLOSURE_E are still outside the certified endpoint scope.
