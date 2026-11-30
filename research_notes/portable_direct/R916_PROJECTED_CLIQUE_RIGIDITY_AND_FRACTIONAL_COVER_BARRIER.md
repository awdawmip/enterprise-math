# R916 — Exact projected clique rigidity and fractional clique-cover barrier

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope and provenance

Continue R915@8a0ff3675e82969618e13f7290ca66a24daaf798, R904@737a186195725cb0a0a896121f13cafd6504ca9e and R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02. Fixed R895 W, M=14, fixed section/grouping, frozen scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389 unchanged. Global main@6b024d4d814bd2d181492c2d7635844d3641bb5e entry blobs matched immutable reads; global P000 V4, ACTIVE worldview, current research and portable rules read; frozen Source P000 V5 blob dc84bdae6595b5e237a2ad50d8b21916adb2e447 confirmed. Current control Source e0026fe8766bf7449a110859a814579d2cdbe434. Historical researcher EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91; current private capability not verified, read of earlier recovery request r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND in this transport. Owner inventory request r3-20261130-1348-running-read SUCCEEDED, as_of 2026-11-30T13:50:05.930662Z, RUNNING filter empty, execution_authorized=false. Independent informed portable research, no Task/CLAIM/Result mutation or adoption of another owner. Auxiliary finite-field endpoint graph, not native BRC physical dynamics.

## Exact theorem

Let G_t have vertices (j,s) with j=0,...,25 and s in F61, and edges (i,s)--(j,s+d) for projected forbidden patterns d=a+t*b mod61 (or d=b for t=61). This is exactly R915's common-phase projection. Directions 0,24,61 have loops, already excluded. For each of the remaining 59 directions:
- omega(G_t)=26.
- Every clique meeting at least two distinct phase columns has size at most 18. The exact maximum mixed clique size is 15,16,17,18 for 13,26,17,3 directions respectively.
- The only cliques of size 26 are the 61 full phase columns, because every such column is a clique by the 650 zero-displacement patterns.

Proof of the finite upper bounds: translation s->s+c is an automorphism, so every nonempty clique has a translate containing a vertex (i,0). For the unrestricted maximum enumerate all 26 possible anchors (in the primary algorithm also exclude lower-index phase-zero vertices, since one can select the minimum phase-zero group). For a mixed clique choose a pair in different columns, translate the first to phase zero, and enumerate every such ordered adjacent pair (i,0),(j,d), d!=0. All remaining vertices must belong to the intersection of the two adjacency masks. In either search, a greedy proper coloring of the remaining candidate-induced graph is an upper bound on the number of vertices that can extend a clique. In reverse color order, deleting each tested candidate leaves a subset of a prefix with the recorded color-count bound. Recurse by intersection with its neighbors; prune only when the upper bound cannot improve the known incumbent. This partitions/exhausts all possible extensions. For the unrestricted case the known incumbent 26 is a full column; for mixed cases start with a cross-column edge and update only on actual clique witnesses. No executed search reached its node cutoff. All mixed witness sizes and every pairwise edge were separately checked against the original projected pattern set.

## New obstruction to an entire proof method

The clique relaxation of the independent-set problem is
maximize sum_v x_v subject to x_v>=0 and sum_{v in C}x_v<=1 for EVERY clique C of G_t.
Its exact optimum is 61 for every viable direction. Upper bound: sum the 61 phase-column constraints. Lower bound: x_v=1/26 is feasible by omega=26 and has objective 1586/26=61. Equivalently the optimal fractional clique-cover weight is exactly 61. For any nonnegative weighted clique cover (each vertex covered to weight at least 1), write W=sum_C w_C, W_m=sum_{mixed C} w_C. Then 1586 <= sum_C |C|w_C <=26W-8W_m, hence W >=61+(4/13)W_m. At optimum W=61 all weight is on full phase columns (any smaller pure clique also incurs a strict deficit). Every column then has weight exactly 1. Thus the optimal fractional clique cover is unique after duplicate clique entries are merged.

This rules out improving the alpha<=61 bound, let alone R915's desired alpha<=49, by any ordinary clique inequality relaxation, clique cover, weighted fractional clique cover, or stronger enumeration of cliques alone on this full projected graph. It does NOT give alpha=61; the integrality gap remains unresolved. Additional non-clique valid inequalities, conditional branching, or a changed encoding representation are needed. The common-phase 32-color problem and general 17..18-bit fixed-map bound remain open.

