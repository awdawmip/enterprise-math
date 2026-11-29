# R284LT - Clean diagonal cover and product-tree certificate

Author proof and executed exact C++/GMP computation, 2026-11-30, EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4; NOT_REVIEWED. Auxiliary integer arithmetic, not native spatial attribution. Own session metadata recovery r1-20261130-0257-recovery-read returned original registration, no RUN, no shared execution authority. Owner query r1-20261130-0258-owner-leased-v1 SUCCEEDED; as_of 2026-11-29T18:58:27.395356Z, 550 tasks, zero LEASED; Source 03b8f17c7583ea3bfe713846338f2c798061e629 was current at admission but changed by completion; no live write authority inferred. No shared Task/CLAIM/Result/Review mutation. Global canonical entries read at a553fb736b25a5e9148721694a1979dd574a505c; P000 V4 projection blob matched, Source V5, ACTIVE worldview and joint observer/portable/residual contracts consulted.

Frozen science: LS 75778c3f370f3769fa4430d4a7dc31badfb94412:research_notes/portable_direct/R284LS_ADJACENT_ROUGH_GCD_COUNTEREXAMPLE_AND_PAIR_MASS_20261130.md; LR 5048dc362ed5b0de1b6f0b19f4c76a99affec273:research_notes/portable_direct/R284LR_CROSS_FIBER_ROOT_CAPACITY_AND_ROUGH_GCD_20261130.md; LQ db23f65d86c80696a86289ae77b12cb566d69949:research_notes/portable_direct/R284LQ_CRT_PAIR_DENSITY_AND_HEIGHT_ONLY_LIMIT_20261129.md. Inherit their LD/LG/LJ pins and actual carrier/necessary-condition definitions. No repinning or rerun of the inherited d<=5000 integer-root certification.

## 1. Clean composite diagonal cover certificate

I=[lo,hi] intersect Z=[ceil((d+2)/3),floor(d/2)] intersect Z; M=|I|, Y=2d+2, Q=[A,B]=[ceil(4d^2/5),floor(4d^2/3)] intersect Z. Assume I nonempty and all actual integer carriers J_r nonzero. Define P=product of primes p>Y dividing some n in [A+lo,B+hi]. This is a finite squarefree product; no unbounded integer factorization needed. For p|P define E_p={r in I:p|J_r}. Call n clean if p|n for some p|P with E_p empty. In this band n<(Y+1)^2, so a rough prime is unique. Keep n and p and all fiber labels, rather than replacing the composite diagonal by an unlabeled prime count.

For every clean n, ALL q in [n-hi,n-lo] intersect Q fail the inherited LD necessary condition: q+r=n with r=n-q in I, and p does not divide J_r. Therefore if clean n_1<...<n_k satisfy n_1-hi<=A<=n_1-lo, n_k-hi<=B<=n_k-lo, and n_(i+1)-n_i<=M, then the entire Q is excluded. Equivalently these intervals cover Q. This proof needs no bound on pair gcds, no statistical independence, no approximate discriminant and no assumption that every p is nonedge. A certificate is the list of (n_i,p_i), primality and divisibility p_i|n_i, plus gcd(product of distinct p_i, product of |J_r|)=1. A single exact coprimality check implies every required labeled observation is nonzero. Conversely a clean-only cover exists iff every q has at least one clean n in q+I; failure of the clean-only certificate does not imply a survivor, since dirty p may still exclude a specific r. The full sieve uses E_p to resolve those cases.

Greedy minimal cover: start at first uncovered q=A, choose the largest clean n<=q+hi; if n<q+lo or nonexistent, this q cannot be covered by any clean interval. Otherwise it covers through min(B,n-lo). Among intervals covering q this has the largest right endpoint. Exchange the first covering interval of any optimal remaining cover with this greedy one, which loses no needed point from q onward; induction proves minimal cardinality. Every interval covers at most M budgets, so k>=ceil((B-A+1)/M). If the maximal gap of eligible clean n is bounded by g<M and endpoint availability holds, each nonfinal step advances at least M-g+1 positions, giving k<=ceil((B-A+1)/(M-g+1))+1 (conservative bound). Thus uniform g=o(d) would yield asymptotically optimal O(d) composite witnesses, but no such uniform prime-gap statement is proved here.

A pointwise sufficient global criterion is |{p:E_p nonempty}|<min_q #{r in I: q+r has rough prime}: different r in the same q have distinct rough primes. More targeted is the clean-cover gap criterion, which allows many dirty primes outside each q+I. Actual carrier structure must prove this availability uniformly; LS/LQ generic height constraints alone cannot.

## 2. Exact sparse extraction and all-distance joint mass

