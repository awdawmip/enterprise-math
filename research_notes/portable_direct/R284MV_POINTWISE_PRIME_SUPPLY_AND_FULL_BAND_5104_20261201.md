# R284MV — Uniform pointwise subrough-prime supply and full-band certificates through d=5104

2026-12-01. Author proof and executed exact C++ scan; NOT_REVIEWED. Auxiliary classical signed arithmetic, not native X6 geometry or heartbeat/BRC-Shor computation. P000 unchanged; preserve joint budget/label incidences, not a prime-only replacement of the mother object. Own recovered session MCP-8cd6c4fa26b9459d923ff73ba0082220, EM-DIRECT-0C386E, TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4; registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED, current recovery r1-20261201-0758-own-recovery verified original session and no run. Owner inventory r1-20261201-0758-owner-leased-read SUCCEEDED as of 2026-11-30T23:59:35.680408Z, 552 tasks, no LEASED rows; no shared claim or formal Result. Global main@40e98787c1c13ae0308138b5ee3c5c81e0c5d320 entry blobs verified, P000 projection matches canonical global V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5 and companions, ACTIVE worldview, current informed and portable research rules consulted.

Frozen dependency MU@33532d41ce390171b71ba06cdd125a31433e5cde:research_notes/portable_direct/R284MU_SAME_BUDGET_PRIME_DISPERSION_AND_FULL_BAND_5102_20261201.md, with its unchanged LY/MT/LD pins and exact recurrence. Inherit prior d<=5102 certificate at its original scope. New proof targets the MU supply exception set rather than redoing large sieve or earlier finite coverage. No global novelty certification.

## 1. Main theorem: pointwise (not almost-all) eligible prime supply

Use MU's integer I_d=[ceil((d+2)/3),floor(d/2)] and J_d=[ceil(4d^2/5),floor(4d^2/3)]. S_d(q) counts distinct primes p for which there is r in I_d with 2d-2r+2<p<=2d-r+2 and q=-r (mod p). Such r is unique and k=(q+r)/p is a positive integer. Uniformly over ALL integer q in J_d,
S_d(q)=(c+o(1))d/log d,
c=-(1/2)log(4/3)+(1/6)log(9/8)+(5/3)log(10/9)>0.
For the fixed interior band 7d/5<=p<=3d/2, the same conclusion holds with c_int=(1/6)log(15/14)>0. Thus for sufficiently large d, every budget has Omega(d/log d) eligible prime labels (not necessarily nonzero witnesses); MU's O(d log d) supply-exception bound is replaced by eventual empty supply-exception set. No numerical effective threshold asserted.

## 2. Reciprocal phase estimate, uniform in budget

Write X=d, e(t)=exp(2 pi i t), fix a nonzero integer ell and fixed 0<a<b. For any eps>0 and any q in [4X^2/5,4X^2/3], uniformly in subinterval (aX,t] within (aX,bX], prove
sum_{aX<n<=t} Lambda(n)e(ell q/n) <<_{a,b,ell,eps} X^(15/16+eps).
We use the standard van der Corput second derivative test: if |f''| is comparable to rho>0 on an interval of length at most L, the exponential sum is O(L sqrt(rho)+rho^(-1/2)+1) with fixed comparability constants. Reference: Graham and Kolesnik, Van der Corput's Method of Exponential Sums, Thm 2.2, https://doi.org/10.1017/CBO9780511661976 ; also "On van der Corput's k-th derivative test for exponential sums", Thm 1, https://doi.org/10.1016/j.indag.2015.11.009 (statement checked 2026-12-01). The additive characters here are classical analytic tools; no native physical phase attribution.

Let U=V=floor(X^(1/8)), Lambda_1=Lambda*indicator(n<=U) pointwise, Lambda_2=Lambda-Lambda_1, mu_1=mu*indicator(n<=V) pointwise. With Dirichlet convolution denoted by *, 1 the constant arithmetic function, delta the convolution unit,
Lambda = Lambda_1 + mu_1*log - mu_1*Lambda_1*1 + (delta-mu_1*1)*Lambda_2.
This identity follows from log=1*Lambda, so no new convolution lemma is assumed. The first term vanishes in our interval for large X. The next two are Type I, with small variable m<=UV<=X^(1/4), coefficients bounded by O(log X) (use sum_{j|m}Lambda(j)=log m), and possibly a log weight on the long variable. For the phase ell q/(m n) on n~X/m, its second derivative in n is comparable to m^2/X with constants depending only on a,b,ell. On any truncated subinterval the bound is O_ell(sqrt X+sqrt X/m). Partial summation absorbs the log weight. Summing over m costs O(X^(3/4) log^C X).

