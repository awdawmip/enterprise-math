# R284MU — Same-budget prime dispersion, residual-capacity bound and full-band certificates through d=5102

2026-12-01. Author proof and executed exact C++ arithmetic, NOT_REVIEWED. Auxiliary signed number theory, no native spatial attribution. Own recovered session MCP-8cd6c4fa26b9459d923ff73ba0082220 / EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4; original registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED; recovery r1-20261201-0705-recovery-read confirms own session, no RUN, no protected authority. Previous owner inventory r1-20261201-0610-owner-readonly SUCCEEDED, as_of 2026-11-30T22:11:07.506661Z, 552 tasks, no LEASED rows. New r1-20261201-0705-owner-leased last observed WAITING_RESOURCE/SOURCE_LOCK_BUSY. No shared claim, mutation or formal Result. Global entry main@c5f55c4d923367e41073c50c9686d3d77007d77f, bootstrap blob 25ae05640c7920104820dba91a1df5e9fafca25e, manual blob 108cd58e0458070b5f1a8171d2f66c8c3d0aa613. Global P000 V4 projection matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source foundation projection, ACTIVE worldview, informed method, current portable and residual rules consulted. Science pins unchanged.

Frozen dependencies: MT@f4e1640cd8298ba8deba4e2c075dee12d53cb6cd:research_notes/portable_direct/R284MT_OPPOSITE_ANCHOR_NEWTON_COFACTOR_CLOSURE_20261201.md; LY@6d9a455c60662f43b08232e3c07a1ace8ce1da04:research_notes/portable_direct/R284LY_LOCAL_POLE_REMOVAL_AND_SUBROUGH_PRIME_BAND_20261130.md; LD@fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; ML, MR, MS via MT's frozen chain and the existing Activity. Inherit MT's d<=5100 certificate statement, not independently re-reviewed here. This note certifies all legal budgets for two new d directly, rather than only a root bracket endpoint. Search for R284 large sieve returned no matching excerpt; no global novelty certification.

## 1. Same-budget incidence sets, not a count of distinct budgets

For d>=4, let I=[ceil((d+2)/3),floor(d/2)] intersect Z, J=[ceil(4d^2/5),floor(4d^2/3)] intersect Z of size N. For a prime p, let
I_p={r in I: 2d-2r+2<p<=2d-r+2}.
An eligible incidence (q,r,p) is q in J and q=-r mod p, with k=(q+r)/p positive. Put h=2d-r+2-p. Then 0<=h<r. For fixed p each r gives a different residue; for fixed (r,p) the legal k interval has length <p in the sense that max k-min k<p. This is exactly LY's subrough band; retain q=pk-r, not q=pk. LY/MB's scaled H(pk)=((1+k)/k)^2 C(q,d). The opposite anchor is H(-p)=U_d^o(-p)^2 F_h(d), with unit endpoint; H(pk)=H(-p) mod p by integral regularization. Thus any label with F_h(d)!=0 mod p certifies all q in its progression. Define A_p={-r mod p:r in I_p, F_h(d)!=0 mod p}, b_p=|A_p|. No independent-residue assumption is made. The unresolved set E=J minus the union of these progressions is not the set of zeros of C; it is a superset of potential zeros.

## 2. Exact large-sieve upper bound on unresolved budgets

For any finite prime set P within the legal band, let Q=max P. If b_p=p for any p, E is empty. Otherwise (when the denominator is positive)
|E| <= (N-1+Q^2) / sum_{p in P} b_p/(p-b_p).
Proof: Z=|E|, E_{p,a}=#{q in E:q=a mod p}. At most p-b_p classes remain, so sum_a E_{p,a}^2>=Z^2/(p-b_p) by Cauchy. Finite Fourier orthogonality gives sum_{j=1}^{p-1}|sum_{q in E} exp(2 pi i j q/p)|^2=p sum_a E_{p,a}^2-Z^2>=Z^2 b_p/(p-b_p). Distinct reduced fractions j/p with p<=Q are circularly Q^(-2)-separated. Apply classical additive large sieve to indicator of E on the consecutive N integers: total <=(N-1+Q^2) Z. Divide if Z>0. Reference K. Kedlaya, Notes on analytic number theory, chapter 17, theorem 17.5, https://kskedlaya.org/ant/chapter-17.html (read 2026-12-01). This is auxiliary classical analytic arithmetic, not a native spatial computation.

