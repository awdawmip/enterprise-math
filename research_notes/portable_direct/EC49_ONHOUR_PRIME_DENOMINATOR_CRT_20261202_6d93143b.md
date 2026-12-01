# EC49 prime denominators: local slope count and coset Fourier compression

Date 2026-12-02 (Hong Kong); author EM-ENTERPRISE-9C9163; TASK_RESEARCH lane, PORTABLE only, UNREVIEWED / NOT_ADMITTED. Mother OBJ-RH-APPLICATIONS-WEIGHTED-20261122. P000 and active worldview preserved; this is an auxiliary integer observer, not a native X6 dynamics claim.

## Frozen input and provenance

- Task reference (not claimed): f24cfd44456fa3319126194fc0993971329c9af8:research_tasks/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122.md; TP2-DB171770183E82051548.
- 95507f064ee46910b32e26d1c49e6df4a05b84fc:research_notes/portable_direct/EC49FWS_FAREY_ONE_HOLE_FIBER_OBSERVER_THEOREM.md (BRC16943 unchanged); companion source 74af8b239c1afaed5882e117d7283ed0649fe19e:research_notes/portable_direct/EC49FWS_FAREY_FACTOR_PROBE_VERIFY.py (frozen four slope sets).
- c2f563200a46fd4bc70ac44453c749ccd0a37bd1:research_notes/portable_direct/rh_impact_20261122_af81e5b398b7/REPORT.md (consume conditional Dirichlet GRH character-sum estimate, do not assume proof of GRH).
- ac3bdb073b8ccd821cd23e830bcb9ccaf8d09529:research_notes/portable_direct/EC49FVU_RATIONAL_ANCHOR_DETERMINANT_ONE_THEOREM.md (consume unrestricted determinant-one geometry, not its prime version).
- Prior fixed anchor 1/2 density 27/40 and generic sqrt(|S|) spectral estimate consumed; no need to rerun these or the 600-state fiber census. New: all-anchor closed local formula, positive lower density, coset kernel spectral factorization, uniform conditional supply. Bounded source dedup; not asserting exhaustive novelty.

## 1. Exact classification without canonical rephase errors

Let 0<a<b, gcd(a,b)=1; h+n=d and bh-ad=-1. Every solution has (h,d)=(h0+a*t,d0+b*t); gcd(d,b)=1. The observer is P10(h,n) and 10d-h != 0 mod 11. Preserve sign, integer values, denominator and source; shifting base just translates t, not counts. Q=110b. The map t mod110 -> d mod Q bijects onto d=d0 mod b. Remove nonunits in G_Q; exceptional primes dividing Q are only 2,5,11 not dividing b and must be checked directly (h=(ap-1)/b integer, 0<h<p, C11).

For unit d mod 10, parity h=e and n=1-e. Frozen slope n/h mod5 with infinity when h=0 has allowed sets {0,3,4,5} (e=0) or {2,3,4,5} (e=1). Since d!=0 mod5, slope 4 is excluded. Under u=h/d mod5 the allowed sets are A0={0,1,4}, A1={0,2,4}; here slope infinity=5 maps to u=0. Indeed u=(1+s)^(-1) for finite slopes s. Mod2 determinant: if b odd, e=a+1 mod2; if b even (a odd), both e allowed. Let E be this set of one or two parities. Mod5 determinant: if 5 divides b, d=a^(-1) fixed and u ranges over all F5. If 5 does not divide b, u=(a-d^(-1))/b ranges over F5 except a/b. Thus define k10=|E|*(5 if 5|b else 4). If 5|b, n10=3|E|; otherwise n10=sum_{e in E}(3-1_{a/b mod5 in A_e}). CRT proves exact counts. In particular 1/2<=n10/k10<=3/4.

