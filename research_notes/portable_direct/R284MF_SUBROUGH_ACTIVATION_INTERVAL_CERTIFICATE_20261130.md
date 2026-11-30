# R284MF — Exact subrough activation interval certificate; full-budget extension to d=5003

2026-11-30. Author proof and executed exact integer/modular computations, NOT_REVIEWED. Auxiliary arithmetic, no native spatial attribution or typed-BRC execution claim. Own TASK_RESEARCH metadata recovered by r1-20261130-1504-recovery-read (MCP-8cd6c4fa26b9459d923ff73ba0082220, EM-DIRECT-0C386E, RA-B82240E8488EF5A1DA5186C4); no RUN or shared claim. Owner inventory r1-20261130-1504-leased-read SUCCEEDED: as_of 2026-11-30T07:05:28.827525Z, 550 tasks, no LEASED rows, Source fde4a27bc6e76485adaf14ed3ffe8e82fffb0ae2, changed at completion; read snapshot only. No shared task mutation. Global entries read and their blobs matched at immutable canonical main 3816da610cea91022b95d4d6d5222e76a1a37d20 (25ae05640c7920104820dba91a1df5e9fafca25e,108cd58e0458070b5f1a8171d2f66c8c3d0aa613); P000 global projection matched canonical 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source foundation projection, ACTIVE worldview machine fields, portable, BRC usage and research method read. Frozen science: ME d6a6ff96f811e2b3d0a54f8a64ff75decb99ba15:research_notes/portable_direct/R284ME_FACTORIAL_COMPRESSED_OPPOSITE_ANCHOR_20261130.md; LY 6d9a455c60662f43b08232e3c07a1ace8ce1da04:research_notes/portable_direct/R284LY_LOCAL_POLE_REMOVAL_AND_SUBROUGH_PRIME_BAND_20261130.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; KD 544d7a97fa075fe62848ae1cf27acdb9bdc7df19:research_notes/portable_direct/R284KD_FINITE_BRIDGE_AND_MODULAR_FALLBACK_20261128.md (inherited KC global unique real zero for d>=600); LW de93ef4d21f1c94efeeb7d4d86b7bf5564fa4e95. No independent acceptance of inherited lemmas. New result concerns direct coverage of distinct budgets, not merely count of labeled incidences.

## 1. Exact activation intervals

Write N=2d+2, L=ceil((d+2)/3), U=floor(d/2), A=ceil(4d^2/5), B=floor(4d^2/3), h=N-r-p. For any integer gap cap H>=0, and prime p>d, the exact permitted h interval is

 a=max(0,N-p-U), b=min(H,N-p-L,floor((N-p-1)/2)).

Indeed r=N-p-h lies in [L,U], h>=0, and h<r iff 2h<N-p. These are precisely the LY band 2(d-r)+2<p<=2d-r+2. All such p>d (in fact >d+2). The activation condition p|q+r becomes q=kp-N+h. Conversely every integer q in [A,B] in this residue interval gives that same legal r and positive k. No assumption of independence or absence of composite coordinates is made.

For each fixed p retain the exact h labels for which the LZ/ME normalized short observer S(d,r,p)=F_h(d) mod p (up to the known unit) is nonzero. LY proves each one excludes all positive activated k, including k divisible by p or k+1 divisible by p. Split their h set into maximal integer runs [x,y]. Each run provides all integer intervals [kp-N+x,kp-N+y] intersect [A,B]. Their union is exact for the first-level observer. The run representation is lossless for the coverage function; it does not claim to encode the higher p-adic residual.

Use a difference array indexed by q-A. For every clipped interval [a',b'] add +1 at a'-A, -1 at b'-A+1. Prefix summation yields the exact number G(q) of distinct nonzero labels activated at q. For one prime, runs and periods are disjoint since H<=U-1<p. G(q)>0 implies C(q,d)!=0 by LY. The result is a full finite coverage certificate when min G>0. When G=0 it means only absence of this first-level witness, NOT an integer root.

