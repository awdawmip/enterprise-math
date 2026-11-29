# EC49GDH — Balanced Hall contraction with nonempty-observer bit

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary discrete Hall model only. Predecessor: a462776c582af460c55a8ae958d7ac2ceab65809:research_notes/portable_direct/EC49GDG_NORMALIZED_DYNAMIC_HALL_MESSAGES.md (blob 34acaf4109533d666fb692824c7e251035e14a82). Frozen scientific generator and sampling order inherited from GDG/GDF and GDB 931f8b4b9febc39939c6891b8cb939031fdaece0:research_artifacts/portable_direct/EC49GDB/residual_boundary_replay.js. Replay visits all old selection indices but takes exactly those congruent to 1 modulo 11; no replacement of frozen models. BRC16943 bytes not recovered; native 25<=M14<=27 / next structure 2046 remain historical, not revalidated. No physical attribution.

## 1. Theorem (fixed topology, logarithmic dynamic exact queries)

Let a binary-variable factorization on a supplied tree decomposition of t bags of width w be given. Each factor is assigned to one containing bag. Energies are integer or +infinity, no -infinity. Each observed port has a designated home bag. Retain original factors and labeled support; permit arbitrary finite sequences of one existing bag-factor table replacements (including unary capacity edits), not changes of variable incidence or tree decomposition. Then there is an exact cache with O(t 2^(2w+2)) entries, plus original factors and decomposition, such that a one-bag table replacement and a specified-port conditional-minimum query each use O(2^(3w+3) poly(w) log(t+1)) arithmetic/table operations. The global minimum and the minimum with at least one port selected can be read at the root in O(1), without scanning all ports. Integers' bit costs and input reading separate. If t=1 use one bag. No uniform logarithmic cost for explicitly emitting all port marginals.

Proof: replace a bag of degree d by a path of max(1,d) identical bags, attach one original neighboring edge to each copy, and put its original local factors and home-port marks on one copy only. Running intersection and all energies preserved by equality of shared variables. New tree has maximum degree 3 and N<=2t for t>=1.

Recursively partition a connected tree region R with at most two external tree edges. Initially none. Take a centroid c, whose components after deletion have <=|R|/2 vertices (existence: walk into any component of size >|R|/2 until none). If two external edges have inside endpoints a,b, choose separator v as projection of c onto the unique path a--b, else v=c. Remove v. Every child has at most two external edges: one new edge to v and at most one old edge (if two old endpoints coincide, v equals that endpoint). If v=c, every child has size <=|R|/2. Otherwise any child larger than half must contain c, since any component not containing c lies in one component of R-c; the c-child contains neither old attachment, because v is the path projection. Its sole external edge is the new one, so the next split is a centroid and halves its size. Thus every two levels reduce size by at least half, depth O(log(N+1)). At most 3 children, exactly one separator per tree vertex. Centroid and projection can be constructed by linear traversals per region, total O(N log(N+1)); replay uses a simpler exhaustive centroid scan for tiny regions, not a benchmark of preprocessing.

Interface I_R is the union of adhesions on the at most two external edges, size <=2(w+1). For child D of separator v, I_D subset I_R union B_v. Store T_R(z,b) = minimum sum of factors assigned in R over compatible bag assignments with interface assignment z and b the OR of selected home-port bits in R (empty fibers +infinity). This extra bit is an exact two-state observer, not another spatial dimension. For each assignment on I_R union B_v, read the separator energy and its local home OR bit. Combine child pairs with convolution (u*v)_0=u0+v0, (u*v)_1=min(u1+v0,u0+v1,u1+v1). Minimize over B_v outside I_R. Correctness: running intersection implies a variable shared between child regions or with the outside appears on the corresponding adhesion; all separator/child assignments agree on their intersections by the common union assignment. Conversely any global assignment restricts to such choices. Every home-port bit counted in exactly one local region, so the OR flag is exact. Induction gives the table for all interfaces. Root interface empty; global min=min(T_root(0,0),T_root(0,1)), nonempty min=T_root(0,1). No assumption of legal initial matching or positive slack.