## Exact executed input and results

Regenerate only G3/G4 using R902's C++ listing: visit all nonzero even-L1 differences of norm <=28; retain the G3 and G4 mask arrays (no G2 calculation required). Use the R904 fixed section and grouping and its witness transformation; insert the 650 certified G2 zero-displacement cross-group patterns. Write all patterns as sorted lines of four space-separated decimal integers and a final newline. Actual regeneration: 26,751,368 differences; eligible G3/G4 17,628/52; contributing witnesses 13,342/664; exactly 12,670 distinct patterns, reversal verified. patterns.txt SHA256 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f, identical to R915.

Primary unrestricted search: 180,273 recursive calls across 59 directions. All best=26 and cutoff=false. Output clique.txt SHA256 db78217f9d31fb101bb5ff40edfff6993747810ea14bc7d08563867bd067235b.
Separate Python implementation, group-major indexing, reversed greedy order and no minimum-anchor-group exclusion: 195,203 recursive calls; all 59 directions reject size 27, 3 loops. verify_clique.txt SHA256 9e14c6258f375216876de8911b94bae83fbd50066ac54470aa02a9d0f7044bee.
Mixed clique exact search: 10,799,443 recursive calls, no cutoff. mixed.txt SHA256 642b84ab88b509aa5273f851ef7fd52fb95634b8287ae33776325a2e1b12e436. Exact maxima 18 at t=18,20,25. Separate direct modular-difference witness check passed all 59 maximal-size witnesses; this latter check verifies the lower bounds, not independently the mixed upper bounds. All checks are author computations, not independent review. Auxiliary two-phase calculation found a perfect matching of nonedges between every pair of distinct phase columns for all viable directions (59*30 unsigned shifts); this is redundant given the exact clique theorem and is not load-bearing.

## Reproduction

The following C++ source consolidates the two executed variants; run g++ -O3 -std=c++17 clique.cpp -o clique; ./clique 0 61 > clique.txt; ./clique 0 61 mixed > mixed.txt. The argument selects the exact variant, without altering ordering or pruning.

~~~cpp
#include <bits/stdc++.h>
using namespace std;constexpr int n=1586,B=(n+63)/64;using S=array<uint64_t,B>;S adj[n];long long nodes;int best;bool cutoff;vector<int>cur,witness;const long long limit=2000000;
bool nonempty(const S&a){for(auto x:a)if(x)return true;return false;}void del(S&a,int v){a[v/64]&=~(1ULL<<(v%64));}void add(S&a,int v){a[v/64]|=1ULL<<(v%64);}int take(const S&a){for(int k=0;k<B;k++)if(a[k])return k*64+__builtin_ctzll(a[k]);return -1;}
void expand(S P){if(++nodes>limit){cutoff=true;return;}vector<int>v,c;int col=0;S U=P;while(nonempty(U)){col++;S Q=U;while(nonempty(Q)){int x=take(Q);v.push_back(x);c.push_back(col);del(Q,x);del(U,x);for(int i=0;i<B;i++)Q[i]&=~adj[x][i];}}for(int k=int(v.size())-1;k>=0;k--){if(int(cur.size())+c[k]<=best)return;int x=v[k];cur.push_back(x);S T;for(int i=0;i<B;i++)T[i]=P[i]&adj[x][i];if(nonempty(T))expand(T);else if(int(cur.size())>best){best=cur.size();witness=cur;}cur.pop_back();if(cutoff)return;del(P,x);}}
int main(int argc,char**argv){ifstream f("patterns.txt");vector<array<int,4>>P;array<int,4>a;while(f>>a[0]>>a[1]>>a[2]>>a[3])P.push_back(a);assert(P.size()==12670);int start=argc>1?atoi(argv[1]):0,end=argc>2?atoi(argv[2]):61;bool mixed=argc>3;for(int t=start;t<=end;t++){memset(adj,0,sizeof(adj));bool loop=false;for(auto [i,j,a,b]:P){int d=(t==61?b:a+t*b)%61;if(i==j&&d==0){loop=true;break;}for(int s=0;s<61;s++)add(adj[s*26+i],((s+d)%61)*26+j);}if(loop){cout<<t<<" loop\n";continue;}for(int i=0;i<n;i++)for(int j=0;j<n;j++)assert(bool(adj[i][j/64]>>(j%64)&1)==bool(adj[j][i/64]>>(i%64)&1));nodes=0;best=mixed?2:26;cutoff=false;witness.clear();if(mixed){for(int i=0;i<26&&!cutoff;i++)for(int j=26;j<n&&!cutoff;j++)if((adj[i][j/64]>>(j%64))&1){S Q;for(int k=0;k<B;k++)Q[k]=adj[i][k]&adj[j][k];cur={i,j};expand(Q);}}else{for(int i=0;i<26&&!cutoff;i++){S Q=adj[i];for(int j=0;j<i;j++)del(Q,j);cur={i};expand(Q);}}cout<<t<<' '<<best<<' '<<nodes<<' '<<cutoff;for(int x:witness)cout<<' '<<x;cout<<endl;}}
~~~

