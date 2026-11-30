# EC49 — Exact residual implication cells: width-free polynomial verification at every fixed integer radius

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut observer, not native physical attribution. Informed portable TASK research; no shared CLAIM or verified own research ID. This is an algorithmic strengthening of the exact predecessor ebd8bd871d13ebb9e9816e286f2a2a47ce00ba36:research_notes/portable_direct/EC49_RADIUS_ONE_LIVE_ANTICHAIN_DICHOTOMY.md (read in full), especially its section 3 and concrete next question. Preserve frozen seed 20261128, 350 models, 1002 positions and trajectories; not replayed. Historical native frontier 25<=M14<=27, next 2046; no new native BRC operation. The residual implication closure is used as an observer-scoped sufficient coordinate, not a native spatial model.

Normative snapshots: global main 69393b69b91bdba6e9992b633a780500b31a20e3, exact bootstrap and manual blobs matched current main read, global P000 startup projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview and its machine contract, research/task/informed entries, math/code/journal and output policy. EM main defeef1e68b9ba84fb42f1f2057aeafda8c02dda, continuation and portable rules, research method, Source P000, joint observer, heartbeat and residual constraints. Control original r4-20261130-1930Z-leased SUCCEEDED, 552 total, no LEASED entries, snapshot as of 2026-11-30T19:30:50.454081Z, final receipt observed 19:32:10.429138Z. Exact topic r4-20261130-1930Z-ec49 SUCCEEDED with NO_CANONICAL_PUBLICATION_DIRECTORY at same pinned Source 19:30:12.413743Z. Read-only Sites subject authenticated but no own research capability bound in this turn. No shared mutation, activity association and canonical integration remain pending.

## 1. Theorem and scope

Let H be any finite directed network with nonnegative integer capacities, and C any finite directed network with nonnegative rational capacities. They have common free terminal set P, distinct fixed source and sink, and arbitrary independent hidden vertices. Define h(U) and K(U) as the projected minimum cut capacities subject to terminal source side U, minus their respective unconstrained minimum cut baselines. For an integer r>=0, T_r retains values <=r exactly and maps larger values to TOP. Then deciding whether T_r(h(U))=T_r(K(U)) for every U subset P takes
O((r+1)[(m+1)^r(p+1)^(2r)+(p+1)^(2r+2)] poly(L))
where p=|P|, m is the number of positive arcs in one normalized reference residual network, L is total binary input length. The polynomial multiplier has degree independent of r and contains max-flow, graph reachability and rational exact arithmetic. No bound on joint treewidth, hidden vertices or candidate denominator is needed. In particular r=1 is polynomial without treewidth; every fixed r is polynomial (XP parameterized by r). This is not an FPT(r) assertion. The previous FPT(r,w) and explicit-mask representation lower bound are not contradicted.

## 2. Normalize by maximum flow

Compute separate exact maximum flows of H and C. Let RH and RC be the resulting directed positive residual capacity networks. For any s-containing, t-excluding raw cut X, its residual outgoing capacity equals the original outgoing cut capacity minus the maximum flow value (net flow across the cut equals the flow value). Thus normalized projected functions equal the projected residual cuts. RH has integral capacities, RC rational. Parallel residual arcs may be aggregated; all arguments apply to that representation. In C one may multiply capacities by the common denominator D (product suffices), so all exact cut comparisons are integer comparisons against Dj; bit length is polynomial in L. The original normalization is fixed before adding any constraints; never renormalize after adding constraints.

## 3. Implication languages and exact projection

A hard directed implication u->v means u in X implies v in X. Fixed s=1,t=0; pinning u to 1 or 0 is an implication s->u or u->t. A system of implications is feasible iff t is not reachable from s. Its projection to any distinguished set containing s,t is exactly the restriction of the reachability implication relation to that set: necessity by closure; sufficiency by taking the reachability closure of s and all prescribed included distinguished vertices. The closure excludes t and every prescribed excluded distinguished vertex iff the restricted implications hold. This is joint, not marginal, projection.

For a feasible cell I, implication u->v is entailed iff pinning u=1,v=0 makes I inconsistent, equivalently s reaches v OR u reaches t OR u reaches v (s reaches t is already excluded). This handles vacuous implications and constant bits; raw equality of reachability matrices is not required.

Implement hard implications in an ordinary mincut with capacity M=1+sum of all original finite residual capacities (scaled integers for C). Since the cell is feasible, a hard-constraint-free cut of cost <M exists. Thus every minimizing cut respects all constraints. Its minimum is the exact minimum over the cell and the residual reachability language after the constrained maximum flow projects precisely the minimizing assignments. Hard arcs do not change the score of feasible cuts.

