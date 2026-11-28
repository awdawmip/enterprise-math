# R877 — Two-reference signed bag gauges and K-only exact counting/optimization for arbitrary integer relation graphs

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Informed independent portable auxiliary integer model; no native BRC/Port attribution or shared Task claim. Own historical recovery metadata verified: EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91, execution_authorized=false. Current owner read r3-20261129-r877-running-read WAITING_RESOURCE / SOURCE_LOCK_BUSY at latest observed receipt, no inference of empty RUNNING or ownership. Global main 61f5bf022f2a251690bd8bd7d0aad126083ffbc8, entry pair verified at immutable ref, global P000 V4 and ACTIVE worldview read. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389 P000 V5 and joint observer read; generated startup and separate residual companion paths returned 404, no repin. Current continuation/portable/method and activity rules read. Predecessor exact source: 07c1e6045b371322a3df93484f2a4630c900441c:research_notes/portable_direct/R876_RECURSIVE_UNBREAKABLE_BAG_BIPARTITE_FPT.md. Reuse exact R868 (37285cc9cb2e596413bf7f89919e331c7f687c26), R872 (e8f634e2621f8196eb2fdbcdad6b2e049c267a1f), R873 (c4e6da54b2a607d32fa65d08116a5e1582e75855) at the previously established scopes. No new external theorem claim: Cygan et al., Randomized contractions meet lean decompositions, https://arxiv.org/abs/1810.06864 (abstract verified again, adhesions <=k and (i,i)-unbreakable for 1<=i<=k). R868 relies on Razgon–O'Sullivan Almost 2-SAT FPT, https://arxiv.org/abs/0801.1300.

## 1. Theorem and reference palette

For every finite loopless undirected indexed relation multigraph G, explicit finite distinct integer domains D_v, integer edge targets t_e, arbitrary binary-encoded integer unary costs c_v, and integer K>=0, let S(x)=sum_e |x_u+x_v-t_e|. Compute the exact count N_k of assignments with S=k, minimum unary cost M_k, and one realizing witness when nonempty, for every 0<=k<=K. This is deterministic K-only FPT, f(K) poly(explicit input bit length), by R868, R872/R873 combinatorial kernels, R876 component ownership, the published unbreakable decomposition, and the signed-bag argument below. Empty domains give zero. Handle connected components by ordinary nonnegative-budget count/min-plus convolution; bipartite components use R876. The new proof concerns connected nonbipartite components.

Find a feasible X by R868 or return zero. Put d_v=x_v-X_v, c_e=X_u+X_v-t_e, k0=S(X), B=K+k0<=2K. Each feasible d satisfies V(d)=sum_e |d_u+d_v|<=B. For each vertex v choose a shortest path to a fixed simple odd cycle (if already on cycle, empty path). Traverse path, cycle and reverse path, giving an odd closed walk at v. Alternating summation of d_i+d_j on successive edges gives 2d_v. Each edge occurs at most twice, so 2|d_v|<=2V(d)<=2B. Thus all feasible d_v in [-B,B] intersect the translated explicit domain. No global D-sized anchor is needed. For B=0, d=0 uniquely in nonbipartite component; evaluate directly. Throughout, original residuals are c_e+d_u+d_v, never replaced by the structural charges below.

## 2. Unbreakable bags and magnitude majority

For B>=1 use the Cygan et al. decomposition on the underlying simple original graph with parameter 2B, adhesion a<=2B, bags (q,2B)-edge-unbreakable with q=2B by the vertex-to-edge argument of R876 section 2. Every cut of the multigraph of capacity <=2B also has capacity <=2B in the simple graph. Each bag subset inherits this property. R876 section 3 applies unchanged: root decomposition, split each descendant interior into true connected components C, H=C intersect bag, P=N(C) subset adhesion, W=H union P. Child components partition C minus H, each child scope lies in W and has <=a vertices. Direct indexed edges have both ends in W and at least one in H. Charge each original unary once (at H), each edge once, child factors include internal and cross edges, never P-P. If W empty pass to its unique child; small W, |W|<=max(B+1,4)q, enumerate translated palette explicitly. Only large W needs the new lemma.