Recompute a table by enumerating <=2^(3w+3) union assignments and at most 3 pair convolutions; storage <=2*2^(2w+2) entries per region. A local edit invalidates only the cluster at which its home separator occurs and ancestors: O(log(t+1)) tables, not GDG's potentially linear directed-message wave. A pinned bit query temporarily sets incompatible entries in the home factor to +infinity, updates the ancestor chain, reads root minimum, restores original table and recomputes the same chain. Infinity addition/min is valid even if all fibers infeasible; no infinity-minus-infinity normalization. The same induction establishes exactness after arbitrary finite allowed edits and queries, preserving future observer scope. Precomputation time O(t 2^(3w+3) poly(w)+t log(t+1)) after factors assigned (factor aggregation separate).

## 2. Application to strict Hall

Use GDG/GDF exact arbitrary-root incidence representation of h(U)=c(U)-# labels with support subset U: unary c_p-l_p, one finite capacity-1 arc from chosen root to a label node and hard arcs to other support ports. Minimizing auxiliary bits gives the exact joint Hall term. One capacity delta edits one unary table; selecting port bits gives the OR. Ordinary legality iff root nonempty minimum >=0, strict iff >=1. A requested alpha_p(b) is the root global minimum with that one pinned bit. Original labels and decomposition remain available; no claim of support/topology change, simultaneous independent marginal sufficiency, or native X6 transfer. In this representation a query of simultaneous pins at q homes costs O(q log(t+1)) table rebuilds or less if ancestor overlap. General bounded-width dynamic tree DP is known as an algorithmic technique; no global novelty or shared-tool admission claim.

## 3. Replay scope

