# EC49 — Ordered interval conflict coordinates on terminal-bearing directed threads

2026-12-01. AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed portable external combinatorial cut research; no native BRC attribution, no Task/CLAIM/Result or review write. Author ChatGPT, native Researcher-ID unconfirmed, actual worker 6aca1a0cb1208191aec55f332c71ea1c and platform run 8f4ef8ef-46c4-8331-9a65-01be7f9502d9; predecessor authors retained.

## 1. Sources and scope
Immutable predecessor e3467556413d64bb10bf4209ee96275e3d4cc7c7:research_notes/portable_direct/EC49_CONFLICT_COVER_SERIAL_QUOTIENT.md (blob 46173e3a4f95eea5682ae2d2fea3b8d5a536a210); reuse shared-footprint packet lemma and finite-domain reduction from 78f572769b8d05fcc798340c1a564fb91e00557d:research_notes/portable_direct/EC49_SHARED_EXPOSURE_PACKET_REPRESENTATIVES.md. Prior two-sided small witness 49b9a8ad0eab5b4633d37ca590734fdb729137fc:research_notes/portable_direct/EC49_TWO_SIDED_FAULT_REACHABILITY_PROFILES.md. No claim of repository-wide or literature novelty.
Frozen predecessor inputs unchanged (seed 20261128, 350 models, 1002 positions/trajectories; native BRC 25<=M14<=27; next physical 2046; no native rerun). This is a distinct external auxiliary graph model, not an alternative native arithmetic path. Current GK main b15f7f65e2f0869db02a10b4c35b99756249a5bc entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613; ACTIVE worldview and P000 projection blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. EM normative main 32ec971920f1993cbfe711d3c0467da5b199f597 continuation blob 05ff28ede6d47054e3fcf07eb0b35ca3d60a6a16, portable blob 15c4b2a909baa5042adf95818751a99a4dca84bc, P000 V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, joint-observer/Heartbeat, residual rule and research method read.
Equal share: global full OPEN scientific roster evaluated by current Source JS planner; zero-score group MP-R4-BRC-M14-RESIDUAL-FIDELITY selected from four verified candidate frontiers by retained seed fd52312336a06327c7552247fca87d9d. Reserve CAS/readback a701253c563221782e3b3bfbc58f6b06742fdcf0 blob f1fa9cdca10e10bb572c314bf29cb46095894a1f; start CAS/readback 59d7bb7ffe1ec727418b8ff7ea98ff0d4b5953b2 blob 6e2de6a52242bc2161f3458867be7af1d0371881; started 12:29:59.387Z, nominal 600 seconds. No prior own ledger run. Historical prior read requests r4-20261201-1130-leased-check-v1 and r4-20261201-1130-rs-ec49as-exact-v1 both reread SUCCEEDED. Native identity-only status succeeded, no research authority granted. New original read r4-8f4ef8ef-46c4-8331-9a65-01be7f9502d9-leased remained QUEUED / READY_FOR_NATIVE on last observation 12:35:20Z; intermittent BACKEND_IDENTITY_CHECK_UNAVAILABLE operation_sent=false on receipt retrieval, recovered receipt read still QUEUED. Do not infer fresh zero owners, do not reissue query, no shared task mutation, independent portable research only. Activity association pending.

## 2. Thread/interval coordinates

Let D be a finite loop-free directed unit multigraph, with legal disjoint source and sink terminal sets A,B, allowed endpoints in P,Q. Loops at original vertices can be removed since no simple path uses them. For integer capacities truncate each at k=r+1 and replace by unit parallel arcs; this is polynomial in input size times k and preserves all truncated cuts. The statements below concern this explicit expanded graph.

Declare a vertex core unless its indegree and outdegree are both 1; in every pure directed cycle component choose one core anchor. Every arc belongs to exactly one maximal directed thread c between core vertices; interiors are disjoint and their vertices have exactly one entering and leaving arc. Pure cycle threads are allowed to have identical core endpoints. Construct by following outgoing arcs from core until reaching core. Thread length L_c can be arbitrarily large; terminal vertices inside threads are NOT promoted to core. Number the edges 0,...,L_c-1, and give an interior vertex its position i (between edges i-1 and i). Intervals [i,j) mean precisely the consecutive edge positions i<=t<j, not vertex intersection.

