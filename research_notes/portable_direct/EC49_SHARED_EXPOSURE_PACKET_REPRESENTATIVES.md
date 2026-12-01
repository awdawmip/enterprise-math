# EC49 — Deterministic packet representatives for bounded shared-edge exposure

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed unshared TASK_RESEARCH; researcher identity unconfirmed. No shared CLAIM, formal Result, independent Review or native attribution.

## Source and frozen inputs

GK canonical main ef06bd8604594459a9535d433cfcb0d109938b35 (bootstrap blob 25ae05640c7920104820dba91a1df5e9fafca25e; operating manual blob 108cd58e0458070b5f1a8171d2f66c8c3d0aa613). EM normative main 98b68bb120ea97f6ef00abd4d5edfcb5680c5b47, continuation blob 2d02155f580b582c0f900ae2be45ed14c22fe41d. Applicable research, P000, ACTIVE worldview, portable and joint-observer contracts read; retain existing frozen seed 20261128, 350 models, 1002 positions/trajectories, native BRC 25<=M14<=27, next physical 2046. No rerun or repin. This is external directed-cut mathematics, not native typed BRC arithmetic. BRC considered; joint identities and exact residual observer scope guide the construction.

Actual immutable predecessors:
- 5e75d2667b11f032ca1f83a82f55800fcca823e0:research_notes/portable_direct/EC49_TWO_SIDED_RANDOMIZED_RANK_BLOCK_W1.md (blob 9ff214c53bc00dc8a2e5990e0854876f2920175a): general randomized reduction; deterministic general upper bound open.
- 49b9a8ad0eab5b4633d37ca590734fdb729137fc:research_notes/portable_direct/EC49_TWO_SIDED_FAULT_REACHABILITY_PROFILES.md (blob affcc963ea0d7cb9b81aa16499c0017f03cf02c6): integer capping, small witness, bounded-profile deterministic classification.
- ed7c0534d5d36865a86be30f6263562419a0c675:research_notes/portable_direct/EC49_INTEGER_UNIT_STAR_HARDNESS_AND_TRANSVERSAL_CLASSIFICATION.md (blob 2d03742a41d76b0e8f9c4c12f38de42875b5e9c5): hardness construction.

Control: r4-20261201-1030-leased-check-v1 SUCCEEDED; fixed snapshot INV-2fc11e0db10b89aab55070537630988f, Source 98b68bb120ea97f6ef00abd4d5edfcb5680c5b47, as_of 2026-12-01T10:31:18.724547Z, terminal 10:32:35.775387Z, 552 tasks, BLOCKED 38 COMPLETE 145 DORMANT 20 NEEDS_DISPATCH 349, LEASED list empty, no execution authority. Exact topic r4-20261201-1030-rs-ec49as-exact-v1 SUCCEEDED at 10:33:20.512406Z, source e3956347a66f818f33f05fa9ca9d8c56ed9f2b4b, NO_CANONICAL_PUBLICATION_DIRECTORY (directory absence only). No own verified SID/capability recovered; no substitute identity, no CLAIM, no owner mutation. Activity association pending.

## 1. External model and shared exposure

Let k=r+1>=1. Apply predecessor integer cap at k and expand each capped integer arc into distinct unit parallel arcs. Mandatory source and sink groups may be separately contracted, treated as fixed terminal labels. Delete zero arcs and loops. P,Q are eligible source/sink labels, possibly overlapping, and legal queries choose disjoint A subset P, B subset Q, including mandatory labels where present. Unselected labels remain free. All path packets are families of simple edge-disjoint directed paths, not necessarily vertex-disjoint.

Define an arc set C as follows. Include e=(u,v) if at least two DISTINCT eligible ordered pairs (a,b), a!=b, satisfy reachability a->u and v->b (length zero allowed). This is polynomial-time computable using reachability. More generally any superset of all arcs that can occur on simple paths of two distinct eligible pairs works. Crucial exact property: paths for distinct endpoint pairs cannot share an arc outside C. The reachability definition may overapproximate this actual shared set; exact minimality is unnecessary.