## 4. Low-cost crossing cells

For j>=0 enumerate all subsets S of positive reference residual arcs whose capacity sum is exactly j. Since every positive capacity is an integer >=1, |S|<=j and there are at most (m+1)^j such subsets (for j=0 only empty S). Force tail=1 and head=0 for each chosen arc, and impose the no-crossing implication on every other positive arc. Call this implication system I_S.

Every satisfying reference cut crosses exactly S and has residual cost j. Conversely every raw reference cut of cost j determines one such cell. The union of projections of these cells contains all h=j states, but may also contain h<j states because hidden variables may admit a cheaper cut. Therefore this union alone is not an exact reference energy class. We now remove that ambiguity without enumerating the complement of the union.

## 5. High-cost flow-pin witnesses

For disjoint A,B subset P let H(A,B) be the minimum cut of RH with A forced included and B forced excluded. For every integer k>=0:
h(U)>=k iff there exist A subset U, B subset P\\U, |A|<=k, |B|<=k, and H(A,B)>=k.

Reverse direction is immediate by restricting the allowed cuts. Forward: constrain all ports according to U by hard integral arcs from s or to t. By integral max-flow/min-cut, if h(U)>=k, take k unit paths in a decomposition of an integral flow of value at least k (extract only k units). Paths can be made simple; artificial pin arcs appear only at the start/end. Delete those artificial arcs from each path; the remaining paths in RH start at s or a port in U, end at t or a port outside U. Collect their nonfixed start and end ports into A,B. Each collection has size at most k; each residual arc is used at most its integer capacity in total. Every cut respecting those pins crosses each path at least once, hence pays at least k. This proves H(A,B)>=k. For k=0 choose empty A,B. Capacities and the flow are integral here; the candidate need not be.

Enumerate disjoint pairs of small subsets A,B and compute H(A,B) by one constrained max-flow each. The qualifying pin languages W_k cover exactly h>=k. Count <=(p+1)^(2k): each subset of size <=k can be encoded by a sorted list padded to length k. No independence of the two endpoint collections is asserted; their joint flow feasibility is checked.

## 6. Exact low-energy partition cover and verifier

For every j<=r combine each crossing cell I_S with every qualifying W_j pin pair, discard inconsistent systems, and project the intersection to P plus s,t using section 3. Denote any resulting cell Q.

Every assignment in Q has h<=j by its reference cut, and h>=j by its flow-pin witness, so h=j. Conversely, for every h=j choose one minimizing raw reference cut and one high-cost witness from section 5; its U belongs to their intersection. Thus the union of these cells is exactly h=j (overlap is harmless).

For each nonempty Q compute one constrained maximum flow of RC (or scaled RC). Let mu be the minimum normalized candidate cost over Q. If mu!=j reject: mu<j gives a lower error, mu>j gives an upper error. If mu=j, the projected minimum-cut language of the constrained candidate is exactly {U in Q:K(U)=j}. Compute its residual reachability implications on P,s,t. Check every such implication is entailed by Q, using the precise entailment test in section 3. If one fails, construct a Q assignment violating it by closure with u=1,v=0; it has K(U)>j. If all are entailed, every U in Q has K(U)=j. This is an exact inclusion check of full joint languages, not a comparison of marginal minima.

Finally for every W_(r+1) compute the minimum of RC over that pin family. Require it to be strictly >r. Failure yields an assignment h>=r+1 with K<=r; success over the whole witness cover ensures high-class fidelity. Empty reference classes require no checks. Therefore the algorithm is necessary and sufficient, including equality exactly at the cutoff. In the mu!=j or high failure case an optimal constrained candidate cut gives the port witness; in the implication failure case closure gives it. Recompute fixed-port costs if desired to verify witnesses.

## 7. Complexity and relation to prior frontier

There are <=(m+1)^j crossing cells and <=(p+1)^(2j) qualifying pin pairs per j. Each conjunction, projection, flow, and entailment check is polynomial in L and graph size. Hard capacity bit length and common denominator scaling are polynomial in L. Summing the low classes and enumerating and checking high witnesses gives the stated bound. At r=1: at most one zero cell, m(p+1)^2 unit cells, and (p+1)^4 high pin families, up to polynomial preprocessing. For every fixed r the verification does not even use a tree decomposition. The predecessor's double exponential explicit-antichain construction at r=1 therefore cannot imply a width-dependent decision-time lower bound. The new method changes the sufficient observer from local optimal-mask enumerations to a global cover of exact energy classes by crossing constraints plus joint flow witnesses.

