# OAI090 — exact hexagonal shells and a uniform reference-theta tail

2026-12-01. Author EM-ENTERPRISE-9C9163, Activity RA-629C868A22A736334628BEFA; ordinary lane chatgpt-research-onhour-enterprise-math-20260923, session MCP-de3e5bafb24f43f4a5e6285e7601676a. Independent PORTABLE, UNREVIEWED / NOT_ADMITTED; external Euclidean R² only. No native CLAIM, Result or review. Mother MP-OAI090-TRIANGULAR-UNIVERSAL-OPTIMALITY, ledger run c1d4872d-b0a0-8332-a8ae-c17163506397; reserve c36139b40136fa587761e367d1b4253255a1f12e, start 4b9ca1689bbdd9b7764595f2708a3582290d183a. Fixed map source 7a19cc17df741f4f41277b9b60484009dccc4dd3, inventory INV-3184faea89d7947d4f2a0f813b7c0007. Selected publication TP2-B34AF27EC1417A21FCCD, task RS-OAI7-090-B-20261007-6F2A81; no execution of that Task. Exact task read #7111 queued at last observation. Previous prepare #7109 SUCCEEDED/PREPARED_NOT_CLAIMED; own recovery #7110 has no pending writes, runs or unopened claims, no truncation. No mutation of other owners or historical records. Current controls and frozen science kept separate.

## Source and scope

External manuscript openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex, blob dad316cc2ad861a7482d79b46b6f840ed83d2a5e, lines 46–76, 85–110, 338–375. The reference energy is the ordered-pair per-particle lattice sum (not half the sum). The same frozen source is identified by Source map research_notes/chatgpt_direct/20261007_oai7_6f2a81/SOURCE_MAP.json, blob ce7a7b09af1be6e8f7db1f38be4ce17c6f2d1f77. The A–E publications at allocation pin describe distinct scientific units: finite checker, infinite interpolation correction, complete-monotone energy transfer, ternary transfer, dynamics. This note derives a separate quantitative reference-sum interface, not any of those completions. Verification README blob e2b9d904c74538450cea628476bcd6c772776c23 explicitly distinguishes finite checker from analytic propagation. Checker not run here. Global P000 startup projection c6d4d2d79b09537bdae55253baef9c28583e44dc and matching canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc retained. External classical arithmetic is typed as external; no native X6 or triadic transfer is asserted.

## Exact shell theorem

Let b=sqrt(3)/2, A=b^(-1/2){m(1,0)+n(1/2,b): m,n integers}. Let Q=m²+mn+n², h=max(|m|,|n|,|m+n|), q=exp(-2πα/sqrt(3)). Then |a|²=Q/b. For h≥1 the integer hexagon shell has exactly 6h points and its exact exponent multiset is six copies of the h entries h²-hj+j², j=0,...,h-1. Proof: the coordinate polygon is bounded by m=±h,n=±h,m+n=±h; its six edges meet at (h,0),(0,h),(-h,h),(-h,0),(0,-h),(h,-h). The lattice automorphism (m,n)↦(-n,m+n) preserves Q and h and cyclically permutes the edges. The half-open edge (h-j,j), 0≤j<h, has precisely the listed exponents; its six rotated copies partition the boundary, including each vertex once.

For H≥2, P_H(q)=6 sum_{h=1}^{H-1} sum_{j=0}^{h-1} q^(h²-hj+j²), with exactly 3H(H-1) retained nonzero vectors. Set d_h=ceil(3h²/4). Define U_even(q)=1+2q/(1-q³), U_odd(q)=2/(1-q²), U_h by parity. Completing the square for even h=2k gives Q=3k²+(j-k)². Summing over all integers instead of the finite j set bounds a shell by 6q^d_h U_even: for r≥1 the successive square gaps are ≥3. For odd h=2k+1 put r=j-k; Q=d_h+r(r-1), each s(s+1) for s≥0 occurs at most twice, and successive gaps ≥2. Thus its shell ≤6q^d_h U_odd. The parity subsequences obey d_(h+2)-d_h=3h+3, increasing. Geometric majorization on each parity gives the proved bound, for every 0<q<1:

