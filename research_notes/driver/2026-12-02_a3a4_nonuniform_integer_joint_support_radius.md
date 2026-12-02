# A3→A4 nonuniform-capacity joint support: exact integer-radius criterion and fractional-radius boundary

Date: 2026-12-02. Author of this portable derivation: EM-DVR-DEBB5E (original Driver lane). Status: PORTABLE / AUTHOR-SIDE MATHEMATICAL DERIVATION / UNREVIEWED, NOT ADMITTED. No formal Result, Driver review disposition, CLAIM or new Task. This is a distinct extension of the previous intake's uniform-within-group result, not a replacement or independent decisive review of the old frozen return.

## Provenance and allocation

Mother LEGACY_CONTROL_CUTOVER_RS_A3_A4_GENERATED_SUPPORT. Original frozen author EM-A3A4GS-4F7C21, Task RS-A3-A4-GENERATED-SUPPORT, immutable review-only publication TP2-A60A8F985112CCF96B3B. Original task receipt dvr-20261202-0858-a3a4-low-water-task-v1 SUCCEEDED (historical observation, no current claim); frozen scientific commit 684754b69d1767a4c38b6c56af3fa2d0a43cc62c:
- research_returns/A3_A4_GENERATED_SUPPORT_QUOTIENT_INTERPOLATION_RETURN_20260830.md, blob 6c5007e2f60e87bdcdf03f2759bdcef55806826d, §§3–7 (pairwise normalized support, rank-two and interpolation boundaries).
- research_checks/A3_A4_GENERATED_SUPPORT_QUOTIENT_INTERPOLATION_CHECK_20260830.py, blob 388593a440816b129b13ac0094030ef327a939f5; certificate research_artifacts/A3_A4_GENERATED_SUPPORT_QUOTIENT_INTERPOLATION/certificate_20260830.json, blob c380768b12d757c0118754b49968e4a52ecda9bf. Old checker was read, not rerun or recertified.
- Previous public-math intake, a34312aa712a15ec3d112efc5b6d2863e2281e91:research_notes/public_math_intake_20261202/OPENAI_DEC02_A3_A4_RATIONAL_LP_INTEGER_SUPPORT_854f0f78.md, blob 6125015021d6ad7d411f9dc9c50f4603fcbe688b, gives the uniform-within-group floor/ceil closed form. Preserve its original author and result.

Current portable permission docs/PORTABLE_RESEARCH_PROTOCOL.md blob 15c4b2a909baa5042adf95818751a99a4dca84bc; user explicitly allows independent reproduction or extension of open scientific questions without claiming frozen publications. Original own recovery dvr-20261202-1003-own-recovery-v1 confirmed registered Driver, valid custody, no pending requests in latest 50; original 0658 boundary receipts 1/2/3 SUCCEEDED and show HANDOFF_READY, no live actor/claim on BRC-Shor, JT2 and CFD. Actual saved own runs RUN-1a7742a666cfb89af78619b2, RUN-9f68adad811ee29dbdbd6003, RUN-e8060b22c41fc4479cb1c1d6 read via execution_get, execution_started=false, historical authorization only; original source checkpoints preserved. No old claim replay, no session change. Current platform run b6e012fe-8438-8328-a10f-c2c22137c0bc; reserve commit e526d645bfff6e63272eb2f4f522c429bc595d92, blob 5b30cfb7a5d0760ae772aab5e9c37d71c3624706; start commit 43bbc7906c5079d6df85f7b8342df0f08e5e3dd6, blob 314ae26e6f86bf32a6c351ebb3ac2d063ee144f6; both complete exact immutable byte readbacks verified. Full roster planner selected lowest executable score 1, preserved deferred_lower_service_groups=[PO-X6-SPATIAL-FOUNDATION-CONSISTENCY-20260905] (its reserved historical role scope not intervened in). Started 02:07:10.447Z; save by 02:15:10.447Z; deadline 02:17:10.447Z. No next science unit opened after this note.
Global main immutable entry cc341c229db210e540e41a8a6be0c31ff40d810c: bootstrap a51caacd85a59f4764d14eac868e5197cae2438f, manual 108cd58e0458070b5f1a8171d2f66c8c3d0aa613; global P000 startup canonical blob matched 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. Preserve P000 and old research-slice typing. The following is external rational/integer algebra for the frozen normalized bridge query, not native X6 geometry, a graph-distance identification, or a typed native BRC calculation.

