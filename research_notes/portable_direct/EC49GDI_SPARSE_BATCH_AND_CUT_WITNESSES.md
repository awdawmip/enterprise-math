# EC49GDI — Sparse batched Hall contraction and output-sensitive optimal cut certificates

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary discrete Hall model only. Predecessor read in full: 054ad118bdc5767388ed1bbe4efd2943e15227d5:research_notes/portable_direct/EC49GDH_BALANCED_HALL_CONTRACTION.md (blob 6a74eae3cea3f88fa4ee2768cb90ca9eaefe1d3f). Its exact original generator (GDB pin 931f8b4b9febc39939c6891b8cb939031fdaece0), selection order, seed 20261128, and every-11th sample preserved. New experiment changes only capacity edit/query schedule. BRC16943 bytes not recovered; 25<=M14<=27 and next structure 2046 historical, no native attribution. 

## 1. Sparse batch theorem

Use GDH's degree-three separator hierarchy on N<=2t copied tree bags, with at most two external edges per cluster, and with each grandchild of a cluster of size m having size <=m/2. Let q distinct existing home bags be edited simultaneously (coalesce multiple changes at a home first). No topology, variable incidence or decomposition change. Energies integers or +infinity. Each cluster has a unique separator home; at most three children. Define D as the union of ancestor chains of the q edited home clusters, including the homes. Only these tables need rebuilding: unchanged subtrees keep their exact previous table. Mark upward from each home, stopping at a previously marked node; traverse only the marked subtree from the root in postorder and recalculate each marked table once. Marking and traversal O(|D|+q); input coalescing and local factor edits separate.

Claim: |D| = O(q(1+log(N/q))) for 1<=q<=N, and 0 for q=0. Proof: classify cluster sizes in dyadic bands [2^j,2^(j+1)) for j>=0. On any ancestor chain at most two nodes belong to one band (grandchild size at most half). All nodes in D lie on one of q chains, hence at most 2q per band. Furthermore each original tree vertex is contained in at most two clusters in a band, by the nested partition and same grandchild property; sum of cluster sizes in each band <=2N, so at most 2N/2^j clusters per band. Summing min(2q,2N/2^j) over j gives O(q(1+log(N/q))). This avoids the false implication that fixed depth alone yields this stronger batch bound. With C_w=2^(3w+3)poly(w), batch cost O(C_w q(1+log(N/q))) after coalescing, storage unchanged up to mark bits. Root nonempty minimum remains O(1). For q=N bound is linear, for q=1 logarithmic. Duplicate opposite deltas can cancel before touching the tree. For a simultaneous pin query add temporary local constraints at q homes, read root and restore the saved local tables with another batched repair; exact even for infeasible fibers. No uniform sublinear cost for emitting all port marginals.

## 2. Output-sensitive witness theorem

For each finite table entry T_R(z,b) store one achieving union assignment on I_R union B_v and the chosen bit b_D for each child. During recomputation enumerate child flag vectors (at most 8), enforce OR with local home bit, keep the least cost. This is a constant multiplier to GDH's bound, storage one assignment mask and <=3 bits per entry (O(w) bits plus indexing). Infinity entries have no argmin. By induction the chosen child entries and local assignment glue to an actual global optimizer: running intersection and equality on adhesions suffice, and home marks uniquely cover ports. To output the selected PORT set U, trace only children with flag 1. A flag-0 region has no selected home port, so its auxiliary assignments need not be emitted; it still has a finite attaining extension. Report root flag 0 as the empty port set. For root flag 1 with finite value, every visited cluster is an ancestor of at least one selected home; if the witness has s selected ports in h distinct home bags, then 1<=h<=min(s,N). Apply the same dyadic proof: O(h(1+log(N/h))) visited clusters and O(s) output, with O(poly(w)) bit work per visited cluster; equivalently a bound O(s(1+log(1+N/s))) on visits even when multiple ports share a home and constant O(1) flag-0 answer. No need to reconstruct every auxiliary assignment; emitting full assignment can cost linear. The returned port set attains the exact Hall value h(U): any chosen auxiliary assignment yields >=h(U), and strict inequality would contradict global minimality under the same root flag. Thus if nonempty minimum <1 it yields an explicit violating nonempty Hall cut. For independently certifying that cut evaluate the original labeled supports and capacities; this may require scanning original inputs. A witness with value >=1 by itself is not a global legality certificate; that follows from the exact DP. Argmins updated atomically with values; old argmins cannot be reused after changed tables unless verified.

