# EC49GDK — Exact Hall minimum-cut lattice and capacity sensitivity

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary integer Hall model, not native physics or a new Foundation result. Predecessor: 3553343ed3536bf094335fd9652b0ace75f0e4d4:research_notes/portable_direct/EC49GDJ_CANONICAL_HALL_LIFTS_OPTIMAL_MULTIPLICITY_ATOMS.md (blob a511d89d0392d280313405e9cd81951509d05ef8). Retain frozen generator seed 20261128, model order, GDJ sampled queries and capacity edits exactly. BRC16943 archive not recovered; historical 25<=M14<=27, next physical structure 2046 unchanged.

## 1. Minimum-cut lattice in the canonical Hall lift

Let P be finite nonempty, capacities c_p nonnegative integers, and labeled nonempty supports E_j subsets of P (repeated supports allowed). h(U)=sum_{p in U} c_p - sum_j 1[E_j subset U]. Let mu=min_{U subset P} h(U)<=0, including empty. Reuse GDJ: choose r_j in E_j; subtract 1 from the unary coefficient of r_j for each label. For nonsingleton supports use auxiliary a_j, arc r_j -> a_j of capacity 1 and hard arcs a_j -> every q in E_j (including root). For fixed U the unique minimum lift assigns a_j=1 iff E_j subset U. A positive unary coefficient d_p gives p -> t of capacity d_p, a negative one gives s -> p of capacity -d_p and adds d_p to the constant offset. Use hard capacity B=1+sum_p |d_p|+#nonsingleton labels; all finite arc capacities total less than B. At least one cut with no hard violation exists, so no minimum cuts violate a hard arc. Minimum s-t cut value plus offset equals mu, and minimum network cuts are in bijection with original minimizing U. This works even without ordinary Hall feasibility.

Take any maximum s-t flow, its positive residual digraph R, and SCC condensation. A cut X containing s but excluding t is minimum iff X is forward-closed in R: cut capacity minus flow value equals sum of residual capacities leaving X (includes forward unused capacity and backward flow). Let I=Reach(s), O={v: v reaches t}. They are disjoint, I forward-closed, O backward-closed. Every minimum cut includes I and excludes O. In the remaining free SCC DAG D, all forward-closed subsets C give exactly all minimum cuts by X=I union vertices(C). No outgoing arc from a free SCC to O exists; no outgoing arc from I to a free SCC exists, so all such choices are feasible. Thus min cuts form the distributive lattice of forward-closed SCC sets (order filters under the reachability order, or ideals under its reverse). This is the classical residual min-cut lattice argument; the contribution here is its faithful projection through GDJ and the following Hall-specific consequences, not a claim of novelty for max-flow lattice theory.

## 2. No auxiliary-only free component; intrinsic port order

Every free SCC contains at least one ORIGINAL port. Proof: suppose component K contains none. The strict descendants of K in D form a closed set, and adding K still forms a closed set. These two different minimum network cuts would project to the same U, contradicting GDJ uniqueness. So free SCCs partition the free ports into nonempty disjoint blocks. Hence at most |P| free SCCs. Forced-in and forced-out auxiliary nodes need not contain ports.

A free-port SCC is precisely an equivalence class of mutually implied membership over the family of original minimizers. For distinct free SCCs A,B, membership of A implies B for all minima iff A reaches B: if no path, the closure of A is a minimum free filter excluding B. This makes the forced port sets and free-port reachability order intrinsic to the original minimum family, independent of chosen roots and maximum flow (up to isomorphism on port blocks). The representation can retain residual DAG edges and block memberships rather than expanding the transitive closure. Its construction after one max flow is O(V+E) using SCC and reachability; it retains enough auxiliary graph data to certify the relation. Does not encode higher-energy cuts or arbitrary future capacity changes.

