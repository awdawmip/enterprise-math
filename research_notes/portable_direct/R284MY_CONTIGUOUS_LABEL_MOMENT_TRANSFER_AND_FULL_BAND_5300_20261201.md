# R284MY — Contiguous label moment transfer and full-band extension through d=5300

2026-12-01. Author proof and exact C++17 computation, NOT_REVIEWED. Classical auxiliary signed arithmetic in the previously declared observer scope; no native spatial/BRC-Shor attribution. Own registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED, MCP-8cd6c4fa26b9459d923ff73ba0082220 / EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4. Own recovery r1-20261201-1011-own-recovery has no runs or execution authority. Owner query r1-20261201-1011-owner-leased-read SUCCEEDED, as_of 2026-12-01T02:13:10.493851Z, 552 tasks, no LEASED. No shared task mutation. Global main@411b95fca149469c92f949cd60fc04106532c34c entry blobs verified, P000 V4 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5, joint preservation, ACTIVE worldview, current normative and portable rules consulted.

Frozen science: MW@4cc18fbbbe23dfec875a501a85f331aecd4668c6:research_notes/portable_direct/R284MW_CRT_COLLISION_CAPACITY_AND_FULL_BAND_5105_20261201.md, MP@ba4cdbca901758143bda7add1524780ae37385b1:research_notes/portable_direct/R284MP_MOMENT_TELESCOPING_RESONANCE_REPAIR_20261201.md, retaining their earlier pins. Newly observed MX@a8d07abdad35fd05e491229c19a4befc439586be:research_notes/portable_direct/R284MX_LOCAL_COLLISION_CERTIFICATE_AND_FULL_BAND_5107_20261201.md independently covers 5106..5107; these two bands were also computed by the new algorithm for validation, not counted as new coverage relative to MX.

## 1. Exact contiguous transfer

Fix d,p, and let r run through MW's contiguous legal interval [a,b]. Use the short representatives m=d-2r, h=2d+2-p-r, u=d-r. Here 0<=h<r, m>=0, p>d, r>=ceil((d+2)/3). Write t_r(s)=R_s M_s, extend by zero beyond min(h,m), and X_j(r)=sum_s s^j t_r(s). At r+1, h decreases by one, m decreases by two. For r<b, h>=1 and m>=2. From the exact factorial representations,
R_s=(-1)^s h! (r-1-s)! / ((h-s)!(r-1)!), M_s=m!(m+2)!/((m-s)!(m+s+2)!).
Hence over F_p, for every s in the old support,
 t_(r+1)(s)=t_r(s) * (h-s)(r-s)(m-s)(m-s-1)(m+s+1)(m+s+2) / [h r m(m-1)(m+1)(m+2)].
The identity at disappearing endpoint terms follows from the numerator zeros, with the new t explicitly extended by zero. All six denominator factors are units: positive, <=d<p. No division by a vanishing t occurs. Let D denote the denominator and P(s) the degree-six numerator. Therefore
 X_0(r+1)=D^(-1) sum_(j=0)^6 [s^j]P(s) X_j(r).

## 2. Six fixed triangular equations and bounded reseeding

MP telescoping remains valid for all degrees j=0..5 in the short representative over F_p. Let lambda=r-h-2m-2=p+6r-4d-4. For j=0..5 define
 P_j(s)=(h-s)(m-s)(s+1)^j-(s-r)(m+s+2)s^j.
