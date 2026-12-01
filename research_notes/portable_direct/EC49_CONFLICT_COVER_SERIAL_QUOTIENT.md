# EC49 — Conflict-cover coordinates and exact serial/interface quotient

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed unshared TASK_RESEARCH. External directed-cut mathematics; no native BRC attribution.

## Provenance and fixed inputs
GK immutable canonical main a4a34a076422af05b95a2b4fe86115efaf640148, bootstrap blob 25ae05640c7920104820dba91a1df5e9fafca25e, operating manual blob 108cd58e0458070b5f1a8171d2f66c8c3d0aa613; EM normative main 7a19cc17df741f4f41277b9b60484009dccc4dd3, continuation blob 2d02155f580b582c0f900ae2be45ed14c22fe41d. Read project role, P000 global V4 (projection canonical blob verified 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc), Source V5, ACTIVE worldview, joint relation, residual fidelity and portable rules. BRC considered; this is a combinatorial joint-observer factorization rather than native typed arithmetic. Frozen science retained as recorded in predecessor: seed 20261128, 350 models, 1002 positions/trajectories, native BRC 25<=M14<=27, next physical 2046; no rerun, change or new native input.

Exact predecessor: 78f572769b8d05fcc798340c1a564fb91e00557d:research_notes/portable_direct/EC49_SHARED_EXPOSURE_PACKET_REPRESENTATIVES.md (blob 44a67393cfa81270d576239336ee289cdccab555). Reuse its packet representative lemma, small-witness result, and bounded-arity W[1] reduction. This note changes the conflict coordinate, not those proofs. The previous bounded-fault-profile and integer unit-star hardness dependencies remain as cited there.

Control: r4-20261201-1130-leased-check-v1 SUCCEEDED at 2026-12-01T11:28:16.249165Z, Source 7a19cc17df741f4f41277b9b60484009dccc4dd3 unchanged at completion, fixed INV-6ce4c2f3d642487d019de6eea3cf19ab as of 11:26:57.721606Z, 552 tasks, LEASED list empty; BLOCKED 38 COMPLETE 145 DORMANT 20 NEEDS_DISPATCH 349. r4-20261201-1130-rs-ec49as-exact-v1 SUCCEEDED at 11:26:20.160347Z, same Source, NO_CANONICAL_PUBLICATION_DIRECTORY (directory-only observation). No own verified researcher SID/capability established, no borrowed identity, no shared CLAIM or owner mutation. Activity association pending.

## 1. Conflict cover: exact sufficient relation instead of all shared edges
Use the previous integer cap at k=r+1 followed by unit arc expansion; remove loops. Legal queries are disjoint A subset P and B subset Q, with mandatory groups separately contracted where appropriate. A path is simple, edge disjointness is the packing constraint. Let C be the predecessor's conservative shared arc set (at least two distinct eligible ordered endpoint pairs can reach the tail and be reached from the head). An arc outside C cannot be shared by paths of distinct pairs.

Define a conflict cover F subset C by the following universal property:
for every two simple eligible paths U,V of DISTINCT ordered endpoint pairs,
E(U) intersect E(V) is nonempty iff E(U) intersect E(V) intersect F is nonempty.
The backward direction is automatic. This property is precisely enough for the predecessor packet replacement argument; it does not require preserving original path lengths, all edge identities or all raw exposure costs.

Let W(e) be the set of all finite eligible terminal-to-terminal directed walks containing arc e (walks may repeat vertices/arcs; endpoints distinct). Define e <= f iff W(e) subset W(f). In particular e<=e. For distinct arcs e=(u,v),f, this is equivalent to absence of an eligible ordered pair (a,b) with a reaching u and v reaching b in D-f: if both reachabilities exist, concatenate their walks with e to obtain a walk containing e and avoiding f; conversely split a counterexample walk at e. Thus the preorder is deterministically computable via reachability in D-f for each f, and O(m^2 |P||Q|) Boolean tests plus O(m n^3) naive transitive closure. In DAGs the concatenation cannot repeat vertices, so the test is also exact for simple path supports. In cyclic graphs it is a sufficient conservative path implication.

For each maximal equivalence class of the preorder restricted to C, choose one arc f. Let F be these representatives. Every e in C satisfies e<=f for at least one f in F: follow strict inclusions in the finite preorder quotient. If two paths of distinct pairs share e then e is in C and both contain f, proving the conflict-cover property. In fact any two paths sharing a C edge share a cover edge, even for same endpoints. The cover has minimum cardinality among subsets of C required to certify every e in C by a single f with W(e) subset W(f): each maximal equivalence class requires at least one of its own members, and the construction attains that count. This is not a minimum-cardinality theorem for arbitrary conflict covers.

