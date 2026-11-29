# R284LS — Adjacent rough-GCD counterexample and pair-mass obstruction

Author research, 2026-11-30, EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4. NOT_REVIEWED. Auxiliary arithmetic, not native spatial attribution. Own metadata recovery r1-20261130-0155-own-recovery-v1 returned original registration, no RUN and no shared execution authority. Owner inventory request r1-20261130-0155-owner-leased-v1 was RUNNING at last prepublication read; no shared task ownership mutation. Global canonical entries at 295f4070c161a4d4d0aca1752a45224a713f22a8; P000 V4 projection matched canonical blob, Source V5, ACTIVE worldview, portable and residual contracts read. Frozen input LR 5048dc362ed5b0de1b6f0b19f4c76a99affec273:research_notes/portable_direct/R284LR_CROSS_FIBER_ROOT_CAPACITY_AND_ROUGH_GCD_20261130.md; inherit its LJ/LQ/LD pins and definitions. No replay of inherited d<=5000 integer-root certification.

## 1. The adjacent rough-coprimality conjecture is false

For d=419, adjacent r=158,159, p=1723 > Y=840, the exact rough part of gcd(J_{419,158},J_{419,159}) equals 1723. The prime is certified by trial division or SymPy isprime. The computations below use a common L=lcm(1,...,Y), rather than the fiber-specific L_r=lcm(1,...,2d-r+2) in LR. Each derivative in LR is scaled by L_r^2, each W by L_r^4, the endpoint by L_r^5, Z by L_r^4, and J by L_r^8 (endpoint term multiplied by Q L). Replacing L_r with L scales J by (L/L_r)^8: in detail W L and ep both have degree 5, Q L has degree 3, and Z^2 degree 8. Since L/L_r is Y-smooth, the rough gcd is unchanged exactly, including valuations. All integer divisions asserted exact.

Independent direct modular product differentiation, not the integer carrier representation, gives the following normalized (V,Q,A,E,W,Z,S):
d=419 r=158 p=1723: (1339,1652,605,1154,36,443,0)
d=419 r=159 p=1723: (34,893,531,792,1323,925,0).
Across all legal r for this d,p the exact actual-zero set is {158,159,164}. Thus even the actual root t=1 can occur three times in the same nonedge domain. At n=100p=172300, q=n-158=172142 and q'=n-159=172141 are adjacent and both in Q_d; they both pass this specific shared-prime condition. They are not asserted to survive other labels or to be integer roots. This refutes the unrestricted adjacent conjecture of LR, not the mother exclusion objective. The complete extension through d=450 identified one adjacent witness; with LR's d=4..160 exact count, the first witness in the combined checked range is d=419.

## 2. Aggregate pair obstruction, retaining the diagonal labels

Let I=[ceil((d+2)/3), floor(d/2)] intersect Z, Q_d as in LR, Y=2d+2. Assume all carriers nonzero for the d in question. For h>=1 with h<|I| define I_h={r in I:r-h in I}, G_{r,h}=rad_{>Y}(gcd(|J_r|,|J_{r-h}|)), and K_h=sum_{r in I_h} log G_{r,h}. A surviving pair q,q+h with q and q+h in Q_d requires, for each r in I_h and each p>Y dividing q+r, p|G_{r,h}, by the exact identity q+r=q+h+(r-h). Hence
   T_h(q):=sum_{r in I_h} sum_{p>Y,p|q+r} log p <= K_h.
The full LD mass T(q) is |I| log d+O(d) uniformly. The h discarded r values contribute at most h log(max_{r in I}(q+r))=h(2 log d+O(1)). Therefore a sufficient deterministic pair exclusion criterion is
   K_h < inf_{q,q+h in Q_d} T_h(q),
and, for fixed h and sufficiently large d, K_h=o(d log d) suffices. This replaces the false pointwise gcd=1 conjecture by a weaker aggregate target. It does not exclude isolated survivors.

