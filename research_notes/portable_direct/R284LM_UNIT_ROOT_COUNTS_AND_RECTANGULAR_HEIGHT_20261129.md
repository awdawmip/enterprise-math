# R284LM — Unit-root counts, rectangular height rigidity, and growing-gap rank defects

2026-11-29. Author proof and exact author computations, NOT_REVIEWED. Auxiliary number-theoretic observer, not native spatial attribution. Existing own registration EM-DIRECT-0C386E / TASK_RESEARCH / MCP-8cd6c4fa26b9459d923ff73ba0082220 / RA-B82240E848EF5A1DA5186C4, recovered through r1-20261129-2001-recovery-read-v1 (original registration SUCCEEDED, no runs, metadata only, no protected execution authority). Initial em_status returned BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false; the subsequent read-only inventory request r1-20261129-2001-owner-leased-v1 was accepted, and its observed receipt was WAITING_RESOURCE / EVENT_READ_CONTROL_BUSY, same-ID automatic read retry. No current owner absence inferred; no shared Task, claim or protected execution mutation. Independent continuation of existing portable research, per docs/RESEARCH_CONSOLE_FALLBACK.md and docs/PORTABLE_RESEARCH_PROTOCOL.md. Global canonical read snapshot 35f9b48e2eade8118ea63cc8bdf161b2ebaf2c92, EM current control source 394a6a8bc9e9f7fed7776a68b7c55b8d80a4d9b5. Global and project P000, ACTIVE worldview, joint observer and residual contracts, research entry/method, portable and continuation rules consulted. Frozen sources: LL 272219497fa59f997c0e46ec84eac241d800989f:research_notes/portable_direct/R284LL_FIXED_GAP_PRIMITIVITY_AND_RANK_COUNTEREXAMPLES_20261129.md; LH 425f7d99a96f3b1f8e164ec66618f8c0a8ab6413:research_notes/portable_direct/R284LH_FIXED_GAP_QUADRATIC_MODULAR_OBSERVER_20261129.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; LK bf544e7790aaf7d5a0b3148ed82a58151b95a766:research_notes/portable_direct/R284LK_REVERSIBLE_FIBER_GAUGE_AND_HEIGHT_LIST_20261129.md. Existing LI/LJ pins unchanged; no new finite positive-budget bridge, no claim of independent acceptance.

## 1. Exact discriminant in labeled minor coordinates and nonzero-root observer

Let m>=0, j>=2, d=3m+2j, r=m+j, Y=2d+2, p>Y prime. Use full LH observer S(X)=alpha W(X)Q(X)+beta Z(X)^2, alpha=-3r(5m+2j+1)^2, beta=32(j-1). Write all three affine forms as binary homogeneous linear forms with coefficients (constant,linear), and write [F,G]=F0 G1-F1 G0. With S=a X^2+b X+c, direct expansion gives

Delta=b^2-4ac=alpha^2[W,Q]^2-4 alpha beta [W,Z][Q,Z].

In particular rank <=1 forces Delta=0 but not S=0. For any admissible modulus, retain the labeled minors AND all coefficients (including rank-one scalar and degree-drop residual); Delta alone is not an equivalent observer for S. This identity is exact in the underlying ring. For rough p, X and the common initial X0 are p-units, because all factorial factors and LI transport factors are <=Y. Consequently the relevant local root count rho is the number of roots in F_p^*, not the number in F_p. For a nonzero polynomial:
- a !=0: rho=1+Legendre(Delta,p) - 1_{c=0}.
- a=0,b!=0: rho=1-1_{c=0}.
- a=b=0,c!=0: rho=0.
The identically zero polynomial allows p-1 unit roots; it must not be counted as rho<=2. A rank-one nonzero square may have zero or one unit root. These formulas give an additional exclusion even with square discriminant, e.g. S=aX^2. They do not evaluate the actual X. The LD necessary congruence for an integer root applies at each labeled prime p|q+r, and rho=0 there immediately excludes that q.

## 2. Root-count-weighted rectangular height theorem

Let P be a finite set of distinct primes, with local permitted residue sets of size rho_p>=1, and reduced rational candidates X_i=u_i/v_i with 0<v_i<=H_v, |u_i|<=H_u, v_i a unit at all p. Optionally require all u_i to have the same weak sign; set D=H_u H_v in that case, otherwise D=2 H_u H_v. For t>=2 distinct candidates define e_rho(t)=rho * binom(floor(t/rho),2)+(t mod rho)*floor(t/rho). Then

product_{p in P} p^{e_{rho_p}(t)} divides product_{i<k}(u_i v_k-u_k v_i), hence is <=D^{binom(t,2)}.

