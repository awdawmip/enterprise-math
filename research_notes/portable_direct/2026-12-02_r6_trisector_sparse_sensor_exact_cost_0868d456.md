# Native trisector: exact sparse-sensor identification costs for one- and two-hit residue fibres
Date: 2026-12-02. Mother: NATIVE_TRISECTOR_FOUNDATION_GENERATIVITY.
Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322; independent informed PORTABLE research; no native CLAIM, Result, review, or Foundation mutation. AUTHOR_ANALYTIC_PROOF / EXACT_ABSTRACT_GRAPH_AUTHOR_CHECK / PARTIAL / NOT_REVIEWED.

## Frozen inputs and attribution

- Immutable publication TP2-40E602603558313A7D41 at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-NATIVE-TRISECTOR-INVARIANT-READOUT-FOUNDATION-DERIVATION-INTEGRATION-AUDIT/TP2-40E602603558313A7D41.json (blob c8da66d06fcbe7b1eef8bfcd3a47854a6a6a49fd).
- Original author EM-NTIRF-4E5B74; frozen return 56f5bcb4cd38db2928b27c4395c4fcc1fd1efa26:research_returns/NATIVE_TRISECTOR_INVARIANT_READOUT_FOUNDATION_DERIVATION_INTEGRATION_AUDIT_RETURN_20260827.md (blob 826728048eb6c28ea697c7d0a8bf016708d8cfaf). On r>=2, Z(r)=1+(3r^2+(r mod 2))/2. Prior orbit torsor, scalar derivation, q=5 breaker, capacity envelope, and closure chain are credited, not reproved.
- eac090c760ece344b7319be6cca097b997a3be4b:research_notes/portable_direct/2026-12-02_r2_trisector_residue_fibre_gap_7a61bb1a.md (blob 6b882b3b3cf35f2f9eb78daf14b00ab893181dfe) gives all-prime fibre counts, gap formula and distinction of fixed zero versus all-target envelope.
- 80a52099525b7be61bed218eef13b42f8eabb40b:research_notes/driver/2026-12-02_portfolio_e37119_rotation5/trisector.md (blob d09413eab7021be5abbdaf09ff1a08d7f35f8795) proves q=5 three fixed taps suffice for five labels; four for ten phases; minimum consecutive window five for the fixed zero sensor. General nonempty fibre has minimal period 2q; 2q-1 consecutive observations suffice for all-phase recovery. This prior work is reused. The present question concerns sharp cost for sparse target sensors on the *same* frozen quotient word, not a change of the original zero sensor.
- P000 unchanged; three-axis historical arithmetic slice is not a native plane or full X6. The current heartbeat BRC-only contract and portable scope are respected: proof is about an abstract finite cyclic binary query interface; no new classical native/reference computation, pi expansion, native update, BRC execution, or physical residual attribution. Realization of the sensor, time, memory and shell stepping is still a separate problem.

## 1. Query semantics and general lower bounds

For prime q>=5, write N=2q, F_h={r mod N: Z(r)=h mod q}. Use sufficiently large r>=2; no extrapolation to exceptional initial shells. The unknown state is the *full phase* s in Z/N. An observation at chosen offset t is b_h(s+t)=1_{F_h}(s+t), equivalent to membership of s in F_h-t. Fix h throughout. Three distinct costs are studied: (i) fixed nonadaptive arbitrary-offset sample count, (ii) adaptive arbitrary-offset worst-case query count, (iii) shortest consecutive readout length. The abstract query model permits any future residue offset (wait one or more periods if needed); adaptive query counts are not elapsed shell counts. No access to Z(s) itself is assumed. Empty F gives no identification. The preceding source proves nonempty F has no nonzero stabilizer.

Let k=|F|. Every query selects exactly k of N states. Along the all-negative branch, after m queries at least N-mk states remain. Thus m_ad>=ceil((N-1)/k). For fixed nonadaptive m, codewords for all N phases must be distinct. There is at most one weight-zero word and at most m weight-one words. Total weight is exactly mk. Hence mk>=2(N-1)-m, giving m_nonad>=ceil(2(N-1)/(k+1)); also m_nonad>=m_ad and >=ceil(log_2 N). These are lower bounds, not exact for k=3,4.

For consecutive offsets 0,...,L-1, the exact minimum is max_{e!=0} G(F symmetric_difference (F+e)), where G(D) is the largest cyclic distance between consecutive elements of nonempty D. Proof: phases s,s+e agree throughout a window iff a length-L consecutive block of residues avoids the symmetric difference (up to a shift or replacing e by -e). The largest avoiding block has length G(D)-1. Since all phases are possible, there is a collision exactly when at least one such block has length >=L. All differences are nonempty under the minimal-period condition.

