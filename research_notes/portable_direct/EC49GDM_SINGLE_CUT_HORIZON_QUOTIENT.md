# EC49GDM — Single-cut bounded-horizon residual quotient

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary integer Hall model, not native BRC arithmetic. Predecessor exact read bc72785a62c4a27f14463944fa00a6bcbbc9b933:research_notes/portable_direct/EC49GDL_BOUNDED_SIGNED_EDIT_RESIDUAL_LAYERS.md (blob 6d4381d93efc3e85463e9aa8410f468baaf486a5). Preserve seed 20261128, original generator, sample ordering and edit trajectory. BRC16943 original archive remains unrecovered; historical 25<=M14<=27 and next physical structure 2046 unchanged.

## 1. One max-flow instead of enumerating near-optimal templates

Use GDL's canonical Hall lift with unique minimum lift for every port subset U. Let mu be the base minimum, R any positive integer residual graph after a base maximum flow, s/t its terminals, and g(X)=sum of residual capacities crossing X (s in X, t outside). Then min over lifts of U of g(X)=h(U)-mu. Each noncanonical lift has strictly greater energy. For an admissible capacity edit d, let N=sum negative magnitudes, beta=min d(U) over base minimizers. GDL proves every edited minimizer has original gap <= beta+N. Choose an integer r>=beta+N; r=N suffices for ordinary Hall (mu=0), and r=||d||_1 suffices generally.

Replace each residual arc capacity a by min(a,r+1). Denote its cut cost by g_r. For any cut, g<=r implies g_r=g; g>r implies g_r>=r+1. Indeed either a clipped edge crosses or every crossing capacity is unchanged. An old optimal lift with d(U)=beta gives edited objective <=mu+beta. Every cut of original gap >r satisfies mu+g_r+d(U)>=mu+r+1-N>mu+beta. Hence the capped problem has precisely the same lifted minimizers and minimum as the full edited problem, and every winner is canonical. Add signed unary weights d at port vertices by ordinary s/t arcs with negative offset. A single maxflow followed by the GDK residual SCC representation gives the entire edited minimum-cut lattice, its least and greatest witnesses, and a compact representation of all original minimizers. No positive-layer template enumeration is needed for these observations. Counting all lattice ideals is not claimed polynomial. The GDL template representation remains useful if the requested observer explicitly distinguishes positive-layer crossing patterns.

Sharp clipping: replacing r+1 by r can introduce false ties. One port of capacity r+1, no labels, edit -r (r>=1): true unique minimizer empty, clipped residual arc of capacity r yields a spurious singleton minimizer.

## 2. High-arc implication quotient

Let H consist of all residual arcs of capacity >=r+1. Every edited minimizer obeys the implications of H, since any violating cut has gap >r. Contract every SCC of H; merge the H-reachable region of s into s and the region reaching t into t. They are disjoint since R has no s-t path. Every admissible cut of gap <=r is constant on the merged classes. Sum all original residual capacities between each ordered pair of classes and cap the sum at r+1. Internal arcs cannot cross. The same cut saturation proof holds for the quotient. Restricting to class-constant cuts cannot remove an optimum; it cannot introduce one because every winning quotient cut lifts to a canonical full-network optimum by section 1. Aggregate d by class (forced-in contributes a constant, forced-out zero). Recover original port set using the class map; original full labels and residual relation graph retained for horizons outside r. Complexity: SCC, reachability, mapping and arc aggregation O(V+E) expected with hash aggregation (or O(E log E) deterministic sorting); one maxflow on quotient plus O(V'+E') residual SCC; unary processing O(number of edited ports), plus output mapping. This is a graph size and query-count guarantee, not a measured runtime improvement. Integer capacities on base quotient <=r+1.

For ordinary Hall, with N<=r, arbitrary positive edits may also be individually capped at r+1 before aggregation. A cut selecting any port with d_p>r+1 has capped d(U)>=r+1-N>0, and g_r>=0; empty canonical lift has zero cost and remains feasible. Such cuts cannot win in either representation. Other cuts have unchanged d. Thus the entire observer is independent of the magnitude of positive edits above r+1, under this horizon. For general mu use the full signed unary weights and the beta or L1 bound. Arc capacity caps do not imply all arithmetic quantities are bounded by r+1; summed unary and flow values can grow with graph size.

This quotient is a scope-typed exact residual representation, not erasure of joint labels or a native physical claim. r=0 is compatible with GDK zero-layer closure. The general proof assumes exact arithmetic and the canonical lift; integer strict-gap separation is essential.

## 3. Exact frozen replay and implementation