This also supplies a width-free r=0 polynomial check and avoids the subtle mistake of comparing raw reachability matrices when implications are vacuous. The remaining goal is FPT(r) or lower bounds for it; the known FPT(r,w) remains useful when both parameters are small. A concrete next direction is whether the joint A,B witness sets and crossing sets can be represented or searched implicitly using flow decomposition, important separators, or parameterized representative families without the n^{O(r)} enumeration. Do not claim this reduction already provides FPT(r).

## 8. Exact finite supplement

Actual independently brute-enumerated raw cut values and exact BigInt flow/implication-cover verifier were compared on 90 generated reference/candidate pairs, 2–4 free ports and 5–7 vertices per network, for r=0,1,2. Candidate variants are exact copies, +1/D arc perturbations, and independently generated rational networks with D=10^35+19. Deterministic seed and generator below; each full port pattern enumerated only for independent testing, coverage assertions and witness checks, not required by the theoretical verifier. Candidate witness scan in this supplement checks existence of a violating port assignment in the cell rather than implementing the polynomial witness backtracking described in section 6. All assertions passed. No large-scale benchmark or native physical check performed.

Actual output:
```json
{"models":90,"radiusCases":270,"exactPass":148,"exactFail":122,"upperOnlyFailures":38,"lowerFailures":84,"rawCutEvaluations":3360,"flowCalls":21112,"lowCellChecks":838,"highWitnessChecks":6774,"projectionImplicationChecks":3859,"coverageChecks":12600,"violatingPortWitnessChecks":1424}
```
highWitnessChecks counts candidate minimizations over qualifying pin families at all tested k; only k=r+1 is used for high-class rejection. Code:

