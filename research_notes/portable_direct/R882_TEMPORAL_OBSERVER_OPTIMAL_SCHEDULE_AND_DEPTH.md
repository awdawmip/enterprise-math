# R882 - Temporal relative observer transport, optimal X6 schedules and absolute-depth recovery

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Informed portable coordinate-observer work, no formal Task/Result or native dynamics execution. Own public session recovery for EM-DIRECT-82A007, RA-708BCC309CE076D8BB599B91 reports no runs and execution_authorized=false. Original owner read r3-20261129-r881-running-read SUCCEEDED; new r3-20261129-r882-running-read SUCCEEDED with empty RUNNING filter, cursor null, as_of 2026-11-29T03:21:59.777494Z. These are read-only observations, not live write authorization.

Sources: global canonical entry pair verified at 619c9c1ea014e99a9017fcfc141ce9a91cc1d53e (same entry blobs); global P000 V4 and ACTIVE worldview; current research/continuation/portable and activity rules. Frozen scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5; definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json; definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md; definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md. R881 immutable 636308437559a2719d3bbe2f5b3d1e93f59b90e5:research_notes/portable_direct/R881_X6_SIGNED_CUT_ROBUST_OBSERVER_DECODING.md, SHA256 3c4fecaf53ea2cc1a9701d34e2e5c690f0ff1a41f7fc793d3b9624fd4442a1bf independently rechecked. No scientific repin. Reuse R880 range metric and R881 signed coarea; new results are temporal pullback and sharp measurement designs. Twenty selections are coordinate observers, only four STARs have the frozen carrier realization; do not identify these with all physical carrier charts. All tests are auxiliary exact integer combinatorics.

## 1. Exact transport and time-indexed recovery

Let x_t be six integer coordinates relative to declared Cell anchors, and suppose a known exact registration x_t(j)=x_0(pi_t(j))+b_t(j) is provided, with pi_t a bijection of six labels and b_t an integer vector. This is a hypothesis on the registration, not an assertion that native dynamics or BRC path actions have this form. For observed triple S at time t, target a_{t,S}, define Q=range(x_t|_S-a_{t,S}). Direct substitution gives Q=range((x_0(pi_t(j))-(a_{t,S}(j)-b_t(j)))_{j in S}). Thus pull back the ordered triple and subtract the known offsets from its targets. An absolute coordinate target x_t(j)=a becomes the absolute target x_0(pi_t(j))=a-b_t(j). Preserve each time, original ordered selection, registration identity, target and weight. This is an exact factor-by-factor objective correspondence and bijection between registered trajectories and x_0, not a deletion of path provenance. Reuse R881 for all the pulled-back indexed factors, including repeated factors. Noisy relative/absolute observations can be arbitrarily distributed over time; the signed cut of the pulled-back factors is the certificate.

More generally, allow x_t independent except for declared hard equations x_v-x_u=b on the time-labeled coordinate vertices (u,v may be at distinct times). Include a distinguished ground vertex g with x_g=0 for absolutes. A soft registered transition has residual |x_v-x_u-b|; a soft absolute is an edge to g. A triple factor retains its ordered target and range residual. Contract hard edges only after checking cycle consistency and recording exact potentials: in each connected component, x_v=z_C+p_v, with z_C integer and p_v the fixed integer potential; if g in C choose p_g=0, z_C=0. This is an exact bijection for the hard-constrained lattice; inconsistent hard equations imply no feasible trajectory. Shift all soft targets by those potentials. A triple may now repeat a quotient vertex, but the factor is retained; its difference seminorm range(e_C1,e_C2,e_C3) and coarea remain valid, including constant factors. Edge residual difference uses |e_C-e_D|. Thus the following proof works on the quotient without independent assumptions on the factors.

Let sigma_f=+w on good factors, -w on bad factors, zero on erasures. For a cut U of the quotient vertices define c(U)=sum sigma_f over factors meeting both sides, each indexed factor once. Include ground when anchored and consider every nontrivial cut up to complement. For any error vector e (e_g=0 when anchored), the signed metric sum is sum over integer levels l=min e,...,max e-1 of c({e>l}); each factor crosses exactly range(e_f) levels. With gamma=min c(U), R881's triangle argument gives F(y)-F(x*) >= gamma range(e)-2 eta, where eta is total true residual on good factors, including transitions and anchor factors. If gamma>0, an epsilon-optimal y has range(e)<=floor((2 eta+epsilon)/gamma); with ground, |e_v| is bounded by that same number. Hard potentials cancel in errors. In the noiseless good case gamma>0 is necessary and sufficient for uniform unique recovery (relative to global translation if ungrounded) on the unrestricted integer quotient lattice: choose a minimizing cut, its indicator error (subtract its ground component if anchored), and set bad targets to the resulting alternate trajectory's exact readouts, good targets to the truth. Objective gap equals c(U). The all-contracted singleton case has only one free global translate or a fixed grounded state and needs no cut test. This theorem does not presume that time labels, observed endpoints, or inferred registration prove the actual ordered path.