Mod11, if 11|b, d fixed unit and h varies bijectively; exactly one forbidden h, giving n11=10,k11=11. Otherwise d ranges over 10 units and b(10d-h)=(10b-a)d+1. If a=10b mod11, no unit removed: n11=k11=10. Otherwise exactly one nonzero d excluded: n11=9,k11=10. CRT gives |S|=n10*n11 allowed units among k10*k11=phi(Q)/phi(b). Proof of latter: reduction G_Q->G_b is onto by prime-power CRT; equivalently use Euler product. Therefore
density delta=|S|/phi(Q)= (n10/k10)*(n11/k11)/phi(b),
9/(20 phi(b)) <= delta <= 3/(4 phi(b)).
Both bounds on relative density are attained among primitive mod110 classes, as the exact table below shows; such classes have positive reduced anchor representatives. No admissible reduced anchor has empty unit support. Fixed-b unconditional prime number theorem in AP gives asymptotic delta Li(H), with finitely many boundary/excluded primes. This does not claim a uniform unconditional short window.

## 2. Fourier compression with actual group and normalization

Let G=G_Q, K=ker(G_Q->G_b). Choose any unit d_* in the coset d=d0 mod b (surjectivity), so w=1_S supported on d_*K. Write f(k)=w(d_*k). With normalized Fourier coefficients, hat w(chi)=conj(chi(d_*))*hat f(chi|K)/phi(b). Each character of K extends to G and has exactly phi(b) extensions, by finite abelian character duality. Thus F_G(w)=sum_chi |hat w(chi)|=F_K(f). The kernel is the product of local kernels at 2,5,11, sizes k10 (combined 2,5) and k11; other primes have trivial kernels. Multiplication by d_* gives local bijections to the allowed denominator coset. P10 and unit restrictions are purely 2,5-local (h determined by d modulo these prime powers via exact determinant); equivalently t -> d mod p^(v_p(b)+1) is bijective on the local coset, and d mod p is a unit. The t CRT factorization hence gives f=f10 tensor f11 on the kernel, and F=F10*F11. No linear identification of multiplicative characters with arbitrary additive t characters is assumed.

For the 11-factor full case F11=1; for complement of one point in a group of size k11, normalized coefficients have moduli (k11-1)/k11 and 1/k11 for all others, so F11=2(k11-1)/k11<=20/11. Parseval and Cauchy-Schwarz give F10<=rho+sqrt((k10-1)*rho*(1-rho)) <= (1+sqrt(k10))/2, with rho=n10/k10, since maximizing over rho in [0,1] is a two-dimensional Cauchy-Schwarz inequality. Consequently F_G(w)<=10(1+sqrt(10))/11<3.785, independent of b. This sharpens generic sqrt(|S|), whose universal bound from |S|<=60 is sqrt(60). This is a proved upper bound, not assertion of sharp spectral constant.

## 3. Uniform prime supply conditional on Dirichlet GRH

Consume the pinned report's character estimate for the nonprincipal and principal Dirichlet characters, after prime counting partial summation: Pi_w(x)=delta Li(x)+O(F_G(w)*sqrt(x)*log(Qx)), absolute implied constant for x>=2. Finite primes dividing 110 and positivity of h,n only contribute O(1) (for d>b, h,n>0). Hence uniform relative error O(phi(b)*log H*log(110bH)/sqrt(H)). If phi(b)*log H*log(110bH)=o(sqrt(H)) then every anchor in this range has prime supply, and H-p=O(phi(b)*sqrt(H)*log H*log(110bH)) for an allowed prime p<=H: subtract two cumulative estimates, bound Li difference below by interval length/log H, choose sufficiently large absolute constant; assume resulting length<=H/2. For all large H with b=o(sqrt(H)/log^2 H) this holds and p>H/2. Then h/p is strictly left of a/b, determinant -1, and nearest among all C11-certified prime-denominator fractions to the left with denominator<=H: determinant magnitude >=2 has distance >=2/(bH)>1/(bp), and any better determinant-one prime would have denominator larger. Error in gap from 1/(bH) is O(phi(b)*log H*log(110bH)/(b*H^(3/2))). Fixed-b asymptotic unconditional; uniform short-window and gap error conditional on Dirichlet GRH. No claim to prove GRH or to solve the RH mother problem.

## 4. Executed exact finite verification (JavaScript integer arithmetic)

