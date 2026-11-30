# R915 — Disjoint obstruction packing and arbitrary noninterval shape rigidity

2026-11-30. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED.

## Scope, inputs, control

Continue R914@7e32bea036c9700d7868b2db06f00b05ab7d41ad, R904@737a186195725cb0a0a896121f13cafd6504ca9e and R902@f63f70b18cb3af4c12871c62450ccd6d29ea9e02. Fixed R895 map, M=14, fixed R904 section/grouping and frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389 remain unchanged. Global entry blobs verified at immutable main@15dc3131d98c69210aa5682a88ca452128d0e85b; ACTIVE worldview, P000 V4, frozen P000 V5 (dc84bdae6595b5e237a2ad50d8b21916adb2e447), signed torsor, centered slice, joint observer and current research rules consulted. Historical researcher EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91; current private capability not confirmed, no new identity or owner profile adopted. Owner inventory original request r3-20261130-1224-running-read SUCCEEDED, as_of 2026-11-30T12:25:23.093995Z, Source dcc3f4fdeffa7b876d5870ddf494b37a902990fe, RUNNING-filter tasks empty, execution_authorized=false; Source advanced during collection, so no live write authority inferred. Independent portable research, no Task/CLAIM/Result mutation. Exact auxiliary finite-field endpoint graph, not native BRC, time or path dynamics.

## Theorem

For every nonzero common phase on Q (as in R914), every nonzero difference delta up to sign and any color c of a proper common-phase coloring, there are **at most 23 of the 26 groups** in which c contains two phase residues differing by delta. This bound is a certified upper bound, not an assertion of sharpness. It holds for arbitrary color subsets, with no interval, balance, class-size or palette-size assumption.

Proof: normalize the linear phase as u+t*v or v (t=61). Multiply by m so the chosen difference becomes +/-1, with 1<=m<=30 after reflection. For each (t,m), construct projected forbidden differences D_ij from the exact R904 patterns. A singleton group with 0 or +/-1 in D_ii cannot contain such a pair. For groups otherwise eligible, starts s_i of same-color pairs obey s_j-s_i in E_ij=F61 minus (D_ij+{-1,0,1}). Translation fixes one start to zero, and finite forward-checking DFS is complete. Disjoint obstruction sets are found by removing already certified impossible subsets and searching the remaining groups. A color must miss at least one group in EACH of these disjoint sets. The exact exhaustive setting scan below supplies at least three disjoint sets for every (t,m); hence support <=23. A separate verifier using direct modular differences and fixed anchor-domain order validates all sets. The subset search itself is heuristic (sizes capped at 10); only each emitted infeasibility proof and their disjointness, not optimal packing, are used.

## Consequences (new noninterval constraints)

1. No color-shape template with a non-singleton color can be copied into 24 or more groups by arbitrary per-color phase translations. In particular a single arbitrary palette pattern (including disconnected/noninterval classes), copied by group translations without changing color labels, needs at least 61 colors. This conclusion also permits independently translated color classes, not merely one offset per group. It does not rule out arbitrary group-dependent color relabeling.
2. A 32-color common-phase coloring having at most two phase residues per color in each group must have at least 29 double classes per group: if e,s,d count empty, singleton, double, then s+2d=61, e+s+d=32, so d=29+e. Across 26 groups there are >=754 double incidences. For any choice of one designated nonzero unsigned step per color, at most 32*23=736 incidences can follow that step. Hence at least 18 double incidences must use a different step. Also at least six colors must appear as doubles in >=24 groups: if h colors do so, total doubles <=23*(32-h)+26*h, forcing h>=6. Every such color necessarily uses at least two distinct unsigned steps across groups. The conclusion is conditional on class sizes <=2, not a restriction imposed on general solutions.
3. If all colors have arbitrary larger classes, the universal support inequality still holds for each color and step. It can be imposed as an exact cut in a general common-phase search; it does not prove 32-color impossibility.

## Exact execution

