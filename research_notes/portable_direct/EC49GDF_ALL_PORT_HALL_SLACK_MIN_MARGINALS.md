# EC49GDF — All-port Hall slack margins by two-pass tree messages

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SAMPLED_QUERY_REPLAY / NOT_REVIEWED. Auxiliary discrete Hall relation model, not native physical computation. Predecessor immutable read: 9795843024f8bfc2af7c2ff9c35ba93566e0d549:research_notes/portable_direct/EC49GDE_FULL_TREEWIDTH_CUT_SKELETON.md (blob 4b5c82237f8fb6533591eb45183968da40a64418). Frozen synthetic generator and sampling: 931f8b4b9febc39939c6891b8cb939031fdaece0:research_artifacts/portable_direct/EC49GDB/residual_boundary_replay.js (blob 5ac168efee077a6b437aab686840069d4f217834). No recovery or substitution of BRC16943 archive; inherited 25<=M14<=27 and next physical structure 2046 not independently revalidated. This is a relational auxiliary observer; no X6/native attribution asserted.

## 1. Arbitrary-root Hall slack factor (no feasible starting allocation needed)

Finite port set P, nonnegative integer capacities c_p, finite multiset of distinct selected labels j with nonempty supports E_j subset P. h(U)=c(U)-#{j:E_j subset U}, including h(empty)=0. Choose ANY root r_j in E_j (no capacity feasibility assumption). l_p=#{j:r_j=p}. Introduce auxiliary node a_j for each nonsingleton support; arc r_j -> a_j of capacity 1 and arcs a_j -> q for q in E_j minus {r_j} of hard capacity (infinity, i.e. a forbidden crossing). Singleton labels need only the unary load. For fixed port trace U, minimization over all auxiliary bits yields
h(U)=sum_{p in U}(c_p-l_p)+min_{Y intersect P=U} cut(Y).
Proof: root outside U, choose a_j outside, cost 0; root inside and all other support inside, choose a_j inside, cost 0; root inside and at least one other support outside, choose a_j outside, cost 1, the alternative is forbidden. Sum independently over labels. Thus each label with root inside pays back one unit exactly when its support is not contained. This is an exact signed unary plus nonnegative cut representation; it holds even for overloaded arbitrary roots, without pretending that root placement is a feasible GDB allocation. A finite integer hard capacity H>sum_p |c_p-l_p|+m suffices for every constrained port-trace minimization (a finite feasible cut of cost <=m+sum positive unary always exists, and any hard crossing costs at least H-sum negative magnitudes; the stated H guarantees separation). Retain labels and supports for selection changes and lifting. No native physical relation or arbitrary hidden-vertex observer is claimed.

## 2. All-port min-marginal theorem

Let the underlying undirected incidence graph just constructed have a supplied tree decomposition of width w, with t bags, assigned factors once each to containing bags. Let L_i(x) be the sum of local unary and directed-arc cut factors for an assignment x of the bag. With incompatible overlap bits disallowed, define messages for every oriented tree edge i->j:
m_{i->j}(z)=min_{x: x restricted to I_ij=z} [L_i(x)+sum_{k neighbor i, k != j}m_{k->i}(x restricted to I_ki)].
Induction on the component of i after deleting ij proves the formula: each private variable occurs only in that component, shared variables occur in the adhesion by running intersection; all factors are counted once. First compute child-to-parent messages, then parent-to-child messages. At any bag i the calibrated score B_i(x)=L_i(x)+sum_{k neighbor i}m_{k->i}(x restricted to I_ki) is exactly the minimum global objective conditional on that bag assignment. Hence for each port p choose a home bag i(p) and read
alpha_p(b)=min_{x:x_p=b} B_i(x), b=0,1
= min_{U subset P:1_{p in U}=b} h(U).
The result simultaneously recovers all 2|P| min-marginals in two tree sweeps. It gives the exact minimum nonempty Hall slack min_p alpha_p(1), ordinary feasibility iff min_p alpha_p(1)>=0, and strict feasibility iff min_p alpha_p(1)>=1. Empty port set has ordinary and strict feasibility vacuously; handle separately. On a nonempty port set, global min including empty is min(0,min_p alpha_p(1)). A witnessing cut is recovered by choosing an attaining home-bag state and tracing minimizing messages outwards; hard factors ensure the recovered auxiliary assignment projects to a genuine Hall witness. For a specific port capacity adjustment delta (possibly negative as an algebraic query; physical capacity must stay nonnegative):
min_U [h(U)+delta*1_{p in U}]=min(alpha_p(0),alpha_p(1)+delta).
If original state is strict, its exact independent integer capacity-decrement tolerance is alpha_p(1)-1 (capped at c_p), and ordinary tolerance is alpha_p(1) (capped at c_p). These follow because cuts omitting p are unchanged; cuts containing p all decrease by the same amount. If original is not strict, a single coordinate formula for strictness must also check nonempty cuts omitting p, not alpha_p(0) which includes empty.

