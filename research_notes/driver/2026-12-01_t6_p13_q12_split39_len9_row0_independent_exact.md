# T6 p13 Q12 split (3,9), length9 row0: independent exact affine exhaustion

2026-12-01; EM-DVR-DEBB5E, informed nonblind context, new author-side computation (not decisive independent Review). Original scope and contributor EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F retained. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Original twelve missing rows identified in 06dd219a5cb1b58273f6d45d74af0e71c222631a:research_notes/driver/2026-12-01_t6_p13_q12_split39_missing_scope_census.md. Current canonical T6 continuation original dvr-20261201-1405-t6-cont-v1 SUCCEEDED, as-of 06:33:47 UTC HANDOFF_READY/NEEDS_DISPATCH, no live claim; original direct research Activity main blob dbc9611daade521ff7fa75c565632cb9f877ad8b latest disclosed frontier Q18(10,8), not this row. No CLAIM, owner, session or task state mutation. Independent mathematical scope here is not a protected task execution.

## Exact statement and proof
Under the prior p13 squared-valuation exclusion and observer bridge, H_j=sum(e/(e+1))^j equal for j=1..6 and separate exponent mass <=2331 imply the following necessary system. Positive vertical roster is one atom q=3, r in 1..12; negative vertical roster is nine q=1 atoms with nondecreasing r in 1..12. Vertical e=13(13q+r)-1; horizontal e=13r-1. For horizontal signed multiplicities u in Z^12, sum_r u_r*r^(-j) ≡ sum_neg(13q+r)^(-j)-sum_pos(13q+r)^(-j) mod 13^j, j=1..6. No H0 equality or maximal-prime restriction. Need V_A+sum w_r max(0,u_r)<=2331 and V_B+sum w_r max(0,-u_r)<=2331. This entails sum(w_r u_r)^2 <= (2331-V_A)^2+(2331-V_B)^2. Roster has no common vertical atom because q differs, so no reliance on prior positive Q<=11 cancellation exclusion.

Reconstruct the complete congruence kernel in integer u-coordinates from Z^12. At each j and digit k=1..j, current basis rows already annihilate h_j mod 13^(k-1); choose a row with nonzero next digit, subtract multiples of it from other rows and multiply pivot by 13, obtaining exactly the next kernel. Update each atom's particular solution by the corresponding pivot multiple. HNF after each stage only changes integral basis. All 21 pivots found, index 13^21=247064529073450392704413. Weight by w=13r-1 and perform exact LLL on the row lattice. Check determinant, congruences, every particular solution, and denominators. Because 13^6 Z^12 is contained in the unweighted kernel, each affine target has coordinates z/B with B=13^6, z in one residue vector modulo B. Exact GS expresses the squared weighted norm as sum_i L_i (S_i z_i+sum_{j>i} M_ij z_j)^2 / Q (integer L,S,M,Q). Every GS diagonal D_i > 2*2331^2 (minimum approximately 18515039.35). In recursive descending coordinates, given later coordinates, the remaining radius allows distance strictly less than one lattice step. Thus only the nearest representative and its neighbor toward the other side of zero can pass; exact integer cost comparison covers both, including equal-distance ties. At each leaf reconstruct u, check all six modular equalities and true two-sided weighted L1 mass. Enumeration of nondecreasing negative labels covers the row exactly. Exact arithmetic: Python arbitrary integers/Fraction, SymPy HNF/LLL; GMP integers in enumeration. No floating point pruning. The approximate GS display is informational only.

## Actual run
Local g++ -O3 -std=c++17 scan.cpp -lgmpxx -lgmp -o scan; ./scan. 1.62 s, maxrss 1920 KiB (scan only). Both source and output SHA256 from local sha256sum:
prep.py a753d39126c4b7da258863242c9ec050fe1e04f8f5cbfe908eb6d9ccd63e1a28
scan.cpp 52d92b06044b6987a2d2c7421186a355bca6722bb823e9bc0b738c8e11d9a77a
params.txt 16a72f03708a89c86b60f63c8645b0462f2cd7daa2f54490833a441620cb0ccc
result.txt 513cd9d6227c08d4420ed4fa774a969719a0cbc9a9f2b492bec204413909ba5b