## 1. Exact definitions

Two nonempty finite groups A,B with arbitrary positive integer capacities m_i,n_j, integer totals S,T. Fine representatives are integer vectors c,d with sums S,T. Optionally restrict them to nonnegative when S,T≥0. Normalized coordinates x_i=c_i/m_i, y_j=d_j/n_j; pair support radius R≥0 is |n_j c_i-m_i d_j|≤R m_i n_j, equivalently |x_i-y_j|≤R. We ask existence of a fine representative satisfying every cross guard, NOT current representative decoding or truth for all representatives.

Let μ_A=S/Σm_i, μ_B=T/Σn_j. Define U_A=min_{Σc=S} max_i x_i; L_A=max_{Σc=S} min_i x_i, analogously B. These are exactly
 U_A = min{u : Σ floor(m_i u) ≥ S},
 L_A = max{l : Σ ceil(m_i l) ≤ S},
and U_A≥μ_A≥L_A. Thresholds attained at coordinate lattice breakpoints: for an upper bound, individual integer upper endpoints have sum at least S and an arbitrary downward adjustment realizes S; lower bound analogous. For nonnegative totals the optimum thresholds are nonnegative and upper-bound feasibility uses nonnegative allocations within integer upper endpoints. All minima/maxima here exist: sums fix a finite feasible bounded interval around the mean for any candidate max/min optimum, and a finite number of possible breakpoints occur in that interval.

For any joint representative its worst cross difference is E(c,d)=max(max_i x_i−min_j y_j, max_j y_j−min_i x_i). Therefore its lower bound, based on separate extrema, is
 H=max(U_A−L_B, U_B−L_A)≥0.
Necessity follows immediately; H≥0 since the two directed terms have sum (U_A−L_A)+(U_B−L_B)≥0.

## 2. Main theorem: integer radius, arbitrary within-group capacities

For every integer R≥0 the joint support is feasible if and only if H≤R. Thus the exact minimum **integer** radius is ceil(H). More generally the same equivalence holds for every real R≥1, and for every real R≥0 if there is an integer between the two means (including endpoints).

Proof of sufficiency. First suppose μ_A≥μ_B and there is an integer k with μ_B≤k≤μ_A. Choose A integer coordinates in the intervals [k m_i, floor(m_i U_A)]. They are individually nonempty and their lower and upper sums bracket S: Σ k m_i ≤ S ≤ Σ floor(m_i U_A). Therefore an integer allocation with that exact sum exists (start from all lower endpoints, distribute remaining units up to upper capacities). Likewise choose B coordinates in [ceil(n_j L_B), k n_j], whose sums bracket T. All A normalized coordinates are at least k, all B at most k. Hence E(c,d)≤U_A−L_B≤H. For μ_B≥μ_A exchange labels. If nonnegative totals are imposed, k can be chosen nonnegative and the intervals give nonnegative coordinates.

If no integer lies between the means, both means belong to the same open unit interval (k,k+1). Independently choose each group within [k m_i,(k+1)m_i] and [k n_j,(k+1)n_j], respectively. Their lower/upper integer sums bracket S,T by the mean condition. All normalized coordinates belong to [k,k+1], so E≤1. This suffices whenever R≥1. In the nonnegative case k≥0.

