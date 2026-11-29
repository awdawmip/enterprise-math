# R885 — Unknown S6 axis registration: exact depth matching and sharp local rigidity

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED.
Independent informed portable coordinate research; no formal Task claim, no physical trajectory or typed BRC runtime execution. Own recovered researcher EM-DIRECT-82A007, session MCP-ec17f2f30fb8409f8e664eb29ae6c08c, Activity RA-708BCC309CE076D8BB599B91. Account-scoped recovery metadata: runs=[], execution_authorized=false. Previous owner read r3-20261129-r884-running-read SUCCEEDED, RUNNING tasks=[], as_of 2026-11-29T05:24:08.440159Z; new request r3-20261129-r885-running-read RUNNING at check; no shared ownership changed.

Sources: global canonical entries verified at 44a79ffe0672b7039be396e0073008ed54d194f2 (both immutable blob IDs match previously read main); global P000 V4, ACTIVE worldview, applicable math/role/portable/continuation rules read. Scientific pin remains a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5, definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Generated frozen foundation startup 404; pinned constituents read. Predecessor R884 at cae7750f9d80e6d141ed613800995682d0f04c6c:research_notes/portable_direct/R884_LOCAL_SPACETIME_OBSERVER_DISTANCE_AND_TWO_DEPTH_FIBER.md read; R883 reachability reused as stated there. No external novelty claim.

## 1. Exact observation model and sorted-matching reduction

Let x be the known complete initial Cell in a fixed signed chart Z^6, M>=0 an exact count of +/-e_i primitive coordinate steps. Reachable y iff ||y-x||_1<=M and sum(y-x) congruent M mod 2 (R883). Assume one complete relative observation of y in an unknown but common S6 permutation of labels (the entire observation atlas is coherently permuted; NOT six independently permuted or unordered partial readouts). From the full relative readout one obtains the sorted min-zero multiset r=(r_1<=...<=r_6), r_1=0. The observation forgets both the common depth h=min y and the assignment of multiset values to axes. Let X=sort(x). For a fixed h, the least signed-step distance among all assignments is

 L(h)=sum_i |r_i+h-X_i|.

Proof: for a<=b and c<=d, |a-c|+|b-d| <= |a-d|+|b-c|, by monotonicity of |a-t|-|b-t| in t. Repeated inversion uncrossing sorts any assignment without increasing cost. The sorted assignment realizes the minimum. Parity of sum(y-x) is independent of the assignment and h, because the dimension is even.

Thus the exact feasible depth fiber is

 H={h in Z: L(h)<=M, sum r_i-sum x_i congruent M mod 2}.

