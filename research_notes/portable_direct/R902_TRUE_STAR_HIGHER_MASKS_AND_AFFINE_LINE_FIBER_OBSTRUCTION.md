# R902 - Exact higher STAR conflict masks and an affine-line fiber obstruction to 17-bit recoding

2026-11-30 Asia/Shanghai. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_EXHAUSTIVE_CHECK / NOT_REVIEWED.
Researcher EM-DIRECT-82A007 / TASK_RESEARCH, own RA-708BCC309CE076D8BB599B91. Actual own recovery r3-20261130-r902-own-recovery confirms original registration SUCCEEDED and no runs; execution_authorized=false. R901 original owner query SUCCEEDED, empty RUNNING filter at 2026-11-29T22:26:21.593699Z. Current r3-20261130-r902-running-read last observed QUEUED / SOURCE_LOCK_BUSY; preserve original request. Independent portable research; no shared claim/control mutation.

## Inputs and scope

R901@cbda3db2f7e5e9756fd26e94fadaf6ded46bf96c is the exact predecessor and defines the true affine graph G2, the 61-level masks and the local permutation witness. R900@a503fe57d839ccc0a1534b011e66db890e91a31c corrects the translation assumption. Activity main read blob eab4273fea9ea3e3be9ed9113956953bb93341a8 has R901 as last checkpoint. Frozen science unchanged a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5, X6 torsor, centered slice and joint observer contract read. Generated EM_FOUNDATION_STARTUP.json at that pin returned 404; constituent sources read, no scientific rebase. Global entry files verified at immutable main@4598cbb0d559438a831426a0539b70a3d93ead1a with unchanged entry blobs; global P000 V4, ACTIVE worldview machine contract, current method/continuation/portable/role and activity/journal rules consulted. Auxiliary exact integer/finite field observer coding, not a native BRC physical simulation, time bridge or path quotient.

## 1. All three exact conflict masks

Use edge order AB,AC,AD,BC,BD,CD. Let W be the fixed R895 3x6 matrix modulo 61 given in the verifier, T(z)=Wz, g=(15,34,47), L=gT(z). The A and B observations are labeled min-zero triples; C and D are sorted min-zero triples. At horizon M=14, any distinct pair of endpoints reachable from a common exact-M-step anchor has a nonzero even L1 difference of norm at most 28; conversely any such difference has some common anchor by R901. Let G_k be the graph on F_61^3 where an edge means an actual realizable pair with >=k equal STARs. R901's mask B2(r) records its adjacency at origin level L. We now compute B3,B4 exactly.

For a fixed d, A and B equalities constrain d only. C,D require local triple sums divisible by 3. Define a(d) as the number of these four predicates. If a(d)<k there is no k-STAR witness. If A+B+min(1,C+D)>=k, choose k equalities with at most one sorted STAR. Such a witness realizes every origin residue: for one sorted STAR the complementary triple of W is invertible (determinants 53,29 mod61 by R901). If that inequality fails but a(d)>=k, every witnessing subset uses BOTH sorted STARs. Labeled predicates add no constraints on z, so use exactly the R901 CD mask. Briefly center each local difference triple (a,b,c) by its integer mean; if a centered component vanishes the mask is full by a feasible transposition/free cycle with nonzero gW coefficient. Otherwise the only feasible permutations are the two 3-cycles, contributing local levels u*c-v*b and -u*a+v*c (mod61), using u,v=(18,58) for C and (46,13) for D. Add the two contributions. The common depth and AB-axis translations generate ker g on V. Union over all differences yields exact masks for G2,G3,G4. All k-subset witnesses, not just all predicates simultaneously, are included.

A recoder F=(f1,f2,f3) must have f_i different at every G4 edge, each pair (f_i,f_j) different at every G3 edge and the triple different at every G2 edge. Conversely these conditions imply joint block distance >=3 because each actual pair with k equal STARs must have >=k-1 different side blocks for k=2,3,4; k<=1 already gives distance >=3 from the four primary blocks. R895 precludes zero-residue conflict with two equal STARs. Thus these are exact constraints and no arbitrary translation assumption is used.

