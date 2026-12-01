# R284MX — Local collision certificate and full-band extension through d=5107

2026-12-01. Author proof and exact C++17 computation, NOT_REVIEWED. Classical auxiliary signed arithmetic; no new native X6/BRC attribution. Frozen predecessor MW@4cc18fbbbe23dfec875a501a85f331aecd4668c6:research_notes/portable_direct/R284MW_CRT_COLLISION_CAPACITY_AND_FULL_BAND_5105_20261201.md, retaining its MV/MU/LY/MT/LD pins and root-band reduction. Global entry blobs matched immutable main@3387733deaa743048d0d3b8f4ea29469ca712ffe; P000 V4 projection blob matched canonical V4, Source V5, joint-observer, ACTIVE worldview, portable rules read. Own recovered session MCP-8cd6c4fa26b9459d923ff73ba0082220, EM-DIRECT-0C386E, TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4, no own run/claim. Original r1-20261201-0904-owner-leased-read SUCCEEDED (552 tasks, none LEASED as of 01:06:28 UTC); new r1-20261201-1003-owner-leased-read QUEUED / SOURCE_LOCK_BUSY at last check. Unshared continuation; no formal task mutation.

## Exact local certificate

Use MW's J_d, eligible labels (p,r), p>d, incidence q=-r mod p, and conservative bad labels B (F=0 mod p or unknown). Let S(q) count eligible labels and b(q) count bad incident labels, so 0<=b<=S. Let L={q:S(q)<=1}. Let C be the set of in-band CRT intersections of distinct-prime bad-label pairs. Since pp'>diam(J_d), each pair contributes at most one q; same-prime distinct residues never intersect. The two sets are disjoint since q in C implies S>=2. Off L union C, S>=2 and b<=1. Thus the exact unresolved set for the chosen unit-anchor witnesses is
 E={q in L:S(q)=b(q)} disjoint-union {q in C:S(q)=b(q)}.
In particular, with min S>=2 only the sparse CRT list needs local verification, even when min S<=max b. A failed uniform margin is not itself a failure of coverage. Supply on C can be read directly using the eligible r range at each prime, avoiding a dense bad-incidence array. A sweep of MW's clipped interval endpoints can instead query S at C and record L as constant-supply segments, retaining all needed coordinates. Cost of the implemented dense supply scan is O(d^2) plus label evaluation and O(K^2) CRT pairs; direct recount adds O(|C|(P_count+K)+|L|K). An endpoint sweep can aggregate low-supply segments; no claimed subquadratic total cost. Exact E here is unresolved by the chosen witness set, not actual zeros of the mother polynomial.

## Higher-order capacity corollary