For simultaneous pins A included, B excluded, a minimum with those pins exists iff Reach({s} union A) is disjoint from {t} union B. Necessity by closure, sufficiency by taking exactly that reachability set; it produces a concrete minimum witness. Multiple ports can be handled by one traversal. Counting all minima equals counting filters of the free SCC DAG, no auxiliary multiplicity. No claim that general counting is polynomial. Antichain of k components yields 2^k minima; compact graph can coexist with exponential count.

## 3. Zero layer and atoms

When ordinary Hall holds (mu=0), empty U is a minimizer, so I contains no port; by canonical lift no label auxiliary can be selected in that minimum. Thus all zero-slack cuts are the unions of free port blocks indexed by forward-closed subsets of D, including empty. Inclusion-minimal nonempty zero-slack cuts are exactly individual sink components of D. Any nonempty closed subset contains a sink; a sink by itself is closed. This directly recovers GDJ atoms for the m=0 case without iterative pinning. For mu<0 the unique least minimizer is I intersect P and is nonempty, recovering GDJ's negative atom. For strictly legal states the only global minimizer is empty; this lattice does NOT represent the positive nonempty optimum family (two independent capacity-1 ports give singleton optima whose union is not optimal). For positive nonempty minimum, retain GDJ's nonempty flag and counting algorithm.

Alternative feasible-assignment description for mu=0: given any legal full assignment f and spare capacity slack_p=c_p-l_p>=0, h(U)=sum_{p in U} slack_p + number of labels rooted by f in U whose support is not contained in U. Thus h(U)=0 iff U avoids all spare ports and is forward-closed under rooted label transfer arcs. This uses GDB without an auxiliary graph; edges only express zero-layer implication, not independent transfer capacity. Full residual label carrier retained for future capacity changes.

## 4. Exact one-sided sensitivity and limits

Under ordinary Hall, increasing capacities by a vector delta>=0 preserves Hall. New zero cuts equal old zero cuts avoiding every port with delta_p>0, since both h(U) and delta(U) are nonnegative. In D remove every block that can reach a newly forbidden port (and mark it forced-out); the remaining DAG gives the exact new zero layer. This is composable for arbitrary sequences of nonnegative edits, retaining the original relation factor carrier for other observers. A decrease of exactly one unit at p with c_p>=1 preserves ordinary Hall iff no old zero set contains p, because h is integer. In zero-layer terms p must be forced-out. A larger decrease, or multiple simultaneous decreases, is not determined by the old zero layer. Counterexample: one port of capacity 1 vs capacity 2, no labels; both have only empty zero set, but a two-unit reduction is feasible in the second and not an admissible capacity change in the first. Stronger same admissible edit counterexample: c=2 in both, one singleton label in the first and none in the second; both have only empty zero cut, decreasing capacity by 2 makes the first Hall-infeasible, second feasible. Also two capacity-1 ports with one joint label versus no label have no nonempty zero cuts in either, but reducing both by 1 violates Hall in the first only. Thus the zero lattice is exact for its stated observer/edit scope, not a quotient for general signed edits.

Any finite poset can arise as the free-component order of an ordinary-Hall model: for each arc p->q in an acyclic generating digraph of that order use a distinct pair-support label {p,q} assigned to p. Set c_p=outdegree(p), optionally add one singleton label at each port and increase c_p by one to obtain positive capacities. Then h(U) equals number of directed arcs leaving U, so exactly the forward-closed subsets minimize with value 0. This explains why general zero-cut counting contains arbitrary poset ideal counting; no general low-dimensional independent marginal reduction follows. The actual original labeled support data are not discarded.

## 5. Exact finite replay