Actual C++ exhaustive results, all 26,751,368 oriented nonzero even-norm differences through 28:
| k | eligible differences | full directions | partial | empty | missing level-directions |
|---|---:|---:|---:|---:|---:|
|2|3044612|226712|268|0|8024|
|3|17628|6198|11146|209636|13423594|
|4|52|8|44|226928|13845116|

All 226980 nonzero directions and all 61 levels checked for reversal symmetry B_k(r)[L]=B_k(-r)[L+g r] and nesting B4 subset B3 subset B2. G2 agrees exactly with R901's prior independent result.

## 2. Affine-line fiber theorem: a 5-bit block cannot coexist with two affine linear output blocks

Theorem. At M=14 with the fixed R895 residue map T, no 5+6+6 bit recoder can have two retained outputs that are affine-linear F_61-valued functions of T. This holds even if the 5-bit output is an arbitrary function of the entire T and of its origin level. More strongly, a joint output-pair partition into full affine lines, even with direction varying between fibers, cannot be completed by a 32-symbol third output.

Proof. Let two retained outputs be fixed on an affine line in V. The third output must properly color the G2-induced graph on that line. The number of colors is 61 minus the maximum total savings in partitioning the line into complement cliques (a size-s clique saves s-1 colors). Consider every projective direction, using representatives whose first nonzero coordinate equals 1. There are 61^2+61+1=3783 directions. In ker g there are 62 directions. At level L=7, R901 and the new full mask check show all nonzero differences within ker g have full adjacency at that level. Thus any within-level line at L=7 needs 61 colors.

The other 3721 directions cross every level exactly once. For each such direction r, every parallel line has exactly the same complement graph on 61 levels, with edge i,j iff B2((j-i)/(g r) r)[i]=0. This follows directly from the exact compressed adjacency relation, no translation across levels. For the 3599 directions without any missing edges, 61 colors are required. For the remaining 122 directions, enumerate their complete induced complement graphs. By R901's global no-K4 result (also checked directly in the Python program), cliques have size at most 3. Let S be any subset of vertices. The optimum saving f(S) is additive over disconnected components. For a chosen v in S, its clique is exactly one of: singleton; pair with neighbor u; triangle with adjacent neighbors u,w. Recursively maximize f(S-v), 1+f(S-{v,u}), 2+f(S-{v,u,w}). This exhausts every partition and gives exact optimum, not a heuristic. The actual maximal saving over all cross directions is 28, so every cross-level affine line needs >=33 colors. Two directions attain 28, so the lower bound 33 is sharp for the cross-line aggregate subproblem.

For any partition into affine lines, the line containing a chosen level-7 vertex is either within level 7, requiring 61 colors, or crosses levels, requiring at least 33. Thus a 32-symbol block is impossible. Two independent affine-linear outputs have precisely such fibers. If their linear parts have rank at most 1, their common fibers contain full affine lines, and we can take one through a level-7 vertex, with the same obstruction. Permuting output blocks does not change the argument. This establishes an exact obstruction to the proposed level-dependent folding route even before G3/G4 constraints are considered. R895 provides 18 bits in this restricted class. It does NOT establish 18 bits for unrestricted joint recoding; the 17..18 fixed-map true-graph interval from R901 remains open.

## 3. Exact computational evidence

C++ enumerates each oriented difference exactly once for each even norm, with remaining budget fixed in the sixth coordinate. Generates 122 nonempty cross-line complement graphs; direction count 62+3721=3783. At most 70 complement edges per cross line; maximizer direction (1,58,16). The actual histogram of exact maximum clique-partition savings (including 3599 zero graphs) from Python is:
[(0,3599),(12,1),(14,2),(15,6),(16,3),(17,14),(18,14),(19,10),(20,21),(21,15),(22,16),(23,5),(24,11),(25,1),(26,1),(28,2)].
Top directions: (1,59,1) saving 28, (1,58,16) saving 28, (1,27,22) saving 26, (1,35,40) saving 25. 25195 memoized induced-subset states in total. The single triangle-containing cross-line graph is (1,27,22), with 12 triangles and 60 edges; an additional NetworkX maximum matching calculation plus exhaustive disjoint triangle-subset enumeration (1728 feasible subsets) independently gave saving 26. All 121 other nonempty graphs were triangle-free; their independently computed maximum matching counts agree with the Python clique-packing recursion. No assertion failures. This is author verification, not an independent reviewer. No runtimes or native physics implied.