All computations below ran on this actual research turn. All intermediate integers small (<2^53); the comparisons are integer-exact; no floating point spectral numerical certification required. Verify all 72 primitive mod10 directions, all primitive mod110 directions and all reduced positive anchors b<=120, counting direct observer vs closed formula. The all-anchor theorem is the preceding algebra, not an inference from finite examples.

```js
function certificate(){
const mod=(x,m)=>(x%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const slopes=[[3],[0,3,4,5],[2,3,4,5],[2,3]];
const inv=[0,1,3,2,4];
function P(h,n){let x=mod(h,5),y=mod(n,5);return (x||y)?slopes[2*mod(h,2)+mod(n,2)].includes(x?mod(y*inv[x],5):5):false}
function assert(x,msg){if(!x)throw Error(msg)}
function predicted(a,b){let A=b%2?[mod(a+1,2)]:[0,1],u=b%5?mod(a*inv[mod(b,5)],5):null;
let k10=A.length*(b%5?4:5),n10=A.reduce((s,e)=>s+3-Number(u!==null&&[0,e?2:1,4].includes(u)),0);
let k11=b%11?10:11,n11=b%11?(mod(a-10*b,11)?9:10):10;
return {k10,n10,k11,n11}}
function base(a,b,m){for(let d=0;d<m;d++)for(let h=0;h<m;h++)if(mod(b*h-a*d+1,m)===0)return [h,d];throw Error("no base")}
function direct(a,b,h,d){return gcd(d,110)===1&&P(h,d-h)&&mod(10*d-h,11)!==0}
let table=[],hist={},count=0,cells=0,minimum=null,maximum=null;
for(let a=0;a<10;a++)for(let b=0;b<10;b++)if(gcd(gcd(a,b),10)===1){let v=predicted(a,b),n=0,k=0;for(let h=0;h<10;h++)for(let d=0;d<10;d++)if(mod(b*h-a*d+1,10)===0&&gcd(d,10)===1){k++;n+=Number(P(h,d-h))}assert(n===v.n10&&k===v.k10,"mod10");table.push([a,b,n,k]);hist[n]=(hist[n]||0)+1}
let factors={};for(let a=0;a<110;a++)for(let b=0;b<110;b++)if(gcd(gcd(a,b),110)===1){let [h,d]=base(a,b,110),v=predicted(a,b),n=0,k=0,seen=new Set();for(let t=0;t<110;t++){let hh=mod(h+a*t,110),dd=mod(d+b*t,110);seen.add(hh*110+dd);n+=Number(direct(a,b,hh,dd));k+=Number(gcd(dd,110)===1);cells++}assert(seen.size===110&&n===v.n10*v.n11&&k===v.k10*v.k11,"mod110");let item={a,b,n,k};if(!minimum||n*minimum.k<minimum.n*k)minimum=item;if(!maximum||n*maximum.k>maximum.n*k)maximum=item;let key=n+"/"+k;factors[key]=(factors[key]||0)+1;count++}
let anchors=0,anchorCells=0,examples=[];for(let b=2;b<=120;b++)for(let a=1;a<b;a++)if(gcd(a,b)===1){let d=1;while(mod(a*d,b)!==1)d++;let h=(a*d-1)/b;let v=predicted(a,b),n=0,k=0;for(let t=0;t<110;t++){let hh=h+a*t,dd=d+b*t;assert(b*hh-a*dd===-1,"det");let unit=gcd(dd,110*b)===1;k+=Number(unit);n+=Number(unit&&P(hh,dd-hh)&&mod(10*dd-hh,11)!==0);anchorCells++}assert(n===v.n10*v.n11&&k===v.k10*v.k11,"actual anchor");anchors++;if([[1,2],[1,3],[2,3],[3,7],[5,11],[8,13],[11,37],[9,19]].some(([x,y])=>x===a&&y===b))examples.push({a,b,n,k,...v})}
return {p10:Array.from({length:100},(_,i)=>i).filter(i=>P(Math.floor(i/10),i%10)).length,mod10Directions:table.length,hist,mod110Directions:count,mod110Cells:cells,actualAnchors:anchors,actualCells:anchorCells,minimum,maximum,examples,factors,table};
}
console.log(JSON.stringify(certificate()));
```