On any edge, ||d_u|-|d_v||<=|d_u+d_v|. Every magnitude-class cut has at most B crossing edges. There are <=B+1 possible magnitudes globally. On large W some class has >q vertices, hence its complement has <=q. Because |W|>4q, the background magnitude m is unique. For m=0, at most q vertices have nonzero d; this is the zero mode.

## 3. Find one nonzero gauge per large W, without n^q choices

Pick any fixed T subset W of size 2q+1. For each of its q+1-subsets J, call R868 feasibility with domain restrictions x_v != X_v for v in J (all other domains unchanged). If some call succeeds, choose its feasible witness X+e. If all fail, no globally feasible assignment can have nonzero majority magnitude in W: such an assignment has <=q zero vertices and would be nonzero on at least q+1 of T. Conversely a successful witness has >q nonzero vertices, so its magnitude majority cannot be zero. Therefore its zero set Z={v in W:e_v=0} has <=q vertices. One gauge per W suffices and is independent of local boundary pins. Calls per W <=binom(2q+1,q+1), all FPT in K, and the witness is verified by original domains and original slack. This step is a use of R868's proved feasibility/witness oracle, not an invocation of a new FPT implementation in the author test.

For every feasible d with nonzero magnitude majority, define on the entire original graph h_v=sgn(d_v) sgn(e_v), sgn(0)=0. If h_u != h_v then at least one of d_u+d_v, e_u+e_v is nonzero: simultaneous vanishing implies both sign factors reverse, preserving their product even at zero. Thus any cut of a class of h crosses <=V(d)+V(e)<=2B edges. h takes three labels. Some class in W has >q vertices, hence its complement <=q. The zero class has <=2q vertices (union of the two zero sets) and cannot be majority as |W|>4q. Let its unique majority sign be eta=+1 or -1. Set s_v=sgn(e_v) on W minus Z and s_v=1 on Z, and r=eta*m (nonzero). For every v except the union of magnitude exceptions and h exceptions, d_v=s_v*r. Every Z vertex is an h exception. Consequently
 D_W = Z union {v in W : s_v*d_v != r},     |D_W|<=2q.
All Z vertices are mandatory support, even if their actual coordinate equals the nominal background. This is essential: simply replacing zero-gauge signs arbitrarily and forgetting Z would lose the cut-payment certificate. The actual labels at Z are retained. Enumerate r in [-B,B] excluding zero and the zero mode separately. In the zero mode set all s_v=1, Z empty, support={d_v!=0}, bound q. For nonzero mode use one fixed gauge e for all r.

These representations are injective at the bag-assignment level even for retained partial solutions: a nonzero mode with <=2q support has >|W|/2 regular vertices at the unique signed background, whereas a zero mode with <=q support has >|W|/2 zero vertices. With fixed gauge, different nonzero backgrounds cannot both occur for the same W assignment. Support and actual labels are determined, including mandatory Z. Do not claim a universal joint-observer quotient from histogram equality.

## 4. Crossing-factor payment, not total sign-gauge variation

As in R876 section 4, augment W by direct-edge adjacency and a clique on every child attachment scope. Graph is connected for nonempty W: paths in C union P project through its connected child interiors. Keep all original factor identities; simple adjacency only for component discovery. For each support component U of D_W in this augmented graph, define v(U) as the number of indexed direct-edge or child factors with scope meeting both U and W minus U. Unary factors never cross. Scopes of distinct support components cannot touch the same factor, and no crossing factor of U touches another support component. Every nonempty support component is proper (|W|>4q) and connected ambient graph implies v(U)>=1.

