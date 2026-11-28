# R876 — Recursive unbreakable-bag factor ownership and K-only exact counting/optimization for bipartite integer relations

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Independent portable auxiliary integer model, no shared Task claim, no native BRC/Port attribution. Historical own Source session EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91 re-read; current control grants no execution authority. Original r3-20261129-r875-running-read SUCCEEDED; current r3-20261129-r876-running-read SUCCEEDED, as_of 2026-11-28T21:20:49.033831Z, RUNNING filter empty, source 110d844261ab6e0628ef6467a8a94c85e228a9de. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389 P000 V5 and joint observer read; generated startup returned 404, no repin. Global canonical main 09d07028f20bdad72ced5502dd7f26d522fb60b7 entries read at immutable ref; global V4 and ACTIVE worldview read. Predecessor R875 immutable 2baa9be724c22f92987b699ddf224c3815d8a301:research_notes/portable_direct/R875_SHARP_REPRESENTATIVE_RECURSIVE_COMPOSITION.md, R872 e8f634e2621f8196eb2fdbcdad6b2e049c267a1f and R873 c4e6da54b2a607d32fa65d08116a5e1582e75855 read for load-bearing proofs.

## Theorem
For every finite loopless bipartite relation multigraph with explicit finite distinct integer domains and integer edge targets, let S(x)=sum_e |x_u+x_v-t_e|. Given integer K>=0 and arbitrary binary-encoded integer unary costs, compute the exact histogram of assignments of slack k for every 0<=k<=K and the minimum cost and one realizing assignment at each k. This is deterministic K-only FPT, f(K) poly(explicit input bit length), using R868 feasibility/witness, R872 weighted cluster expansion, R873 oriented min-plus optimization (or R875 representative composition), and a published unbreakable-decomposition theorem. This is a proof of a bipartite subclass result, not a claim for general signed/nonbipartite networks. The test below exercises component ownership and table semantics, not the full FPT decomposition generator or full FPT solver.

## 1. One global scalar anchor, all local palettes parameter bounded
Handle disconnected components separately by ordinary nonnegative-budget count/min-plus convolution. For a connected graph, get any reference feasible X using R868; if none, zero histogram. Fix a bipartition sign s_v=+-1, s_u=-s_v on edges. Let y_v=s_v(x_v-X_v), c_e=X_u+X_v-t_e, k0=S(X), B=K+k0<=2K. For every feasible x, sum_e |y_u-y_v|<=B by triangle inequality. For B=0 propagate a constant label and evaluate all explicit feasible anchors directly. Otherwise choose one vertex a, enumerate r=y_a from its explicit transformed domain. Along any graph path |y_v-r|<=B, so every y_v lies in palette [r-B,r+B] intersect its domain, and pin y_a=r. Each global solution belongs to exactly one anchor run. Palette size <=2B+1. Arbitrary domain holes and large integer scales are preserved; this step avoids multiplication of D-sized anchors over recursively many interfaces.

## 2. Use existing graph structure theorem, not an invented decomposition
Cygan et al., Randomized contractions meet lean decompositions, ACM TALG, arXiv:1810.06864, gives in 2^{O(B log B)} poly(n) a tree decomposition with adhesion at most B and bags (B,B)-vertex-unbreakable. This implies the weaker edge-unbreakability with q=B: for a cut (L,R) crossing at most B edges, take endpoints in R of crossing edges and add them to L, forming a vertex separation of order <=B. If both original bag sides exceed B, both enlarged separation sides do too, contradiction. For parallel edges, apply decomposition to underlying simple graph; every small cut in original multigraph is also small there. Alternatively the preprint Soh Kumabe, Single-Exponential FPT Algorithms for Minimum Bisection and Matching Cut via a New Unbreakable Decomposition, arXiv:2611.05982 (2026-11-04), states an edge-unbreakable construction with q=2B, adhesion <=2B in single-exponential parameter time. No claim of new structural decomposition or single-exponential overall solver. Sources: https://arxiv.org/abs/1810.06864 ; https://arxiv.org/abs/2611.05982 (HTML lines 39–53). The prior published theorem suffices.

