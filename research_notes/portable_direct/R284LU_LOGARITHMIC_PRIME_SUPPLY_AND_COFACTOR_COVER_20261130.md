# R284LU - Uniform logarithmic-prime supply and optimal clean cofactor observer

2026-11-30. Author proof and exact author computation, NOT_REVIEWED. EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4. Auxiliary integer arithmetic, not native spatial attribution. Own session recovery r1-20261130-0358-recover returned existing registration, no RUN, no shared execution authority. Owner read r1-20261130-0358-owner-leased-v1 SUCCEEDED, as_of 2026-11-29T19:58:44.664318Z, source cdde9c4b0bd3719b48792ae75d2e3578ceeb97a2, 550 tasks, empty LEASED filter; Source unchanged through completion. No shared Task/CLAIM/Result/Review mutation. Global canonical entries verified at f811e1c4dec7387c4108e29ada85a9998650ad25, P000 V4/V5, ACTIVE worldview, joint observer, portable, residual and research method consulted. Frozen science LT b07a8c2c0cfa82de46ebab06a9982d01998213f3:research_notes/portable_direct/R284LT_CLEAN_DIAGONAL_COVER_AND_PRODUCT_TREE_CERTIFICATE_20261130.md; LS 75778c3f370f3769fa4430d4a7dc31badfb94412 and LQ db23f65d86c80696a86289ae77b12cb566d69949, LP e33cea2d7a7d3c6b0486fd40e24bb1fbba02a37b in their exact previously pinned note paths. Inherit LD/LG/LJ inputs; no new science pin or repetition of the d<=5000 mother integer-root certification.

## 1. Uniform logarithmic-prime supply theorem (proof)

Use LT's I=[l,u]=[ceil((d+2)/3),floor(d/2)] intersect Z, M=|I|=d/6+O(1), Q=[A,B]=[ceil(4d^2/5),floor(4d^2/3)] intersect Z, N=B+u, Y=2d+2. Assume M>0. Fix any q in Q, x=q+l, so the full joint integer road is [x,x+M-1]. For H>=Y define T_H(q)=sum_{r in I,p>H:p prime,p|q+r} log p. The large prime p is unique per n and cannot recur at different r since N<(Y+1)^2 and M<Y. Let C_q=binom(x+M-1,M)=(product_{n=x}^{x+M-1}n)/M!. For p>H, v_p(C_q)=1 exactly when p divides one of these n. Legendre's formula gives v_p(C_q)=sum_{a>=1}(floor((x+M-1)/p^a)-floor((x-1)/p^a)-floor(M/p^a)); each summand is 0 or 1 and vanishes when p^a>N. For p<=sqrt(N) their total log contribution is at most pi(sqrt(N))*log N. For sqrt(N)<p<=H each contributes at most log p. Also C_q>= (x/M)^M from its product expression and M!<=M^M. Hence the exact finite lower bound

T_H(q) >= M log(x/M) - pi(sqrt(N)) log N - sum_{sqrt(N)<p<=H} log p.   (1)

Uniformly in q, M log(x/M)=(d/6)log d+O(d), and pi(sqrt(N))*log N=O(d) by the ordinary prime number theorem. Fix 0<c<1/6 and put H=c d log d (or max(Y,H) for all d). theta(H)=(c+o(1))d log d, so

T_H(q) >= (1/6-c+o(1)) d log d,
# {r in I : exists p>H, p|q+r} >= (1/12-c/2+o(1))d, uniformly q.   (2)

The latter uses log p<=log N=2log d+O(1). In particular for c=1/12 at least (1/24+o(1))d distinct high-prime joint integers exist in EVERY budget window; each has exact cofactor k=n/p <= N/H = (16+o(1))d/log d. These are unconditional arithmetic supply statements, not assertions about the actual carriers. The original LD threshold Y is now replaceable by a logarithmically growing threshold for a sufficient witness. More generally for H=o(d log d), H>=Y, the same lower bound yields at least (1/12+o(1))d high-prime diagonals, with cofactor <=N/H. The proof uses a classical PNT; finite inequality (1) is elementary and independent of asymptotic estimates. Retain n,p,k and fiber labels: this restricts a sufficient exclusion observer, not a claim that discarded observations are redundant.

## 2. Local dirty-mass obstruction and exact finite certificate

Define E_p as LT and D_H={p>H : E_p nonempty and p divides some n in [A+l,N]}. Assume nonzero actual carriers as LT. For a fixed q the dirty high-prime mass is the log of the exact product of distinct p in D_H dividing C_q. A failure of the clean-only high-prime criterion implies all high primes in C_q belong to D_H, and hence