For any integer s>=2 giving a lower bound on S, if per-label certified surviving fibre capacity is c_i (e.g. MT's actual eligible cofactor candidates, with unresolved labels conservatively unbounded), every unresolved budget needs s surviving incidences. For M unresolved budgets, select exactly s incidences each; label multiplicities x_i satisfy x_i<=min(M,c_i), and sum binom(x_i,2)<=binom(M,2). Consequently Ms<=sum_i min(M,c_i). Also for any integer a>=1, the integer identity (x-a)(x-a-1)>=0 implies x(x-1)>=2a x-a(a+1) for all nonnegative integers x. Summing and using pair uniqueness gives 2aMs-a(a+1)K<=M(M-1). Stronger for c_i<a: subtract (a-c_i)(a+1-c_i) from the right side of the resulting bound on 2aMs (equivalently add this quantity to the lower bound on sum x_i(x_i-1)); this follows by minimizing (x-a)(x-a-1) on 0<=x<=c_i. These are necessary deterministic constraints, can refine MW's continuous Cauchy bound when integer/capacity effects matter, and do not establish the open K_d estimate.

## Actual exact run

Compiled g++ -O3 -std=c++17. Original MW F and label bounds, all recurrence carriers checked at every position against factorial expressions; exact signed int64 modular arithmetic. Columns: d, N, labels, K, clipped intervals, eligible incidences, min S, |C|, max b upper bound, |L|, low failures, collision failures, minimum S-b on C (-1 if empty).
```
1500 1200001 20237 8 78520 11956361 1 8 2 387 0 0 5
2000 2133334 34476 19 137004 27317518 0 55 2 62 13 0 6
2500 3333334 53424 16 210589 52677123 3 40 2 0 0 0 9
3000 4800001 74419 19 291890 88391610 3 49 2 0 0 0 13
5106 13904660 202614 30 789317 409178338 9 151 2 0 0 0 18
5107 13910106 202600 28 791256 409201022 9 110 2 0 0 0 19
```
d=1500: MW uniform certificate min S-max b=-1 is inconclusive, but local certificate proves full coverage (387 low-supply budgets and 8 collisions, all covered). d=2000: exactly 13 budgets unresolved by this witness set; not root counterexamples. New complete bands d=5106,5107, total 27,814,766 budgets, 405,214 checked labels; each has at least 7 good labels via MW, and on collisions at least 18,19 respectively. Timeout before d=5108 output; no claim for later d. Inherit earlier band certification to 5107 at its original scope. No independent derivation of F, root reduction, or independent mathematical review.

## Executed source

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using namespace std;using I=int64_t;
I mod(I x,I p){x%=p;return x<0?x+p:x;}
I powm(I a,I n,I p){I v=1;for(;n;n>>=1,a=a*a%p)if(n&1)v=v*a%p;return v;}
int main(int argc,char**argv){for(int k=1;k<argc;k++){
 int d=stoi(argv[k]);I lo=(4LL*d*d+4)/5,hi=4LL*d*d/3,n=hi-lo+1;int rlo=(d+4)/3,rhi=d/2,P=2*d-rlo+2;
 vector<bool> prime(P+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=P;i++)if(prime[i])for(int j=i*i;j<=P;j+=i)prime[j]=false;
 vector<pair<I,I>> bad;vector<int16_t> diff(n+1);vector<pair<I,pair<int,int>>> ranges;I labels=0,blocks=0,inc=0;
 for(I p=d+1;p<=P;p++)if(prime[p]){
  int a=max<I>(rlo,(2*d+2-p)/2+1),b=min<I>(rhi,2*d+2-p);if(a>b)continue;ranges.push_back({p,{a,b}});
  for(I t=(lo-(p-a))/p;t*p+p-b<=hi;t++){
   I l=max(lo,t*p+p-b),u=min(hi,t*p+p-a);if(l<=u){++diff[l-lo];--diff[u-lo+1];++blocks;inc+=u-l+1;}
  }
  vector<I> inv(p),fac(p),ifac(p);inv[1]=1;fac[0]=ifac[0]=1;for(I i=2;i<p;i++)inv[i]=p-(p/i)*inv[p%i]%p;for(I i=1;i<p;i++){fac[i]=fac[i-1]*i%p;ifac[i]=ifac[i-1]*inv[i]%p;}
  auto iv=[&](I x){I v=mod(x,p);assert(v);return inv[v];};
  for(I r=a;r<=b;r++){
   I u=d-r,m=d-2*r,h=2*d-r+2-p;assert(h>=0&&h<r&&p>2*u+2);I end=min(h,m+1);
   I R=1,M=1,prev=0,V=0,Q=0,A=0,di=iv(2*u*(2*u+1));
   for(I s=0;s<=end;s++){
    I Rf=fac[h]*ifac[h-s]%p*fac[r-1-s]%p*ifac[r-1]%p;if(s&1)Rf=mod(-Rf,p);
    auto mf=[&](I j)->I{if(j<0||j>m)return 0;assert(m+j+2<p);return fac[m]*ifac[m-j]%p*fac[m+2]%p*ifac[m+j+2]%p;};
    assert(R==Rf&&M==mf(s)&&prev==mf(s-1));
    I w=(d-s+1)*R%p,v=w*((s+1)*M%p)%p,z=w*(s*prev%p)%p;
    V=(V+v)%p;Q=(Q+z)%p;A=mod(A+(s-r)*(h-s)%p*(v+z),p);
    if(s<end){R=R*(h-s)%p*inv[p+s+1-r]%p;prev=M;M=M*(m-s)%p*inv[m+s+3]%p;}
   }
   A=A*di%p;I E=mod(-r*(2*d+3)%p*(m+2),p)*iv(2*(2*u+1)*(4*m+2))%p,Z=mod(-r*A+Q+V,p),K=3*d-4*r+1;
   I F=mod((-3*r%p)*(K*K%p)%p*((A+E)*Q%p)-32*(d-3*r+1)%p*(Z*Z%p),p);
   if(h==0)assert(F);labels++;if(!F)bad.emplace_back(p,r);
  }
 }
 I supply=0,mins=INT64_MAX,sum=0,low=0,lowfail=0;
 auto badat=[&](I q){I b=0;for(auto [p,r]:bad)b+=mod(q+r,p)==0;return b;};
 auto supplyat=[&](I q){I s=0;for(auto [p,ab]:ranges){I r=mod(-q,p);s+=ab.first<=r&&r<=ab.second;}return s;};
 for(I i=0;i<n;i++){supply+=diff[i];mins=min(mins,supply);sum+=supply;if(supply<=1){++low;if(supply<=badat(lo+i))++lowfail;}}assert(sum==inc&&supply+diff[n]==0);
 map<I,I> pairs;I distinctp=0;
 for(size_t i=0;i<bad.size();i++)for(size_t j=i+1;j<bad.size();j++){
  auto [p,r]=bad[i];auto [v,s]=bad[j];if(p==v)continue;++distinctp;assert(p*v>hi-lo);
  I x=mod(-r,p),y=mod(-s,v);I z=x+p*mod((y-x)*powm(p,v-2,v),v);I q=lo+mod(z-lo,p*v);if(q<=hi){assert(mod(q+r,p)==0&&mod(q+s,v)==0);pairs[q]++;}
 }
 I maxbad=bad.empty()?0:1,collfail=0,mincoll=INT64_MAX;for(auto [q,c]:pairs){I b=badat(q),s=supplyat(q);assert(b*(b-1)/2==c&&s>=b);maxbad=max(maxbad,b);mincoll=min(mincoll,s-b);if(s==b)++collfail;}
 cout<<d<<' '<<n<<' '<<labels<<' '<<bad.size()<<' '<<blocks<<' '<<inc<<' '<<mins<<' '<<pairs.size()<<' '<<maxbad<<' '<<low<<' '<<lowfail<<' '<<collfail<<' '<<(mincoll==INT64_MAX?-1:mincoll)<<endl;
}}
```

## Next

Avoid linear extension as the only route. Derive actual uniform K_d or pointwise b_d(q) bounds, and test high-order capacity only on remaining local candidates. Continue finite scan from 5108 if useful; d=2000's 13 local unresolved budgets are a discriminating test for complementary labels. No claim of new BRC theorem or formal acceptance.
