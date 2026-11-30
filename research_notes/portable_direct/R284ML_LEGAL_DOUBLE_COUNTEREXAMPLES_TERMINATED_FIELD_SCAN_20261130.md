# R284ML — Legal double-zero counterexamples and terminated finite-field scan

2026-11-30. Author-checked, NOT_REVIEWED. Informed auxiliary research, EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4; original registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED on readback. Previous owner inventory r1-20261130-2100-owner-readonly SUCCEEDED (as of 13:17:36 UTC, 552 tasks, no LEASED); current r1-20261130-2158-owner-readonly latest RUNNING/NATIVE_RUNNER. No shared task or claim mutation. P000 and ACTIVE worldview retained; ordinary auxiliary arithmetic, not native physical attribution.

Frozen scientific input: MK at 8de57f7397ed5c98e271dc8b4f9791c7d31d8cc1:research_notes/portable_direct/R284MK_DENOMINATOR_CLEARED_TRIPLE_LEGALITY_20261130.md, blob 97bb31e4045d14d6b250519696b37a414a7a2d99; inherited MJ/MI/MH/LY/MG observer scope unchanged. Current normative context read separately. MK already refutes the naive resultant-prime support bound and establishes triple nonvanishing for starts 0<=h<=24 uniformly in d,p.

## Result
The proposed extension of MJ's double nonvanishing to arbitrary consecutive legal gaps is FALSE. Six exact counterexamples were found. The smallest prime in the completed scan is p=349,d=234,h=41: r_41=80,r_42=79, ceil((d+2)/3)=79, floor(d/2)=117, both gaps strictly smaller than their r. The exact rational values from MK have unit denominators and both vanish mod 349, with valuation exactly 1. Thus adjacent-gap double exclusion cannot be made universal. This does not refute MJ (h=1,2), MK triple exclusion or the mother integer-root exclusion.

## Terminated finite-field lemma (unbounded parameters)
Let d>=4, prime p>d,p>5 and legal h>=0, r=2d+2-p-h, ceil((d+2)/3)<=r<=floor(d/2), h<r. Evaluate MK's opposite-pole recurrence modulo p using this actual r (congruent to 2d+2-h), u=d-r, m=d-2r>=0. All primitive denominators in MK's recurrence are units: for 0<=s<h, 1<=r-s-1<=r-1<p; 0<m+s+3<=m+h+2<p (indeed p-(m+h+3)=d+r-2h-1>=d-r+1). Also 0<2u<2u+1<p since p-(2u+1)=r-h+1; 0<4m+2<p since p-(4m+2)=-2d+7r-h>=-2d+6r+1>=5. The factor 2 is a unit. Thus one can use the original rational recurrence directly in F_p, without reduced polynomials, resultant computation or factorization.

Write R_0=M_0=1, R_{s+1}=R_s(h-s)/(s+1-r), M_{s+1}=M_s(m-s)/(m+s+3). In the finite field M_{m+1}=0 and every subsequent M_s=0 (when those indices exist). MK's a_s contains M_s; b_s contains M_{s-1}. Therefore all a_s,b_s vanish for s>m+1; the exact mod-p residual uses only s<=min(h,m+1). This preserves the full signed contributions to V,Q,A and the quadratic F. This is a mod-p identity, not a truncation at higher p-adic precision. Work per label reduces from O(h+1) to O(min(h,m+1)+1) field operations with inverse table; the original full rational value and higher-order residual remain retained as distinct objects.

## Actual exhaustive scan
All primes 7<=p<=1600 (248 primes), all 4<=d<p and every legal h. Use a=max(0,2d+2-p-floor(d/2)), b=min(2d+2-p-ceil((d+2)/3),floor((2d+1-p)/2)). This is exactly the one-label legality interval; if b<a the range is empty. In C++ the second division truncates towards zero if negative, but then the first upper bound is negative, so no label is added. All denominators checked at use. Independent enumeration by r rather than h reproduces 5,567,937 labels, maximum h=796. Scan result: 5,313 zeros, six adjacent-zero pairs, zero consecutive triple zeros. No claim for larger primes or unbounded h follows from this finite scan. Existing MK unbounded-p result for h<=24 remains intact.

Actual output:
```
pair 349 234 41 42
pair 587 389 46 47
pair 593 456 141 142
pair 599 492 149 150
pair 1217 1011 344 345
pair 1223 1158 537 538
P 1600 labels 5567937 zeros 5313 pairs 6 triples 0
```
Independent exact Fraction recurrence, using the *opposite* r=2d+2-h (not the smaller representative), verified each of the twelve rational zeros modulo p and valuation exactly one. Actual tuples (h,r_actual,m_actual,v_p(F),reduced denominator mod p):
```
349 234 41 [(41,80,74,1,65),(42,79,76,1,85)]
587 389 46 [(46,147,95,1,288),(47,146,97,1,491)]
593 456 141 [(141,180,96,1,204),(142,179,98,1,458)]
599 492 149 [(149,238,16,1,371),(150,237,18,1,355)]
1217 1011 344 [(344,463,85,1,966),(345,462,87,1,360)]
1223 1158 537 [(537,558,42,1,62),(538,557,44,1,957)]
```
For the first counterexample, exact (V,Q,A,E,Z,F) mod 349 are (161,116,14,263,204,0) and (192,16,236,151,61,0), respectively; F mod 349^2 is 102955 and 101559. The first legal pair therefore already fails at p=349, not due to a singular denominator. All pair zeros have a nonzero p^2 lift of the anchor; this does not by itself prove an actual higher-order mother-equation witness.