log gcd(C_q,product_{p in D_H}p) = T_H(q) >= (1/6-c+o(1))d log d.

In particular limsup log(product D_H)/(d log d)<1/6-c is a sufficient global uniform clean-cover condition; not proved for actual carriers. The local criterion is strictly less demanding than this global sufficient bound. An integer-only finite sufficient criterion: let U_H=product_{p<=sqrt N} p^{max a:p^a<=N} times product_{sqrt N<p<=H}p. If no high clean prime exists at q, C_q divides U_H * product D_H. Thus binom(A+l+M-1,M)>U_H*product D_H certifies the entire budget band, with no numerical logs; this sufficient condition can be too strong. More precise local tests use the exact gcd, retaining the original n and p relations. This does not establish any uniform dirty-prime bound from carrier height alone (LQ countermodel applies).

## 3. Exact optimal high-prime / low-cofactor coordinate

Define Pclean(n)=p if n has a unique p>Y with E_p empty, else 0. Define H*(d)=min_{q in Q} max_{n in q+I} Pclean(n). Every q has a clean prime strictly above H iff H<H*(d). Thus H* is the exact largest common threshold in the non-strict version p>=H*. A monotone deque computes all window maxima in O(N-A-l+1) time after the exact LT sieve and carrier extraction. In each q+I the largest clean p also minimizes cofactor k: if n1/k1 and n2/k2 correspond to k1<k2, then n1/k1>n2/k2 because x>k1(M-1), and k1<=N/(Y+1), M<=d/6+O(1), x>=4d^2/5, with the inequality valid throughout the tested d and for all sufficiently large d. More explicitly for d>=4, M<=d/6+1, N<=4d^2/3+d/2 and k1(M-1)<=N*d/(6(Y+1))<x. Thus the max of the chosen cofactors is the optimal uniform cofactor cap. This is an exact additional observer, retaining all composite n and dirty labels; no unsupported prime-only projection.

## 4. Executed finite experiment

Reused LT's exact common-L carrier and product tree; every division exact and all carriers nonzero for completed d. For four discrete d=600,900,1200,1600, all 2,757,337 budget locations, not newly extended d range: calculated six threshold strata and the exact H* and worst cofactor. At d=600 max cofactor 2 is necessary for the uniform clean-only criterion; at 900,1200,1600 every budget interval actually contains a clean prime n itself (cofactor 1). This is a finite, not asymptotic, result; no prime-gap conjecture is assumed. All four d retain full clean coverage even after excluding every p<=64d. At that cutoff min clean counts are 12,23,36,52; observed interior max clean-coordinate gaps are 43,34,35,36, and endpoints are covered (fail=0). The thresholds are finite empirical experiments, not tests of the asymptotic constant c, since c*d*log d may be below Y at these d. Prior full coverage not recounted as a new range. A subsequent d=2000 attempt timed out without completed output; no claim for it. Source and output hashes of the executed local files were f6628ce33d786c0c5d71b7ddbb4e0c1b062837b5198ab1625251ee79ea30e853 and a138cf5f78469b70cf624d7114616ca6ced8cc76777812a04243b955bc880f9a respectively. Compile g++ -O3 -std=c++17 r284lu.cpp -lgmpxx -lgmp -o r284lu; execute ./r284lu 600 900 1200 1600. Raw completed stdout:

~~~text
d=600 M=100 positions=192001 bad=43 labels=43
 criticalPrime=185177 worstQ=370061 maxCofactor=2
 H=1202 bad=43 minSupply=49 minClean=47 maxDirty=6 maxGap=11 fail=0
 H=2400 bad=34 minSupply=38 minClean=38 maxDirty=5 maxGap=15 fail=0
 H=4800 bad=27 minSupply=30 minClean=30 maxDirty=3 maxGap=17 fail=0
 H=9600 bad=22 minSupply=24 minClean=24 maxDirty=2 maxGap=22 fail=0
 H=19200 bad=17 minSupply=17 minClean=17 maxDirty=2 maxGap=31 fail=0
 H=38400 bad=13 minSupply=12 minClean=12 maxDirty=1 maxGap=43 fail=0