Give each arc cost 1 if in C and 0 otherwise. For d in [0,k], let mu_d(A,B) be minimum total exposure cost over d edge-disjoint paths from A to B (infinity if impossible; mu_0=0). Cost counts shared arc identities, once per used arc because the packing is edge-disjoint. This is a min-cost integral flow objective; it is not native energy or residual magnitude.

## 2. Representative packet lemma

For every eligible pair (a,b) and multiplicity j in [1,k], construct a finite list R(a,b,j) with budget beta>=0. At a recursion node F subset C, |F|<=beta, find a minimum-cost integral j-flow in D-F from a to b. Decompose into simple edge-disjoint paths; remove circulations. Costs are nonnegative, so an optimum can be taken circulation-free and deleting circulations cannot improve below the optimum. If infeasible or cost>beta, stop the node. Otherwise record its packet and footprint U subset C. When |F|<beta recurse on F union {e} for each e in U. Fix deterministic tie-breaking. Each child increases |F| because U avoids F; at most beta children, depth beta, at most H_beta=sum_{i=0}^beta max(1,beta)^i nodes per pair/multiplicity. A duplicate footprint may retain one packet. Standard polynomial min-cost flow suffices (successive shortest augmenting paths with residual negative costs and Bellman-Ford, at most j augmentations in the unit network).

**Lemma.** For any Z subset C of size <=beta and any feasible j-packet of cost <=beta avoiding Z, some recorded packet avoids Z and has no larger cost.

Proof: follow the recursion starting at F=empty, maintaining F subset Z. The comparison packet is feasible at every visited node, so the node's chosen packet costs no more and is recorded. If its footprint hits Z, recurse on one hit e in Z minus F. This strictly increases F while preserving F subset Z. After at most |Z| steps a recorded packet avoids Z, with the same cost bound. No branch needs to enumerate private arcs. beta=0 and empty footprint are included.

## 3. Exact global clipped-exposure theorem

For every legal A,B and d<=k, min(beta+1,mu_d(A,B)) is exactly recovered by choosing at most one representative packet per ordered pair in A x B, with arbitrary multiplicities j summing to d, requiring pairwise disjoint shared footprints and total cost <=beta. If no such choice exists, output beta+1 (which also represents infinity).

Proof: any feasible representative selection is an actual edge-disjoint packing: each packet is internally disjoint, distinct pairs cannot share a private arc by definition of C, and shared footprints are tested explicitly. Conversely take an optimal global d-packing of exposure <=beta. Group its paths by their actual ordered endpoint pair. Replace one group at a time, using the union Z of the other groups' shared footprints. |Z|<=beta and the current group avoids it. The lemma yields a no-more-expensive replacement avoiding Z; no conflict outside C is possible. The total cost never increases, so induction replaces all groups. Optimality forces the final cost to equal the original minimum. If the original clipped cost is beta+1, the first implication excludes a spurious selection. The empty packing costs zero.

Thus the lists preserve the complete joint clipped exposure cost observer simultaneously for all legal queries on the fixed graph. They also recover the maximum d<=k whose exposure is <=beta. Retain pair identity, multiplicity, footprint identities, cost, and optionally the actual paths for recovery. Footprint metadata takes O(|P||Q| k H_beta (1+beta log(m+1)+log(k+1))) bits up to ordinary row indexing overhead; full packets can be stored in parameter times polynomial input size. Preprocessing f(k,beta)poly(L) includes reachability, expansion and min-cost flow. No claim for arbitrary future graph edits or larger budgets. A clipped cost observer merges all over-budget values intentionally; it does not preserve the raw cut value absent the following promise.

## 4. Exact cut observer and deterministic W[1] upper bound on a new class