Complexity: with supplied decomposition and factor placements, each local table costs O(2^(w+1) times its number of factors). Each directed message scans sender assignments and aggregates by adhesion; indexing incoming values and reading targets costs O(2^(w+1) poly(w)) per edge. For all outgoing messages at a high-degree bag, precompute for each assignment the sum of finite incoming values and count of infinities (including local factor); exclude one incoming by subtraction or decrement of infinity count. This avoids quadratic degree cost and undefined infinity-infinity. Total O((t+m_inc+|P|)2^(w+1) poly(w)) arithmetic operations and O(t 2^(w+1)) table entries plus decomposition/factors/witness storage (home-port extraction <=w+1 per bag). m_inc is the number of incidence arcs, not original label count. Bit lengths and tree-decomposition construction separate. The replay uses deterministic greedy min-fill; measured width is an upper bound, not exact treewidth; preprocessing is not included in message counts.

## 3. GDE skeleton variant and scope

For a GDE compressed network with boundary S, retained trace factors f_C, and a boundary-only additive unary u(T), assign unary terms to marked home bags. Pair factors are path-piece tables on adhesion unions, plus compatibility constraints. The identical two-pass conditional-minimization argument gives all boundary min-marginals of F(T)+u(T) without enumerating 2^k traces. With direct bag-state pair comparisons, O(k 4^(w+1) poly(w)) arithmetic operations after GDE table construction; the calibrated bag tables and edge messages are O(k 2^(w+1)) additional entries; GDE original factor tables still O(k4^w). For GDB/GDC u=b-l, this gives exact maximum boundary deficit as minus the overall minimum and every individual nonempty boundary slack. Global strict Hall needs separately certified local empty-boundary strict conditions (GCZ). For full incidence graph above no such separate condition is needed. This skeleton variant is proved here, not executed by the replay below. Arbitrary further boundary unary changes can be handled by recalibration; internal label changes require retained source. No claim about simultaneous multi-coordinate reserve from just the single-port margins.

## 4. Exact counterexample to joint reserve from individual margins

Two ports a,b, capacities (2,2). Instance A has no labels. Instance B has two labels, both support {a,b}. In A h(singletons)=2,h(both)=4; in B h(singletons)=2,h(both)=2. Both strict; both have alpha_p(0)=0 and alpha_p(1)=2 for both ports, thus identical all independent decrement tolerances. Decrease both capacities by one: A remains strict, B has zero slack on {a,b} and fails strict. Thus the min-marginal output is an observer-specific quotient only; retain the cut factor tree for future joint updates. This is a direct joint-residual preservation example.

## 5. Reproducible frozen-generator sampled-query replay

