# Unrestricted T6 p17 split (3,8) excluded by five-adic complement join

2026-11-29. Progress event dvr-20261129-1402-p17-q38. Continuing informed Driver EM-DVR-DEBB5E; author-side extension of own and earlier contributors' work, not independent decisive review.

## Claim and proof

Use the definitions and exact observer bridge and squared-17 cancellation cited in ab71f7bedf8135d3f9ca28a36f475dccb9d8c5c1:research_notes/driver/2026-11-29_t6_p17_unrestricted_q12_five_adic_exclusion.md. Positive exponent shapes, each side mass <=2331, H1..H5 equal, common denominators cancelled, no H0 or maximal-prime restriction. With d=17a, 17 not dividing a, the separate order q is the sum of floor(a/17) over multiplicities. The necessary five-component signature is the sum of a^(-k) modulo 17^k for k=1..5. The q8 side has precisely the singleton a=137 (mass 2328, no other once-17 atom affordable). For q3, enumerate the nondecreasing positive-order roster V, then the nondecreasing q0 multiset W of a in 1..16. Every positive-order atom of order h has mass >=289h (indeed 17a-1>=289h+16). The recursion's residual pruning is consequently sound; it enumerates all 1088 rosters once. The cheapest roster has mass 883, so every W has mass <=1448. Index all 1088 exact targets sigma({137})-sigma(V); stream every W up to 1448 and compare its exact key. The mixed-radix encoding is injective since 17^15 fits uint64. Inversion is via Euler's theorem, all intermediate products fit uint64. No target is hit even before imposing the individual residual budget. Thus no (3,8) pair exists. Separate integer knapsack DP and summation of low-part cumulative counts over the rosters agree, certifying full combinatorial coverage of 15,553,612,455 q3 multisets. This is a factored enumeration, not that many explicit hash queries. Combined with the previous Q<=11 result, Q=11 now has only (4,7),(5,6) open; no new Q upper bound yet.

## Actual execution

g++ -O3 -std=c++17 q38.cpp; /usr/bin/time:
```
q3 rosters 1088 minw 883 lowcount 124547398 rawhits 0 budget_hits 0
dp3 15553612455
dp8 1
factored count 15553612455 lowDP 124547398
elapsed=4.92 maxrss=1792
```
maxrss KiB. No floating approximation in computation. Same algorithm family as q4/q8; not claimed general method novelty.

## Executed source

```cpp
#include <array>
#include <vector>
#include <iostream>
#include <cstdint>
#include <algorithm>
#include <unordered_map>
#include <cassert>
using namespace std;
using U=uint64_t; using S=array<uint32_t,5>; constexpr int B=2331;
S mods,sg[138];struct R{int w;S s;};vector<R> v;
S add(S a,const S& b){for(int k=0;k<5;k++){a[k]+=b[k];if(a[k]>=mods[k])a[k]-=mods[k];}return a;}
S sub(S a,const S& b){for(int k=0;k<5;k++)a[k]=(a[k]+mods[k]-b[k])%mods[k];return a;}
U powmod(U a,U k,U m){U b=1;while(k){if(k&1)b=b*a%m;a=a*a%m;k>>=1;}return b;}
U key(const S&a){U t=0;for(int k=4;k>=0;k--)t=t*mods[k]+a[k];return t;}
void vert(int q,int a,int w,S s){if(!q){v.push_back({w,s});return;}for(int j=a;j<=137;j++){if(j%17==0)continue;int h=j/17,c=17*j-1;if(h>q)break;if(w+c+289*(q-h)>B)continue;vert(q-h,j,w+c,add(s,sg[j]));}}
unordered_multimap<U,int> target; U lowcount=0,hits=0,rawhits=0;
void stream(int a,int w,int cap,S s){++lowcount;auto p=target.equal_range(key(s));for(auto it=p.first;it!=p.second;++it){++rawhits;if(w+v[it->second].w<=B)++hits;}for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;stream(j,w+c,cap,add(s,sg[j]));}}
int main(){uint32_t m=1;for(int k=0;k<5;k++){m*=17;mods[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}vert(3,18,0,{});int minw=B;for(auto&r:v)minw=min(minw,r.w);for(int i=0;i<(int)v.size();i++)target.emplace(key(sub(sg[137],v[i].s)),i);stream(1,0,B-minw,{});cout<<"q3 rosters "<<v.size()<<" minw "<<minw<<" lowcount "<<lowcount<<" rawhits "<<rawhits<<" budget_hits "<<hits<<endl;
vector<vector<U>> dp(9,vector<U>(B+1));dp[0][0]=1;for(int a=1;a<=137;a++){if(a%17==0)continue;int q=a/17,w=17*a-1;for(int j=q;j<=8;j++)for(int b=w;b<=B;b++)dp[j][b]+=dp[j-q][b-w];}for(int j:{3,8}){U n=0;for(U x:dp[j])n+=x;cout<<"dp"<<j<<' '<<n<<endl;}
vector<U> l(B+1);l[0]=1;for(int a=1;a<17;a++)for(int w=17*a-1;w<=B;w++)l[w]+=l[w-(17*a-1)];for(int w=1;w<=B;w++)l[w]+=l[w-1];U sum=0;for(auto&r:v)sum+=l[B-r.w];U n=0;for(U x:dp[3])n+=x;cout<<"factored count "<<sum<<" lowDP "<<l[B-minw]<<endl;assert(sum==n&&l[B-minw]==lowcount);}
```

## Control and provenance

Preserve original EM-EMF6D046-5A2844, EM-X6-FB6990, EM-DVR-F73673, EM-PARITYREV-12B648 and all original RR/DR contributor histories. Reference pass 4 original request dvr-20261129-1304-t6-reference-pass4-unrestricted-q12-v1 is now SUCCEEDED, RVP-3EF9F11B8DBA0F754009 at 829bc7392a5f5892e24c439584f7a9cde47ae822; immutable GitHub blob 798bd4cea7e5cb421e35de9af6452876511ae3e6 read back. It covers Q>=12 but not this later split. Child q1 request dvr-20261129-1304-p17-child-current-task-v1 SUCCEEDED; COMPLETE/ACCEPTED RR-81586AD70E1CEA1B7140 DR-A550BA4AE2C2C51AA899; do not reassign. Parent RR-C428294CF760BD8D99AA remains nonterminal RETURN_TO_OWNER, no acceptance or Working Truth. Recovery-aware dispatch dvr-20261129-1402-recovery-aware-dispatch-v1 queued; consume original receipt, not a claim. No protected state write by this note.