Separate executed Python upper-bound verification of omega=26:

~~~python
from collections import Counter
from hashlib import sha256
P=[tuple(map(int,l.split())) for l in open('patterns.txt')]
assert sha256(open('patterns.txt','rb').read()).hexdigest()=='6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f'
assert len(P)==len(set(P))==12670 and set(P)=={(j,i,-a%61,-b%61) for i,j,a,b in P}
N=1586;ALL=(1<<N)-1;calls=0;hist=Counter();results=[]
for t in range(62):
 D=[[set() for _ in range(26)] for _ in range(26)]
 for i,j,a,b in P:D[i][j].add((b if t==61 else a+t*b)%61)
 if any(0 in D[i][i] for i in range(26)):
  hist['loop']+=1;continue
 A=[0]*N
 for i in range(26):
  for s in range(61):
   v=i*61+s;A[v]=sum(1<<(j*61+(s+d)%61) for j in range(26) for d in D[i][j])
 assert all(0 not in D[i][i] for i in range(26)) and all(0 in D[i][j] for i in range(26) for j in range(26) if i!=j)
 def decide(cand,need):
  global calls
  calls+=1
  if need==0:return True
  if cand.bit_count()<need:return False
  C=cand;classes=[]
  while C:
   free=C;cl=0
   while free:
    v=free.bit_length()-1;bit=1<<v;cl|=bit;C^=bit;free&=~(bit|A[v])
   classes.append(cl)
  if len(classes)<need:return False
  for k in range(len(classes)-1,need-2,-1):
   q=classes[k]
   while q:
    bit=q&-q;q^=bit;v=bit.bit_length()-1
    if decide(cand&A[v],need-1):return True
    cand^=bit
  return False
 before=calls
 assert not any(decide(A[i*61],26) for i in range(26)),t
 results.append((t,calls-before));hist[26]+=1
 print(t,calls-before,flush=True)
print('hist',hist,'calls',calls)
~~~

Mixed witness direct verification:

~~~python
from collections import Counter
from hashlib import sha256
P=[tuple(map(int,l.split())) for l in open('patterns.txt')]
rows=[l.split() for l in open('mixed.txt')];hist=Counter();calls=0
assert [int(r[0]) for r in rows]==list(range(62))
for r in rows:
 t=int(r[0]);D={(i,j,(b if t==61 else a+t*b)%61) for i,j,a,b in P}
 if r[1]=='loop':assert any(i==j and d==0 for i,j,d in D);continue
 k,n,cut=map(int,r[1:4]);v=list(map(int,r[4:]));assert cut==0 and len(v)==len(set(v))==k and len({x//26 for x in v})>1
 assert all((x%26,y%26,(y//26-x//26)%61) in D for x in v for y in v if x!=y)
 hist[k]+=1;calls+=n
assert hist=={15:13,16:26,17:17,18:3}
print(hist,calls,sha256(open('mixed.txt','rb').read()).hexdigest())
~~~

## Next

Do not repeat balanced interval searches or unconditioned clique-cover optimization on G_t. Investigate non-clique rank inequalities, e.g. exact upper bounds for induced subgraphs on selected sets of phase columns followed by translation averaging: if an induced graph on columns S has independence <=a, then  |S|*alpha(G_t)<=61*a by counting translated copies, so a/|S|<=49/61 would suffice. This is a concrete candidate method, not an achieved bound. Alternatively branch on fixed phase/group assignments and use conditional bounds, which are not covered by the full-graph LP barrier. No formal Result, native time/path/Port/BRC claim or independent review.
