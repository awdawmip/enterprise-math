# R917 — Short arithmetic-progression rank cuts cannot resolve the common-phase 32-color question

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_WITNESS_CHECK / NOT_REVIEWED.

## Scope and provenance

Continuation of R916@7036272969082d0dc87b317bcf7d2ff4d6333101, R915@8a0ff3675e82969618e13f7290ca66a24daaf798, R904@737a186195725cb0a0a896121f13cafd6504ca9e and R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02. Fixed R895 W, M=14, R904 section/grouping and frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389 unchanged. Global entries verified at immutable main@642ab78058d55498397a071d993c580dcbfca815 (both entry blobs matched); global P000 V4 projection checked against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview, frozen Source P000 V5 blob dc84bdae6595b5e237a2ad50d8b21916adb2e447, joint observer, signed torsor, centered slice and applicable research/portable rules read. Current heartbeat naming contract read at main; absent at old frozen pin, not a scientific rebase. Static finite-field auxiliary endpoint graph, not native Port/BRC physical computation or time/path dynamics; no change in P000 or observer scope.

GitHub authenticated login awdawmip; collaborator permission admin. Owner inventory request r3-20261130-1419-running-read SUCCEEDED, as_of 2026-11-30T14:19:44.136859Z, Source 2ce59bf3bb8ba1bc9be36a177f9dfe19cdc67205, RUNNING-filter tasks empty, execution_authorized=false. Historical researcher EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91; current original recovery receipt r3-20261130-r904-own-recovery returned CONTROL_REQUEST_NOT_FOUND on this transport, no private capability verified and no substitute identity created. Independent portable research; no Task/CLAIM/Result mutation. Activity binding remains pending.

## Theorem

Let G_t be the R916 projected graph with vertices (j,s), 0<=j<26, s in F61, for any t in {1,...,60} excluding 24. For each arithmetic progression S={a+m*h: 0<=h<L} with m nonzero and 1<=L<=25, the induced subgraph on ALL 26 groups at the phases S satisfies

    alpha(G_t[S]) >= ceil(50 L / 61).

Indeed the executed witnesses certify the stronger uniform ratio

    61 alpha(G_t[S]) / L >= 854/17 > 50

for all those S (including the trivial L=1 case). For 31 directions the minimum ratio of our explicit witnesses is 854/17; for the other 28 it is 1159/23. These are guaranteed lower bounds, not exact independence numbers.

Proof: translation is an automorphism, and replacing m by -m changes S only by a translation. Thus for each of the 59 loop-free directions, the 30 unsigned steps and lengths 2 through 25 exhaust the required nontrivial settings (42,480). The construction below returns explicit independent vertex sets; every pair is checked in both orientations against the original projected modular differences. Each phase is occupied at most once. Coverage is checked by exact set equality, and every accepted witness has at least the stated target size. L=1 has an independent singleton. This is a finite constructive theorem, not an inference from greedy search failure.

## Consequence: simultaneous rank-LP barrier

The R916 translation-average implication is |S| alpha(G_t) <= 61 alpha(G_t[S]). To prove alpha(G_t)<=49 by this implication requires 61 alpha(G_t[S])/|S| < 50 (the exact floor threshold). The theorem excludes every short AP window L<=25, not merely L=20.

More strongly, consider the full independent-set clique relaxation plus ALL rank inequalities sum_{(j,s):s in S} x_(j,s) <= alpha(G_t[S]) for AP S of length at most 25, including every translate, every step and every combination of these constraints. The constant vector x= (854/17)/1586 is feasible. For a full-column AP its left-hand side is 26 L x = (854/17)L/61, bounded by the certified witness. For any clique the R916 maximum size 26 gives sum<=26x<1. Objective=854/17. In the 28 directions with the stronger certified ratio replace 854/17 by 1159/23. Thus even arbitrary nonnegative weighting of these inequalities cannot derive the desired upper bound 49 or an LP bound strictly below 50. This does NOT preclude using these cuts with integral branching or other inequalities. It also does not assert alpha(G_t)>=50. Whole-graph independent sets in exploratory greedy trials are much smaller (26..29); no maximum is proved. The 17..18 bit general fixed-map interval and common-phase 32-colorability remain open.

## Actual execution

Regenerated only G3/G4 masks as in R916: 26,751,368 nonzero even L1 differences through 28, eligible G3/G4 17,628/52, quotient witness counts 13,342/664; inserted R904's 650 certified ordered G2 zero-displacement cross-group patterns. Exactly 12,670 patterns, reversal verified; sorted patterns.txt SHA256 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f, identical to R915/R916. Use the R902 C++ enumeration and R904 explicit section; omit G2 recomputation and insert all i!=j patterns (i,j,0,0). The pattern output is sorted decimal lines with single spaces and final newline.

Greedy witness generator: 147,377 trials across 42,480 settings; 301 missed targets (L=22:1, L=24:14, L=25:286). Bounded DFS recovered ALL 301 (1,262 + 16,634 + 3,715,450 nodes = 3,733,346; maximum 283,813; the final budgets were 50,000 for L=22,24, and 2,000,000 for L=25). Separate Python exact verifier checked all greedy and repair witnesses: 3,853,279 unordered pairs, both directed modular checks for every pair; all 42,480 final settings passed. This is an author computation and separate author verifier, not independent review.