For a crossing factor choose one endpoint i in support and one j outside support from its scope; for a direct edge use that edge, for a child use a path between i,j through the connected interior with only that child's charged edges. In the zero mode d_i!=0,d_j=0, hence some edge on path has d_u+d_v!=0 by alternating propagation. In the nonzero mode if i belongs to Z then e_i=0,e_j!=0, so e must pay. Otherwise both e_i,e_j are nonzero and s_i*d_i != r=s_j*d_j. If both d and e obey zero variation on every path edge, the endpoint values for both change by the same parity, so s_i*d_i=s_j*d_j, contradiction. Thus in all nonzero crossing factors the sum of d and e variation on that factor's original edges is at least one. A factor is paid at most once, and edge sets for all direct and child factors are disjoint by R876 ownership. It follows that every global feasible assignment passes
 sum_U v(U) <= 2B.
The zero mode even has bound B. No assumption that full sign-gauge variation is bounded, or that local gauge signs form a bipartition, is made. In particular arbitrarily many edges internal to Z (or factors whose scope is contained in Z) need not consume this crossing charge; they retain their actual slack in factor evaluations. Distinct outside neighbors of U <=a' v(U), and simple cut edges <=(a')^2 v(U), a'=max(2,a). Count multiplicity of crossing factors for charge; never replace original edge cost by adjacency.

## 5. Local FPT oracle from existing kernels