Mark a thread when at least one of its arcs lies on walks for two different eligible ordered endpoint pairs. One may instead mark any conservative superset. To construct the stated marking, for arc (u,v) test all eligible distinct endpoint pairs (a,b) with a reaching u and v reaching b; concatenation yields a walk containing the arc. Reachability and all such tests are polynomial. This is conservative for simple paths. If two paths of different pairs collide on an arc, its thread is marked. A full traversal of a marked thread costs one; all other full traversals and partial intervals cost zero. For a packing of d simple pairwise arc-disjoint paths define cost as number of marked full thread traversals (a given thread cannot be fully used twice). Let nu_d(A,B) be the minimum such cost, infinity if infeasible.

Every simple path is either an entirely internal forward interval between two interior vertices of one thread, or a fixed suffix from an interior source (if any), a simple path in the core multigraph using full threads, and a fixed prefix to an interior sink (if any). The full middle path cannot traverse either endpoint's partial thread: that would repeat an endpoint or its interior vertices. If the two partial fragments lie on the same thread, they must be edge-disjoint (distinct endpoints imply nonoverlapping vertex interiors as well); for a valid via-core route their intervals are disjoint. If core endpoints of the middle coincide the middle is empty. Conversely each such choice is a simple original path, since distinct full threads have disjoint interiors and the simple core path meets core endpoints only once. This includes anchored cycles and paths crossing the anchor; direct same-thread forward interval is treated separately. If either endpoint is interior then a same-pair packing has at most one path, by its unique entering/leaving arc. Core-core packets of j paths are ordinary unit integral flows; extract j simple paths and discard cycles. All routes therefore consist of a fixed choice of at most two partial intervals, plus an internally feasible middle packet.

Retain the full IDs of marked traversed threads, represented by [0,L_c), and the at most two partial intervals per packet (including unmarked partials). Omit unmarked full IDs from the coordinate only, not from the original oracle. Two packets of different ordered endpoint pairs collide iff they have retained intervals on a common thread with max(left endpoints)<min(right endpoints). Proof: a raw collision lies in a marked thread. Every edge of a path on that marked thread is either covered by its retained full interval or by its retained endpoint fragment. The converse follows from edge coordinates. Internal same-pair conflicts are checked by flow, not by this cross-pair abstraction. Thus long chains with observed interior terminals are not contracted as if terminals were absent; partial occupancy retains ordered coordinates. Mere equality of chain ID would be too coarse.

## 3. Deterministic representatives and exact clipped costs

Fix k>=1, beta>=0. For each eligible (a,b), j<=k, build packet representatives. When a or b is interior reject j>1. The direct interval case is a singleton cost-zero packet, when available. For the via-core case fix the partial intervals (at most two), reject overlapping partials, permanently ban their threads from the middle. Minimize marked full-thread count by a 0/1 cost unit-capacity min-cost integral j-flow on the core, deleting additionally forbidden thread IDs. If middle endpoints coincide, permit the empty middle for j=1. Use a shortest augmenting path min-cost flow algorithm (or another exact integral min-cost flow); remove cycles. Store its retained coordinate if cost<=beta. At each node branch only by forbidding one of the chosen marked full IDs. Stop at depth beta+2k. With max(1,beta) as branching bound, total nodes at most H=sum_{i=0}^{beta+2k} max(1,beta)^i. Direct variant adds at most one. Cost-zero nodes need no branching.

Representative property for fixed partial variant: given any forbidden set Z of marked thread IDs with |Z|<=beta+2k, if a comparison middle packet of cost <=beta avoids Z, some recorded packet of no higher cost avoids Z. Follow a branch on an actually chosen marked full ID in Z whenever the minimum packet hits Z. The comparison stays feasible. Each branch newly removes an element of Z, so in at most |Z| steps find a packet avoiding Z. This is not a claim about preserving arbitrary raw single-edge deletion queries.

Now take a joint packing of d<=k paths with cost<=beta. Group by ordered endpoint pair. Replace a group while keeping its fixed partial variant. Define Z as all marked threads touched by other groups, including their full IDs and their endpoint fragments. There are at most beta full IDs plus 2k partial intervals, so |Z|<=beta+2k. The old middle avoids Z because full traversal conflicts with every nonempty fragment of its thread. The representative property supplies an avoiding middle at no greater cost. Fixed partials remain mutually compatible with the other groups; the retained interval conflict lemma rules out any new conflict including unmarked full traversals. Induct through groups. Conversely, each combination of one locally feasible packet per used pair with pairwise compatible coordinates is a joint packing, with exact additive cost since full marked threads cannot be duplicated. Consequently, for EVERY A,B and d<=k,

    min(beta+1, nu_d(A,B)) = the minimum clipped additive cost over compatible representatives.

