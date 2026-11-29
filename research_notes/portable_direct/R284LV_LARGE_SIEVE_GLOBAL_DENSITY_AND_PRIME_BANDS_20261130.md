# R284LV — Large-sieve global density and fixed prime-band observers

2026-11-30. Author proof and exact author computation; NOT_REVIEWED. Auxiliary integer arithmetic, not native spatial attribution. Own TASK_RESEARCH activity RA-B82240E8488EF5A1DA5186C4, EM-DIRECT-0C386E; own session recovery r1-20261130-0500-recover confirmed original registration and no run, no execution authority. Owner inventory r1-20261130-0500-owner-leased-v1 SUCCEEDED, as_of 2026-11-29T21:01:57.932873Z, source 236b8483764c73bddcbe85f474d394fc31906bd1, INV-0e20357149cb771489c5880025c007af, total 550, LEASED filter empty; Source drift at completion recorded, no fresh write authority. No shared task/CLAIM/Result/Review mutations. Global entry blobs verified together at 5f67bf972ab91a0119e4ece8e02abadc1cf297a4; P000 V4 startup canonical blob match, V5 foundation projection, ACTIVE worldview, portable and residual rules consulted.

Frozen predecessors read at exact commits: LU 48c7eac711716e9b80eba2990ffe77907d7bd16b:research_notes/portable_direct/R284LU_LOGARITHMIC_PRIME_SUPPLY_AND_COFACTOR_COVER_20261130.md; LQ db23f65d86c80696a86289ae77b12cb566d69949:research_notes/portable_direct/R284LQ_CRT_PAIR_DENSITY_AND_HEIGHT_ONLY_LIMIT_20261129.md. Inherit LD/LG/LP/LT/LJ scientific pins and definitions as recorded therein; do not repin or re-run the mother d<=5000 certificate.

## 1. A stronger global density theorem by preserving the forbidden residues

I_d=[ceil((d+2)/3),floor(d/2)] intersect Z, M=|I_d|=d/6+O(1), Q_d=[ceil(4d²/5),floor(4d²/3)] intersect Z, Y=2d+2. J_r is the LD/LQ integer carrier. Inherit LG/LD: for sufficiently large d, J_r!=0 and log|J_r|<=C d for a fixed C. Let H be the budgets in any consecutive interval of L integers within Q_d surviving all rough-prime necessary observations. For every p>Y, define g_p=#{r in I_d:p does not divide J_r}. The g_p forbidden residues -r mod p are distinct since M<p; H occupies at most p-g_p residues. Unlike LQ's pair incidence bound, retain the complementary good labels even when a prime has other bad labels. This is not the clean-only observer of LT/LU.

For any finite set P of these primes <=Pmax, define D=sum_{p in P} g_p/(p-g_p). For D>0:
    |H| <= 4 max(L,Pmax²)/D.                                  (1)
This also bounds survivors of just the selected prime set.

Proof: put s=|H|, F(x)=sum_{q in H} exp(2 pi i q x), and n_b=#{q in H:q=b mod p}. Parseval and Cauchy give sum_{a=1}^{p-1}|F(a/p)|²=p sum_b n_b²-s² >= s² g_p/(p-g_p). The reduced frequencies a/p (1<=a<p) are mutually separated on the unit circle by delta>=1/Pmax². Here is a self-contained elementary large-sieve estimate, so no additional analytic theorem beyond the ordinary PNT is needed. Let T=max(L,Pmax²) integer and c an integer midpoint of the interval; w(n)=2 max(0,1-|n-c|/T), which is >=1 on the interval. By duality of finite matrices it suffices to bound sum_n w(n)|sum_j b_j exp(2 pi i n x_j)|² by 4T sum_j |b_j|². The kernel of this quadratic form is 2 exp(2 pi i c theta) F_T(theta), where F_T(theta)=|sum_{k=0}^{T-1} exp(2 pi i k theta)|²/T. Its diagonal magnitude is 2T. For nonzero distance t=||theta||<=1/2, F_T<=1/(4T t²), using |sin(pi t)|>=2t. On each semicircle the kth other point has distance >=k delta. Thus the off-diagonal sum of absolute kernel entries in each row is <=2*2/(4T delta²)*sum_{k>=1}1/k² <=2/(T delta²), using sum 1/k²<=2. Total row sum <=2T+2/(T delta²)<=4T. The quadratic form bound follows by 2|b_i b_j|<=|b_i|²+|b_j|². Duality proves sum_j |F(x_j)|²<=4T s. Combining and dividing by s when nonzero gives (1).