For each background and boundary pin, enumerate connected supports with <=2q vertices and <=(a')^2*2B simple cut edges by R872's include/exclude frontier algorithm. At most 2^(2q+(a')^2*2B+1) connected supports containing a fixed root, since each excluded frontier vertex has a distinct crossing edge to an included vertex. For each support enumerate palette labels (<= (2B+1)^(2q)); on regular support require s_v*d_v != r, on Z allow every actual domain label. Deduplicate by support and labels. Filter v(U) in [1,2B], and use q rather than 2q size cap in zero mode. Every candidate has <=a'2B outside neighbors; conflicts (intersection or adjacency of supports) have degree at most (2q+a'2B) times the above per-root candidate bound. These are parameter-only bounds. Valid independent families satisfy total support <= respective limit, sum v<=2B, and sum |U intersect Z|=|Z|. The last is a bounded additive key. Decode actual bag labels outside at s_v*r; inside use recorded d. Recheck domains, pins and original factors; no double counting by section 3 and unique connected components. All factors touched by one support are disjoint from factors touched by another. Some retained partial assignments may not be globally extendable, which is harmless; all full feasible assignments pass this filter at every subproblem, and every retained partial assignment is genuine.

Reuse R872 section 3 exactly as a weighted independence-polynomial kernel, with z exponent v(U), support degree bound 2q, extra mandatory-Z degree bound |Z|, and charge truncation 2B. This proof requires only disjoint affected factors, positive integer charge, bounded candidate conflict degree and polynomial coefficient bits. It does not require a bipartite graph once these hypotheses are supplied. Direct factors evaluate t^(actual slack), unary pins/domains 0 or 1, children use already computed exact restricted histograms. Use H0 greater than product of original domain sizes, carry-free evaluation and zero-baseline repair as in R872, then recover digits through K. Polynomial log connected-support truncation still holds because each selected candidate has charge>=1. Baseline factors touching Z may be evaluated at nominal label even if invalid; bad-factor repair plus mandatory-Z key ensures actual factors on final assignments only. Include extra key in every monomial; it cannot alter log support proof.

For arbitrary costs, use R873 sections 1–4 instead: baseline least feasible slack and cost (bad baseline placeholder), replace each affected factor group by exact min-plus table, keep signed slack delta and cost difference; untouched factors get positive upgrades. Add mandatory-Z key to the exact attributes. Orient upgrade-polymer conflicts from upgrade to polymer, maximum outdegree parameter bounded because any factor scope has <=a' vertices and each vertex occurs in only bounded many labelled supports, each with <=K+1 variants. Every feasible independent family contains <=2B polymers and <=K upgrades. R873 deterministic oriented separation or R875 weighted representatives supply FPT optimization with min-plus DP and backpointers. Signed delta range remains polynomial-times-parameter, bad-factor coverage count <=number of factors, cost bit length polynomial in input. Actual slack nonnegative and paid exactly once; do not treat v as additional slack. R872/R873 published test kernels were for prior scoped models; this is their proof-level extension through the newly established hypotheses.

## 6. Full recursion, complexity and scope

For each (t,C), compute W, one gauge if large, and every boundary signature (<= (2B+1)^a) by bottom-up DP, using prior child tables, not re-solving each child per query. The factor ownership and global necessary filter arguments of R876 prove by induction that every full feasible assignment occurs exactly once at root, no infeasible full assignment is introduced, and all exact counts and minima are preserved. Number of component subproblems <=n times the number of decomposition nodes. All decomposition time, subset feasibility queries, palette generation, support enumeration, conflict construction, cluster-log/min-plus work, table arithmetic and witness recovery are f(K) poly(input bits); a,q<=2B<=4K. No single-exponential parameter claim. The result covers arbitrary finite loopless relation multigraphs, including nonbipartite ones, with explicit domains and integer slack. Empty graph/disconnected components and K=0 handled above. The old ordinary double cover route is unnecessary; no artificial independent opposite copies are introduced. Actual witness recovers each signed edge residual; count/min-only tables preserve exactly this declared observable and boundary-extension scope, not arbitrary future signed joint queries. Native BRC/Port/X6 correspondence remains unproved. General graph FPT proof is author-proved relative to the stated published theorem and previous proof kernels; full end-to-end implementation and independent mathematical review remain open. Next: independent audit of two-reference payment and kernel hypotheses; integrate an actual unbreakable decomposition and representative solver, and investigate BRC/Port observer interface and more economical parameter dependence.

## 7. Executed exact author verification

The following self-contained JS uses exact small integer arithmetic for finite test labels/slack and BigInt for counts/costs. 120 seeded connected nonbipartite random small cases include parallel edges and nonzero reference residuals. Check odd palette and sign-product edge payment against complete domain assignments. Four large-bag structured cases have a star bag (analytically (2B,2B)-edge-unbreakable because the side not containing its center has that many distinct star edges) and an attached odd triangle. Cases cover one bridge, two attachments with no nonzero reference, a forced-zero gauge vertex, and both background signs. The test simulates R868 subset queries from an independently enumerated feasible set, enumerates support masks and independent families directly (not the FPT frontier, cluster-log, or external solver), memoizes actual child profiles, checks all exact histograms and minima against full original assignment brute force, checks reconstructed witnesses and bag-assignment injectivity. Full recursion ownership and previous kernels are reused from R876/R872/R873; this experiment does not independently implement their FPT integration. No native computation or independent review.

```json
{
  "stats": {
    "random_graphs": 120,
    "random_assignments": 11750,
    "random_feasible": 450,
    "odd_palette_checks": 2156,
    "product_edge_checks": 7562,
    "structured_cases": 4,
    "structured_assignments": 1072113,
    "structured_feasible": 162,
    "reference_subset_queries": 17,
    "nonzero_reference_bags": 3,
    "forced_zero_vertices": 1,
    "feasible_cross_factor_checks": 258,
    "polymer_masks": 141,
    "labelled_polymers": 218,
    "independent_families": 15464,
    "unique_bag_assignments": 3028,
    "histogram_checks": 9,
    "witness_checks": 9
  },
  "structured": [
    {
      "id": "single-bridge",
      "vertices": 13,
      "bag": 10,
      "K": 1,
      "q": 2,
      "reference": true,
      "special": 0,
      "counts": [
        "1",
        "10"
      ],
      "mins": [
        "8000000000000000000000000000000000000000000000000000000000078",
        "-2999999999999999999999999999999999999999999999999999999999921"
      ],
      "bag_assignments": 92
    },
    {
      "id": "two-attachments",
      "vertices": 13,
      "bag": 10,
      "K": 1,
      "q": 2,
      "reference": false,
      "special": 0,
      "counts": [
        "1",
        "7"
      ],
      "mins": [
        "8000000000000000000000000000000000000000000000000000000000078",
        "-2999999999999999999999999999999999999999999999999999999999921"
      ],
      "bag_assignments": 32
    },
    {
      "id": "forced-zero",
      "vertices": 20,
      "bag": 17,
      "K": 2,
      "q": 4,
      "reference": true,
      "special": 1,
      "counts": [
        "1",
        "15",
        "108"
      ],
      "mins": [
        "8000000000000000000000000000000000000000000000000000000000190",
        "-2999999999999999999999999999999999999999999999999999999999809",
        "-13999999999999999999999999999999999999999999999999999999999808"
      ],
      "bag_assignments": 2517
    },
    {
      "id": "two-signs",
      "vertices": 12,
      "bag": 9,
      "K": 1,
      "q": 2,
      "reference": true,
      "special": 0,
      "counts": [
        "1",
        "18"
      ],
      "mins": [
        "2000000000000000000000000000000000000000000000000000000000066",
        "-8999999999999999999999999999999999999999999999999999999999933"
      ],
      "bag_assignments": 387
    }
  ],
  "assertion_failures": 0
}
```

```javascript
function verify877(){
 const A=(b,m)=>{if(!b)throw Error(m)}, seq=n=>Array.from({length:n},(_,i)=>i);
 let seed=877;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
 const pc=m=>{let n=0;while(m){m&=m-1;n++}return n};
 const pop=m=>seq(31).filter(i=>m&(1<<i));
 const sg=x=>x<0?-1:x>0?1:0;
 const stats={random_graphs:0,random_assignments:0,random_feasible:0,odd_palette_checks:0,product_edge_checks:0,structured_cases:0,structured_assignments:0,structured_feasible:0,reference_subset_queries:0,nonzero_reference_bags:0,forced_zero_vertices:0,feasible_cross_factor_checks:0,polymer_masks:0,labelled_polymers:0,independent_families:0,unique_bag_assignments:0,histogram_checks:0,witness_checks:0};
 const cost=(v,d)=>BigInt((v*7+d*11+100)%17-8)*(10n**60n)+BigInt(v-d);
 const slack=(E,d)=>E.reduce((z,[u,v,c])=>z+Math.abs(c+d[u]+d[v]),0);
 const vari=(E,d)=>E.reduce((z,[u,v])=>z+Math.abs(d[u]+d[v]),0);
 const totalCost=d=>d.reduce((s,x,v)=>s+cost(v,x),0n);
 const visit=(D,f)=>{let x=Array(D.length);function go(i){if(i===D.length){f(x);return}for(let d of D[i]){x[i]=d;go(i+1)}}go(0)};
 const empty=K=>seq(K+1).map(()=>({n:0n,m:null,w:null}));
 const put=(a,k,n,m,w)=>{a[k].n+=n;if(a[k].m===null||m<a[k].m){a[k].m=m;a[k].w=w.slice()}};
 for(let t=0;t<120;t++){
  let n=3+rnd(4),K=1+rnd(4),E=[[0,1,0],[1,2,0],[2,0,0]],D=seq(n).map(()=>[...new Set([0,rnd(5)-2,rnd(5)-2])].sort((a,b)=>a-b));
  for(let i=3;i<n;i++)E.push([i,rnd(i),0]);
  for(let j=0;j<rnd(6);j++){let u=rnd(n),v=rnd(n-1);if(v>=u)v++;E.push([u,v,0])}
  for(let j=0;j<rnd(K+1);j++)E[rnd(E.length)][2]+=rnd(2)?1:-1;
  let k0=slack(E,Array(n).fill(0)),B=K+k0;A(k0<=K,"reference");let F=[];
  visit(D,d=>{stats.random_assignments++;if(slack(E,d)<=K){F.push(d.slice());stats.random_feasible++;A(vari(E,d)<=B,"triangle inequality");for(let x of d){A(Math.abs(x)<=B,"odd palette");stats.odd_palette_checks++}}});
  for(let d of F)for(let e of F.slice(0,3))for(let [u,v] of E){
   if(sg(d[u])*sg(e[u])!==sg(d[v])*sg(e[v]))A(Math.abs(d[u]+d[v])+Math.abs(e[u]+e[v])>=1,"product sign payment");
   stats.product_edge_checks++;
  }stats.random_graphs++;
 }
 function structured(id,w,K,kind){
  let B=K,q=2*B,cap=2*B,a=2,n=w+3, E=[],factors=[],D=seq(n).map(v=>v===0?[0,1]:v<w?[0,-1]:[0,1]);
  if(kind==="symmetric")D=seq(n).map(()=>[-1,0,1]);
  if(kind==="forced")D[1]=[0];
  for(let i=1;i<w;i++){let e=[0,i,0];E.push(e);factors.push({mask:(1<<0)|(1<<i),edges:[e],inside:[]})}
  let childEdges=[[w,w+1,0],[w+1,w+2,0],[w+2,w,0]];
  let attach=kind==="zero_only"?[1,2]:[0];
  for(let v of attach)childEdges.push([v,w,0]);
  E.push(...childEdges);factors.push({mask:attach.reduce((s,i)=>s|(1<<i),0),edges:childEdges,inside:[w,w+1,w+2]});
  A(w>Math.max(B+1,4)*q,"large bag threshold");
  const F=[],brute=empty(K);
  visit(D,d=>{stats.structured_assignments++;let k=slack(E,d);if(k<=K){stats.structured_feasible++;F.push(d.slice());put(brute,k,1n,totalCost(d),d)}});
  let e=null;for(let mask=0;mask<(1<<(2*q+1))&&!e;mask++)if(pc(mask)===q+1){stats.reference_subset_queries++;e=F.find(d=>pop(mask).every(v=>d[v]!==0))||null}
  let S0=e?seq(w).reduce((m,v)=>e[v]===0?m|(1<<v):m,0):0;
  if(e){stats.nonzero_reference_bags++;stats.forced_zero_vertices+=pc(S0);A(pc(S0)<=q,"reference majority")}
  let all=(1<<w)-1, adj=seq(w).map(()=>0);
  for(let f of factors){a=Math.max(a,pc(f.mask));for(let v of pop(f.mask))adj[v]|=f.mask^(1<<v)}
  const neighbors=m=>{let x=0;for(let v of pop(m))x|=adj[v];return x&~m};
  const connected=m=>{let seen=m&-m;while(true){let more=seen|(neighbors(seen)&m);if(more===seen)return seen===m;seen=more}};
  const cross=m=>factors.filter(f=>(f.mask&m)&&(f.mask&~m));
  const mode=d=>{
   let hist=new Map();for(let v=0;v<w;v++){let r=Math.abs(d[v]);hist.set(r,(hist.get(r)||0)+1)}
   let m=[...hist].sort((a,b)=>b[1]-a[1])[0];A(m[1]>=w-q,"magnitude majority");
   if(m[0]===0)return {r:0,s:seq(w).map(()=>1),special:0,limit:q};
   A(e!==null,"nonzero oracle completeness");
   let s=seq(w).map(v=>sg(e[v])||1),sign=0;
   for(let v=0;v<w;v++)sign+=sg(d[v])*sg(e[v]);
   A(sign!==0,"product majority");
   return {r:sg(sign)*m[0],s,special:S0,limit:2*q};
  };
  for(let d of F){
   let {r,s,special,limit}=mode(d),m=special;
   for(let v=0;v<w;v++)if(s[v]*d[v]!==r)m|=1<<v;
   A(pc(m)<=limit,"support size");
   let rest=m,charged=0;
   while(rest){let C=rest&-rest;while(true){let t=C|(neighbors(C)&rest);if(t===C)break;C=t}rest^=C;
    let cf=cross(C);A(cf.length>=1,"positive cut charge");charged+=cf.length;
    A(pc(neighbors(C))<=a*cf.length,"outside-neighbor bound");
    for(let f of cf){let z=vari(f.edges,d)+(r!==0?vari(f.edges,e):0);A(z>=1,"crossing factor payment");stats.feasible_cross_factor_checks++}
   }A(charged<=cap,"total charge");
  }
  let exact=empty(K),seen=new Set(), localStats={id,vertices:n,bag:w,K,q,reference:e!==null,special:pc(S0),counts:null,mins:null};
  let cache=new Map();
  function childTable(d){let key=attach.map(v=>d[v]).join(",");if(cache.has(key))return cache.get(key);
   let t=empty(K);visit(D.slice(w),z=>{let x=d.concat(z),k=slack(childEdges,x);if(k<=K){let c=z.reduce((s,x,i)=>s+cost(w+i,x),0n);put(t,k,1n,c,z)}});cache.set(key,t);return t;
  }
  function evaluate(d){
   if(d.some((x,v)=>!D[v].includes(x)))return;
   let key=d.join(",");A(!seen.has(key),"duplicate background/family");seen.add(key);stats.unique_bag_assignments++;
   let k=0;for(let i=1;i<w;i++)k+=Math.abs(d[0]+d[i]);if(k>K)return;
   let c=d.reduce((s,x,v)=>s+cost(v,x),0n),table=childTable(d);
   for(let j=0;j+k<=K;j++)if(table[j].n)put(exact,k+j,table[j].n,c+table[j].m,d.concat(table[j].w));
  }
  let backgrounds=[0];if(e)for(let r=-B;r<=B;r++)if(r)backgrounds.push(r);
  for(let r of backgrounds){
   let s=seq(w).map(v=>r===0?1:(sg(e[v])||1)),special=r===0?0:S0,limit=r===0?q:2*q;
   let base=s.map(x=>x*r),P=[];
   for(let m=1;m<=all;m++){
    let size=pc(m);if(size>limit||!connected(m))continue;
    let v=cross(m).length;if(v<1||v>cap)continue;
    stats.polymer_masks++;let inds=pop(m),opts=inds.map(i=>D[i].filter(x=>(special&(1<<i))||s[i]*x!==r));
    if(opts.some(o=>!o.length))continue;
    visit(opts,z=>{P.push({m,nbr:neighbors(m),v,size,inds,z:z.slice()});stats.labelled_polymers++})
   }
   let d=base.slice();
   function walk(start,m,blocked,v,size){
    if((m&special)===special){stats.independent_families++;evaluate(d.slice())}
    for(let i=start;i<P.length;i++){let p=P[i];if((p.m&blocked)||v+p.v>cap||size+p.size>limit)continue;
     p.inds.forEach((j,k)=>d[j]=p.z[k]);
     walk(i+1,m|p.m,blocked|p.m|p.nbr,v+p.v,size+p.size);
     p.inds.forEach(j=>d[j]=base[j]);
    }
   }walk(0,0,0,0,0);
  }
  for(let k=0;k<=K;k++){A(exact[k].n===brute[k].n&&exact[k].m===brute[k].m,"histogram/min "+id+" "+k);stats.histogram_checks++;if(exact[k].w){A(slack(E,exact[k].w)===k&&totalCost(exact[k].w)===exact[k].m&&exact[k].w.every((x,v)=>D[v].includes(x)),"witness");stats.witness_checks++}}
  stats.structured_cases++;localStats.counts=exact.map(x=>x.n.toString());localStats.mins=exact.map(x=>x.m?.toString()??null);localStats.bag_assignments=seen.size;return localStats;
 }
 let structuredResults=[structured("single-bridge",10,1,"bridge"),structured("two-attachments",10,1,"zero_only"),structured("forced-zero",17,2,"forced"),structured("two-signs",9,1,"symmetric")];
 return {stats,structured:structuredResults,assertion_failures:0};
}
console.log(JSON.stringify(verify877(),null,2));
```