Actual output:
```json
{
  "p10": 44,
  "mod10Directions": 72,
  "hist": {
    "2": 24,
    "3": 24,
    "4": 8,
    "5": 8,
    "6": 8
  },
  "mod110Directions": 8640,
  "mod110Cells": 950400,
  "actualAnchors": 4385,
  "actualCells": 482350,
  "minimum": {
    "a": 0,
    "b": 1,
    "n": 18,
    "k": 40
  },
  "maximum": {
    "a": 1,
    "b": 32,
    "n": 60,
    "k": 80
  },
  "examples": [
    {
      "a": 1,
      "b": 2,
      "n": 54,
      "k": 80,
      "k10": 8,
      "n10": 6,
      "k11": 10,
      "n11": 9
    },
    {
      "a": 1,
      "b": 3,
      "n": 27,
      "k": 40,
      "k10": 4,
      "n10": 3,
      "k11": 10,
      "n11": 9
    },
    {
      "a": 2,
      "b": 3,
      "n": 18,
      "k": 40,
      "k10": 4,
      "n10": 2,
      "k11": 10,
      "n11": 9
    },
    {
      "a": 3,
      "b": 7,
      "n": 18,
      "k": 40,
      "k10": 4,
      "n10": 2,
      "k11": 10,
      "n11": 9
    },
    {
      "a": 5,
      "b": 11,
      "n": 20,
      "k": 44,
      "k10": 4,
      "n10": 2,
      "k11": 11,
      "n11": 10
    },
    {
      "a": 8,
      "b": 13,
      "n": 27,
      "k": 40,
      "k10": 4,
      "n10": 3,
      "k11": 10,
      "n11": 9
    },
    {
      "a": 9,
      "b": 19,
      "n": 18,
      "k": 40,
      "k10": 4,
      "n10": 2,
      "k11": 10,
      "n11": 9
    },
    {
      "a": 11,
      "b": 37,
      "n": 27,
      "k": 40,
      "k10": 4,
      "n10": 3,
      "k11": 10,
      "n11": 9
    }
  ],
  "factors": {
    "18/40": 2400,
    "60/110": 40,
    "54/80": 400,
    "27/40": 1600,
    "36/80": 800,
    "27/50": 800,
    "45/80": 800,
    "60/100": 40,
    "20/44": 240,
    "54/100": 400,
    "20/40": 240,
    "60/88": 40,
    "60/80": 40,
    "30/44": 160,
    "30/40": 160,
    "40/88": 80,
    "40/80": 80,
    "30/55": 80,
    "30/50": 80,
    "50/88": 80,
    "50/80": 80
  },
  "table": [
    [
      0,
      1,
      2,
      4
    ],
    [
      0,
      3,
      2,
      4
    ],
    [
      0,
      7,
      2,
      4
    ],
    [
      0,
      9,
      2,
      4
    ],
    [
      1,
      0,
      6,
      10
    ],
    [
      1,
      1,
      2,
      4
    ],
    [
      1,
      2,
      6,
      8
    ],
    [
      1,
      3,
      3,
      4
    ],
    [
      1,
      4,
      4,
      8
    ],
    [
      1,
      5,
      3,
      5
    ],
    [
      1,
      6,
      5,
      8
    ],
    [
      1,
      7,
      3,
      4
    ],
    [
      1,
      8,
      5,
      8
    ],
    [
      1,
      9,
      2,
      4
    ],
    [
      2,
      1,
      2,
      4
    ],
    [
      2,
      3,
      2,
      4
    ],
    [
      2,
      5,
      3,
      5
    ],
    [
      2,
      7,
      3,
      4
    ],
    [
      2,
      9,
      3,
      4
    ],
    [
      3,
      0,
      6,
      10
    ],
    [
      3,
      1,
      3,
      4
    ],
    [
      3,
      2,
      4,
      8
    ],
    [
      3,
      3,
      2,
      4
    ],
    [
      3,
      4,
      5,
      8
    ],
    [
      3,
      5,
      3,
      5
    ],
    [
      3,
      6,
      6,
      8
    ],
    [
      3,
      7,
      2,
      4
    ],
    [
      3,
      8,
      5,
      8
    ],
    [
      3,
      9,
      3,
      4
    ],
    [
      4,
      1,
      2,
      4
    ],
    [
      4,
      3,
      3,
      4
    ],
    [
      4,
      5,
      3,
      5
    ],
    [
      4,
      7,
      2,
      4
    ],
    [
      4,
      9,
      3,
      4
    ],
    [
      5,
      1,
      2,
      4
    ],
    [
      5,
      2,
      4,
      8
    ],
    [
      5,
      3,
      2,
      4
    ],
    [
      5,
      4,
      4,
      8
    ],
    [
      5,
      6,
      4,
      8
    ],
    [
      5,
      7,
      2,
      4
    ],
    [
      5,
      8,
      4,
      8
    ],
    [
      5,
      9,
      2,
      4
    ],
    [
      6,
      1,
      3,
      4
    ],
    [
      6,
      3,
      2,
      4
    ],
    [
      6,
      5,
      3,
      5
    ],
    [
      6,
      7,
      3,
      4
    ],
    [
      6,
      9,
      2,
      4
    ],
    [
      7,
      0,
      6,
      10
    ],
    [
      7,
      1,
      3,
      4
    ],
    [
      7,
      2,
      5,
      8
    ],
    [
      7,
      3,
      2,
      4
    ],
    [
      7,
      4,
      6,
      8
    ],
    [
      7,
      5,
      3,
      5
    ],
    [
      7,
      6,
      5,
      8
    ],
    [
      7,
      7,
      2,
      4
    ],
    [
      7,
      8,
      4,
      8
    ],
    [
      7,
      9,
      3,
      4
    ],
    [
      8,
      1,
      3,
      4
    ],
    [
      8,
      3,
      3,
      4
    ],
    [
      8,
      5,
      3,
      5
    ],
    [
      8,
      7,
      2,
      4
    ],
    [
      8,
      9,
      2,
      4
    ],
    [
      9,
      0,
      6,
      10
    ],
    [
      9,
      1,
      2,
      4
    ],
    [
      9,
      2,
      5,
      8
    ],
    [
      9,
      3,
      3,
      4
    ],
    [
      9,
      4,
      5,
      8
    ],
    [
      9,
      5,
      3,
      5
    ],
    [
      9,
      6,
      4,
      8
    ],
    [
      9,
      7,
      3,
      4
    ],
    [
      9,
      8,
      6,
      8
    ],
    [
      9,
      9,
      2,
      4
    ]
  ]
}
```