For a bag W contained in a decomposition bag, all global feasible assignments satisfy: if |W|>(B+1)q, there is a unique background b with <=q exceptions. Indeed, deleting all edges with unequal y leaves at most B+1 connected components in connected G, hence at most B+1 distinct labels. Each label-class cut has <=B crossing edges; a largest class in W has >q vertices, so its complement in W has <=q. Uniqueness follows |W|>2q (B>=1). The graph-unbreakability property is inherited by subsets, even if induced bag graph is disconnected. This is a globally necessary filter, not an assertion that all feasible partial solutions admit a global extension.

## 3. Component refinement and unique factor ownership
Root the tree decomposition, bag beta(t), descendant vertex union V_t, adhesion A_t=beta(t) intersect beta(parent(t)) (empty at root). Standard running intersection implies each component C of G[V_t minus A_t] has N(C) subset A_t. Define H=C intersect beta(t) (owned bag vertices), P=N(C) (boundary), W=H union P subset beta(t). For every child j, take all connected components C' of G[V_j minus A_j] lying in C; they partition C minus H. Proof: child interiors disjoint, contain no bag vertex of t and have no cross edges to another child interior, by edge coverage and running intersection. Each is connected so belongs to a unique C; every vertex of C minus H is in exactly one child interior. N(C') subset W: it lies in beta(t) and is adjacent to C', so is either in H or P. Child scopes size <=adhesion a. If H is empty, C equals one child component; the recurrence still valid. Splitting by actual interior connected components is essential; a whole disconnected child would not supply a path between attachments.

Define table on (t,C) for fixed values on P. Count/minimize assignments of vertices in C; charge unary costs only in C and every original edge with at least one endpoint in C (the other is in C or P). No boundary-boundary edge is charged. Direct factors are unary costs/domain at H, pin constraints at P without cost, all original indexed edges with both endpoints in W and at least one in H. Each child table factor charges all edges with at least one endpoint in C' and unary costs in C'. These sets are pairwise disjoint and exhaustive: classify by whether a vertex lies in a child interior or H; cross-child edges impossible, P-P excluded. Each original vertex unary and each indexed edge charged once at root. Fixed parent boundary labels shared without duplicating counts. For each W label assignment, multiply/convolve child histograms and min-plus convolve costs with direct factors; sum counts and take minima over W assignments. Original witnesses recovered by argmins or count self-reduction. There are at most n times the number of tree nodes component subproblems; each boundary table has at most (2B+1)^a signatures. Compute once bottom-up, reuse for all parent queries; no recursive multiplication of scalar domain sizes.

## 4. Local charged factor variation and connected augmented bag
For each component subproblem build a simple augmented graph on W by direct original edges (forget multiplicity only for adjacency) and clique on each distinct child scope. It is connected when W nonempty: any path in C union P projects to a walk on W by replacing excursions through one connected child component by clique edges; every boundary vertex has neighbor in C. W empty cannot occur for nonempty connected C unless H,P empty and C is a whole child component with no neighbors; pass such a subproblem through its unique child. Root connected graph ensures this exception is harmless.

For any local realization of actual slack <=K, its original edge subset E_C has sum reference variation <= K+sum_{e in E_C}|c_e|<=B. For every child scope whose labels are nonconstant, choose a path through that child between two differing endpoints, of variation >=1. Child paths and direct edges are disjoint edge sets by section 3. Therefore
V*=sum_{direct edges}|y_u-y_v| + number of nonconstant child scopes <=B.
This is a necessary filter, not a new actual slack cost. Direct edges with both endpoints pinned in P are excluded from charge and graph. Unary factors have no variation. If W small (<= (B+1)q), explicitly enumerate its bounded palette labels. If large, use the globally necessary unique background and <=q exceptions, and enforce it even for partial tables. This may exclude local solutions not compatible with global constraints, but cannot exclude any actual globally feasible assignment, and retained local assignments are genuine. By induction every full feasible solution is counted exactly once, no infeasible root solution added, and optimal cost is exact.

