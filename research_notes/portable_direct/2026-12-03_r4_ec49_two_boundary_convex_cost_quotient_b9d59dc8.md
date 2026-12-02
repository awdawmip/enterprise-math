# EC49: arbitrary two-boundary gadget quotient by convex integral cost spectra

Date: 2026-12-03 (Asia/Shanghai). Author: ChatGPT informed PORTABLE researcher, native research identity unconfirmed. AUTHOR_SYMBOLIC_PROOF / EXACT_AUTHOR_CHECKS / NOT_INDEPENDENTLY_REVIEWED. This is external finite directed-cut mathematics, not a typed native BRC computation, formal Result, independent Review, or physical experiment.

## Provenance and frozen scope

Mother MP-R4-BRC-M14-RESIDUAL-FIDELITY. Immutable predecessor Driver note eded5296d7c01dbf1f09b80161837de1d454e340:research_notes/driver/2026-12-02_ec49_serial_parallel_corridor_quotient.md (blob 013938353a8e977e431f6de479937f76b7791e1e); original representative-packet source 78f572769b8d05fcc798340c1a564fb91e00557d:research_notes/portable_direct/EC49_SHARED_EXPOSURE_PACKET_REPRESENTATIVES.md (blob 44a67393cfa81270d576239336ee289cdccab555). Both read exactly; retain original authorship. Original physical inputs seed 20261128, 350 models, 1002 positions/trajectories, native 25<=M14<=27, next physical 2046 unchanged and not rerun or repinned. Use their finite graph model only. P000 and ACTIVE worldview preserved; BRC joint observation scope considered: distinguish aggregate net transport from labeled paired histories and retain the cost residual, do not claim native attribution.

Current applicable global entries verified at ffa9247fc5526feac7393c105ce933252ca19d8b (bootstrap a51caacd85a59f4764d14eac868e5197cae2438f, manual 108cd58e0458070b5f1a8171d2f66c8c3d0aa613). Current continuation blob 05ff28ede6d47054e3fcf07eb0b35ca3d60a6a16; portable blob 15c4b2a909baa5042adf95818751a99a4dca84bc. Allocation reserve fbbaea739fbf4e16da8d195b116387e04968483b and start 07ffcc08f558365289354a229df77a104c9945d3 both full byte readback. Owner query r4-b9d59dc8-owner-read SUCCEEDED, Source 541e7ad469006659377f8113de45ad89dc44c23c, snapshot INV-59513cade3c6805ab4f027a1555d2304 as_of 2026-12-02T19:26:30.658108Z; LEASED list empty, read-only, no live authority asserted. No native mutation or protected execution opened. Activity association pending.

## 1. Definition

Work after original cap k=r+1>=1 and distinct unit arc expansion, mandatory terminal contractions, deletion of loops and zero arcs. All legal queries A subset P, B subset Q are disjoint; internal eligible labels along a path are allowed. All paths simple, packet paths edge-disjoint, not necessarily vertex-disjoint. C is the original reachability-defined shared set: arc (u,v) is in C when at least two distinct eligible ordered pairs (a,b), a!=b, satisfy a reaches u and v reaches b. Give original arcs cost c(e)=1_C(e). mu_d is minimum total original cost for d paths, infinity if infeasible. d<=k.

Generalize the predecessor serial corridors. Let H_i be edge-disjoint subgraphs, each with two distinct retained boundary vertices x_i,y_i, all other vertices interior, outside P union Q. Interiors of different gadgets are disjoint; no boundary vertex is interior to any gadget; all incidence at an interior vertex is assigned to its gadget. Outside arcs have retained endpoints. Within each gadget allow arbitrary directed branching, reconvergence, parallel arcs, and cycles, including paths in both directions. Distinct gadget identities are retained even if boundaries coincide. For direction x->y define g_+(j) as minimum original C-cost of j edge-disjoint simple x-to-y paths within H_i, g_+(0)=0, and similarly g_-(j) for y->x. Infinity denotes infeasibility; keep j up to k. Let b_+,b_- be largest feasible j, each <=k.