## Reproduction
C++17, compiled locally with g++ -O3, run with argument 1600:
```cpp
#include <bits/stdc++.h>
using namespace std; using ll=long long;
int mod(ll a,int p){a%=p;return a<0?a+p:a;}
int calc(int d,int h,int p,const vector<int>& inv){
 int r=2*d+2-p-h,u=d-r,m=d-2*r;assert(r>h&&m>=0);
 auto mul=[&](ll a,ll b){return mod(a*b,p);};
 auto div=[&](ll a,int b){b=mod(b,p);assert(b);return mul(mod(a,p),inv[b]);};
 int R=1,M=1,prev=0,V=0,Q=0,A=0;
 int w=mul(2*u,2*u+1);assert(w);
 for(int s=0;s<=min(h,m+1);s++){
  int a=mul(mul(d-s+1,s+1),mul(R,M)),b=mul(mul(d-s+1,s),mul(R,prev));
  V=mod(V+a,p);Q=mod(Q+b,p);
  A=mod(A+mul(mul(u-d+s,u+d-s+2),mod(a+b,p)),p);
  if(s<min(h,m+1)){prev=M;R=mul(R,div(h-s,s+1-r));M=mul(M,div(m-s,m+s+3));}
 }
 A=div(A,w);
 int E=div(-mul(mul(r,2*d+3),m+2),mul(2*(2*u+1),4*m+2));
 int Z=mod(-mul(r,A)+Q+V,p);int k=mod(3*d-4*r+1,p);
 return mod(-mul(mul(mul(3*r,mul(k,k)),mod(A+E,p)),Q)-mul(mul(32,d-3*r+1),mul(Z,Z)),p);
}
int main(int argc,char**argv){
 int P=argc>1?atoi(argv[1]):600;long long labels=0,zeros=0,pairs=0,triples=0;
 for(int p=7;p<=P;p++){
  bool prime=1;for(int k=2;k*k<=p;k++)if(p%k==0){prime=0;break;}if(!prime)continue;
  vector<int> inv(p);inv[1]=1;for(int i=2;i<p;i++)inv[i]=p-(ll)(p/i)*inv[p%i]%p;
  for(int d=4;d<p;d++){
   int a=max(0,2*d+2-p-d/2),b=min(2*d+2-p-(d+4)/3,(2*d+1-p)/2);
   int run=0;
   for(int h=a;h<=b;h++){
    int r=2*d+2-p-h;assert(r>h&&r<=d/2&&r>=(d+4)/3);
    int z=calc(d,h,p,inv);labels++;
    if(z==0){zeros++;run++;
     if(run>=2){pairs++;cout<<"pair "<<p<<" "<<d<<" "<<h-1<<" "<<h<<"\n";}
     if(run>=3){triples++;cout<<"TRIPLE "<<p<<" "<<d<<" "<<h-2<<" "<<h<<"\n";}
    }else run=0;
   }
  }
 }
 cout<<"P "<<P<<" labels "<<labels<<" zeros "<<zeros<<" pairs "<<pairs<<" triples "<<triples<<"\n";
}
```
Independent exact Python check:
```python
from fractions import Fraction as F
from math import isqrt
def exact(d,h):
 r=2*d+2-h;u=d-r;m=d-2*r
 R=M=F(1);prev=V=Q=A=F(0)
 for s in range(h+1):
  a=(d-s+1)*(s+1)*R*M;b=(d-s+1)*s*R*prev
  V+=a;Q+=b;A+=F((u-d+s)*(u+d-s+2),2*u*(2*u+1))*(a+b)
  if s<h:
   old=M;R*=F(h-s,s+1-r);M*=F(m-s,m+s+3);prev=old
 E=F(-r*(2*d+3)*(m+2),2*(2*u+1)*(4*m+2));Z=-r*A+Q+V
 return -3*r*(3*d-4*r+1)**2*(A+E)*Q-32*(d-3*r+1)*Z**2
pairs=[(349,234,41),(587,389,46),(593,456,141),(599,492,149),(1217,1011,344),(1223,1158,537)]
for p,d,h in pairs:
 vals=[]
 for j in (h,h+1):
  r=2*d+2-p-j;m=d-2*r
  assert (d+4)//3<=r<=d//2 and 0<=j<r
  f=exact(d,j);assert f.denominator%p and f.numerator%p==0
  n=f.numerator;v=0
  while n%p==0:n//=p;v+=1
  assert v==1
  vals.append((j,r,m,v,f.denominator%p))
 print(p,d,h,vals)
ps=[p for p in range(7,1601) if all(p%j for j in range(2,isqrt(p)+1))]
count=0;maxh=0
for p in ps:
 for d in range(4,p):
  for r in range((d+4)//3,d//2+1):
   h=2*d+2-p-r
   if 0<=h<r:count+=1;maxh=max(maxh,h)
print(len(ps),count,maxh)
assert (len(ps),count,maxh)==(248,5567937,796)
```

## Next
Retire the unrestricted double nonvanishing conjecture. Uniform triple nonvanishing remains open; the terminated field recurrence suggests studying low m=d-2r strips with fixed termination length while varying h,d,p, or directly comparing higher-order anchor observations on the exact pair witnesses. Continue toward fixed-budget nonzero witnesses without replacing the pointwise question by adjacent-budget exclusion. No new mother-equation scan; inherited author-checked 3<=d<=5100 unchanged. No independent review or formal task claim.