Construct a binary product tree of the eligible distinct primes, root P. For each carrier J_r compute g_r=gcd(J_r,P). At each node with squarefree product U=U_L U_R and g|U, split g_L=gcd(g,U_L), g_R=g/g_L. Coprime child products imply this exactly partitions the primes of g, recursively; skip branches g=1. The leaf output is exactly E_p transposed, no trial-factorization of J_r, and independent of its very large prime factors outside the budget band. Verify product of leaves equals g_r and each divides J_r. Build an interval-difference array for clean n, and compute full per-budget E,T by preserving original congruence labels. All counts exact. Prime generation and product tree have nonzero preprocessing/storage costs; this note claims a different exact certificate and observed counts, not an asymptotic total runtime improvement.

In particular define K_h^Q using only primes p|P in LS's pair mass. For any h with 1<=h<M,
 K_h^Q=sum_p log(p) #{(r,s) in E_p^2:s-r=h}.
The exact sum across ALL positive distances is
 sum_{h=1}^{M-1} K_h^Q=sum_p binom(|E_p|,2)log p.
Proof: each unordered pair of distinct labels at the same prime appears once at its unique positive distance. This is the full budget-relevant part of LS; primes outside P cannot be activated anywhere in Q. If |E_p|<=C for all p|P, sum_h K_h^Q<= (C-1)/2 sum_p |E_p|log p. No unbounded C is asserted. For surviving pair q,q+h use LS inequality with K_h^Q. A single clean cover is stronger here, because it excludes singleton budgets rather than merely pairs.

## 3. Executed exact verification

C++17 GMP, every legal r, every eligible prime and every budget position for the four new discrete d=600,900,1200,1600. The carrier code is inherited LS, using exact binomial recurrences instead of repeated binomial calls. Common L=lcm(1,...,Y) differs from fiber-specific L_r by Y-smooth factors, exactly as LS; each division asserted exact. Additional d=480 overlap reproduced LQ (not counted as new). All carriers nonzero. All product-tree leaf checks, unique rough labels, E<=T and greedy coverage checks passed. No independent reviewer or formal checker. Raw stdout for four new d:

600 positions=192001 fibers=100 primes=35992 labels=43 badprimes=43 capacity=1 minT=49 maxE=2 minGood=49 cleanN=120224 minClean=47 uncovered=0 survivors=0 CRTpairs=8 greedy=1931 crosspairs=0 gaps=
witness first,last 288299 480243
900 positions=432001 fibers=150 primes=75915 labels=99 badprimes=99 capacity=1 minT=78 maxE=2 minGood=78 cleanN=271191 minClean=75 uncovered=0 survivors=0 CRTpairs=21 greedy=2891 crosspairs=0 gaps=
witness first,last 648449 1080331
1200 positions=768001 fibers=200 primes=129259 labels=126 badprimes=124 capacity=2 minT=107 maxE=2 minGood=107 cleanN=484496 minClean=105 uncovered=0 survivors=0 CRTpairs=37 greedy=3851 crosspairs=2 gaps=45:1,94:1,
witness first,last 1152599 1920497
shared 1200 5897 430 524
shared 1200 8713 548 593
1600 positions=1365334 fibers=267 primes=220391 labels=166 badprimes=166 capacity=1 minT=143 maxE=2 minGood=143 cleanN=865607 minClean=142 uncovered=0 survivors=0 CRTpairs=72 greedy=5126 crosspairs=0 gaps=
witness first,last 2048799 3414119

Overlap d=480: positions=122881, fibers=80, labels=37, badprimes=36, capacity=2, minT=36, maxE=2, minGood=36, minClean=36, uncovered=0, survivors=0, CRTpairs=7, shared 1123 at 176,199 (gap 23). This matches prior LQ numerical coverage. New four d total 2,757,337 positions, 717 carriers, 434 labels, 432 distinct-within-d bad primes, 13,799 greedy witness diagonals. Each budget is covered by a clean diagonal, minClean respectively 47,75,105,142. Actual max exceptional observations per budget is 2 at each d. At d=1200 only two shared primes across ALL gaps in the eligible domain; no such shared primes in the other three new d. These finite claims concern specified d only, not all d<=1600, nor all rough primes beyond P. Witness sequence is deterministically regenerated by code (not individually stored). No independently executed single-product certificate beyond the equivalent per-carrier product-tree checks is claimed.

## 4. Reproduction code

