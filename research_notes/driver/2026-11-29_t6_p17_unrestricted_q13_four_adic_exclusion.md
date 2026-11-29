# T6: unrestricted p17 total vertical order 13 excluded by four-adic signatures

2026-11-29 · Existing informed Driver EM-DVR-DEBB5E. Extension and author-side computational crosscheck, not independent decisive review. Progress-Event-ID dvr-20261129-1155-p17-q13-unrestricted.

## Statement and proof

Let A,B be positive exponent shapes of separate mass <=2331, d=e+1, and H_k=sum(1-1/d)^k. Assume H_1,...,H_4 agree; H_0 need not agree. Cancel common denominators. Let Q be the sum of floor(a/17) over both sides' remaining d=17a with 17 not dividing a, counted with multiplicity. Then Q<=12, without maximal-prime restrictions.

Use the previously saved exact observer bridge and squared-valuation certificate and the preceding Q>=14 exclusion (8450e16c8ba2186964a71e825b46bc8d8edc9310:research_notes/driver/2026-11-29_t6_p17_high_vertical_order_without_maximal_prime.md, blob bcae24fcf384bcffd27ab5a4d53b5e89aa198f22). Inverse binomial transform gives Delta S_k=Delta H_0 in Z, hence localization at 17 gives the necessary first four congruences after all 17² denominators cancel by the existing three-moment 67-profile certificate. There is no assumption of independent equality of the 17-free completion. Each side's q<=8 and the q8 side can only be the singleton a=137. For Q=13 the unordered splits are exactly (6,7),(5,8).

In (6,7), hash every feasible q7 side by the first four components of sigma=sum(a^{-k} mod 17^k), storing all entries, and query every feasible q6 side. Mixed radix encoding of the four residues is injective, with range 17^10 fitting uint64_t. No match. In (5,8), for every q5 positive-order roster store the target minus its signature, then stream all q0 multisets of cost <= B-minimum roster cost. Retain all equal keys and require combined side cost <=B. No match. Sorted nondecreasing DFS lists each multiset exactly once, with prune cost+(remaining q)*289 a lower bound. q0 atoms are precisely a=1..16. Inverse computed by Euler theorem, then modular exponentiation; all uint64_t products fit since largest modulus 17^6=24137569. No approximate arithmetic. Thus both new splits impossible; combine with previous Q>=14 result. No additional restrictions on other primes or H0.

## Actual local outputs

C++17, g++ -O3:
- (6,7): rosters 47628 8697 low 65124 states 25406103 204322 matches 0 0 0 (prefix lengths 4,5,6)
- (5,8): rosters 30040 q0 1323872 matches 0 0 0 (prefix lengths 4,5,6)
Independent unbounded knapsack DP gives total full side counts (q5,q6,q7,q8)=(549942180,25406103,204322,1). For q5 the complement join covers the full domain by construction, not 549942180 explicit pair visits. No six-moment hits; no formal Result or Review acceptance. This is not the previously completed p13 q13 census.

## Reproducible executed algorithm (common source prefix)