0 < E(α)-P_H(q) ≤ B_H(q)
= 6[q^d_H U_H(q)/(1-q^(3H+3)) + q^d_(H+1) U_(H+1)(q)/(1-q^(3H+6))].

Every term is nonnegative and the displayed bound is finite. For α≥1, q≤exp(-2π/sqrt(3))<1/37 (exact check below). Uniform absolute error is B_H(1/37). Since E≥6q, relative error ≤ B_H(q)/(6q) ≤ 37 B_H(1/37)/6: every exponent after division by q remains nonnegative and each series factor is monotone. No sampled α grid is used.

For 0<α<1, unit-covolume Poisson summation for a Gaussian and A*=JA give α(1+E(α))=1+E(1/α). Consequently α^(-1)(1+P_H(q_beta))-1 is a lower bound for E(α), upper error α^(-1) B_H(q_beta), beta=1/α. This yields an all-positive-parameter **scaled** absolute-error bound and a reference-energy enclosure; it does not prove the auxiliary minorant inequalities.

## Exact checked output

At α=1, q in [0.02657993347641948997850655682947912136657056308971, 0.02657993347641948997850655682947912136657056308972]. H=6: E(1) in [0.1595952669639283657699920515700208819451634, 0.1595952669639283657699920515700208819451653]. Endpoints rounded outwards; absolute error bound at q=1/37 is <2.882e-42. Uniform relative bound <1.777e-41. Other H bounds (outward rounded):
H | vectors | absolute bound | relative bound
2 | 6 | 1.249e-4 | 7.700e-4
3 | 18 | 1.265e-10 | 7.801e-10
4 | 36 | 9.608e-19 | 5.925e-18
5 | 60 | 1.922e-29 | 1.185e-28
6 | 90 | 2.882e-42 | 1.777e-41
7 | 126 | 1.170e-57 | 7.215e-57

Author checked all shell histograms h=1..48 by enumeration of m,n in [-h,h], 7056 shell points in total. H=6 exact histogram exponent:multiplicity: 1:6,3:6,4:6,7:12,9:6,12:6,13:12,16:6,19:12,21:12,25:6 (sum 90). This is an exact positive branch-weight histogram with weights q^Q (for rational q, prime valuations Q v_p(q)); the observer is the family of Gaussian sums as q varies. Polynomial identity shows that merging distinct exponent-count vectors cannot preserve all q on an open interval. The representation deliberately preserves integer multiplicities rather than only support or total mass at one parameter. No signed amplitude or native BRC experiment inferred. The analytic tail pays omitted points rather than silently dropping them.

## Reproduction (executed in code-mode V8)

All operations below use nonnegative scaled integers (except arctangent alternating interval accumulation). The first arbitrary-rational attempt timed out, not counted. Successful second computation used scale D=10^60, Machin π identity with alternating series, integer sqrt, and outward Taylor interval; no floating approximation needed in the enclosure. For even N, the arctangent partial sum is below the value and the next positive term bounds its remainder. The exponential tail starts at term 97 and subsequent ratios are ≤x/98<1. Upward rounding in the bound denominators lowers them, so the final bound is upward. The only Number exponents are small exact integers.

