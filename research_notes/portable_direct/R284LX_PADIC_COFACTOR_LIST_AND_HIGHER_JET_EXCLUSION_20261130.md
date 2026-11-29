# R284LX - P-adic cofactor list bound and higher-jet exclusion

2026-11-30. Author proof and executed C++17/GMP exact arithmetic, NOT_REVIEWED. Auxiliary integer arithmetic, not native spatial attribution. Own existing TASK_RESEARCH Activity RA-B82240E8488EF5A1DA5186C4 / EM-DIRECT-0C386E, recovery r1-20261130-0703-recovery-read returned original successful registration and no RUN; no shared CLAIM, Result or Review mutation. Owner read r1-20261130-0703-leased-read was WAITING_RESOURCE (EVENT_READ_CONTROL_BUSY) on last read before publication; no absence of active owners inferred. Continue the existing independent line without taking anyone's shared task. Global canonical snapshot e5e227d8f4760fc803e06aff0b1b31d328f4bb69 (both entry blobs matched immutable reads); global P000 V4 projection matches canonical blob, Source V5 and ACTIVE worldview, joint observer, residual, portable, role and method rules consulted. Current control rules read at e7a8938ed9aca5334e3c6fd10f9fd9b373840b0c.

Frozen scientific sources: LW de93ef4d21f1c94efeeb7d4d86b7bf5564fa4e95:research_notes/portable_direct/R284LW_SHARP_HEIGHT_ONLY_GLOBAL_SIEVE_20261130.md; LT b07a8c2c0cfa82de46ebab06a9982d01998213f3:research_notes/portable_direct/R284LT_CLEAN_DIAGONAL_COVER_AND_PRODUCT_TREE_CERTIFICATE_20261130.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; LJ 076cf1bae13d18d33261cbb29ffa2528724c6efe:research_notes/portable_direct/R284LJ_CONSTANT_STATE_AFFINE_FIBER_TRANSPORT_20261129.md; LG 1d921fd873a2330ec382f4b2cf61ec9dde7e1377:research_notes/portable_direct/R284LG_UNBOUNDED_GAP_DOUBLE_FIBER_SIGN_20261129.md. These exact notes were read (LG/LJ inherited scope, not new independent review). Frozen underlying inputs unchanged. No rerun or extension of mother d<=5000 certificate. Novelty throughout repository not certified.

## 1. Use the original polynomial, not only the carrier height

Use LD: I=[ceil((d+2)/3),floor(d/2)] intersect Z, Q=[ceil(4d^2/5),floor(4d^2/3)] intersect Z, Y=2d+2. For a labeled rough prime p>Y and r in I, let q0=-r. Define F_r(q)=P_d(q)/(q+r)^2 in Z[q], where P_d=D(q)^2 C(q,d), with LD's original rational residual C and denominator D. All denominators at q0 are p-units. Let J_{d,r} be LD's integer second-jet carrier. Then F_r(q0)=D(q0)^2 C''(q0)/2 and v_p(F_r(q0))=v_p(J_{d,r}), because the LD binomial normalizer and lcm are p-units.

A legal integer root q of P_d with p|q+r has q=q0+pk, with k a positive integer. In this budget band q+r<p^2 for every p>Y, so 1<=k<p and the integer cofactor is uniquely represented by its residue modulo p. The exact domain for k is [ceil((A+r)/p),floor((B+r)/p)].

## 2. Valuation-sensitive cofactor list theorem (all finite e)

Assume J_{d,r} != 0 and put e=v_p(J_{d,r}). Expand the integer polynomial in the translated variable:
 F_r(q0+x)=sum_{i=0}^D a_i x^i.
Then a_i are integers, v_p(a_0)=e. Put t=min_i(i+v_p(a_i)), where zero coefficients have infinite valuation. Thus 0<=t<=e and
 G(k)=p^{-t} F_r(q0+pk) is an integer polynomial. Its reduction modulo p is nonzero, with degree <=t (all i>t have coefficients divisible by p). Every possible exact integer root satisfies G(k)=0 mod p. Since distinct admissible k lie in [1,p-1], the number of possible budget positions for this label is at most min(e,p-1), and in fact <= min(t, size of cofactor interval). When e=0, no position survives, exactly as LD. The bound works even when all first-order lifting information is singular. At the individual polynomial-label level it is sharp: F(q0+x)=product_{i=1}^e (x-p k_i) for distinct nonzero residues k_i gives v_p(F(q0))=e and e actual roots (e<p). This example is an auxiliary polynomial, not the LD family.