More precisely keep G_{r,h} as labeled prime sets and define B_h(q)=sum_{r in I_h} sum_{p|G_{r,h},p|q+r} log p. Then B_h(q)=T_h(q) is exactly the joint shared-diagonal necessary condition, retaining n=q+r. For any L consecutive q, sum B_h(q) <= K_h (L/(Y+1)+1) (number of hits of each congruence). If T_h(q)>=tau>0 on this window, #surviving pairs <= K_h (L/(Y+1)+1)/tau. Thus even nontrivial individual gcds can be harmless. This only compresses the specified common-diagonal observer, not all individual-budget constraints.

## 3. Executed exact extension

C++17 GMP integer computation over every legal pair at gaps 1,2,3 in d=138..280 and 281..450, overlap 138..160 to check LR witnesses. All carriers nonzero and every division exact. Counts (pairs, nontrivial rough gcd):
138..280: h=1 (4803,0); h=2 (4660,5); h=3 (4517,2).
281..450: h=1 (10143,1); h=2 (9973,0); h=3 (9803,1).
138..160 overlap: h=1 (543,0); h=2 (520,2); h=3 (497,1).
Combining LR 4..160 counts with non-overlapping extension yields d=4..450: h=1 16354 pairs /1 hit; h=2 15914 /5 hits; h=3 15480 /3 hits. (Counts use 1951+4803-543+10143; 1801+4660-520+9973; 1657+4517-497+9803.)
New beyond d=160 witnesses (d,r,s,rough gcd): (200,98,100,1723), (227,96,98,5101), (238,86,88,613), (279,120,123,1031), (355,162,165,811), (419,158,159,1723).
Independent modular verification for all six new witnesses:
200 98 100 1723 (514,166,1475,553,305,862,0) (1676,910,340,237,577,1323,0)
227 96 98 5101 (2874,312,2497,3769,1165,3221,0) (1406,42,4831,3737,3467,2403,0)
238 86 88 613 (359,180,604,360,351,87,0) (242,455,157,66,223,367,0)
279 120 123 1031 (16,199,56,505,561,712,0) (251,21,965,841,775,142,0)
355 162 165 811 (653,477,653,142,795,774,0) (716,773,424,529,142,464,0)
419 158 159 1723 (1339,1652,605,1154,36,443,0) (34,893,531,792,1323,925,0).
Actual adjacent aggregate K_1 is 0 in the checked d=4..450 except d=419, where it is log(1723). This is finite evidence only.

## 4. Executed code

Compile g++ -O3 -std=c++17 r284ls.cpp -lgmpxx -lgmp -o r284ls; execute ./r284ls 138 280 and ./r284ls 281 450.

~~~cpp
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <cassert>
using namespace std;using Z=mpz_class;
Z exact(const Z& x,const Z& y){assert(mpz_divisible_p(x.get_mpz_t(),y.get_mpz_t()));Z q;mpz_divexact(q.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t());return q;}
Z gcdz(const Z&a,const Z&b){Z g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;}
Z choose(int n,int k){Z a;mpz_bin_uiui(a.get_mpz_t(),n,k);return a;}
Z rough(Z a,const Z&P){while(a>1){Z g=gcdz(a,P);if(g==1)break;a=exact(a,g);}return a;}
vector<pair<int,Z>> carriers(int d){int Y=2*d+2;Z L=1;for(int i=1;i<=Y;i++)mpz_lcm_ui(L.get_mpz_t(),L.get_mpz_t(),i);Z L2=L*L,L3=L2*L;vector<Z> div(Y+1);for(int i=1;i<=Y;i++)div[i]=exact(L2,Z(i));
 auto arr=[&](int n,int h){vector<Z> v(d+1),a(d+1);Z H=0;for(int k=0;k<=d;k++){if(k<=n){v[k]=choose(2*n+2,n-k);a[k]=h*v[k]*H;if(k<n)H+=div[n-k]-div[n+k+3];}else{int i=k-n;a[k]=h*(i%2?1:-1)*exact(L2,Z(i)*choose(2*n+i+2,i));}}return make_pair(v,a);};
 vector<pair<int,Z>> out;for(int r=(d+4)/3;r<=d/2;r++){int u=d-r,m=d-2*r,j=3*r-d;auto [R,Rd]=arr(u,1);auto [M,Md]=arr(m,2);Z V=0,Q=0,W=0;Z wscale=exact(L2,Z(2*u)*(2*u+1));for(int k=0;k<=d;k++){int t=d-k;Z a=Z(k+1)*(t+1)*(Rd[k]*M[t]+R[k]*Md[t]);Z b=0;if(t)b=Z(k+1)*t*(Rd[k]*M[t-1]+R[k]*Md[t-1]);V+=a;Q+=b;W+=Z(u-k)*(u+k+2)*wscale*(a+b);}Z ep=Rd[d]*M[0]*(-r)*(2*d+3)*(m+2)*exact(L3,Z(2)*(2*u+1)*(4*m+2));Z z=-r*W+(V+Q)*L2;Z J=-Z(3)*r*(5*m+2*j+1)*(5*m+2*j+1)*(W*L+ep)*Q*L+Z(32)*(j-1)*z*z;assert(J!=0);out.emplace_back(r,J);}return out;}