## 2. One-hit targets: exact costs

If k=1, every query tests one phase. At least N-1 queries are necessary by the all-negative branch, and testing any N-1 distinct phases is sufficient. Consecutive offsets also test distinct singleton phases, so the exact adaptive, nonadaptive and consecutive cost is N-1. This is the worst possible sparse case and explains why the general 2q-1 guarantee cannot be uniformly improved for all nonempty targets.

## 3. Two-hit targets: reduction to two odd cycles

The frozen quadratic branches for even and odd indices have distinct ramification target values (1 and 1+1/2 mod q). Each branch contributes 0,1 or 2 roots; they cannot both contribute 1 at the same target. Thus k=2 forces two distinct roots in one parity branch and none in the other. The two hit positions differ by an even nonzero residue d modulo 2q, with gcd(d,2q)=2 and additive order q. Conversely the following proof applies to any two-hit sensor with that difference order. Translation or sign reversal of F changes none of the costs.

Each possible query is an edge joining the two phases in F-t. These edges form a graph consisting of two disjoint cycles of length q, one for each parity, with step d. The queries are all 2q edges, and each phase returns precisely the incidence bits of the edges selected by the observer. This is a lossless representation of the full query family; not a native geometric embedding.

The exact optimal costs for k=2 are:

  A(q)=q,
  M(q)=ceil(2q/3)+ceil(2(q-1)/3).

### Adaptive proof
The all-negative lower bound gives ceil((2q-1)/2)=q. In each odd cycle take a maximum matching of (q-1)/2 disjoint edges, leaving one isolated vertex. Probe the q-1 matching edges in any fixed order until a positive result. If positive, exactly the two endpoints remain possible; one further edge incident to only one of the endpoints separates them (q>=5). If every matching query is negative, exactly two phases remain, one per cycle; one edge incident to one of them separates them. Worst case q queries, attaining the bound. Future-time implementation may schedule the fixed matching offsets in ascending order and the final discriminating offset in the next period; the theorem is query-count optimality, not latency optimality.

### Nonadaptive proof
Fix a subset of the edges of the two cycles, retain all N vertices. Each vertex has the incidence set of the chosen edges as its binary signature. Distinct vertices have equal signatures only if both are isolated (empty), or if they form a component that consists of exactly one selected edge (their singleton signatures are that same edge). Indeed, a common nonempty edge label forces the vertices to be its two endpoints, and any other edge incident to one separates them. Therefore identification is equivalent to at most one isolated vertex globally and no two-vertex selected component.

A cycle with u covered vertices and no two-vertex components has connected covered components of size at least three. They are paths, or a single full cycle. There are at most floor(u/3) covered components, hence at least u-floor(u/3)=ceil(2u/3) selected edges (a full cycle only increases the edge count). At least one parity cycle must cover q vertices and the other at least q-1. Summing gives M(q) as a lower bound. It is attained by leaving one isolated vertex in one parity cycle and partitioning the remaining q-1 consecutive vertices into floor((q-1)/3) consecutive blocks of length at least three, choosing the path edges inside each. Partition all q vertices of the other cycle in the same way. Such block partitions exist for every u>=4 by taking blocks of three and absorbing a remainder of one or two into a block. Distinct signatures follow from the criterion. No enumeration is required.

Note the extra parity constraint: at q=5 the total-incidence lower bound is 6 but the exact answer is 7. It is therefore not safe to discard the two-cycle decomposition when compressing the observer. This is a concrete residual-fidelity statement, not an attribution of native physical residual.

## 4. Two-hit targets: exact consecutive latency

Normalize F={0,d} with d even and 2<=d<=q-1 (use the shorter cyclic separation, q odd). Then

  L(q,d)=max(2q-d-1, 2d).

Proof: for nonzero e equal to d or -d, the two translates overlap in one point; their symmetric difference has two points separated by 2d, giving largest cyclic distance max(2d,N-2d). For every other nonzero e the translates are disjoint, and the symmetric difference contains F. Adding the other two points can only shorten the largest gap N-d of F. Equality with N-d would require both added points to lie inside the complementary short arc of length d; since their mutual shorter distance is d, they would have to be its two endpoints, contradicting disjointness. Thus the maximum is at most N-d-1. The shift e=1, which is nonoverlapping since d is even >=2, gives points 0,1,d,d+1 and a gap N-d-1, attaining it. Since N-2d<=N-d-1, the general consecutive-window criterion gives L(q,d). This establishes exact latency in consecutive shell index, conditional on the abstract stepping interface. In the frozen q=5 table, target h=2 has F={2,8}, d=4, L=8; target h=3 has F={1,9}, d=2, L=7. Both have A=5 and M=7. The fixed zero sensor has k=4 and remains governed by the previous five-consecutive-readout result; do not replace it with the two-hit theorem.

