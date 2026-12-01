# R284MW — CRT collision capacity and sparse bad-label full-band certificate through d=5105

2026-12-01. Author proof and exact C++ computation, NOT_REVIEWED. Auxiliary classical signed arithmetic; no native X6 or BRC-Shor attribution. P000 and joint budget/label provenance retained. Own recovered session MCP-8cd6c4fa26b9459d923ff73ba0082220 / EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4: original registration SUCCEEDED, recovery r1-20261201-0904-own-recovery showed no own runs and no execution authority. Current owner query r1-20261201-0904-owner-leased-read RUNNING at last read; no shared task mutation or formal Result. Global main@0920f6c38f9e87d5aef133aa91b8363b09f84b7c entry blobs verified, global P000 projection canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5 and companions, ACTIVE worldview and portable rules consulted.

Frozen dependency MV@2c56eac8b604d22983d3ad059c7e56ec910192b5:research_notes/portable_direct/R284MV_POINTWISE_PRIME_SUPPLY_AND_FULL_BAND_5104_20261201.md and its unchanged MU/LY/MT/LD pins. Same I_d, J_d, eligible p,r and F recurrence. Prior contiguous root-band certification through 5104 inherited at its original scope.

## 1. CRT collision capacity theorem

Let d>=3, J=[ceil(4d^2/5),floor(4d^2/3)] integers. Each legal label (p,r) has p>d and 0<r<p. Define its budget fibre by q=-r mod p. For each prime at most one label is incident to a given q. Let K be the number of labels with F=0 mod p (or any conservative set containing all labels not certified nonzero for the entire fibre). Let S_min=s be any verified integer lower bound on eligible prime supply for every budget. Let E be the set with no witness from the remaining labels.

Two distinct budgets in J share at most one label: if two distinct primes p,p' divide their difference, pp'>d^2>diam(J), contradiction. Equivalently two labels of distinct primes meet in at most one budget, found by CRT. Distinct same-prime labels have disjoint fibres. This is a statement about the original joint incidence, not a prime-only representation of the mother object.

For every q in E choose exactly s incident bad labels (if s>=1). Write M=|E| and c_i for the multiplicity of bad label i among these choices. Then sum c_i=Ms and sum binom(c_i,2)<=binom(M,2). By Cauchy-Schwarz, (Ms)^2/K<=Ms+M(M-1). For K>0 and s^2>K this gives
    |E| <= floor(K(s-1)/(s^2-K)).
If K<s, E is empty by supply. If K=0 and s>=1, E is empty. Also for s>=2,
    |E| binom(s,2) <= sum_{p<p'} K_p K_p',
where K_p counts bad labels at p. Stronger: replace RHS by the exact number of intersecting distinct-prime bad-label pairs in J. Each pair counted at most once. These bounds need no assumptions of independence or higher order anchor valuation. Unknown labels remain bad.

By MV's uniform prime supply, s can be floor(c' d/log d) for all sufficiently large d for any fixed 0<c'<c from MV. Consequently K=O(d/log d) would give O(1) unresolved budgets even with no high-order cofactor screening; more generally K=o((d/log d)^2) gives |E| <= (1+o(1))K/s when s grows. The bound on K is OPEN. This differs from MV's bound using total high-order residual capacity B_d (which may count O(d) budgets per label). No claim that all budgets are eventually covered.

## 2. Exact sparse certificate

For a fixed d, legal r at prime p range over the contiguous integers
a=max(ceil((d+2)/3),floor((2d+2-p)/2)+1), b=min(floor(d/2),2d+2-p).
The supply contribution is the union of integer intervals [tp+p-b,tp+p-a] intersect J. Accumulate only range endpoints (+1,-1), then a prefix scan gives exact S(q) on every budget. It is unnecessary to increment per label per budget. There are O(d^2/log d) such clipped intervals by the elementary upper bound on the number of primes and |J|/p=O(d). With a dense difference array, the supply stage takes O(d^2) integer operations and O(d^2) memory; alternatively sorting endpoint events costs O(d^2) comparison operations under the same bound, with O(d^2/log d) event storage. The previous per-incidence approach can cost Theta(d^3/log d). These are supply-stage complexities, not total label computation or a bit-polynomial algorithm.

For the bad fibres compute each CRT intersection q in J of distinct-prime pairs. At each such q the count of intersecting pairs is exactly binom(b(q),2), with b(q) the number of bad labels incident to q. Outside the list b(q)<=1. If the list is empty but K>0, use upper bound 1 (exact if at least one fibre meets J). Thus maximum bad incidence can be bounded using only O(K^2) CRT computations, and independent direct bad-label recount at each collision verifies all multiplicities. If min S > max b, every q has a unit-anchor witness; min S-max b is a rigorous lower bound on number of such witnesses. This certificate uses original label provenance and retains collisions, not discarding zero labels.

## 3. Executed finite result

Exact C++17 compiled g++ -O3. For every legal label, verify BOTH normalized recurrence carriers against independent factorial formulas at every s through min(h,m+1):
R_s=(-1)^s h! (r-1-s)! / ((h-s)! (r-1)!),
M_s=m!(m+2)! / ((m-s)!(m+s+2)!) for 0<=s<=m; zero for s>m. M_{-1}=0 only for the convolution's predecessor initialization. All factorial arguments <p on this domain. Then use the inherited exact F formula. The factorial comparison checks the carriers, not an independent derivation of F or the root-band reduction. All mod arithmetic integer, p<10000, signed 64-bit safe; int16 difference endpoints safe because at a given coordinate each prime can contribute at most one start and one end, and fewer than 10000 primes. Check interval supply sum and end balance, CRT congruences and exact pair counts. Output columns d, N, labels, K, clipped intervals, total supply incidences, min supply, distinct-prime bad pairs, distinct collision budgets, max bad incidence, certified lower bound on good incidence.