If nonempty this is an integer interval by convexity of sum of absolute values. For any h,h' in H, 6|h-h'| <= L(h)+L(h') <=2M, so |H|<=floor(M/3)+1. This generalizes the R883 depth bound to unknown coherent S6 registration without requiring independent axis labels. In particular M<=2 implies at most one depth EVEN WHEN labels are unknown. Endpoints of H are computable by sorting the six integers X_i-r_i and solving the piecewise-linear inequalities, or by integer bisection on each side of a median. A bound for search is [min x-M,min x+M], since every feasible y has coordinatewise deviations <=M; this gives O(log(M+1)) arithmetic operations for bisection after sorting. If parity fails, H is empty. Integers may be large; bit complexity includes their input lengths.

## 2. Sharp uniform registration threshold

Write g=min_i(X_{i+1}-X_i), including zero for tied coordinates. For M>=0 and known FULL sorted endpoint multiset (including depth), the observation on the reachable endpoint set is injective for every reachable multiset iff g>=M.

Sufficiency: M=0 trivial. Otherwise g>=M>0, so x has distinct entries. For x_i<x_j and a feasible assignment with y_i>y_j, the two-coordinate movement cost satisfies |y_i-x_i|+|y_j-x_j| >= (x_j-x_i)+(y_i-y_j) >= g+1>M. Contradiction. Thus every feasible assignment is ordered along x; the sorted assignment is unique as a labeled endpoint, even if y has ties.

Necessity: if g<M, choose two closest axes with start a<=b=a+g, fix all other coordinates. Set their unordered final values to a and a+delta, where delta in {1,2} is chosen to make g+delta congruent M mod 2; delta<=M-g. Compare assignments (a,a+delta) and (a+delta,a), with movement costs |delta-g| and delta+g. Both <=M and both congruent M mod2, so both are exact-M reachable (pad with opposite unit-step pairs), distinct and have the same multiset. This also covers tied initial axes g=0.

With only the sorted RELATIVE endpoint multiset, uniform labeled endpoint recovery holds iff M<=2 and g>=M. Sufficiency combines depth uniqueness with the previous theorem. Necessity when g<M already holds even with depth. For M>=3, regardless of x, choose a three-axis subset A and construct y=x+1_A and y'=x-1_Ac, with y-y'=1_6. Both cost 3; for odd M>=3 pad by canceling pairs. For even M>=4 add the same unit step to both endpoints, giving both costs <=4 and even parity, then pad. Their relative readouts coincide even with full axis registration, but their labeled endpoints differ. No recovery from the proposed observer can remove this structural ambiguity. This uniform criterion is for endpoint identity, not rotation identity, full ordered path or branch provenance. If y has repeated values, actual permutation may still have a nontrivial stabilizer even with a unique endpoint.

## 3. Exact assignment count without enumerating 6! registrations

For a feasible h, let u_j be the distinct values of r+h and c_j their multiplicities. Put A_i(Z,T)=sum_j Z_j T^{|x_i-u_j|}. The coefficient of prod Z_j^{c_j} T^k in prod_i A_i counts distinct LABELED endpoints of movement cost k, not permutations of identical occurrences. Each term corresponds to one value choice per axis and the multidegree enforces the multiset. Sum over k<=M with k congruent M mod2, then sum over h in H (disjoint by min y). A DP on remaining histogram c and residual budget implements the same coefficient computation; O(6 r_distinct (M+1) prod_j(c_j+1)) arithmetic operations per h, with exact integer counts; use residual-budget clipping or a sparse map if M is large. This is an exact endpoint counting tool, not a claim that it beats brute-force permutations for fixed dimension six or enormous M. A separate permutation stabilizer size prod_j c_j! counts label-permutation realizations of each endpoint relative to a single supplied ordered readout; it must not be multiplied into endpoint counts. Ordered primitive words require the R883 N_M(y-x) multiplicity for each endpoint, not this unweighted coefficient. Retain each labeled endpoint, or its exact reconstruction and source, for future registered observations.

## 4. Exact finite verification

Enumerate reachable displacements independently by the signed unit-step recurrence for M=0..4. Use all sorted anchors with entries in [-2,2] (combinations with repetition), plus seven explicitly spaced anchors with g=0..6. For each anchor/M group every endpoint by sorted full multiset and sorted min-zero multiset, test the two uniform injectivity criteria, then compare each actual relative fiber's depth set against the sorted-matching test on the full necessary depth interval. Independently check the histogram DP on every 37th fiber and each of its feasible depths. All arithmetic is exact small integers. The endpoint recurrence is a coordinate-graph verification, not a native physical dynamics calculation. The proof covers unbounded integer coordinates and step counts; the finite test does not independently establish that range.

Actual output:
```json
{
  "anchors": 217,
  "steps": [
    1,
    12,
    73,
    304,
    985
  ],
  "endpointChecks": 298375,
  "fiberChecks": 42870,
  "depthCandidateChecks": 332274,
  "dpChecks": 1366,
  "uniformChecks": 2170,
  "failures": 0
}
```

Reproduction (Node.js, no packages):
```javascript
function experiment(){
  const assert=(b,m)=>{if(!b)throw Error(m)};
  const sort=a=>a.slice().sort((a,b)=>a-b);
  const sum=a=>a.reduce((s,t)=>s+t,0);
  const key=a=>a.join(",");
  const mod2=a=>((a%2)+2)%2;
  const sets=[[[0,0,0,0,0,0]]];
  for(let m=1;m<=4;m++){let s=new Map;for(const z of sets[m-1])for(let i=0;i<6;i++)for(const sign of [-1,1]){let y=z.slice();y[i]+=sign;s.set(key(y),y)}sets.push([...s.values()])}
  let anchors=[];function rec(a,lo){if(a.length===6){anchors.push(a);return}for(let v=lo;v<=2;v++)rec([...a,v],v)}rec([],-2);
  for(let g=0;g<=6;g++)anchors.push(Array.from({length:6},(_,i)=>-11+g*i));
  const count=(x,v,M)=>{let u=[],c=[];for(let a of v){if(u.length&&u[u.length-1]===a)c[c.length-1]++;else{u.push(a);c.push(1)}}let memo=new Map;
    function dp(i,b){if(b<0)return 0;if(i===6)return mod2(b)===0?1:0;const k=i+"|"+b+"|"+c.join(",");if(memo.has(k))return memo.get(k);let n=0;for(let j=0;j<u.length;j++)if(c[j]){c[j]--;n+=dp(i+1,b-Math.abs(x[i]-u[j]));c[j]++}memo.set(k,n);return n}
    return dp(0,M)
  };
  let endpointChecks=0,fiberChecks=0,depthCandidateChecks=0,dpChecks=0,uniformChecks=0;
  for(const x of anchors)for(let M=0;M<=4;M++){
    let f=new Map,full=new Map;let g=Math.min(...x.slice(1).map((v,i)=>v-x[i]));
    for(const z of sets[M]){let y=sort(x.map((v,i)=>v+z[i]));let h=y[0],r=y.map(v=>v-h),k=key(r);if(!f.has(k))f.set(k,{r,h:new Map});let d=f.get(k).h;d.set(h,(d.get(h)||0)+1);full.set(key(y),(full.get(key(y))||0)+1);endpointChecks++}
    assert([...full.values()].every(n=>n===1)===(g>=M),"full uniform");
    assert([...f.values()].every(o=>[...o.h.values()].reduce((a,b)=>a+b,0)===1)===(M<=2&&g>=M),"relative uniform");uniformChecks+=2;
    for(const {r,h} of f.values()){
      let predicted=[];for(let a=x[0]-M;a<=x[0]+M;a++){let cost=sum(r.map((v,i)=>Math.abs(v+a-x[i])));if(cost<=M&&mod2(sum(r)+6*a-sum(x)-M)===0)predicted.push(a);depthCandidateChecks++}
      assert(key(predicted)===key([...h.keys()].sort((a,b)=>a-b)),"depth equality");
      assert(h.size<=Math.floor(M/3)+1,"depth width");
      if(fiberChecks%37===0){for(const [a,n] of h){assert(count(x,r.map(v=>v+a),M)===n,"histogram DP");dpChecks++}}
      fiberChecks++;
    }
  }
  return {anchors:anchors.length,steps:sets.map(s=>s.length),endpointChecks,fiberChecks,depthCandidateChecks,dpChecks,uniformChecks,failures:0};
}
console.log(JSON.stringify(experiment(),null,2));
```

## 5. Next question

Extend from one coherent unknown S6 permutation to the actual FCC atlas S4 subgroup and/or temporally linked rotations with partial carrier readouts. Determine exactly which anchor stabilizers and relative permutation transitions can be inferred rather than assumed. A known starting Cell and a large separation of coordinate entries can guarantee labeled endpoint recovery, but the present theorem does not identify rotation history, physical time, Port/BRC runtime or TRIADIC_CLOSURE_E. Preserve all joint observers and source identities; do not conflate endpoint identity with ordered paths. No shared Task state changed.