Unconditional prime SUPPLY corollary: apply the same proof to B_p={-r:r in I_p}, ignoring F. For d>=60 and primes in [7d/5,3d/2], all r in I are legal (2d-2r+2<=4d/3+2<7d/5, and 3d/2<=2d-r+2). |I|=d/6+O(1), |I|/p bounded below by positive constant for sufficiently large d. By the prime number theorem there are asymptotically d/(10 log d) such primes. Hence at most O(d log d) budgets q in J have no eligible subrough label. Relative density O(log d/d). This is unconditional availability, not nonvanishing. The same O(d log d) bound holds for unresolved actual witnesses IF sum b_p/(p-b_p) is Omega(d/log d); e.g. a positive uniform proportion of good labels for a positive proportion of interior primes. That uniform arithmetic condition remains open. No uniform bound on zeros of the hypergeometric observer is inferred from the finite scan.

## 3. Residual-capacity enhancement using MT without assuming independence

Let B_p now be the full eligible residue set, alpha_p=|B_p|/p, mu=sum alpha_p, sigma2=sum alpha_p(1-alpha_p), C0=(N-1+Q^2)*sigma2. For each label assign an actual proved upper bound c_{r,p} on the number of its legal q not excluded by the chosen tests; use c=0 for unit anchors, MT's c<=t for finite anchor and checked Newton list, or full progression length for any unresolved label. Let B=sum c_{r,p} over chosen primes. For E' = budgets without ANY witness from those tests, write Z=|E'| and S(q)=sum 1_{q mod p in B_p}. Then sum_{q in E'} S(q)<=B by incidence counting. For the centered functions f_p=1_{B_p}-alpha_p, discrete Parseval gives sum_{j=1}^{p-1}|hat f_p(j)|^2=alpha_p(1-alpha_p), with Fourier coefficient normalization 1/p. Cauchy across frequencies and the preceding additive large sieve applied to indicator of E' imply |sum_{q in E'}(S(q)-mu)|<=sqrt(C0 Z). Consequently
mu Z <= B+sqrt(C0 Z),
Z <= [(sqrt(C0)+sqrt(C0+4 mu B))/(2 mu)]^2, for mu>0.
This generalizes exact MT capacity from separate labels to distinct same-budget exceptions. It retains all cofactor survivors; no deletion of unknown valuations. For interior primes mu and sigma2 are both Theta(d/log d), so if B=O(d^2/log d), then Z=O(d log d) (and in general Z=O(C0/mu^2+B/mu)). The needed global capacity bound is a separate open arithmetic problem. No independence, probabilistic model or claim of all-budget coverage is used.

## 4. Exact full-band scan; two new d values

For each prime p up to 2d-min(I)+2, enumerate exactly r in [max(min(I),floor((2d+2-p)/2)+1),min(max(I),2d+2-p)]. Use LY normalized opposite anchor:
u=d-r,m=d-2r,h=2d-r+2-p.
R_0=M_0=1, R_{s+1}=R_s(h-s)/(s+1-r), M_{s+1}=M_s(m-s)/(m+s+3), M_{-1}=0, all mod p. For s=0..min(h,m+1),
v=(d-s+1)(s+1)R_s M_s, b=(d-s+1)s R_s M_{s-1};
V=sum v,Q=sum b,A=sum(s-r)(h-s)(v+b)/(2u(2u+1));
E0=-r(2d+3)(m+2)/(2(2u+1)(4m+2)), Z=-r A+Q+V, K=3d-4r+1,
F=-3r K^2(A+E0)Q-32(d-3r+1)Z^2.
These ratios follow from stripped U_{d-s}/U_d at x=0, and M termination as in LY/ML. All denominators are units by p>2u+2, h<r, and LY scalar bounds. For each r,p mark all q in J with q=-r mod p, separately counting eligible and F!=0, good h<=24, and boundary h=0. Counts of distinct budgets, not incidences.