Replace H_i by b_+ unit arcs x->y with costs g_+(j)-g_+(j-1), j=1..b_+, and b_- opposite arcs with costs from g_-. Keep all outside arcs at original cost. Call this weighted quotient D'. Define C' from D' using the same eligible-pair reachability test, independently of weights, and nu_d using 1_C' instead of the marginal weights.

## 2. Convex marginal costs

For each direction g(j) is nonnegative, nondecreasing and discretely convex on its feasible range. Monotonicity follows by deleting one path from an optimal (j+1)-packet; feasibility is an initial interval. For convexity, the fractional average of optimal integral (j-1) and (j+1) flows is a feasible j-flow of cost (g(j-1)+g(j+1))/2. The integral min-cost flow theorem applies to the directed node-arc incidence system with integral capacities and supplies: its feasible flow polytope is integral, so the minimum at integer j is attained integrally. Remove circulations (nonnegative costs) and decompose into simple paths. Hence 2g(j)<=g(j-1)+g(j+1). Thus marginal weights are sorted nonnegative integers, and the cheapest j quotient arcs in a direction cost exactly g(j). This use of integral flow does not require a new native arithmetic assumption.

## 3. Exact aggregate quotient theorem

For every legal A,B and d<=k, the weighted quotient has exactly the same feasibility and minimum cost:
mu_d(D;A,B)=mu_d,w(D';A,B).
Consequently min(k,lambda(A,B)) is unchanged simultaneously for all queries. The proof includes d=0 and infeasible values. It does not preserve the full paired-terminal multicommodity observer.

Forward proof: take any original d-packet. Each path can use any gadget only once in a nontrivial traversal between distinct boundary vertices: it has no interior endpoint, cannot leave by another boundary, and simplicity prohibits returning to the same boundary or revisiting either. The restriction of its aggregate integral flow to H has net flux j at x and -j at y, with |j|<=d. Decompose this restriction into |j| simple paths in the net direction and directed cycles (zero net means only cycles). Remove those cycles; the surviving flow stays within capacities and costs no more than the original local restriction. Replace it by the |j| cheapest quotient arcs in the net direction; their cost is g_direction(|j|), no greater than the surviving cost. Outside flow is unchanged. All retained vertex divergences are unchanged, including terminal supplies; nonnegative-cost cycles can be removed globally and the resulting integral flow decomposed into d simple edge-disjoint A-to-B paths. Hence feasibility projects and quotient minimum <= original minimum.

Reverse proof: take any quotient d-packet. For each gadget let p,m be the numbers of used forward and backward quotient arcs, respectively. Cancel min(p,m) units in opposite directions; the equal-and-opposite deletion changes no retained divergence. The remaining net j=p-m obeys |j|<=d, and g_direction(|j|) is no larger than the original used marginal weight of that direction (choose any |j| of its used arcs; cheapest |j| is <= their sum, and all weights nonnegative). Replace net flow with an optimal internal |j|-packet. This lift is integral, capacity-feasible because gadgets' edge sets are disjoint, and cost no larger than the quotient packet. Preserve outside arcs and all terminal divergences. Global cycle removal yields a d-packet in the original graph. Thus original minimum <= quotient minimum. Neither direction relies on independently lifting simultaneous opposite-direction labeled packets, which may be impossible.

## 4. Reachability and compressed shared count

Retained vertex reachability agrees, by projecting simple paths and lifting quotient walks, then removing cycles. Therefore outside arcs retain their original shared classification. For a quotient arc x->y in C', at least two distinct eligible pairs reach x and can be reached from y. Every arc on any internal simple x->y path belongs to original C by concatenation of reachability walks. Removing one of the j paths of an optimal internal packet then reduces cost by at least one, so g(j)-g(j-1)>=1 for each feasible j in this direction. Private quotient arcs can have positive marginal cost; they must not be reset to zero when recovering original mu. Since all marginal weights are nonnegative and >=1 on C', pointwise quotient cost 1_C'<=w, hence nu_d<=mu_d. This is a distinct compressed observer, not the original exposure or native energy.

Use predecessor representative-packet theorem on quotient with unit C' costs and its own coverage promise beta: if the largest truncated packet of each legal query admits nu<=beta, the same deterministic FPT reduction to Clique with parameter (r,beta) applies (failure in W[1], fidelity in co-W[1], as in original proof). The gadget computation is polynomial on the expanded network for a supplied family, at most k integral augmentations per direction; preserve cost spectrum and original gadget IDs for recovery. For binary encoded original capacities, account for cap k expansion as parameter-dependent preprocessing. Do not claim finding a globally optimal gadget decomposition or recognizing arbitrary cyclic coverage is FPT. For weighted original-cost clipped recovery at budget B, the predecessor representative recursion also works: shared footprint size <= weighted cost <=B; private positive weights are included in min-cost queries and replacement comparison, but do not create cross-pair conflicts. Recursing on shared identities suffices. This uses parameter B, not the smaller beta. For quotient DAGs, longest shared-arc path bound ell' gives beta=k ell' exactly as before. For general cyclic quotient the coverage promise remains a hypothesis.

## 5. Exact discriminating examples

(a) Branch/reconvergence with unequal marginal prices: attach two sources to x and two sinks to y by distinct unit edges. H has direct x->y arc and disjoint x->u->v->y chain. All useful gadget arcs are shared. g_+(1)=1, g_+(2)=4; quotient has weights 1 and 3. A single corridor length cannot preserve both costs. Arbitrary long second route retains two quotient arcs independent of its length; compressed two-unit gadget cost=2, original=length+1. This is a strict extension of the serial-corridor case (as a single two-boundary gadget), not proof of all graphs.

(b) Opposite direction conflict: arcs x->u,y->u,u->v,v->x,v->y, all unit. Both orientations have capacity 1 and cost 3 when shared, but every opposite-direction pair of paths uses the same u->v arc, so cannot be lifted together. Attach a1->x,a2->y,y->b1,x->b2; quotient admits prescribed pairs a1->b1,a2->b2 concurrently, original does not. Original aggregate A={a1,a2},B={b1,b2} has the crossed matching a1->b2,a2->b1, so aggregate packet is preserved. This is the exact structural residual lost if the quotient is misused as a paired-history observer. Store the direction-coupling constraint when paired data is required; do not treat aggregate cost spectra as that stronger observer.

(c) Positive private marginal: eligible sources x,y, sink b, outside y->b. H has x->u,u->v,v->y,y->u. Only direction x->y is available; its quotient arc is private (only eligible pair x,b reaches x), but u->v and v->y are shared under original reachability because y reaches u and both sources reach b. Hence g_+(1)=2 while compressed gadget cost=0. This refutes the converse shared classification implication of the serial corridor theorem in general gadgets.

## 6. Actual exact author finite test

Deterministic JS with integer costs and BigInt masks; enumerate all simple paths and all unordered edge-disjoint packings of size <=3 in the original graph and quotient, including all legal disjoint terminal subset queries. The local spectra are themselves independently enumerated, not produced by the convexity proof. 64 random small cases (4 retained vertices, 1 or 2 gadgets with 1 or 2 internal vertices) plus three explicit examples. Cost Infinity only denotes infeasible; integer costs exact. Check reachability, outside classes, convex marginals, shared weight implication, aggregate feasibility/cost equality, compressed inequality. Not a native experiment, not full Clique execution, not independent review. The proof supplies the general result, not finite extrapolation.

Actual output:
```json
{
  "graphs": 67,
  "gadgets": 89,
  "bidirectional_gadgets": 13,
  "branching_gadgets": 17,
  "queries": 2520,
  "cost_equalities": 10080,
  "feasibility_equalities": 10080,
  "compressed_inequalities": 10080,
  "retained_reachability_equalities": 1105,
  "outside_class_equalities": 161,
  "shared_marginal_checks": 41,
  "private_positive_marginals": 1,
  "convexity_checks": 68,
  "strict_compressed_queries": 62,
  "unequal_marginal_gadgets": 2,
  "failed_assertions": 0
}
```

Runnable exact code:
```js
function check(){
 let state=0x49b9d59d; const rnd=n=>{state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)%n};
 const S={graphs:0,gadgets:0,bidirectional_gadgets:0,branching_gadgets:0,queries:0,cost_equalities:0,feasibility_equalities:0,compressed_inequalities:0,retained_reachability_equalities:0,outside_class_equalities:0,shared_marginal_checks:0,private_positive_marginals:0,convexity_checks:0,strict_compressed_queries:0,unequal_marginal_gadgets:0,failed_assertions:0};
 const ck=(a,m)=>{if(!a){S.failed_assertions++;throw Error(m)}};
 function reach(n,E){const R=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j));for(const e of E)R[e.u][e.v]=true;for(let h=0;h<n;h++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)R[i][j]||=R[i][h]&&R[h][j];return R}
 function classes(n,E,P,Q){const R=reach(n,E);return E.map(e=>+ (P.flatMap(a=>Q.filter(b=>a!==b).map(b=>[a,b])).filter(([a,b])=>R[a][e.u]&&R[e.v][b]).length>=2))}
 function costs(n,E,A,B,k,weight){const adj=Array.from({length:n},()=>[]);E.forEach((e,i)=>adj[e.u].push(i));const paths=[];function dfs(v,seen,mask,c){if(B.includes(v))paths.push({mask,c});for(const i of adj[v]){const e=E[i];const b=1n<<BigInt(e.v);if(!(seen&b))dfs(e.v,seen|b,mask|(1n<<BigInt(i)),c+weight(e,i))}}for(const a of A)dfs(a,1n<<BigInt(a),0n,0);const out=Array(k+1).fill(Infinity);function pack(i,mask,d,c){out[d]=Math.min(out[d],c);if(d===k)return;for(let j=i;j<paths.length;j++){const p=paths[j];if(!(p.mask&mask))pack(j+1,mask|p.mask,d+1,c+p.c)}}pack(0,0n,0,0);return out}
 const subsets=L=>Array.from({length:1<<L.length},(_,i)=>L.filter((_,j)=>i>>j&1));
 function run(base,outside,gadgets,P,Q,k=3){
  S.graphs++;let n=base,E=outside.map(([u,v])=>({u,v}));const groups=[];
  for(const g of gadgets){const map=[g.x,g.y,...Array.from({length:g.ins},()=>n++)];const start=E.length;for(const [u,v] of g.arcs)E.push({u:map[u],v:map[v]});groups.push({x:g.x,y:g.y,start,end:E.length});S.gadgets++;if(g.arcs.some(([u,v])=>u>=2&&g.arcs.filter(([a])=>a===u).length>1))S.branching_gadgets++}
  const C=classes(n,E,P,Q);const out=outside.map(([u,v],i)=>({u,v,w:C[i],original:i}));let spectra=[];
  for(const g of groups){const local=E.slice(g.start,g.end);const dcost=(x,y)=>costs(n,local,[x],[y],k,(_,i)=>C[g.start+i]);const plus=dcost(g.x,g.y),minus=dcost(g.y,g.x);if(plus[1]<Infinity&&minus[1]<Infinity)S.bidirectional_gadgets++;let unequal=false;for(const [a,b,G] of [[g.x,g.y,plus],[g.y,g.x,minus]]){let last=0;for(let j=1;j<=k&&G[j]<Infinity;j++){const d=G[j]-G[j-1];ck(d>=last,"convex or nonnegative");S.convexity_checks++;if(j>1&&d!==last)unequal=true;last=d;out.push({u:a,v:b,w:d})}}if(unequal)S.unequal_marginal_gadgets++;spectra.push({plus,minus})}
  const Cp=classes(base,out,P,Q),R=reach(n,E),Rp=reach(base,out);for(let i=0;i<base;i++)for(let j=0;j<base;j++){ck(R[i][j]===Rp[i][j],"reachability");S.retained_reachability_equalities++}
  for(let i=0;i<outside.length;i++){ck(C[i]===Cp[i],"outside shared class");S.outside_class_equalities++}
  for(let i=outside.length;i<out.length;i++){if(Cp[i]){ck(out[i].w>=1,"shared marginal");S.shared_marginal_checks++}else if(out[i].w>0)S.private_positive_marginals++}
  for(const A of subsets(P))for(const B of subsets(Q))if(!A.some(a=>B.includes(a))){const a=costs(n,E,A,B,k,(_,i)=>C[i]);const b=costs(base,out,A,B,k,e=>e.w);const c=costs(base,out,A,B,k,(_,i)=>Cp[i]);S.queries++;for(let d=0;d<=k;d++){ck(a[d]===b[d],"weighted equality");S.cost_equalities++;ck((a[d]<Infinity)===(c[d]<Infinity),"rank");S.feasibility_equalities++;ck(c[d]<=b[d],"compressed inequality");S.compressed_inequalities++}if(a.some((v,d)=>v<Infinity&&c[d]<v))S.strict_compressed_queries++}
  return {spectra,out,Cp}
 }
 for(let z=0;z<64;z++){
  const base=4,outer=[];for(let u=0;u<base;u++)for(let v=0;v<base;v++)if(u!==v&&rnd(5)===0)outer.push([u,v]);
  const G=[];for(let h=0;h<1+(z%3===0?1:0);h++){let x=rnd(base),y=(x+1+rnd(base-1))%base;const ins=1+rnd(2),arcs=[];for(let u=0;u<ins+2;u++)for(let v=0;v<ins+2;v++)if(u!==v&&rnd(4)===0){arcs.push([u,v]);if(rnd(9)===0)arcs.push([u,v])}G.push({x,y,ins,arcs})}
  const P=[0,1,2,3].filter(()=>rnd(4)!==0),Q=[0,1,2,3].filter(()=>rnd(4)!==0);run(base,outer,G,P,Q);
 }
 // unequal-cost, two disjoint routes of lengths 1 and 3; all are shared.
 const a=run(6,[[0,2],[1,2],[3,4],[3,5]],[{x:2,y:3,ins:2,arcs:[[0,1],[0,2],[2,3],[3,1]]}],[0,1],[4,5]);
 ck(a.spectra[0].plus[1]===1&&a.spectra[0].plus[2]===4,"unequal spectrum witness");
 // opposite directions independently feasible but cannot be lifted concurrently.
 const b=run(6,[[0,2],[1,3],[3,4],[2,5]],[{x:2,y:3,ins:2,arcs:[[0,2],[1,2],[2,3],[3,0],[3,1]]}],[0,1],[4,5]);
 ck(b.spectra[0].plus[1]===3&&b.spectra[0].minus[1]===3,"opposite bottleneck witness");
 // A private quotient arc may have positive original cost, due to a return cycle.
 const c=run(3,[[1,2]],[{x:0,y:1,ins:2,arcs:[[0,2],[2,3],[3,1],[1,2]]}],[0,1],[2]);
 ck(c.spectra[0].plus[1]===2&&c.Cp[1]===0&&c.out[1].w===2,"private positive cost witness");
 return S
}
console.log(JSON.stringify(check()));
```

## 7. Continuation

The two-boundary aggregate cost/rank quotient is complete at stated hypotheses. Next: determine efficient recognition/decomposition of terminal-free two-boundary gadgets (including overlapping candidate regions), and build a genuine multi-boundary net-balance interface; for prescribed endpoint pairing, derive joint directional packet feasibility/cost instead of independent marginal spectra. The general deterministic two-sided W[1] classification remains open. Physical M14/BRC bridge, original 2046 physical next step, Activity association and independent review remain pending. No formal task/owner changes.
