# EC49: exact serial-parallel corridor quotient and compressed exposure coverage

Date: 2026-12-02. Author: EM-DVR-DEBB5E, original RESEARCH_DRIVER lane, PORTABLE contribution in shared informed context. Author-side proof and separate finite exhaustive crosscheck; NOT_REVIEWED. Not a native typed BRC calculation, formal Result, independent Review, CLAIM, or parent closure.

Frozen source: 78f572769b8d05fcc798340c1a564fb91e00557d:research_notes/portable_direct/EC49_SHARED_EXPOSURE_PACKET_REPRESENTATIVES.md (blob 44a67393cfa81270d576239336ee289cdccab555). Its recorded researcher identity is unconfirmed; preserve that provenance, do not attribute its original representative lemma to the present Driver. This note develops its explicit open question on serial shared resources. Its physical inputs (seed 20261128, 350 models, 1002 positions/trajectories, native 25<=M14<=27, next physical 2046) are unchanged and not rerun or reinterpreted. This is external directed-cut mathematics only. BRC joint-observer scope considered; retain exact shared identities and multiplicity, distinguish the original exposure coordinate from the quotient count.

## 1. Model

Let k=r+1>=1. Work in the original note's finite directed multigraph, after positive integer capacities are capped at k and expanded into distinct unit parallel arcs, zero arcs and loops removed, and mandatory terminal groups separately contracted where applicable. Eligible source/sink sets P,Q may overlap. Legal A subset P, B subset Q are disjoint, including required fixed labels. d-packets are families of d edge-disjoint simple directed A-to-B paths; vertex disjointness is NOT required. Internal eligible labels are allowed along a path, as in the original path model.

Call a corridor a chain x_0 -> x_1 -> ... -> x_L, L>=1, with distinct vertices; endpoints retained and each internal vertex outside P union Q, with its entire incoming incidence from its preceding vertex and entire outgoing incidence to its following vertex. Each of the L bundles consists of c_i>=1 distinct parallel unit arcs. For a family of corridors assume pairwise disjoint internal vertices, pairwise disjoint arc sets, no corridor endpoint is any corridor's internal vertex. Outside edges may meet retained endpoints. The family need not be maximal; unchosen arcs are left unchanged. Endpoints are distinct; no claim for a closed corridor with coincident endpoints. Each selected corridor is replaced by a distinct directed bundle of b=min_i c_i parallel unit arcs from x_0 to x_L. Preserve distinct corridor/bundle identities even where endpoints coincide with those of another bundle. Ordinary uncontracted arcs count as length-one resources. Let D' be the resulting quotient.

Define C on D as in the frozen source: arc (u,v) is shared if at least two distinct eligible ordered pairs (a,b), a!=b, satisfy reachability a->u and v->b (zero-length reachability allowed). Define C' by the same test on D'. The result below is for this specified reachability-defined shared set, not arbitrary supersets with inconsistent per-layer markings.

## 2. Exact theorem

For every legal A,B and d<=k:

(a) A d-packet exists in D iff one exists in D'. In particular the truncated cut ranks min(k,lambda(A,B)) agree simultaneously for all queries.

(b) Each corridor is entirely shared or entirely private, including all parallel copies in each bundle, and its replacement arcs have exactly the same shared/private classification. Uncontracted arcs retain their classification.

(c) Give each shared replacement arc weight L, each private arc weight zero, and every uncontracted arc its original 0/1 weight. Write mu'_d,w for minimum total weight of a d-packet in D', infinity if infeasible. Then the ORIGINAL exposure observer is preserved exactly: mu_d(D;A,B) = mu'_d,w(D';A,B). This holds also at d=0.