In the unweighted case define d=min number of retained factor indices crossing a nontrivial cut in the clean design, before erasures. It is exactly the minimum Hamming distance of the corresponding joint coordinate code, because a nonconstant difference has a nontrivial level cut, and the indicator attains the cut bound. Worst-case t corruptions and s erasures admit uniform unique metric recovery iff 2t+s<d (budgets are upper bounds). Sufficiency follows from gamma>=d-2t-s, necessity by choosing bad/erased factors on a minimizing cut; also the usual minimum-distance two-codeword indistinguishability argument. Independent time snapshots without cross-time registration have independent common-depth freedoms; relative observations alone cannot remove them.

## 2. Sharp relative observation schedule for X6

Let m indexed triple measurements be available after pullback, any three of six axes, unit weight, allowing repeated measurements unless stated otherwise. d_rel is the minimum crossing count over 31 complementary cut representatives of six vertices. For m<=2, d_rel=0: two triples either fail to cover all axes, or are disjoint and hence disconnected. For m>=3 the optimal value is floor(m/2). Upper bound: each singleton cut has degree of that axis, and the sum of six degrees is 3m.

Construction for m=3: a complementary pair (123,456) plus 124 connects all axes. For m=2k, k>=2, choose k complementary triple pairs with no pair type used more than floor(k/2), possible using two distinct types (for odd k, use three types, or choose distinct types for k<=10). A singleton crosses exactly one triple per pair. A two-vertex cut crosses at least one triple per pair. A three-vertex cut crosses both triples in every pair except the unique pair type equal to the cut/complement, for which neither crosses. Hence at least 2(k-floor(k/2))>=k. For m=2k+1 add any one triple. For distinct measurements with 4<=m<=20 choose distinct complementary pair types (10 available), plus an unused triple if odd. This proves the same optimal values without repeats through 20. For unbounded m, use three complementary pair types for all k>=2 by distributing occurrences as evenly as possible; k=2 uses two, k>=3 ceil(k/3)<=floor(k/2). In particular the minimum relative-only measurements for worst-case r=2t+s are 3 if r=0 and 2(r+1) if r>=1, assuming repetitions allowed, exact registration, and arbitrary available triple selections. Distinct-only feasibility requires r<=9. This is a coordinate-observer design result, not a claim that native physical rotations can realize an arbitrary prescribed schedule.

## 3. STAR-only restriction

Index the six axes by the edges of K4 and restrict pulled-back selections to the four stars (the edges incident to each vertex). Let their nonnegative integer multiplicities be w1,...,w4. A singleton axis lies in precisely two stars, and each pair of stars meets in one axis. Every nontrivial cut crosses at least two stars: if at most one crosses, the other three stars must each be monochromatic, their pairwise intersections force the same color, and their union covers all six axes, contradiction. Thus d_STAR is exactly the sum of the two smallest star multiplicities, attained by the singleton shared by those two stars. At fixed m=4q+r, 0<=r<4, the optimum is 2q+max(0,r-2). For upper bound, ordered a<=b<=c<=d: m>=a+3b and if a+b>=2q+1 then b>=q+1, so m>= (2q+1)+2(q+1)=4q+3; if a+b>=2q+2 then m>=4q+4. Balanced counts achieve the bound. This permits a comparison of the coordinate designs subject to remaining inside a fixed STAR set after pullback. If registrations rotate the stars into other selections, use the actual pulled-back set instead.

## 4. Sharp joint relative/absolute measurement cost

Now count one triple observation or one scalar absolute observation as one unit, allow repeated measurements, equal weights, exact registration, and require recovery of all six raw coordinates including common depth. Let m triples and a absolute scalar observations be used. Ground all absolute factors as edges to g. To attain minimum cut distance at least integer d>=1, the cut containing all six axes but not ground gives a>=d, and summing six singleton degrees gives 3m+a>=6d. Therefore total m+a>=ceil(8d/3). For d=1, at least four measurements are needed: each triple can reduce the number of connected components by at most two, each absolute by at most one, and the seven-vertex grounded hypergraph must be connected, requiring 2m+a>=6; a>=1 makes total <=3 impossible.

