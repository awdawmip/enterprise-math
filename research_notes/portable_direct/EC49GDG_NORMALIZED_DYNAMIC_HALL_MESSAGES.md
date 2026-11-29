# EC49GDG — Normalized dynamic Hall messages and exact local stopping

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_DYNAMIC_QUERY_REPLAY / NOT_REVIEWED. Auxiliary discrete Hall relation model, not native physical computation. Predecessor read and checked: 420036ad274b29efa61503eace12cc691218dc12:research_notes/portable_direct/EC49GDF_ALL_PORT_HALL_SLACK_MIN_MARGINALS.md (blob e52dec8f445587712e2f9199a0b2da5877148077). Frozen scientific generator remains GDB 931f8b4b9febc39939c6891b8cb939031fdaece0:research_artifacts/portable_direct/EC49GDB/residual_boundary_replay.js via exact GDF embedded generator and sampling; same 350 models, seed, residual sampling, and sampled selected labels. No recovery or substitution of BRC16943; inherited 25<=M14<=27 and next physical structure 2046 not independently revalidated.

## 1. Fixed-tree capacity updates: exact scalar/shape split

Retain GDF factor tree and all original labeled supports. Let bag i have local energy L_i(x), equal to sum of assigned signed unary and nonnegative cut factors. Bag assignments agree on each adhesion. Energies are integers or +infinity (hard incompatibility); assume at least one finite global configuration, as is always true for this Hall representation (all ports and auxiliary bits zero). For oriented edge i->j, true message m_ij(z) is the minimum energy in the i-side conditioned on adhesion trace z. Set a_ij=min_z m_ij(z) finite, n_ij=m_ij-a_ij (infinity unchanged). On each side there is a finite trace. The normalized messages satisfy exactly

n_ij = norm [ min_{x agreeing with z} ( L_i(x) + sum_{k neighbor i, k!=j} n_ki(x|I_ki) ) ],

where norm subtracts the finite minimum. Proof: true incoming messages differ from their normalized representatives by scalar constants independent of x. These constants pull out of both minimizations and cancel under norm. Induct on the sender side. Let B_i(x)=L_i(x)+sum_k n_ki(x|I_ki) and H=min global energy. Then the true conditional minimum given bag assignment x is

C_i(x) = H + B_i(x) - min_y B_i(y).

Proof: each true incident message adds its scalar offset; their sum is independent of x and must equal H-min B_i. For a finite initial calibration, H can be recovered at a root by summing all upward normalization offsets (computed with normalized child messages) and the root's normalized local minimum. No enumeration of port cuts is required for initialization. Infinite states are kept infinite; no infinity-infinity operation is allowed.

## 2. Exact one-site repair and stopping theorem

Change one capacity c_p by integer delta with c_p+delta>=0, hence add delta*x_p to the unary factor at a chosen home bag a. Other local tables and hard constraints are fixed. The incoming messages at a remain exactly unchanged because they depend on disjoint tree sides not containing the edit. Therefore the new global minimum is

H' = H + min_x (B_a(x)+delta*x_p) - min_x B_a(x).

Each oriented message pointing toward a is unchanged. Recompute outgoing normalized messages from a, propagating away only along an edge whose new normalized table differs from its old normalized table. If it is unchanged, stop the branch. Proof: at the receiving bag, the sole incoming term that might depend on the edit is the message from its predecessor. Equality of normalized tables leaves all local normalized recurrence inputs unchanged, so the next outgoing shapes are unchanged. By induction all descendants of the stopped edge have unchanged normalized shapes and calibrated B_i. For visited edges install the new table, then use the same argument outward. The global scalar H' restores the absolute value of every conditional observation, including in stopped branches. In particular alpha_p(b)=H'+min_{x_p=b} B_i'(x)-min B_i' and min nonempty Hall slack is min_p alpha_p(1). This is valid even for ordinary-infeasible Hall inputs. Repeating the algorithm handles arbitrary finite sequences of allowed unary updates; each repair begins with exactly calibrated shapes and one exact global scalar. More generally the same proof works for a finite perturbation of a single existing local bag factor, preserving finite support and at least one global finite configuration; changed hard supports are not part of this theorem.