Choose a constant K>max(3,2C), and all primes Kd<p<=2Kd for sufficiently large d; take Pmax=ceil(2Kd). For each r, sum of log p over bad labels in this band <=log|J_r|<=Cd. Consequently
    sum_p g_p log p >= M (theta(2Kd)-theta(Kd)-Cd).
By PNT theta(2Kd)-theta(Kd)=(K+o(1))d, so
    D >= sum_p g_p/(2Kd)
      >= M ((K-C+o(1))d)/(2Kd log(2Kd))
      = ((K-C)/(12K)+o(1)) d/log d.
Insert into (1):
    |H|=O_C((L+d²)log d/d),
and in particular the full quadratic window has O_C(d log d) survivors, density O_C(log d/d). This improves LQ's O(d²/log² d) global count, by a factor of order d/log³ d, without any statistical independence or assumption on actual bad-prime sparsity. Combining with LP for consecutive subwindows yields O_C(min((L+d)/log d, d log d)) on the declared budget band. The earlier surrogate obstruction of LQ remains: arbitrary Theta(d/log d) prescribed survivors are possible under height/nonzero/sign alone, so no pointwise exclusion follows. The new global result narrows the gap in the generic model to two logarithmic powers. The asymptotic band constant K depends on the inherited height constant C; the numerical experiments below use specified bands, not an estimate of C.

## 2. Exact fixed-band computation

The finite residue observer marks each q=-r mod p when the original normalized second-order observation S is nonzero mod p. Its unit normalization is justified by the same LD/LQ carrier identity (all denominator and binomial factors units for p>Y). The prime ranges are (2d+2,4d], (4d,8d], (8d,16d]; the sieve is complete within these ranges. Five discrete d, not an extension of the inherited mother certificate. 595205 budget positions, 299650 fiber-prime labels, 75 actual bad labels. All 75 bad labels and 1800 endpoint-prime/fiber observations crosschecked independently using the exact common-L integer carrier (300 distinct exact nonzero carriers). D in stdout is approximate display only; all decisions exact.

~~~text
d=60 band=0 L=1921 primes=22 bad=0 good=220 min=0 survivors=509 D=1.33656
d=60 band=1 L=1921 primes=40 bad=0 good=400 min=0 survivors=549 D=1.18674
d=60 band=2 L=1921 primes=70 bad=0 good=700 min=0 survivors=578 D=1.02896
d=60 union_min=0 union_survivors=21
d=120 band=0 L=7681 primes=39 bad=0 good=780 min=0 survivors=862 D=2.35902
d=120 band=1 L=7681 primes=70 bad=0 good=1400 min=0 survivors=950 D=2.08987
d=120 band=2 L=7681 primes=131 bad=4 good=2616 min=0 survivors=744 D=1.93426
d=120 union_min=0 union_survivors=21
d=240 band=0 L=30721 primes=70 bad=4 good=2796 min=0 survivors=429 D=4.30767
d=240 band=1 L=30721 primes=131 bad=7 good=5233 min=0 survivors=510 D=3.92961
d=240 band=2 L=30721 primes=239 bad=3 good=9557 min=0 survivors=559 D=3.5162
d=240 union_min=2 union_survivors=0
d=480 band=0 L=122881 primes=131 bad=8 good=10472 min=0 survivors=41 D=8.11942
d=480 band=1 L=122881 primes=239 bad=7 good=19113 min=0 survivors=69 D=7.14167
d=480 band=2 L=122881 primes=441 bad=6 good=35274 min=0 survivors=78 D=6.49462
d=480 union_min=8 union_survivors=0
d=900 band=0 L=432001 primes=224 bad=13 good=33587 min=2 survivors=0 D=13.7673
d=900 band=1 L=432001 primes=416 bad=15 good=62385 min=2 survivors=0 D=12.453
d=900 band=2 L=432001 primes=767 bad=8 good=115042 min=1 survivors=0 D=11.3198
d=900 union_min=17 union_survivors=0
all_bad_labels_checked= 75 endpoint_prime_fiber_checks= 1800 distinct_exact_carriers= 300
~~~

