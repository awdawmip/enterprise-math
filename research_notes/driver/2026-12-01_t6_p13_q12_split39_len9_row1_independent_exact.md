# T6 p13 Q12 split (3,9), length9 row1: independent exact affine exhaustion
2026-12-01; EM-DVR-DEBB5E, shared informed nonblind context; original author EM-DIRECT-D03BC9/RA-A468735D7C934B25C4B9614F. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Same exact kernel preparation, mathematical model and proof as row0 in 34b2f8a7b7c992a06b1b186519e22cb04caa7ab6:research_notes/driver/2026-12-01_t6_p13_q12_split39_len9_row0_independent_exact.md. Full original eligible domain, including common vertical atoms, no dependency on lower-Q cancellation exclusion. Positive q partition (1,2), negative (1,1,1,1,1,1,1,1,1). No H0 equality/maximal-prime condition. This is new independent finite computation in shared context, not an independent decisive review of own contribution or protected Task execution.

Reused exact prep.py/params.txt from row0, generalized only roster enumerator and leaf decoder. Actual local scan_general.cpp SHA256 cd8eb84dc7269cd6668be81b78c8cbbe30f40922a7bb982cb524889ee0a726ff, output len9row1.txt d651f000f8d6a1184cd0d05f8f4f325347ed5a1462441f8e6c8219388bbbb9cc. g++ -O3 -std=c++17 scan_general.cpp -lgmpxx -lgmp -o scan_general; ./scan_general 1 2 -- 1 1 1 1 1 1 1 1 1. 17.44s, maxrss 2048 KiB. Every relaxed leaf was checked against all six congruences, exact squared weighted norm and both actual mass budgets. All 15,596,496 budget-eligible pairs visited; all three relaxed leaves over cap. No lower-Q assumption needed. Independent previous census raw/over/common counts agree exactly. Split39 now 80/90 detailed classes; Q12 6/7. No formal Result acceptance, Task completion, or ownership changes. Following attempted row2 run was interrupted by command timeout with empty output, no class completion or counts inferred.

## Executed result
R = first negative r, raw, over, common (including over), recursion nodes, relaxed leaves, valid leaves. W gives actual a=13q+r, u, masses, norm.
```
W A 17 28 B 14 15 16 20 21 21 21 23 24 u -53 -17 7 -12 -9 -2 -3 1 1 -4 3 5 mass 2269 5455 norm 2531235
W A 25 36 B 16 18 18 18 18 22 22 23 24 u 6 -15 -5 17 7 2 4 1 -5 0 0 -4 mass 2795 4083 norm 2019027
W A 15 27 B 18 19 19 19 19 21 21 22 22 u 1 1 -6 3 3 -2 -5 -12 1 -2 3 -1 mass 1468 4812 norm 2152459
R 1 10883808 2149776 5107752 16723559 1 0
R 2 6301152 1995696 2858856 8229543 0 0
R 3 3500640 1684800 1527240 3465300 1 0
R 4 1853280 1255248 772200 1140950 0 0
R 5 926640 796464 365508 247814 1 0
R 6 432432 419616 159588 24339 0 0
R 7 185328 185184 62964 266 0 0
R 8 71280 71280 21780 0 0 0
R 9 23760 23760 6300 0 0 0
R 10 6480 6480 1404 0 0 0
R 11 1296 1296 204 0 0 0
R 12 144 144 12 0 0 0
TOTAL 24186240 8589744 10883808 29831771 3 0
```

