# T6 binary layer 5: all-lower-layer quotient plus two-sided budget Pareto filter

2026-11-29, Driver EM-DVR-DEBB5E, own session; shared informed context, Driver-authored extension not independent decisive review. Preserve prior author identities. Reuse exact guard and quotient construction at 937b6698e99ce559b6cb69ccd8d7dd1a81ee0f96:research_notes/driver/2026-11-29_t6_full_lower_layer_quotient_and_5square_elimination.md (blob abd262fe1a9985be819498976b9edfdbfbf6f409).

## Exact scope

For exact H1..H6 equality and two side masses <=2331, assume prior proven valuation guards. After common cancellation all denominators divisible by 64,81,25,49,121 or p^2 (prime p>=13) have zero signed multiplicity. For binary layer 5, retain all odd m with d=32*m<=2332 satisfying these guards, and every multiset of them with sum(d-1)<=2331. The full lower-layer quotient from the prior note is necessary; it was constructed WITHOUT guard restrictions on lower layers, so it remains a sound relaxation after applying guards.

For each distinct equal quotient-key pair with disjoint top support, retain actual two side budgets, and the raw residue at coordinate k modulo 2^(2k). Their difference D_k is divisible by 2^k (the H basis columns are multiples of 2^k in row k). The necessary layer-4 signature difference is t_k=-(D_k/2^k) modulo 2^k. At layer 4, use all guard-admissible odd m with d=16*m<=2332. Dijkstra on the finite additive residue group computes exact minimum mass M(s) for each reachable signature s, because every edge corresponds to adding an atom of positive cost and every roster is a path. For each target t compute the nondominated pairs (M(x), M(y)) with x-y=t, so a top pair with remaining budgets (A,B) can extend only if some Pareto pair is coordinatewise <=(A,B). This relaxes layer-4 opposite-support disjointness, and does not require lower-layer closure; it is used only to exclude. The minimum relaxed total max-side mass is min over all such pairs of max(top_plus+M(x),top_minus+M(y)), retaining actual distinct disjoint top rosters.

## Actual executed result

- 34 top atoms; 386378 top rosters including empty.
- 153672 unordered distinct equal-quotient-key pairs.
- 2572 of these have disjoint top support.
- 67 layer-4 atoms; 2048 reachable minimum-cost signatures.
- 1284 top pairs remain affordable under the necessary layer-4 relaxation; 1288 are excluded by separate budgets.
- Minimum relaxed max-side mass 1162.
- Completed local execution: 0.26 s, 72564 KiB peak RSS (observational, not a portable guarantee).

The 1284 are NOT proven feasible under the original moments or even all coupled layer constraints. Binary a=5 is still open. This sharply narrows the previously enormous top pair space for next exact expansion, preserving disjointness, composite cofactors and multiplicity. Next generate only actual affordable layer-4 extensions for these pairs, exploit quotient by the remaining layers in addition to budget tests, then test lower-layer completion. No global T6, new Task, Review, or Result acceptance.

## Exact C++17 reproducer (-O3)