If the perturbation is delta*x_p, every true conditional minimum with nonempty feasible fiber changes by a value in [min(0,delta),max(0,delta)] (minimum of functions shifted within that interval). H obeys the same bound. For unchanged shapes the old and new true message differ by one scalar, not necessarily zero; omitting H would be incorrect for general energies and ordinary-infeasible Hall states. Maintain per-bag sum of finite incoming terms and count of infinities; excluding a neighbor uses subtraction/count decrement. With D=2^(w+1), t bags, and W attempted directed edges, repair scans O((W+1)D poly(w)) arithmetic operations, plus actual table accesses at destination and comparison, after original decomposition and calibration. This counts attempted edges, not only changed edges. At high-degree edited bags all outgoing edges are examined. A requested home-port marginal costs O(D); explicitly emitting all port margins still costs O(|P|D). Storage O(tD) plus decomposition, factors, original supports. Integer bit costs separate. This is a shape-cache algorithm, not a claim of uniformly sublinear update.

## 3. Sharp linear worst case and scalar counterexample

For a path on k ports, capacities all 1, one label supported on each adjacent pair, h(U)=number of nonempty connected components of the induced selected path (and h(empty)=0). Thus all alpha_q(1)=1 before a capacity decrement of one at the endpoint p. Afterwards h'(U)=h(U)-1_{p in U}>=0, and each q belongs to the interval joining p to q whose slack is zero, so every alpha_q'(1)=0, although H=H'=0. A width-one primal decomposition using bags (i,i+1) and local factors x_i-x_i*x_(i+1), final unary x_k, makes the change explicit: left-to-right messages conditioned on x_(i+1) are (0,0) before the edit, (0,-1) afterward for every cut of the path (choose the empty assignment or a prefix including p; a component touching the external selected bit contributes zero). Their normalized shape changes from (0,0) to (1,0). Every edge must propagate in this scheme, hence Omega(k) worst-case message visits even with fixed width. This primal factorization is another exact representation for binary supports, not a native X6 statement.

Scalar issue in Hall itself: two disconnected ports with capacities (1,1), two singleton labels at p, none at q. Before adding one to c_p, H=-1; after, H=0. An empty adhesion has only one normalized trace, always 0, so propagation can stop but alpha_q(0) changes from -1 to 0 and alpha_q(1) from 0 to 1. Keeping the shared scalar is essential. These are analytic examples, not part of the finite replay counters.

## 4. Scope and exact replay

