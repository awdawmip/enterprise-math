# EC49GDX — Precision-independent cut graph lower bounds via auxiliary path hierarchies

AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External discrete Hall auxiliary model; no physical BRC computation or native transfer. Predecessor 9de7975af620d979571d1f1fc5ead9b8e237800e:research_notes/portable_direct/EC49GDW_AUXILIARY_SEPARATOR_REAL_GRAPH_BOUND.md (blob 31389d1309dc24a74f93a9500fa718708051569a). Preserve GDV independent perfect-matching family and GDU real-observer criterion. Earlier frozen generator seed 20261128, 350 models, 1002 queries and trajectory unchanged; no repeat replay. Current behavioral sources: global entry pair verified identical blobs at immutable main 07cb455d58984fe0ab9f09afcf4aa8180b6484fc; EM control Source 683fb36f7b22597e051263c4dbcdf6df75ac10e1. Global P000 V4, Source V5, ACTIVE worldview, residual and joint relation preservation, portable and method contracts read in applicable scope.

Control: topic read r4-20261129-2026Z-ec49as-topic-read SUCCEEDED at 2026-11-29T20:26:17.118741Z, directory absent at Source 683fb36f7b22597e051263c4dbcdf6df75ac10e1, native owner projection not evaluated. Bounded inventory r4-20261129-2026Z-owner-view last observed WAITING_RESOURCE / EVENT_READ_CONTROL_BUSY, same read-only request auto-resumes, no new request or claim. Own private research session not verified. Independent non-overwriting portable branch, Activity association and canonical integration pending. No new physical BRC operations; BRC16943 original archive unverified, historical 25<=M14<=27 and next structure 2046 unchanged.

## 1. Statement

Use the GDW family: a roots A and b even targets B, a,b proportional to k=a+b. For each root p independently choose a perfect matching M_p of B; one label {p,q,z} per pair, root capacity b/2, target capacity zero. For a terminal assignment selecting only p among roots and excluding q,z among targets, h=1 if matched and h=2 otherwise. Q=a*binom(b,2) such queries distinguish N=((b-1)!!)^a models with identical capacities, log N=Omega(k^2 log k). At radius one the real observer criterion implies K(U)=Phi(U)-Phi(empty)=h(U) if h<=1 and K(U)>1 otherwise. Only threshold signatures are needed for our lower bound.

Consider a directed graph of at most E nonnegative finite real-capacity arcs, k terminals and fixed source/sink, with arbitrary auxiliaries. Delete isolated auxiliary vertices. Let H be the undirected simple graph induced by the remaining auxiliaries (ignore orientation and parallel edges). Suppose deleting an auxiliary core C of size <=s leaves a forest. Root each tree arbitrarily and partition its vertices into vertex-disjoint downward paths. Contract each path; the resulting rooted forest of paths has maximum root-to-leaf number of paths <=L, where L>=1 (empty forest allowed with L=1). This is a topology parameter, not a cap on path length. For a uniform class of such networks the number of signatures is bounded by

    2^{O(E (L+1) [log(k+E+2)+s])}.

Consequently, representing every matching model requires

    E (L+1) [log(k+E+2)+s] = Omega(k^2 log k).

Absolute constants; no capacity margin, bit complexity, integrality or rationality assumptions. In particular for constant L and s=O(log k), worst-case edge count is Theta(k^2). Upper bound is the original independent-label auxiliary representation, whose auxiliary graph is edgeless, L=1, C empty. This includes arbitrarily long paths, caterpillars rooted at one backbone end (L<=2), and disjoint unions thereof, even when GDW's single separator parameter chi grows faster than log k. For a path of n vertices, deleting c leaves a component of size >=(n-c)/(c+1), so chi>=2sqrt(n+1)-2. Thus the new class is genuinely beyond the GDW criterion. It also covers a forest after removal of a logarithmic core, including cycles through that core.

## 2. Path clamp lemma (exact real capacities)

Fix a terminal assignment U and a core-side assignment c. On an auxiliary path indexed in order from lower endpoint toward upper endpoint, let unary costs be u_i(0),u_i(1), including contributions of all already eliminated off-path child subtrees. Let a_i be total arc capacity i->i+1, b_i capacity i+1->i; both nonnegative; parallel arcs summed, absent directions zero. Let F_i(x) be the conditional minimum on the first i vertices with endpoint side x (0 sink, 1 source). Then

    F_{i+1}(0)=u_{i+1}(0)+min(F_i(0),F_i(1)+a_i)
    F_{i+1}(1)=u_{i+1}(1)+min(F_i(0)+b_i,F_i(1)).
    D_i=F_i(1)-F_i(0), d_i=u_i(1)-u_i(0)
    D_{i+1}=d_{i+1}+clamp(D_i,-a_i,b_i).