For Type II, (delta-mu_1*1)(n) vanishes for n<=V. Both variables exceed X^(1/8) up to harmless floor constants. Coefficients are bounded by X^eta for each fixed eta>0 using the standard divisor bound and Lambda<=log(bX). Split dyadically into O(log^2 X) blocks m~M,n~N with MN comparable to X. Swap variables if needed so M>=N, hence M>>sqrt X, N>>X^(1/8). The condition aX<mn<=t is retained exactly.

Set H=floor(X^(1/8)). Split the n block into consecutive subintervals of length at most H; their number is O(N/H), allowing floor constants. Cauchy-Schwarz over those blocks and m yields, for the dyadic sum T,
|T|^2 << X^(4eta) M (N/H) [MN + NH sqrt(MH)].
Here is the off-diagonal justification. Expanding the unweighted m sum after Cauchy, each pair n,n' in the same short block restricts m to the intersection of two intervals, still an interval. For Delta=|n-n'| in [1,H], its phase is ell q(1/n-1/n')/m, with second derivative in m comparable to X^2 Delta/(N^2 M^3), hence to Delta/M since MN~X. The second derivative bound is O(sqrt(M Delta)+sqrt(M/Delta)+1)=O(sqrt(MH)). There are O(NH) such ordered pairs in total; diagonal terms cost O(MN). The two coefficient factors in each squared bound and the first Cauchy coefficient square account for X^(4eta).
Dividing by M^2N^2 gives |T|^2/(MN)^2 << X^(4eta)(H^(-1)+sqrt(H/M)). H^(-1)=O(X^(-1/8)), sqrt(H/M)=O(X^(-3/16)). Taking square roots and absorbing dyadic logs and arbitrarily small eta into eps proves the stated estimate. This proof does not require cancellation between different q values, statistical independence, or any conjecture about primes.

Prime powers of exponent>=2 contribute O(sqrt X log^2 X) in Lambda weighting. Removing log p by partial summation (uniform truncated intervals as above) gives, for fixed ell!=0,
sum_{aX<p<=bX} e(ell q/p)=o(X/log X) uniformly over q in J_X.
Together with PNT for ell=0 and approximation of interval indicators from above and below by trigonometric polynomials (or the Weyl criterion with uniform fixed Fourier modes), for fixed subintervals [a,b] and K of [0,1], the normalized count of p with p/X in [a,b], {q/p} in K converges to (b-a)|K| uniformly in q. Normalize counts by X/log X. Endpoint changes are covered by arbitrarily short fixed intervals. Finite rectangle approximations therefore give uniform limiting counts for any Jordan-measurable region in (p/X,{q/p}); use upper/lower approximations with arbitrarily small area difference. This is an auxiliary joint distribution, not a native spatial slice.

## 3. Exact geometric region of eligible labels

Since 0<r<p and q=-r mod p, r/p=1-{q/p} for nonzero fractional part. At {q/p}=0 there is no legal r, also outside limiting interior. Put y=p/d and x=r/d=y(1-{q/p}). Eligibility is
ceil((d+2)/3)/d <= x <= floor(d/2)/d,
2-2x+2/d < y <= 2-x+2/d.
Thus y ranges within [1,5/3+O(1/d)], and the limiting interval in x has length L(y):
( y-1)/2 for 1<=y<=4/3; 1/6 for 4/3<=y<=3/2; 5/3-y for 3/2<=y<=5/3; 0 elsewhere.
Its corresponding interval length in fractional-part coordinate is L(y)/y. For any fixed delta>0, the finite-d region lies between fixed inner and outer delta-neighborhood approximations for all large d; boundaries are finitely many smooth curves of area zero, so the previous uniform rectangle limit and then delta->0 justify the moving-boundary count, including rounding. Integrating L(y)/y gives exactly c stated in section 1. The band [7/5,3/2] is fully interior for d sufficiently large, and its integral is c_int. No reduction of the original joint object to primes is made.

## 4. Strengthened residual-capacity consequence

Reuse MU/MT's actual capacity c_{r,p} for each chosen label: zero for unit anchor, t for verified Newton capacity when applicable, full progression length if unknown. Let B_d=sum c_{r,p} over ALL legal labels (or the full fixed interior band, with its corresponding c_int). For E_d the distinct budgets with no nonzero witness from these tests, every incidence over E_d is a survivor, so sum_{q in E_d} S_d(q)<=B_d. Uniform supply implies for any fixed 0<c'<c (respectively c'<c_int), for all sufficiently large d,
|E_d| <= B_d log d/(c' d).
This removes MU's dispersion variance term. In particular B_d=O(d^2/log d) now implies O(d) distinct unresolved budgets rather than O(d log d); B_d=O(d/log d) implies O(1); B_d=o(d/log d) implies no unresolved budgets eventually. The same argument applies if a certified uniform bound on actual bad incidences at each budget is less than the supply. These are CONDITIONAL consequences: no global bound on B_d or actual bad incidence has been proved. All unknown capacity is retained. The next core dependency is the arithmetic nonvanishing/total residual capacity, not availability of primes.

## 5. Exact finite extension

New C++ scan independently executes MU's normalized finite-field recurrence on every legal label for d=5103 and d=5104, retaining both interior-only and full-band supply counters and distinct good counts. Full eligible label ranges and arithmetic justify exhaustion as in MU. Every F!=0 label certifies all budgets q=-r mod p in J_d by frozen LY/MT. Counts printed by compiled g++ -O3 -std=c++17:
columns: d N labels zero_labels good_incidences no_good min_good min_supply interior_labels interior_zero_labels no_interior_supply min_interior_supply first_no_good
5103 13888325 202268 40 408134756 0 9 9 48450 10 11470 0 -1
5104 13893769 202541 40 408773638 0 9 9 48507 6 11375 0 -1
Thus both full bands are certified, totaling 27,782,094 new distinct (d,q) budgets. Inherit contiguous certification to d=5102 and root-band reduction from MU: the contiguous finite certificate extends to 5104. The interior band alone misses some finite budgets at both sizes, consistent with the nonexplicit asymptotic threshold. No independent factorial recalc for these two d values was executed; prior MU d=5101 factorial comparison is unchanged. No d>=5105 scan. All moduli and products in signed 64-bit, uint16 counters safe since each prime can count at most once per budget and fewer than 10000 primes. Initial local compile typo (missing mod denominator) fixed before the successful run; exact executed code follows.

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std; using I=int64_t;
I mod(I x,I p){x%=p;return x<0?x+p:x;}
I mul(I x,I y,I p){return mod(mod(x,p)*mod(y,p),p);}
int main(){for(int d:{5103,5104}){
 I lo=(4LL*d*d+4)/5,hi=4LL*d*d/3,n=hi-lo+1;int rlo=(d+4)/3,rhi=d/2,P=2*d-rlo+2;
 vector<bool> prime(P+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=P;i++)if(prime[i])for(int j=i*i;j<=P;j+=i)prime[j]=false;
 vector<uint16_t> good(n),supply(n),interior(n);I labels=0,bad=0,inc=0,ilabels=0,ibad=0;
 for(I p=d+1;p<=P;p++)if(prime[p]){
  int a=max<I>(rlo,(2*d+2-p)/2+1),b=min<I>(rhi,2*d+2-p);if(a>b)continue;
  bool inter=5*p>=7LL*d&&2*p<=3LL*d;
  vector<I> inv(p);inv[1]=1;for(I i=2;i<p;i++)inv[i]=p-(p/i)*inv[p%i]%p;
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
   if(h==0)assert(F);labels++;bad+=!F;ilabels+=inter;ibad+=inter&&!F;
   I start=lo+mod(-r-lo,p);for(I q=start;q<=hi;q+=p){++supply[q-lo];if(inter)++interior[q-lo];if(F){++good[q-lo];++inc;}}
  }
 }
 I no=0,ino=0,first=-1;int mg=65535,mi=65535,ms=65535;for(I i=0;i<n;i++){no+=good[i]==0;ino+=interior[i]==0;mg=min<int>(mg,good[i]);mi=min<int>(mi,interior[i]);ms=min<int>(ms,supply[i]);if(good[i]==0&&first==-1)first=lo+i;}
 cout<<d<<" "<<n<<" "<<labels<<" "<<bad<<" "<<inc<<" "<<no<<" "<<mg<<" "<<ms<<" "<<ilabels<<" "<<ibad<<" "<<ino<<" "<<mi<<" "<<first<<endl;
}}
```

## 6. Next

Independently review the uniform reciprocal-phase proof and then attack the actual bad label/cofactor capacity. In particular, derive a uniform bound on the aggregate MT residual capacity, or a pointwise bound for bad labels incident to the same q. Investigate the complementary rough fibers on the remaining O(d) conditional exceptional set. Extend finite d only as needed with exact factorial cross-checks. No universal nonzero theorem or polynomial-in-bit-length full algorithm claimed.
