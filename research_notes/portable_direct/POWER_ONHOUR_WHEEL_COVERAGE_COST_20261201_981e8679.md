# POWER: exact wheel-refinement cost and coverage certification

AUTHOR_PROVED / EXACT_FINITE_CHECK_EXECUTED / UNREVIEWED / NOT_ADMITTED. External integer arithmetic/geometry; not a native X6 implementation or a claim of generic polynomial-time factoring. No assertion of priority over unsearched literature. This is independent portable work, not an official Result or a review of another author.

Mother OBJ-POWER-RESEARCH-TRANSFER-20261124. Allocated task RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129, publication TP2-A9A972EA6F62DDA7709E. Frozen source 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129_R85_AUDIT.md (blob 03c0f1d2ffb9f3503950ad3aef8f60a2b2f38d87); main reread same blob. Global knowledge main ba7c27fb0c3c197b077e636fcf4dbb516d971e4f, P000 projection checked canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; unchanged premises. Independent external model.

Author EM-ENTERPRISE-9C9163; own session MCP-de3e5bafb24f43f4a5e6285e7601676a; prior contribution EM-DIRECT-B63A06; Activity RA-629C868A22A736334628BEFA. Stable lane chatgpt-research-onhour-enterprise-math-20260923. Own recovery #7114 SUCCEEDED, no own protected claim/run or pending mutation. Exact continuation original onhour-981e8679-power-exact (#7115) observed WAITING_RESOURCE/SOURCE_LOCK_BUSY, read only, consume original receipt without replay. No Task claim or native run. Portable permission docs/PORTABLE_RESEARCH_PROTOCOL.md blob 15c4b2a909baa5042adf95818751a99a4dca84bc. Real allocation run 981e8679-ab64-8331-80fe-4fca065ca60d, worker 6adb18415ee4819092680958855e79c9, reserve f5ff0fb7657e94884e72c351c169f1f9184c4e0d, start 8c9f9b537dee8758e583d36253518aba9e3fe444. Source head pre-write c1818be437000a09f7ffde53fa7a953004cb592a. No protected run to release.

## 1. Frozen inputs consumed, not rerun
- R85 awdawmip/power@2937bc216e6ade1645d9581d783b8b1e51587604:src/power/weapons/dickson30_golden_torus_hybrid_ntt_bls_and_mobius_frustum.py, blob 678e5df77d98dead2db70112a117b23cd21ae6d2, lines 2269–2678.
- R87 awdawmip/power@30e30ac81bad6472d4cbf463bbe8813327845d57:src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py, blob f5924da0c168b0e658500a91ee748566a49904e9, lines 1524–2023.
- Wheel helper awdawmip/power@2937bc216e6ade1645d9581d783b8b1e51587604:src/power/weapons/wheel2310_star_33d_1024b_psim_v4_deg1_zeta8_and_5d_ray.py, blob 9acf7869831cc62ae0b5ed40e0159dfe79b2bc81, lines 169–225.
- Consume taskbook's existing fixed R85 examples (k5 582→1, k6 13601→208, 128-bit k6: 126 branches, 67 LLL at early success, reported poly count 69); no new verification of those runs. Already-known early-success exhaustion flag and qualitative determinant cancellation are not claimed as new. New increments below are quantitative determinant sign, exact aggregate CRT coverage/branch cost, and additional budget-unwind false-exhaustion control-flow mechanism.

## 2. Strict determinant sign under wheel-only refinement
Let W be unramified wheel modulus, R ramified hub multiplier, E_j pendant extra modulus multiplier (1 in R85), L_j inclusive contracted interval width (nonnegative), and c=4 (R85) or c=3 (R87). The frozen diagonal weights are d_j(W)=R W (floor(L_j/(2 W E_j))+c); their max lower floors are redundant for L_j>=0. For the triangular integer basis, absolute determinant is N_1 times product of these k-1 weights. Unimodular row reduction preserves it. Keep R,E_j,L_j,c and N_1 fixed, and compare W'=ell W for integer ell>=2. This is a conditional comparison, not a claim that all those quantities remain fixed in arbitrary solver reruns.

