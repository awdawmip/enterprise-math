# T6 unrestricted p17 Q11 split (5,6): exact exclusion

2026-11-29; progress event dvr-20261129-1500-p17-q56. Continuing informed research from historical Driver EM-DVR-DEBB5E, not a current DA/CLAIM assertion. Author-side extension, not independent decisive review. Current Sites backend identity check failed before operation dispatch. Independent noncanonical research fallback per docs/RESEARCH_CONSOLE_FALLBACK.md.

## Statement and proof
Retain the observer bridge, squared-17 cancellation, positive exponent mass <=2331 per side, H1..H5 equality, common denominator cancellation, and no maximal-prime or H0 restriction from ab71f7bedf8135d3f9ca28a36f475dccb9d8c5c1:research_notes/driver/2026-11-29_t6_p17_unrestricted_q12_five_adic_exclusion.md. In particular for d=17a with 17 not dividing a the necessary signatures are sums of a^(-k) mod 17^k, k=1..5; the separate vertical order q is sum floor(a/17). The unordered split (5,6) cannot occur. Every admissible multiset of cofactors 1..137, 17 not dividing a, is uniquely a positive-order roster and a q0 multiset. Sorted DFS, residual mass lower bound 289 per unit order, and exact combined mass cap give exhaustive coverage. The first three components have an injective mixed radix index in [0,17^6); absence from the exact projection of the q6 domain excludes a match. All remaining q5 states are checked against the full five-component q6 key, encoded injectively in [0,17^15). Open addressing checks the exact key (stored as key+1, with zero empty); hash collisions never count as equality. q6 index count equals distinct count, so optional sixth-component check loses no representatives. No five-component match. All arithmetic is integer; max modulus 17^6 and its squared residue products fit uint64, five-component key fits uint64. Independent unbounded-knapsack DP verifies coverage. This is a direct exact algorithm using the existing signature method, not a new general method claim.

## Actual local execution
g++ -O3 -std=c++17 -pthread join.cpp -o join; /usr/bin/time -f 'elapsed=%e maxrss=%M' ./join 5
```
q 5 r 6 rosters 30040 47628 low 1323872
indexed 25406103
split 5,6 count 549942180 indexed 25406103 distinct 25406103 prefilter_pass 353907482 hits5 0 hits6 0 dp 549942180 25406103
elapsed=24.04 maxrss=850088
```
maxrss in KiB. Fifth signature sufficient; sixth comparison is auxiliary and zero trivially. Together with q38 exclusion (30918798b7fde21c52fd9bde447b410998e3e247), only (4,7) remains at Q=11. Q<=11 still, no parent completion.

