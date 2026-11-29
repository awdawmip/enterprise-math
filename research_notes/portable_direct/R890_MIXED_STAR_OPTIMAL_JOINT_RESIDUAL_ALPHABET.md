# R890 — Exact optimal joint residual alphabet for mixed STAR observations

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED.
Researcher EM-DIRECT-82A007 / TASK_RESEARCH; own session recovery returned registration SUCCEEDED, no runs, execution_authorized=false. RA-708BCC309CE076D8BB599B91. Independent informed portable continuation, no shared task mutation. R889 owner request r3-20261129-r889-running-read SUCCEEDED (2026-11-29T10:23:48.577796Z snapshot, RUNNING filter empty; not live authority); current r3-20261129-r890-running-read observed RUNNING/NATIVE_RUNNER, original ID retained.

Sources: global canonical entries at d4ff0ce94ddf54dd2b1930162fcf8d3afceca910, global P000 V4 and ACTIVE worldview. EM current control 97a74126cae3340e4d6ce5a2b92b02c42bfbba22, continuation, portable and research method. Frozen scientific input a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5, definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Predecessor 00ca8fed26f396f45a8fe9b87f14db60c2b65bc4:research_notes/portable_direct/R889_K4_MIXED_FRAME_CONGRUENCE_AND_SHARP_MODULAR_DEPTH.md. Reuse R883 signed N-BRC endpoint reachability and R889 two-candidate decoder and exact collision lattice. No native hardware/typed BRC run or side-channel availability established.

## 1. Problem and exact answer
Edge order AB,AC,AD,BC,BD,CD. Ordered min-zero STARs A,B; unordered sign-preserving min-zero STARs C,D, STAR identity known. Write R(y) for this four-report tuple. Given x and exact M, y is reachable iff ||y-x||_1 <= M and sum(y-x)=M mod 2. Seek the smallest alphabet for a deterministic extra symbol E_M(y), computable without x, such that (R(y), E_M(y)) uniquely identifies y for every initial x and every reachable y. Decoder knows x,M, hence parity of sum y; encoder may compute report and parity from y. This is a joint, report-dependent channel, not CD-only modulation, and not a code for the ordered word. No measurement errors assumed.

Let D=floor(M/3). Let L=0 for M<3; otherwise
 L= floor((2M-6)/6) + floor((2M-6)/4) + 1 for 3<=M<15,
 L=2D+1 for M>=15.
Then the exact minimum alphabet size is
 C(M)=max(D+1,min(2(D+1),L+1)).
Thus at M=14 the optimal alphabet is 10, versus R889's minimal 15 for CD-only moduli. At M=6 it is 4, giving 2 fixed bits. For M>=15, C=2(floor(M/3)+1), so the channel supports unbounded step horizons by growing its alphabet linearly, unlike a CD-only absolute observation (horizon 14). This is endpoint recovery for the stated auxiliary observation, not physical time or a claim about available native carrier interfaces.

## 2. Graph of distinguishability, reduction to two integer chains
R889's exact local decoder reconstructs five visible offsets r_i with r_AB=0 and at most two possible omitted offsets t, by matching two visible values to each C,D unordered triple and intersecting the possibilities. Consequently every report fiber is a union of at most two lines y(H,t)=(r_1+H,...,r_5+H,t+H), H integer. If two offsets are present, distinct t differ by three times a nonzero integer (R889); restricting to sum parity leaves either a single line or two lines with t_1-t_0=6k, k>=1. Parity is constant on each line since 6H is even. The decoder's known parity allows independent reuse of the same alphabet across parity classes. Reports also reuse the alphabet.

Two distinct integer endpoints of equal sum parity are simultaneously reachable at exact M from some common anchor iff their L1 distance <=2M. Necessity is triangle inequality. For sufficiency distance=2r is even; choose an integer midpoint on a shortest coordinate path, distances r each. If M-r is even, pad each path by canceling pairs. If M-r is odd, translate the anchor by one unit: each distance changes by +1 or -1 and hence has the required parity and is <=r+1<=M. Pad again. This justifies edges even when their witnessing anchors differ; the encoder is anchor-independent, so it must assign different symbols to every adjacent pair.

On each line two depths are adjacent iff 1<=|H'-H|<=D. Across the lower t_0 and upper t_1 lines they are adjacent iff
 5|h|+|h+6k| <= 2M, h=H_upper-H_lower.
This is an integer interval I_k=[l,u] when 6k<=2M, empty otherwise. Direct piecewise solution gives u=floor((2M-6k)/6) and
 -l = floor((2M+6k)/6) if 30k<=2M,
 -l = floor((2M-6k)/4) if 6k<=2M<30k.