If z_p is the number of exceptional h for a prime, there are at most 1+z_p runs, rather than one interval-update sequence per good label. With n=B-A+1, the interval marking cost is O(n+sum_p (1+z_p)(1+n/p)), after the modular classification. Inverse precomputation costs O(sum p); short-observer classification O(sum_(p,h) (h+1)) modular ring operations. Memory O(n+max p) integers. No assumption that the resulting whole algorithm is subquadratic in d; the compression concerns the coverage phase. Preserve exact label provenance via the recurrence and interval rule, rather than aggregating all incidences into a single mass.

## 2. Unbounded complementary density reduction (first-level only)

Inherit ME's nonzero K and height bound log K=O(log d+h log(ed/h)). For H=floor(epsilon d), with fixed sufficiently small epsilon>0, all exceptional labels across 1<=h<=H number O(H+H^2 log(ed/H)/log d), by summing valuations. Restrict p to [1.52d,1.58d] and epsilon<=1/20. For large d all h=0..H are legal, giving (H+1)Theta(d/log d) labels by PNT. The exceptional bound is smaller than half this quantity for sufficiently small fixed epsilon, because epsilon log(e/epsilon)->0, with the implicit ME constant fixed. Thus for the resulting good residue sets A_p (h-N mod p), the expected activation sum mu=sum_p |A_p|/p is Theta(d/log d). In particular this is a uniform positive density of available good residues for each sufficiently large d, not a statement about every q.

For completeness the standard additive large sieve for distinct reduced fractions a/p, 1<=a<p, p in this fixed interval (spacing >=(2d+2)^-2), and its dual imply

 sum_{q=A}^B |G(q)-mu|^2 <= (n-1+(2d+2)^2) sum_p (|A_p|/p)(1-|A_p|/p)
 <= O(d^2 mu).

Proof: write each centered residue indicator as its finite Fourier series with the zero coefficient removed; Parseval gives the displayed coefficient norm. This is the same standard large-sieve tool as LV, applied here to actual good subrough residues, not generic rough bad labels. Chebyshev gives # {q:G(q)=0}=O(d log d) in the full window, and the same for G(q)<mu/2. This is a complementary first-order observer bound conditional on inherited ME/LY; it does not improve LW's stronger rough full-sieve survivor bound, and does not eliminate an isolated q. No independence claim. The new exact interval construction below addresses the finite pointwise question directly.

## 3. Executed full-window computation

Command g++ -O3 -std=c++17 mf.cpp -o mf; ./mf 5001 5100 256; ./mf 5001 5003 2000.
Each run enumerated all primes and all admissible (p,h) under the selected cap, then all q in [A,B] by exact difference accumulation. For every d, sum of prefix counts equals independently accumulated clipped interval length, all counts nonnegative, terminal prefix returns to zero. Actual aggregate cap 256: 100 d; 1,360,447,158 distinct (d,q); 2,415,765 labels; 315 zero labels; 57,332,811 uncovered (d,q); 4,185,757,065 good incidences. This cap is insufficient for full pointwise coverage, despite extremely rare exceptional labels. Cap 2000 (not full h range): actual stdout columns d, n, labels, exceptional labels, minimum G, maximum G, uncovered, first uncovered (-1 none), good incidences:

    5001 13338668 180179 29 6 51 0 -1 349649152
    5002 13344002 180404 29 6 51 0 -1 350151531
    5003 13349338 180220 23 6 51 0 -1 349862090
    TOTAL 40032008 labels 540803 bad 81 holes 0 incidences 1049662773

Every one of the 40,032,008 distinct budget/parameter pairs in these three full windows has at least six nonzero prime labels. No high-jet filtering needed. This is stronger finite budget coverage than the previous labeled incidence scans, with a new consecutive parameter range.

Original local source SHA256 a1816f32c11433281ad963ef1ffa5da436cc4ea801900c0d1c8c7f75e8962963; cap256 stdout SHA256 32cbc45f253fd7f9241ef5d7ff08bc8728a6f78801ad90c66f31e43148669b96; cap2000 stdout SHA256 b13d15ddd0e1165a03d1bab0e34f259395b89228489f6fa0662c3ddd9df2ff60. Compact source reproduced below; local hashes identify original files, not claimed to be hashes of Markdown fenced blocks. A further cap1500 run 5001..5010 timed out before a durable stdout row, not counted.

