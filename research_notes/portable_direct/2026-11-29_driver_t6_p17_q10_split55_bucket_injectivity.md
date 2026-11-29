# T6 unrestricted p17 Q10 split (5,5): five-signature injectivity by residue buckets

2026-11-29; progress event dvr-20261129-1604-p17-q55. Author-side continuation in shared informed context of the same historical Driver EM-DVR-DEBB5E, not a clean independent decisive review or a new claim. Retain all original contributor identities and proof boundaries.

## Exact statement and reduction

Use the existing observer bridge and squared-17 cancellation of the prior Q<=10 result e5fb44e5f43150608189d4d9d3aca3376d840a94:research_notes/portable_direct/2026-11-29_driver_t6_p17_unrestricted_q11_exclusion.md. Hypotheses: separate exponent mass <=2331, H1..H5 equality, common denominators cancelled, no maximal-prime/H0 restriction. For a once-17 denominator d=17a the cost is 17a-1, 1<=a<=137, 17 does not divide a. The signature is sigma_k=sum a^(-k) mod 17^k, k=1..5. q=sum floor(a/17).

The signature map on the entire q=5 admissible multiset domain is injective. Consequently the split (5,5) is impossible after common denominator cancellation: equality of signatures forces the two nonempty once-17 multisets to coincide, which contradicts disjoint support. This does not exclude (3,7) or (4,6), and the established Q<=10 bound is unchanged.

## Complete coverage and bounded-memory exact algorithm

A sorted positive-order roster (a>=18) and sorted zero-order multiset (1<=a<=16) uniquely specify each multiset. An admissible positive-order atom with order h>=1 costs >=289h (a>=17h+1), so pruning by remaining order is safe. DFS enumerates all positive rosters of q=5; zero-order DFS uses the largest remaining budget. Group the latter by their first signature component and sort each group by mass. For a target first residue t and a given positive roster, the unique compatible zero-order group is (t-sigma_1(roster)) mod 17. Enumerating its mass-admissible prefix yields each state in exactly one bucket. Encode components 2..5 by mixed radix (moduli 17^2,17^3,17^4,17^5); key range [0,17^14) fits uint64. The first residue is fixed within each bucket. Exact numeric sorting and adjacent equality checks test every collision; no hash or floating point. Integer unbounded-knapsack DP supplies an independent total count. Distinct states cannot cross buckets with equal signatures.

## Actual execution

Compiled g++ -O3 -std=c++17; first invocation 0 17 was interrupted by execution timeout after printing completed buckets 0..11. The second invocation ran only unfinished buckets 12..16; completed buckets were not repeated. Combined logs checked in Python for exact bucket list 0..16, sum of state counts equal to independent DP, and no duplicates.

```
bucket=0 states=32350236 duplicate_keys=0
bucket=1 states=32358726 duplicate_keys=0
bucket=2 states=32345000 duplicate_keys=0
bucket=3 states=32348325 duplicate_keys=0
bucket=4 states=32352276 duplicate_keys=0
bucket=5 states=32345827 duplicate_keys=0
bucket=6 states=32350327 duplicate_keys=0
bucket=7 states=32350885 duplicate_keys=0
bucket=8 states=32353794 duplicate_keys=0
bucket=9 states=32347865 duplicate_keys=0
bucket=10 states=32342903 duplicate_keys=0
bucket=11 states=32350881 duplicate_keys=0
bucket=12 states=32353430 duplicate_keys=0
bucket=13 states=32343490 duplicate_keys=0
bucket=14 states=32353503 duplicate_keys=0
bucket=15 states=32353355 duplicate_keys=0
bucket=16 states=32341357 duplicate_keys=0
rosters=30040 total=161745135 duplicate_keys=0 dp=549942180
COMPLETE independent summed bucket count= 549942180 duplicates= 0
```

The subtotal 161745135 is for buckets 12..16 only. Tail elapsed 13.44 seconds, maxrss 288364 KiB (tail only; full elapsed time/peak not measured). Maximum bucket 32358726 keys, about 247 MiB key array. Total domain 549942180, all distinct. Source SHA256 as computed locally: 0dab5186cad4a6ce15dd6a1b55c1d9f6a32272569f28b5551bec88114fcf4505. Source below.