Actual GDB seed 20261128, 350 models, original subset legality and residual state acceptance/sampling sequence reproduced from the pinned code. Within every accepted residual state (R,F), select distinct x in {0,F,F&0x5555,F&0xaaaa}; test selected labels R union x. No claim of full 507400 remaining-subset coverage, no supplemental GDB models rerun, no physical archive. Construct arbitrary-root incidence factors, greedy min-fill decomposition, and exact integer two-pass messages. Exhaustively enumerate every port cut for each sampled query, compare both min-marginals, overall/nonempty minimum, and all individual integral decrement queries from 0 through c_p. Infinity used only as hard infeasibility sentinel; finite calculations exact small JS integers. Message-state visits count sender scan entries only, not decomposition, incoming projection, bookkeeping, total time or memory. oneWayRerunStateVisits is a derived count of sender scan entries for n independent upward recalibrations on the same decomposition (root not changed); it is not an executed baseline, and does not by itself include obtaining the target conditional at the root. In fact a separate per-port constrained run could need two runs, or rerooting; no measured speedup asserted. Width histogram is over sampled selected states and this greedy decomposition; not a native structure distribution. Code and output embedded below.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={seed:20261128,models:350,originalSubsets:0,rejected:0,states:0,selectedQueries:0,portCutChecks:0,marginalChecks:0,reserveChecks:0,strictChecks:0,ordinaryChecks:0,strictFeasible:0,ordinaryInfeasible:0,negativeMinima:0,bagStates:0,messageStateVisits:0,oneWayRerunStateVisits:0,widthHistogram:{},maxBagWidth:0,pairCounterexampleChecks:0,mismatches:0};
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
  const local=B.map((b,i)=>Array.from({length:1<<b.length},(_,s)=>s&1?unary[order[i]]:0));
  for(const [a,b,z]of edges){const i=Math.min(pos[a],pos[b]),j=B[i].indexOf(a),k=B[i].indexOf(b);ck(j>=0&&k>=0,"factor bag");for(let s=0;s<local[i].length;s++)if((s>>j&1)&&!(s>>k&1))local[i][s]+=z}
  const masks=B.map(b=>b.map(p=>1<<p).reduce((a,b)=>a|b,0)),global=B.map(b=>Array.from({length:1<<b.length},(_,s)=>b.reduce((a,p,j)=>a|((s>>j&1)<<p),0)));
  for(let i=0;i<v-1;i++)ck(B[i].slice(1).every(p=>B[parent[i]].includes(p)),"adhesion");
  let count=0,base=local.reduce((a,b)=>a+b.length,0),width=Math.max(...B.map(b=>b.length-1));
  const up=Array(v),down=Array(v);
  function msg(i,j,vals){const sep=masks[i]&masks[j],tab=new Map();for(let s=0;s<vals.length;s++){const a=global[i][s]&sep;tab.set(a,Math.min(tab.get(a)??Infinity,vals[s]));count++}return global[j].map(a=>tab.get(a&sep)??Infinity)}
  for(let i=0;i<v-1;i++){const vals=local[i].map((x,s)=>children[i].reduce((a,j)=>a+up[j][s],x));up[i]=msg(i,parent[i],vals)}
  down[v-1]=local[v-1].map(()=>0);
  const result=Array(n);
  for(let i=v-1;i>=0;i--){
   const sums=local[i].map((x,s)=>{let sum=0,inf=0;for(const z of [x,down[i][s],...children[i].map(j=>up[j][s])]){if(z===Infinity)inf++;else sum+=z}return [sum,inf]});
   if(order[i]<n){const m=[Infinity,Infinity];for(let s=0;s<sums.length;s++){const [x,f]=sums[s];if(!f)m[s&1]=Math.min(m[s&1],x)}result[order[i]]=m}
   for(const j of children[i]){const vals=sums.map(([x,f],s)=>{const z=up[j][s];return f-Number(z===Infinity)?Infinity:x-(z===Infinity?0:z)});down[j]=msg(i,j,vals)}
  }
  return {result,width,base,count,oneWay:n*local.slice(0,-1).reduce((a,b)=>a+b.length,0)};
 }
 function check(n,c,ss,ref){
  const {result,width,base,count,oneWay}=solver(n,c,ss);stats.selectedQueries++;stats.bagStates+=base;stats.messageStateVisits+=count;stats.oneWayRerunStateVisits+=oneWay;stats.maxBagWidth=Math.max(stats.maxBagWidth,width);stats.widthHistogram[width]=(stats.widthHistogram[width]||0)+1;
  const mm=Array.from({length:n},()=>[Infinity,Infinity]);let min=Infinity,minNon=Infinity;
  for(let u=0;u<(1<<n);u++){const h=ref?ref(u):bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(e&u)===e).length;min=Math.min(min,h);if(u)minNon=Math.min(minNon,h);for(let p=0;p<n;p++){const b=u>>p&1;mm[p][b]=Math.min(mm[p][b],h)}stats.portCutChecks++}
  for(let p=0;p<n;p++){for(let b=0;b<2;b++){ck(result[p][b]===mm[p][b],"min marginal");stats.marginalChecks++}for(let d=0;d<=c[p];d++){const m=Math.min(result[p][0],result[p][1]-d);let actual=Infinity;for(let u=0;u<(1<<n);u++){const h=ref?ref(u):bits(u).reduce((s,q)=>s+c[q],0)-ss.filter(e=>(e&u)===e).length;actual=Math.min(actual,h-d*(u>>p&1))}ck(m===actual,"unary reserve");stats.reserveChecks++}}
  ck(Math.min(...result.map(a=>a[1]))===minNon,"strict minimum");stats.strictChecks++;if(minNon>=1)stats.strictFeasible++;ck(Math.min(...result[0])===min,"ordinary minimum");stats.ordinaryChecks++;if(min<0)stats.ordinaryInfeasible++;if(minNon<0)stats.negativeMinima++;
  return result;
 }
 for(const {n,m,c,N,M,A} of models){
  const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
  for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
  for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
  function state(R,F){stats.states++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;check(n,c,bits(z).map(j=>A[j].e),u=>cap[u]-pc(z&L[u]))}}
  state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2]){stats.rejected++;continue}state(R,F)}
 }
 const a=solver(2,[2,2],[]).result,b=solver(2,[2,2],[3,3]).result;ck(JSON.stringify(a)===JSON.stringify(b),"equal single marginals");stats.pairCounterexampleChecks++;
 ck(solver(2,[1,1],[]).result.every(x=>x[1]>=1)&&solver(2,[1,1],[3,3]).result.some(x=>x[1]===0),"different joint strict reserve");stats.pairCounterexampleChecks++;
 return stats;
}
console.log(JSON.stringify(replay(),null,2));
```

Actual output:
```json
{
  "seed": 20261128,
  "models": 350,
  "originalSubsets": 376960,
  "rejected": 230,
  "states": 2920,
  "selectedQueries": 11016,
  "portCutChecks": 463836,
  "marginalChecks": 100024,
  "reserveChecks": 206190,
  "strictChecks": 11016,
  "ordinaryChecks": 11016,
  "strictFeasible": 9924,
  "ordinaryInfeasible": 261,
  "negativeMinima": 261,
  "bagStates": 439320,
  "messageStateVisits": 781482,
  "oneWayRerunStateVisits": 2240088,
  "widthHistogram": {
    "0": 1803,
    "1": 3638,
    "2": 3574,
    "3": 1458,
    "4": 414,
    "5": 122,
    "6": 7
  },
  "maxBagWidth": 6,
  "pairCounterexampleChecks": 2,
  "mismatches": 0
}
```

## 6. Continuation and control

Next: implement GDE skeleton-calibrated messages on GDB boundary residual profiles; compare with full-incidence min-marginal path and direct maxflow using end-to-end time and physical peak memory; investigate dynamic capacity changes without full recalibration. Source topic receipt r4-20261129-1028-ec49as-topic-read SUCCEEDED, pinned Source 8daed16d47558b91f833a2d09f15b812e86ca462, NO_CANONICAL_PUBLICATION_DIRECTORY, native owner view not evaluated. Gateway authenticated transport available; own private lane Researcher-ID not established, no other identity used, no shared CLAIM or formal Result. Activity association pending. Global main entry blobs matched immutable e1976583457be963de85f854946347b00081f39e. Read P000 global V4 projection with canonical blob match, Source V5, ACTIVE worldview, joint preservation, residual, current method and portable protocols. Canonical integration pending.