Finally R=0. H≤0 implies U_A≤L_B≤U_B≤L_A≤U_A, so all four endpoints coincide at t, and both means are t. Any upper-extremizing integer representative has every normalized coordinate ≤t, while its weighted mean equals t. Positive capacities force every coordinate to equal t. Both groups therefore admit a common constant representative and E=0. The converse is the lower bound. This covers all integer R, including signed totals and degenerate singleton groups. It proves minimum integer radius ceil(H) without assuming simultaneous attainment of each group's own min/max extremes. No LP theorem is used.

## 3. Fractional-radius obstruction

For rational R in (0,1), separate extrema can fail to give a feasible joint representative even when H≤R. Take A with single capacity 2 and total 1, hence x=1/2 and U_A=L_A=1/2. Take B capacities (1,3) and total 2. Its min-max and max-min optima are U_B=2/3 and L_B=1/3: vectors (0,2) and (1,1), respectively. The integer first coordinate and fixed total show these bounds cannot improve (if first coordinate≤0 its second normalized coordinate≥2/3; if first coordinate≥1 then max≥1; similarly for the minimum). Thus H=1/6. Yet every B representative has an integer first normalized coordinate at distance at least 1/2 from x=1/2. Either of those two representatives attains worst cross distance 1/2. So exact optimum E*=1/2>H=1/6; even signed coordinates do not remove the obstruction. This is a distinct nonuniform-capacity phenomenon, not a contradiction of the uniform-capacity formula of the previous intake.

## 4. Complete finite criterion for arbitrary real radius

For any feasible pair, put a=min_i x_i and b=min_j y_j. Since cross bounds imply x_i≥max_j y_j−R≥μ_B−R and similarly y_j≥μ_A−R, we have a in [μ_B−R, μ_A] and b in [μ_A−R, μ_B]. Enumerate possible values a=k/m_i and b=l/n_j within those finite intervals. For each pair, test A integer intervals [ceil(m_i a), floor(m_i(b+R))] and B intervals [ceil(n_j b), floor(n_j(a+R))]. Require each interval nonempty and lower/upper sums to bracket S,T respectively. For nonnegative variant replace lower endpoints by max(0,lower); one may restrict a,b≥0. If feasible, construct by distributing integer units from lower endpoints. Every resulting A coordinate is ≥a and ≤b+R; every B coordinate is ≥b and ≤a+R. Consequently every cross difference has absolute value ≤R, whether or not minima are actually attained at a,b. Necessity uses actual minima of an arbitrary feasible pair; sufficiency uses the interval construction. This is a finite exact criterion, not a claim of strongly polynomial complexity, and does not identify generated radius with P022 intrinsic graph distance.

## 5. Actual V8 enumeration (author-side, not Lean or independent review)