For a large W, polymer supports are connected components of exceptional vertices in augmented graph. Distinct polymers cannot touch the same factor. Each nonempty proper support has a crossing augmented edge, so its charged variation >=1, even if that crossing is only from a child scope. A support with <=q vertices and v<=B has at most a' B distinct outside neighbors and <=(a')^2 B crossing simple edges, a'=max(2,a); each crossing factor consumes at least one unit of v and has scope size <=a'. Enumerate connected labelled supports by R872 include/exclude frontier, at most 2^{q+(a')^2 B+1}(2B+1)^q candidates containing any one vertex. Filter true local variation, pins, and domain factors, retain original factor identities. Conflict degree <= (q+a'B) times this bound. The same R872 count with integer encoding, forced zero baseline factor repair and connected-support logarithm applies to these factors, since the proof only uses disjoint affected factors, bounded interaction degree and positive integer variation. Choose H0> product of original domain sizes, count digits through K; coefficient bit length polynomial-times-parameter. R873 min-plus replacement handles arbitrary costs and baseline residuals (including negative residual changes) using oriented upgrade conflicts; upgrade scope <=a', hence maximum outdegree bounded by the same parameter function times a'(K+1), while polymer incoming degree may be large. Its finite key ranges and R875 representative rows provide exact local optima and argmins. Parent pin constraints are ordinary unary 0/1 factors, not additional costs. The proofs depend only on factor incidence and actual nonnegative slack, not parent induced graph connectivity. A local oracle need not supply an unfiltered histogram of all partial assignments; global-solution-preserving restricted tables are sufficient.

## 5. Complexity and scope
Global anchor runs <= explicit domain size at a. Number of subproblems polynomial in n and decomposition size; table rows <=(2B+1)^a each. Per row, small-bag explicit work or large-bag R872/R873 is f(B,q,a,K) poly(input, child table sizes), with child tables read as already computed arrays (do not recurse per query). Counts bounded by product of original domain sizes, cost and slack integers polynomial in input bit length, original witness pointers polynomial-times-parameter. q,a<=B from the published decomposition, so total deterministic FPT in K only, including reference feasibility (R868), graph transformation, decomposition, exact arithmetic and recovery. No single exponential K claim; nested parameter functions can be large. This resolves the prior R875 original-factor ownership and cross-region candidate interaction obstacle for bipartite graphs. It does not handle nonbipartite sign frustration: an ordinary double cover loses antisymmetry if solved without coupling opposite copies. Next prove a signed decomposition or a valid coupled lift, and implement full FPT decomposition/transition on representative instances. Raw edge residuals recover from returned original witnesses; histograms do not claim universal joint-observer fidelity.

## 6. Author exact checks
The deterministic JS below tests graph decomposition validity, edge/unary ownership, recursive component table convolution, global anchor palette and globally necessary majority pruning. Small cases independently exhaust all original assignments and all small cuts to validate chosen q. Costs include signed 61-digit integers. Large case has 20 K4,4 blocks sharing a pinned-interface vertex and 40 pendant edges. A cut of capacity <=2 cannot split any block (edge connectivity 4), hence all 20 blocks constant for slack <=2; leaves contribute independent unit changes. Exact counts 2 binom(40,k), min k for k<=2 with cost sum of binary labels. The supplied decomposition has disconnected interiors and empty-owned intermediate bags. The test enumerates small bag and minority-cardinality rows directly, not the FPT polynomial/representative kernels or the published decomposition constructor. No independent review.

```json
{
  "stats": {
    "cases": 100,
    "brute_assignments": 56670,
    "component_nodes": 381,
    "disconnected_interiors": 1,
    "empty_owned_bags": 120,
    "table_calls": 1391,
    "bag_rows": 18991,
    "large_bag_rows": 2979,
    "small_bag_rows": 16012,
    "majority_pruned": 12648,
    "variation_pruned": 14359,
    "owned_edges": 1067,
    "owned_unaries": 821,
    "exact_histogram_entries": 240
  },
  "large": {
    "vertices": 181,
    "edges": 360,
    "bags": 62,
    "leaves": 40,
    "histogram": [
      {
        "count": "2",
        "min": "0"
      },
      {
        "count": "80",
        "min": "1"
      },
      {
        "count": "1560",
        "min": "2"
      }
    ],
    "delta": {
      "cases": 0,
      "brute_assignments": 0,
      "component_nodes": 81,
      "disconnected_interiors": 1,
      "empty_owned_bags": 20,
      "table_calls": 162,
      "bag_rows": 1682,
      "large_bag_rows": 1480,
      "small_bag_rows": 202,
      "majority_pruned": 4600,
      "variation_pruned": 1440,
      "owned_edges": 360,
      "owned_unaries": 181,
      "exact_histogram_entries": 0
    }
  },
  "assertion_failures": 0
}
```

```javascript
function verify876(){
 const assert=(x,m)=>{if(!x)throw Error(m)}, seq=n=>Array.from({length:n},(_,i)=>i);
 let seed=876;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 let stats={cases:0,brute_assignments:0,component_nodes:0,disconnected_interiors:0,empty_owned_bags:0,table_calls:0,bag_rows:0,large_bag_rows:0,small_bag_rows:0,majority_pruned:0,variation_pruned:0,owned_edges:0,owned_unaries:0,exact_histogram_entries:0};
 const union=(a,b)=>new Set([...a,...b]), intersect=(a,b)=>new Set([...a].filter(x=>b.has(x))), sub=(a,b)=>new Set([...a].filter(x=>!b.has(x)));
 function run(G,q,K,brute=true){
  let {n,E,D,cost,s,bags,parent}=G,k0=E.reduce((z,e)=>z+Math.abs(e[2]),0),B=K+k0, N=seq(n), adj=N.map(()=>[]);
  E.forEach(([u,v],i)=>{assert(s[u]===-s[v],"bipartition");adj[u].push(v);adj[v].push(u)});
  assert(k0<=K&&D.every(d=>d.includes(0)),"reference");
  const comps=U=>{let unseen=new Set(U),out=[];while(unseen.size){let u=unseen.values().next().value,C=new Set([u]),st=[u];unseen.delete(u);while(st.length)for(let v of adj[st.pop()])if(unseen.delete(v)){C.add(v);st.push(v)}out.push(C)}return out};
  assert(comps(new Set(N)).length===1,"connected");
  let bs=bags.map(a=>new Set(a)), children=bs.map(()=>[]);parent.forEach((p,i)=>{if(p>=0)children[p].push(i)});
  let V=bs.map(b=>new Set(b));for(let i=V.length-1;i>0;i--)V[parent[i]]=union(V[parent[i]],V[i]);
  let A=bs.map((b,i)=>i?intersect(b,bs[parent[i]]):new Set()), ownE=new Map(),ownV=new Map(),nodes=[];
  for(let u of N){let occ=new Set(seq(bs.length).filter(i=>bs[i].has(u)));assert(occ.size,"bag coverage");let tops=[...occ].filter(i=>!occ.has(parent[i]));assert(tops.length===1,"running intersection")}
  for(let [u,v] of E)assert(bs.some(b=>b.has(u)&&b.has(v)),"edge coverage");
  if(brute)for(let m=0;m<2**n;m++){let cut=E.reduce((z,[u,v])=>z+(((m>>u)^(m>>v))&1),0);if(cut<=B)for(let b of bs){let l=[...b].filter(u=>m&(1<<u)).length;assert(Math.min(l,b.size-l)<=q,"unbreakability")}}
  function build(t,C){
   let H=intersect(bs[t],C),P=new Set();for(let u of C)for(let v of adj[u])if(!C.has(v))P.add(v);
   assert([...P].every(v=>A[t].has(v)),"boundary subset");
   let W=union(H,P), ch=[];
   for(let j of children[t]){
    let cc=comps(sub(V[j],A[j]));if(cc.length>1)stats.disconnected_interiors++;
    for(let X of cc)if([...X].some(v=>C.has(v))){assert([...X].every(v=>C.has(v)&&!H.has(v)),"child component containment");ch.push(build(j,X))}
   }
   let cover=new Set(H);for(let z of ch){assert(![...z.C].some(v=>cover.has(v)),"overlap");cover=union(cover,z.C);assert([...z.P].every(v=>W.has(v)),"child scope")}
   assert(cover.size===C.size,"partition");let direct=E.map((e,i)=>[e,i]).filter(([[u,v]])=>W.has(u)&&W.has(v)&&(H.has(u)||H.has(v)));
   for(let u of H)ownV.set(u,(ownV.get(u)||0)+1);
   for(let [,i] of direct)ownE.set(i,(ownE.get(i)||0)+1);
   let z={t,C,H,P,W,ch,direct,memo:new Map()};nodes.push(z);stats.component_nodes++;if(!H.size)stats.empty_owned_bags++;return z
  }
  let root=build(0,new Set(N));assert(ownV.size===n&&[...ownV.values()].every(v=>v===1),"unary ownership");assert(ownE.size===E.length&&[...ownE.values()].every(v=>v===1),"edge ownership");stats.owned_edges+=E.length;stats.owned_unaries+=n;
  const zero=()=>seq(K+1).map(()=>({n:0n,m:null})),put=(a,k,num,c)=>{a[k].n+=num;if(a[k].m===null||c<a[k].m)a[k].m=c}, conv=(a,b)=>{let o=zero();for(let i=0;i<=K;i++)if(a[i].n)for(let j=0;i+j<=K;j++)if(b[j].n)put(o,i+j,a[i].n*b[j].n,a[i].m+b[j].m);return o};
  let total=zero(),y=Array(n).fill(0);
  function solve(z,r,pin){
   let P=[...z.P].sort((a,b)=>a-b),key=[r,...P.map(v=>pin.get(v))].join(",");if(z.memo.has(key))return z.memo.get(key);stats.table_calls++;
   let o=zero(),W=[...z.W],palette=seq(2*B+1).map(i=>r-B+i),opts=new Map(W.map(v=>[v,D[v].filter(a=>Math.abs(a-r)<=B&&(v!==0||a===r)&&(!pin.has(v)||a===pin.get(v)))])),val=new Map(),large=W.length>(B+1)*q;
   if([...opts.values()].some(a=>!a.length)){z.memo.set(key,o);return o}
   function consume(){
    stats.bag_rows++;if(large)stats.large_bag_rows++;else stats.small_bag_rows++;
    let vv=0,k=0,c=0n;for(let [[u,v,h]] of z.direct){vv+=Math.abs(val.get(u)-val.get(v));k+=Math.abs(h+s[u]*(val.get(u)-val.get(v)))}
    for(let child of z.ch){let a=[...child.P].map(v=>val.get(v));if(a.some(v=>v!==a[0]))vv++}
    if(vv>B){stats.variation_pruned++;return}if(k>K)return;
    for(let v of z.H)c+=cost[v][D[v].indexOf(val.get(v))];
    let a=zero();put(a,k,1n,c);for(let child of z.ch)a=conv(a,solve(child,r,new Map([...child.P].map(v=>[v,val.get(v)]))));
    for(let j=0;j<=K;j++)if(a[j].n)put(o,j,a[j].n,a[j].m)
   }
   if(!large){function rec(i){if(i===W.length){consume();return}let v=W[i];for(let x of opts.get(v)){val.set(v,x);rec(i+1)}}rec(0)}
   else for(let b of palette){
    // Test-only enumeration by minority cardinality; not the FPT polymer implementation.
    function rec(i,j){if(i===W.length){consume();return}let v=W[i];for(let x of opts.get(v)){let k=j+(x!==b);if(k>q){stats.majority_pruned++;continue}val.set(v,x);rec(i+1,k)}}rec(0,0)
   }
   z.memo.set(key,o);return o
  }
  for(let r of D[0]){let a=solve(root,r,new Map());for(let k=0;k<=K;k++)if(a[k].n)put(total,k,a[k].n,a[k].m)}
  if(brute){let w=zero();function rec(i){if(i<n){for(let a of D[i]){y[i]=a;rec(i+1)}return}stats.brute_assignments++;let k=E.reduce((z,[u,v,h])=>z+Math.abs(h+s[u]*(y[u]-y[v])),0);if(k<=K)put(w,k,1n,N.reduce((z,v)=>z+cost[v][D[v].indexOf(y[v])],0n))}rec(0);for(let k=0;k<=K;k++)assert(w[k].n===total[k].n&&w[k].m===total[k].m,"root exact histogram");stats.exact_histogram_entries+=K+1}
  return total.map(a=>({count:String(a.n),min:a.m===null?null:String(a.m)}))
 }
 for(let t=0;t<100;t++){
  let n=5+rnd(4),s=seq(n).map(i=>i%2?1:-1),E=[];for(let i=1;i<n;i++)E.push([i-1,i,0]);for(let u=0;u<n;u++)for(let v=u+2;v<n;v++)if(s[u]!==s[v]&&rnd(3)===0)E.push([u,v,0]);
  let K=1+rnd(2);for(let i=0;i<rnd(K+1);i++)E[rnd(E.length)][2]=rnd(2)?1:-1;
  let D=seq(n).map(()=>rnd(2)?[0,1]:[-1,0,1]),cost=D.map(d=>d.map(()=>BigInt(rnd(15)-7)*(10n**BigInt(rnd(2)?0:60))));
  // Root/one child with a redundant intermediate bag, plus optional component splitting.
  let a=1+rnd(n-1),root=seq(a),bags=[root,root,seq(n)],parent=[-1,0,1];
  let B=K+E.reduce((z,e)=>z+Math.abs(e[2]),0),q=0;for(let m=0;m<2**n;m++){let cut=E.reduce((z,[u,v])=>z+(((m>>u)^(m>>v))&1),0);if(cut<=B)for(let b of bags){let l=b.filter(u=>m&(1<<u)).length;q=Math.max(q,Math.min(l,b.length-l))}}
  run({n,E,D,cost,s,bags,parent},q,K);stats.cases++
 }
 let E=[],s=[1],bags=[[0],[0]],parent=[-1,0],n=1,leaves=40;
 for(let j=0;j<20;j++){let L=[0],R=[];for(let i=0;i<3;i++){L.push(n++);s.push(1)}for(let i=0;i<4;i++){R.push(n++);s.push(-1)}for(let u of L)for(let v of R)E.push([u,v,0]);let p=bags.length;bags.push([...L,...R]);parent.push(1);
  for(let u of [L[1],R[0]]){let v=n++;s.push(-s[u]);E.push([u,v,0]);bags.push([u,v]);parent.push(p)}
 }
 let D=seq(n).map(()=>[0,1]),cost=D.map(()=>[0n,1n]),before={...stats},large=run({n,E,D,cost,s,bags,parent},2,2,false);
 assert(large.map(a=>a.count).join(",")==="2,80,1560","large count");assert(large.map(a=>a.min).join(",")==="0,1,2","large min");
 return {stats,large:{vertices:n,edges:E.length,bags:bags.length,leaves,histogram:large,delta:Object.fromEntries(Object.keys(stats).map(k=>[k,stats[k]-before[k]]))},assertion_failures:0}
}
console.log(JSON.stringify(verify876(),null,2));
```