Rows R: first negative r, raw, over-budget, recursion nodes, relaxed leaves, valid leaves. W: positive a=13q+r, nine negative r, 12 u coordinates, true masses A/B, norm squared.
```
W 45 1 1 1 3 8 9 9 9 11 0 -32 -15 4 -6 3 9 -8 3 4 -2 0 2693 5050 3010425
W 48 1 2 2 2 3 4 7 10 10 45 7 10 3 -17 2 -5 1 -5 3 1 -2 2657 4473 2513036
R 1 906984 179148 1452607 2 0
R 2 525096 166308 714538 0 0
R 3 291720 140400 300780 0 0
R 4 154440 104604 99044 0 0
R 5 77220 66372 21498 0 0
R 6 36036 34968 2099 0 0
R 7 15444 15432 25 0 0
R 8 5940 5940 0 0 0
R 9 1980 1980 0 0 0
R 10 540 540 0 0 0
R 11 108 108 0 0 0
R 12 12 12 0 0 0
TOTAL 2015520 715812 2590591 2 0
```
All 1,299,708 budget-eligible vertical pairs executed, both relaxed leaves violate the true cap. Counts match previous independent combinatorial census. Hence length9 row0 excluded for the stated necessary model, with no reliance on earlier search completeness or a lower-Q exclusion. This closes one of the 12 missing detailed classes; split39 79/90, Q12 6/7, mother T6=2332 OPEN. No formal acceptance. The exact code below is the local executed source.

## prep.py
```python
from sympy import Matrix, eye, diag
from sympy.matrices.normalforms import hermite_normal_form
from fractions import Fraction as F
from math import lcm
P=13; B=P**6; N=12; CAP=2331
W=list(range(12,156,13)); atoms=[a for a in range(1,169) if a%13]
H=[[pow(r,-j,P**j) for r in range(1,13)] for j in range(1,7)]
T={a:[pow(a,-j,P**j) for j in range(1,7)] for a in atoms}
K=eye(N); X={a:[0]*N for a in atoms}; idx=1
for j in range(1,7):
 h=Matrix(H[j-1])
 for k in range(1,j+1):
  m=P**(k-1); kh=list(K*h); assert all(int(t)%m==0 for t in kh)
  c=[int(t)//m%P for t in kh]; piv=next((i for i,t in enumerate(c) if t),None)
  assert piv is not None
  v=list(map(int,K.row(piv))); inv=pow(c[piv],-1,P)
  for a,x in X.items():
   d=T[a][j-1]-sum(s*t for s,t in zip(x,H[j-1])); assert d%m==0
   fac=(d//m*inv)%P; X[a]=[(s+fac*t)%B for s,t in zip(x,v)]
  for i in range(N):
   if i!=piv: K[i,:]=K.row(i)-(c[i]*inv%P)*K.row(piv)
  K[piv,:]=P*K.row(piv); idx*=P
  K=hermite_normal_form(K.T).T
assert idx==P**21 and abs(K.det())==idx
assert all(int((K*Matrix(h))[i])%P**j==0 for j,h in enumerate(H,1) for i in range(N))
assert all(sum(s*t for s,t in zip(X[a],h))%P**j==T[a][j-1] for a in atoms for j,h in enumerate(H,1))
R=K*diag(*W); R=R.lll(delta=F(3,4)); assert abs(R.det())==idx*__import__('math').prod(W)
U=R*diag(*[F(1,w) for w in W]); assert all(t.q==1 for t in U)
assert all(int((U*Matrix(h))[i])%P**j==0 for j,h in enumerate(H,1) for i in range(N))
RI=R.inv(); C={}
for a,x in X.items():
 c=Matrix([[s*w for s,w in zip(x,W)]])*RI*B; assert all(t.q==1 for t in c); C[a]=[int(t)%B for t in c]
 # verify each affine class using u = C U / B
 v=Matrix([C[a]])*U; assert all(int(t)%B==0 for t in v)
 assert all(sum(int(s)//B*t for s,t in zip(v,h))%P**j==T[a][j-1] for j,h in enumerate(H,1))
# GS rows exact, weighted coordinates
G=[]; D=[]; mu=[[F(0) for _ in range(N)] for _ in range(N)]
for i in range(N):
 r=list(map(F,R.row(i))); v=r[:]
 for j in range(i):
  mu[i][j]=sum(s*t for s,t in zip(r,G[j]))/D[j]; v=[s-mu[i][j]*t for s,t in zip(v,G[j])]
 G.append(v); D.append(sum(t*t for t in v))
# per-level term d_i * (Z_i+sum mu Z_j)^2/B^2 = num_i * Y_i^2 / den_i
S=[lcm(*(mu[j][i].denominator for j in range(i+1,N))) for i in range(N)]
Fct=[D[i]/(B*S[i])**2 for i in range(N)]; Q=lcm(*(f.denominator for f in Fct)); L=[int(f*Q) for f in Fct]; M=[[int(mu[j][i]*S[i]) for j in range(N)] for i in range(N)]
with open('params.txt','w') as f:
 print(B,Q,file=f)
 for i in range(N):print(L[i],S[i],*M[i],file=f)
 for a in atoms:print(a,*C[a],file=f)
 for i in range(N):print(*map(int,U.row(i)),file=f)
print('index',idx,'det',R.det(),'minGS',float(min(D)),'Qdigits',len(str(Q)), 'B',B)
print('max mu',max(abs(mu[j][i]) for j in range(N) for i in range(j)))
```