Write x_j=floor(L_j/(2 W E_j))=ell y_j+r_j, 0<=r_j<ell. The nested-floor identity gives y_j=floor(L_j/(2 ell W E_j)). Thus
d_j(ell W)-d_j(W)=R W [(ell-1)c-r_j].
It lies in [R W(c-1)(ell-1), R W c(ell-1)], strictly positive. Consequently
det_abs(W')/det_abs(W)=product_j [1+((ell-1)c-r_j)/(x_j+c)] > 1
for k>=2. This is exact integer arithmetic; no asymptotic approximation or coordinate-normalization ambiguity. The corresponding pure width term cancels the leading W factor; finite padding increases the unnormalized determinant, not decreases it. At fixed W, increasing E_j to ell E_j instead gives a diagonal ratio old/new=(x_j+c)/(y_j+c) in [1,ell), since ell(y_j+c)-(x_j+c)=(ell-1)c-r_j>0. A pendant modulus gain and a wheel gain therefore have different mechanisms. A smaller physical/normalized search region is compatible with larger raw basis determinant; it requires an explicit unit/readout transformation. No runtime ordering follows from this determinant alone.

## 3. Exact aggregate hub count under CRT refinement
For the contracted integer hub interval [L,U] and M=R W, let a_b be its distinct eligible hub residues (combine the ramified restriction with the wheel using CRT; require the coprime moduli and distinct classes). Define
h_b = max(0,floor((U-a_b)/M)-floor((L-1-a_b)/M)).
H=sum_b h_b is the exact number of hub integers in the union, not lattice polytope points and not actual divisibility checks. Each branch has consecutive t with q=a_b+M t. If a new prime ell is coprime to M and all moduli/alpha/beta (the R87 unramified condition), the wheel helper's p-residue tests exclude zero and distinct nonzero roots -gamma_j/beta_j mod ell, so s_ell=ell-1-number_of_distinct_nonzero_roots. The q-residue map p→N_1/p is a permutation of units. Each old CRT branch has exactly s_ell potential child branches, and t modulo ell selects them bijectively. For R85 beta may vanish: if beta=0 and gamma=0 mod ell all residues are excluded; if beta=0 and gamma!=0 it imposes no exclusion. Count distinct roots only from nonzero beta. If s=0 all branches disappear.

Write h_b=ell q_b+r_b (0<=r_b<ell). Each t residue appears q_b or q_b+1 times, exactly r_b of the latter. Thus for H'_b retained hub integers,
s q_b+max(0,r_b-(ell-s)) <= H'_b <= s q_b+min(s,r_b).
The number of potential branches multiplies by s while sum H'_b<=H. Actual nonempty child count can be smaller; exact child counts use the same floor formula with M'=ell M. These statements hold including empty windows and endpoint rounding. They cannot be inferred from per-branch averages without boundary remainders. Preserve residue identities and child counts, not merely the sum, for the next refinement (BRC-style observer/operation residual fidelity).

For the explicit accounting model T=C_pre+a B+v H (B number of nonempty hub classes, a and v nonnegative uniform per-branch setup and per-distinct-hub validation costs), refinement saves total cost iff v(H-H') > C'_pre-C_pre+a(B'-B). This is an exact criterion for that cost model, not a measured speedup of R85/R87. For the frozen lattice route, for each retained branch with certified reduced integer box widths n_{b,i} in traversal order (i=1..k), a valid full-search work upper bound counts at most sum_{d=0}^{k-1} product_{i=1}^d n_{b,i} prefix/leaf-slice calls and product_{i=1}^k n_{b,i} terminal point visits. Empty boxes cost only detection/setup. Across B branches, sum these bounds and include sieve/CRT, interval computation, exact LLL and coordinate transform costs for every nonempty processed branch. Each facet operation is exact integer arithmetic with operand bit sizes from the actual basis/inverse/constraints; multiply call counts by valid per-call bit costs, and use the actual certified LLL implementation cost, not an assumed constant. Exact branch cost and native measured crossover remain open. H can bound distinct hub checks only if a verified dedup layer retains all relevant states and verifies the original relations from q; it does not bound raw visits of the frozen implementation.

## 4. Additional false-exhaustion mechanism: budget unwind
R87 lines 1895–1975 (and corresponding R85 DFS) checks at entry: if slice_nodes>=budget, set exhausted_all=False and return. Nonleaf increments slice_nodes before facet pruning; after child return parent does 'if found_facs is not None or slice_nodes >= max_slice_nodes_budget: return' without setting exhausted_all=False. Therefore reaching budget in a child that returns by an empty facet intersection can bypass the entry guard on all skipped siblings. The flag can remain true even when a feasible suffix exists. This is distinct from the already-known early-success flag.

Exact abstract linear-integer counterexample to this DFS skeleton (not a generated POWER factoring input): k=3, ordered nonpivot x,y and pivot z, box x,y in {0,1}, z=0, facets y>=1 and x-y>=0; budget 2. Independent facet suffix maxima allow both root x values. Root counts 1; x=0 child counts 2, its y bounds become [1,0], so it returns by pruning. Parent returns on budget before x=1; entry guard never marks exhaustion. Yet x=1,y=1,z=0 is feasible. Explicit full enumeration yields the single feasible point. This shows the generic control-flow invariant is false. Whether a particular pinned generated lattice realizes the pattern remains a native test obligation, not a verified false negative for the known fixed instances.

Also terminal leaf loop charges hp-lp+1 to tot_poly_pts before visits, but the budget counts nonleaf nodes only; a single leaf can have arbitrarily many pivot values in the generic box, so max_slice_nodes_budget alone is not a bound on point validations. A found witness and exhaustive coverage must be distinct; early success can validate a factor without proving all candidates examined. Do not equate tot_poly_pts with number of divisibility checks.

Proposed certificate invariant: retain exact disjoint branch residues and prefix boxes; label each piece CLOSED_REJECTED (valid exclusion proof or complete checks), FOUND_WITNESS (with exact original-relation verification), or OPEN (unvisited suffix); split at a partial pivot interval using exact integer endpoints. Parent closes only when every child is closed, not from a global count; witness status separate from exhaustion. On budget unwind return OPEN for any skipped sibling or unfinished leaf suffix. Record separate counters for prefix calls, terminal intervals, point visits, and distinct hub validations. A simple safe conservative patch is mark incomplete whenever a budget exit may leave any sibling unvisited; precise closure needs explicit per-subtree return and continuation suffix. This note does not modify or execute the pinned Python solver.

## 5. Executed exact finite checks
Small exact integers or BigInt, no floating point scientific approximation. JS function body below tests determinant differences and extra-modulus ratios, CRT counts against direct integer enumeration (including empty intervals and every residue subset), and models the source's budget-unwind skeleton on the abstract linear box, then demonstrates correct closure propagation. This is independent portable arithmetic, not a native benchmark.

```javascript
function ck(x){if(!x)throw Error("assertion failed");}
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a;}
function mod(a,m){return ((a%m)+m)%m;}
let determinants=0,crtWindows=0,hubPoints=0,extraModuli=0;
for(let W=1n;W<=9n;W++)for(let E=1n;E<=4n;E++)for(let L=1n;L<=100n;L++)for(let ell of [2n,3n,5n,7n])for(let c of [3n,4n]){
 let x=L/(2n*W*E),y=L/(2n*W*ell*E),r=x%ell;
 ck(x===ell*y+r);
 let d=W*ell*(y+c)-W*(x+c);
 ck(d===W*((ell-1n)*c-r));
 ck(d>=W*(c-1n)*(ell-1n)&&d<=W*c*(ell-1n));
 let z=L/(2n*W*E*ell)+c;
 ck(x+c>=z&&x+c<ell*z);
 determinants++;extraModuli++;
}
for(let M=1;M<=6;M++)for(let ell of [2,3,5])if(gcd(M,ell)===1)for(let a=0;a<M;a++)for(let L=-3;L<=3;L++)for(let len=0;len<=10;len++){
 let U=L+len-1,lo=Math.ceil((L-a)/M),hi=Math.floor((U-a)/M),h=Math.max(0,hi-lo+1);
 ck(h===Array.from({length:len},(_,i)=>L+i).filter(q=>mod(q-a,M)===0).length);
 for(let mask=0;mask<(1<<ell);mask++){
  let R=Array.from({length:ell},(_,i)=>i).filter(i=>mask&(1<<i)),s=R.length,H=0;
  for(let t=lo;t<=hi;t++)if(R.includes(mod(t,ell)))H++;
  let q=Math.floor(h/ell),r=h%ell;
  ck(s*q+Math.max(0,r-(ell-s))<=H&&H<=s*q+Math.min(s,r));
  let explicit=Array.from({length:len},(_,i)=>L+i).filter(v=>mod(v-a,M)===0&&R.includes(mod((v-a)/M,ell))).length;
  ck(H===explicit);crtWindows++;hubPoints+=h;
 }
}
function runDfs(fixed,cap){
 let nodes=0,exhausted=true,visited=[],skipped=[],events=[];
 function dfs(depth,pre){
  if(nodes>=cap){exhausted=false;events.push(["CAP_AT_ENTRY",pre]);return false;}
  if(depth===2){visited.push([...pre,0]);return true;}
  nodes++;
  // [x,y,z] in [0,1] x [0,1] x {0}; y>=1, x-y>=0.
  let lo=depth===0?0:1,hi=depth===0?1:pre[0];
  if(lo>hi){events.push(["FACET_EMPTY",pre]);return true;}
  for(let v=lo;v<=hi;v++){
   let closed=dfs(depth+1,[...pre,v]);
   if(nodes>=cap){
    if(v<hi)skipped.push({prefix:pre,next:v+1,last:hi});
    if(fixed&&(!closed||v<hi))exhausted=false;
    return fixed?closed&&v===hi:true;
   }
   if(fixed&&!closed)return false;
  }return true;
 }
 let rootClosed=dfs(0,[]);
 return {nodes,exhausted,visited,skipped,events,rootClosed};
}
let old=runDfs(false,2),fixed=runDfs(true,2),full=runDfs(true,4);
ck(old.exhausted&&old.visited.length===0&&old.skipped.length===1);
ck(!fixed.exhausted&&!fixed.rootClosed&&full.exhausted&&full.visited.length===1&&full.visited[0].join(",")==="1,1,0");
return {determinants,extraModuli,crtWindows,hubPoints,old,fixed,full};
```

Actual output:
```json
{
  "determinants": 28800,
  "extraModuli": 28800,
  "crtWindows": 49588,
  "hubPoints": 78540,
  "old": {
    "nodes": 2,
    "exhausted": true,
    "visited": [],
    "skipped": [
      {
        "prefix": [],
        "next": 1,
        "last": 1
      }
    ],
    "events": [
      [
        "FACET_EMPTY",
        [
          0
        ]
      ]
    ],
    "rootClosed": true
  },
  "fixed": {
    "nodes": 2,
    "exhausted": false,
    "visited": [],
    "skipped": [
      {
        "prefix": [],
        "next": 1,
        "last": 1
      }
    ],
    "events": [
      [
        "FACET_EMPTY",
        [
          0
        ]
      ]
    ],
    "rootClosed": false
  },
  "full": {
    "nodes": 3,
    "exhausted": true,
    "visited": [
      [
        1,
        1,
        0
      ]
    ],
    "skipped": [],
    "events": [
      [
        "FACET_EMPTY",
        [
          0
        ]
      ]
    ],
    "rootClosed": true
  }
}
```

## Continuation
Preserve frozen sources and prior R85 fixed examples; do not re-run solely to claim a new result. Do not repeat determinant identity, exact hub count, or abstract cap counterexample. Next when allocated: (1) check original #7115 exact read outcome, compare current owner and highest source frontier; (2) if authorized, add a native regression that realizes the cap-unwind pattern on generated reduced boxes or explicitly instrument the exact DFS helper with the abstract box; implement subtree closure and pivot suffix counters under legitimate owner; (3) execute original R85/R87 fixed benchmark plus wheel-refinement comparison with actual per-branch LLL and bit-cost accounting. The present note proves scoped mathematical/structural facts only; native solver fix, actual fixed-input regression, aggregate measured complexity and independent review remain open. No formal Task Result, review, or native claim/run. Source note and readback are immutable; Activity association separately recorded.