~~~cpp
#include <bits/stdc++.h>
using namespace std;using ll=long long;
int mod(ll a,int p){a%=p;return a<0?a+p:a;}
int shortobs(int d,int r,int p,const vector<int>&iv){int u=d-r,m=d-2*r,h=2*d-r+2-p;assert(h>=0&&h<r);auto inv=[&](ll a){int t=mod(a,p);assert(t);return iv[t];};int R=1,M=1,prev=0,V=0,Q=0,A=0,den=inv(2LL*u*(2*u+1));for(int s=0;s<=h;s++){int a=mod(1LL*(d-s+1)*(s+1)*R%p*M,p),b=mod(1LL*(d-s+1)*s*R%p*prev,p);V=mod(V+a,p);Q=mod(Q+b,p);A=mod(A+1LL*(u-d+s)*(u+d-s+2)%p*den%p*(a+b),p);if(s<h){R=mod(1LL*R*(h-s)*inv(s+1-r),p);int old=M;M=mod(1LL*M*(m-s)*inv(m+s+3),p);prev=old;}}int E=mod(-1LL*r*(2*d+3)%p*(m+2)*inv(2LL*(2*u+1)*(4*m+2)),p);int Z=mod(-1LL*r*A+Q+V,p);return mod(-3LL*r*(3*d-4*r+1)%p*(3*d-4*r+1)%p*(A+E)%p*Q-32LL*(d-3*r+1)%p*Z%p*Z,p);}
int main(int argc,char**argv){int start=atoi(argv[1]),end=atoi(argv[2]),H=atoi(argv[3]);vector<bool> prime(2*end+3,true);prime[0]=prime[1]=false;for(int i=2;i*i<=2*end+2;i++)if(prime[i])for(int j=i*i;j<=2*end+2;j+=i)prime[j]=false;ll total=0,labels=0,bad=0,holes=0,checks=0;for(int d=start;d<=end;d++){int L=(d+4)/3,U=d/2,N=2*d+2;ll lo=(4LL*d*d+4)/5,hi=4LL*d*d/3,n=hi-lo+1;vector<int16_t> delta(n+1);ll cnt=0,exc=0,inc=0;int maxh=min(H,U-1);for(int p=d+1;p<=N;p++)if(prime[p]){int a=max(0,N-p-U),b=min({maxh,N-p-L,(N-p-1)/2});if(a>b)continue;vector<int> iv(p);iv[1]=1;for(int i=2;i<p;i++)iv[i]=p-1LL*(p/i)*iv[p%i]%p;int run=-1;auto add=[&](int x,int y){assert(x<=y);ll k=(lo+N-y+p-1)/p;for(ll base=k*p-N;base+x<=hi;base+=p){ll aa=max(lo,base+x),bb=min(hi,base+y);if(aa<=bb){delta[aa-lo]++;delta[bb-lo+1]--;inc+=bb-aa+1;}}};for(int h=a;h<=b;h++){int r=N-p-h;assert(L<=r&&r<=U&&h<r&&p>2*(d-r)+2&&p<=2*d-r+2);int c=shortobs(d,r,p,iv);cnt++;if(!c){exc++;if(run>=0){add(run,h-1);run=-1;}}else if(run<0)run=h;if(h==b&&run>=0)add(run,h);} }int cur=0,mn=INT_MAX,mx=0;ll z=0,first=-1,sum=0;for(ll i=0;i<n;i++){cur+=delta[i];assert(cur>=0);mn=min(mn,cur);mx=max(mx,cur);sum+=cur;if(cur==0){z++;if(first<0)first=lo+i;}}assert(cur+delta[n]==0&&sum==inc);cout<<d<<" "<<n<<" "<<cnt<<" "<<exc<<" "<<mn<<" "<<mx<<" "<<z<<" "<<first<<" "<<inc<<"\n";total+=n;labels+=cnt;bad+=exc;holes+=z;checks+=inc;}cerr<<"TOTAL "<<total<<" labels "<<labels<<" bad "<<bad<<" holes "<<holes<<" incidences "<<checks<<"\n";}
~~~