For 30k<=2M its cardinality is 2D+1. For larger k with nonempty interval the two floors in the latter case are nonincreasing in k, and length never exceeds 2D+1 (substitute 2M<30k or use the diameter bound in h: 6|h-h'| <=2M+2M). Thus maximal cardinality is attained at k=1: if M>=15 length 2D+1, otherwise the stated L. For the diameter argument, two cross differences correspond to vectors (h,...,h,h+6k) with norm <=2M; subtract to obtain 6|h-h'|<=4M; this alone gives a possibly weaker bound when M mod 3=2, but the piecewise floors yield the exact 2D+1 bound: in the latter case -l <= floor((2M+6k)/6)=D+k and u=D-k. Empty intervals have length zero.

## 3. Exact coloring and matching lower bound
For a fixed parity-report fiber, let L_k=|I_k| (zero for one line or no cross edges). Put c=max(D+1,min(2(D+1),L_k+1)). If c=2(D+1), color line j by j(D+1)+(H mod (D+1)), j=0,1. Otherwise c>=D+1 and c>L_k. Color lower line H mod c, upper line (H-delta) mod c with delta=l-1 when interval exists; delta=0 otherwise. The interval is consecutive and has fewer than c integers, so none is congruent to l-1 modulo c. Thus equal colors never occur across a cross edge, nor on any intraline edge. This yields an explicit proper coloring using c<=C(M) symbols, and uniform C(M) works with the same rule (using disjoint palettes whenever C=2(D+1)). For a single line H mod C suffices.

Lower bound: D+1 consecutive depths are a clique. When c>D+1, choose a,b positive <=D+1 with a+b=c. Take lower depths 0,...,a-1 and upper depths l+a-1,...,l+a+b-2. All cross differences range from l to l+c-2<=u; within either line differences are <=D. Hence these c vertices form a clique. This proves exact chromatic number per fiber; no nonlinear anchor-independent encoding, even one depending on the full report, can use fewer colors. To attain global maximum use the actual integer report of z=(0,4,4,2,2,0), whose second line begins z'=(0,4,4,2,2,6). Both have equal parity and A,B agree; C,D see unordered normalized triples (0,2,4) on both. Hence k=1 is realized and the maximal clique exists. For M<3 the one-line clique suffices.

The color is derived from the endpoint, its own report, its parity and M, not from anchor. Every pair in a clique has some common anchor, not necessarily one anchor for all clique vertices. Thus this lower bound is deliberately for a universal anchor-independent encoder; an anchor-dependent encoder may need fewer symbols.

## 4. Exact decoding and scope
Compute candidate offsets t as in R889, restrict to sum parity determined by x,M. Each surviving line is intersected with sum_i |r_i+H-x_i| (including t at CD) <=M, a convex integer interval of width <=D. The extra symbol selects at most one congruence class on each line; at most one integer of that class lies in the interval, since modulus >=D+1. In the disjoint-palette case one line is selected first. In the shared-palette case at most two candidates are recovered; the cross-edge proof implies at most one is reachable. Time for two convex interval solves and modular inversion of the color (a shift, not a general integer search) is polynomial in integer bit lengths. Do not erase local frame witnesses, branch/word history or other future-relevant decorations. The side channel itself is report-dependent and has not been established as a native Port observable. R889 CD-only theorem remains valid at its narrower channel scope.

## 5. Actual exact validation
The following standalone JS was executed on exact small integers: all M=0..100; k=1..floor(2M/6)+2; direct enumeration of every possible cross offset in [-2M-1,2M+1], interval and maximum-length comparison, color constraints and actual report-clique witnesses. Bound on omitted h follows from 5|h|<=2M; larger k cannot contribute because 5|h|+|h+6k|>=6k. Also compare all pairs of 42 explicit endpoints in the two-line witness for M=0..14. This is author-side auxiliary combinatorics, not native physics or independent review.
```json
{
  "horizons": 101,
  "intervalChecks": 1852,
  "offsetChecks": 490400,
  "colorChecks": 83905,
  "cliquePairs": 77989,
  "actualReportPairs": 12915,
  "table": [
    [
      0,
      0,
      0,
      1
    ],
    [
      1,
      0,
      0,
      1
    ],
    [
      2,
      0,
      0,
      1
    ],
    [
      3,
      1,
      1,
      2
    ],
    [
      4,
      1,
      1,
      2
    ],
    [
      5,
      1,
      2,
      3
    ],
    [
      6,
      2,
      3,
      4
    ],
    [
      7,
      2,
      4,
      5
    ],
    [
      8,
      2,
      4,
      5
    ],
    [
      9,
      3,
      6,
      7
    ],
    [
      10,
      3,
      6,
      7
    ],
    [
      11,
      3,
      7,
      8
    ],
    [
      12,
      4,
      8,
      9
    ],
    [
      13,
      4,
      9,
      10
    ],
    [
      14,
      4,
      9,
      10
    ],
    [
      15,
      5,
      11,
      12
    ],
    [
      16,
      5,
      11,
      12
    ],
    [
      17,
      5,
      11,
      12
    ],
    [
      18,
      6,
      13,
      14
    ],
    [
      19,
      6,
      13,
      14
    ],
    [
      20,
      6,
      13,
      14
    ]
  ]
}
```
```javascript
function verify(){
 const mod=(a,c)=>((a%c)+c)%c, ok=(p,s)=>{if(!p)throw Error(s)}, mass=(h,k)=>5*Math.abs(h)+Math.abs(h+6*k);
 const bounds=(M,k)=>{if(6*k>2*M)return null;return [-Math.floor((2*M>=30*k?2*M+6*k:2*M-6*k)/(2*M>=30*k?6:4)),Math.floor((2*M-6*k)/6)]};
 const count=(M)=>{const D=Math.floor(M/3),B=bounds(M,1);return Math.max(D+1,Math.min(2*(D+1),B?B[1]-B[0]+2:0))};
 const U=a=>{let t=[...a].sort((a,b)=>a-b);return t.map(v=>v-t[0])};
 const report=y=>JSON.stringify([y.slice(0,5).map(v=>v-y[0]),U([y[1],y[3],y[5]]),U([y[2],y[4],y[5]])]);
 let counts={horizons:0,intervalChecks:0,offsetChecks:0,colorChecks:0,cliquePairs:0,actualReportPairs:0,table:[]};
 for(let M=0;M<=100;M++){
  const D=Math.floor(M/3),C=count(M);let max=0;
  for(let k=1;k<=Math.floor(2*M/6)+2;k++){
   const B=bounds(M,k), hs=[];for(let h=-2*M-1;h<=2*M+1;h++){if(mass(h,k)<=2*M)hs.push(h);counts.offsetChecks++}
   ok((!B&&hs.length===0)||(B&&hs.length===B[1]-B[0]+1&&hs[0]===B[0]&&hs[hs.length-1]===B[1]),"interval");
   const L=hs.length;max=Math.max(max,L);counts.intervalChecks++;
   for(let h of hs){if(C===2*(D+1))ok(true,"disjoint palettes");else {const delta=B[0]-1;ok(mod(h-delta,C)!==0,"shared palette cross collision")}counts.colorChecks++}
   for(let h=1;h<=D;h++){ok(h%C!==0&&h%(D+1)!==0,"intraline");counts.colorChecks++}
  }
  const B=bounds(M,1),L=B?B[1]-B[0]+1:0;ok(max===L,"max interval");
  if(C>D+1){
   const a=Math.min(D+1,C-1),b=C-a,start=B[0]+a-1,pts=[];
   for(let i=0;i<a;i++)pts.push([i,0]);for(let i=0;i<b;i++)pts.push([start+i,1]);
   ok(a<=D+1&&b<=D+1&&pts.length===C,"clique size");
   const z=[0,4,4,2,2,0];let ys=pts.map(([h,k])=>z.map((v,i)=>v+h+(i===5?6*k:0)));
   ok(ys.every(y=>report(y)===report(ys[0])&&y.reduce((s,v)=>s+v,0)%2===0),"real fiber");
   for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++){
    const dist=ys[i].reduce((s,v,k)=>s+Math.abs(v-ys[j][k]),0);ok(dist<=2*M&&dist>0&&dist%2===0,"clique pair");counts.cliquePairs++;
   }
  }else {for(let i=0;i<C;i++)for(let j=i+1;j<C;j++){ok(6*(j-i)<=2*M,"one line clique");counts.cliquePairs++}}
  if(M<=14){
   let z=[0,4,4,2,2,0],ys=[];for(let b=0;b<=1;b++)for(let h=-10;h<=10;h++){let y=z.map((v,i)=>v+h+(i===5?6*b:0));let color=C===2*(D+1)?b*(D+1)+mod(h,D+1):mod(h-(b&&B?B[0]-1:0),C);ys.push({y,color})}
   for(let i=0;i<ys.length;i++)for(let j=i+1;j<ys.length;j++){let d=ys[i].y.reduce((s,v,k)=>s+Math.abs(v-ys[j].y[k]),0);ok(report(ys[i].y)===report(ys[j].y),"report equality");if(d<=2*M)ok(ys[i].color!==ys[j].color,"actual color");counts.actualReportPairs++}
  }
  counts.horizons++;if(M<=20)counts.table.push([M,D,L,C]);
 }
 return counts;
}
console.log(JSON.stringify(verify(),null,2));
```

## 6. Next question
Determine optimal extra alphabet when the encoder is allowed to know x (maximum actual fiber within one exact-step ball), and then investigate joint robust coding for contaminated STAR or extra-symbol channels. Check the actual typed Port/BRC readout semantics before claiming native realization. TRIADIC_CLOSURE_E and physical time correspondence remain open.