Proof: each p partitions the t residues into at most rho_p buckets. The minimum number of equal-residue unordered pairs is attained by balancing the bucket counts (move one element from a bucket at least two larger to a smaller bucket), giving the displayed exponent, including rho>=t where it is zero. Each equal pair forces p to divide the corresponding nonzero integer cross-determinant; distinct p contribute simultaneously. Every cross-determinant has absolute value <=D, because in the same-sign case its two summands have the same sign and magnitudes <=H_u H_v. This proves the assertion without independence assumptions or factor-collapse. A local zero-root condition rules out all candidates before this argument.

For binary quadratic observers with unit-root counts 1 or 2, put P1 and P2 for products of the respective distinct primes. Two candidates require P1<=D. Three candidates require P1^3 P2<=D^3. Therefore P1>D implies at most one candidate, and P1^3 P2>D^3 implies at most two. These strictly refine LK's equal-height uniform-two-root sufficient condition; rank-one nonzero observers can contribute three times the log mass in the three-candidate test. A bound on list size is not a proof that the actual X is absent.

In R284 use the earliest fiber j0 in {2,3,4}, m0=(d-2j0)/3, M=m0+1, U=2m0+j0+1 (when it exists). Its actual signed factorial coordinate is
X0=(-1)^M binom(2M,M)/(x binom(x+y-1,x)), x=M+j0-1, y=2U+1.
Thus a reduced candidate box containing it has H_u=binom(2M,M), H_v=x binom(x+y-1,x), and numerator sign (-1)^M. No assumption of an unreduced denominator being exact is made. Both are explicit and their prime supports are <=Y. For large d, j0 bounded, Stirling's formula yields
log D = (5 log 5 - 6 log 2)d/3 + O(log d).
Indeed log H_u=2m0 log 2+O(log m0), log H_v=(5 log 5-4 log 4)m0+O(log m0). Hence the all-two-root three-candidate threshold has log mass (5 log 5-6 log 2)d+O(log d), instead of LK's 12 log 2*d+O(log d) from 3 log(2H_d^2), H_d=(2d+2)2^{2d+2}. The leading log threshold is about 46.75% of the earlier sufficient bound. The one-root weighting reduces the needed mass further if such labels exist. This is a deterministic conditional refinement; LD's total rough-prime mass does not establish the needed nonzero observer or unit-root type distribution along actual q.

## 3. Growing-gap exact finite classification

Enumerate every d=4..300, every j>=2 with j<=d/2 and d-2j divisible by 3, m=(d-2j)/3, and every prime 2d+2<p<=6d. All computations are integer modulo p, with no floating arithmetic. Compute the LH normalized alternating prefix directly via
H_b=P(b)-b/(T-b+1) H_{b-1}, H_{-1}=0,
which follows by dividing the alternating partial sum by its last signed binomial coefficient. Store H_L and H_{2L}. Use LH's exact boundary factors to compute formal W,Q,Z and full quadratic. For two weight modes the same recurrence is used independently. This is independent of the finite-difference evaluation of H in LL, though both use the frozen LH algebra. All T and factorial denominators are <p. A sieve gives primes, and independent Python count sum_d (#legal j)*(#primes in interval) equals 876589. C++ executed with D=300, factor=6; exact result:

TOTAL 876589 rank<=1 6 rank0 0 zero 0 edge_rank1 5 root_counts 436145 2475 437969 0 unit_root_counts 436149 3705 436735 0

The rank count is for all primes in the declared window, not root-adjacent q labels. No identically zero quadratic in this bounded range. Unit-root counts are respectively 0,1,2,identically zero; removing the forbidden root 0 makes 4 extra immediate exclusions and 1234 additional singleton observations. All 876589 discriminants were checked against the minor identity. Neither the finite prime window nor the finite d window yields an unbounded primitivity theorem.

Two new genuine rank-one examples, with growing gaps beyond LL's fixed-gap theorem, were found:
m,j,p | d,r | Q | W | Z | S(c,b,a) | actual X | actual S
4,89,383 |190,93 |(162,293)|(300,344)|(26,326)|(14,27,184)|326|343
11,95,449 |223,106 |(14,152)|(196,332)|(44,157)|(313,254,96)|223|148
All three minors vanish; rank is exactly one; both S polynomials remain nonzero. Independent Python direct LD product-derivative calculation gives actual (Q,W,Z,S)=(313,225,211,343),(235,147,33,148), exactly matching evaluation of the formal forms. Each p=2d+3, so the full endpoint E vanishes modulo p (not dropped from formula). Compatible q witnesses in the LD budget interval are 29015 and 39855, respectively, with p|q+r; they are not asserted to be root-adjacent. Five of the six rank-one samples in this scan occur at p=2d+3; this is a useful boundary subproblem, not a statistical law. In fact at p=2d+3 the signed binomial coefficient satisfies (-1)^b binom(T,b)=binom(p-T+b-1,b) mod p (from product formula), with p-T=j-1 for g=j and j for g=j-1. This supplies an exact nonalternating boundary-prefix route for a future uniform analysis. Retain endpoint and rank-one residual throughout.