```
5103 13888325 202268 40 791116 408214753 9 778 221 2 7
5104 13893769 202541 40 791425 408855781 9 776 238 2 7
5105 13899214 202341 31 789016 408536126 9 463 133 2 7
```

All three rows completed before process timeout during d=5106; no result for d=5106 is claimed. Thus independently cross-check the recurrence carriers in MV's two finite bands (404809 labels) and certify 13,899,214 additional budgets at d=5105 (202341 labels). Each of these three bands has minimum supply 9 and maximum bad incidence 2, so at least 7 nonzero labels at every budget. For d=5105 the interval endpoint stage uses 789016 intervals rather than 408536126 separate eligible incidences; this is a count comparison, not a measured runtime speedup. Inherit MV's root-band reduction and prior certificates; contiguous integer-root exclusion to 5105. Not independent mathematical review.

## 4. Reproduction (actual executed source; d=5106 was attempted but timed out)

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using namespace std; using I=int64_t;
I mod(I x,I p){x%=p;return x<0?x+p:x;}
I mul(I x,I y,I p){return mod(mod(x,p)*mod(y,p),p);}
I powm(I a,I n,I p){I v=1;for(;n;n>>=1,a=mul(a,a,p))if(n&1)v=mul(v,a,p);return v;}
int main(){for(int d:{5103,5104,5105,5106}){
 I lo=(4LL*d*d+4)/5,hi=4LL*d*d/3,n=hi-lo+1;int rlo=(d+4)/3,rhi=d/2,P=2*d-rlo+2;
 vector<bool> prime(P+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=P;i++)if(prime[i])for(int j=i*i;j<=P;j+=i)prime[j]=false;
 vector<int16_t> diff(n+1);vector<pair<I,I>> bad;I labels=0,blocks=0,inc=0;
 for(I p=d+1;p<=P;p++)if(prime[p]){
  int a=max<I>(rlo,(2*d+2-p)/2+1),b=min<I>(rhi,2*d+2-p);if(a>b)continue;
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
    I w=mul(d-s+1,R,p),v=mul(w,mul(s+1,M,p),p),z=mul(w,mul(s,prev,p),p);
    V=mod(V+v,p);Q=mod(Q+z,p);A=mod(A+mul(mul(s-r,h-s,p),v+z,p),p);
    if(s<end){R=mul(R,mul(h-s,iv(s+1-r),p),p);prev=M;M=mul(M,mul(m-s,iv(m+s+3),p),p);}
   }
   A=mul(A,di,p);I E=mul(mul(-r*(2*d+3),m+2,p),iv(2*(2*u+1)*(4*m+2)),p),Z=mod(-r*A+Q+V,p),K=3*d-4*r+1;
   I F=mod(mul(mul(-3*r,mul(K,K,p),p),mul(A+E,Q,p),p)-mul(32*(d-3*r+1),mul(Z,Z,p),p),p);
   if(h==0)assert(F);labels++;if(!F)bad.emplace_back(p,r);
  }
 }
 I supply=0,mins=INT64_MAX,sum=0;for(I i=0;i<n;i++){supply+=diff[i];mins=min(mins,supply);sum+=supply;}assert(sum==inc&&supply+diff[n]==0);
 map<I,I> pairs;I distinctp=0;
 for(size_t i=0;i<bad.size();i++)for(size_t j=i+1;j<bad.size();j++){
  auto [p,r]=bad[i];auto [v,s]=bad[j];if(p==v)continue;++distinctp;assert(p*v>hi-lo);
  I x=mod(-r,p),y=mod(-s,v);I z=x+p*mul(y-x,powm(p,v-2,v),v);I q=lo+mod(z-lo,p*v);if(q<=hi){assert(mod(q+r,p)==0&&mod(q+s,v)==0);pairs[q]++;}
 }
 I maxbad=bad.empty()?0:1,maxpairs=0;for(auto [q,c]:pairs){I b=0;for(auto [p,r]:bad)b+=mod(q+r,p)==0;assert(b*(b-1)/2==c);maxbad=max(maxbad,b);maxpairs=max(maxpairs,c);}
 assert(mins>maxbad);
 cout<<d<<' '<<n<<' '<<labels<<' '<<bad.size()<<' '<<blocks<<' '<<inc<<' '<<mins<<' '<<distinctp<<' '<<pairs.size()<<' '<<maxbad<<' '<<mins-maxbad<<endl;
}}
```

## 5. Next

Attack K_d, the actual bad label count, or the stronger pointwise CRT collision multiplicity, using MR/MS algebraic filtering and the MM double-strip constraints. A bound K_d=O(d/log d) would reduce to bounded exceptional budgets without high-order evaluation. To prove eventual empty E, control max bad incidence below MV supply or close the bounded exceptions by complementary observers. Finish d=5106 only if useful; no requirement to rerun completed d=5103..5105. No universal theorem claimed.