int main(int argc,char**argv){int lo=atoi(argv[1]),hi=atoi(argv[2]);long counts[4]={},hits[4]={};for(int d=lo;d<=hi;d++){auto rows=carriers(d);Z P=1;for(int p=2;p<=2*d+2;p++){bool prime=true;for(int i=2;i*i<=p;i++)if(p%i==0){prime=false;break;}if(prime)P*=p;}for(int h=1;h<=3;h++)for(int i=0;i+h<(int)rows.size();i++){counts[h]++;Z g=rough(gcdz(rows[i].second,rows[i+h].second),P);if(g>1){hits[h]++;cout<<"witness "<<d<<" "<<rows[i].first<<" "<<rows[i+h].first<<" "<<g<<endl;}}if(d%20==0||d==hi){cout<<"through "<<d;for(int h=1;h<=3;h++)cout<<" h="<<h<<":"<<counts[h]<<","<<hits[h];cout<<endl;}}}
~~~

~~~python
from math import comb
from sympy import isprime
def obs(d,r,p):
    u=d-r;m=d-2*r;j=3*r-d
    def raw(n,h):
        v=[1];a=[0]
        for i in range(d):
            z=pow(n+i+3,-1,p);x=(n-i)*z%p;dx=h*(2*i+3)*z*z%p
            v.append(v[-1]*x%p);a.append((a[-1]*x+v[-2]*dx)%p)
        return v,a
    v,vd=raw(u,1);w,wd=raw(m,2);V=Q=A=0;J=pow(2*u*(2*u+1),-1,p)
    for k in range(d+1):
        l=d-k;a=(k+1)*(l+1)*(vd[k]*w[l]+v[k]*wd[l]);b=(k+1)*l*(vd[k]*w[l-1]+v[k]*wd[l-1]) if l else 0
        V+=a;Q+=b;A+=(u-k)*(u+k+2)*J*(a+b)
    E=vd[d]*(-r)*(2*d+3)*(m+2)*pow(2*(2*u+1)*(4*m+2),-1,p)
    norm=comb(2*u+2,u)*comb(2*m+2,m)%p
    V,Q,A,E=(x*norm%p for x in (V,Q,A,E));W=(A+E)%p;Z=(V+Q-r*A)%p
    S=(-3*r*(5*m+2*j+1)**2*W*Q+32*(j-1)*Z*Z)%p
    return V,Q,A,E,W,Z,S
for d,r,s,p in [(200,98,100,1723),(227,96,98,5101),(238,86,88,613),(279,120,123,1031),(355,162,165,811),(419,158,159,1723)]:
    assert isprime(p) and p>2*d+2
    a,b=obs(d,r,p),obs(d,s,p);assert a[-1]==b[-1]==0
    print(d,r,s,p,a,b)
d=419;p=1723
print('all zero fibers', [r for r in range((d+4)//3,d//2+1) if obs(d,r,p)[-1]==0]);print('diagonal n,q,qprime',p*100,p*100-158,p*100-159)
~~~

## 5. Next

Do not seek a proof of the now-refuted adjacent rough-coprimality conjecture. Target aggregate K_h (or a stronger local labeled intersection), seeking o(d log d) for fixed h via actual carrier structure, not height-only. The mother singleton exclusion remains open. Inherited d<=5000 certification unchanged. No new task, Result, Review, or ownership mutation.