d=900 M=150 positions=432001 bad=99 labels=99
 criticalPrime=648449 worstQ=648000 maxCofactor=1
 H=1802 bad=99 minSupply=78 minClean=75 maxDirty=8 maxGap=13 fail=0
 H=3600 bad=86 minSupply=63 minClean=63 maxDirty=6 maxGap=15 fail=0
 H=7200 bad=71 minSupply=50 minClean=49 maxDirty=4 maxGap=17 fail=0
 H=14400 bad=63 minSupply=38 minClean=38 maxDirty=3 maxGap=22 fail=0
 H=28800 bad=49 minSupply=28 minClean=28 maxDirty=2 maxGap=28 fail=0
 H=57600 bad=40 minSupply=23 minClean=23 maxDirty=2 maxGap=34 fail=0
d=1200 M=200 positions=768001 bad=124 labels=126
 criticalPrime=1152589 worstQ=1152000 maxCofactor=1
 H=2402 bad=124 minSupply=107 minClean=105 maxDirty=10 maxGap=12 fail=0
 H=4800 bad=110 minSupply=90 minClean=88 maxDirty=9 maxGap=16 fail=0
 H=9600 bad=89 minSupply=70 minClean=70 maxDirty=4 maxGap=20 fail=0
 H=19200 bad=79 minSupply=57 minClean=56 maxDirty=3 maxGap=23 fail=0
 H=38400 bad=64 minSupply=45 minClean=44 maxDirty=3 maxGap=30 fail=0
 H=76800 bad=50 minSupply=36 minClean=36 maxDirty=3 maxGap=35 fail=0
d=1600 M=267 positions=1365334 bad=166 labels=166
 criticalPrime=2048797 worstQ=2048000 maxCofactor=1
 H=3202 bad=166 minSupply=143 minClean=142 maxDirty=11 maxGap=15 fail=0
 H=6400 bad=139 minSupply=118 minClean=117 maxDirty=7 maxGap=17 fail=0
 H=12800 bad=121 minSupply=101 minClean=101 maxDirty=5 maxGap=20 fail=0
 H=25600 bad=104 minSupply=83 minClean=83 maxDirty=3 maxGap=22 fail=0
 H=51200 bad=84 minSupply=68 minClean=68 maxDirty=3 maxGap=30 fail=0
 H=102400 bad=65 minSupply=52 minClean=52 maxDirty=2 maxGap=36 fail=0
~~~

Reproduction code (LT carrier/tree with the new observer):

~~~cpp
#include <algorithm>
#include <map>
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <cassert>
#include <cmath>
#include <deque>
using namespace std;using Z=mpz_class;
Z exact(const Z& x,const Z& y){assert(mpz_divisible_p(x.get_mpz_t(),y.get_mpz_t()));Z q;mpz_divexact(q.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t());return q;}
Z gcdz(const Z&a,const Z&b){Z g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;}
Z choose(int n,int k){Z a;mpz_bin_uiui(a.get_mpz_t(),n,k);return a;}
vector<pair<int,Z>> carriers(int d){int Y=2*d+2;Z L=1;for(int i=1;i<=Y;i++)mpz_lcm_ui(L.get_mpz_t(),L.get_mpz_t(),i);Z L2=L*L,L3=L2*L;vector<Z> div(Y+1);for(int i=1;i<=Y;i++)div[i]=exact(L2,Z(i));
 auto arr=[&](int n,int h){vector<Z> v(d+1),a(d+1);Z H=0,b=choose(2*n+2,n);for(int k=0;k<=d;k++){if(k<=n){v[k]=b;a[k]=h*b*H;if(k<n){H+=div[n-k]-div[n+k+3];b=exact(b*(n-k),Z(n+k+3));}}else{int i=k-n;if(i==1)b=2*n+3;else b=exact(b*(2*n+i+2),Z(i));a[k]=h*(i%2?1:-1)*exact(L2,Z(i)*b);}}return make_pair(v,a);};
 vector<pair<int,Z>> out;for(int r=(d+4)/3;r<=d/2;r++){int u=d-r,m=d-2*r,j=3*r-d;auto [R,Rd]=arr(u,1);auto [M,Md]=arr(m,2);Z V=0,Q=0,W=0;Z wscale=exact(L2,Z(2*u)*(2*u+1));for(int k=0;k<=d;k++){int t=d-k;Z a=Z(k+1)*(t+1)*(Rd[k]*M[t]+R[k]*Md[t]);Z b=0;if(t)b=Z(k+1)*t*(Rd[k]*M[t-1]+R[k]*Md[t-1]);V+=a;Q+=b;W+=Z(u-k)*(u+k+2)*wscale*(a+b);}Z ep=Rd[d]*M[0]*(-r)*(2*d+3)*(m+2)*exact(L3,Z(2)*(2*u+1)*(4*m+2));Z z=-r*W+(V+Q)*L2;Z J=-Z(3)*r*(5*m+2*j+1)*(5*m+2*j+1)*(W*L+ep)*Q*L+Z(32)*(j-1)*z*z;assert(J!=0);out.emplace_back(r,J);}return out;}