The bound applies to the actual returned witness homes and cardinality, not the smallest cardinality among all minimizers. A lexicographic (energy, selected-port count) semiring variant chooses a minimum-cardinality witness by additive counts and lexicographic min; retain +infinity as infeasible, no infinity subtraction. Its proof follows the same local induction; this variant not executed here.

## 3. Actual replay
Exact predecessor solver adapted only to store argmins, add deduplicated batched repair and trace, and change check routine. Original frozen synthetic model generation and subsampling unchanged. Sparse two-port edit (-1,+2) and inverse; dense all-port +1 and inverse, with cancelling duplicate edits. At each initial/updated state independent exhaustive port-cut enumeration checks global and nonempty minima; both root flag witnesses checked by direct original Hall sum. Finite integer arithmetic; Infinity hard constraints only. Counts below reflect actual execution, serial baseline counts rows per changed home ancestor chain on the same representation, not independently timed runtime. Code retains predecessor single-update/pin helper functions but this replay does not execute them. 

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 const masks=m=>{let a=[];for(let s=m;;s=(s-1)&m){a.push(s);if(!s)return a}};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,updates:0,referenceCuts:0,globalChecks:0,nonemptyChecks:0,pinnedChecks:0,restorationChecks:0,clusters:0,maxBoundaryEdges:0,maxDepth:0,maxBagCount:0,buildRows:0,capacityRows:0,pinRows:0,capacityClusters:0,pinClusters:0,fullRebuildCapacityRows:0,maxWidth:0,mismatches:0,batches:0,batchHomes:0,batchRows:0,serialBatchRows:0,batchClusters:0,witnessCalls:0,witnessVisits:0,witnessPorts:0,nonemptyWitnesses:0,emptyWitnesses:0};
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
  // Store a finite argmin with child OR flags for every table entry.
  function calc(C,kind){
   const x=nodes[C.p],i=x.orig,tab=new Map(),arg=new Map();
   for(const s of C.rows){const t=s&x.mask;let h=i<0?0:local[i].get(t);
    if(pin&&i===pin.i&&((t>>order[i]&1)!==pin.b))h=Infinity;
    const localBit=+(i>=0&&order[i]<n&&!!(t>>order[i]&1));
    const k=s&C.I;if(!tab.has(k)){tab.set(k,[Infinity,Infinity]);arg.set(k,[null,null])}
    for(let flags=0;flags<(1<<C.children.length);flags++){
     let value=h,b=localBit;for(let j=0;j<C.children.length;j++){const D=C.children[j],z=flags>>j&1;b|=z;value+=D.table.get(s&D.I)[z]}
     if(value<tab.get(k)[b]){tab.get(k)[b]=value;arg.get(k)[b]={s,flags}}
    }
   }
   C.table=tab;C.arg=arg;stats[kind+"Rows"]+=C.rows.length;if(kind!=="build")stats[kind+"Clusters"]++;
  }
  for(let i=clusters.length-1;i>=0;i--)calc(clusters[i],"build");
  const fullRows=clusters.reduce((s,C)=>s+C.rows.length,0);
  function repair(p,kind){for(let C=home[copies[pos[p]][0]];C;C=C.parent)calc(C,kind)}
  function update(p,d){const i=pos[p];for(const [s,h]of local[i])if(s>>p&1)local[i].set(s,h+d);repair(p,"capacity");stats.fullRebuildCapacityRows+=fullRows}
  function query(p,b){pin={i:pos[p],b};repair(p,"pin");const q=Math.min(...root.table.get(0));pin=null;repair(p,"pin");return q}
  function batch(edits){
   const byPort=new Map();for(const [p,d] of edits)byPort.set(p,(byPort.get(p)||0)+d);
   const dirty=new Set();
   for(const [p,d] of byPort){if(!d)continue;const i=pos[p];
    for(const [s,h] of local[i])if(s>>p&1)local[i].set(s,h+d);
    stats.batchHomes++;
    for(let C=home[copies[i][0]];C;C=C.parent)stats.serialBatchRows+=C.rows.length;
    for(let C=home[copies[i][0]];C&&!dirty.has(C);C=C.parent)dirty.add(C);
   }
   function visit(C){if(!dirty.has(C))return;for(const D of C.children)visit(D);calc(C,"batch")}
   visit(root);stats.batches++;
  }
  function witness(b){
   if(root.table.get(0)[b]===Infinity)return null;
   let mask=0;stats.witnessCalls++;
   function trace(C,k,flag){
    if(!flag)return;stats.witnessVisits++;
    const a=C.arg.get(k)[flag];ck(a!==null,"finite argmin");
    const i=nodes[C.p].orig;if(i>=0&&order[i]<n&&(a.s>>order[i]&1))mask|=1<<order[i];
    for(let j=0;j<C.children.length;j++){const D=C.children[j];if(a.flags>>j&1)trace(D,a.s&D.I,1)}
   }
   trace(root,0,b);stats.witnessPorts+=pc(mask);if(b)stats.nonemptyWitnesses++;else stats.emptyWitnesses++;
   return mask
  }
  return {batch,witness,root:()=>root.table.get(0).slice()}
 }
 function check(n,c,ss,ref){
  const s=solver(n,c,ss),d=Array(n).fill(0);
  function value(u){return ref(u)+bits(u).reduce((a,j)=>a+d[j],0)}
  function verify(){let h=Infinity,non=Infinity;for(let u=0;u<1<<n;u++){const x=value(u);h=Math.min(h,x);if(u)non=Math.min(non,x);stats.referenceCuts++}
   const r=s.root();ck(Math.min(...r)===h,"global");ck(r[1]===non,"nonempty");stats.globalChecks++;stats.nonemptyChecks++;
   for(let b=0;b<2;b++){const u=s.witness(b);ck(u!==null&&+(u!==0)===b&&value(u)===r[b],"witness")}
  }
  const p=(stats.selectedQueries-1)%n,q=(p+1)%n;verify();
  // Sparse two-port batch, inverse, dense batch with duplicate cancellation, inverse.
  const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);
  for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){
   for(const [i,delta] of edits)d[i]+=delta;ck(d.every((x,i)=>c[i]+x>=0),"capacity");
   s.batch(edits);stats.updates+=edits.length;verify();
  }
  ck(d.every(x=>x===0),"restore");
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