Exact GDG generator, residual selection and original label samples (0,F,F&0x5555,F&0xaaaa), with every 11th query starting at index 1 selected for new execution. Four edits (-1,+2,+1,-2) at the same cyclic port pair as GDG; at initialization and after each edit, compare global and nonempty minimum and both conditional minima of one designated port with independent exhaustive port cuts. Pin restoration checked after each pin. Greedy min-fill is a constructed width bound, not measured optimal treewidth. Small JS integers exact; Infinity only hard constraints. Counts are table row scans, not wall time or memory. Code below embeds original factors and does not use BRC arithmetic because this is the external auxiliary discrete model, not native Heartbeat/BRC-Shor computation. No rerun of all GDG marginals.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 const masks=m=>{let a=[];for(let s=m;;s=(s-1)&m){a.push(s);if(!s)return a}};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,updates:0,referenceCuts:0,globalChecks:0,nonemptyChecks:0,pinnedChecks:0,restorationChecks:0,clusters:0,maxBoundaryEdges:0,maxDepth:0,maxBagCount:0,buildRows:0,capacityRows:0,pinRows:0,capacityClusters:0,pinClusters:0,fullRebuildCapacityRows:0,maxWidth:0,mismatches:0};
 function solver(n,c,ss){
  const edges=[],unary=c.slice();let v=n;
  for(const e of ss){const ps=bits(e),p=ps[0];unary[p]--;if(ps.length>1){const a=v++;unary.push(0);edges.push([p,a,1]);for(const q of ps.slice(1))edges.push([a,q,Infinity])}}
  const adj=Array.from({length:v},()=>new Set());for(const [a,b] of edges){adj[a].add(b);adj[b].add(a)}
  const live=new Set(Array.from({length:v},(_,i)=>i)),order=[],B=[];
  while(live.size){let best=null,key=null;for(const p of live){const N=[...adj[p]].filter(q=>live.has(q));let fill=0;for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length;j++)if(!adj[N[i]].has(N[j]))fill++;const k=[fill,N.length,p];if(!key||k[0]<key[0]||k[0]===key[0]&&(k[1]<key[1]||k[1]===key[1]&&k[2]<key[2])){key=k;best=p}}
   const N=[...adj[best]].filter(q=>live.has(q));for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length;j++){adj[N[i]].add(N[j]);adj[N[j]].add(N[i])}
   order.push(best);B.push([best,...N]);live.delete(best);
  }
  const pos=Array(v);order.forEach((p,i)=>pos[p]=i);
  const old=Array.from({length:v},()=>[]), bm=B.map(b=>b.reduce((a,p)=>a|(1<<p),0));
  for(let i=0;i<v-1;i++){const j=B[i].length===1?v-1:Math.min(...B[i].slice(1).map(p=>pos[p]));ck(B[i].slice(1).every(p=>B[j].includes(p)),"adhesion");old[i].push(j);old[j].push(i)}
  const local=B.map((b,i)=>new Map(masks(bm[i]).map(s=>[s,(s>>order[i]&1)?unary[order[i]]:0])));
  for(const [a,b,z]of edges){const i=Math.min(pos[a],pos[b]);for(const [s,h]of local[i])if((s>>a&1)&&!(s>>b&1))local[i].set(s,h+z)}
  const nodes=[],copies=old.map((ns,i)=>Array.from({length:Math.max(1,ns.length)},(_,j)=>{const p=nodes.length;nodes.push({mask:bm[i],orig:j===0?i:-1,nei:[]});return p}));
  function link(a,b){nodes[a].nei.push(b);nodes[b].nei.push(a)}
  for(let i=0;i<v;i++){for(let j=1;j<copies[i].length;j++)link(copies[i][j-1],copies[i][j]);for(let j=0;j<old[i].length;j++){const k=old[i][j];if(i<k)link(copies[i][j],copies[k][old[k].indexOf(i)])}}
  ck(nodes.every(x=>x.nei.length<=3),"degree");
  stats.maxBagCount=Math.max(stats.maxBagCount,nodes.length);stats.maxWidth=Math.max(stats.maxWidth,...B.map(b=>b.length-1));
  const home=Array(v), clusters=[];
  function pieces(S,p){const result=[];const seen=new Set([p]);for(const q of nodes[p].nei)if(S.has(q)&&!seen.has(q)){const a=[q];seen.add(q);for(let i=0;i<a.length;i++)for(const z of nodes[a[i]].nei)if(S.has(z)&&!seen.has(z)){seen.add(z);a.push(z)}result.push(a)}return result}
  function path(S,a,b){let q=[a],pr=new Map([[a,-1]]);for(let i=0;i<q.length;i++){if(q[i]===b)break;for(const z of nodes[q[i]].nei)if(S.has(z)&&!pr.has(z)){pr.set(z,q[i]);q.push(z)}}ck(pr.has(b),"path");let out=[];for(let z=b;z!==-1;z=pr.get(z))out.push(z);return out}
  function build(S,ext,parent,depth){
   ck(ext.length<=2,"boundary");stats.maxBoundaryEdges=Math.max(stats.maxBoundaryEdges,ext.length);stats.maxDepth=Math.max(stats.maxDepth,depth);
   let p=[...S].find(x=>pieces(S,x).every(a=>a.length*2<=S.size));ck(p!==undefined,"centroid");
   if(ext.length===2){const P=new Set(path(S,ext[0][0],ext[1][0]));p=path(S,p,ext[0][0]).find(x=>P.has(x))}
   const I=ext.reduce((m,[a,b])=>m|(nodes[a].mask&nodes[b].mask),0),C={p,I,parent,depth,children:[],table:null,rows:masks(I|nodes[p].mask)};clusters.push(C);home[p]=C;
   for(const a of pieces(S,p)){let A=new Set(a),q=nodes[p].nei.find(z=>A.has(z));C.children.push(build(A,[...ext.filter(([x])=>A.has(x)),[q,p]],C,depth+1))}
   return C
  }
  const root=build(new Set(nodes.map((_,i)=>i)),[],null,0);
  stats.clusters+=clusters.length;
  for(const C of clusters)for(const D of C.children)ck((D.I&~(C.I|nodes[C.p].mask))===0,"child interface");
  let pin=null;
  function calc(C,kind){
   const x=nodes[C.p],i=x.orig,tab=new Map();
   for(const s of C.rows){const t=s&x.mask;let h=i<0?0:local[i].get(t);
    if(pin&&i===pin.i&&((t>>order[i]&1)!==pin.b))h=Infinity;
    let a=(i>=0&&order[i]<n&&(t>>order[i]&1))?[Infinity,h]:[h,Infinity];
    for(const D of C.children){const b=D.table.get(s&D.I);a=[a[0]+b[0],Math.min(a[1]+b[0],a[0]+b[1],a[1]+b[1])]}
    const k=s&C.I,old=tab.get(k)??[Infinity,Infinity];tab.set(k,[Math.min(a[0],old[0]),Math.min(a[1],old[1])])
   }
   C.table=tab;stats[kind+"Rows"]+=C.rows.length;if(kind!=="build")stats[kind+"Clusters"]++;
  }
  for(let i=clusters.length-1;i>=0;i--)calc(clusters[i],"build");
  const fullRows=clusters.reduce((s,C)=>s+C.rows.length,0);
  function repair(p,kind){for(let C=home[copies[pos[p]][0]];C;C=C.parent)calc(C,kind)}
  function update(p,d){const i=pos[p];for(const [s,h]of local[i])if(s>>p&1)local[i].set(s,h+d);repair(p,"capacity");stats.fullRebuildCapacityRows+=fullRows}
  function query(p,b){pin={i:pos[p],b};repair(p,"pin");const q=Math.min(...root.table.get(0));pin=null;repair(p,"pin");return q}
  return {update,query,root:()=>root.table.get(0).slice()}
 }
 function check(n,c,ss,ref){
  const s=solver(n,c,ss),d=Array(n).fill(0);
  function verify(p){let h=Infinity,non=Infinity,mm=[Infinity,Infinity];for(let u=0;u<1<<n;u++){const x=ref(u)+bits(u).reduce((a,j)=>a+d[j],0);h=Math.min(h,x);if(u)non=Math.min(non,x);const b=u>>p&1;mm[b]=Math.min(mm[b],x);stats.referenceCuts++}
   const r=s.root();ck(Math.min(...r)===h,"global");ck(r[1]===non,"nonempty");stats.globalChecks++;stats.nonemptyChecks++;
   for(let b=0;b<2;b++){ck(s.query(p,b)===mm[b],"pin");stats.pinnedChecks++;ck(s.root().every((x,i)=>x===r[i]),"restore");stats.restorationChecks++}
  }
  const p=(stats.selectedQueries-1)%n,q=(p+1)%n;verify(p);
  for(const [i,delta] of [[p,-1],[q,2],[p,1],[q,-2]]){ck(c[i]+d[i]+delta>=0,"capacity");d[i]+=delta;s.update(i,delta);stats.updates++;verify(i===p?q:p)}
 }
 for(const {n,m,c,N,M,A} of models){
  const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
  for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
  for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
  function state(R,F){stats.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;stats.selectedQueries++;if((stats.selectedQueries-1)%11===0){stats.sampledQueries++;check(n,c,bits(z).map(j=>A[j].e),u=>cap[u]-pc(z&L[u]))}}}
  state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}
 }
 return stats;
}
console.log(JSON.stringify(replay(),null,2));
```

Actual executed output:
```json
{
  "models": 350,
  "originalSubsets": 376960,
  "residualStates": 2920,
  "selectedQueries": 11016,
  "sampledQueries": 1002,
  "updates": 4008,
  "referenceCuts": 211840,
  "globalChecks": 5010,
  "nonemptyChecks": 5010,
  "pinnedChecks": 10020,
  "restorationChecks": 10020,
  "clusters": 11522,
  "maxBoundaryEdges": 2,
  "maxDepth": 6,
  "maxBagCount": 30,
  "buildRows": 80504,
  "capacityRows": 84976,
  "pinRows": 424480,
  "capacityClusters": 12662,
  "pinClusters": 63304,
  "fullRebuildCapacityRows": 322016,
  "maxWidth": 5,
  "mismatches": 0
}
```

## 4. Control and next problem

Account entries verified at 11c31d3ffd87dd690748e1b110a2141e3ff19b8f; current EM control Source 863cb3a0d563a4619d766e645df881aba13719db. P000 V4/V5, ACTIVE worldview, relation preservation and portable protocol read. Original read request r4-20261129-1234-ec49as-topic-read SUCCEEDED: exact publication directory absent, native operational owner projection not evaluated, execution_authorized=false. Backend transport authenticated, own research session not established in this context. Independent portable work only; no CLAIM, no other owner adoption, no Result or Review, no new identity. Activity linkage and canonical integration pending. Next: reduce union assignment cost using two-interface transfer matrices, recover explicit optimal cut witnesses via stored argmins, and compare full runtime/physical memory on frozen larger models. Explore batched changes and topology-edit criteria separately. Do not redo completed GDG or replace BRC16943.