```javascript
function experiment(){
 const D=10n**35n+19n;let seed=0x49ac1130;
 const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const stats={models:0,radiusCases:0,exactPass:0,exactFail:0,upperOnlyFailures:0,lowerFailures:0,rawCutEvaluations:0,flowCalls:0,lowCellChecks:0,highWitnessChecks:0,projectionImplicationChecks:0,coverageChecks:0,violatingPortWitnessChecks:0};
 const cap=(n,E)=>{let a=Array.from({length:n},()=>Array(n).fill(0n));for(let [u,v,c] of E)a[u][v]+=c;return a};
 const flow=(n,E)=>{stats.flowCalls++;let a=cap(n,E),val=0n;while(true){let p=Array(n).fill(-1),q=[0];p[0]=0;for(let k=0;k<q.length&&p[1]<0;k++)for(let v=0;v<n;v++)if(p[v]<0&&a[q[k]][v]>0n){p[v]=q[k];q.push(v)}if(p[1]<0)break;let d=null;for(let v=1;v!==0;v=p[v])d=d===null||a[p[v]][v]<d?a[p[v]][v]:d;for(let v=1;v!==0;v=p[v]){a[p[v]][v]-=d;a[v][p[v]]+=d}val+=d}return {val,E:a.flatMap((row,u)=>row.flatMap((c,v)=>c>0n&&u!==v?[[u,v,c]]:[]))}};
 const closure=(n,E)=>{let R=Array.from({length:n},(_,u)=>Array.from({length:n},(_,v)=>u===v));for(let [u,v] of E)R[u][v]=true;for(let k=0;k<n;k++)for(let i=0;i<n;i++)if(R[i][k])for(let j=0;j<n;j++)R[i][j] ||= R[k][j];return R};
 const projected=(R,T)=>T.flatMap(u=>T.flatMap(v=>u!==v&&R[u][v]?[[u,v]]:[]));
 const pins=(A,B)=>[...A.map(v=>[0,v]),...B.map(v=>[v,1])];
 const constrained=(n,E,I)=>{const big=1n+E.reduce((s,e)=>s+e[2],0n);return flow(n,[...E,...I.map(([u,v])=>[u,v,big])])};
 const satisfies=(I,b)=>I.every(([u,v])=>!(b&(1<<u))||!!(b&(1<<v)));
 const entails=(R,u,v)=>R[0][1]||R[0][v]||R[u][1]||R[u][v];
 const portMasks=P=>Array.from({length:1<<P.length},(_,i)=>1|P.reduce((s,v,k)=>s|(((i>>k)&1)<<v),0));
 const brute=(n,E,P)=>{let out=new Map(portMasks(P).map(b=>[b,null])),mask=P.reduce((s,v)=>s|(1<<v),1);for(let b=1;b<1<<n;b+=2){if(b&2)continue;let c=E.reduce((z,[u,v,w])=>z+((b&(1<<u))&&!(b&(1<<v))?w:0n),0n),k=b&mask;stats.rawCutEvaluations++;if(out.get(k)===null||c<out.get(k))out.set(k,c)}let m=[...out.values()].reduce((a,b)=>a<b?a:b);return new Map([...out].map(([b,c])=>[b,c-m]))};
 const witnessPatterns=(P,k)=>{let out=[];function rec(i,A,B){if(i===P.length){out.push([A,B]);return}rec(i+1,A,B);if(A.length<k)rec(i+1,[...A,P[i]],B);if(B.length<k)rec(i+1,A,[...B,P[i]])}rec(0,[],[]);return out};
 const crossingSets=(E,j)=>{let out=[];function rec(i,b,S){if(b===0){out.push(S);return}for(let l=i;l<E.length;l++){let c=E[l][2];if(c<=BigInt(b))rec(l+1,b-Number(c),[...S,l])}}rec(0,j,[]);return out};
 function verify(n,H,C,P,r,h,k){
  const T=[0,1,...P],RH=flow(n,H).E,RC=flow(n,C).E,states=portMasks(P);
  let fail=false,lower=false,upper=false;
  for(let j=0;j<=r+1;j++){
   const W=witnessPatterns(P,j).map(([A,B])=>pins(A,B)).filter(I=>j===0||constrained(n,RH,I).val>=BigInt(j));
   for(const b of states){ck(W.some(I=>satisfies(I,b))===(h.get(b)>=BigInt(j)),"high cover");stats.coverageChecks++}
   for(const I of W){let v=constrained(n,RC,I).val;stats.highWitnessChecks++;if(j===r+1&&v<=D*BigInt(r)){fail=lower=true;ck(states.some(b=>satisfies(I,b)&&k.get(b)<=D*BigInt(r)&&h.get(b)>BigInt(r)),"high witness");stats.violatingPortWitnessChecks++}}
   if(j===r+1)break;
   let cells=[];
   for(const S of crossingSets(RH,j)){
    let chosen=new Set(S),I=RH.flatMap(([u,v],i)=>chosen.has(i)?[[0,u],[v,1]]:[[u,v]]);
    for(const J of W){
     let R=closure(n,[...I,...J]);if(R[0][1])continue;
     let A=projected(R,T);cells.push(A);stats.lowCellChecks++;
     let cf=constrained(n,RC,A),target=D*BigInt(j),bad=false;
     if(cf.val!==target){bad=true;if(cf.val<target)lower=true;else upper=true}
     else{
      let K=closure(n,cf.E);
      for(const [u,v] of projected(K,T)){stats.projectionImplicationChecks++;if(!entails(R,u,v)){bad=true;upper=true}}
     }
     if(bad){fail=true;ck(states.some(b=>satisfies(A,b)&&k.get(b)!==target),"low witness");stats.violatingPortWitnessChecks++}
    }
   }
   for(const b of states){ck(cells.some(A=>satisfies(A,b))===(h.get(b)===BigInt(j)),"exact cover");stats.coverageChecks++}
  }
  return {fail,lower,upper}
 }
 for(let i=0;i<90;i++){
  const n=5+(i%3),P=Array.from({length:2+i%3},(_,k)=>k+2), H=[];
  for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rnd(100)<27)H.push([u,v,BigInt(1+rnd(4))]);
  let C=H.map(([u,v,c])=>[u,v,c*D]);
  if(i%3===1){let u=2+rnd(P.length),v=rnd(n);if(u===v)v=1;C.push([u,v,1n])}
  if(i%3===2){C=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rnd(100)<27)C.push([u,v,BigInt(1+rnd(4))*D+BigInt(rnd(2))])}
  let h=brute(n,H,P),k=brute(n,C,P);stats.models++;
  for(let r=0;r<=2;r++){let x=verify(n,H,C,P,r,h,k),R=BigInt(r),bad=[...h].some(([b,v])=>v<=R?k.get(b)!==D*v:k.get(b)<=D*R),low=[...h].some(([b,v])=>v<=R?k.get(b)<D*v:k.get(b)<=D*R);ck(x.fail===bad,"verdict");stats.radiusCases++;if(bad){stats.exactFail++;if(low)stats.lowerFailures++;else stats.upperOnlyFailures++}else stats.exactPass++}
 }
 return stats;
}
console.log(JSON.stringify(experiment()));
```