struct Tree{vector<int> ps;vector<Z> t;int s;Tree(vector<int>a):ps(move(a)){s=1;while(s<(int)ps.size())s*=2;t.resize(2*s,1);for(int i=0;i<(int)ps.size();i++)t[s+i]=ps[i];for(int i=s-1;i;i--)t[i]=t[2*i]*t[2*i+1];}void split(int i,Z g,vector<int>&o){if(g==1)return;if(i>=s){assert(i-s<(int)ps.size()&&g==ps[i-s]);o.push_back(ps[i-s]);return;}Z a=gcdz(g,t[2*i]);split(2*i,a,o);split(2*i+1,exact(g,a),o);}};
void scan(int d){int lo=(d+4)/3,hi=d/2,M=hi-lo+1,Y=2*d+2,A=(4*d*d+4)/5,B=4*d*d/3,N=B+hi,base=A+lo;vector<bool> prime(N+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=N;i++)if(prime[i])for(int k=i*i;k<=N;k+=i)prime[k]=false;vector<int> ps,rough(N-base+1);for(int p=Y+1;p<=N;p++)if(prime[p]){int n=((base+p-1)/p)*p;if(n>N)continue;ps.push_back(p);for(;n<=N;n+=p){assert(!rough[n-base]);rough[n-base]=p;}}Tree tree(ps);auto rows=carriers(d);map<int,vector<int>> bad;int labels=0;for(auto&[r,J]:rows){Z g=gcdz(J,tree.t[1]);vector<int> hit;tree.split(1,g,hit);Z prod=1;for(int p:hit){assert(mpz_divisible_ui_p(J.get_mpz_t(),p));prod*=p;bad[p].push_back(r);labels++;}assert(prod==g);}cout<<"d="<<d<<" M="<<M<<" positions="<<B-A+1<<" bad="<<bad.size()<<" labels="<<labels<<endl;
 deque<int> dq; int critical=N,criticalQ=A,maxCofactor=0; auto val=[&](int i){return bad.count(rough[i])?0:rough[i];}; for(int i=0;i<(int)rough.size();i++){while(!dq.empty()&&val(dq.back())<=val(i))dq.pop_back();dq.push_back(i);while(dq.front()<=i-M)dq.pop_front();if(i>=M-1){int q=base+i-M+1-lo,p=val(dq.front());if(p<critical){critical=p;criticalQ=q;}if(p)maxCofactor=max(maxCofactor,(base+dq.front())/p);}} cout<<" criticalPrime="<<critical<<" worstQ="<<criticalQ<<" maxCofactor="<<maxCofactor<<endl;
 for(int H:{Y,4*d,8*d,16*d,32*d,64*d}){int badCount=0;for(auto&[p,rs]:bad)badCount+=p>H;int t=0,c=0;auto eligible=[&](int i){return rough[i]>H;};auto clean=[&](int i){return eligible(i)&&!bad.count(rough[i]);};for(int i=0;i<M;i++){t+=eligible(i);c+=clean(i);}int minT=M,minC=M,maxDirty=0,fail=0,gap=0,prev=-1;for(int i=0;i<(int)rough.size();i++)if(clean(i)){if(prev>=0)gap=max(gap,i-prev);prev=i;}for(int q=A;q<=B;q++){int i=q-A;minT=min(minT,t);minC=min(minC,c);maxDirty=max(maxDirty,t-c);fail+=!c;assert(c<=t);if(q<B){t+=eligible(i+M)-eligible(i);c+=clean(i+M)-clean(i);}}cout<<" H="<<H<<" bad="<<badCount<<" minSupply="<<minT<<" minClean="<<minC<<" maxDirty="<<maxDirty<<" maxGap="<<gap<<" fail="<<fail<<endl;}
}
int main(int argc,char**argv){for(int i=1;i<argc;i++)scan(atoi(argv[i]));}
~~~

## 5. Next

The remaining pointwise issue is actual dirty-prime mass restricted to p>c*d*log d and the exact cofactor bands p in [(q+l)/k,(q+u)/k], k<=N/H. Prove a strict local mass deficit vs (1), or a structural upper bound on dirty cofactor intersections via the frozen LJ finite-state representation. If trying cofactor 1/2 uniformly, explicitly distinguish the missing short-prime-interval theorem from actual carrier arithmetic. No general clean-cover or integer-root exclusion beyond the inherited finite range is claimed. 