At d=900 each of the three disjoint prime bands alone excludes every budget in the full band. At d=240,480 the union excludes all; at 60,120 21 each survive the restricted observer, not actual integer roots. This complements LU's large-threshold supply: modest primes alone can be highly effective at a finite d, while the unconditional large sieve theorem is an upper bound on survivors rather than a guarantee of pointwise coverage.

## 3. Reproduction

Compile with g++ -O3 -std=c++17 bad.cpp -o bad; execute ./bad > bad_output.txt; then python check.py. The C++ emits the complete exact bad-label list and aggregate stdout above. All modular values are reduced with 64-bit signed intermediates for the five fixed d.

~~~cpp
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;using I=long long;
int mod(I x,int p){x%=p;return x<0?x+p:x;}
int obs(int d,int r,int p,const vector<int>&iv){
 int u=d-r,m=d-2*r,j=3*r-d;
 auto arr=[&](int n,int h){vector<int> v(d+1),a(d+1);v[0]=1;for(int i=0;i<d;i++){
  int z=iv[n+i+3],x=mod(I(n-i)*z,p),dx=mod(I(h)*(2*i+3)*z%p*z,p);
  v[i+1]=mod(I(v[i])*x,p);a[i+1]=mod(I(a[i])*x+I(v[i])*dx,p);
 }return make_pair(v,a);};
 auto [v,vd]=arr(u,1);auto [w,wd]=arr(m,2);int V=0,Q=0,A=0;
 for(int k=0;k<=d;k++){int l=d-k;
  int a=mod(I(k+1)*(l+1)%p*(I(vd[k])*w[l]+I(v[k])*wd[l]),p);
  int b=l?mod(I(k+1)*l%p*(I(vd[k])*w[l-1]+I(v[k])*wd[l-1]),p):0;
  V=mod(V+a,p);Q=mod(Q+b,p);A=mod(A+I(u-k)*(u+k+2)%p*(a+b),p);
 }
 A=mod(I(A)*iv[2*u]%p*iv[2*u+1],p);
 int E=mod(I(vd[d])*(-r)%p*(2*d+3)%p*(m+2)%p*iv[2]%p*iv[2*u+1]%p*iv[4*m+2],p);
 int Z=mod(V+Q-I(r)*A,p),alpha=mod(-I(3)*r*(5*m+2*j+1)%p*(5*m+2*j+1),p),beta=mod(32LL*(j-1),p);
 return mod(I(alpha)*(A+E)%p*Q+I(beta)*Z%p*Z,p);
}
void scan(int d){int lo=(d+4)/3,hi=d/2,M=hi-lo+1,A=(4*d*d+4)/5,B=4*d*d/3,L=B-A+1,Y=2*d+2;
 vector<bool> prime(16*d+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=16*d;i++)if(prime[i])for(int j=i*i;j<=16*d;j+=i)prime[j]=false;
 vector<int> hits[3];for(auto &h:hits)h.resize(L);
 I pc[3]={},bad[3]={},good[3]={};long double denom[3]={};
 for(int p=Y+1;p<=16*d;p++)if(prime[p]){int b=p<=4*d?0:p<=8*d?1:2;pc[b]++;
  vector<int> iv(Y+1);iv[1]=1;for(int k=2;k<=Y;k++)iv[k]=mod(-I(p/k)*iv[p%k],p);
  int g=0;for(int r=lo;r<=hi;r++){if(obs(d,r,p,iv)==0){cout<<"BAD "<<d<<" "<<r<<" "<<p<<"\n";bad[b]++;continue;}g++;int q=A+mod(-I(A)-r,p);for(;q<=B;q+=p)hits[b][q-A]++;}
  good[b]+=g;denom[b]+=static_cast<long double>(g)/(p-g);
 }
 int allmin=3*M,allsurv=0;for(int b=0;b<3;b++){int mn=*min_element(hits[b].begin(),hits[b].end()),surv=count(hits[b].begin(),hits[b].end(),0);cout<<"d="<<d<<" band="<<b<<" L="<<L<<" primes="<<pc[b]<<" bad="<<bad[b]<<" good="<<good[b]<<" min="<<mn<<" survivors="<<surv<<" D="<<(double)denom[b]<<"\n";assert(pc[b]*M==bad[b]+good[b]);}
 for(int i=0;i<L;i++){int s=hits[0][i]+hits[1][i]+hits[2][i];allmin=min(allmin,s);allsurv+=s==0;}cout<<"d="<<d<<" union_min="<<allmin<<" union_survivors="<<allsurv<<endl;
}
int main(){for(int d:{60,120,240,480,900})scan(d);}
~~~