This transforms a bad label from an entire arithmetic progression of budget positions into a bounded integer cofactor list. It exploits the shared original polynomial rather than assuming that general height-bounded carriers admit arbitrary lifts. Preserve the triple (r,p,k) and n=pk=q+r in every certificate. No positive-mass cancellation or native spatial claim is used.

For the complete active bad-label set E, refined incidence mass over all q is at most sum_{(r,p) in E} e_{r,p} log p. In particular if min_Q T(q)=tau>0 then the number of actual candidate budgets surviving this higher-jet filter is at most sum e log p / tau. This follows by summing over refined lists and retaining all label weights, not assuming independence. The generic height hypothesis still only gives O(d/log d); the new improvement is in local pointwise information and actual lists, not a claimed asymptotic improvement to LW's generic theorem. Any actual root must have all eligible labels present in the refined lists. If their total weight is below tau, or their maximum per-budget weight is below that budget's T(q), no root exists. Further higher-order residual evaluation can shrink the lists.

## 3. Two signed samples yield the unique lift for e=1

For the actual original rational residual, set H(x)=C(q0+x,d)/x^2. LD's structural double zero ensures H has a power series in Z_p[[x]], since all denominator constant terms are units. Write H(x)=h0+h1*x+... . The unit normalizations imply v_p(h0)=e. If p|J then both C(q0+p), C(q0-p) are divisible by p^3 in Z_p. Compute canonical residues modulo p^4 and divide by p^3:
 u_+ = C(q0+p)/p^3 mod p,
 u_- = C(q0-p)/p^3 mod p.
Then
 alpha=(u_+ + u_-)/2 = h0/p mod p,
 beta =(u_+ - u_-)/2 = h1 mod p.
For every eligible k, C(q0+pk)/[p^3 k^2] = alpha + beta*k mod p. The denominator k^2 is a unit; notation denotes p-adic division of an integral multiple. This follows from the expansion, with terms of x-degree >=2 in H contributing multiples of p^2. Thus if beta!=0 there is only the candidate k=-alpha/beta mod p, and it must lie in the legal cofactor interval. If beta=0 and alpha!=0 the whole label is excluded. If both vanish, keep the full first-lift ambiguity and apply section 2 with higher valuation. If e=1, alpha is a unit and the singular case is impossible. These are two evaluations of the original residual, not a numerical derivative or a lost sign. Check any surviving k by C(q0+pk) mod p^5, or higher if necessary. The complete rational residual at q0 +/- p has unit denominators even when negative representatives occur, since reduction is at q0.

## 4. Executed exact experiment

Reuse LT's GMP exact integer carrier construction (same common Y-smooth lcm normalization) and product tree; enumerate every rough prime dividing a coordinate in the full budget road band, then every active (r,p). For each bad label evaluate the original LD rational residual independently at q0+p and q0-p modulo p^4. Assert both residues divisible by p^3. Assert alpha==0 iff the exact integer carrier is divisible by p^2. Check every surviving cofactor directly modulo p^4 and p^5. All modular inverses asserted. Nine discrete d, not a continuous range or new mother certification.

Output columns after summary: d, active bad labels, original bad incidences, beta nonzero labels, beta zero alpha nonzero labels, singular labels, p^2|J labels, p^4 residual-zero incidences, p^5 residual-zero incidences, distinct p^4 surviving q, maximum p^4 surviving labels at one q. Hit columns: d,r,p,k,q,alpha,beta,p^5-zero flag.

~~~
summary 30 1 1 1 0 0 0 0 0 0 0
summary 60 3 4 3 0 0 0 0 0 0 0
summary 120 8 31 8 0 0 0 0 0 0 0
summary 240 22 407 22 0 0 0 0 0 0 0
hit 480 197 1609 143 229890 237 1011 0
hit 480 224 2137 133 283997 269 1428 0
summary 480 37 1297 37 0 0 0 2 0 2 1
hit 600 270 1303 268 348934 398 1214 0
summary 600 43 1678 43 0 0 0 1 0 1 1
hit 900 339 1931 472 911093 1565 909 0
summary 900 99 4476 99 0 0 0 1 0 1 1
hit 1200 401 2593 617 1599480 1578 901 0
hit 1200 479 2647 679 1796834 1366 2376 0
summary 1200 126 7659 126 0 0 0 2 0 2 1
hit 1600 626 3881 756 2933410 1452 2339 0
summary 1600 166 14164 166 0 0 0 1 0 1 1
~~~