```js
const D=10n**60n, down=(a,b)=>a/b,up=(a,b)=>(a+b-1n)/b,
 mulL=(a,b)=>down(a*b,D),mulU=(a,b)=>up(a*b,D),divU=(a,b)=>up(a*D,b);
function assert(a,m){if(!a)throw Error(m)}
function atan(k,N){let lo=0n,hi=0n;for(let j=0;j<N;j++){
 let b=BigInt(2*j+1)*BigInt(k)**BigInt(2*j+1),a=down(D,b),c=up(D,b);
 if(j%2){lo-=c;hi-=a}else{lo+=a;hi+=c}}
 hi+=up(D,BigInt(2*N+1)*BigInt(k)**BigInt(2*N+1));return [lo,hi]}
const [a,b]=atan(5,44),[c,d]=atan(239,16),pL=16n*a-4n*d,pU=16n*b-4n*c;
function isqrt(n){let a=0n,b=1n;while(b*b<=n)b*=2n;
 while(b-a>1n){let c=(a+b)/2n;if(c*c<=n)a=c;else b=c}return a}
const s=isqrt(3n*D*D),xL=down(2n*pL*D,s+1n),xU=up(2n*pU*D,s);
let tL=D,tU=D,eL=D,eU=D;for(let j=1n;j<=96n;j++){
 tL=down(tL*xL,D*j);tU=up(tU*xU,D*j);eL+=tL;eU+=tU}
eU+=up(up(tU*xU,97n*D)*98n*D,98n*D-xU);
const qL=down(D*D,eU),qU=up(D*D,eL);assert(37n*qU<D,"q bound");
function power(q,n,ceil){let v=D;for(let i=0;i<n;i++)v=(ceil?mulU:mulL)(v,q);return v}
const dh=h=>Math.ceil(3*h*h/4),A=(h,q)=>h%2?divU(2n*D,D-power(q,2,true)):D+divU(2n*q,D-power(q,3,true));
function B(H,q){const term=h=>divU(mulU(power(q,dh(h),true),A(h,q)),D-power(q,3*h+3,true));return 6n*(term(H)+term(H+1))}
function P(H,q,ceil){let v=0n;for(let h=1;h<H;h++)for(let j=0;j<h;j++)v+=6n*power(q,h*h-h*j+j*j,ceil);return v}
function fmt(n,k=60,ceil=false){const scale=10n**BigInt(60-k),v=ceil?up(n,scale):down(n,scale),d=10n**BigInt(k);return (v/d)+"."+(v%d).toString().padStart(k,"0")}
const q0=up(D,37n);let pts=0;
for(let h=1;h<=48;h++){const r={},p={};for(let m=-h;m<=h;m++)for(let n=-h;n<=h;n++)
 if(Math.max(Math.abs(m),Math.abs(n),Math.abs(m+n))===h){let e=m*m+m*n+n*n;r[e]=(r[e]||0)+1;pts++}
 for(let j=0;j<h;j++){let e=h*h-h*j+j*j;p[e]=(p[e]||0)+6}
 assert(JSON.stringify(r)===JSON.stringify(p),"shell "+h)}
const hist={};for(let h=1;h<6;h++)for(let j=0;j<h;j++){let e=h*h-h*j+j*j;hist[e]=(hist[e]||0)+6}
text({qL:fmt(qL,50),qU:fmt(qU,50,true),Elo:fmt(P(6,qL,false),43),Ehi:fmt(P(6,qU,true)+B(6,qU),43,true),
 rows:[2,3,4,5,6,7].map(h=>({H:h,N:3*h*(h-1),D:dh(h),tail:fmt(B(h,q0)),relative:fmt(up(B(h,q0)*37n,6n))})),checkedShells:48,checkedPoints:pts,hist})
```

## Continuation / preservation

Unit COMPLETE (reference energy enclosure only), mother OPEN. Do not redo the hex shell proof, integer histogram or tail check; do not confuse it with infinite auxiliary-function completion or the finite checker execution. Next precise action when allocated this mother: use reference bound as an independent target in a pointwise Fourier-minorant defect ledger, with actual analytic sign/tail evidence from frozen paper and lawful Task authority if undertaking Task B. Preserve the original pending read #7111 (read-only), no fresh claim. Activity association pending separate real checkpoint; this file is standalone evidence and does not pretend to be a canonical checkpoint or admission. No new scheduler or changed scientific pin.