```json
{
  "models": 350,
  "originalSubsets": 376960,
  "residualStates": 2920,
  "selectedQueries": 11016,
  "sampledQueries": 1002,
  "updates": 17142,
  "referenceCuts": 211840,
  "globalChecks": 5010,
  "nonemptyChecks": 5010,
  "pinnedChecks": 0,
  "restorationChecks": 0,
  "clusters": 11522,
  "maxBoundaryEdges": 2,
  "maxDepth": 6,
  "maxBagCount": 30,
  "buildRows": 80504,
  "capacityRows": 0,
  "pinRows": 0,
  "capacityClusters": 0,
  "pinClusters": 0,
  "fullRebuildCapacityRows": 0,
  "maxWidth": 5,
  "mismatches": 0,
  "batches": 4008,
  "batchHomes": 13134,
  "batchRows": 202724,
  "serialBatchRows": 306552,
  "batchClusters": 29390,
  "witnessCalls": 10020,
  "witnessVisits": 15570,
  "witnessPorts": 5258,
  "nonemptyWitnesses": 5010,
  "emptyWitnesses": 5010
}
```

## 4. Control and next frontier
Current exact-topic read r4-20261129-1326-ec49as-topic-read SUCCEEDED at Source 37415d56f2ca59898eb8a8805df08b8851e8cdb2: publication directory absent, native operational/owner view not evaluated, execution_authorized=false. Authenticated transport is not private research identity. Independent portable research only; no shared CLAIM, Result, Review or new identity. Global entry snapshot 207559f81ac1ae739eb0cacebfb4d10bf02edc9d. P000 and ACTIVE worldview retained, no native physical arithmetic performed. Next: exploit adhesion structure to reduce C_w and benchmark whole runtime/physical memory; implement lexicographic minimum-cardinality and jointly pinned witnesses, then investigate admissible topology edits. Preserve original frozen model and historical native frontier.