Totals: 505 active bad labels, 29,717 old bad incidences; 505/505 have e=1 and beta nonzero. 7 incidences survive mod p^4 (29,710 eliminated), all 7 fail mod p^5. No label survives p^5 at any activated budget of these nine d. This means every *eligible* rough label certifies nonzero C at that budget, including all previous exceptional cases, NOT that each budget necessarily has an eligible label. At d=30 the prior LQ uncovered q=888,975 have no eligible labels and are unaffected. Existing higher d full-window results are unchanged in domain; this supplies a new higher-jet observation, not an independent rerun of mother proof.

## 5. Reproduction

Compile with g++ -O3 -std=c++17 check.cpp -lgmpxx -lgmp -o check; run ./check 30 60 120 240 480 600 900 1200 1600. The carrier and tree block is the pinned LT implementation (the unused rough helper is retained here); the remaining functions below match the executed local source. Actual C++ computation used GMP, exact residue and division, and the stdout is preserved above. No external literature, native BRC execution or independent reviewer is claimed.

~~~cpp
#include <algorithm>
#include <map>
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
 auto arr=[&](int n,int h){vector<Z> v(d+1),a(d+1);Z H=0,b=choose(2*n+2,n);for(int k=0;k<=d;k++){if(k<=n){v[k]=b;a[k]=h*b*H;if(k<n){H+=div[n-k]-div[n+k+3];b=exact(b*(n-k),Z(n+k+3));}}else{int i=k-n;if(i==1)b=2*n+3;else b=exact(b*(2*n+i+2),Z(i));a[k]=h*(i%2?1:-1)*exact(L2,Z(i)*b);}}return make_pair(v,a);};
 vector<pair<int,Z>> out;for(int r=(d+4)/3;r<=d/2;r++){int u=d-r,m=d-2*r,j=3*r-d;auto [R,Rd]=arr(u,1);auto [M,Md]=arr(m,2);Z V=0,Q=0,W=0;Z wscale=exact(L2,Z(2*u)*(2*u+1));for(int k=0;k<=d;k++){int t=d-k;Z a=Z(k+1)*(t+1)*(Rd[k]*M[t]+R[k]*Md[t]);Z b=0;if(t)b=Z(k+1)*t*(Rd[k]*M[t-1]+R[k]*Md[t-1]);V+=a;Q+=b;W+=Z(u-k)*(u+k+2)*wscale*(a+b);}Z ep=Rd[d]*M[0]*(-r)*(2*d+3)*(m+2)*exact(L3,Z(2)*(2*u+1)*(4*m+2));Z z=-r*W+(V+Q)*L2;Z J=-Z(3)*r*(5*m+2*j+1)*(5*m+2*j+1)*(W*L+ep)*Q*L+Z(32)*(j-1)*z*z;assert(J!=0);out.emplace_back(r,J);}return out;}