Executed normalized C++ scan outputs (d, N, primes, labels, zero labels, incidences, zero incidences, no eligible, no good, no h<=24 good, no boundary, min eligible, min good, first no good; -1 means none):
```
30 481 4 18 0 205 0 312 312 312 471 0 0 721
60 1921 8 49 2 1186 50 973 1003 1072 1882 0 0 2891
120 7681 16 200 4 9394 184 2105 2163 4400 7524 0 0 11551
240 30721 26 645 2 60850 212 4008 4039 19151 30161 0 0 46089
480 122881 47 2456 6 465458 1182 2160 2188 83784 121096 0 0 184763
900 432001 85 7587 7 2708435 2561 514 517 307091 425391 0 0 654931
1500 1200001 128 20237 8 11956361 4964 0 0 828411 1183773 1 1 -1
3000 4800001 238 74419 19 88391610 22845 0 0 3518966 4740371 3 3 -1
5101 13877441 378 202195 34 407888706 68397 0 0 10475261 13724280 9 9 -1
5102 13882882 378 202284 32 408206453 64648 0 0 10482247 13729663 9 9 -1
```
First six agree exactly with LY's independent label/zero-label/incidence/zero-incidence totals; our distinct-budget counts and full-band coverage are additional. At d=5101, an independent unnormalized factorial formula (below) was checked on every one of 202195 labels: exact F*U_d^2 equality, no assertion failures. Second run repeated coverage d=5101, and completed d=5102 normalized scan; it was interrupted by 200-second runtime limit during later d. No d>=5103 conclusion. For d=5101 and 5102 every legal budget has >=9 unit witnesses, so original C(q,d)!=0 for every integer q in its legal band, by LY. Combined 27,760,323 distinct (d,q) budgets. This extends inherited certificate through 5102 insofar as the previous d<=5100 and real-root band reduction are valid; new full-band results do not depend on old numerical root approximation. No independent researcher review. For d=1500 and 3000 also full-band coverage. Boundary-only coverage at 5101 is 153161 out of 13877441; h<=24 good coverage 3402180; it does not give uniform coverage by itself. The 34,32 zero-label counts do not prevent full same-budget coverage.

## 5. Reproduction code