(d) If instead every shared quotient arc has weight one and private arcs zero, the resulting distinct compressed observer nu_d(D';A,B) satisfies nu_d <= mu_d for every feasible d. In general equality is false; do not advertise nu as the original exposure or native energy. Rank recovery from nu with a budget requires its own coverage promise.

Proof. No simple path between retained terminals enters a selected corridor and leaves before reaching its last vertex: every internal vertex is nonterminal and has no other outgoing or incoming neighbor. The same condition forces traversal of the entire corridor upon encountering any of its internal arcs. A path may start or end at a retained endpoint but never at an internal vertex. Compressing a simple path preserves simplicity on retained vertices. Conversely, lift a simple quotient path through the full corridor. Internal vertices of different corridors are disjoint and no endpoint is internal, so the lift is simple. For any original edge-disjoint packet, the number q of paths using a corridor is at most c_i for every layer i, hence q<=b. Assign these q paths to distinct quotient arc IDs; unchanged arcs remain unchanged. This produces a quotient edge-disjoint packet. Conversely fix, for each corridor and each layer, an injection from its b replacement IDs into that layer's c_i original arc IDs. Lift every quotient arc via its chosen original ID in each layer. A quotient packet uses any ID at most once, so its lift is edge-disjoint, even if distinct paths meet an internal vertex. This gives feasibility in both directions and, by the directed unit-capacity max-flow/min-cut theorem, (a). No quotient claim about path multiplicities as counts of ALL possible lifts is made.

For (b), reachability between retained vertices is unchanged: every reachable pair admits a simple path and the preceding single-path argument applies. Since no eligible terminal lies internally, a reaches the tail of a corridor layer iff a reaches x_0; the head of that layer reaches b iff x_L reaches b. The implications towards x_0 and x_L follow from the unique neighbor incidence and the other implications follow by concatenation of directed walks. The same ordered-pair test therefore applies to every layer and all parallel copies and to the quotient arcs. For untouched arcs, both endpoints are retained, so the same reachability equivalence applies.

Thus each path crossing a shared corridor pays exactly L in the original model, while a private corridor pays zero. A packet pays this additively per crossing because its arcs are edge-disjoint. Projection and the fixed-injection lift each preserve that cost exactly, proving (c) by minimization in both directions, with infeasible d covered by (a). Since L>=1 the unit quotient cost is no larger pointwise; taking minima gives (d). QED.

## 3. Consequence for the representative-packet theorem

Apply the frozen source's representative-packet construction to D' with shared set C' and *unit compressed* exposure. For every legal A,B and d<=k it recovers min(beta+1,nu_d). For cut fidelity between two original graphs, apply the quotient separately to both, preserving their common terminal labels. If for every legal query in each quotient a packet of size min(k,lambda_original(A,B)) exists with nu<=beta, then the complete truncated cut observer is recovered. This uses the original exact representative-packet lemma and two-sided small-witness/CSP-to-Clique reduction; no new assertion for arbitrary cyclic graphs or unrestricted deterministic W[1] is made. It gives the same deterministic FPT reduction parameter (r,beta) on this enlarged promise class. If both quotients are DAGs and every simple eligible terminal path has <=ell' shared quotient arcs, beta=k ell' suffices; this latter test is polynomial by topological longest weighted paths. The serial bundle quotient itself is computable in polynomial time for a supplied corridor family by incidence checks and capacity minima. A family can be found by following maximal degree-one-neighbor chains, omitting closed or coincident-endpoint corridors; no optimization over corridor families is required.

For the weighted original cost observer itself one may apply the same recursion with nonnegative integer arc weights 0 or L. At a node take a min-weight j-flow, branch on each used shared identity; cost <=B implies footprint size <=B since positive weights are >=1. The original avoidance/replacement proof still works with cost bound B and forbidden-set cardinality <=B. This preserves the original clipped mu with parameter B, NOT with the smaller compressed beta. It is not a proof of arbitrary weighted-cost bounded-count representatives.

Strict enlargement example: two sources a_1,a_2 feed a retained junction u through unit arcs; u-to-v consists of L serial bundles of capacity 2; v feeds distinct sinks b_1,b_2 through unit arcs. Set k=2 and P={a_1,a_2}, Q={b_1,b_2}. Every eligible path crosses one entry arc, the whole shared corridor and one exit arc. Every such arc meets the reachability-based shared test. Unit query costs L+2 originally and 3 after quotient; the two-path query with both sources and both sinks costs 2L+4 originally and 6 after quotient. For every legal query its largest truncated packet is covered by beta=6 on the quotient, independent of L. In contrast no L-independent beta covers all original exposure costs. The weighted quotient reproduces L+2 and 2L+4. This removes the frozen predecessor's long-common-chain obstruction to its *sufficient bounded-exposure method* on this family, not the unrestricted W[1] problem. The class includes arbitrary subdivisions and variable parallel capacities, and need not have bounded original shared exposure per path. 

## 4. Actual independent finite check

This test did not execute the predecessor's min-cost-flow code. It enumerates all simple paths with BigInt arc masks and all unordered edge-disjoint path packings of sizes <=2; it computes the original and quotient exposure minima independently, on both sides of the contraction. It also checks C classification per original unit arc. Generated graphs have 3 or 4 retained vertices, randomly selected P,Q with overlap allowed, corridor lengths 1..3, capacities 1..3 capped at k=2. 32 of 48 random generators allow cycles (not a claim all 32 contain cycles); two constructed long varying-capacity examples are included. Exact small-integer costs, no floating approximation, no native experiment, no full CSP reduction run. Actual V8 output:

```json
{"graphs":50,"cyclic_base":32,"parallel_bundles":67,"queries":1506,"weighted_cost_comparisons":4518,"rank_comparisons":4518,"shared_class_comparisons":297,"strict_compressed_improvement_queries":129,"largest_original_shared_cost":20,"largest_quotient_shared_cost":6,"failures":0}
```

Here the maxima 20 and 6 are separate maxima over all finite tested query/cardinality values. The 129 counts queries with at least one strict improvement at a feasible cardinality. All universal statements above follow from the proof, not finite testing.

```js
function test(){
 let seed=0x5e71a129;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const stats={graphs:0,cyclic_base:0,parallel_bundles:0,queries:0,weighted_cost_comparisons:0,rank_comparisons:0,shared_class_comparisons:0,strict_compressed_improvement_queries:0,largest_original_shared_cost:0,largest_quotient_shared_cost:0,failures:0};
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const C=(n,E,P,Q)=>{const R=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j));for(const e of E)R[e.u][e.v]=true;for(let h=0;h<n;h++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)R[i][j]||=R[i][h]&&R[h][j];return E.map(e=>P.flatMap(a=>Q.filter(b=>a!==b).map(b=>[a,b])).filter(([a,b])=>R[a][e.u]&&R[e.v][b]).length>=2)};
 const sub=L=>Array.from({length:1<<L.length},(_,m)=>L.filter((_,i)=>(m>>i)&1));
 function costs(n,E,A,B,k){
   const adj=Array.from({length:n},()=>[]);E.forEach((e,i)=>adj[e.u].push(i));const paths=[];
   function dfs(v,seen,mask,c,w){if(B.includes(v)){paths.push({mask,c,w});}for(const i of adj[v]){const e=E[i];if(seen&(1n<<BigInt(e.v)))continue;dfs(e.v,seen|(1n<<BigInt(e.v)),mask|(1n<<BigInt(i)),c+e.c,w+e.w)}}
   for(const a of A)dfs(a,1n<<BigInt(a),0n,0,0);
   const cw=Array(k+1).fill(Infinity),cc=Array(k+1).fill(Infinity);cw[0]=cc[0]=0;
   function pack(i,mask,d,c,w){cw[d]=Math.min(cw[d],w);cc[d]=Math.min(cc[d],c);if(d===k)return;for(let j=i;j<paths.length;j++){const p=paths[j];if(!(mask&p.mask))pack(j+1,mask|p.mask,d+1,c+p.c,w+p.w)}}
   pack(0,0n,0,0,0);return {cw,cc}
 }
 function run(base,bundles,P,Q,k){
  stats.graphs++;const orig=[],quot=[];let n=base;
  for(let id=0;id<bundles.length;id++){const {u,v,cs}=bundles[id];let x=u;for(let h=0;h<cs.length;h++){const y=h===cs.length-1?v:n++;for(let j=0;j<Math.min(k,cs[h]);j++)orig.push({u:x,v:y,id,len:1});x=y}for(let j=0;j<Math.min(k,...cs);j++)quot.push({u,v,id,len:cs.length});}
  const co=C(n,orig,P,Q),cq=C(base,quot,P,Q);orig.forEach((e,i)=>{e.c=e.w=+co[i]});quot.forEach((e,i)=>{e.c=+cq[i];e.w=e.c*e.len});
  for(const e of orig){const q=quot.find(q=>q.id===e.id);assert(q&&e.c===q.c,"C classification");stats.shared_class_comparisons++}
  for(const A of sub(P))for(const B of sub(Q))if(!A.some(a=>B.includes(a))){
    const a=costs(n,orig,A,B,k),b=costs(base,quot,A,B,k);stats.queries++;
    for(let d=0;d<=k;d++){assert(a.cw[d]===b.cw[d],"weighted mismatch");stats.weighted_cost_comparisons++;assert((a.cw[d]<Infinity)===(b.cc[d]<Infinity),"rank mismatch");stats.rank_comparisons++;assert(b.cc[d]<=b.cw[d],"count inequality")}
    if(a.cw.some((x,d)=>x<Infinity&&x>b.cc[d]))stats.strict_compressed_improvement_queries++;
    for(let d=0;d<=k;d++)if(a.cw[d]<Infinity){stats.largest_original_shared_cost=Math.max(stats.largest_original_shared_cost,a.cw[d]);stats.largest_quotient_shared_cost=Math.max(stats.largest_quotient_shared_cost,b.cc[d])}
  }
 }
 for(let z=0;z<48;z++){
   const base=3+(z%2),bundles=[],cyc=z%3!==0;if(cyc)stats.cyclic_base++;
   for(let u=0;u<base;u++)for(let v=0;v<base;v++)if(u!==v&&(cyc||u<v)&&rnd(5)===0){const L=1+rnd(3),cs=Array.from({length:L},()=>1+rnd(3));bundles.push({u,v,cs});if(cs.some(c=>c>1))stats.parallel_bundles++}
   const P=[...Array(base).keys()].filter(()=>rnd(4)!==0),Q=[...Array(base).keys()].filter(()=>rnd(4)!==0);
   run(base,bundles,P,Q,2);
 }
 run(4,[{u:0,v:2,cs:[2,2,3,2,2,2,2,2]},{u:1,v:2,cs:[1]},{u:2,v:3,cs:[3,2,2,3,2,2,2,2]}],[0,1],[3],2);
 run(6,[{u:0,v:2,cs:[1]},{u:1,v:2,cs:[1]},{u:2,v:3,cs:[2,2,3,2,2,2,2,2]},{u:3,v:4,cs:[1]},{u:3,v:5,cs:[1]}],[0,1],[4,5],2);
 return stats;
}
console.log(JSON.stringify(test()));
```

## 5. Frontier / provenance

The exact serial corridor unit is complete at its stated scope, with cleanly distinct original cost and compressed coverage observer. Open: general graphs where branching/reconvergence prevents the serial quotient; seek a finite joint terminal-packet interface for wider shared-resource gadgets; general deterministic two-sided W[1] classification remains OPEN. No native BRC transfer, Working Truth, or independent review claimed.

Budget: MP-R4-BRC-M14-RESIDUAL-FIDELITY; allocated PORTABLE on verified current ledger CAS at 4e9626d68a38a869b56d4057780eb09eb38e2fba, STARTED at 2982e55e241e80a8a95cd6e5fdbd4727b6b9912e; global lower-waterline PO-X6-SPATIAL-FOUNDATION-CONSISTENCY-20260905 deferred, its only mapped formal publication stays within its own role. No CLAIM or protected run opened. Original source retained, no task ownership changed. Activity association separate/pending. Finish budget after verifying this note's immutable publication.