## Executed source
```cpp
#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cstdint>
#include <cassert>
#include <thread>
#include <atomic>
using namespace std;using U=uint64_t;using S=array<uint32_t,6>;constexpr int B=2331;constexpr uint32_t P3=24137569;
S mods,sg[138];struct R{int w;S s;};vector<R> lo;
S add(S a,const S&b){for(int k=0;k<6;k++){a[k]+=b[k];if(a[k]>=mods[k])a[k]-=mods[k];}return a;}
U powmod(U a,U k,U m){U b=1;while(k){if(k&1)b=b*a%m;a=a*a%m;k>>=1;}return b;}
U key(const S&a,int n){U t=0;for(int k=n-1;k>=0;k--)t=t*mods[k]+a[k];return t;}
void vert(vector<R>& v,int q,int a,int w,S s){if(!q){v.push_back({w,s});return;}for(int j=a;j<=137;j++){if(j%17==0)continue;int h=j/17,c=17*j-1;if(h>q)break;if(w+c+289*(q-h)>B)continue;vert(v,q-h,j,w+c,add(s,sg[j]));}}
void low(int a,int w,int cap,S s){lo.push_back({w,s});for(int j=a;j<17;j++){int c=17*j-1;if(w+c>cap)break;low(j,w+c,cap,add(s,sg[j]));}}
U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
struct H{vector<U> h;vector<uint32_t> s6;size_t mask; U distinct=0;H(int p):h(1ULL<<p),s6(1ULL<<p),mask(h.size()-1){};void put(U k,uint32_t z){U a=k+1;size_t i=mix(k)&mask;while(h[i]&&h[i]!=a)i=(i+1)&mask;if(!h[i]){h[i]=a;s6[i]=z;++distinct;}else assert(s6[i]==z);}
int get(U k,uint32_t z)const{size_t i=mix(k)&mask;while(h[i]){if(h[i]==k+1)return s6[i]==z?2:1;i=(i+1)&mask;}return 0;}};
uint32_t sum3(const S&a,const S&b){uint32_t x=a[0]+b[0],y=a[1]+b[1],z=a[2]+b[2];if(x>=17)x-=17;if(y>=289)y-=289;if(z>=4913)z-=4913;return (z*289+y)*17+x;}
struct Counts{U count=0,pass=0,h5=0,h6=0;};
int main(int argc,char**argv){int q=argc>1?atoi(argv[1]):5;int r=11-q;uint32_t m=1;for(int k=0;k<6;k++){m*=17;mods[k]=m;for(int a=1;a<=137;a++)if(a%17)sg[a][k]=powmod(powmod(a,m-m/17-1,m),k+1,m);}assert(P3==17*289*4913);vector<R> v,w;vert(v,q,18,0,{});vert(w,r,18,0,{});int minw=B;for(auto&a:v)minw=min(minw,a.w);low(1,0,B-minw,{});sort(lo.begin(),lo.end(),[](auto&a,auto&b){return a.w<b.w;});cerr<<"q "<<q<<" r "<<r<<" rosters "<<v.size()<<" "<<w.size()<<" low "<<lo.size()<<endl;
H h(r==6?26:19);vector<uint8_t> pre(P3);U nw=0;for(auto&a:w)for(auto&b:lo){if(a.w+b.w>B)break;S s=add(a.s,b.s);h.put(key(s,5),s[5]);pre[key(s,3)]=1;++nw;}assert(nw==h.distinct);cerr<<"indexed "<<nw<<endl;
constexpr int T=4;array<Counts,T> counts{};array<thread,T> threads;atomic<size_t> cursor{0};for(int t=0;t<T;t++)threads[t]=thread([&,t]{auto &c=counts[t];for(;;){size_t i=cursor.fetch_add(1);if(i>=v.size())break;auto&a=v[i];for(auto&b:lo){if(a.w+b.w>B)break;++c.count;uint32_t x=sum3(a.s,b.s);if(!pre[x])continue;++c.pass;S s=add(a.s,b.s);int z=h.get(key(s,5),s[5]);if(z){++c.h5;if(z==2)++c.h6;}}}});for(auto&t:threads)t.join();Counts c;for(auto&a:counts){c.count+=a.count;c.pass+=a.pass;c.h5+=a.h5;c.h6+=a.h6;}
vector<vector<U>> dp(9,vector<U>(B+1));dp[0][0]=1;for(int a=1;a<=137;a++){if(a%17==0)continue;int j0=a/17,c=17*a-1;for(int j=j0;j<=8;j++)for(int b=c;b<=B;b++)dp[j][b]+=dp[j-j0][b-c];}U dq=0,dr=0;for(U a:dp[q])dq+=a;for(U a:dp[r])dr+=a;assert(dq==c.count&&dr==nw);cout<<"split "<<q<<","<<r<<" count "<<c.count<<" indexed "<<nw<<" distinct "<<h.distinct<<" prefilter_pass "<<c.pass<<" hits5 "<<c.h5<<" hits6 "<<c.h6<<" dp "<<dq<<" "<<dr<<endl;}
```

## Control / contribution
Prior roster EM-EMF6D046-5A2844, pure H012 EM-X6-FB6990, planning EM-DVR-F73673 and EM-PARITYREV-12B648, previous author-side EM-DVR-DEBB5E extensions preserved. No claim, formal review, Reference, Result, Task, or owner modification. em_status and receipt read for dvr-20261129-1402-recovery-aware-dispatch-v1 failed BACKEND_IDENTITY_CHECK_UNAVAILABLE / operation_sent=false; original request outcome remains unknown. Do not replay it. Previous pass4 success evidence and q38 source retained. Next run same code with argument 4, validate counts and collisions.