Exact equivalence (W(e)=W(f)) also permits a different weighted quotient: choose one representative of EVERY equivalence class in C and weight it by its class size. A simple path uses all arcs of a class or none; an edge-disjoint packet cannot use a class twice. Thus the weighted sum of class identities exactly equals original shared-edge exposure, and intersections between distinct pairs remain detectable. Proper inclusions do not justify this same weight accounting. The maximal-class cover intentionally changes exposure to a smaller conflict coordinate; it is not an exact representation of raw C-cost or of arbitrary arc-deletion observations.

## 2. Exact clipped cover-cost and deterministic parameter reduction
Define mu^F_d(A,B) as the minimum number of distinct cover arcs used by a packing of d edge-disjoint A-to-B paths; infinity if none. For d<=k and budget beta, replace C by F in the previous representative lemma, using cost 1 on F and zero elsewhere. The local recursion uses a min-cost integral j-flow avoiding the accumulated forbidden set, records its F-footprint if cost<=beta, and branches only on used F arcs. Depth beta, branching at most beta, H_beta=sum_{i=0}^beta max(1,beta)^i nodes per pair/multiplicity. For any forbidden Z subset F of size <=beta and feasible local packet of cost<=beta avoiding Z, follow a child in Z whenever the chosen footprint hits Z; the comparison packet stays feasible and the process eventually records an avoiding packet at no higher cost.

For a global d-packing of cost<=beta, group paths by actual ordered endpoint pair; replace each group with a representative avoiding the union of other groups' F-footprints. Total cost never increases and the conflict-cover equivalence excludes any new cross-pair actual edge collision. Within each group the oracle enforces full edge disjointness. Conversely, a collection of one internally feasible packet per pair with pairwise disjoint F-footprints really is a joint packing. Therefore min(beta+1,mu^F_d(A,B)) is recovered exactly for all legal queries. This preserves the complete clipped cover-cost observer, not the original C-cost without extra hypotheses.

If for each legal A,B on both input graphs a packing of min(k,lambda(A,B)) paths has F-exposure <=beta, the coordinate also preserves their actual truncated cut values. The predecessor's small-witness and finite-domain constraint reduction apply unchanged, with F identity in place of C. Precompute packet lists for every pair and j<=k; for selected witness endpoints at most k per side (plus mandatory labels if present), use indexed lookup, pairwise disjointness truth tables, bounded cost addition, and the OR over the parameter-bounded packet patterns to compute both exact ranks. The standard tuple-consistency reduction produces a colorful Clique with size depending only on r,beta; failure lies in W[1], fidelity in co-W[1] on this coverage promise. The previous 3-arc unit-star hardness family is included since F subset C and beta<=3k; hence the promise class is co-W[1]-complete in the combined parameter. On DAGs a sufficient, polynomial-recognizable condition is that every legal path uses at most ell cover arcs, using weighted longest paths over the topological order, so beta=k ell. The analogous cyclic coverage condition is a promise, not a general recognition theorem. No unrestricted deterministic W[1] claim.

## 3. Strict scope extension and obstruction
Fan-chain family: vertices a_0,...,a_{s-1},u, b_1,...,b_t; arcs a_i->a_{i+1}, a_{s-1}->u, u->b_j, all unit. P={a_i}, Q={b_j}, s,t>=2. All arcs belong to C (at least two distinct endpoint pairs use each), and every eligible path uses f=(a_{s-1},u). The maximal-support cover is exactly one arc, because all eligible walks include f. Every attainable nonzero cut is 1; beta=1 works for any k. Raw exposure for a_0 to b_j is s+1 and unbounded. For r>=1, deleting u->b_j distinguishes b_j from each other sink, so the earlier fault-profile count at a_0 is t, unbounded too. All a_i are eligible terminals, hence none of that chain can be removed as a terminal-free internal vertex. This separates the new parameter from both prior parameters on the same family. Disjoint unions of such components give beta<=k and allow ranks up to k.

Obstruction: a unit directed chain with n>=3 vertices, every vertex eligible as both source and sink. Every arc e is shared by at least two endpoint pairs, but its own one-edge path uses no other arc. Thus e<=f only for f=e and F=C contains all n-1 arcs. More strongly every conflict cover (not just this domination construction) must contain each arc: use its own one-edge path and a distinct eligible pair path extending it by one neighboring edge. For the first-to-last query the unique unit path has exposure n-1 although k=1. This excludes a universal beta=f(r) bound for this actual-edge cover approach; it does not exclude other representations or deterministic W[1].