## 4. Reproduction: compiled exact modular scan

Run g++ -O3 -std=c++17 scan.cpp -o scan && ./scan 300 6. The following is the executed scan algorithm (formatting only). The bounded p<=1800 ensures signed 64-bit intermediates are safe; it is not a generic unbounded integer implementation.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <cassert>
using namespace std;using ll=long long;using P=array<ll,2>;using O=array<P,3>;
struct Mod{int p;vector<ll> inv,f,fi;Mod(int p):p(p),inv(p),f(p),fi(p){inv[1]=1;f[0]=fi[0]=1;for(int i=1;i<p;i++){if(i>1)inv[i]=p-(p/i)*inv[p%i]%p;f[i]=f[i-1]*i%p;fi[i]=fi[i-1]*inv[i]%p;}}ll mod(ll a){a%=p;return a<0?a+p:a;}ll rf(int a,int n){if(!n)return 1;assert(a>0&&a+n-1<p);return f[a+n-1]*fi[a-1]%p;}ll ri(int a,int n){if(!n)return 1;assert(a>0&&a+n-1<p);return fi[a+n-1]*f[a-1]%p;}P add(P a,P b){return {mod(a[0]+b[0]),mod(a[1]+b[1])};}P mul(P a,ll c){return {mod(a[0]*c),mod(a[1]*c)};}
O obs(int m,int j){int U=2*m+j+1,M=m+1,u=U-1,r=m+j,d=3*m+2*j;ll Ji=inv[2*u]*inv[2*u+1]%p;ll BU=rf(U+1,j-2)*ri(U-j+2,j-1)%p;
auto br=[&](int L,int K,int g,int mu,bool first){int T=2*L+2*K+g;P h={0,0},st={0,0};for(int b=0;b<=2*L;b++){if(b)h=mul(h,-(b*inv[T-b+1]%p));ll z=b-L,w=2*L+K+g-b,t=first?z:w;ll val=mod(z*w*rf(2*L-b+1,g-1));h[0]=mod(h[0]+val);h[1]=mod(h[1]+val*mod(U*1LL*U-t*t)%p*Ji);if(b==L)st=h;}h=mul(h,ri(2*K+1,g));ll scale=first?mod(BU*(j%2?1:-1)):1;if(g==j)scale=scale*(L+j-1)%p*inv[L+j-1+2*K+1]%p;scale=scale*ri(L+1,g-1)%p;ll fac=mu*(g%2?1:-1);array<P,2> a;for(int i=0;i<2;i++)a[i]=first?P{mod(fac*(h[i]-st[i]*scale%p)),0}:P{mod(fac*h[i]),mod(-fac*st[i]*scale)};return a;};
auto cv=[&](int g){auto a=br(U,M,g,2,true),b=br(M,U,g,1,false);return array<P,2>{add(a[0],b[0]),add(a[1],b[1])};};auto v=cv(j),q=cv(j-1);P A=add(v[1],q[1]);ll E=mod((j%2?-1:1)*1LL*M*inv[M+1]%p*(-r)%p*(2*d+3)%p*(m+2)%p*inv[2]%p*inv[2*u+1]%p*inv[4*m+2]);P W=add(A,{0,E}),Z=add(mul(A,-r),add(q[0],v[0]));return {q[0],W,Z};}
P dets(O a){return {mod(a[0][0]*a[1][1]-a[0][1]*a[1][0]),mod(a[0][0]*a[2][1]-a[0][1]*a[2][0])};}
array<ll,3> quad(O a,int m,int j){ll alpha=mod(-3LL*(m+j)*mod(5*m+2*j+1)*mod(5*m+2*j+1)),beta=mod(32LL*(j-1));auto [c,e]=a[0];auto [x,y]=a[1];auto [f,h]=a[2];return {mod(alpha*x%p*c+beta*f%p*f),mod(alpha*mod(x*e+y*c)+2*beta*f%p*h),mod(alpha*y%p*e+beta*h%p*h)};}};
int main(int argc,char**argv){int D=argc>1?atoi(argv[1]):160;int factor=argc>2?atoi(argv[2]):4;vector<bool> prime(factor*D+10,true);prime[0]=prime[1]=false;for(int i=2;i*i<(int)prime.size();i++)if(prime[i])for(int k=i*i;k<(int)prime.size();k+=i)prime[k]=false;long long n=0,rank1=0,zero=0,rank0=0,edge_rank1=0,roots[4]={0,0,0,0},unitroots[4]={0,0,0,0};for(int p=11;p<(int)prime.size();p++)if(prime[p]){Mod P(p);vector<int> squares(p,0);for(int i=1;i<p;i++)squares[1LL*i*i%p]=1;for(int d=max(4,(p+factor-1)/factor);d<=D&&2*d+2<p;d++){for(int j=2;j<=d/2;j++)if((d-2*j)%3==0){int m=(d-2*j)/3;auto o=P.obs(m,j);auto [a,b]=P.dets(o);ll c=P.mod(o[1][0]*o[2][1]-o[1][1]*o[2][0]);auto s=P.quad(o,m,j);n++;ll alpha=P.mod(-3LL*(m+j)*P.mod(5*m+2*j+1)*P.mod(5*m+2*j+1)),beta=P.mod(32LL*(j-1));ll delta=P.mod(s[1]*s[1]-4*s[0]*s[2]);assert(delta==P.mod(alpha*alpha%p*a%p*a-4*alpha*beta%p*b%p*c));
int nr=s[2]?(delta?(squares[delta]?2:0):1):(s[1]?1:(s[0]?0:3));roots[nr]++;unitroots[nr==3?3:nr-(s[0]==0)]++;if(!a&&!b&&!c){rank1++;edge_rank1+=p==2*d+3;bool z=true;for(auto t:o)for(auto x:t)z&=x==0;rank0+=z;if(j>=9)cout<<"rank<=1 "<<m<<" "<<j<<" "<<p<<" S "<<s[0]<<" "<<s[1]<<" "<<s[2]<<"\n";}if(!s[0]&&!s[1]&&!s[2]){zero++;cout<<"ZERO "<<m<<" "<<j<<" "<<p<<"\n";}}}}cout<<"TOTAL "<<n<<" rank<=1 "<<rank1<<" rank0 "<<rank0<<" zero "<<zero<<" edge_rank1 "<<edge_rank1<<" root_counts "<<roots[0]<<" "<<roots[1]<<" "<<roots[2]<<" "<<roots[3]<<" unit_root_counts "<<unitroots[0]<<" "<<unitroots[1]<<" "<<unitroots[2]<<" "<<unitroots[3]<<"\n";}
```

Independent direct derivative check (executed Python; output given above):
```python
from math import comb
for m,j,p in [(4,89,383),(11,95,449)]:
 d=3*m+2*j;r=m+j;u=2*m+j
 def inv(a):return pow(a%p,-1,p)
 def norm(n,k):
  if k<=n:return comb(2*n+2,n-k)%p,0
  i=k-n;return 0,(-1)**(i-1)*inv(i*comb(2*n+i+2,i))%p
 # Within-support derivative not needed: both supports cannot be nonzero
 # for k+l=d or d-1 (j>=2). If both outside, product derivative is zero.
 def prod(k,l):
  a,da=norm(u,k);b,db=norm(m,l);return (da*b+2*a*db)%p
 V=Q=A=0
 for k in range(d+1):
  l=d-k;a=(k+1)*(l+1)*prod(k,l);b=(k+1)*l*prod(k,l-1) if l else 0
  V=(V+a)%p;Q=(Q+b)%p;A=(A+(u-k)*(u+k+2)*inv(2*u*(2*u+1))*(a+b))%p
 E=norm(u,d)[1]*comb(2*m+2,m)*(-r)*(2*d+3)*(m+2)*inv(2*(2*u+1)*(4*m+2))%p
 W=(A+E)%p;Z=(-r*A+Q+V)%p;S=(-3*r*(5*m+2*j+1)**2*W*Q+32*(j-1)*Z*Z)%p
 print(m,j,p,Q,W,Z,S)
```

## Next
Prove or refute uniform primitivity, especially p=2d+3 with E=0 and the nonalternating boundary-prefix identity. Separately quantify the genuine prime-labeled one/two-root mass for actual root candidates; a bounded scan over arbitrary primes cannot establish this. Then exploit the rectangular, unit-constrained list and exclude the actual factorial coordinate, not merely limit its list size. Inherited positive-budget d<=5000 bridge unchanged. NOT_REVIEWED.