Compile g++ -O3 -std=c++17 r284lt.cpp -lgmpxx -lgmp -o r284lt; run ./r284lt 600 900 1200 1600. Also ./r284lt 480 for overlap. Below is the executed algorithm with equivalent LS helper names and explicit includes, rather than a byte copy of the temporary local source.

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
void scan(int d){int lo=(d+4)/3,hi=d/2,M=hi-lo+1,Y=2*d+2,A=(4*d*d+4)/5,B=4*d*d/3,N=B+hi,base=A+lo;vector<bool> prime(N+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=N;i++)if(prime[i])for(int k=i*i;k<=N;k+=i)prime[k]=false;vector<int> ps,rough(N-base+1);for(int p=Y+1;p<=N;p++)if(prime[p]){int n=((base+p-1)/p)*p;if(n>N)continue;ps.push_back(p);for(;n<=N;n+=p){assert(!rough[n-base]);rough[n-base]=p;}}Tree tree(ps);auto rows=carriers(d);map<int,vector<int>> bad;int labels=0;for(auto&[r,J]:rows){Z g=gcdz(J,tree.t[1]);vector<int> hit;tree.split(1,g,hit);Z prod=1;for(int p:hit){assert(mpz_divisible_ui_p(J.get_mpz_t(),p));prod*=p;bad[p].push_back(r);labels++;}assert(prod==g);}vector<int> diff(B-A+2),E(B-A+1);int cleanN=0;vector<int> clean;for(int n=base;n<=N;n++){int p=rough[n-base];if(p&&!bad.count(p)){int a=max(A,n-hi),b=min(B,n-lo);if(a<=b){diff[a-A]++;diff[b-A+1]--;cleanN++;clean.push_back(n);}}}for(auto&[p,rs]:bad)for(int r:rs)for(int q=((A+r+p-1)/p)*p-r;q<=B;q+=p){assert(rough[q+r-base]==p);E[q-A]++;}int t=0;for(int r=lo;r<=hi;r++)t+=(rough[r-lo]!=0);int active=0,minT=M,maxE=0,minGood=M,uncovered=0,surv=0,maxcap=0,cleanMin=M;long long pair=0;for(int q=A;q<=B;q++){int i=q-A;active+=diff[i];cleanMin=min(cleanMin,active);if(!active)uncovered++;assert(E[i]<=t);minT=min(minT,t);maxE=max(maxE,E[i]);minGood=min(minGood,t-E[i]);if(t==E[i])surv++;pair+=(long long)E[i]*(E[i]-1)/2;if(q<B){t-=rough[i]!=0;t+=rough[i+M]!=0;}}int greedy=0,last=A-1;vector<int> witness;while(last<B){int q=last+1;auto it=upper_bound(clean.begin(),clean.end(),q+hi);if(it==clean.begin())break;int n=*prev(it);if(n<q+lo)break;last=min(B,n-lo);witness.push_back(n);greedy++;}assert((last==B)==(uncovered==0));long long allpairs=0;vector<int> gaps(M);for(auto&[p,rs]:bad){maxcap=max(maxcap,(int)rs.size());for(int i=0;i<(int)rs.size();i++)for(int j=i+1;j<(int)rs.size();j++){allpairs++;gaps[rs[j]-rs[i]]++;}}cout<<d<<" positions="<<B-A+1<<" fibers="<<M<<" primes="<<ps.size()<<" labels="<<labels<<" badprimes="<<bad.size()<<" capacity="<<maxcap<<" minT="<<minT<<" maxE="<<maxE<<" minGood="<<minGood<<" cleanN="<<cleanN<<" minClean="<<cleanMin<<" uncovered="<<uncovered<<" survivors="<<surv<<" CRTpairs="<<pair<<" greedy="<<greedy<<" crosspairs="<<allpairs<<" gaps=";for(int h=1;h<M;h++)if(gaps[h])cout<<h<<":"<<gaps[h]<<",";cout<<endl;cout<<"witness first,last "<<witness.front()<<" "<<witness.back()<<endl;for(auto&[p,rs]:bad)if(rs.size()>1){cout<<"shared "<<d<<" "<<p;for(int r:rs)cout<<" "<<r;cout<<endl;}}
int main(int argc,char**argv){for(int i=1;i<argc;i++)scan(atoi(argv[i]));}
~~~

## 5. Next

Target the maximum gap in the ACTUAL clean diagonal sequence, or local dirty-prime incidence on q+I, with genuine carrier arithmetic. The clean cover makes a singleton exclusion possible without requiring universal adjacent coprimality or a constant formal-root capacity. Uniform existence of a clean diagonal in each q+I is open. Explore whether finite-state coefficient transport imposes a global restriction on bad-prime incidence, especially for nonedge primes with cofactor n/p bounded. Do not infer uniform asymptotics from the four d; inherited finite mother certification unchanged.