Reproduction: save C++ and Python blocks below as r902.cpp and r902_pack.py; compile g++ -O3 -std=c++17 r902.cpp -o r902; run ./r902 then python r902_pack.py in one directory. All operations are exact integers. The compact reproduction listing uses the same enumeration and recurrence as executed, with an added graph edge count assertion and directory-relative output path.

```cpp
#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
const int p=61,N=p*p*p; const U FULL=(1ULL<<p)-1;
int W[3][6]={{19,20,30,48,10,17},{1,21,9,58,45,43},{1,45,42,40,45,19}},d[6];
U masks[3][N]; long long countd=0,eligible[3]={};
int mod(int x){return (x%p+p)%p;}
int id(int a,int b,int c){return (mod(a)*p+mod(b))*p+mod(c);}
array<int,3> vec(int x){return {x/p/p,x/p%p,x%p};}
int lev(int r){auto v=vec(r);return mod(15*v[0]+34*v[1]+47*v[2]);}
int scale(int r,int k){auto v=vec(r);return id(v[0]*k,v[1]*k,v[2]*k);}
int inv(int x){for(int k=1;k<p;k++)if(mod(k*x)==1)return k;abort();}
U local(int a,int b,int c,int u,int v){
 int h=(a+b+c)/3;a-=h;b-=h;c-=h;
 if(!a||!b||!c)return FULL;
 return (1ULL<<mod(u*c-v*b))|(1ULL<<mod(-u*a+v*c));
}
U cd(){U x=local(d[1],d[3],d[5],18,58),y=local(d[2],d[4],d[5],46,13);
 if(x==FULL||y==FULL)return FULL;U b=0;
 for(int i=0;i<p;i++)if(x>>i&1)for(int j=0;j<p;j++)if(y>>j&1)b|=1ULL<<mod(i+j);
 return b;
}
void visit(){
 countd++;
 bool A=d[0]==d[1]&&d[0]==d[2],B=d[0]==d[3]&&d[0]==d[4],
 C=(d[1]+d[3]+d[5])%3==0,D=(d[2]+d[4]+d[5])%3==0;
 int a=A+B+C+D;if(a<2)return;int t[3]={};
 for(int i=0;i<3;i++)for(int j=0;j<6;j++)t[i]+=W[i][j]*d[j];
 int r=id(t[0],t[1],t[2]);assert(r);U c=0;
 for(int k=2;k<=a;k++){
  eligible[k-2]++;
  if(A+B+min(1,int(C+D))>=k)masks[k-2][r]=FULL;
  else {if(!c)c=cd();masks[k-2][r]|=c;}
 }
}
void rec(int i,int left){
 if(i==5){d[i]=left;visit();if(left){d[i]=-left;visit();}return;}
 for(int x=-left;x<=left;x++){d[i]=x;rec(i+1,left-abs(x));}
}
int main(){
 for(int m=1;m<=14;m++)rec(0,2*m);
 cout<<"count "<<countd<<"\n";
 for(int k=0;k<3;k++){
  int f=0,h=0,e=0;long long miss=0;
  for(int r=1;r<N;r++){
   U b=masks[k][r];f+=b==FULL;h+=b&&b!=FULL;e+=!b;miss+=p-__builtin_popcountll(b);
   if(k)assert((b&~masks[k-1][r])==0);
   for(int l=0;l<p;l++)assert(((b>>l)&1)==((masks[k][scale(r,60)]>>mod(l+lev(r)))&1));
  }
  cout<<"G"<<k+2<<" eligible "<<eligible[k]<<" full "<<f<<" partial "<<h<<" empty "<<e<<" missing "<<miss<<"\n";
 }
 int nker=0,ncross=0,maxedge=0,arg=0,maxwithin=0,withany=0;map<int,int> hist;
 ofstream out("r902_edges.txt");
 for(int r=1;r<N;r++){
  auto v=vec(r);int first=v[0]?v[0]:v[1]?v[1]:v[2];if(first!=1)continue;
  int l=lev(r);
  if(!l){
   nker++;int missing=0;
   for(int k=1;k<p;k++){
    assert(masks[0][scale(r,k)]>>7&1);
    missing+=p-__builtin_popcountll(masks[0][scale(r,k)]);
   }
   maxwithin=max(maxwithin,missing);continue;
  }
  ncross++;int edges=0;
  for(int k=1;k<p;k++)edges+=p-__builtin_popcountll(masks[0][scale(r,k)]);
  assert(edges%2==0);edges/=2;hist[edges]++;withany+=edges>0;
  if(edges){
   out<<r<<" ";
   int observed=0;
   for(int i=0;i<p;i++)for(int j=i+1;j<p;j++){
    int delta=scale(r,mod((j-i)*inv(l)));
    if(!(masks[0][delta]>>i&1)){out<<i<<","<<j<<" ";observed++;}
   }
   assert(observed==edges);out<<"\n";
  }
  if(edges>maxedge){maxedge=edges;arg=r;}
 }
 auto av=vec(arg);
 cout<<"ker "<<nker<<" cross "<<ncross<<" withany "<<withany<<" max edges "<<maxedge<<" direction "<<av[0]<<","<<av[1]<<","<<av[2]<<" maxwithin "<<maxwithin<<"\n";
 for(auto [k,v]:hist)cout<<k<<":"<<v<<" ";cout<<"\n";
}
```