Code below uses GDF's exact frozen generator, accepted residual states and selected-label samples (0,F,F&0x5555,F&0xaaaa, deduplicated). For each sampled selected state initialize the normalized incidence tree with deterministic greedy min-fill and perform four sequential capacity changes at adjacent cyclically chosen port indices: -1,+2,+1,-2, returning to initial capacities; every capacity is nonnegative. All port min-marginals (both bits), global minimum and nonempty minimum are checked before and after each edit against exhaustive port-cut evaluation with cumulative unary changes. Initial model selection RNG and accepted residual sampling are unchanged. All arithmetic is exact small integer JS; Infinity is used only as hard sentinel. Baselines count sender-state scans for one unpruned outward sweep rooted at the edit and for two full directed sweeps on the same decomposition. They are operation counts, not measured runtime, memory, or separate baseline executions. The implementation uses recipient-expanded messages and finite-sum/infinity-count caches. No label-support/topology change, compressed GDE-skeleton benchmark or physical computation claimed. No proof of new shared-tool novelty or admission.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={seed:20261128,models:350,originalSubsets:0,rejected:0,states:0,selectedQueries:0,initialMarginalChecks:0,updates:0,positiveUpdates:0,negativeUpdates:0,updatedMarginalChecks:0,globalMinimumChecks:0,nonemptyMinimumChecks:0,referencePortCuts:0,fullOutwardScans:0,fullTwoPassScans:0,waveScans:0,attemptedMessages:0,changedMessages:0,unchangedMessages:0,noChangedMessageUpdates:0,fullPropagationUpdates:0,deltaBoundChecks:0,mismatches:0};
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
  const parent=B.map((b,i)=>i===v-1?-1:b.length===1?v-1:Math.min(...b.slice(1).map(p=>pos[p]))),children=Array.from({length:v},()=>[]);
  parent.forEach((p,i)=>{if(p>=0)children[p].push(i)});
  const nei=children.map((ch,i)=>parent[i]<0?ch.slice():[...ch,parent[i]]);
  const local=B.map((b,i)=>Array.from({length:1<<b.length},(_,s)=>s&1?unary[order[i]]:0));
  for(const [a,b,z]of edges){const i=Math.min(pos[a],pos[b]),j=B[i].indexOf(a),k=B[i].indexOf(b);ck(j>=0&&k>=0,"factor bag");for(let s=0;s<local[i].length;s++)if((s>>j&1)&&!(s>>k&1))local[i][s]+=z}
  const masks=B.map(b=>b.reduce((a,p)=>a|(1<<p),0)),global=B.map(b=>Array.from({length:1<<b.length},(_,s)=>b.reduce((a,p,j)=>a|((s>>j&1)<<p),0)));
  for(let i=0;i<v-1;i++)ck(B[i].slice(1).every(p=>B[parent[i]].includes(p)),"adhesion");
  const sum=local.map(a=>a.map(x=>x===Infinity?0:x)),inf=local.map(a=>a.map(x=>Number(x===Infinity))),incoming=Array.from({length:v},()=>new Map());
  function add(i,a,sign){for(let s=0;s<a.length;s++){if(a[s]===Infinity)inf[i][s]+=sign;else sum[i][s]+=sign*a[s]}}
  function minimum(i){let h=Infinity;for(let s=0;s<sum[i].length;s++)if(!inf[i][s])h=Math.min(h,sum[i][s]);return h}
  function message(i,j){const old=incoming[i].get(j),sep=masks[i]&masks[j],tab=new Map();let offset=Infinity;for(let s=0;s<sum[i].length;s++){const z=old?old[s]:0,f=inf[i][s]-Number(z===Infinity);if(f)continue;const h=sum[i][s]-(z===Infinity?0:z),a=global[i][s]&sep;tab.set(a,Math.min(tab.get(a)??Infinity,h));offset=Math.min(offset,h)}ck(Number.isFinite(offset),"nonempty message support");return {a:global[j].map(x=>(tab.get(x&sep)??Infinity)-offset),offset}}
  function install(i,j,a){const old=incoming[j].get(i);if(old)add(j,old,-1);incoming[j].set(i,a);add(j,a,1)}
  let offsets=0;
  for(let i=0;i<v-1;i++){const j=parent[i],{a,offset}=message(i,j);offsets+=offset;install(i,j,a)}
  let H=minimum(v-1)+offsets;
  for(let i=v-1;i>=0;i--)for(const j of children[i])install(i,j,message(i,j).a);
  function margins(){const out=Array(n);for(let p=0;p<n;p++){const i=pos[p],b=minimum(i),a=[Infinity,Infinity];for(let s=0;s<sum[i].length;s++)if(!inf[i][s])a[s&1]=Math.min(a[s&1],sum[i][s]-b+H);out[p]=a}return out}
  const fullTwo=nei.reduce((z,ns,i)=>z+ns.length*sum[i].length,0);
  function update(p,delta){
   const i=pos[p],oldMin=minimum(i);for(let s=1;s<local[i].length;s+=2)if(local[i][s]!==Infinity){local[i][s]+=delta;sum[i][s]+=delta}
   const diff=minimum(i)-oldMin;H+=diff;ck(diff>=Math.min(0,delta)&&diff<=Math.max(0,delta),"global delta bound");stats.deltaBoundChecks++;
   let full=0;function baseline(a,from){for(const j of nei[a])if(j!==from){full+=sum[a].length;baseline(j,a)}}baseline(i,-1);
   stats.fullOutwardScans+=full;stats.fullTwoPassScans+=fullTwo;
   let changed=0,attempts=0;
   function wave(a,from){for(const j of nei[a])if(j!==from){stats.waveScans+=sum[a].length;stats.attemptedMessages++;attempts++;const x=message(a,j).a,old=incoming[j].get(a);if(x.every((z,s)=>z===old[s])){stats.unchangedMessages++;continue}stats.changedMessages++;changed++;install(a,j,x);wave(j,a)}}
   wave(i,-1);if(!changed)stats.noChangedMessageUpdates++;if(attempts===v-1)stats.fullPropagationUpdates++;
   return H;
  }
  return {margins,update,getH:()=>H};
 }
 function check(n,c,ss,ref){
  stats.selectedQueries++;
  const s=solver(n,c,ss),d=Array(n).fill(0);
  function verify(initial){
   const mm=Array.from({length:n},()=>[Infinity,Infinity]);let min=Infinity,minNon=Infinity;
   for(let u=0;u<(1<<n);u++){const h=ref(u)+bits(u).reduce((a,p)=>a+d[p],0);min=Math.min(min,h);if(u)minNon=Math.min(minNon,h);for(let p=0;p<n;p++){const b=u>>p&1;mm[p][b]=Math.min(mm[p][b],h)}stats.referencePortCuts++}
   const a=s.margins();for(let p=0;p<n;p++)for(let b=0;b<2;b++){ck(a[p][b]===mm[p][b],"dynamic marginal");stats[initial?"initialMarginalChecks":"updatedMarginalChecks"]++}
   ck(s.getH()===min,"global minimum");stats.globalMinimumChecks++;
   ck(Math.min(...a.map(x=>x[1]))===minNon,"nonempty minimum");stats.nonemptyMinimumChecks++;
  }
  verify(true);const p=(stats.selectedQueries-1)%n,q=(p+1)%n;
  for(const [i,delta] of [[p,-1],[q,2],[p,1],[q,-2]]){ck(c[i]+d[i]+delta>=0,"nonnegative capacity");d[i]+=delta;s.update(i,delta);stats.updates++;stats[delta>0?"positiveUpdates":"negativeUpdates"]++;verify(false)}
 }
 for(const {n,m,c,N,M,A} of models){
  const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
  for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
  for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
  function state(R,F){stats.states++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;check(n,c,bits(z).map(j=>A[j].e),u=>cap[u]-pc(z&L[u]))}}
  state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2]){stats.rejected++;continue}state(R,F)}
 }
 return stats;
}
console.log(JSON.stringify(replay(),null,2));
```

Actual execution output:
```json
{
  "seed": 20261128,
  "models": 350,
  "originalSubsets": 376960,
  "rejected": 230,
  "states": 2920,
  "selectedQueries": 11016,
  "initialMarginalChecks": 100024,
  "updates": 44064,
  "positiveUpdates": 22032,
  "negativeUpdates": 22032,
  "updatedMarginalChecks": 400096,
  "globalMinimumChecks": 55080,
  "nonemptyMinimumChecks": 55080,
  "referencePortCuts": 2319180,
  "fullOutwardScans": 1625488,
  "fullTwoPassScans": 3125928,
  "waveScans": 1272664,
  "attemptedMessages": 166493,
  "changedMessages": 117908,
  "unchangedMessages": 48585,
  "noChangedMessageUpdates": 19624,
  "fullPropagationUpdates": 19941,
  "deltaBoundChecks": 44064,
  "mismatches": 0
}
```

## 5. Control and next step

Current normative snapshots: account main 5940958036074921db02b1188caecb27a17d7240 (both entries fetched by this immutable ref, P000 V4 projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview read), EM main c039f7b74a94a5958e9f7225b42adc1110d30900 (current continuation section, portable protocol, P000 V5, Heartbeat companion, joint relation preservation, residual contract and research method read). Topic original receipt r4-20261129-1133-ec49as-topic-read SUCCEEDED at c039f7b74a94a5958e9f7225b42adc1110d30900; only NO_CANONICAL_PUBLICATION_DIRECTORY, not an owner projection; native operational view skipped. Real gateway transport authenticated, lane private Researcher-ID remains unconfirmed, no shared CLAIM or formal Result; independent portable continuation, Activity association and canonical integration pending.

Next: implement exact dynamic updates over GDE compressed skeleton, with original labels and rebuild rules for internal edits. For workloads querying only a few ports, derive path-transfer or balanced-tree contraction index to avoid worst-case linear outward propagation; distinguish fixed-topology unary perturbation and label/support topology changes. Measure complete time and peak physical RSS in a separate benchmark. No claim of recovery of the missing physical archive.