Proof of last equality: min(b_i,D_i)-min(0,D_i+a_i) is -a_i for D_i<=-a_i, D_i for -a_i<=D_i<=b_i and b_i for D_i>=b_i. Boundary equalities coincide. D_1=d_1.

When unary costs are affine forms on a fixed capacity sign cell, D_i must select one of at most 2i-1 affine forms:

    sum_{j=1}^i d_j,
    -a_{t-1}+sum_{j=t}^i d_j or b_{t-1}+sum_{j=t}^i d_j  (2<=t<=i).

This is the last-clamp identity: each interior step adds d, and each saturation resets the incoming difference to its boundary. This is not an assumption that the whole minimum-cut value has polynomially many affine pieces. Compare all possible D_i forms with the two boundaries for the next step, also with the two boundary-edge capacities to the parent (at the upper endpoint), or zero at a component root. At most O(n_path^2) affine hyperplanes suffice per U,c. On every resulting sign cell (including equality faces), a deterministic recurrence chooses fixed linear/affine forms for both F_i states and for the two conditional messages to the parent. The same holds for min(F_n(0),F_n(1)) at the root. This proof works for arbitrary unary affine costs on the cell, including negative differences. No quantization of weights.

## 3. Hierarchical counting proof

Fix a labeled topology with m<=E arc-capacity variables and at most k+2+2E nonisolated vertices. Choose C, rooted forest and path partition deterministically depending on topology, not capacities. There are at most (E+1)(k+2+2E)^{2E} ordered-list topologies (dummy auxiliary labels permitted). Treat source, sink, terminals and C as fixed during each conditional cut. Assign every arc incident to a forest vertex to its deepest path endpoint; arcs between adjacent paths belong to the child, and arcs internal to a path to that path. Arcs with no forest endpoint form a separate linear term. There are no edges between incomparable child subtrees. At a path P, m_P is the number of arc variables assigned anywhere in its descendant path subtree, including the edge(s) to its parent. The conditional messages depend only on these variables for each fixed U,c and parent side. Each arc is counted for at most L ancestor paths, hence sum_P m_P<=LE.

Process paths in postorder. On any already constructed sign cell the child messages for every U,c are fixed affine forms of their subtree variables; incorporate them into the unary costs of the parent path. By section 2, refining by at most M_P=O((Q+1)2^s(n_P+1)^2) hyperplanes in at most m_P variables makes the new conditional messages fixed affine forms. Here n_P<=2E and Q<=k^3. Using the GDW sign-pattern bound including equalities, (1+2M_P)^{m_P}, each refinement increases the number of cells by at most this factor, even if the previous cell is constrained or the arrangement degenerate. Coefficients can differ between old cells, but the bound is uniform. A path with m_P=0 requires no capacity-variable sign refinement. Summing the logarithm over paths costs O(LE [log(k+E+2)+s]).

After processing, for each U,c the conditional minimum is a fixed affine form throughout each cell: sum of the independent forest-root minima and the term from arcs without forest endpoints. The full Phi(U) is the minimum over at most 2^s core assignments. To classify Phi(U)-Phi(empty)<=1, refine each cell using pairwise empty-core differences and U-core minus empty-core differences minus one. At most (Q+1)2^{2s} hyperplanes in m<=E variables suffice, as in GDW. This adds O(E[log(k+E+2)+s]) to log signature count, including exact equality cases. Adding the topology count proves section 1. The lower bound follows from the matching signatures, not an assertion that all arbitrary forest networks realize matching models.

For a forest of unrestricted branching, choose a heavy child (largest vertex subtree) at each node; heavy-edge paths yield L<=1+floor(log_2 n) since crossing a light child at least halves subtree size. With s=0 and E<=k^2, the theorem only yields Omega(k^2/log k), not the quadratic bound for arbitrary trees. This delineates the remaining combinatorial obstacle. For bounded-treewidth general graphs the argument does not automatically apply: the forest-after-small-core hypothesis is real, and conditional multi-state path messages need a new control of candidate affine forms.

## 4. Exact computation (new supplementary inputs, not frozen replay)

The following self-contained JavaScript was actually executed using integer arithmetic. Path domain: all lengths 1..4, all unary differences in {-1,0,1} with nonnegative unary realization, and all independent bidirectional capacities in {0,1}. For each path check both endpoint minima by exhaustive assignment, and every clamp recurrence and last-clamp candidate membership. Caterpillar domain: 128 deterministic networks with four backbone nodes, one leaf per node, four terminals, both directions of all indicated arcs given integer capacities 0..4; all 16 terminal assignments. Each leaf is eliminated conditionally, and the backbone DP is compared against all 256 auxiliary assignments. These are finite verification domains, not proofs of the counting theorem or independent frozen-generator validation.