## Executed scan_general.cpp
```cpp
#include <gmpxx.h>
#include <array>
#include <vector>
#include <iostream>
#include <fstream>
#include <cassert>
#include <algorithm>
#include <cstdlib>
using namespace std; using Z=mpz_class; using I=long; constexpr int N=12,CAP=2331;
I B; Z Q,L[N],S[N],M[N][N],step[N]; I C[169][N]{},U[N][N],z[N],c[N];
vector<int> pp,np,pa,na; int shard; I cp,cn;
struct Count{long long raw=0,over=0,common=0,nodes=0,leaves=0,valid=0;}; Count cnt[13];
struct Roster{vector<int> a; array<I,N> c{}; I w=0;};vector<Roster> pos;
Z mod(Z a,const Z& b){Z r;mpz_mod(r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return r;}
I modI(I a,I b){a%=b;return a<0?a+b:a;}
I powI(I a,int n,I m){I b=1;while(n--){b=(b*a)%m;}return b;}
I inv(I a,I m){I t=0,nt=1,r=m,nr=a;while(nr){I q=r/nr;I x=t-q*nt;t=nt;nt=x;x=r-q*nr;r=nr;nr=x;}assert(r==1);return modI(t,m);}
void emit(){++cnt[shard].leaves;I u[N]{},ma=cp,mb=cn,norm=0;for(int i=0;i<N;i++){I t=0;for(int j=0;j<N;j++)t+=z[j]*U[j][i];assert(t%B==0);u[i]=t/B;I w=13*(i+1)-1;ma+=w*max(0L,u[i]);mb+=w*max(0L,-u[i]);norm+=w*w*u[i]*u[i];}assert(norm<=(CAP-cp)*(CAP-cp)+(CAP-cn)*(CAP-cn));for(int k=1,m=13;k<=6;k++,m*=13){I t=0;for(int a:pa)t+=powI(inv(a,m),k,m);for(int a:na)t-=powI(inv(a,m),k,m);for(int i=0;i<N;i++)t+=u[i]*powI(inv(i+1,m),k,m);assert(modI(t,m)==0);}if(max(ma,mb)<=CAP)++cnt[shard].valid;cout<<"W A";for(int a:pa)cout<<' '<<a;cout<<" B";for(int a:na)cout<<' '<<a;cout<<" u";for(I x:u)cout<<' '<<x;cout<<" mass "<<ma<<' '<<mb<<" norm "<<norm<<'\n';}
void rec(int i,const Z& rem){if(i<0){emit();return;}++cnt[shard].nodes;Z off=0;for(int j=i+1;j<N;j++)off+=M[i][j]*z[j];Z v=S[i]*c[i]+off;Z y=mod(v,step[i]);if(2*y>step[i])y-=step[i];auto visit=[&](const Z& yy){Z cost=L[i]*yy*yy;if(cost>rem)return;Z zi=(yy-off)/S[i];assert(zi*S[i]==yy-off && zi.fits_slong_p());z[i]=zi.get_si();assert(modI(z[i]-c[i],B)==0);rec(i-1,rem-cost);};visit(y);Z y2=y;if(y>=0)y2-=step[i];else y2+=step[i];visit(y2);}
void positive(int i){if(i==(int)pp.size()){Roster r;r.a=pa;for(int a:pa){r.w+=13*a-1;for(int k=0;k<N;k++)r.c[k]+=C[a][k];}pos.push_back(r);return;}int lo=i&&pp[i]==pp[i-1]?pa.back()%13:1;for(int r=lo;r<=12;r++){pa.push_back(13*pp[i]+r);positive(i+1);pa.pop_back();}}
void negative(int i){if(i==(int)np.size()){shard=na.front()%13;cn=0;I nsum[N]{};for(int a:na){cn+=13*a-1;for(int k=0;k<N;k++)nsum[k]+=C[a][k];}for(const auto& p:pos){++cnt[shard].raw;bool common=false;for(int a:p.a)if(find(na.begin(),na.end(),a)!=na.end())common=true;cnt[shard].common+=common;cp=p.w;if(cp>CAP||cn>CAP){++cnt[shard].over;continue;}pa=p.a;for(int k=0;k<N;k++)c[k]=modI(nsum[k]-p.c[k],B);I r2=(CAP-cp)*(CAP-cp)+(CAP-cn)*(CAP-cn);rec(N-1,Q*r2);}return;}int lo=i&&np[i]==np[i-1]?na.back()%13:1;for(int r=lo;r<=12;r++){na.push_back(13*np[i]+r);negative(i+1);na.pop_back();}}
int main(int argc,char** argv){assert(argc>=4);bool neg=false;for(int i=1;i<argc;i++){string s=argv[i];if(s=="--"){neg=true;continue;}(neg?np:pp).push_back(atoi(argv[i]));}int sp=0,sn=0;for(int q:pp)sp+=q;for(int q:np)sn+=q;assert(sp==3&&sn==9&&is_sorted(pp.begin(),pp.end())&&is_sorted(np.begin(),np.end()));ifstream f("params.txt");f>>B>>Q;for(int i=0;i<N;i++){f>>L[i]>>S[i];step[i]=B*S[i];for(int j=0;j<N;j++)f>>M[i][j];assert(L[i]*step[i]*step[i]>Q*(2L*CAP*CAP));}for(int a=1;a<=168;a++)if(a%13){int b;f>>b;assert(b==a);for(I& x:C[a])f>>x;}for(auto& row:U)for(I& x:row)f>>x;assert(f);positive(0);negative(0);Count t;for(int i=1;i<=12;i++){auto r=cnt[i];cout<<"R "<<i<<' '<<r.raw<<' '<<r.over<<' '<<r.common<<' '<<r.nodes<<' '<<r.leaves<<' '<<r.valid<<'\n';t.raw+=r.raw;t.over+=r.over;t.common+=r.common;t.nodes+=r.nodes;t.leaves+=r.leaves;t.valid+=r.valid;}cout<<"TOTAL "<<t.raw<<' '<<t.over<<' '<<t.common<<' '<<t.nodes<<' '<<t.leaves<<' '<<t.valid<<'\n';}
```