```python
from collections import Counter
from functools import lru_cache

def pack(edges):
    adj=[0]*61
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    def bits(s):
        while s:
            b=s&-s; yield b.bit_length()-1; s^=b
    @lru_cache(None)
    def f(s):
        if not s:return 0
        comp=s&-s; frontier=comp
        while frontier:
            nxt=0
            for v in bits(frontier):nxt|=adj[v]
            frontier=nxt&s&~comp;comp|=frontier
        if comp!=s:return f(comp)+f(s^comp)
        v=min(bits(s),key=lambda u:(adj[u]&s).bit_count());rest=s^(1<<v)
        ans=f(rest)
        for u in bits(adj[v]&rest):
            r=rest^(1<<u);ans=max(ans,1+f(r))
            for w in bits(adj[v]&adj[u]&r):ans=max(ans,2+f(r^(1<<w)))
        return ans
    for v in range(61):
        for u in bits(adj[v]):
            c=adj[v]&adj[u]
            for w in bits(c):assert not adj[w]&c
    return f((1<<61)-1),f.cache_info().currsize

if __name__=='__main__':
    hist=Counter({0:3599});best=[]
    for line in open('r902_edges.txt'):
        r,*pairs=line.split();r=int(r);edges=[tuple(map(int,x.split(','))) for x in pairs]
        val,states=pack(edges);hist[val]+=1;best.append((val,(r//3721,r//61%61,r%61),states))
    print('exact savings histogram',sorted(hist.items()))
    print('top',sorted(best,reverse=True)[:6])
    print('total states',sum(x[2] for x in best))
    assert max(hist)==28 and sum(hist.values())==3721
```

## 4. Next question

A 17-bit full fixed-map solution must alter the retained pair fibers rather than merely change the folding on one linear coordinate: e.g. a nonlinear rearrangement of at least one of the two larger blocks, with non-affine fibers, or a different bit allocation. Exploit B3/B4 exact masks to constrain these rearrangements. A 5+6+6 candidate needs G2 triple injectivity, G3 pair compatibility and G4 single compatibility. An arbitrary aggregate coloring cannot be promoted to a three-block code. General new W and anchor-conditioned coding remain open. Retain typed Port/BRC observers, path provenance, TRIADIC_CLOSURE_E and physical time as unresolved. Preserve R900 correction and existing source bytes.