## 4. Exact terminal-free module replacement before the conflict coordinate
A directed capacitated subnetwork H meets the exterior only at two boundary vertices u,v; no internal vertex is an eligible terminal or mandatory interface. Compute alpha=lambda_H(u,v), gamma=lambda_H(v,u). Replace H by two arcs u->v of capacity alpha and v->u of capacity gamma (omit zero). For any assignment of boundary vertices to the source side, the minimum internal cut contribution is 0 if both are on the same side, alpha if u only, gamma if v only. The two-arc replacement realizes exactly these four costs. Minimizing over the exterior cut assignments therefore preserves all terminal cut values, in any exterior context attached only to the boundary, and under compositions of such replacements. Hidden internal fault identities and ordered individual path demands are not preserved. One can cap capacities at k when only truncated cuts matter, and then expand and compute F on the reduced network. This removes arbitrarily long shared parallel-bundle chains, and even cyclic two-terminal modules, without requiring all original paths to have small raw exposure.

The general b-boundary version is the standard cut-mimicking signature construction: choose a minimum internal cut for each of the 2^b boundary assignments; merge interior vertices having identical membership signatures, keeping boundary vertices distinct, and aggregate capacities. Each chosen cut survives; every quotient cut lifts to an original cut of the same cost. Hence all boundary cut values, and therefore all external single-commodity terminal cuts, survive exactly. At most b+2^(2^b) vertices; computation 2^b min-cuts and polynomial aggregation. This is a known mimicking-network mechanism (see Hagerup et al. as discussed in Krauthgamer/Rika, DOI 10.1137/1.9781611973105.128; Khan et al., https://arxiv.org/abs/1207.6371). The use here is as a preprocessing step for the conflict-cover parameter, not a novelty claim about cut mimicking.

Scope counterexample to a stronger packet-level statement: two boundary vertices u,v feed a through unit arcs u->a,v->a; a->b has unit capacity; b->u,b->v have unit capacity. Both directional minimum cuts equal 1. The replacement permits two edge-disjoint opposite-direction paths simultaneously; the original cannot, since every such path uses a->b. The replacement is valid for single-commodity cut observers, not for arbitrary simultaneous labelled packet demands. Recompute the conflict relation on the replacement graph, and do not transfer original footprint-cost identities. No source changes or arbitrary future hidden edits are covered unless the relevant boundary tables are updated.

## 5. Exact supplementary computation
The following standalone JS exhausts all 64 four-vertex simple DAGs in a fixed topological order, plus 36 seeded sparse directed graphs (4 or 5 vertices, allowing cycles/parallel arcs), two explicit separation examples, and 60 seeded two-boundary modules in exterior contexts with integer capacities. It enumerates simple paths, uses mask-DP for exact disjoint path packings and an exhaustive vertex-cut oracle for rank, compares the packet-recursion output against exact local avoidance and joint clipped cost, and checks every legal external assignment of each module. The experimental local packet oracle enumerates paths, not a production min-cost flow implementation. No full CSP/Clique solver run, no formal proof checker and no native experiment. All masks use bounded small graphs.

Actual output:
```json
{
  "graphs": 102,
  "dag_graphs": 72,
  "simple_paths": 556,
  "walk_implication_checks": 966,
  "path_implication_checks": 13954,
  "cross_pair_collision_checks": 2515,
  "weighted_class_checks": 556,
  "raw_shared_arcs": 218,
  "cover_arcs": 207,
  "query_checks": 11019,
  "cut_rank_checks": 11019,
  "packet_avoidance_checks": 99708,
  "representative_nodes": 18710,
  "clipped_cost_checks": 176304,
  "module_graphs": 60,
  "module_cut_checks": 4860,
  "assertion_failures": 0,
  "fan": {
    "shared": 12,
    "cover": 1,
    "raw_long_path": 7,
    "cover_long_path": 1
  },
  "chain": {
    "shared": 7,
    "cover": 7
  }
}
```

```js
function experiment(){
 const S={graphs:0,dag_graphs:0,simple_paths:0,walk_implication_checks:0,path_implication_checks:0,cross_pair_collision_checks:0,weighted_class_checks:0,raw_shared_arcs:0,cover_arcs:0,query_checks:0,cut_rank_checks:0,packet_avoidance_checks:0,representative_nodes:0,clipped_cost_checks:0,module_graphs:0,module_cut_checks:0,assertion_failures:0};
 const ck=(p,m)=>{if(!p)throw Error(m)},pop=x=>{let s=0;for(;x;x&=x-1)s++;return s},range=n=>Array.from({length:n},(_,i)=>i);
 let seed=0x49c01201;function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
 const subsets=L=>range(1<<L.length).map(m=>L.filter((_,i)=>m>>i&1));
 function run(n,E,P,Q,qs=null,tag=""){
  ck(E.length<25,"mask bound");S.graphs++;if(E.every(([u,v])=>u<v))S.dag_graphs++;
  const pairs=P.flatMap(a=>Q.filter(b=>a!==b).map(b=>[a,b]));
  function reach(skip=-1){const R=range(n).map(u=>range(n).map(v=>u===v));E.forEach(([u,v],i)=>{if(i!==skip)R[u][v]=true});for(let h=0;h<n;h++)for(let u=0;u<n;u++)for(let v=0;v<n;v++)R[u][v]||=R[u][h]&&R[h][v];return R}
  const R=reach(),Rs=E.map((_,f)=>reach(f));
  const use=(e,R)=>{const [u,v]=E[e];return pairs.filter(([a,b])=>R[a][u]&&R[v][b]).length};
  const C=range(E.length).filter(e=>use(e,R)>=2),CM=C.reduce((m,e)=>m|1<<e,0);
  const imp=(e,f)=>e===f||use(e,Rs[f])===0;
  const eq=(e,f)=>imp(e,f)&&imp(f,e);
  const F=C.filter(e=>!C.some(f=>imp(e,f)&&!imp(f,e))&&!C.some(f=>f<e&&eq(e,f)));
  const FM=F.reduce((m,e)=>m|1<<e,0),classes=C.filter(e=>!C.some(f=>f<e&&eq(e,f)));
  S.raw_shared_arcs+=C.length;S.cover_arcs+=F.length;
  for(const e of C){ck(F.some(f=>imp(e,f)),"cover");for(const f of C)S.walk_implication_checks++}
  const paths=pairs.map(([a,b])=>{let L=[];function dfs(u,V,M){if(u===b){L.push(M);return}E.forEach(([x,y],i)=>{if(x===u&&!(V>>y&1))dfs(y,V|1<<y,M|1<<i)})}dfs(a,1<<a,0);return [...new Set(L)]});
  for(const L of paths)for(const M of L){S.simple_paths++;let cost=0;for(const e of C)for(const f of C){if(imp(e,f)&&(M>>e&1))ck(M>>f&1,"path implication");S.path_implication_checks++}for(const e of classes)if(M>>e&1)cost+=C.filter(f=>eq(e,f)).length;ck(cost===pop(M&CM),"weighted quotient");S.weighted_class_checks++}
  for(let i=0;i<paths.length;i++)for(let j=0;j<i;j++)for(const U of paths[i])for(const V of paths[j]){ck(Boolean(U&V)===Boolean(U&V&FM),"cross pair conflict");S.cross_pair_collision_checks++}
  const k=3;
  function packing(L){const d=range(k+1).map(()=>new Set());d[0].add(0);for(const M of L)for(let j=k-1;j>=0;j--)for(const U of d[j])if(!(U&M))d[j+1].add(U|M);return d}
  const packet=paths.map(packing);
  const budgets=[0,1,2,3],lists=budgets.map(beta=>packet.map((dp)=>dp.map((D,j)=>{if(!j)return [0];const full=[...D],foot=[...new Set(full.map(U=>U&FM))].sort((a,b)=>pop(a)-pop(b)||a-b);let seen=new Set(),rep=new Set();function visit(Z){if(seen.has(Z))return;seen.add(Z);S.representative_nodes++;const U=foot.find(U=>!(U&Z));if(U===undefined||pop(U)>beta)return;rep.add(U);if(pop(Z)<beta)for(const e of F)if(U>>e&1)visit(Z|1<<e)}visit(0);
   if(F.length<=12)for(let Z=FM;;Z=(Z-1)&FM){if(pop(Z)<=beta){let expected=beta+1,got=beta+1;for(const U of foot)if(!(U&Z))expected=Math.min(expected,pop(U));for(const U of rep)if(!(U&Z))got=Math.min(got,pop(U));ck(expected===got,"avoidance");S.packet_avoidance_checks++}if(!Z)break}
   return [...rep]})));
  const queries=qs??subsets(P).flatMap(A=>subsets(Q).filter(B=>!A.some(a=>B.includes(a))).map(B=>[A,B]));
  function cut(A,B){let best=E.length;for(let X=0;X<1<<n;X++)if(A.every(a=>X>>a&1)&&B.every(b=>!(X>>b&1))){let c=0;for(const [u,v] of E)if((X>>u&1)&&!(X>>v&1))c++;best=Math.min(best,c)}return best}
  for(const [A,B] of queries){const ids=range(pairs.length).filter(i=>A.includes(pairs[i][0])&&B.includes(pairs[i][1]));const direct=packing(ids.flatMap(i=>paths[i]));const rank=direct.reduce((v,D,j)=>D.size?j:v,0);ck(rank===Math.min(k,cut(A,B)),"direct cut");S.cut_rank_checks++;S.query_checks++;
   for(const beta of budgets){let dp=range(k+1).map(()=>new Set());dp[0].add(0);
    for(const i of ids){const next=dp.map(D=>new Set(D));for(let j=0;j<k;j++)for(const U of dp[j])for(let t=1;t+j<=k;t++)for(const V of lists[beta][i][t])if(!(U&V)&&pop(U|V)<=beta)next[j+t].add(U|V);dp=next}
    for(let j=0;j<=k;j++){let a=beta+1,b=beta+1;for(const U of direct[j])a=Math.min(a,pop(U&FM));for(const V of dp[j])b=Math.min(b,pop(V));ck(a===b,"joint cover cost");S.clipped_cost_checks++}
   }
  }
  if(tag==="fan"){ck(F.length===1&&C.length===E.length,"fan reduction");return {shared:C.length,cover:F.length,raw_long_path:pop(paths[0][0]&CM),cover_long_path:pop(paths[0][0]&FM)}}
  if(tag==="chain"){ck(F.length===E.length,"chain obstruction");return {shared:C.length,cover:F.length}}
 }
 const dag=range(4).flatMap(u=>range(4).filter(v=>u<v).map(v=>[u,v]));
 for(let mask=0;mask<1<<dag.length;mask++)run(4,dag.filter((_,i)=>mask>>i&1),range(4),range(4));
 for(let z=0;z<36;z++){let n=4+z%2,E=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rnd(5)===0){E.push([u,v]);if(rnd(9)===0)E.push([u,v])}run(n,E,range(n),range(n))}
 const fan=run(13,[...range(6).map(u=>[u,u+1]),...range(6).map(i=>[6,i+7])],range(6),range(6).map(i=>i+7),[[[0],[7]],[[0,1,2,3,4,5],[7,8,9,10,11,12]]],"fan");
 const chain=run(8,range(7).map(u=>[u,u+1]),range(8),range(8),[[[0],[7]]],"chain");
 function mincut(V,E,A,B){let best=Infinity;for(const X of subsets(V))if(A.every(v=>X.includes(v))&&B.every(v=>!X.includes(v))){let c=0;for(const [u,v,w] of E)if(X.includes(u)&&!X.includes(v))c+=w;best=Math.min(best,c)}return best}
 for(let z=0;z<60;z++){
  const I=[0,1,2,3],O=[0,1,4,5],V=range(6),gen=L=>L.flatMap(u=>L.filter(v=>u!==v&&rnd(3)===0).map(v=>[u,v,1+rnd(4)]));
  const inside=gen(I),outside=gen(O),x=mincut(I,inside,[0],[1]),y=mincut(I,inside,[1],[0]);
  const full=inside.concat(outside),reduced=outside.concat([[0,1,x],[1,0,y]]);S.module_graphs++;
  for(const A of subsets(O))for(const B of subsets(O))if(!A.some(v=>B.includes(v))){ck(mincut(V,full,A,B)===mincut(O,reduced,A,B),"module replacement");S.module_cut_checks++}
 }
 return {...S,fan,chain}
}
console.log(JSON.stringify(experiment(),null,2));
```

## 6. Next
The unrestricted deterministic two-sided W[1] classification remains open. The obstruction shows that no actual-edge conflict-cover budget can depend on radius alone. Next seek a typed non-edge conflict coordinate for chains with eligible internal terminals (e.g. ordered interval conflicts, or compositional boundary-state labels) and prove compatibility with the bounded-arity reduction; consider known cut-mimicking and deterministic flow-augmentation literature without assuming their applicability. Preserve raw exposure and cut-only scopes separately. Native X6 bridge and independent review remain pending.