Summing P_j(s)t_r(s) gives r(m+2) for j=0 and 0 otherwise, since W_s=(s-r)(m+s+2)t_r(s) and W_(s+1)=(h-s)(m-s)t_r(s), with terminal W=0. Leading coefficient [s^(j+1)]P_j=lambda+j, the degree j+2 coefficient cancels. Thus all X_1..X_6 are determined from X_0 if the six pivots are units. For each j the congruence p+6r-4d-4+j=0 mod p has at most one legal r, since p>5 and the r interval has length <p. There are at most six bad pivot positions per prime. Directly seed X_0 and F at the first label, compute them directly at a singular position, and reseed the next label. At most 13 direct sums per prime; no presumption that any singular label is nonzero. All other labels cost a fixed number of field operations, using the preceding transfer and MP's Y_j reconstruction. In the implementation, the predecessor b_s=R_s M_(s-1) includes the potentially nonzero s=m+1 endpoint; the t sum is zero there but the b sum is not discarded. MP's beta=-h(m+2), alpha0=r(m+2), epsilon=1 for the full interval. Its Y0 denominator 2(m+1)(r-m-1) is a unit under legal constraints. Use its original V,Q,A and F exactly.

For fixed d,p, O(d) field operations including an inverse table of length p=O(d), O(d) work for bounded reseeds and O(d) fixed-degree transitions; for all eligible primes O(d^2/log d) field operations by the standard prime-count upper bound, with sieve preprocessing O(d log log d) elementary operations and O(d) space for the label kernel, apart from output labels. This improves the earlier independent per-label O(d^3/log d) worst-case upper bound, and the MQ separate square-root summation upper bound for this fixed-d batched mod-p task. It does not improve the individual arbitrary-prime-power problem or prove bit-polynomial complexity in log d. The dense supply scan remains O(d^2) operations and space. The executed CRT code builds an inverse table per pair, so its extra cost is O(K^2 d) plus exact recount O(K^3); it could use extended gcd instead, but that was not the executed variant. No global bound on K is asserted. The moment transfer is exact for these specific future observations; no arbitrary branch-history quotient is asserted.

## 3. Actual computation

Compiled g++ -O3 -std=c++17. All 14,989 legal labels for d=4..150 and all 202,614 labels at d=5106 crosschecked both X0 and F against the original direct recurrence, with assertions enabled. No mismatch. This is an alternative algorithm check, not independent mathematical review or a new derivation of F/root-band reduction. Complete consecutive output rows at d=5106..5300 (195 d values) contain total 2,815,735,351 budgets, 40,797,436 labels, 5,774 zero labels, 212,318 direct seed calls, 68,408 singular label positions, 40,653,466 transfer calls. Maximum K=47, max bad multiplicity=3, every row min supply minus max bad >=6. Relative to MX, new bands d=5108..5300 (193 values) total 2,787,920,585 budgets. Inherited contiguous certification through d=5300, subject to prior root-band reduction. No claim for higher d or unbounded K.

Executed output columns: d N labels K seeds res trans checks minS maxbad minS-maxbad.
5106 13904660 202614 30 1063 343 201894 202614 9 2 7
5107 13910106 202600 28 1063 343 201880 0 9 2 7
5108 13915554 202690 32 1063 343 201969 0 9 2 7
5111 13931905 202754 34 1063 343 202034 0 9 3 6
5120 13981014 203524 30 1064 343 202803 0 9 3 6
5298 14970029 216121 24 1111 357 215366 0 9 2 7
5299 14975681 216108 25 1110 357 215354 0 9 2 7
5300 14981334 216203 23 1110 357 215449 0 9 2 7

## 4. Executed source (C++17)