~~~python
from math import comb,lcm
from functools import lru_cache
from pathlib import Path
@lru_cache(None)
def carrier(d,r):
    u,m,j=d-r,d-2*r,3*r-d
    L=lcm(*range(1,2*d+3));L2=L*L;L3=L2*L
    def exact(a,b):
        v,rem=divmod(a,b);assert rem==0;return v
    def arr(n,h):
        v=[];der=[];H=0
        for k in range(d+1):
            if k<=n:
                b=comb(2*n+2,n-k);v.append(b);der.append(h*b*H)
                if k<n:H+=exact(L2,n-k)-exact(L2,n+k+3)
            else:
                i=k-n;v.append(0);der.append(h*(-1 if i%2==0 else 1)*exact(L2,i*comb(2*n+i+2,i)))
        return v,der
    R,Rd=arr(u,1);M,Md=arr(m,2);V=Q=W=0;scale=exact(L2,2*u*(2*u+1))
    for k in range(d+1):
        t=d-k;a=(k+1)*(t+1)*(Rd[k]*M[t]+R[k]*Md[t]);b=(k+1)*t*(Rd[k]*M[t-1]+R[k]*Md[t-1]) if t else 0
        V+=a;Q+=b;W+=(u-k)*(u+k+2)*scale*(a+b)
    ep=Rd[d]*M[0]*(-r)*(2*d+3)*(m+2)*exact(L3,2*(2*u+1)*(4*m+2))
    Z=(V+Q)*L2-r*W
    J=-3*r*(5*m+2*j+1)**2*(W*L+ep)*Q*L+32*(j-1)*Z*Z
    assert J!=0
    return J
labels=[tuple(map(int,x.split()[1:])) for x in Path(__file__).with_name('bad_output.txt').read_text().splitlines() if x.startswith('BAD ')]
assert len(labels)==len(set(labels))==75
for d,r,p in labels:assert carrier(d,r)%p==0,(d,r,p)
from math import isqrt
count=0
badset=set(labels)
for d in [60,120,240,480,900]:
    ps=[p for p in range(2*d+3,16*d+1) if all(p%k for k in range(2,isqrt(p)+1))]
    for a,b in [(2*d+2,4*d),(4*d,8*d),(8*d,16*d)]:
        block=[p for p in ps if a<p<=b]
        for p in [block[0],block[-1]]:
            for r in range((d+4)//3,d//2+1):
                assert (carrier(d,r)%p==0)==((d,r,p) in badset),(d,r,p)
                count+=1
print('all_bad_labels_checked=',len(labels),'endpoint_prime_fiber_checks=',count,'distinct_exact_carriers=',carrier.cache_info().currsize)
~~~

## 4. Next

Pointwise exclusion remains open. The generic height-only countermodel still prevents a singleton theorem from (1). For actual J_r, study the remaining low-cofactor dirty intersections of LU together with the forbidden-residue pattern in fixed prime bands. Test whether a short block of dyadic bands has a uniform pointwise nonzero observation, not merely small survivor density. In particular study structured correlations of actual residues through LJ finite-state transfer, retaining the exact r,p,q relation. No claim of uniform band coverage follows from the five discrete scans.