Regenerated R902 G3/G4 masks: 26,751,368 oriented differences, 17,628/52 eligible, 13,342/664 quotient witnesses. Insert the 650 ordered zero-displacement cross-group patterns certified by R904. Sorted 12,670 patterns SHA256 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f (identical to R914). An independent JS implementation also reproduced the same counts. Projected self-loops eliminate t=0,24,61 (witnesses (0,0,0,28),(0,0,5,43),(0,0,2,0), respectively); remaining 59 directions are only self-loop-free, not known colorable.

Histogram of certified upper bounds (not exact maxima):
0:352, 3:3, 4:22, 11:4, 12:7, 13:20, 14:44, 15:91, 16:83, 17:36, 18:66, 19:164, 20:239, 21:191, 22:305, 23:233.
All 1860 settings covered. Found 18,790 disjoint obstruction subsets across settings; size histogram 1:14922, 2:4, 3:20, 4:64, 5:382, 6:1198, 7:1299, 8:552, 9:291, 10:58. Primary DFS 12,382,747 calls. Separate verifier 1,137,909 calls. No search cutoff on emitted obstructions. Each self-loop-free t has maximum certified cap 23 over its 30 scales. support.txt SHA256 9822bef7a905674cdce2a89acc66cac72a8855dd4e0dfc787fb75fe02b925f3d. Both runs are author checks, not independent review.

## Reproduction

Generate patterns.txt using R902/R904 and the exact R914 regeneration recipe (only G3/G4 needed, no recomputation of G2). Confirm input hash. Compile below using g++ -O3 support.cpp -o support; ./support > support.txt. The following is the executed source:

~~~cpp
#include <bits/stdc++.h>
using namespace std;using U=uint64_t;const int p=61,n=26;const U F=(1ULL<<61)-1;int mod(int x){return (x%61+61)%61;}U rot(U x,int s){s=mod(s);return s?((x<<s)|(x>>(61-s)))&F:x;}int pop(U a){return __builtin_popcountll(a);}U E[n][n];long long nodes=0;
bool dfs(uint32_t rem,array<U,n>dom){nodes++;if(!rem)return true;int v=-1,m=62;for(int i=0;i<n;i++)if(rem>>i&1){int c=pop(dom[i]);if(!c)return false;if(c<m){m=c;v=i;}}rem^=1u<<v;U a=dom[v];while(a){int s=__builtin_ctzll(a);a&=a-1;auto d=dom;bool ok=true;for(int j=0;j<n;j++)if(rem>>j&1){d[j]&=rot(E[v][j],s);if(!d[j]){ok=false;break;}}if(ok&&dfs(rem,d))return true;}return false;}
bool feasible(const vector<int>&v){array<U,n>d{};uint32_t rem=0;for(int j:v)if(j!=v[0]){rem|=1u<<j;d[j]=E[v[0]][j];}return dfs(rem,d);}
vector<int> obstruction(vector<int> v){for(int i:v)for(int j:v)if(i<j&&!E[i][j])return {i,j};for(int i:v)for(int j:v)if(i<j)for(int k:v)if(j<k&&!feasible({i,j,k}))return {i,j,k};vector<pair<int,int>>rank;for(int i:v){int s=0;for(int j:v)if(i!=j)s+=pop(E[i][j]);rank.push_back({s,i});}sort(rank.begin(),rank.end());for(auto [_,i]:rank){vector<int>w={i};while(w.size()<v.size()&&w.size()<10){int best=-1,bs=INT_MAX;for(int j:v)if(find(w.begin(),w.end(),j)==w.end()){int sc=0;for(int k:w)sc+=pop(E[k][j]);if(sc<bs){bs=sc;best=j;}}w.push_back(best);if(w.size()>=4&&!feasible(w))return w;}}return {};}
int main(){ifstream f("patterns.txt");vector<array<int,4>>P;array<int,4>x;while(f>>x[0]>>x[1]>>x[2]>>x[3])P.push_back(x);assert(P.size()==12670);map<int,int> hist;int worst=0;for(int t=0;t<=61;t++)for(int m=1;m<=30;m++){U D[n][n]={};for(auto a:P){int s=mod(m*(t==61?a[3]:a[2]+t*a[3]));D[a[0]][a[1]]|=1ULL<<s;}vector<vector<int>> cert;vector<int> v;for(int i=0;i<n;i++){if(D[i][i]&((1ULL<<0)|(1ULL<<1)|(1ULL<<60)))cert.push_back({i});else v.push_back(i);for(int j=0;j<n;j++)E[i][j]=F^(D[i][j]|rot(D[i][j],1)|rot(D[i][j],-1));}while(v.size()>=2){auto w=obstruction(v);if(w.empty())break;cert.push_back(w);for(int j:w)v.erase(find(v.begin(),v.end(),j));}int b=n-cert.size();hist[b]++;worst=max(worst,b);cout<<t<<' '<<m<<' '<<cert.size();for(auto w:cert){cout<<' '<<w.size();for(int j:w)cout<<' '<<j;}cout<<'\n';}cerr<<"worst "<<worst<<" nodes "<<nodes<<" hist";for(auto [a,b]:hist)cerr<<' '<<a<<':'<<b;cerr<<'\n';}
~~~