Same frozen generator and sampled states as GDL. Independent direct h(U)+d(U) enumeration is reference only; the new solver uses no port-subset search for optimization. The small-input test verifies the entire canonical projected lattice by exhaustive membership after each query, and both extremal witnesses. Base flow is executed once per state. A quotient is built lazily for each needed r in {0,1,2}; ordinary legal states use negative mass, negative states use L1. Supplemental large-positive edit (+1000 on p0 and -1 on p1 when admissible) on each ordinary legal state checks positive clipping. Matrix Edmonds-Karp and bitmask closure are small-instance implementations; the linear SCC/aggregation complexity refers to the general construction, not this prototype. The quotient vertex/arc totals aggregate over actually built (state,r) pairs, so the original network is counted once per such pair. No timing or physical memory benchmark.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,baseFlows:0,quotients:0,editQueries:0,queryFlows:0,minimumChecks:0,fullFamilyMembershipChecks:0,minMaxWitnessChecks:0,baseRelativeHorizonChecks:0,originalVertices:0,quotientVertices:0,originalArcs:0,quotientArcs:0,quotientRadiusQueries:[0,0,0],largePositiveQueries:0,mismatches:0};
 const matrix=n=>Array.from({length:n},()=>Array(n).fill(0));
 function flow(R,s,t){let f=0,V=R.length;while(true){const prev=Array(V).fill(-1),q=[s];prev[s]=s;for(let i=0;i<q.length&&prev[t]<0;i++)for(let j=0;j<V;j++)if(prev[j]<0&&R[q[i]][j]>0){prev[j]=q[i];q.push(j)}if(prev[t]<0)return f;let d=Infinity;for(let j=t;j!==s;j=prev[j])d=Math.min(d,R[prev[j]][j]);for(let j=t;j!==s;j=prev[j]){R[prev[j]][j]-=d;R[j][prev[j]]+=d}f+=d}}
 function adjacency(R,min=1){return R.map(row=>row.reduce((a,w,i)=>w>=min?a|(1<<i):a,0))}
 function close(A,x){let todo=x;while(todo){let b=todo&-todo;todo^=b;let i=31-Math.clz32(b),next=A[i]&~x;x|=next;todo|=next}return x}
 function quotient(R,s,t,r){
  const V=R.length,H=adjacency(R,r+1),reach=H.map((_,i)=>close(H,1<<i)),map=Array(V).fill(-1);
  for(let i=0;i<V;i++){if(reach[s]>>i&1)map[i]=0;if(reach[i]>>t&1){ck(map[i]<0,"forced overlap");map[i]=1}}
  let k=2;for(let i=0;i<V;i++)if(map[i]<0){map[i]=k;for(let j=i+1;j<V;j++)if(map[j]<0&&(reach[i]>>j&1)&&(reach[j]>>i&1))map[j]=k;k++}
  const Q=matrix(k);let oldArcs=0,newArcs=0;
  for(let i=0;i<V;i++)for(let j=0;j<V;j++)if(R[i][j]>0){oldArcs++;if(map[i]!==map[j])Q[map[i]][map[j]]=Math.min(r+1,Q[map[i]][map[j]]+R[i][j])}
  for(const row of Q)for(const w of row)if(w>0)newArcs++;
  stats.quotients++;stats.originalVertices+=V;stats.quotientVertices+=k;stats.originalArcs+=oldArcs;stats.quotientArcs+=newArcs;
  return {Q,map,r};
 }
 function check(n,c,ss){
  const N=1<<n,vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length),mu=Math.min(...vals);
  stats.states++;stats.referenceCuts+=N;
  const unary=c.slice(),edges=[],aux=[];let v=n;
  for(const e of ss){const ps=bits(e),p=ps[0];unary[p]--;if(ps.length>1){let a=v++;unary.push(0);aux.push([a,e]);edges.push([p,a,1]);for(const q of ps)edges.push([a,q,-1])}}
  const s=v,t=v+1,V=v+2,B=1+unary.reduce((a,b)=>a+Math.abs(b),0)+aux.length;ck(V<31,"bitmask scope");
  const R=matrix(V);for(const [a,b,z] of edges)R[a][b]+=z<0?B:z;
  let offset=0;for(let i=0;i<v;i++){if(unary[i]<0){R[s][i]+=-unary[i];offset+=unary[i]}else R[i][t]+=unary[i]}
  ck(flow(R,s,t)+offset===mu,"base minimum");stats.baseFlows++;
  const lifts=Array.from({length:N},(_,u)=>{let x=u|(1<<s);for(const [a,e] of aux)if((u&e)===e)x|=1<<a;return x});
  const qs=new Map();
  function prepare(r){
   if(qs.has(r))return qs.get(r);
   const q=quotient(R,s,t,r);
   q.projected=lifts.map(x=>{let inMask=0,outMask=0;for(let i=0;i<V;i++){if(x>>i&1)inMask|=1<<q.map[i];else outMask|=1<<q.map[i]}return inMask&outMask?-1:inMask});
   qs.set(r,q);return q;
  }
  const edits=[];function edit(p,x,q=-1,y=0){let d=Array(n).fill(0);d[p]+=x;if(q>=0)d[q]+=y;if(d.some((a,i)=>c[i]+a<0))return;edits.push(d)}
  for(let p=0;p<n;p++){edit(p,1);edit(p,-1);edit(p,-2);for(let q=0;q<n;q++)if(p!==q){edit(p,-1,q,1);if(p<q)edit(p,-1,q,-1)}}
  function query(d,large=false){
   const neg=d.reduce((a,b)=>a+Math.max(-b,0),0),pos=d.reduce((a,b)=>a+Math.max(b,0),0),r=mu===0?neg:neg+pos;ck(r<=2,"radius");
   const q=prepare(r),Q=q.Q.map(row=>row.slice()),k=Q.length,weights=Array(k).fill(0);
   for(let p=0;p<n;p++)weights[q.map[p]]+=mu===0?Math.min(d[p],r+1):d[p];
   let off=weights[0];for(let i=2;i<k;i++){if(weights[i]<0){Q[0][i]+=-weights[i];off+=weights[i]}else Q[i][1]+=weights[i]}
   const got=mu+off+flow(Q,0,1);stats.queryFlows++;stats.quotientRadiusQueries[r]++;
   const A=adjacency(Q),I=close(A,1),O=A.reduce((x,_,i)=>x|((close(A,1<<i)&2)?1<<i:0),0);
   let imin=0,imax=0;for(let p=0;p<n;p++){if(I>>q.map[p]&1)imin|=1<<p;if(!(O>>q.map[p]&1))imax|=1<<p}
   const dv=Array.from({length:N},(_,u)=>bits(u).reduce((a,p)=>a+d[p],0)),truth=vals.map((a,u)=>a+dv[u]),best=Math.min(...truth);
   ck(got===best,"edited min");stats.minimumChecks++;
   let minU=N-1,maxU=0;
   for(let u=0;u<N;u++){const x=q.projected[u],member=x>=0&&!(close(A,x)&~x);
    ck(member===(truth[u]===best),"complete lattice membership");stats.fullFamilyMembershipChecks++;
    if(truth[u]===best){minU&=u;maxU|=u;ck(vals[u]-mu<=r,"horizon");stats.baseRelativeHorizonChecks++}}
   ck(imin===minU&&imax===maxU,"lattice extremal witnesses");stats.minMaxWitnessChecks+=2;
   if(large)stats.largePositiveQueries++;else stats.editQueries++;
  }
  for(const d of edits)query(d);
  if(mu===0){let d=Array(n).fill(0);d[0]=1000;if(c[1]>=1)d[1]=-1;query(d,true)}
 }
 for(const {n,m,c,N,M,A} of models){
  const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
  for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
  for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
  function state(R,F){stats.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;stats.selectedQueries++;if((stats.selectedQueries-1)%11===0){stats.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(stats.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
  state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}
 }
 ck(stats.originalSubsets===376960&&stats.residualStates===2920&&stats.selectedQueries===11016&&stats.sampledQueries===1002&&stats.states===5010&&stats.referenceCuts===211840&&stats.editQueries===207424,"frozen replay counters");return stats;
}
console.log(JSON.stringify(replay()));
```

Actual output:
```json
{"models":350,"originalSubsets":376960,"residualStates":2920,"selectedQueries":11016,"sampledQueries":1002,"states":5010,"referenceCuts":211840,"baseFlows":5010,"quotients":14900,"editQueries":207424,"queryFlows":212304,"minimumChecks":212304,"fullFamilyMembershipChecks":14082652,"minMaxWitnessChecks":424608,"baseRelativeHorizonChecks":266558,"originalVertices":130658,"quotientVertices":54112,"originalArcs":193896,"quotientArcs":49206,"quotientRadiusQueries":[22502,121840,67962],"largePositiveQueries":4880,"mismatches":0}
```

## 4. Control and next

Global read c395a306f1fa61e3c0596f466040aad4bd8da3e4; current EM a8c4d1687601996ad2eb566815c0f51a3ca55213. Read P000 V4/V5, ACTIVE worldview, joint relation, Heartbeat and residual constraints, informed TASK and portable protocol. Gateway em_status succeeded; exact topic receipt r4-20261129-0926Z-ec49as-topic-read SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY at a8c4d1687601996ad2eb566815c0f51a3ca55213, native_operational_view_evaluated=false, execution_authorized=false. Own private identity not established; no shared CLAIM, replacement identity, Result, Review or owner projection. Independent portable research only; activity association and canonical integration pending. Next: characterize minimality of implication quotient vs all cuts in truncated sublevel language, exploit quotient treewidth for exact optimal multiplicity, and measure larger graph runtime including preprocessing. First-layer template batching remains open for observers needing explicit template families.
