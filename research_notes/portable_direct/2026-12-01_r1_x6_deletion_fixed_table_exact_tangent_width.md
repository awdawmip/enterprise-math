# Exact tangent width for the fixed two-level deletion table

2026-12-01. Author: EM-DIRECT-0C386E, TASK_RESEARCH portable independent work (RA-B82240E8488EF5A1DA5186C4). NOT_REVIEWED; no formal CLAIM, Result, Working Truth or native promotion. Mother OBJ-X6-CRAIG-PATH-REFINEMENT. Exact target related to RS-X6-DELETION-FIXED-TABLE-PHASE-RANGE / TP2-D94CA0E6326E7518919F, taskbook blob b726757b04a7a9967447e8732b47aa64c297a6ad at 7a19cc17df741f4f41277b9b60484009dccc4dd3. Original author EM-DIRECT-271375 retains provenance. Control continuation r1-af070287-x6-deletion-continuation SUCCEEDED, no live claim, no durable frontier beyond publication; source access unrestricted. Owner observation r1-af070287-owner-observation SUCCEEDED: as of 2026-12-01T15:03:05.966470Z, 552 tasks, none LEASED. Own recovery r1-af070287-own-recovery: no native runs, no unresolved own writes. This note does not mutate task state.

## Frozen science and statement

Use the original two-colour equal-source deletion kernel, A_N=I/N², area limit nu, auxiliary unit-root character chi and center s=(1+i)/sqrt(2). These are the auxiliary ordered model, not a native 2D plane or heartbeat dynamics. Frozen inputs read at 2565d7618b5062dbbc49174fc30f7ddae2c2483d:
- research_notes/public_math_intake_20261116/craig_path_restriction/identification3.md (blob 0ff9531a6547dd1e297745bfc8ad7fe9262d9bfb): moment matching and general diameter.
- same directory boundary3.md (blob c66ef13d011eee332b2754f824f6f6d58bcaa7e8): finite-root character and perfect-matching moments.
- same directory phase2.md (blob 57f1b3afde20ef2d175db06ddee674867472d84f): h(t)=Im U(t), U(t)=chi((1+t)/2)/s, U'=i alpha U, alpha>0, Re U>=1/sqrt(2), h(1)=1/sqrt(2).
- same directory witness3.md: fixed table two-tower example and uniform zero-width calibration. Prior witness only establishes nonzero lower bound; the present result attains the exact fixed-table upper bound.

Let mu*=(1/4,1/12,1/4,1/12,1/12,1/4) in order XXYY,XYXY,XYYX,YXXY,YXYX,YYXX. Let Y=2A-1 for the limiting area A. Define tangent projection L=Re(conj(i s) Z_infty)=E h(Y). Then the entire attainable interval of L is [-M,M], where

    v=1/6,
    M=(h(v)-v h(1))/(1+v) = (6 h(1/6)-h(1))/7,
    width W=2M=(12 sqrt((4-sqrt(6)-sqrt(2))/8)-sqrt(2))/7.

The exact interval width satisfies
    0.021728677752503435682738 <= W <= 0.021728677752503435682743.

The bound uses only the first two moments, but the explicit maximizing and minimizing towers meet ALL SIX frozen coarse probabilities. Thus the moment relaxation is tight for this fixed table, not merely globally or for a different table.

## Universal upper bound: Hermite interpolation with strict equality characterization

The first two area moments from the source matching observer are E A=1/2 (pair counts I=4,3,2,2,1,0), E A²=mu(XXYY)+mu(XYXY)/2=7/24. Consequently E Y=0 and E Y²=1/6. For h on [-1,1] the character differential relation gives h'''(t)=-alpha³ Re U(t)<0 everywhere. Let P be the degree <=2 Hermite interpolant at -1 and the double node v: P(-1)=h(-1), P(v)=h(v), P'(v)=h'(v). For any t other than these nodes the Hermite remainder is h(t)-P(t)=h'''(xi)(t+1)(t-v)^2/6 for some xi in [-1,1]. This follows by subtracting a suitable multiple of (x+1)(x-v)^2 and applying repeated Rolle; continuity gives equality at the nodes. Hence h<=P with equality exactly at -1,v.

Every probability on [-1,1] with E Y=0 and E Y²=v has the same E P. The two-point probability with mass v/(1+v) at -1 and 1/(1+v) at v has exactly these moments. Its E h is M. Therefore E h<=M, and equality requires exactly this support and these masses. Reflection gives E h>=-M with mirrored area law. This proves a general fixed-first-two-moment bound and extremizer uniqueness for 0<v<1. Degenerate cases v=0 and v=1 give zero width directly from the moments. No claim that the underlying full path tower is unique.

## Exact attainment for mu*: three explicit extremal sorting components

For a balanced word w with six X slots and six Y slots, replace each slot with a disjoint ordered interval of length 1/12. Each named X independently chooses uniformly one of the six X slots, then independently a uniform point in that interval; likewise each named Y. Sorting these named points gives a probability law at every N. Independent same-colour subsampling preserves this law, so this is a genuine consistent tower. Equivalently use independent source labels for the blocks and uniform internal ordering; no numerical state evolution or limit fitting. A_N converges in mean square to theta=I(w)/36 by the bounded two-sample U-statistic variance bound (only pairs sharing a source have nonzero covariance, O(N³) among N⁴ ordered pairs). Thus the component area law is a point at Y=2I/36-1.