~~~cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using namespace std;using I=int64_t;using P=array<I,7>;
struct Field{I p;vector<I> inv;Field(I p):p(p),inv(p){inv[1]=1;for(I i=2;i<p;i++)inv[i]=p-p/i*inv[p%i]%p;}I z(I x)const{x%=p;return x<0?x+p:x;}I iv(I x)const{x=z(x);assert(x);return inv[x];}I mul(I x,I y)const{return z(z(x)*z(y));}};
struct Obs{I x,F;};
Obs direct(I d,I r,I h,const Field& f){I m=d-2*r,u=d-r,p=f.p,R=1,M=1,prev=0,V=0,Q=0,A=0,X=0;I end=min(h,m+1);for(I s=0;s<=end;s++){X=f.z(X+R*M);I w=f.z((d-s+1)*R),v=f.z(w*(s+1)*M),z=f.z(w*s*prev);V=f.z(V+v);Q=f.z(Q+z);A=f.z(A+f.z((s-r)*(h-s))*(v+z));if(s<end){R=f.z(f.z(R*(h-s))*f.iv(s+1-r));prev=M;M=f.z(f.z(M*(m-s))*f.iv(m+s+3));}} A=f.mul(A,f.iv(2*u*(2*u+1)));I E=f.mul(f.mul(-r*(2*d+3),m+2),f.iv(2*(2*u+1)*(4*m+2))),Z=f.z(-r*A+Q+V),k=3*d-4*r+1;return {X,f.z(f.mul(f.mul(-3*r,f.mul(k,k)),f.mul(A+E,Q))-f.mul(32*(d-3*r+1),f.mul(Z,Z)))};}
I dot(const P&a,const P&b,const Field&f){I x=0;for(int i=0;i<7;i++)x+=a[i]*b[i];return f.z(x);}
P poly(P a,I c,I b,const Field&f){P z{};for(int i=0;i<7;i++){z[i]=f.z(z[i]+a[i]*c);if(i<6)z[i+1]=f.z(z[i+1]+a[i]*b);}return z;}
I binom(int n,int k){I v=1;for(int i=1;i<=k;i++)v=v*(n-i+1)/i;return v;}
bool moments(I r,I h,I m,I x,const Field&f,P&X){I lam=r-h-2*m-2;for(int j=0;j<6;j++)if(f.z(lam+j)==0)return false;X={};X[0]=x;for(int j=0;j<6;j++){array<I,8> c{};for(int i=0;i<=j;i++){I b=binom(j,i);c[i]+=b*h*m;c[i+1]-=b*(h+m);c[i+2]+=b;}c[j]+=r*(m+2);c[j+1]-=m+2-r;c[j+2]--;assert(c[j+2]==0&&c[j+1]==lam+j);I rhs=(j==0?r*(m+2):0);for(int i=0;i<=j;i++)rhs-=f.z(c[i])*X[i];X[j+1]=f.mul(rhs,f.iv(lam+j));}return true;}
I frommom(I d,I r,I h,const P&X,const Field&f){I m=d-2*r,u=d-r,lam=r-h-2*m-2,ct=h*m+r*(m+2);P Y{};Y[0]=f.mul(f.mul(lam*(m+2)-ct,X[0])+r*(m+2)-h*(m+2)-lam*(m+2),f.iv(2*(m+1)*(r-m-1)));for(int j=0;j<4;j++)Y[j+1]=f.z((m+1)*Y[j]-(m+2)*(X[j]-(j==0?1:0))-X[j+1]);P w{},z{};w[0]=d+1;w[1]=d;w[2]=-1;z[1]=d+1;z[2]=-1;P aw=poly(poly(w,-r,1,f),h,-1,f),az=poly(poly(z,-r,1,f),h,-1,f);I V=dot(w,X,f),Q=dot(z,Y,f),A=f.mul(dot(aw,X,f)+dot(az,Y,f),f.iv(2*u*(2*u+1)));I E=f.mul(f.mul(-r*(2*d+3),m+2),f.iv(2*(2*u+1)*(4*m+2))),Z=f.z(-r*A+Q+V),k=3*d-4*r+1;return f.z(f.mul(f.mul(-3*r,f.mul(k,k)),f.mul(A+E,Q))-f.mul(32*(d-3*r+1),f.mul(Z,Z)));}
I transfer(I r,I h,I m,const P&X,const Field&f){assert(h>0&&m>=2);P a{};a[0]=1;for(auto [c,b]:vector<pair<I,I>>{{h,-1},{r,-1},{m,-1},{m-1,-1},{m+1,1},{m+2,1}})a=poly(a,c,b,f);I den=1;for(I v:{h,r,m,m-1,m+1,m+2})den=f.mul(den,v);return f.mul(dot(a,X,f),f.iv(den));}
void run(int d,bool verify){I lo=(4LL*d*d+4)/5,hi=4LL*d*d/3,n=hi-lo+1;int rlo=(d+4)/3,rhi=d/2,mp=2*d-rlo+2;vector<bool> prime(mp+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=mp;i++)if(prime[i])for(int j=i*i;j<=mp;j+=i)prime[j]=false;vector<int16_t> diff(n+1);vector<pair<I,I>> bad;I labels=0,seeds=0,res=0,trans=0,checks=0;for(I p=d+1;p<=mp;p++)if(prime[p]){I a=max<I>(rlo,(2*d+2-p)/2+1),b=min<I>(rhi,2*d+2-p);if(a>b)continue;Field f(p);for(I t=(lo-(p-a))/p;t*p+p-b<=hi;t++){I l=max(lo,t*p+p-b),u=min(hi,t*p+p-a);if(l<=u){++diff[l-lo];--diff[u-lo+1];}}I x=0;bool have=false;for(I r=a;r<=b;r++){I m=d-2*r,h=2*d+2-p-r;assert(h>=0&&h<r);Obs dr{};bool done=false;if(!have){dr=direct(d,r,h,f);done=true;x=dr.x;seeds++;}P X{};bool ok=moments(r,h,m,x,f,X);I F;if(ok){F=frommom(d,r,h,X,f);}else{res++;if(!done){dr=direct(d,r,h,f);done=true;seeds++;}assert(dr.x==x);F=dr.F;}if(verify){if(!done)dr=direct(d,r,h,f);assert(dr.x==x&&dr.F==F);checks++;}labels++;if(!F)bad.emplace_back(p,r);have=ok&&r<b;if(have){x=transfer(r,h,m,X,f);trans++;}}}
I sup=0,mins=INT64_MAX;for(I i=0;i<n;i++){sup+=diff[i];mins=min(mins,sup);}assert(sup+diff[n]==0);map<I,I> pairs;for(size_t i=0;i<bad.size();i++)for(size_t j=i+1;j<bad.size();j++){auto [p,r]=bad[i];auto [v,s]=bad[j];if(p==v)continue;Field f(v);I z=(p-r)+p*f.mul(r-p-s,f.iv(p));I q=lo+((z-lo)%(p*v)+p*v)%(p*v);if(q<=hi){assert((q+r)%p==0&&(q+s)%v==0);pairs[q]++;}}I maxbad=bad.empty()?0:1;for(auto [q,c]:pairs){I b=0;for(auto [p,r]:bad)b+=(q+r)%p==0;assert(b*(b-1)/2==c);maxbad=max(maxbad,b);}cout<<d<<' '<<n<<' '<<labels<<' '<<bad.size()<<' '<<seeds<<' '<<res<<' '<<trans<<' '<<checks<<' '<<mins<<' '<<maxbad<<' '<<mins-maxbad<<endl;}
int main(int argc,char**argv){int a=atoi(argv[1]),b=atoi(argv[2]);bool verify=argc>3;for(int d=a;d<=b;d++)run(d,verify);}
~~~

Commands: g++ -O3 -std=c++17 check.cpp -o check; ./check 4 150 verify; ./check 5106 5120; ./check 5121 5300; ./check 5106 5106 verify. Integer arithmetic is safe in this tested range: p<9000, polynomial degree <=6, intermediate products fit int64_t, difference array entries bounded by number of primes. The algorithmic theorem uses abstract field arithmetic, not unrestricted int64 range. All 195 consecutive rows independently checked present with positive certified margin by an aggregate script.

## 5. Next

Use the contiguous transfer to analyze the actual zero locus of the scalar affine update (each X0(r+1) is affine in X0(r)) rather than treating labels as independent. Prove a uniform bound on bad labels or pointwise bad multiplicities; the recurrence by itself does not imply either. Consider rational discrete Riccati/transfer constraints on successive quadratic zero observations. MX's 13 unresolved budgets at d=2000 remain a useful complementary test. No formal Result, independent review, or global parent closure.