Sharp constructions (axes 1..6, repetitions allowed):
d=1: 123,456,124 plus one absolute on axis 1; connected, cost 4.
d=2: 123,456,124,356 plus two absolutes on axis 1; relative minimum cut 2 and ground cut 2, cost 6.
d=3: the two complementary pairs from d=2 plus triple E=135; one absolute on each of 2,4,6; cost 8.
d=4: three complementary pairs 123/456,124/356,134/256 plus E=135; absolutes on 2 twice, 4 once, 6 once; cost 11.

Proof for d=3,4: base complementary pairs give relative min cut d-1, all pair types distinct. A nonempty proper cut U (not containing ground) with an anchor axis contributes at least one extra. Otherwise U is a subset of E. If U is proper nonempty in E it crosses the added E; if U=E, it crosses both triples of every base pair since E is not one of those pair types, giving 2(d-1)>=d. U=all six axes has the required d absolutes. Singleton sums give equality (or the ground cut). For arbitrary d=3k, concatenate k copies of d=3; for d=3k+2 concatenate k copies of d=3 with d=2; for d=3k+1 with k>=1 use k-1 copies of d=3 and one d=4. Each component design contributes at least its own distance to every cut. Total cost meets the lower bound. Consequently the exact minimum number for full coordinate recovery is 4 for d=1, and ceil(8d/3) for d>=2. Set d=2t+s+1 for worst-case correction/erasure budgets. Measurement costs here count factors, not bytes, runtime, physical sensor cost, or information bits. No claim of distinct-only optimality for the grounded design.

## 5. Information boundary and next problem

With arbitrary unknown time transitions, no cross-time collapse is allowed; the quotient cut test must use actually supplied constraints. Even all 20 relative readouts and a known six-step signed path length at an endpoint do not fix depth: from zero, six positive distinct axis steps end at (1,1,1,1,1,1), while three +E1/-E1 pairs end at zero; both relative endpoints are zero. This is a symbolic counterexample using the frozen coordinate adjacency, not a native trajectory execution. Ordered-path ambiguity remains even with exact endpoints: +E1,+E2 vs +E2,+E1. Preserve time, ordered steps, branch identity, multiplicity, weights and provenance separately until their declared future observers factor through a certified quotient. The frozen positive-only BRC length identity can recover depth in its own restricted setting; the counterexample explains why the signed extension requires further information. Next: determine which actual typed Port/BRC transition readouts supply the hard registration or a soft edge with certified error, and which ordered-history observers admit a finite-horizon quotient. Native TRIADIC_CLOSURE_E remains open. Also study weighted measurement costs and unknown permutations (not handled by the exact-registration theorem).

## 6. Exact author calculation

Standalone JavaScript below was executed to produce the exact results. Bitmasks of all 20 distinct triples exhaust 2^20 subsets; every nontrivial six-axis cut has one of 31 complementary representatives. STAR counts exhaust [0,8]^4. Grounded designs tested d=1..100 over all 63 nonempty axis subsets. Fixed seed 8822026 checks signed coarea including ground/edge factors and exact offset/permutation pullback for 2000 cases each. All arithmetic integer and within safe integer range. No LP or native BRC executor run. The full propositions above follow from the analytic proofs; finite tests are author evidence.

```json
{
  "distinct_masks": 1048576,
  "cut_representatives": 31,
  "best": [
    0,
    0,
    0,
    1,
    2,
    2,
    3,
    3,
    4,
    4,
    5,
    5,
    6,
    6,
    7,
    7,
    8,
    8,
    9,
    9,
    10
  ],
  "opt": [
    1,
    20,
    190,
    480,
    75,
    3792,
    330,
    13980,
    780,
    26280,
    1044,
    26280,
    780,
    13980,
    330,
    3792,
    75,
    480,
    10,
    20,
    1
  ],
  "starChecks": 6561,
  "baseMargins": {
    "1": 1,
    "2": 2,
    "3": 3,
    "4": 4
  },
  "fullChecks": 100,
  "coareaChecks": 2000,
  "pullbackChecks": 2000,
  "assertion_failures": 0
}
```