Separate executed verification:

~~~python
from collections import Counter,defaultdict
from hashlib import sha256
P=[tuple(map(int,l.split())) for l in open('patterns.txt')]
assert sha256(open('patterns.txt','rb').read()).hexdigest()=='6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f'
assert len(P)==len(set(P))==12670 and set(P)=={(j,i,-a%61,-b%61) for i,j,a,b in P}
rows=[list(map(int,l.split())) for l in open('support.txt')];assert len(rows)==1860 and {(r[0],r[1]) for r in rows}=={(t,m) for t in range(62) for m in range(1,31)}
counts=Counter();by_t=defaultdict(list);sizes=Counter();calls=0
for t,m,k,*rest in rows:
 D=[[set() for j in range(26)] for i in range(26)]
 for i,j,a,b in P:D[i][j].add(m*(b if t==61 else a+t*b)%61)
 used=set();pos=0
 for _ in range(k):
  h=rest[pos];J=rest[pos+1:pos+1+h];pos+=1+h
  assert 1<=h<=10 and len(J)==len(set(J))==h and not used.intersection(J) and all(0<=j<26 for j in J)
  used.update(J);sizes[h]+=1
  if h==1:assert D[J[0]][J[0]] & {0,1,60};continue
  a=J[0];E={(i,j):{s for s in range(61) if not any((s+d)%61 in D[i][j] for d in (-1,0,1))} for i in J for j in J if i!=j}
  order=[a]+sorted(J[1:],key=lambda j:len(E[a,j]));assigned={a:0}
  def find(i):
   global calls
   calls+=1
   if i==h:return True
   j=order[i]
   for s in E[a,j]:
    if all((s-v)%61 in E[l,j] for l,v in assigned.items()):
     assigned[j]=s
     if find(i+1):return True
     del assigned[j]
   return False
  assert not find(1),(t,m,J)
 assert pos==len(rest)
 counts[26-k]+=1;by_t[t].append(26-k)
assert max(counts)==23
print('hist',sorted(counts.items()),'sizes',sorted(sizes.items()),'sets',sum(sizes.values()),'calls',calls)
viable=[t for t in range(62) if not any(i==j and (b if t==61 else a+t*b)%61==0 for i,j,a,b in P)]
print('viable',len(viable),'max support cap per direction',sorted(Counter(max(by_t[t]) for t in viable).items()))
print('direction-specific caps',[(t,max(by_t[t])) for t in viable]);print('minimum mismatch',min(26*29-32*max(by_t[t]) for t in viable));print('hash',sha256(open('support.txt','rb').read()).hexdigest())
~~~

## Next question

Use all difference-support cuts simultaneously in the noninterval phase problem (in particular pair classes with group-dependent steps); or seek an exact independent-set upper bound <=49 in the 1586-vertex projected graph for each of the 59 self-loop-free directions. Such a bound would exclude every common-phase 32-color solution by counting 1586 > 32*49. The ordinary unweighted Hoffman approach was exploratory only and appears too weak; greedy independent sets of 24..29 do not bound the maximum. Do not repeat balanced palette search. General fixed-map 17..18 bits remains open; typed native Port/BRC, path provenance, TRIADIC_CLOSURE_E and physical time remain outside proof scope.