struct Tree{vector<int> ps;vector<Z> t;int s;Tree(vector<int>a):ps(move(a)){s=1;while(s<(int)ps.size())s*=2;t.resize(2*s,1);for(int i=0;i<(int)ps.size();i++)t[s+i]=ps[i];for(int i=s-1;i;i--)t[i]=t[2*i]*t[2*i+1];}void split(int i,Z g,vector<int>&o){if(g==1)return;if(i>=s){assert(i-s<(int)ps.size()&&g==ps[i-s]);o.push_back(ps[i-s]);return;}Z a=gcdz(g,t[2*i]);split(2*i,a,o);split(2*i+1,exact(g,a),o);}};
Z mod(const Z& a,const Z& m){Z x;mpz_mod(x.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t());return x;}
Z inv(const Z& a,const Z& m){Z x;assert(mpz_invert(x.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t()));return x;}
Z powz(int p,int e){Z x;mpz_ui_pow_ui(x.get_mpz_t(),p,e);return x;}
// Original rational residual, no derivative or deflation formula used.
Z residual(int d,const Z& q,const Z& P){Z u=q+d,m=2*q+d;auto pref=[&](const Z& n){vector<Z> a(d+1);a[0]=1;for(int i=0;i<d;i++)a[i+1]=mod(a[i]*(n-i)*inv(n+i+3,P),P);return a;};auto U=pref(u),M=pref(m);Z V=0,Q=0,A=0,J=inv(2*u*(2*u+1),P);for(int k=0;k<=d;k++){int l=d-k;Z a=mod(Z(k+1)*(l+1)*U[k]*M[l],P),b=0;if(l)b=mod(Z(k+1)*l*U[k]*M[l-1],P);V=mod(V+a,P);Q=mod(Q+b,P);A=mod(A+(u-k)*(u+k+2)*J*(a+b),P);}Z E=mod(U[d]*(u-d)*(2*d+3)*(m+2)*inv(2*(2*u+1)*(4*m+2),P),P),zz=mod(q*A+Q+V,P);return mod(3*q*(4*q+3*d+1)*(4*q+3*d+1)*(A+E)*Q-32*(3*q+d+1)*zz*zz,P);}
void scan(int d){int lo=(d+4)/3,hi=d/2,Y=2*d+2,A=(4*d*d+4)/5,B=4*d*d/3,N=B+hi,base=A+lo;vector<bool> prime(N+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=N;i++)if(prime[i])for(int k=i*i;k<=N;k+=i)prime[k]=false;vector<int> ps;for(int p=Y+1;p<=N;p++)if(prime[p]&&((base+p-1)/p)*p<=N)ps.push_back(p);Tree tree(ps);auto rows=carriers(d);int labels=0,simple=0,singular=0,zeroLift=0,doubleval=0,hit=0,hit5=0,activations=0;map<int,int> qHits;for(auto&[r,J]:rows){vector<int> bad;tree.split(1,gcdz(J,tree.t[1]),bad);for(int p:bad){int a=(A+r+p-1)/p,b=(B+r)/p;if(a>b)continue;assert(0<a&&b<p);labels++;activations+=b-a+1;Z P=powz(p,4),p3=powz(p,3),p2=powz(p,2);auto plus=residual(d,Z(p)-r,P),minus=residual(d,-Z(p)-r,P);assert(plus%p3==0&&minus%p3==0);Z x=exact(plus,p3),y=exact(minus,p3);Z beta=mod((x-y)*inv(2,Z(p)),Z(p));Z alpha=mod((x+y)*inv(2,Z(p)),Z(p));assert((alpha==0)==(J%p2==0));doubleval+=alpha==0;int k0=-1;if(beta!=0){simple++;Z k=mod(-alpha*inv(beta,Z(p)),Z(p));k0=k.get_si();}else if(alpha!=0){zeroLift++;}else{singular++;}for(int k=a;k<=b;k++){if(beta!=0&&k!=k0)continue;if(beta==0&&alpha!=0)continue;int q=k*p-r;assert(residual(d,Z(q),P)==0);hit++;qHits[q]++;bool h5=residual(d,Z(q),powz(p,5))==0;hit5+=h5;cout<<"hit "<<d<<" "<<r<<" "<<p<<" "<<k<<" "<<q<<" "<<alpha<<" "<<beta<<" "<<h5<<"\n";}}}int maxhit=0;for(auto [q,k]:qHits)maxhit=max(maxhit,k);cout<<"summary "<<d<<" "<<labels<<" "<<activations<<" "<<simple<<" "<<zeroLift<<" "<<singular<<" "<<doubleval<<" "<<hit<<" "<<hit5<<" "<<qHits.size()<<" "<<maxhit<<endl;}
int main(int argc,char**argv){for(int i=1;i<argc;i++)scan(atoi(argv[i]));}
~~~

## 6. Next

The new concrete quantity is the actual refined incidence set of (r,p,k), not the crude bad prime mass. Investigate whether the signed-sample beta and cofactor k obey a uniform relation under the original LD/LJ transport. In particular analyze fixed small cofactor k and the p^4 residual congruence, using actual factorial coordinates. Seek a bound on maximum compatible refined labels for one budget, or a direct forced nonzero witness near the true root. For the general e>1 case the theorem gives a finite list but this experiment encountered no such label and did not execute a general higher-valuation polynomial reconstruction. Do not infer uniform e=1, beta nonzero, or p^5 exclusion from finite data. Parent unbounded root exclusion remains open.
