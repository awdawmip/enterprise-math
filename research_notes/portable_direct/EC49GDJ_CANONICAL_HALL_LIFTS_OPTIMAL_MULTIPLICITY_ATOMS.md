# EC49GDJ — Canonical Hall cut lifts, exact optimal multiplicity and minimal-cut atom enumeration

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary discrete Hall model, not native physics. Predecessor c12e29e80b0110a775b0cd9867244ed15d202bb0:research_notes/portable_direct/EC49GDI_SPARSE_BATCH_AND_CUT_WITNESSES.md, blob 760e046e36b410bb3c76d83dffcca8e289ff509b, read in full. Exact frozen generator, seed 20261128, model sequence, sampling and GDI capacity edit sequence retained. No BRC16943 byte recovery, physical attribution or repin: historical 25<=M14<=27, next structure 2046.

## 1. Canonical lift theorem (why counting ordinary GDF lifts is wrong)

For finite ports P, nonnegative integral capacities c and labeled nonempty supports E_j, define h(U)=c(U)-sum_j 1[E_j subset U]. GDF chooses root r_j in each E_j, subtracts 1 from its unary coefficient, and uses for non-singletons a fresh auxiliary a_j and unit arc r_j -> a_j, hard arcs a_j -> q for every q in E_j minus r_j. Binary variables indicate source-side membership; hard arc disallows (1,0). For r_j=0 and all other support ports selected, both a_j=0 and a_j=1 attain the same local minimum; counting auxiliary optimizers therefore counts representations, not port cuts. Minimal example: P={p,q}, c=(1,1), one support {p,q}, root p. For U={q} two lifts have h(U)=1. With all three nonempty cuts having h=1, original lift counts 4 instead of 3.

Add hard arc a_j -> r_j. This adds no undirected adjacency, no new vertex, and no change of any bag or adhesion. Now for fixed U the unique attaining auxiliary assignment is a_j=1 iff E_j subset U: if a_j=1 some support port is 0 the lift is infeasible; if all support ports are 1, a_j=1 has unit-arc cost 0 versus 1 for a_j=0; otherwise a_j=0 uniquely feasible. For singleton labels no auxiliary is needed. Thus min over all auxiliary assignments is precisely h(U), and each U has exactly one lift attaining h(U). All original labeled supports remain retained. Any capacity change or simultaneous pinning of ports preserves this pointwise theorem, for arbitrary finite sequences on fixed topology; future label/auxiliary edits are outside this quotient unless revalidated.

## 2. Counting and lexicographic witness semiring

Use GDH/GDI cluster hierarchy, with home ports counted exactly once and OR flag b for whether some home port is selected. For each finite table entry store (v,C,s,D): minimum energy, number of attaining assignments, least selected-home-port count among energy minimizers, number of such minimum-cardinality assignments. Infeasible=(+infty,0,+infty,0). Independent children with matching interface assignment multiply counts and add energies/cardinalities: (v1+v2,C1*C2,s1+s2,D1*D2); for mutually exclusive alternatives choose lower v; if equal sum C, choose lower s and retain its D, summing D on equal s. Include each local assignment once, local home bit contributes to s; each child flag vector determined uniquely by the assignment. Distinct parent union assignments or child flags give disjoint full assignments, while consistent child assignments glue uniquely by running intersection. Induction on cluster tree proves these four values exact, with argmin chosen by (v,s). At root, canonical-lift theorem identifies counts C and D with distinct PORT sets, not auxiliary lifts, for each empty/nonempty flag. Any energy minimizer of the lifted objective must be its unique canonical lift or it could be strictly improved without changing any pins/flag. Thus GDI output-sensitive witness trace now returns a smallest-cardinality optimum. Count precision is integer, not probabilities or signed amplitudes. Exact BigInt counters may require O(n_aux+n_ports) bits per entry (number of assignments <=2^variables); at root <=2^|P|. Arithmetic operation count inherits GDI up to constant additions/multiplications, but bit-complexity includes big-integer operations. No claim of wall-time improvement. Original topology, factors, root choices retained; count summary alone not a substitute for joint relations.

## 3. Minimal nonempty optimum atoms are disjoint and enumerable