Coverage promise: for EVERY legal A,B a packing of size min(k,lambda(A,B)) exists of exposure <=beta, for both graphs. Then the maximum feasible cardinality from the packet coordinate equals the truncated original cut. Sufficient: every simple eligible terminal path contains <=ell arcs of C, and beta=k ell. For DAGs this sufficient condition is polynomially recognizable by longest weighted path in topological order, with 0/1 arc costs and terminal eligibility. On cyclic graphs the general promise remains a hypothesis, not certified by this algorithm.

By the predecessor small-witness lemma, an integer fidelity mismatch has variable source and sink sets of size <=k each, plus at most one contracted mandatory label per side. We give a deterministic FPT many-one reduction to Clique, parameter (r,beta), correct on coverage-promise inputs.

For every possible size of the two witness sides, create variables for selected terminal labels, with pairwise distinctness and mandatory constants. For each pair of positions, each multiplicity j<=k and each list slot up to H_beta, introduce a packet-ID variable (sentinel for absent). A precomputed ternary lookup relation (source label, sink label, packet ID), indexed by j and slot, assigns its value uniquely; packet IDs have polynomial input-size domain times parameter factor. Precompute unary existence/cost and binary disjoint-footprint relations (sentinel treated as absent). For each possible pattern of one list slot/multiplicity or none per pair, with sum of multiplicities d<=k, introduce Boolean gates testing existence, cost sum <=beta, and every disjointness comparison. The total number of patterns depends only on k,beta. Reify the tests with full truth tables (including false outcomes), and use bounded-arity Boolean gates and bounded-domain addition to express the OR over all patterns for each d, separately for the two graphs. Assert different largest feasible d. This checks both existence and nonexistence without guessing a lower rank as if it were exact. All variable domains and arity-bounded constraint tables have f(k,beta)poly(L) size. Number of variables and constraints is parameter-only. Standard tuple-consistency reduction: one color per constraint, one vertex per satisfying tuple, connect agreeing tuples in different colors. A colorful clique is equivalent to a satisfying assignment. Combine finitely many size cases via disjoint union and private padding colors to a common target size >=2. Empty cases may be decided directly. Hence failure is in W[1] on the promise; fidelity in co-W[1]. It is not claimed that recognizing the coverage promise in general is FPT.

For the recognizable DAG subclass with bounded ell the parameter is (r,ell). The predecessor unit-star/three-resource incidence hardness uses arcs port->ingress->resource->sink, with resource capacity expanded into unit parallel arcs; reference paths length 1, candidate length <=3, all other eligible terminals isolated or the common sink. Thus ell<=3 and beta<=3k, independently of the number of labels and resource frequency; full directed two-sided queries on common free terminal universe do not introduce new mismatches (only leaf-to-excluded-center paths exist). It follows that integer fidelity on this restricted class (DAG, max shared exposure per eligible path <=3) is co-W[1]-complete in r. Same lower-bound family provides promise-class hardness. This is a deterministic upper bound for a complementary class to bounded fault profiles, not a general deterministic W[1] classification.

Separation example: one source a and arbitrarily many distinct sinks connected by pairwise edge-disjoint private chains of arbitrary length; source/sink roles restricted to these endpoints. Each arc belongs to only one pair, C empty, beta=0. Radius r>=1 singleton failures distinguish all sinks, so the previous fault profile count is unbounded, yet the new coordinate is exact. Conversely two sources feed a common arbitrarily long directed chain, followed by branches to two sinks. Common chain arcs are shared and the minimum exposure for a unit query is arbitrarily large, even k=1; no general beta=f(r) bound follows. The example does not rule out other deterministic methods or safe contraction of a particular chain.

## 5. Exact supplementary finite computation

Node-compatible JS below, no packages. 48 deterministic generated 4/5-vertex graphs with eligible roles overlapping, plus private-chain and shared-chain examples; all disjoint terminal subsets; k=3, beta=0,1,2,3. Exact integer successive shortest augmenting paths for the packet oracle and direct global cost, independent exhaustive cut enumeration checks cardinality. The representative combination is a separate mask DP; local avoidance is checked against every shared forbidden set up to budget. Graph sizes explicitly bounded for bit masks. No full CSP/Clique reduction or native experiment executed. Actual output:

```json
{
  "graphs": 50,
  "cyclic_generators": 32,
  "parallel_graphs": 18,
  "queries": 7800,
  "cut_flow_checks": 7800,
  "query_budget_checks": 31200,
  "capped_cost_checks": 124800,
  "avoidance_checks": 109956,
  "representative_nodes": 10566,
  "distinct_footprints": 985,
  "covered_rank_checks": 26484,
  "uncovered_rank_cases": 4716,
  "private_chain_checks": 32,
  "assertion_failures": 0
}
```

```js
function experiment(){
 const S={graphs:0,cyclic_generators:0,parallel_graphs:0,queries:0,cut_flow_checks:0,query_budget_checks:0,capped_cost_checks:0,avoidance_checks:0,representative_nodes:0,distinct_footprints:0,covered_rank_checks:0,uncovered_rank_cases:0,private_chain_checks:0,assertion_failures:0};
 const ck=(ok,msg)=>{if(!ok)throw Error(msg)}, pop=x=>{let c=0;for(;x;x&=x-1)c++;return c};
 let seed=0xec491201;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n};
 function run(n,E,P,Q,kind){
  ck(E.length<30,"mask size");S.graphs++;if(new Set(E.map(e=>e.join(","))).size<E.length)S.parallel_graphs++;
  const R=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j));for(const [u,v] of E)R[u][v]=true;
  for(let h=0;h<n;h++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)R[i][j]||=R[i][h]&&R[h][j];
  const pairs=P.flatMap(a=>Q.filter(b=>a!==b).map(b=>[a,b]));let C=0;
  E.forEach(([u,v],i)=>{if(pairs.filter(([a,b])=>R[a][u]&&R[v][b]).length>=2)C|=1<<i});
  function flow(A,B,d,F=0){
   if(!d)return {cost:0,mask:0};
   const N=n+2,s=n,t=n+1,G=Array.from({length:N},()=>[]),orig=[];
   function add(u,v,cap,cost){const x={v,cap,cost,rev:G[v].length},y={v:u,cap:0,cost:-cost,rev:G[u].length};G[u].push(x);G[v].push(y);return x}
   E.forEach(([u,v],i)=>{if(!(F>>i&1))orig.push([i,add(u,v,1,C>>i&1)])});
   for(const a of A)add(s,a,d,0);for(const b of B)add(b,t,d,0);
   let cost=0;
   for(let z=0;z<d;z++){
    const D=Array(N).fill(Infinity),pv=Array(N).fill(-1),pe=Array(N).fill(-1);D[s]=0;
    for(let h=0;h<N-1;h++){let change=false;for(let u=0;u<N;u++)if(D[u]!==Infinity)for(let i=0;i<G[u].length;i++){const e=G[u][i];if(e.cap&&D[e.v]>D[u]+e.cost){D[e.v]=D[u]+e.cost;pv[e.v]=u;pe[e.v]=i;change=true}}if(!change)break}
    if(D[t]===Infinity)return null;
    cost+=D[t];let len=0;
    for(let v=t;v!==s;){ck(++len<N&&pv[v]>=0,"residual path");const u=pv[v],e=G[u][pe[v]];e.cap--;G[v][e.rev].cap++;v=u}
   }
   let mask=0;for(const [i,e] of orig)if(!e.cap&&(C>>i&1))mask|=1<<i;
   ck(cost===pop(mask),"cost accounting");return {cost,mask}
  }
  function cut(A,B){let best=E.length;for(let x=0;x<1<<n;x++)if(A.every(a=>x>>a&1)&&B.every(b=>!(x>>b&1))){let v=0;for(const [a,b] of E)if((x>>a&1)&&!(x>>b&1))v++;best=Math.min(best,v)}return best}
  const k=3,sub=L=>Array.from({length:1<<L.length},(_,i)=>L.filter((_,j)=>i>>j&1)),queries=[];
  for(const A of sub(P))for(const B of sub(Q))if(!A.some(a=>B.includes(a))){
   const costs=[0];for(let d=1;d<=k;d++){const f=flow(A,B,d);costs.push(f?f.cost:Infinity)}
   const rank=costs.reduce((v,c,i)=>c<Infinity?i:v,0);
   ck(rank===Math.min(k,cut(A,B)),"cut/flow");S.cut_flow_checks++;S.queries++;queries.push({A,B,costs,rank})
  }
  for(let budget=0;budget<=3;budget++){
   const lists=new Map();
   for(const [a,b] of pairs)for(let j=1;j<=k;j++){
    const found=new Set(),seen=new Set();
    function visit(F){if(seen.has(F))return;seen.add(F);S.representative_nodes++;const f=flow([a],[b],j,F);if(!f||f.cost>budget)return;found.add(f.mask);if(pop(F)<budget)for(let i=0;i<E.length;i++)if(f.mask>>i&1)visit(F|1<<i)}
    visit(0);const L=[...found];lists.set(`${a},${b},${j}`,L);S.distinct_footprints+=L.length;
    for(let Z=C;;Z=(Z-1)&C){if(pop(Z)<=budget){const f=flow([a],[b],j,Z),want=Math.min(budget+1,f?f.cost:Infinity);let got=budget+1;for(const U of L)if(!(U&Z))got=Math.min(got,pop(U));ck(got===want,"avoidance");S.avoidance_checks++}if(!Z)break}
   }
   for(const {A,B,costs,rank} of queries){
    let dp=Array.from({length:k+1},()=>new Set());dp[0].add(0);
    for(const a of A)for(const b of B){
     const next=dp.map(L=>new Set(L));
     for(let d=0;d<k;d++)for(const U of dp[d])for(let j=1;j+d<=k;j++)for(const V of lists.get(`${a},${b},${j}`))if(!(U&V)&&pop(U|V)<=budget)next[d+j].add(U|V);
     dp=next;
    }
    let gotRank=0;for(let d=0;d<=k;d++){let got=budget+1;for(const U of dp[d])got=Math.min(got,pop(U));ck(got===Math.min(budget+1,costs[d]),"joint clipped cost");S.capped_cost_checks++;if(got<=budget)gotRank=d}
    S.query_budget_checks++;if(costs[rank]<=budget){ck(gotRank===rank,"covered rank");S.covered_rank_checks++}else S.uncovered_rank_cases++;
    if(kind==="private"){ck(C===0&&gotRank===rank,"private chain");S.private_chain_checks++}
   }
  }
 }
 for(let z=0;z<48;z++){const n=4+z%2,E=[],cyc=z%3!==0;if(cyc)S.cyclic_generators++;for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(a!==b&&(cyc||a<b)&&rnd(4)===0){E.push([a,b]);if(rnd(7)===0)E.push([a,b])}run(n,E,[...Array(n).keys()],[...Array(n).keys()],"random")}
 run(13,[[0,1],[1,2],[2,3],[3,4],[4,5],[5,11],[0,6],[6,7],[7,8],[8,9],[9,10],[10,12]],[0],[11,12],"private");
 run(8,[[0,2],[1,2],[2,3],[3,4],[4,5],[5,6],[5,7]],[0,1],[6,7],"shared");
 return S
}
console.log(JSON.stringify(experiment(),null,2));
```

## 6. Open continuation

General unrestricted deterministic two-sided W[1] classification remains open. Next examine safely quotienting serial shared resources without destroying simultaneous packet conflicts, and whether the packet recursion can be made parameter-only by using a different separator/representative object. Keep exact cost observer and cut-coverage promise separate. Native X6/BRC bridge and independent review remain pending.