No bound on raw length or on number of internal terminals is imposed. The coordinate has at most beta+2 partial/full records per packet; each record has a thread identity and two positions of O(log |E|) bits, plus multiplicity/cost and optional actual witness. Representative construction uses O(|P||Q| k H poly(|D|)) time and comparable bounded-list storage, before the parameter-only combination stage. Storing full witness paths is optional for replay, polynomial overhead. The production FPT cost follows the oracle and branching proof; the finite checker below is not a performance claim.

## 4. Deterministic complexity boundary and chain formula

If each legal A,B has a packing of min(k,lambda_D(A,B)) paths of marked full-thread cost <=beta, the coordinate recovers the true truncated cut. This is a coverage promise, not certified for general cyclic graphs. A sufficient condition is a bound ell on the number of marked full-thread traversals along every simple eligible path, with beta=k ell. For a DAG, a polynomially recognizable sufficient bound is the longest weighted path in its core multigraph with weights 1 on marked threads and 0 elsewhere (over all core endpoints; can overestimate legal path maximum). Arbitrary subdivision lengths and interior terminal positions do not change that sufficient bound. This complements, and need not dominate, the earlier arc conflict-cover parameter.

For two integer graphs under the same coverage promise, reuse small witness <=k terminals per side and previous bounded-arity reduction. For each pair of selected positions and j<=k, use H+1 indexed packet entries (including direct, pad absent). Fixed arity lookup ties the terminal labels to packet IDs. Precompute binary compatibility by interval intersection; unary cost, multiplicity and presence. Reify Boolean OR over all parameter-bounded combinations and bounded-domain addition. For each d the resulting Boolean is true iff a compatible combination of d paths fits budget. Thus largest feasible d is exact on the promise, and comparing both graphs gives a deterministic FPT many-one reduction of failure to colorful Clique, parameter (r,beta). With ell parameter use beta=k ell. The prior integer unit-star/three-resource hardness family has actual path length <=3, hence marked full-thread cost <=3k. Therefore fidelity on the stated promise class is co-W[1]-complete in (r,beta), and also on the recognizable DAG subclass with weighted longest core path <=3 in parameter r (prior hardness construction has all paths length <=3, including core paths). No claim of general deterministic classification.