Exploratory (NOT load-bearing): greedy alone reached the threshold in only 2/1770 settings at L=30, and 0/1770 at L=35 and L=40, with 100 trials per setting. This is not an infeasibility certificate; these larger windows remain open. Do not infer their ranks from failure.

## Reproduction

Given patterns.txt with the hash above, save the next two blocks as rank.cpp and repair.cpp, compile with g++ -O3 -march=native, then run:
```sh
for L in $(seq 2 25); do ./rank $L 100 > rank$L.txt; done
./repair 22 50000 > repair22.txt
./repair 24 50000 > repair24.txt
./repair 25 2000000 > repair25b.txt
python verify_rank.py
```

Executed rank.cpp:
```cpp
#include <bits/stdc++.h>
using namespace std;using U=uint32_t;const U FULL=(1u<<26)-1;U D[61][26],E[61][26];mt19937 rng(9173);int pop(U u){return __builtin_popcount(u);}int mod(int x){return (x%61+61)%61;}
vector<pair<int,int>> greedy(int L,int iter){U dom[61];fill(dom,dom+L,FULL);vector<pair<int,int>> I;while(true){int s=-1,ss=INT_MAX;for(int i=0;i<L;i++)if(dom[i]){int score=pop(dom[i])*(iter%3==0?16:iter%3==1?4:1)+int(rng()%16);if(score<ss){ss=score;s=i;}}if(s<0)break;int v=-1,vs=INT_MAX;for(U q=dom[s];q;q&=q-1){int a=__builtin_ctz(q),loss=0;for(int j=0;j<L;j++)if(j!=s){int before=pop(dom[j]),after=pop(dom[j]&~E[mod(j-s)][a]);loss+=before-after+(before&&!after?30:0);}int score=loss*(iter%3==0?8:iter%3==1?3:1)+int(rng()%24);if(score<vs){vs=score;v=a;}}I.push_back({s,v});dom[s]=0;for(int j=0;j<L;j++)dom[j]&=~E[mod(j-s)][v];}return I;}
int main(int argc,char**argv){int L=atoi(argv[1]),rounds=atoi(argv[2]);int target=(50*L+60)/61;ifstream f("patterns.txt");vector<array<int,4>>P;array<int,4>a;while(f>>a[0]>>a[1]>>a[2]>>a[3])P.push_back(a);assert(P.size()==12670);for(int t=0;t<62;t++){memset(D,0,sizeof(D));bool loop=false;for(auto [i,j,a,b]:P){int d=mod(t==61?b:a+t*b);if(i==j&&d==0){loop=true;break;}D[d][i]|=1u<<j;}if(loop)continue;for(int step=1;step<=30;step++){for(int i=0;i<61;i++)copy(D[i*step%61],D[i*step%61]+26,E[i]);vector<pair<int,int>> best;int it=0;for(;it<rounds;it++){auto I=greedy(L,it);if(I.size()>best.size())best=I;if(int(best.size())>=target)break;}cout<<t<<' '<<step<<' '<<L<<' '<<best.size()<<' '<<min(rounds,it+1);for(auto [s,v]:best)cout<<' '<<s<<' '<<v;cout<<'\n';}}}
```

Executed repair.cpp:
```cpp
#define main rank_main
#include "rank.cpp"
#undef main
long long nodes;int target,lim;vector<pair<int,int>> cur,ans;
bool dfs(array<U,61> dom,int L){if(++nodes>lim)return false;if((int)cur.size()>=target){ans=cur;return true;}int active=0,s=-1,ss=INT_MAX;for(int i=0;i<L;i++)if(dom[i]){active++;int score=pop(dom[i]);if(score<ss){ss=score;s=i;}}if(int(cur.size())+active<target)return false;vector<pair<int,int>> order;for(U q=dom[s];q;q&=q-1){int a=__builtin_ctz(q),loss=0;for(int j=0;j<L;j++)if(j!=s){int before=pop(dom[j]),after=pop(dom[j]&~E[mod(j-s)][a]);loss+=before-after+(before&&!after?30:0);}order.push_back({loss,a});}sort(order.begin(),order.end());dom[s]=0;for(auto [loss,v]:order){auto d=dom;for(int j=0;j<L;j++)d[j]&=~E[mod(j-s)][v];cur.push_back({s,v});if(dfs(d,L))return true;cur.pop_back();if(nodes>lim)return false;}return dfs(dom,L);}
int main(int argc,char**argv){int L=atoi(argv[1]);lim=atoi(argv[2]);target=(50*L+60)/61;ifstream f("patterns.txt");vector<array<int,4>>P;array<int,4>a;while(f>>a[0]>>a[1]>>a[2]>>a[3])P.push_back(a);ifstream r("rank"+to_string(L)+".txt");string line;while(getline(r,line)){istringstream in(line);int t,step,l,k,it;in>>t>>step>>l>>k>>it;assert(l==L);if(k>=target)continue;memset(E,0,sizeof(E));for(auto [i,j,a,b]:P){int d=mod(a+t*b);for(int h=0;h<61;h++)if(h*step%61==d){E[h][i]|=1u<<j;break;}}array<U,61> dom{};fill(dom.begin(),dom.begin()+L,FULL);nodes=0;cur.clear();ans.clear();bool ok=dfs(dom,L);cout<<t<<' '<<step<<' '<<L<<' '<<ans.size()<<' '<<nodes;for(auto [s,v]:ans)cout<<' '<<s<<' '<<v;cout<<endl;}}
```