```cpp
#include <bits/stdc++.h>
using namespace std;using ll=long long;using A=array<ll,6>;constexpr int C=2331;constexpr int Q=1<<21;
ll H[6][6]={{8,0,4,4,4,2},{0,32,16,16,0,4},{0,0,64,0,16,8},{0,0,0,128,0,16},{0,0,0,0,64,32},{0,0,0,0,0,64}};
ll ipow(ll x,ll e,ll m){ll y=1;while(e){if(e&1)y=y*x%m;x=x*x%m;e>>=1;}return y;}
A reduce(A t){for(int i=5;i>=0;i--){ll d=H[i][i],r=(t[i]%d+d)%d,q=(t[i]-r)/d;for(int j=0;j<=i;j++)t[j]-=q*H[j][i];}return t;}
uint64_t key(A s){uint64_t k=0;for(int i=5;i>=0;i--)k=k*H[i][i]+s[i];return k;}
bool guard(int d){for(int n:{64,81,25,49,121,169,289,361,529,841,961,1369,1681,1849,2209})if(d%n==0)return false;return true;}
struct Atom{int m,c;A s,t;};vector<Atom> top;struct R{uint64_t key,mask;int cost;A t;};vector<R> rosters;
void walk(int i,int cost,A s,A t,uint64_t mask){rosters.push_back({key(s),mask,cost,t});for(int j=i;j<(int)top.size();j++){auto a=top[j];if(cost+a.c>C)break;A u=s,v=t;for(int k=0;k<6;k++){u[k]+=a.s[k];v[k]=(v[k]+a.t[k])% (1LL<<(2*(k+1)));}walk(j,cost+a.c,reduce(u),v,mask|(1ULL<<j));}}
int pack(A s){int x=0;for(int k=5;k>=0;k--)x=(x<<(k+1))|s[k];return x;}
A unpack(int s){A x;for(int k=0;k<6;k++){int b=1<<(k+1);x[k]=s&(b-1);s>>=k+1;}return x;}
int combine(int x,int y,int sign){auto a=unpack(x),b=unpack(y);for(int k=0;k<6;k++)a[k]=(a[k]+sign*b[k])&((1<<(k+1))-1);return pack(a);}
int main(){for(int m=1;32*m-1<=C;m+=2)if(guard(32*m)){A s,t;for(int k=1;k<=6;k++){ll b=1LL<<(5*k),q=1LL<<(2*k);s[k-1]=ipow(m% b,b/2-1,b);s[k-1]=ipow(s[k-1],k,b);t[k-1]=s[k-1]%q;}top.push_back({m,32*m-1,reduce(s),t});}walk(0,0,{},{},0);cout<<"guarded top rosters "<<rosters.size()<<" atoms "<<top.size()<<"\n";vector<int> D(Q,C+1);vector<pair<int,int>> V;for(int m=1;16*m-1<=C;m+=2)if(guard(16*m)){A s;for(int k=1;k<=6;k++){int b=1<<k;s[k-1]=ipow(ipow(m%b,b/2-1,b),k,b);}V.emplace_back(pack(s),16*m-1);}priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> pq;D[0]=0;pq.push({0,0});vector<int> reached;while(!pq.empty()){auto [c,s]=pq.top();pq.pop();if(D[s]!=c)continue;reached.push_back(s);for(auto [t,d]:V){if(c+d>C)break;int x=combine(s,t,1);if(c+d<D[x]){D[x]=c+d;pq.push({c+d,x});}}}cout<<"next-layer reachable "<<reached.size()<<" atoms "<<V.size()<<"\n";unordered_map<int,vector<pair<int,int>>> F;for(int x:reached)for(int y:reached)F[combine(x,y,-1)].push_back({D[x],D[y]});for(auto&[t,L]:F){sort(L.begin(),L.end());int last=C+1;size_t n=0;for(auto [a,b]:L)if(b<last){L[n++]={a,b};last=b;}L.resize(n);}sort(rosters.begin(),rosters.end(),[](auto&a,auto&b){return a.key<b.key;});uint64_t pairs=0,dis=0,surv=0;int minmass=C+1;for(size_t i=0,j;i<rosters.size();i=j){for(j=i+1;j<rosters.size()&&rosters[j].key==rosters[i].key;j++);for(size_t l=i;l<j;l++)for(size_t r=l+1;r<j;r++){pairs++;auto &a=rosters[l],&b=rosters[r];if(a.mask&b.mask)continue;dis++;A t;for(int k=0;k<6;k++){int v=1<<(k+1),mod=v*v;ll d=(a.t[k]-b.t[k]+mod)%mod;assert(d%v==0);t[k]=(v-d/v)%v;}auto it=F.find(pack(t));if(it==F.end())continue;bool ok=false;for(auto [x,y]:it->second)if(a.cost+x<=C&&b.cost+y<=C){ok=true;minmass=min(minmass,max(a.cost+x,b.cost+y));}surv+=ok;}}cout<<"pairs "<<pairs<<" disjoint "<<dis<<" affordable layer4 relaxation "<<surv<<" minimum relaxed max mass "<<minmass<<"\n";}
```

Enumeration is sorted-prefix exact, each multiset once. No floating point, fixed-width operations bounded at this input (34 support bits, 33-bit quotient key, 21-bit raw signature key, modulus <=2^30 and squared modular operands <2^63). The earlier quotient note checks all lattice column memberships. No custom axiom or formal-checker claim.