```javascript
function pathDP(unary, links, counts) {
  let f=[...unary[0]], cand=[f[1]-f[0]];
  for(let i=1;i<unary.length;i++){
    const [a,b]=links[i-1], [u0,u1]=unary[i], d=u1-u0;
    const D=f[1]-f[0];
    const next=[u0+Math.min(f[0],f[1]+a),u1+Math.min(f[0]+b,f[1])];
    cand=[...cand.map(x=>x+d),d-a,d+b];
    if(next[1]-next[0]!==d+Math.max(-a,Math.min(b,D))||!cand.includes(next[1]-next[0]))throw Error("clamp");
    if(counts)counts.clamp++;
    f=next;
  }
  return f;
}

function brute(unary,edges,counts){
  const n=unary.length;let f=[Infinity,Infinity];
  for(let m=0;m<(1<<n);m++){
    let val=0;
    for(let i=0;i<n;i++)val+=unary[i][(m>>i)&1];
    for(const [i,j,a,b] of edges){let x=(m>>i)&1,y=(m>>j)&1;val+=x>y?a:x<y?b:0;}
    const s=(m>>(n-1))&1;f[s]=Math.min(f[s],val);counts.assignments++;
  }return f;
}

function run(){
  const p={instances:0,clamp:0,assignments:0,endpoint:0},t={instances:0,clamp:0,assignments:0,endpoint:0};
  for(let n=1;n<=4;n++)for(let u=0;u<3**n;u++)for(let w=0;w<4**(n-1);w++){
    let U=[],L=[],E=[];
    for(let i=0;i<n;i++){let d=Math.floor(u/3**i)%3-1;U.push([Math.max(0,-d),Math.max(0,d)]);}
    for(let i=0;i<n-1;i++){let x=Math.floor(w/4**i)%4;L.push([x&1,x>>1]);E.push([i,i+1,x&1,x>>1]);}
    const got=pathDP(U,L,p),want=brute(U,E,p);
    if(got.some((x,i)=>x!==want[i]))throw Error("path");
    p.instances++;p.endpoint+=2;
  }
  let state=20261129;const rnd=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>16)%5;};
  // Leaves 0..3, backbone 4..7, one leaf per backbone vertex.
  for(let test=0;test<128;test++){
    const E=[],L=[],B=[],T=[];
    for(let j=0;j<4;j++){let a=rnd(),b=rnd();B.push([a,b]);E.push([j,j+4,a,b]);}
    for(let j=4;j<7;j++){let a=rnd(),b=rnd();L.push([a,b]);E.push([j,j+1,a,b]);}
    for(let i=0;i<8;i++){let v=[];for(let j=0;j<4;j++)v.push([rnd(),rnd()]);T.push(v);}
    for(let m=0;m<16;m++){
      let U=T.map(v=>[v.reduce((z,[a,b],j)=>z+(((m>>j)&1)?b:0),0),v.reduce((z,[a,b],j)=>z+(((m>>j)&1)?0:a),0)]);
      let reduced=U.slice(4).map((v,j)=>[v[0]+Math.min(U[j][0],U[j][1]+B[j][0]),v[1]+Math.min(U[j][0]+B[j][1],U[j][1])]);
      let got=pathDP(reduced,L,t),want=brute(U,E,t);
      if(got.some((x,i)=>x!==want[i]))throw Error("caterpillar");
      t.instances++;t.endpoint+=2;
    }
  }
  return {path:p,caterpillar:t,mismatches:0};
}
console.log(JSON.stringify(run()));

```

Actual output:
```json
{
  "path": {
    "instances": 5655,
    "clamp": 16452,
    "assignments": 86550,
    "endpoint": 11310
  },
  "caterpillar": {
    "instances": 2048,
    "clamp": 6144,
    "assignments": 524288,
    "endpoint": 4096
  },
  "mismatches": 0
}
```

## 5. Recovery frontier

Continue from the path clamp lemma and hierarchical count, not a rerun of the GDV normal form or GDW finite checks. Main open question: remove L dependence for unrestricted auxiliary trees, or exhibit a family showing that branching creates genuine extra sign complexity. A possible next route is an exact bound on multi-state boundary messages for width-two path decompositions, or a disjointness theorem for unit cuts within the same root. General arbitrary-real graph quadratic lower bound remains OPEN. Do not infer native physical equivalence from this auxiliary result.