Executed in isolated JS. GDJ frozen generation and sampling and its four capacity batches/inverses retained; new independent Edmonds-Karp flow plus reachability/SCC checks against full original-port enumeration. The small bitmask implementation is only for the frozen model range (2..7 ports, 5..12 initial labels); not a general scalable implementation. No floating approximation; all integer magnitudes in exact JS Number range. The replay does not run a BRC native physics calculation. Reference cut counts and counters below are actual, not estimates.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,negativeStates:0,zeroOnlyEmptyStates:0,nontrivialZeroStates:0,referenceCuts:0,latticeCutChecks:0,canonicalLiftChecks:0,freeComponentChecks:0,idealChecks:0,jointPinChecks:0,zeroAtomChecks:0,unitDecreaseChecks:0,positiveEditChecks:0,maxFreeComponents:0,maxOptimalCount:0,mismatches:0};
 function check(n,c,ss){
  const val=u=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length;
  const vals=Array.from({length:1<<n},(_,u)=>val(u));stats.referenceCuts+=vals.length;
  const m=Math.min(...vals),opts=vals.map((v,u)=>v===m?u:-1).filter(u=>u>=0);
  stats.states++;if(m<0)stats.negativeStates++;else if(opts.length===1)stats.zeroOnlyEmptyStates++;else stats.nontrivialZeroStates++;
  const unary=c.slice(),edges=[],aux=[];let v=n;
  for(const e of ss){const ps=bits(e),p=ps[0];unary[p]--;if(ps.length>1){let a=v++;unary.push(0);aux.push([a,e]);edges.push([p,a,1]);for(const q of ps)edges.push([a,q,-1])}}
  const source=v,sink=v+1,V=v+2,B=1+unary.reduce((a,b)=>a+Math.abs(b),0)+aux.length;
  const R=Array.from({length:V},()=>Array(V).fill(0));const add=(a,b,z)=>R[a][b]+=z;
  for(const [a,b,z] of edges)add(a,b,z<0?B:z);
  let offset=0;for(let i=0;i<v;i++){if(unary[i]<0){add(source,i,-unary[i]);offset+=unary[i]}else add(i,sink,unary[i])}
  let flow=0;
  while(true){const prev=Array(V).fill(-1),q=[source];prev[source]=source;for(let i=0;i<q.length&&prev[sink]<0;i++)for(let j=0;j<V;j++)if(prev[j]<0&&R[q[i]][j]>0){prev[j]=q[i];q.push(j)}if(prev[sink]<0)break;let f=Infinity;for(let j=sink;j!==source;j=prev[j])f=Math.min(f,R[prev[j]][j]);for(let j=sink;j!==source;j=prev[j]){R[prev[j]][j]-=f;R[j][prev[j]]+=f}flow+=f}
  ck(flow+offset===m,"min energy");
  const reach=R.map((_,i)=>{let z=1<<i,q=[i];for(let a=0;a<q.length;a++)for(let j=0;j<V;j++)if(R[q[a]][j]>0&&!(z>>j&1)){z|=1<<j;q.push(j)}return z});
  const forcedIn=reach[source],forcedOut=reach.reduce((a,z,i)=>a|((z>>sink&1)<<i),0),pm=(1<<n)-1;
  const free=((1<<V)-1)&~(forcedIn|forcedOut),groups=[];
  let todo=free;while(todo){let i=bits(todo)[0],z=bits(todo&reach[i]).reduce((a,j)=>a|((reach[j]>>i&1)<<j),0);ck(z&pm,"aux-only free SCC");groups.push(z);todo&=~z;stats.freeComponentChecks++}
  stats.maxFreeComponents=Math.max(stats.maxFreeComponents,groups.length);
  function projected(u){if((u&(forcedIn&pm))!==(forcedIn&pm)||u&forcedOut)return false;return bits(u).every(p=>((reach[p]&pm)&~u)===0)}
  function closed(z){return bits(z).every(i=>(reach[i]&~z)===0)}
  for(let u=0;u<1<<n;u++){let z=u|(1<<source);for(const [a,e] of aux)if((u&e)===e)z|=1<<a;ck(projected(u)===(vals[u]===m),"projection");ck(closed(z)===(vals[u]===m),"canonical closure");stats.latticeCutChecks++;stats.canonicalLiftChecks++}
  let ideals=[];for(let k=0;k<1<<groups.length;k++){let z=forcedIn;for(let j=0;j<groups.length;j++)if(k>>j&1)z|=groups[j];if(closed(z))ideals.push(z&pm);stats.idealChecks++}
  ideals.sort((a,b)=>a-b);ck(JSON.stringify(ideals)===JSON.stringify(opts),"ideal bijection");stats.maxOptimalCount=Math.max(stats.maxOptimalCount,opts.length);
  for(let p=0;p<n;p++)for(let q=0;q<n;q++){let possible=!(reach[p]&forcedOut)&&!(forcedIn>>q&1)&&!(reach[p]>>q&1);ck(possible===opts.some(u=>(u>>p&1)&&!(u>>q&1)),"joint pin");stats.jointPinChecks++}
  if(m===0){
   const atoms=opts.filter(u=>u&&!opts.some(z=>z&&z!==u&&(z&u)===z)).sort((a,b)=>a-b);
   const sinks=groups.filter(z=>{let i=bits(z)[0];return !(reach[i]&free&~z)}).map(z=>z&pm).sort((a,b)=>a-b);
   ck(JSON.stringify(atoms)===JSON.stringify(sinks),"zero atoms");stats.zeroAtomChecks++;
   for(let p=0;p<n;p++)if(c[p]>0){ck(vals.every((v,u)=>v-(u>>p&1)>=0)===!opts.some(u=>u>>p&1),"unit decrease");stats.unitDecreaseChecks++}
   const edited=(1<<0)|(1<<(n-1));const next=vals.map((v,u)=>v+pc(u&edited));ck(JSON.stringify(next.map((v,u)=>v===0?u:-1).filter(u=>u>=0))===JSON.stringify(opts.filter(u=>!(u&edited))),"positive edits");stats.positiveEditChecks++;
  }
 }
 for(const {n,m,c,N,M,A} of models){
  const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
  for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
  for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
  function state(R,F){stats.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;stats.selectedQueries++;if((stats.selectedQueries-1)%11===0){stats.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(stats.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
  state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}
 }
 return stats;
}
console.log(JSON.stringify(replay()));
```

Actual output:
```json
{"models":350,"originalSubsets":376960,"residualStates":2920,"selectedQueries":11016,"sampledQueries":1002,"states":5010,"negativeStates":130,"zeroOnlyEmptyStates":4448,"nontrivialZeroStates":432,"referenceCuts":211840,"latticeCutChecks":211840,"canonicalLiftChecks":211840,"freeComponentChecks":525,"idealChecks":5643,"jointPinChecks":117825,"zeroAtomChecks":4880,"unitDecreaseChecks":22385,"positiveEditChecks":4880,"maxFreeComponents":3,"maxOptimalCount":5,"mismatches":0}
```

The general claims follow from sections 1–4, not extrapolation from small samples. Count comparison here is to independent original-cut enumeration, not execution of GDJ's BigInt contraction. Actual zero atom checks include states with no nonempty zero cuts. Timings/memory and native physical applicability are not measured.

## 6. Control, provenance and next

Global canonical read snapshot e1767522bf321e7371c5e58fbe0464c5fe24ee1a; EM current control/source 724e5d6ab41c30e63eb33a54be390be3bcd78157. P000 V4/V5, ACTIVE worldview, joint observer preservation and portable protocol read. Exact topic read r4-20261129-0730Z-ec49as-topic-read SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY at 724e5d6ab41c30e63eb33a54be390be3bcd78157, native_operational_view_evaluated=false, no execution granted. No private own researcher session recovered; active-owner projection not available for unpublished topic. Independent portable continuation of GDJ only. No shared CLAIM, new session identity, Result, Review, or canonical adoption. Activity association remains pending. Next: extend from zero layer to a compressed two-energy-layer observer for mixed unit capacity edits; characterize whether bounded-width conditional energy gap tables suffice for signed edits and compare to GDH/GDI contraction. Preserve label provenance, original input pins and unresolved physical archive.