Let m=min_{nonempty U} h(U), P nonempty. h is submodular: additive capacities are modular, and each containment indicator is supermodular (check both sets contain support, exactly one, or neither). If distinct inclusion-minimal nonempty minimizers A,B intersect, submodularity gives h(A intersect B)+h(A union B)<=2m, and both terms >=m, hence the intersection also minimizes; minimality forces A=B. Thus atoms are pairwise disjoint, at most |P|. If m<0, even disjoint minimizers are impossible because h(empty)=0 and h(A union B)<=2m<m. More strongly, all nonempty minimizers in that case intersect and their intersection is a nonempty unique least minimizer. For m>=0 the atoms may be multiple; they need not generate every optimum by arbitrary union. For instance two independent singleton ports of capacity 1 and no labels have m=1, each singleton is an atom but their union has h=2.

Algorithm: read m, choose a least-cardinality nonempty root optimum using section 2, output it, batch-pin its ports to zero, repeat while the constrained root nonempty minimum equals m. Any chosen optimum is a global atom: every proper nonempty minimizing subset would be feasible and smaller. All other global atoms are disjoint from the pins and remain feasible; hence termination iff all atoms emitted. Restore all temporary pins in one GDI batch. Exactly a+1 root tests for a atoms (not counting any checks made by replay); no need to enumerate all optimum cuts. Let h_i be distinct home bags of atom i, H=sum_i h_i<=|P| (a home may recur; bound by number of disjoint selected ports). Each trace and pin uses O_w(h_i(1+log(N/h_i))) visits, plus output, root tests and one restore; total O_w(H(1+log(aN/H))) by concavity, with H>0. Cap each individual cost by the actual hierarchy bound; restoration costs O_w(q(1+log(N/q))) for q distinct pinned homes. Counts are not needed for correctness of atom enumeration, but obtained jointly for the observer. The count of all minimizing nonempty cuts is not necessarily the atom count. No inference about original label subsets or physical structures.

## 4. Replay