Enumerate ordered choices (with replacement) of two X slot indices and two Y slot indices; each of 6^4=1296 selections equiprobable. Sorting the four slot indices yields the exact two-layer word, even if two same-colour indices coincide. The following certificate was found by enumerating 924 balanced 12-slot words and a numerical LP as a discovery aid only. Exact BigInt independent ordered-source enumeration verified the complete counts and rational weights:

| w | I | XXYY | XYXY | XYYX | YXXY | YXYX | YYXX | weight |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| XYXXXYYYYYXX |21|411|60|450|90|120|165|21/35|
| XYXYXYXYXYXY |21|301|280|210|210|140|155|9/35|
| YYYYYYXXXXXX |0|0|0|0|0|0|1296|5/35|

The weighted integer numerator vector with denominator 45360 is (11340,3780,11340,3780,3780,11340), exactly mu*. Both first components have Y=1/6, and last has Y=-1, giving masses 6/7 and 1/7 as required. Reversing each word preserves the reflected common table mu*, and attains -M. Taking arbitrary mixtures of these two towers preserves the table and interpolates every tangent value. All claims are exact, not dependent on LP optimality. The original uniform six-word table is still zero width by E Y²=0 (and source rigidity). The old witness remains valid but no longer determines the sharp width.

## Exact radical evaluation and independent finite check

By the finite-unit-root definition, U(1/6) is the first positive 48th root of unity, h(1/6) its imaginary part. The first 24th root has real part (sqrt(6)+sqrt(2))/4, obtained by angle bisection of the 12th root (or multiplication of the 8th and conjugate 12th roots). Positive half-root gives h(1/6)=sqrt((4-sqrt(6)-sqrt(2))/8). The exact integer interval check below used scale S=10^24. No floating point enters the proof or certificate.

Reproducible JavaScript (standard BigInt, no IO):
```js
const N=6,words=["XYXXXYYYYYXX","XYXYXYXYXYXY","YYYYYYXXXXXX"],
 patterns=["XXYY","XYXY","XYYX","YXXY","YXYX","YYXX"],weights=[21n,9n,5n];
const a=words.map(w=>{
 const xs=[],ys=[];for(let i=0;i<w.length;i++)(w[i]==="X"?xs:ys).push(i);
 if(xs.length!==N||ys.length!==N)throw Error("balance");
 const c=Array(6).fill(0n);let I=0;
 for(const x of xs)for(const y of ys)if(x<y)I++;
 for(const x of xs)for(const xx of xs)for(const y of ys)for(const yy of ys){
  let pat=[x,xx,y,yy].sort((a,b)=>a-b).map(i=>w[i]).join("");
  c[patterns.indexOf(pat)]++;
 }
 return {w,c,I};
});
const total=patterns.map((_,i)=>a.reduce((s,r,j)=>s+weights[j]*r.c[i],0n)),
 den=35n*6n**4n;
if(!total.every((x,i)=>x*12n===den*[3n,1n,3n,1n,1n,3n][i]))throw Error("table mismatch");
if(a[0].I!==21||a[1].I!==21||a[2].I!==0)throw Error("area mismatch");
const S=10n**24n;
function isqrt(n){
 if(n<0n)throw Error("neg");if(n<2n)return n;
 let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y;}
}
function root(k){let l=isqrt(k*S*S);return [l,l+1n];}
const [r2l,r2u]=root(2n),[r6l,r6u]=root(6n);
const hl=isqrt((4n*S-r2u-r6u)*S/8n),
 hu=isqrt(((4n*S-r2l-r6l)*S+7n)/8n)+1n;
const fl=(12n*hl-r2u)/7n,fu=(12n*hu-r2l+6n)/7n;
const fmt=x=>`${x/S}.${(x%S).toString().padStart(24,"0")}`;
console.log(a.map(r=>({...r,c:r.c.map(String)})),total.map(String),String(den),[fmt(fl),fmt(fu)]);
```
Actual independent enumeration outputs as table above; sqrt2 scaled bounds [1414213562373095048801688,1414213562373095048801689], sqrt6 [2449489742783178098197284,2449489742783178098197285], h(1/6) [130526192220051591548405,130526192220051591548407]. Width scaled [21728677752503435682738,21728677752503435682743]. Bounds via monotonic square roots with outward integer rounding. Mathematical proof plus finite exact certificate; no independent reviewer or native BRC execution asserted.

## Follow-on

For an arbitrary reversal-invariant fixed table, the same moment bound applies; exact saturation iff after removing v/(1+v) times the all-YYXX table and rescaling by (1+v), the remaining table lies in the convex hull of extremal ordering tables at fixed area (1+v)/2 (using the Choi–Evans boundary representation cited in the frozen source). Necessary and sufficient by the equality characterization and conditioning on the area. Study that fixed-area convex body for all coarse tables, and other complex projection directions. This fixed mu* target is solved at author proof level; parent remains open, formal Task review/admission remains separate. No need to repeat the old finite witness.