## scan.cpp
```cpp
#include <gmpxx.h>
#include <array>
#include <vector>
#include <iostream>
#include <fstream>
#include <cassert>
#include <algorithm>
using namespace std; using Z=mpz_class; using I=long; constexpr int N=12,CAP=2331;
I B; Z Q,L[N],S[N],M[N][N],step[N]; I C[169][N]{},U[N][N],z[N],c[N];
int pos,neg[9],shard; I cp,cn; long long raw[13]{},over[13]{},nodes[13]{},leaves[13]{},valid[13]{};
Z mod(Z a,const Z& b){Z r;mpz_mod(r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return r;}
I modI(I a,I b){a%=b;return a<0?a+b:a;}
I powI(I a,int n,I m){I b=1;while(n--){b=(b*a)%m;}return b;}
I inv(I a,I m){I t=0,nt=1,r=m,nr=a;while(nr){I q=r/nr;I x=t-q*nt;t=nt;nt=x;x=r-q*nr;r=nr;nr=x;}assert(r==1);return modI(t,m);}
void emit(){++leaves[shard];I u[N]{},pa=cp,pb=cn,norm=0;for(int i=0;i<N;i++){I t=0;for(int j=0;j<N;j++)t+=z[j]*U[j][i];assert(t%B==0);u[i]=t/B;I w=13*(i+1)-1;pa+=w*max(0L,u[i]);pb+=w*max(0L,-u[i]);norm+=w*w*u[i]*u[i];}assert(norm<=(CAP-cp)*(CAP-cp)+(CAP-cn)*(CAP-cn));for(int k=1,m=13;k<=6;k++,m*=13){I t=powI(inv(pos,m),k,m);for(int r:neg)t-=powI(inv(13+r,m),k,m);for(int i=0;i<N;i++)t+=u[i]*powI(inv(i+1,m),k,m);assert(modI(t,m)==0);}if(max(pa,pb)<=CAP)++valid[shard];cout<<"W "<<pos<<' ';for(int r:neg)cout<<r<<' ';for(I x:u)cout<<x<<' ';cout<<pa<<' '<<pb<<' '<<norm<<'\n';}
void rec(int i,const Z& rem){if(i<0){emit();return;}++nodes[shard];Z off=0;for(int j=i+1;j<N;j++)off+=M[i][j]*z[j];Z v=S[i]*c[i]+off;Z y=mod(v,step[i]);if(2*y>step[i])y-=step[i];auto visit=[&](const Z& yy){Z cost=L[i]*yy*yy;if(cost>rem)return;Z zi=(yy-off)/S[i];assert(zi*S[i]==yy-off && zi.fits_slong_p());z[i]=zi.get_si();assert(modI(z[i]-c[i],B)==0);rec(i-1,rem-cost);};visit(y);Z y2=y;if(y>=0)y2-=step[i];else y2+=step[i];visit(y2);}
void roster(int i,int lo,int sum){if(i==9){shard=neg[0];cn=169*9+13*sum-9;I nsum[N]{};for(int r:neg)for(int k=0;k<N;k++)nsum[k]+=C[13+r][k];for(pos=40;pos<=51;pos++){++raw[shard];if(cn>CAP){++over[shard];continue;}cp=13*pos-1;for(int k=0;k<N;k++)c[k]=modI(nsum[k]-C[pos][k],B);I r2=(CAP-cp)*(CAP-cp)+(CAP-cn)*(CAP-cn);rec(N-1,Q*r2);}return;}for(int r=lo;r<=12;r++){neg[i]=r;roster(i+1,r,sum+r);}}
int main(){ifstream f("params.txt");f>>B>>Q;for(int i=0;i<N;i++){f>>L[i]>>S[i];step[i]=B*S[i];for(int j=0;j<N;j++)f>>M[i][j];assert(L[i]*step[i]*step[i]>Q*(2L*CAP*CAP));}for(int a=1;a<=168;a++)if(a%13){int b;f>>b;assert(b==a);for(I& x:C[a])f>>x;}for(auto& row:U)for(I& x:row)f>>x;assert(f);roster(0,1,0);long long a=0,b=0,n=0,l=0,v=0;for(int i=1;i<=12;i++){cout<<"R "<<i<<' '<<raw[i]<<' '<<over[i]<<' '<<nodes[i]<<' '<<leaves[i]<<' '<<valid[i]<<'\n';a+=raw[i];b+=over[i];n+=nodes[i];l+=leaves[i];v+=valid[i];}cout<<"TOTAL "<<a<<' '<<b<<' '<<n<<' '<<l<<' '<<v<<'\n';assert(a==2015520 && a-b==1299708);}
```