Separate executed verify_rank.py:
```python
from itertools import combinations
from collections import Counter
from fractions import Fraction
from hashlib import sha256
P=[tuple(map(int,l.split())) for l in open('patterns.txt')]
assert sha256(open('patterns.txt','rb').read()).hexdigest()=='6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f'
D={t:{(i,j,(b if t==61 else a+t*b)%61) for i,j,a,b in P} for t in range(62)}
T={t for t in D if not any(i==j and d==0 for i,j,d in D[t])};assert set(D)-T=={0,24,61}
expected={(t,m) for t in T for m in range(1,31)}
counts=Counter();best=Fraction(61);bestset=[];min_by_t={t:Fraction(61) for t in T};pairchecks=0;trials=0;repairs=0;repairnodes=0
for L in range(2,26):
 target=(50*L+60)//61
 def rows(path):
  global pairchecks
  out={}
  for line in open(path):
   t,m,l,k,n,*pairs=map(int,line.split());key=(t,m);assert key in expected and key not in out and l==L
   I=list(zip(pairs[::2],pairs[1::2]));assert len(pairs)==2*k and len({s for s,v in I})==k and all(0<=s<L and 0<=v<26 for s,v in I)
   for (s,i),(r,j) in combinations(I,2):
    assert (i,j,((r-s)*m)%61) not in D[t] and (j,i,((s-r)*m)%61) not in D[t];pairchecks+=1
   out[key]=(k,n,I)
  print(path, len(out), sha256(open(path,'rb').read()).hexdigest())
  return out
 a=rows(f'rank{L}.txt');assert set(a)==expected;trials+=sum(n for k,n,I in a.values());bad={key for key,(k,n,I) in a.items() if k<target}
 if bad:
  b=rows(f'repair{L}'+('b' if L==25 else '')+'.txt');assert set(b)==bad;repairs+=len(b);repairnodes+=sum(n for k,n,I in b.values());a.update(b)
 assert all(k>=target for k,n,I in a.values())
 for (t,m),(k,n,I) in a.items():
  counts[L]+=1;v=Fraction(61*k,L);min_by_t[t]=min(min_by_t[t],v)
  if v<best:best=v;bestset=[]
  if v==best:bestset.append((t,m,L,k))
print('coverage',sum(counts.values()),'pairs',pairchecks,'trials',trials,'repairs',repairs,'repair_nodes',repairnodes)
print('uniform lower bound',best, 'count',len(bestset),'examples',bestset[:10]);print('by direction',sorted(Counter(min_by_t.values()).items()))
```

Output hashes for selected load-bearing files (full witness files are regenerated by the deterministic listings, not claimed uploaded as separate artifacts):
rank17.txt 2d4ac4f5fe2c0080cf57a7705445b25366619cbdc966a7f5e215933846bc61ad
rank20.txt aa885960233efc718d4017c0308920bdbaaa82ade10d4532ba6dc8df51d5de5d
rank22.txt 549144bcb0ce0faf122ffcef1255c519dd293b5121e988e521ee967151fe5d53
repair22.txt 90fdabd3ee7f1f463fdde1477bea22d67ce58572a8e16468729b62e981529746
rank23.txt cc1ccb8160ca5264d981b5f1e50aadd9453430a1e7bc9aeb1347f664f7ad3830
rank24.txt 18e46418f3cde585f2d47fa93c174bd3e5ccd430eb864e01d0886308f100c17c
repair24.txt 8caa69adf276c37e783b6acb0fd31e5df6f447dbb0da1ee2cb248ea235902218
rank25.txt c4a853509529c25a5a14d80d4782bfe6ac200f1b6af793f0f5b85d0f7f9199f1
repair25b.txt b69c54ef84df426970745dc64a3ea5dccf404d5a4095c0b3cd7802a3474511f5
Final verifier: coverage 42480 pairs 3853279 trials 147377 repairs 301 repair_nodes 3733346; uniform lower bound 854/17, attained by 42 final witnesses; by direction [(854/17,31),(1159/23,28)].

## Next

Do not redo short AP rank cuts or clique-only optimization. Investigate L>=26, in particular 30 or more phase columns, and non-AP subsets, using exact branch-and-bound with target ceil(50 L/61) rather than assuming a greedy failure proves a rank bound. Consider a genuinely different conditional branching or higher-order relaxation retaining joint phase/group constraints. No formal Result, independent Review, native time/path/Port/BRC claim or general 17-bit closure.
