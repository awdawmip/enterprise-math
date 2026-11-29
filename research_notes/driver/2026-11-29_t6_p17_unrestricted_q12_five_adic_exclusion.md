# T6 unrestricted p17 total vertical order 12 excluded by five-adic signatures

2026-11-29. Existing informed RESEARCH_DRIVER EM-DVR-DEBB5E, own continuing session. Author-side extension in shared nonblind context, not an independent decisive Review. Progress event dvr-20261129-1304-p17-q12-unrestricted.

## Statement

For positive exponent shapes with separate exponent mass <=2331, let d=e+1 and H_k=sum(1-1/d)^k. Assume equality of H_1,...,H_5 (not H_0), and cancel common denominators. For remaining d=17a with 17 not dividing a, sum floor(a/17) with multiplicity across both sides, obtaining Q. Then Q<=11, without maximal-prime restrictions.

Reuse the exact observer bridge, squared-17 cancellation and Q>=14 exclusion at 8450e16c8ba2186964a71e825b46bc8d8edc9310:research_notes/driver/2026-11-29_t6_p17_high_vertical_order_without_maximal_prime.md, and Q=13 exclusion at 5d06d79f95861b3f0e32baaf09725c4281e32129:research_notes/driver/2026-11-29_t6_p17_unrestricted_q13_four_adic_exclusion.md. Inverse binomial transform gives Delta S_k=Delta H_0, an integer, and thus equality of the first five 17-adic signatures sigma(U)=(sum a^{-k} mod 17^k)_{k=1}^5 after the previously proved cancellation of squared-17 terms. Arbitrary 17-free completion is permitted. Each side's q<=8; q8 is exactly singleton a=137. The unordered splits of Q=12 are (4,8),(5,7),(6,6).

All once-17 atoms have 1<=a<=137, 17 not dividing a, mass 17a-1, order floor(a/17). Separate into positive-order rosters and q0 multisets (a=1..16). Sorted nondecreasing recursion enumerates each exactly once; the vertical pruning bound 289 times the residual order is a lower bound, and all mass comparisons apply the true cap 2331. For each q the low-part cap B-minimum vertical roster mass covers every feasible low part; combining with each actual vertical mass imposes the original budget. The mixed radix key of the five residues is injective, with range size 17^15=2862423051509815793<2^64. Modular inverses by Euler's theorem and powers use exact integer arithmetic; even 17^6 fits uint32_t and products of residues fit uint64_t.

* (6,6): Sort every complete q6 five-signature key. Every key is distinct, so any two matching q6 multisets must be identical, impossible after cancellation.
* (4,8): For every q4 vertical roster, index the difference of the singleton q8 signature and the roster signature; stream all allowable q0 multisets and test combined mass for every equal key. No match. This covers the full q4 domain by factorization, not 4.25 billion explicit comparisons.
* (5,7): Hash the complete q7 five-signature set, query every complete q5 multiset under the cap. No match. A set suffices for absence of an intersection.

The prior smooth-domain Q=12 theorem at 6b886e4d07a22033ea48598c7a40c1fede34e92b:research_notes/driver/2026-11-24_t6_p17_q12_q13_full_observer_four_five_adic_exclusion.md required maximal prime 17 and H0 equality. This extension removes both, includes the formerly excluded q8 singleton, and expands q6 from 6992576 to 25406103 states. It does not re-prove the same restricted domain as an independent review.

## Actual local exact execution

g++ -O3 -std=c++17, three runs:
- q6: rosters 47628 low 65124 states 25406103; distinct5 25406103 equal5_pairs 0; dp6 25406103. elapsed=2.04s maxrss=203244 KiB.
- q4/q8: q4 rosters 6460 lowcount 15451625 hits5 0. elapsed=0.54s maxrss=2176 KiB.
- q5/q7: q5 rosters 30040 lowcount 1323872 states5 549942180 states7 204322 distinct7 204322 hits5 0. elapsed=16.33s maxrss=60792 KiB.
- Separate Python arbitrary-precision unbounded-knapsack DP, q=0..8: 18349394075,34086191006,30964104903,15553612455,4248763199,549942180,25406103,204322,1. Maximum individual entry 225002248. Confirms domain sizes and no overflow in the integer count.

## Executed source 1: q6.cpp

Local SHA256 313246256d124adef0a59cb8c5d51626414cdb154a55b4f71467cf1991160aa6.