## 5. Scope and exact finite abstract verification

This is an author proof on an abstract combinatorial query model. The finite cross-check used no native state or BRC numerical computation: it enumerated subsets of edges of disjoint cycles and exact bitmask decision-tree costs, plus abstract symmetric-difference gaps. Observed 2026-12-02T11:54:16.938Z to 11:54:17.672Z.
q=5: 1024 subsets, M=7, 50 minimizing subsets, A=5, 278 DP states.
q=7: 16384 subsets, M=9, 98 minimizing subsets, A=7, 2586 DP states.
q=9 (abstract graph only, not a prime-field claim): 262144 subsets, M=12, 171 minimizing subsets, A=9, 24945 DP states.
119 pairs (q,d) checked for odd q=5,7,...,31 and even 2<=d<q; all match consecutive gap formula. The proof is universal on its specified domain; tests do not extend the frozen prime-field law to composite q.

Reproduction JS (abstract graph proof check, no external/native reference calculation):
```js
let rows=[];
for(const q of [5,7,9]){
 const n=2*q,edge=Array.from({length:n},(_,i)=>[i,(i%q===q-1?i-q+1:i+1)]);
 let best=n+1,solutions=0;
 for(let mask=0;mask<2**n;mask++){
  let c=0;for(let j=mask;j;j&=j-1)c++;if(c>best)continue;
  let sig=Array(n).fill(0);
  for(let j=0;j<n;j++)if(mask&(1<<j)){let [a,b]=edge[j];sig[a]|=1<<j;sig[b]|=1<<j}
  if(new Set(sig).size===n){if(c<best){best=c;solutions=0}solutions++}
 }
 const es=edge.map(([a,b])=>(1<<a)|(1<<b));let memo=new Map();
 function opt(mask){
  if((mask&(mask-1))===0)return 0;if(memo.has(mask))return memo.get(mask);
  let ans=n+1;
  for(const em of es){let y=mask&em,z=mask&~em;if(y&&z)ans=Math.min(ans,1+Math.max(opt(y),opt(z)))}
  memo.set(mask,ans);return ans;
 }
 let a=opt((1<<n)-1),expected=Math.ceil(2*q/3)+Math.ceil(2*(q-1)/3);
 if(best!==expected||a!==q)throw Error("mismatch");
 rows.push({q,n,nonadaptive:best,minimizers:solutions,adaptive:a,subsets:2**n,dp_states:memo.size});
}
let windows=0;
for(let q=5;q<=31;q+=2)for(let d=2;d<q;d+=2){
 let n=2*q,F=new Set([0,d]),max=0;
 for(let e=1;e<n;e++){
  let G=new Set([e,(e+d)%n]);
  let D=Array.from({length:n},(_,x)=>x).filter(x=>F.has(x)!==G.has(x));
  if(D.length===0)throw Error("period");
  let gap=Math.max(...D.map((x,i)=>(i+1<D.length?D[i+1]:D[0]+n)-x));
  max=Math.max(max,gap);
 }
 if(max!==Math.max(n-d-1,2*d))throw Error("window mismatch");windows++;
}
console.log({rows,windows});
```

## 6. Continuation

New: exact sample/latency theorem for all one- and two-hit fibres, general sparse lower bounds and exact symmetric-difference consecutive criterion. It separates information-theoretic sample cost from time and preserves the parity graph, which total hit count alone does not capture. No claim of literature novelty; this proof uses elementary graph incidence and decision-tree arguments. This is not a new Foundation admission or proof that arbitrary target sensors or shell stepping exist natively. Next: characterize sharp costs of the k=3,4 fibres, especially the original q=5 zero target and larger q fixed-zero fibres; separately derive a typed native shell-advance/observation-memory interface that implements the actual observer, with BRC provenance and verified mapping before any physical interpretation. Retain original reviewer-only publication scope.

Control evidence: own session recovery r6-0868d456-recovery found original registration, no native runs/uploads or pending mutation; active-owner list r6-0868d456-leased SUCCEEDED, fixed snapshot INV-01b17761278ea684840a31b138a45d06, as of 2026-12-02T11:52:16.557208Z, 552 tasks, no LEASED rows. No owner was acquired or modified. Reserve 10569a052f34b33dc499dc8e4d71694c0aab9fc6 and start 80a52099525b7be61bed218eef13b42f8eabb40b were verified at immutable commits.