Two finite checks ran in this turn. First, scale 60, sorted capacities of lengths 2 (1..5) and 3 (1..4), totals 0..15, exhaustive nonnegative integer compositions: 560 groups, 157080 unordered group pairs including diagonal. Separate-extrema H was strictly below exact rational optimum in 2698 pairs (max scaled gap 24/60); no discrepancy in ceil(H) vs ceil(E*). Second, scale 12, all sorted capacities of lengths 1,2,3 in 1..4, totals 0..7: 272 groups, 37128 unordered group pairs including diagonal, 3927588 vector-pair comparisons. 904 rational-gap pairs, zero integer-radius discrepancies, 23346 pairs with an integer between means verified E*=H, 73275 interval-decision checks at exact optimum and immediately below (scale step 1/12), zero mismatches. All nonnegative compositions are exhaustively enumerated for these totals. The proof supplies unbounded scope; neither finite scan supplies native attribution, proof-checker or independent review. The second exact integer-arithmetic V8 core actually executed:
```js
const D=12,caps=[];
for(let a=1;a<=4;a++){caps.push([a]);for(let b=a;b<=4;b++){caps.push([a,b]);for(let c=b;c<=4;c++)caps.push([a,b,c]);}}
const groups=[];
for(let m of caps)for(let S=0;S<=7;S++){
 let states=[];
 function gen(i,left,x){
  if(i===m.length-1){let v=[...x,left],w=v.map((c,j)=>c*D/m[j]);states.push({lo:Math.min(...w),hi:Math.max(...w)});return;}
  for(let c=0;c<=left;c++)gen(i+1,left-c,[...x,c]);
 }
 gen(0,S,[]);
 let L=Math.max(...states.map(x=>x.lo)),U=Math.min(...states.map(x=>x.hi));
 groups.push({m,S,M:m.reduce((a,b)=>a+b,0),states,L,U,mins:[...new Set(states.map(x=>x.lo))]});
}
function feasibleInterval(G,lo,hi){
 let sumL=0,sumU=0;for(const m of G.m){let l=Math.ceil(m*lo/D),u=Math.floor(m*hi/D);if(l>u)return false;sumL+=l;sumU+=u;}
 return sumL<=G.S&&G.S<=sumU;
}
function interval(A,B,R){
 for(const a of A.mins){
  if((a+R)*B.M<B.S*D||a*A.M>A.S*D)continue;
  for(const b of B.mins){
   if((b+R)*A.M<A.S*D||b*B.M>B.S*D)continue;
   if(feasibleInterval(A,a,b+R)&&feasibleInterval(B,b,a+R))return true;
  }
 }return false;
}
let cases=0,comparisons=0,rationalGap=0,integerGap=0,intervalChecks=0,integerSeparatedCases=0;
for(let i=0;i<groups.length;i++)for(let j=i;j<groups.length;j++){
 let A=groups[i],B=groups[j],E=Infinity;
 for(let x of A.states)for(let y of B.states){E=Math.min(E,Math.max(x.hi-y.lo,y.hi-x.lo));comparisons++}
 let H=Math.max(A.U-B.L,B.U-A.L);
 if(Math.ceil(E/D)!==Math.ceil(H/D))integerGap++;
 if(E>H)rationalGap++;
 if(E>Math.max(D,H))throw Error("R>=1 boundary");
 let k=Math.ceil(Math.min(A.S*B.M,B.S*A.M)/(A.M*B.M));
 if(k*A.M*B.M<=Math.max(A.S*B.M,B.S*A.M)){integerSeparatedCases++;if(E!==H)throw Error("integer-separated means")}
 if(!interval(A,B,E))throw Error("at E");intervalChecks++;
 if(E>0){if(interval(A,B,E-1))throw Error("below E");intervalChecks++;}cases++;
}
```
All numbers in these ranges are exact small integers when scaled; divisions for floor/ceil have denominators ≤12 or small integer means, with integer equality representable and noninteger separation far above floating roundoff. The interval test in this scan enumerates minima of all nonnegative compositions rather than all possible threshold lattice values; necessity still holds since a feasible solution's minima occur among these. Exact standalone algebra above does not depend on this enumeration.

## 6. Handoff and open scope

This extends the previous uniform-capacity integer lifting result to arbitrary nonuniform positive integer capacities for every integer radius, with precise rational-radius failure and a complete finite alternative. It addresses only existential lifting on fixed totals. It does not decide arbitrary current fine representative, all representatives, future operation horizons, or A3↔P022 metric identification. No native review, Result acceptance, Task completion, mother closure, canonical tool novelty or Foundation mutation. Formal frozen review still requires its original authorized workflow; no ordinary fresh claim of TP2-A60A8F985112CCF96B3B. No claim of contribution independence for a decisive review of this derivation. Future useful question: exploit the monotonic interval criterion to reduce fractional-radius enumeration complexity on a declared finite input, or use the integer-radius criterion at a concrete bridge interface. Do not repeat the proven theorem or the original frozen checker merely to fill time. Existing own Activity association status for this distinct portable work not yet established; preserve the true Driver identity and record association as a separate pending item.