```cpp
#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cstdint>
#include <cassert>
using namespace std;
using U=uint64_t; using S=array<uint32_t,6>; constexpr int B=2331;
S mods,sg[138]; struct R{int w; S s;}; vector<R> v,lo;
S add(S a,const S&b){for(int k=0;k<6;k++){a[k]+=b[k];if(a[k]>=mods[k])a[k]-=mods[k];}return a;}
U powmod(U a,U k,U m){U b=1;while(k){if(k&1)b=b*a%m;a=a*a%m;k>>=1;}return b;}
U key(const S&a,int n){U t=0;for(int k=n-1;k>=0;k--)t=t*mods[k]+a[k];return t;}
void vert(int q,int a,int w,S s){if(!q){v.push_back({w,s});return;}for(int j=a;j<=137;j++){if(j%17==0)continue;int h=j/17,c=17*j-1;if(h>q)break;if(w+c+289*(q-h)>B)continue;vert(q-h,j,w+c,add(s,sg[j]));}}
void low(int a,int w,int cap,S s){lo.push_back({w,s});for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;low(j,w+c,cap,add(s,sg[j]));}}
int main(){uint32_t m=1;for(int k=0;k<6;k++){m*=17;mods[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}vert(6,18,0,{});int minw=B;for(auto&r:v)minw=min(minw,r.w);low(1,0,B-minw,{});sort(lo.begin(),lo.end(),[](auto&a,auto&b){return a.w<b.w;});vector<U> keys;keys.reserve(25406103);for(auto&r:v)for(auto&l:lo){if(r.w+l.w>B)break;keys.push_back(key(add(r.s,l.s),5));}cout<<"rosters "<<v.size()<<" low "<<lo.size()<<" states "<<keys.size()<<endl;sort(keys.begin(),keys.end());U pairs=0;size_t unique=0;for(size_t i=0,j;i<keys.size();i=j){for(j=i+1;j<keys.size()&&keys[j]==keys[i];j++);U n=j-i;pairs+=n*(n-1)/2;++unique;}cout<<"distinct5 "<<unique<<" equal5_pairs "<<pairs<<endl;
// independent mass/count DP
vector<vector<U>> dp(7,vector<U>(B+1));dp[0][0]=1;for(int a=1;a<=137;a++){if(a%17==0)continue;int q=a/17,w=17*a-1;for(int j=q;j<=6;j++)for(int b=w;b<=B;b++)dp[j][b]+=dp[j-q][b-w];}U count=0;for(U x:dp[6])count+=x;cout<<"dp6 "<<count<<endl;assert(count==keys.size());}
```

## Executed source 2: q48q57.cpp

Local SHA256 e3f178024b0f3207ec2132805a94f19b384440aadd092beb207ad30dce82d60f. Reconstruct from the first source's prefix before int main(), add the two includes after cassert, then append the following (one blank line between prefix and sub). Run binary with argument 4 and 5 separately.

```cpp
#include <unordered_map>
#include <unordered_set>
```

```cpp
S sub(S a,const S&b){for(int k=0;k<6;k++)a[k]=(a[k]+mods[k]-b[k])%mods[k];return a;}
unordered_multimap<U,int> target; U lowcount=0,hits=0; S q8;
void stream(int a,int w,int cap,S s){++lowcount;auto p=target.equal_range(key(s,5));for(auto it=p.first;it!=p.second;++it){if(w+v[it->second].w<=B)++hits;}for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;stream(j,w+c,cap,add(s,sg[j]));}}
int main(int argc,char**argv){uint32_t m=1;for(int k=0;k<6;k++){m*=17;mods[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}
int q=argc>1?atoi(argv[1]):4;vert(q,18,0,{});int minw=B;for(auto&r:v)minw=min(minw,r.w);
if(q==4){q8=sg[137];for(int i=0;i<(int)v.size();i++)target.emplace(key(sub(q8,v[i].s),5),i);stream(1,0,B-minw,{});cout<<"q4 rosters "<<v.size()<<" lowcount "<<lowcount<<" hits5 "<<hits<<endl;}
if(q==5){auto v5=move(v);v.clear();vert(7,18,0,{});low(1,0,B-minw,{});sort(lo.begin(),lo.end(),[](auto&a,auto&b){return a.w<b.w;});unordered_set<U> h;h.reserve(250000);U count7=0,count5=0;for(auto&r:v)for(auto&l:lo){if(r.w+l.w>B)break;h.insert(key(add(r.s,l.s),5));++count7;}for(auto&r:v5)for(auto&l:lo){if(r.w+l.w>B)break;hits+=h.count(key(add(r.s,l.s),5));++count5;}cout<<"q5 rosters "<<v5.size()<<" lowcount "<<lo.size()<<" states5 "<<count5<<" states7 "<<count7<<" distinct7 "<<h.size()<<" hits5 "<<hits<<endl;}
vector<vector<U>> dp(9,vector<U>(B+1));dp[0][0]=1;for(int a=1;a<=137;a++){if(a%17==0)continue;int j0=a/17,w=17*a-1;for(int j=j0;j<=8;j++)for(int b=w;b<=B;b++)dp[j][b]+=dp[j-j0][b-w];}for(int j:{4,5,6,7,8}){U count=0;for(U x:dp[j])count+=x;cout<<"dp"<<j<<' '<<count<<endl;}}
```

Independent count:

```python
B=2331; dp=[[0]*(B+1) for _ in range(9)];dp[0][0]=1
for a in range(1,138):
 if a%17==0:continue
 q=a//17;w=17*a-1
 for j in range(q,9):
  for b in range(w,B+1):dp[j][b]+=dp[j-q][b-w]
print([(j,sum(dp[j])) for j in range(9)])
print('max entry',max(map(max,dp)), '17^15',17**15)
```

## Provenance and next frontier

Preserve EM-EMF6D046-5A2844 roster contribution, EM-X6-FB6990 pure H012, EM-DVR-F73673 and EM-PARITYREV-12B648 planning, and same Driver's previous synthesis and extension. Q<=11 is an author-side bounded exact result, not an independent review or global T6=2332. Q=11 splits (3,8),(4,7),(5,6) are next if not already covered in unrestricted scope; the latter two require scalable join or improved arithmetic pruning. Binary 188 candidates and X6 native event frontier unchanged. No protected control state changed by this note.