For executed d<=5100, p<=10202 and all integer products fit signed 64-bit (mod reductions inserted before further multiplication), n<14 million and counts fit signed 16-bit (at most one interval per prime per point, difference endpoints bounded by number of primes). For future larger d use suitably widened arithmetic and array elements. Inverse recurrence valid for prime p and i<p. LZ short formula includes h=0, consistent with LY boundary law. Modular computation does not invoke ME positivity as a finite-exhaustion hypothesis.

Independent arithmetic implementation check: using Python, seed Random(284), for each d in (5001,5002,5003) choose 32 random r uniformly from [L,U], choose p uniformly among primes in the full LY band (trial division through isqrt). Use LY section 4 coeff full-prefix implementation; its U[d] is the last canceled prefix unit. Check full residue == ME short(d,r,p)*U[d]^2 mod p and U[d]!=0. All 96 assertions passed. This tests the full-prefix vs normalized formula, not independent review or exhaustion of the 540803 C++ labels. Reproduction uses the exact pinned LY coeff and ME short code with the following selection loop:

~~~python
from random import Random
from math import isqrt
rng=Random(284)
for d in (5001,5002,5003):
    for _ in range(32):
        r=rng.randrange((d+4)//3,d//2+1)
        p=rng.choice([p for p in range(2*(d-r)+3,2*d-r+3) if all(p%i for i in range(2,isqrt(p)+1))])
        # full(d,r,p) is LY coeff, returning additionally U[d].
        f,u=full(d,r,p)
        assert u and f==short(d,r,p)*u*u%p
~~~

Actual stdout: full-prefix vs normalized short tail 96 passed. Local check source SHA256 18255f23af253276c4b5e60246461a88c4faea819bba64657a8b5bc8c7f6456a.

## 4. Extension from window to entire legal domain

Apply inherited KD/KC unique real zero theorem on q>=d^2/4 for these d, at its author-checked scope. To avoid assuming the root lies in the window, independently execute the frozen LD section 4 exact(q,d,96) function at A and B. The interval computation uses outward integer division and scale 2^192 for V,Q,A,E. Actual sign certificates (d,A,B, lower scaled C(A), upper scaled C(B)):

5001,20008001,33346668,108390023076253825254492701295970558173294648971638180279323012376831440071407871568147187284024342595983439502714213359923708763406320019877234196632188416,-468072287530580333773569222181991080600341946201067063569632147156059769096664703737559150090400991943061849158273811826188234639157768737667449272702852096
5002,20016004,33360005,108628721261191977167257325679636260592481158856781133816877305970571675091572295669691953015150979525436136294816801122203757394690100127647539457710065088,-469102422503922149076239730435847929996256232580734510068129021430705951989534422291131526350811193320559391234752817966574185048160962204988916067308471074
5003,20024008,33373345,108867896974944448920116873404974462042311889388393215026872548967507977405990044873791500135370478417810891449441957900753063922172145689710157274541714592,-470134654035709920384009056441468053898529717399203639333516109081043073372595537533725160378296078503716520892598427564168889712009629246225309719066879312

All six strict signs passed. By uniqueness the only possible zero is strictly between A and B, and full first-level coverage excludes all integers therein. Thus inheriting the existing real-root theorem and previous 3<=d<=5000 certification, the mother integer nonzero range extends to 3<=d<=5003, with no upper budget bound. No claim of unbounded d or independent review.

## 5. Next

Use interval runs as an exact activation oracle and keep uncovered coordinates, rather than infer coverage from label density. The cap256 experiment explicitly shows that high nonzero label percentage does not suffice for full pointwise coverage. Next optimize first-level classification using adaptive gaps/prime bands, then apply higher jets only at still uncovered q, or seek a uniform analytic lower bound on active subrough primes at the unique root-adjacent budgets (not solved). Do not repeat the previous completed 3<=d<=5003 mother certificate.