```cpp
#include <array>
#include <vector>
#include <unordered_map>
#include <algorithm>
#include <iostream>
#include <cstdint>
using namespace std;
using S=array<uint32_t,6>; constexpr int B=2331,P=17;
S mods; struct R {int w;S s;vector<int> a;}; vector<R> v[9],low; S sg[138];
S add(S a,const S&b){for(int k=0;k<6;k++){a[k]+=b[k];if(a[k]>=mods[k])a[k]-=mods[k];}return a;}
uint64_t key(const S& a){uint64_t t=0;for(int k=3;k>=0;k--)t=t*mods[k]+a[k];return t;}
uint64_t powmod(uint64_t a,uint64_t k,uint64_t m){uint64_t b=1;while(k){if(k&1)b=b*a%m;a=a*a%m;k>>=1;}return b;}
void vert(int q,int a,int w,S s,vector<int>& ids,vector<R>& out){if(!q){out.push_back({w,s,ids});return;}for(int j=a;j<=137;j++){if(j%17==0)continue;int h=j/17,c=17*j-1;if(h>q)break;if(w+c+289*(q-h)>B)continue;ids.push_back(j);vert(q-h,j,w+c,add(s,sg[j]),ids,out);ids.pop_back();}}
void lo(int a,int w,int cap,S s,vector<int>& ids){low.push_back({w,s,ids});for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;ids.push_back(j);lo(j,w+c,cap,add(s,sg[j]),ids);ids.pop_back();}}
struct Entry{S s;int vi,li;};
void print(const R& a,const R& b){for(int i:a.a)cout<<i<<',';for(int i:b.a)cout<<i<<',';}
```
Append the first main for (6,7):
```cpp
int main(){uint32_t m=1;for(int k=0;k<6;k++){m*=17;mods[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}vector<int> ids; S z{};for(int q:{6,7})vert(q,18,0,z,ids,v[q]);int minw=B;for(auto&r:v[6])minw=min(minw,r.w);lo(1,0,B-minw,z,ids);sort(low.begin(),low.end(),[](auto&a,auto&b){return a.w<b.w;});unordered_multimap<uint64_t,Entry> h;h.reserve(250000);long long n7=0,n6=0,c4=0,c5=0,c6=0;for(int i=0;i<(int)v[7].size();i++){auto&r=v[7][i];for(int j=0;j<(int)low.size()&&r.w+low[j].w<=B;j++){auto s=add(r.s,low[j].s);h.emplace(key(s),Entry{s,i,j});++n7;}}for(int i=0;i<(int)v[6].size();i++){auto&r=v[6][i];for(int j=0;j<(int)low.size()&&r.w+low[j].w<=B;j++){auto s=add(r.s,low[j].s);++n6;auto p=h.equal_range(key(s));for(auto it=p.first;it!=p.second;++it){++c4;auto&e=it->second;if(s[4]!=e.s[4])continue;++c5;if(s[5]!=e.s[5])continue;++c6;cout<<"six hit ";print(r,low[j]);cout<<" | ";print(v[7][e.vi],low[e.li]);cout<<"\n";}}}cout<<"rosters "<<v[6].size()<<' '<<v[7].size()<<" low "<<low.size()<<" states "<<n6<<' '<<n7<<" matches "<<c4<<' '<<c5<<' '<<c6<<'\n';}
```
Or append the following for (5,8):
```cpp
S sub(S a,const S&b){for(int k=0;k<6;k++)a[k]=(a[k]+mods[k]-b[k])%mods[k];return a;}
unordered_multimap<uint64_t,int> target;long long nlow=0,h4=0,h5=0,h6=0;S q8;
void stream(int a,int w,int cap,S s,vector<int>& ids){++nlow;auto p=target.equal_range(key(s));for(auto it=p.first;it!=p.second;++it){auto&r=v[5][it->second];if(r.w+w>B)continue;++h4;auto t=add(s,r.s);if(t[4]!=q8[4])continue;++h5;if(t[5]!=q8[5])continue;++h6;cout<<"six hit ";for(auto x:r.a)cout<<x<<',';for(auto x:ids)cout<<x<<',';cout<<'\n';}for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;ids.push_back(j);stream(j,w+c,cap,add(s,sg[j]),ids);ids.pop_back();}}
int main(){uint32_t m=1;for(int k=0;k<6;k++){m*=17;mods[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}vector<int> ids;S z{};vert(5,18,0,z,ids,v[5]);q8=sg[137];int minw=B;for(int i=0;i<(int)v[5].size();i++){auto&r=v[5][i];minw=min(minw,r.w);target.emplace(key(sub(q8,r.s)),i);}stream(1,0,B-minw,z,ids);cout<<"rosters "<<v[5].size()<<" q0 "<<nlow<<" matches "<<h4<<' '<<h5<<' '<<h6<<'\n';}
```
Independent DP actually executed:
```python
B=2331;dp=[[0]*(B+1) for _ in range(9)];dp[0][0]=1
for a in range(1,138):
 if a%17==0: continue
 q=a//17;w=17*a-1
 for j in range(q,9):
  for b in range(w,B+1):dp[j][b]+=dp[j-q][b-w]
print([(j,sum(dp[j])) for j in (5,6,7,8)])
```

## Provenance and boundary

Preserve EM-EMF6D046-5A2844 roster, EM-X6-FB6990 pure H012, EM-DVR-F73673 and EM-PARITYREV-12B648 planning, EM-DVR-DEBB5E previous synthesis and extension. Shared nonblind context, not independent review of own earlier proof. Q=0..12 remain outside this new exclusion, as does global T6=2332, and binary 188-candidate frontier. This is a scientific evidence note, not a protected task, claim, native reference, result, synthesis or acceptance.