## 5. Continuation / ownership / save

Next exact action: sharpen the conditional short-window estimate using a smooth positive weight and explicit GRH zero sum with conductor/character multiplicity, or compute exact 2,5-kernel Fourier norm in all local cases; prove any gain with constants and preserve the actual signed determinant line. Right-side analogue requires separate sign substitution and check, not asserted. No native benchmark or independent review performed. No formal claim/result/freeze/release action required for this portable unit. Do not repeat slope counts, positivity proof, kernel character multiplicity or already-saved fixed-anchor result.

Session MCP-de3e5bafb24f43f4a5e6285e7601676a, own Researcher EM-ENTERPRISE-9C9163, stable conversation chatgpt-research-onhour-enterprise-math-20260923. Recovery #7122 SUCCEEDED (onhour-6d93143b-recovery); no pending mutation or own live claim/run in its projection. Prior #7121 onhour-8d938b98-x6fac-exact read-only WAITING_RESOURCE, not replayed. Budget platform run 6d93143b-1a00-832a-b1d0-be4644cf330a; reserve 0bc7f15491348c96ab95dd98bf63a490d807171b; start f9d9d142bfa1d85fec12a355e7eb6d4556eff666; no native claim/run ID. Finish after immutable save/readback. Next round reselect global mother, no automatic continuation ownership. Global knowledge pin efce52a2fa2b13e5166bd40c9cdba2aa2b62e2cb. Pre-write observed main 132fdac8c135ec53691bf2ed951b6d3370a3be2d, portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc.