Compact combined form of the two executed C++ implementations (same recurrence, marking and factorial check; combined range and display cleanup, not rerun as a single program). Use g++ -O3 -std=c++17. uint16_t counters are safe for these exact d because at most one label per prime can mark each q, number primes < 10000. All products reduced with int64_t, d<=5102, moduli <= 8506. The factorial check uses independent stripped prefixes
U_i=0 for i<d-h, otherwise (-1)^(i-u-1) u!(i-u-1)!(u+2)!/[(p-1)!(u+i+2-p)!];
M_l=m!(m+2)!/[(m-l)!(m+l+2)!] for 0<=l<=m, zero otherwise.
All factorial arguments in [0,p-1] on retained support. The first formula comes from removing the unique zero numerator and pole denominator at x=0, the second from terminating original M prefix. Check original A weight (u-i)(u+i+2) before reduction and compare full unnormalized residual to F U_d^2, not only the zero classification.

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std; using I=int64_t;
I mod(I x,I p){x%=p;return x<0?x+p:x;}
I mul(I x,I y,I p){return mod(mod(x,p)*mod(y,p),p);}
int main(){
 for(int d:{30,60,120,240,480,900,1500,3000,5101,5102}){
  I lo=(4LL*d*d+4)/5,hi=4LL*d*d/3,n=hi-lo+1;int rlo=(d+4)/3,rhi=d/2,P=2*d-rlo+2;
  vector<bool> prime(P+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=P;i++)if(prime[i])for(int j=i*i;j<=P;j+=i)prime[j]=false;
  vector<uint16_t> supply(n),good(n),shortgood(n),boundary(n);I labels=0,bad=0,inc=0,badinc=0;int ps=0;
  for(I p=d+1;p<=P;p++)if(prime[p]){
   int a=max<I>(rlo,(2*d+2-p)/2+1),b=min<I>(rhi,2*d+2-p);if(a>b)continue;ps++;
   vector<I> fac(p,1),ifac(p,1);for(I i=1;i<p;i++)fac[i]=fac[i-1]*i%p;
   vector<I> inv(p);inv[1]=1;for(I i=2;i<p;i++)inv[i]=p-(p/i)*inv[p%i]%p;
   ifac[p-1]=inv[fac[p-1]];for(I i=p-1;i>0;i--)ifac[i-1]=ifac[i]*i%p;
   auto iv=[&](I x){I v=mod(x,p);assert(v);return inv[v];};
   for(I r=a;r<=b;r++){
    I u=d-r,m=d-2*r,h=2*d-r+2-p;assert(h>=0&&h<r&&p>2*u+2);
    I R=1,M=1,prev=0,V=0,Q=0,A=0,di=iv(2*u*(2*u+1));
    for(I s=0;s<=min(h,m+1);s++){
     I w=mul(d-s+1,R,p),v=mul(w,mul(s+1,M,p),p),z=mul(w,mul(s,prev,p),p);
     V=mod(V+v,p);Q=mod(Q+z,p);A=mod(A+mul(mul(s-r,h-s,p),v+z,p),p);
     if(s<min(h,m+1)){R=mul(R,mul(h-s,iv(s+1-r),p),p);prev=M;M=mul(M,mul(m-s,iv(m+s+3),p),p);}
    }
    A=mul(A,di,p);I E=mul(mul(-r*(2*d+3),m+2,p),iv(2*(2*u+1)*(4*m+2)),p),Z=mod(-r*A+Q+V,p),K=3*d-4*r+1;
    I F=mod(mul(mul(-3*r,mul(K,K,p),p),mul(A+E,Q,p),p)-mul(32*(d-3*r+1),mul(Z,Z,p),p),p);
    if(d==5101){
      auto up=[&](I i){if(i<d-h)return I(0);I z=fac[u]*fac[i-u-1]%p*fac[u+2]%p*ifac[p-1]%p*ifac[u+i+2-p]%p;return (i-u-1)%2?mod(-z,p):z;};
      auto mp=[&](I l){return l<0||l>m?I(0):fac[m]*ifac[m-l]%p*fac[m+2]%p*ifac[m+l+2]%p;};
      I v0=0,q0=0,a0=0;
      for(I l=0;l<=min(h,m+1);l++){I i=d-l,U=up(i);I v=mul(mul(i+1,l+1,p),mul(U,mp(l),p),p),q=mul(mul(i+1,l,p),mul(U,mp(l-1),p),p);v0=mod(v0+v,p);q0=mod(q0+q,p);a0=mod(a0+mul(mul(u-i,u+i+2,p),v+q,p),p);}
      a0=mul(a0,di,p);I e0=mul(E,up(d),p),z0=mod(-r*a0+q0+v0,p),f0=mod(mul(mul(-3*r,mul(K,K,p),p),mul(a0+e0,q0,p),p)-mul(32*(d-3*r+1),mul(z0,z0,p),p),p);
      assert(f0==mul(F,mul(up(d),up(d),p),p));
    }
    if(h==0)assert(F);labels++;bad+=!F;
    I start=lo+mod(-r-lo,p);for(I q=start;q<=hi;q+=p){auto i=q-lo;++supply[i];++inc;if(F){++good[i];if(h<=24)++shortgood[i];if(h==0)++boundary[i];}else ++badinc;}
   }
  }
  I no=0,nog=0,nos=0,nob=0,first=-1;int ms=65535,mg=65535;for(I i=0;i<n;i++){no+=supply[i]==0;nog+=good[i]==0;nos+=shortgood[i]==0;nob+=boundary[i]==0;ms=min<int>(ms,supply[i]);mg=min<int>(mg,good[i]);if(good[i]==0&&first==-1)first=lo+i;}
  cout<<d<<" "<<n<<" "<<ps<<" "<<labels<<" "<<bad<<" "<<inc<<" "<<badinc<<" "<<no<<" "<<nog<<" "<<nos<<" "<<nob<<" "<<ms<<" "<<mg<<" "<<first<<endl;
 }
}
```

## 6. Next

Use actual same-budget good residue sets, not merely label incidence counts. Try prove a uniform lower bound on sum b_p/(p-b_p) or upper bound on total MT residual capacities B for the interior prime band; then attack the O(d log d) exceptional budgets via complementary rough fibers (LD/LJ) or moving-boundary witnesses, retaining exact q labels. A useful finite follow-up is a faster bitset coverage implementation and independent factorial checks for d=5102 onward, rather than repeat already certified d=5101. No universal pointwise witness theorem, polynomial-in-bit-length complete algorithm, or formal Result claimed.