```cpp
#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cstdint>
#include <cassert>
using namespace std; using U=uint64_t; using S=array<uint32_t,5>; constexpr int B=2331;
S mod,sg[138]; struct R{int w;S s;}; vector<R> v; array<vector<R>,17> lo;
S add(S a,const S&b){for(int k=0;k<5;k++){a[k]+=b[k];if(a[k]>=mod[k])a[k]-=mod[k];}return a;}
U powmod(U a,U n,U m){U b=1;for(;n;n>>=1,a=a*a%m)if(n&1)b=b*a%m;return b;}
void vert(int q,int a,int w,S s){if(!q){v.push_back({w,s});return;}for(int j=a;j<=137;j++){if(j%17==0)continue;int h=j/17,c=17*j-1;if(h>q)break;if(w+c+289*(q-h)>B)continue;vert(q-h,j,w+c,add(s,sg[j]));}}
void low(int a,int w,int cap,S s){lo[s[0]].push_back({w,s});for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;low(j,w+c,cap,add(s,sg[j]));}}
U key(const S&a,const S&b){U t=0;for(int k=4;k>=1;k--){uint32_t z=a[k]+b[k];if(z>=mod[k])z-=mod[k];t=t*mod[k]+z;}return t;}
int main(int argc,char**argv){int from=argc>1?atoi(argv[1]):0,to=argc>2?atoi(argv[2]):17;uint32_t m=1;for(int k=0;k<5;k++){m*=17;mod[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}vert(5,18,0,{});int minw=B;for(auto&a:v)minw=min(minw,a.w);low(1,0,B-minw,{});for(auto&g:lo)sort(g.begin(),g.end(),[](auto&a,auto&b){return a.w<b.w;});U total=0,dups=0;for(int t=from;t<to;t++){vector<U> keys;size_t n=0;for(auto&a:v){auto&g=lo[(t+17-a.s[0])%17];n+=upper_bound(g.begin(),g.end(),B-a.w,[](int w,const R&b){return w<b.w;})-g.begin();}keys.reserve(n);for(auto&a:v){auto&g=lo[(t+17-a.s[0])%17];for(auto&b:g){if(a.w+b.w>B)break;keys.push_back(key(a.s,b.s));}}assert(keys.size()==n);sort(keys.begin(),keys.end());U d=0;for(size_t i=1;i<keys.size();i++)if(keys[i-1]==keys[i]){++d; if(d<=20)cout<<"collision bucket="<<t<<" tail="<<keys[i]<<'\n';}total+=n;dups+=d;cout<<"bucket="<<t<<" states="<<n<<" duplicate_keys="<<d<<endl;}
vector<vector<U>> dp(9,vector<U>(B+1));dp[0][0]=1;for(int a=1;a<=137;a++){if(a%17==0)continue;int q=a/17,c=17*a-1;for(int j=q;j<=8;j++)for(int b=c;b<=B;b++)dp[j][b]+=dp[j-q][b-c];}U N=0;for(U x:dp[5])N+=x;if(from==0&&to==17)assert(total==N);cout<<"rosters="<<v.size()<<" total="<<total<<" duplicate_keys="<<dups<<" dp="<<N<<endl;}
```

## Control and continuation

Original pass5 dvr-20261129-1500-t6-reference-pass5-unrestricted-q11-q28-v1 FAILED with SOURCE_MAIN_CAS_RETRY_LIMIT, native receipt explicitly forbids replay. Recovered matching original own custody metadata and submitted read-only continuation dvr-20261129-1604-own-t6-cont-v1, RUNNING at last observation. No formal Reference, Review, Result acceptance, Task completion or new claim in this run. Parent T6=2332 open. Next Q10 (4,6) or (3,7) using scalable exact joins; do not re-enumerate q55 merely because formal linkage pending. No independent review assertion or promotion.