GDI pinned source generator and sampling unchanged. The only added graph arc is a_j->r_j hard. The dynamic contraction stores exact BigInt multiplicities, cardinality and lexicographic argmin. At each original and updated state, compare both flag fibers against independent exhaustive original Hall sums (not auxiliary enumeration), verify exact count, smallest size, minimum-size count and witness. Additionally test joint pin p=0,q=1 (including infeasible empty fiber), restore, enumerate all minimal nonempty minimizer atoms and compare to brute-force subset-minimal filtering, restore. Same sparse and dense capacity batches/inverses as GDI. Tests in the frozen sampled query family only. JavaScript bitmasks use the small frozen instance bounds, not a general scalable bitset. General proofs independent of replay.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 const masks=m=>{let a=[];for(let s=m;;s=(s-1)&m){a.push(s);if(!s)return a}};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={optimalCountChecks:0,minSizeChecks:0,minSizeCountChecks:0,conditionalPinQueries:0,conditionedReferenceCuts:0,atomEnumerationStates:0,atoms:0,atomPinBatches:0,atomWitnessPorts:0,restoredStateChecks:0,maxOptimalCount:0,maxAtomCount:0,models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,updates:0,referenceCuts:0,globalChecks:0,nonemptyChecks:0,pinnedChecks:0,restorationChecks:0,clusters:0,maxBoundaryEdges:0,maxDepth:0,maxBagCount:0,buildRows:0,capacityRows:0,pinRows:0,capacityClusters:0,pinClusters:0,fullRebuildCapacityRows:0,maxWidth:0,mismatches:0,batches:0,batchHomes:0,batchRows:0,serialBatchRows:0,batchClusters:0,witnessCalls:0,witnessVisits:0,witnessPorts:0,nonemptyWitnesses:0,emptyWitnesses:0};
 function solver(n,c,ss){
  const edges=[],unary=c.slice();let v=n;
  for(const e of ss){const ps=bits(e),p=ps[0];unary[p]--;if(ps.length>1){const a=v++;unary.push(0);edges.push([p,a,1]);edges.push([a,p,Infinity]);for(const q of ps.slice(1))edges.push([a,q,Infinity])}}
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
  let pin=null;const pins=new Map();
  // Store a finite argmin with child OR flags for every table entry.
  function calc(C,kind){
   const x=nodes[C.p],i=x.orig,tab=new Map(),arg=new Map(),cnt=new Map(),sz=new Map(),mincnt=new Map();
   for(const s of C.rows){const t=s&x.mask;let h=i<0?0:local[i].get(t);
    if(pin&&i===pin.i&&((t>>order[i]&1)!==pin.b))h=Infinity;
    if(i>=0&&pins.has(order[i])&&((t>>order[i]&1)!==pins.get(order[i])))h=Infinity;
    const localBit=+(i>=0&&order[i]<n&&!!(t>>order[i]&1));
    const k=s&C.I;if(!tab.has(k)){tab.set(k,[Infinity,Infinity]);arg.set(k,[null,null]);cnt.set(k,[0n,0n]);sz.set(k,[Infinity,Infinity]);mincnt.set(k,[0n,0n])}
    for(let flags=0;flags<(1<<C.children.length);flags++){
     let value=h,b=localBit,ways=1n,card=localBit,minways=1n;
     for(let j=0;j<C.children.length;j++){const D=C.children[j],z=flags>>j&1,dk=s&D.I;b|=z;value+=D.table.get(dk)[z];ways*=D.count.get(dk)[z];card+=D.size.get(dk)[z];minways*=D.mincount.get(dk)[z]}
     if(value===Infinity)continue;
     if(value<tab.get(k)[b]){tab.get(k)[b]=value;cnt.get(k)[b]=ways;sz.get(k)[b]=card;mincnt.get(k)[b]=minways;arg.get(k)[b]={s,flags}}
     else if(value===tab.get(k)[b]){
      cnt.get(k)[b]+=ways;
      if(card<sz.get(k)[b]){sz.get(k)[b]=card;mincnt.get(k)[b]=minways;arg.get(k)[b]={s,flags}}
      else if(card===sz.get(k)[b])mincnt.get(k)[b]+=minways;
     }
    }
   }
   C.table=tab;C.arg=arg;C.count=cnt;C.size=sz;C.mincount=mincnt;stats[kind+"Rows"]+=C.rows.length;if(kind!=="build")stats[kind+"Clusters"]++;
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
  function restrict(edits){
   const dirty=new Set();
   for(const [p,b] of edits){
    if(b===null){if(!pins.has(p))continue;pins.delete(p)}
    else {if(pins.get(p)===b)continue;pins.set(p,b)}
    for(let C=home[copies[pos[p]][0]];C&&!dirty.has(C);C=C.parent)dirty.add(C);
   }
   function visit(C){if(!dirty.has(C))return;for(const D of C.children)visit(D);calc(C,"pin")}
   visit(root);
  }
  return {batch,witness,restrict,root:()=>root.table.get(0).slice(),
    rootStats:()=>[0,1].map(b=>({v:root.table.get(0)[b],count:root.count.get(0)[b],size:root.size.get(0)[b],mincount:root.mincount.get(0)[b]}))}
 }
 function check(n,c,ss,ref){
  const s=solver(n,c,ss),d=Array(n).fill(0);
  function value(u){return ref(u)+bits(u).reduce((a,j)=>a+d[j],0)}
  function reference(pins,main){
   const r=[{v:Infinity,count:0n,size:Infinity,mincount:0n,opts:[]},{v:Infinity,count:0n,size:Infinity,mincount:0n,opts:[]}];
   for(let u=0;u<1<<n;u++){
    if(main)stats.referenceCuts++;else stats.conditionedReferenceCuts++;
    if(!pins.every(([p,b])=>((u>>p)&1)===b))continue;
    const x=value(u),t=+(u!==0),k=pc(u),z=r[t];
    if(x<z.v){z.v=x;z.count=1n;z.size=k;z.mincount=1n;z.opts=[u]}
    else if(x===z.v){z.count++;z.opts.push(u);if(k<z.size){z.size=k;z.mincount=1n}else if(k===z.size)z.mincount++}
   }
   return r;
  }
  function compare(r,pins){
   const got=s.rootStats();
   for(let b=0;b<2;b++){
    ck(got[b].v===r[b].v,"energy");ck(got[b].count===r[b].count,"optimal count");stats.optimalCountChecks++;
    ck(got[b].size===r[b].size,"min cardinality");stats.minSizeChecks++;
    ck(got[b].mincount===r[b].mincount,"min cardinality count");stats.minSizeCountChecks++;
    stats.maxOptimalCount=Math.max(stats.maxOptimalCount,Number(got[b].count));
    const u=s.witness(b);
    if(r[b].v===Infinity)ck(u===null,"infeasible witness");
    else ck(u!==null&&+(u!==0)===b&&value(u)===r[b].v&&pc(u)===r[b].size&&pins.every(([p,t])=>((u>>p)&1)===t),"lex witness");
   }
  }
  function verify(){
   const r=reference([],true);compare(r,[]);stats.globalChecks++;stats.nonemptyChecks++;
   const p=(stats.selectedQueries-1)%n,q=(p+1)%n;
   const joint=[[p,0],[q,1]];
   s.restrict(joint);compare(reference(joint,false),joint);stats.conditionalPinQueries++;
   s.restrict(joint.map(([p])=>[p,null]));compare(r,[]);stats.restoredStateChecks++;
   const opts=r[1].opts,expected=opts.filter(u=>!opts.some(v=>v!==u&&(v&u)===v)).sort((a,b)=>a-b);
   let atoms=[],excluded=0;
   while(s.root()[1]===r[1].v){
    const u=s.witness(1);ck(u!==null&&u!==0&&(u&excluded)===0,"atom disjoint");
    atoms.push(u);excluded|=u;stats.atomWitnessPorts+=pc(u);
    s.restrict(bits(u).map(p=>[p,0]));stats.atomPinBatches++;
   }
   atoms.sort((a,b)=>a-b);ck(JSON.stringify(atoms)===JSON.stringify(expected),"minimal atom set");
   stats.atoms+=atoms.length;stats.maxAtomCount=Math.max(stats.maxAtomCount,atoms.length);stats.atomEnumerationStates++;
   s.restrict(bits(excluded).map(p=>[p,null]));compare(r,[]);stats.restoredStateChecks++;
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

Actual execution in isolated JS, exact finite integer energy and BigInt multiplicities:
```json
{
  "optimalCountChecks": 40080,
  "minSizeChecks": 40080,
  "minSizeCountChecks": 40080,
  "conditionalPinQueries": 5010,
  "conditionedReferenceCuts": 211840,
  "atomEnumerationStates": 5010,
  "atoms": 7331,
  "atomPinBatches": 7331,
  "atomWitnessPorts": 7421,
  "restoredStateChecks": 10020,
  "maxOptimalCount": 6,
  "maxAtomCount": 5,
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
  "pinRows": 652870,
  "capacityClusters": 0,
  "pinClusters": 95133,
  "fullRebuildCapacityRows": 0,
  "maxWidth": 5,
  "mismatches": 0,
  "batches": 4008,
  "batchHomes": 13134,
  "batchRows": 202724,
  "serialBatchRows": 306552,
  "batchClusters": 29390,
  "witnessCalls": 42401,
  "witnessVisits": 85188,
  "witnessPorts": 27820,
  "nonemptyWitnesses": 27371,
  "emptyWitnesses": 15030
}
```

## 5. Control and next

Global current entry immutable snapshot 098e51577e31db7cf6695f7b6b1f201895a976af; current EM source 6565c674c38b32711a3767089b4d66fe093918c1. P000 global V4/source V5 and ACTIVE worldview, joint/residual contracts and portable research protocol respected. Exact-topic read r4-20261129-1430-ec49as-topic-read SUCCEEDED: NO_CANONICAL_PUBLICATION_DIRECTORY; native_operational_view_evaluated=false; execution_authorized=false. Authenticated transport is not private researcher identity; independent portable work only, no shared CLAIM, new identity, formal Result or Review. Activity association and canonical integration pending. Next: for m=0 characterize full zero-slack cut lattice via SCC implication and count/order-ideal structure; compare root multiplicity against compact lattice representation, and use atom enumeration for adaptive joint capacity constraints. Also reduce width-dependent contraction costs and benchmark full runtime/memory. Preserve frozen generator and native archive boundary.