```js
function experiment(){
 const T=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)T.push((1<<i)|(1<<j)|(1<<k));
 const cross=(f,u)=>(f&u)!==0&&(f&u)!==f, cuts=Array.from({length:31},(_,i)=>i+1);
 const C=cuts.map(u=>T.reduce((m,f,i)=>m+(cross(f,u)?1<<i:0),0));
 const pc=new Uint8Array(1<<20);for(let i=1;i<pc.length;i++)pc[i]=pc[i>>1]+(i&1);
 const best=Array(21).fill(-1),opt=Array(21).fill(0);
 for(let m=0;m<pc.length;m++){let d=31;for(let c of C)d=Math.min(d,pc[m&c]);let k=pc[m];if(d>best[k]){best[k]=d;opt[k]=0}if(d===best[k])opt[k]++}
 for(let m=0;m<=20;m++)if(best[m]!== (m<=2?0:Math.floor(m/2)))throw Error("optimal distinct schedule");
 const STAR=[7,25,42,52];let starChecks=0;
 for(let a=0;a<=8;a++)for(let b=0;b<=8;b++)for(let c=0;c<=8;c++)for(let d=0;d<=8;d++){let w=[a,b,c,d],actual=Math.min(...cuts.map(u=>STAR.reduce((s,f,i)=>s+(cross(f,u)?w[i]:0),0)));let v=w.slice().sort((x,y)=>x-y);if(actual!==v[0]+v[1])throw Error("star");starChecks++}
 const pairs=[7,56,11,52], base={1:{f:[7,56,11],a:[1,0,0,0,0,0]},2:{f:pairs,a:[2,0,0,0,0,0]},3:{f:[...pairs,21],a:[0,1,0,1,0,1]},4:{f:[...pairs,13,50,21],a:[0,2,0,1,0,1]}};
 const absMargin=(fs,a)=>Math.min(...Array.from({length:63},(_,i)=>i+1).map(u=>fs.filter(f=>cross(f,u)).length+a.reduce((s,v,i)=>s+(((u>>i)&1)?v:0),0)));
 let fullChecks=0,baseMargins={};
 for(let k=1;k<=4;k++)baseMargins[k]=absMargin(base[k].f,base[k].a);
 for(let d=1;d<=100;d++){let rem=d,fs=[],a=Array(6).fill(0);while(rem){let k=rem<=4?rem:3;fs.push(...base[k].f);a=a.map((v,i)=>v+base[k].a[i]);rem-=k}if(absMargin(fs,a)!==d||fs.length+a.reduce((s,v)=>s+v,0)!==(d===1?4:Math.ceil(8*d/3)))throw Error("anchor optimal");fullChecks++}
 let seed=8822026, rand=m=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%m};
 let coareaChecks=0,pullbackChecks=0;
 const range=a=>Math.max(...a)-Math.min(...a);
 for(let ncase=0;ncase<2000;ncase++){
  const e=Array.from({length:7},(_,i)=>i===6?0:rand(15)-7);
  let f=T.map(mask=>Array.from({length:6},(_,i)=>i).filter(i=>(mask>>i)&1));
  for(let i=0;i<6;i++){f.push([i,6]);f.push([i,(i+1)%6])}
  const w=f.map(()=>rand(7)-3);
  let lhs=f.reduce((s,t,i)=>s+w[i]*range(t.map(j=>e[j])),0),rhs=0;
  for(let l=Math.min(...e);l<Math.max(...e);l++)rhs+=f.reduce((s,t,i)=>s+(t.some(j=>e[j]>l)&&t.some(j=>e[j]<=l)?w[i]:0),0);
  if(lhs!==rhs)throw Error("coarea");coareaChecks++;
  const p=[0,1,2,3,4,5];for(let j=5;j>0;j--){let k=rand(j+1);[p[j],p[k]]=[p[k],p[j]]}
  const x=Array.from({length:6},()=>rand(19)-9),delta=Array.from({length:6},()=>rand(19)-9),t=Array.from({length:3},()=>rand(19)-9),S=[0,2,5];
  const y=p.map((i,j)=>x[i]+delta[j]);
  if(range(S.map((j,i)=>y[j]-t[i]))!==range(S.map((j,i)=>x[p[j]]-(t[i]-delta[j]))))throw Error("pullback");pullbackChecks++;
 }
 return {distinct_masks:pc.length,cut_representatives:31,best,opt,starChecks,baseMargins,fullChecks,coareaChecks,pullbackChecks,assertion_failures:0};
}
console.log(JSON.stringify(experiment()));
```