Strict separation from predecessor arc cover: the directed n-vertex chain with every vertex observable has all n-1 individual shared arcs required for an actual-arc conflict cover when n>=3 (for any adjacent pair's arc, choose their direct edge path and a distinct pair path extending to one adjacent vertex). Nonetheless the one-thread representation has marked full cost <=1 for every edge-disjoint packing, regardless of k and n. On a pure directed cycle with an anchor, the same budget bound holds. With arbitrary nonempty disjoint A,B on a chain, delete unselected vertices from the ordered list of terminal labels A/B. The cut value is exactly the number of consecutive A->B transitions. Lower bound: the corresponding gaps are disjoint directed intervals yielding paths. Upper bound: cut one edge in every such gap; any directed A-to-B path crosses an A->B gap. On a directed cycle use the cyclic list and wrap-around transition, with the same proof. Empty sides give zero. Thus interval coordinates retain the information that no small actual-arc cover can retain. They do not preserve all edge failures or multicommodity demands beyond the declared packet observer.

## 5. Exact finite experiment
V8, deterministic seed 20261201, k=3, beta=0,1,2,3. All 64 ordered four-vertex DAGs, ten explicit directed chains/cycles (n=3..7), 30 deterministic generated graphs, two mixed examples, unit arcs including parallel arcs. All vertices eligible; all nonempty disjoint queries for n<=5; singleton pairs and deterministic sample of at most 100 further assignments for larger n. Original independent simple-path enumeration plus raw-mask packing DP and exhaustive vertex-partition cut; separate core min-cost flow and representative construction; abstract interval conflicts checked against original masks at each DP transition. Test uses bounded integer masks (m<30) and small exact integer arithmetic. Independent repetitions had identical counters; rerun saved code matches both. No production-size Clique reduction executed. No independent review. Results:
```json
{
  "seed": 20261201,
  "K": 3,
  "B": 3,
  "networks": 106,
  "cyclic": 23,
  "parallel": 22,
  "queries": 8270,
  "originalPaths": 1010,
  "cutChecks": 8270,
  "clippedCostChecks": 132320,
  "representativeNodes": 20412,
  "representatives": 3342,
  "abstractCompatibilityChecks": 121705,
  "chainTransitionChecks": 944,
  "coverPromiseChecks": 29315,
  "assertionsFailed": 0
}
```
Unreviewed proof and executable checker below. It is intentionally finite, not a solver for large unrestricted graphs.

```javascript

function runChecks(){
 const K=3, B=3, counts={networks:0,cyclic:0,parallel:0,queries:0,originalPaths:0,cutChecks:0,clippedCostChecks:0,representativeNodes:0,representatives:0,abstractCompatibilityChecks:0,chainTransitionChecks:0,coverPromiseChecks:0,assertionsFailed:0};
 function assert(c,msg){if(!c)throw Error(msg)}
 let seed=20261201;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 const nets=[];for(let n=3;n<=7;n++){nets.push({n,E:Array.from({length:n-1},(_,i)=>[i,i+1]),type:"chain"});nets.push({n,E:Array.from({length:n},(_,i)=>[i,(i+1)%n]),type:"cycle"})}
 const arcs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)arcs.push([i,j]);
 for(let mask=0;mask<64;mask++)nets.push({n:4,E:arcs.filter((_,i)=>mask>>i&1),type:"dag"});
 for(let t=0;t<30;t++){let n=4+rnd(4),E=[];let m=4+rnd(7);for(let i=0;i<m;i++){let a=rnd(n),b=rnd(n-1);if(b>=a)b++;E.push([a,b])}
   if(t%2===0&&n<7&&E.length){let i=rnd(E.length),[a,b]=E[i];E[i]=[a,n];E.push([n,b]);n++}nets.push({n,E,type:"generated"})}
 nets.push({n:7,E:[[0,1],[1,2],[2,0],[0,3],[3,4],[4,5],[5,0],[0,6],[0,6]],type:"mixed"});
 nets.push({n:7,E:[[0,1],[1,2],[2,3],[0,4],[4,3],[3,5],[5,6]],type:"mixed"});
 for(const {n,E,type} of nets){
  counts.networks++;const m=E.length;assert(m<30,"mask domain");
  const out=Array.from({length:n},()=>[]),ind=Array(n).fill(0);
  E.forEach(([a,b],i)=>{out[a].push(i);ind[b]++});
  const reach=Array.from({length:n},(_,a)=>{let seen=1<<a,Q=[a];for(let i=0;i<Q.length;i++)for(const j of out[Q[i]]){let b=E[j][1];if(!(seen>>b&1)){seen|=1<<b;Q.push(b)}}return seen});
  if(E.some(([a,b])=>reach[b]>>a&1))counts.cyclic++;
  if(new Set(E.map(x=>x.join(","))).size<m)counts.parallel++;
  let core=Array.from({length:n},(_,v)=>ind[v]!==1||out[v].length!==1);
  for(let a=0;a<n;a++)if(!core[a]){let v=a,seen=new Set();while(!core[v]&&!seen.has(v)){seen.add(v);v=E[out[v][0]][1]}if(!core[v]&&seen.has(v))core[v]=true}
  const C=[], loc=Array(n).fill(null), edgeChain=Array(m).fill(-1);
  for(let a=0;a<n;a++)if(core[a])for(const first of out[a]){
   let seq=[first],v=E[first][1];while(!core[v]){seq.push(out[v][0]);v=E[out[v][0]][1];assert(seq.length<=m,"chain loop")}
   let id=C.length,mask=0,marked=false;seq.forEach((e,i)=>{assert(edgeChain[e]===-1,"partition");edgeChain[e]=id;mask|=1<<e;let [u,w]=E[e],pairs=0;for(let x=0;x<n;x++)if(reach[x]>>u&1)for(let y=0;y<n;y++)if(x!==y&&(reach[w]>>y&1))pairs++;if(pairs>=2)marked=true;if(i+1<seq.length){let p=E[e][1];assert(!core[p]&&loc[p]===null,"interior");loc[p]=[id,i+1]}});
   C.push({a,b:v,seq,mask,marked});
  }
  assert(edgeChain.every(i=>i>=0),"all arcs partition");
  const paths=Array.from({length:n*n},()=>[]);
  function dfs(a,v,seen,mask){for(const e of out[v]){const b=E[e][1];if(seen>>b&1)continue;let u=mask|1<<e;let cost=C.filter(c=>c.marked&&(u&c.mask)===c.mask).length;paths[a*n+b].push({mask:u,cost});counts.originalPaths++;dfs(a,b,seen|1<<b,u)}}
  for(let a=0;a<n;a++)dfs(a,a,1<<a,0);
  // Independent exact min-cost flow oracle on the chain multigraph.
  function flow(a,b,j,ban){
   if(a===b)return j===1?[]:null;
   const G=Array.from({length:n},()=>[]),original=[];
   function add(u,v,c,id){const p={to:v,rev:G[v].length,cap:1,c,id},q={to:u,rev:G[u].length,cap:0,c:-c,id:-1};G[u].push(p);G[v].push(q);original.push([u,p])}
   C.forEach((x,id)=>{if(x.a!==x.b&&!ban.has(id))add(x.a,x.b,x.marked?1:0,id)});
   for(let f=0;f<j;f++){
    let d=Array(n).fill(Infinity),pv=Array(n).fill(-1),pe=Array(n).fill(-1);d[a]=0;
    for(let z=0;z<n-1;z++){let change=false;for(let u=0;u<n;u++)if(Number.isFinite(d[u]))for(let i=0;i<G[u].length;i++){const e=G[u][i];if(e.cap&&d[u]+e.c<d[e.to]){d[e.to]=d[u]+e.c;pv[e.to]=u;pe[e.to]=i;change=true}}if(!change)break}
    if(!Number.isFinite(d[b]))return null;
    let v=b,steps=0;while(v!==a){let u=pv[v];assert(u>=0&&++steps<=n,"augmenting path");const e=G[u][pe[v]];e.cap=0;G[v][e.rev].cap=1;v=u}
   }
   // Decompose integral flow into j simple paths, discard residual cycles.
   const used=new Set(original.filter(([u,e])=>e.cap===0).map(([u,e])=>e.id)),result=[];
   function get(u,seen){if(u===b)return [];for(const id of used){const c=C[id];if(c.a!==u||seen>>c.b&1)continue;const v=get(c.b,seen|1<<c.b);if(v!==null)return [id,...v]}return null}
   for(let f=0;f<j;f++){const p=get(a,1<<a);assert(p!==null,"flow decomposition");p.forEach(id=>{used.delete(id);result.push(id)})}
   return result;
  }
  function intMask([id,l,r]){let mask=0;for(let i=l;i<r;i++)mask|=1<<C[id].seq[i];return mask}
  function conflict(x,y){return x.some(([i,l,r])=>y.some(([j,s,t])=>i===j&&Math.max(l,s)<Math.min(r,t)))}
  function packet(full,parts,j){const retained=[...full.filter(id=>C[id].marked).map(id=>[id,0,C[id].seq.length]),...parts];let mask=0;for(const id of full){assert(!(mask&C[id].mask),"full conflict");mask|=C[id].mask}for(const p of parts){let x=intMask(p);assert(!(mask&x),"partial conflict");mask|=x}return {j,mask,retained,cost:full.filter(id=>C[id].marked).length}}
  function reps(a,b,j,beta){
   const la=loc[a],lb=loc[b];if((la||lb)&&j!==1)return [];
   let ans=[],seenPackets=new Set();
   function add(p){const key=p.mask+"/"+p.cost;if(!seenPackets.has(key)){seenPackets.add(key);ans.push(p);counts.representatives++}}
   if(la&&lb&&la[0]===lb[0]&&la[1]<lb[1])add(packet([],[[la[0],la[1],lb[1]]],1));
   let parts=[],u=a,v=b,ownBan=new Set();
   if(la){let [i,l]=la;parts.push([i,l,C[i].seq.length]);u=C[i].b;ownBan.add(i)}
   if(lb){let [i,l]=lb;parts.push([i,0,l]);v=C[i].a;ownBan.add(i)}
   if(parts.length===2&&conflict([parts[0]],[parts[1]]))return ans;
   // Distinct endpoints are guaranteed by caller; the empty core path is valid for j=1.
   let seen=new Set();
   function visit(extra,depth){
    const key=[...extra].sort((a,b)=>a-b).join(",");if(seen.has(key))return;seen.add(key);counts.representativeNodes++;
    const full=flow(u,v,j,new Set([...ownBan,...extra]));if(full===null)return;
    let p=packet(full,parts,j);if(p.cost>beta)return;add(p);
    if(depth===beta+2*K)return;
    for(const id of full.filter(i=>C[i].marked))visit(new Set([...extra,id]),depth+1);
   }
   visit(new Set(),0);return ans;
  }
  let tables=[];
  for(let beta=0;beta<=B;beta++){
   const t=Array.from({length:n*n},()=>[]);for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(a!==b)for(let j=1;j<=K;j++)t[a*n+b].push(...reps(a,b,j,beta));tables.push(t)
  }
  const queries=new Map();function query(a,b){if(a&&b&&!(a&b))queries.set(a+","+b,[a,b])}
  for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(a!==b)query(1<<a,1<<b);
  if(n<=5){for(let z=0;z<3**n;z++){let a=0,b=0,x=z;for(let i=0;i<n;i++){let c=x%3;x=Math.floor(x/3);if(c===1)a|=1<<i;if(c===2)b|=1<<i}query(a,b)}}else for(let i=0;i<100;i++){let a=0,b=0;for(let v=0;v<n;v++){let t=rnd(3);if(t===1)a|=1<<v;if(t===2)b|=1<<v}query(a,b)}
  function cut(a,b){let best=m;for(let s=0;s<1<<n;s++)if((s&a)===a&&!(s&b)){let z=0;for(const [u,v] of E)if((s>>u&1)&&!(s>>v&1))z++;best=Math.min(best,z)}return best}
  function getBest(D){return D.map(d=>Math.min(Infinity,...[...d.values()].map(x=>typeof x==="number"?x:x.cost)))}
  for(const [a,b] of queries.values()){
   counts.queries++;
   const pairs=[];for(let x=0;x<n;x++)if(a>>x&1)for(let y=0;y<n;y++)if(b>>y&1)pairs.push(x*n+y);
   const D=Array.from({length:K+1},()=>new Map());D[0].set(0,0);
   for(const pair of pairs)for(const p of paths[pair])for(let d=K-1;d>=0;d--)for(const [mask,cost] of D[d])if(!(mask&p.mask)){const t=mask|p.mask,z=cost+p.cost;if(z<(D[d+1].get(t)??Infinity))D[d+1].set(t,z)}
   const truth=getBest(D),lambda=cut(a,b),rank=Math.max(...truth.map((x,i)=>Number.isFinite(x)?i:0));counts.cutChecks++;assert(rank===Math.min(K,lambda),"raw cut "+type);
   if(type==="chain"||type==="cycle"){
    let labels=[];for(let x=0;x<n;x++)if(a>>x&1)labels.push(1);else if(b>>x&1)labels.push(2);let t=0;for(let i=0;i<labels.length-1;i++)if(labels[i]===1&&labels[i+1]===2)t++;if(type==="cycle"&&labels.at(-1)===1&&labels[0]===2)t++;counts.chainTransitionChecks++;assert(t===lambda,"transition count")
   }
   for(let beta=0;beta<=B;beta++){
    let R=Array.from({length:K+1},()=>new Map());R[0].set(0,{cost:0,retained:[]});
    for(const pair of pairs){
     const next=R.map(x=>new Map(x));
     for(let d=0;d<=K;d++)for(const [mask,q] of R[d])for(const p of tables[beta][pair])if(d+p.j<=K){
      const hit=conflict(q.retained,p.retained);counts.abstractCompatibilityChecks++;assert(hit===Boolean(mask&p.mask),"abstract collision differs "+type);
      if(hit||q.cost+p.cost>beta)continue;let dest=mask|p.mask,z=q.cost+p.cost,t=next[d+p.j];if(z<(t.get(dest)?.cost??Infinity))t.set(dest,{cost:z,retained:[...q.retained,...p.retained]})
     } R=next;
    }
    const got=getBest(R);for(let d=0;d<=K;d++){counts.clippedCostChecks++;assert(Math.min(beta+1,truth[d])===Math.min(beta+1,got[d]),"clipped cost "+type+" "+a+" "+b+" "+d+" "+beta)}
    if(truth[rank]<=beta){counts.coverPromiseChecks++;assert(Math.max(...got.map((x,i)=>Number.isFinite(x)?i:0))===rank,"coverage")}
   }
  }
 }
 return {seed:20261201,K,B,...counts};
}

console.log(JSON.stringify(runChecks(),null,2));
```

## 6. Next
General unrestricted deterministic two-sided W[1] classification remains open. Investigate whether thread decomposition can be extended to modules with multiple boundary ports and internal terminals, using bounded boundary-state compatibility rather than actual resource identities, without mistaking single-commodity cut preservation for simultaneous packet compatibility. Alternatively combine this ordered interval label with the earlier conflict-cover preorder on full threads to reduce exposure further. Native X6 bridge, BRC next physical 2046, Activity association and independent mathematical review remain unresolved. No new scientific unit opened after this save boundary.
