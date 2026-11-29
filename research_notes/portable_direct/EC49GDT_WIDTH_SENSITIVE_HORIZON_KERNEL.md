# EC49GDT — Width-sensitive positive-radius Hall kernel via global hard implications

2026-11-29 UTC / 2026-11-30 Asia/Shanghai. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Informed portable auxiliary integer Hall model, not native physical BRC. Predecessor immutable 7e3bc7e2a74ea983fee842f9e8cef996d7ca0caa:research_notes/portable_direct/EC49GDS_RECTIFIER_AND_ZERO_RADIUS_GRAPH_BOUND.md, blob e2bcd2f7cfd449bbbc2f641c3d8809489ae1fabc. Reuse GDN exposure and canonical quotient (794dbb15a6412e2231d2253a6c9233f28769a2e0:research_notes/portable_direct/EC49GDN_HORIZON_EXPOSURE_AND_CANONICAL_PORT_QUOTIENT.md, blob 891605634292b282f3e838a9021180a5b5ad6d47), GDR projected-lattice, GDS hard factoring and frozen generator. Current global main entries verified at 776c5b5211e515ddb989d6de829c2feea545caa7; EM protocol and applicable sources read, current topic Source 74e989763e04c8072c158bd917cc09a74b420bde. Initial em_status returned BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false; later identity-only succeeded, no research authority granted. Original topic read r4-20261129-1631Z-ec49as-topic-read SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY, native_operational_view_evaluated=false. No own private lane identity verified, no live owner inference, no shared CLAIM or replacement identity. Activity association and canonical integration pending. BRC16943 bytes not recovered; historical physical 25<=M14<=27, next structure 2046 unchanged. Original label identities and source pins retained.

## 1. Statement
Let P contain k ports, nonnegative integer capacities c and nonempty supports E_j of labeled unit demands. Assume ordinary Hall legality h(U)=c(U)-#{j:E_j subset U}>=0 for every U. Let r>=0 be integer and d=r+1. Choose a feasible integral label-root assignment p_j in E_j, with spare a_p=c_p-number of assigned labels. Then h(U)=sum_{p in U}a_p + #{j:p_j in U, E_j not subset U}. All contributions are nonnegative and each labeled branch is counted once.

Let L={U:h(U)<=r}. By GDN these are exactly the potentially exposed winners under net integer edits with sum negative magnitudes <=r, c+delta>=0, and unrestricted positive magnitudes. Define p=>q iff every U in L containing p contains q. A port is dead iff it is in no U in L; identify live ports by mutual implication. On m live equivalence classes, the implication relation is a partial order. Let w be its width (maximum antichain size; w=0 for m=0). Choose a minimum chain decomposition by Dilworth / bipartite maximum matching, each chain ordered strongest implication first. The claim is that there exists a weighted auxiliary cut kernel with at most m*w hard poset arcs, at most r*m*w nonroot label incidences even before identical-term weight merging, at most r*m*w nonempty finite terms, at most m spare/unary arcs and O(k) mapping/exclusion arcs. Hence O(k+(r+1)m*w) total edges, including mapping the original terminals and any unary edit arcs. On quotient alone the bound is O((r+1)m*w+m), with original port membership restored by the exact class map. This is a width-sensitive upper bound, not a worst-case improvement when w=m=k. GDS Boolean rectifier and GDR support sharing can be selected on the actual smaller graph.

## 2. Hard closure and exact energy on its domain
In every low cut the dead ports are out and all members of a class agree. Call an original assignment admissible for the hard relation if these conditions and all class implications hold; every low cut is admissible, but a hard-admissible cut may have high energy. Encode class implications with chain-adjacent arcs, and for each class p and chain add one arc to the strongest class in that chain implied by p (if any; omit self). In p's own chain the strongest implied class is p, already connected to all weaker ones by chain arcs. All edges are true implications and every true implication is a path through the first implied class and chain suffix. Thus at most m-w+m(w-1)<=m*w arcs for m>0, zero when m=0. Restore original terminals with two opposite hard arcs between a class representative and each other member; each dead port has a hard arc to sink. All hard arcs may have capacity M>=d and M>sum of all finite capacities including edits for pinned graph construction. For capped conditional energy it suffices that hard violations cost >=d. For edited minimization there exists a hard-closed feasible competitor (empty), so M greater than all finite capacities suffices even if M<d.

For each original label, skip a dead root; it never contributes on admissible cuts. Aggregate live roots by class and original spares by class. If a live-root label touches a dead support port, its contribution is always 1 when root selected: move it into the root unary. Otherwise map support to live classes, remove every class already implied by the root, and within each chain retain only the strongest remaining support class. If all are removed the term is zero on hard-admissible cuts. A retained strongest class implies every weaker support class in its chain, so all support membership and each label's crossing indicator agree exactly on hard-admissible cuts. Preserve joint support across different chains and multiplicity of different labels; merge only identical (root, reduced support) terms by adding weights. Thus the reduced energy equals the full h on every hard-admissible cut, including high-energy ones. Each nonempty weighted term is represented by p->z of its weight and hard z->q for every reduced support class q, using GDR's conditional minimization. All other hard-inadmissible terminal assignments violate at least one hard edge and have true h>=d. Their projected capped cost is d. This proves min(d,K(U))=min(d,h(U)) on every original terminal cut. Original labels are not destroyed; a larger horizon or other observer requires revisiting the original evidence.

## 3. Width bound by a common low-cut witness
Fix live class p and one chain C. If no non-implied class in C occurs in a reduced term rooted at p, its incidence count is zero. Otherwise let q0 be the weakest class of C not implied by p (not necessarily actually occurring). By definition of implication there exists U0 in L with p selected and q0 excluded. Every other non-implied class of C precedes q0 or equals it and implies q0, so all are excluded in U0. Every original label rooted in class p whose reduced support meets C therefore contributes one unit to h(U0); distinct labels have distinct unit contributions even when their roots have been merged. Their count is <=h(U0)<=r. Summing over m*w root-chain pairs bounds the total reduced nonroot incidence by r*m*w; a term meeting several chains is charged once per chain. For the aggregated unary at p, take any low cut containing p (exists because p live); every spare and every dead-touching label counted in that unary contributes there, so the unary weight is <=r. This bound concerns units of original labeled branches, not just distinct supports. It applies for r=0, with no finite surviving terms or nonzero live unaries. The hard graph at r=0 can instead use GDS's universal O(k^2/log k) rectifier.

## 4. Future operation safety and cost of construction
For any allowed edit delta, a hard-inadmissible or other h>=d cut has original and compressed edited energy >=d-r=1, while empty has 0. All remaining possible winners have exactly equal energy, so minimum and complete minimizing family, including original terminal membership multiplicities, are equal; use GDR projection rather than auxiliary assignment counts. For graph solving aggregate edit weights by live class if working on quotient, retaining original edit admissibility and provenance outside. For arbitrarily large positive edits the graph hard capacity must be chosen for the actual finite graph/query or use hard constraints symbolically. The observer theorem is for net edits relative to this base, not arbitrary iterative horizon expansion.

Obtain the hard relation by GDN's at most k^2 constrained mincuts (including singleton tests for dead ports); a chain cover is polynomial via matching on the transitive comparability DAG. The replay below uses exact enumeration of the small frozen terminal populations to construct the relation, not k^2 actual flow calls. A production preprocessing implementation using GDN is a proved route, not an executed performance benchmark. Exact graph construction then scans support incidence and builds reduced terms. This gives improvement over O((r+1)k^2) in structured low-width or small live-quotient states, not an unrestricted worst-case solution. No formal checker, external priority claim, independent review, or native physical calculation is asserted.

## 5. Actual executed replay
The GDS frozen generator, RNG draws (including unused p,s), sampler and original capacity trajectory are copied without change. The GDS independent integer slot assignment and Edmonds-Karp flow/projected-membership helpers are reused. A new exact enumeration computes low-cut membership columns; maximum matching chooses a minimum chain cover. For all 4880 ordinary Hall states and each r=0,1,2 check the root-chain bound, unary bound, poset bound, every hard-admissible full energy and every capped original terminal cut. One legal signed edit per radius on every 17th ordinary state is solved by actual maxflow on the new kernel with original terminals and checked against exhaustive ground truth, including all projected memberships. Comparison edge counts include base finite and hard mapping edges and unary spares, exclude edit arcs; old baseline is GDR shared support network obtained through GDQ weighted kernel (GDS factor with b=1), not an already optimally minimized network. Adaptive totals choose the smaller edge count per state. These are graph size counts, not runtime/memory measurements. The exact script includes inherited unused helpers for provenance. Re-executed during publication preparation; outputs below are the actual returned values.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)}, bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let n=0;for(;x;x&=x-1)n++;return n};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const st={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,ordinaryStates:0,zeroCuts:0,positiveEdits:0,zeroEditMemberships:0,zeroDirectArcs:0,zeroBlockArcs:0,zeroAdaptiveArcs:0,zeroStrictStates:0,radii:[0,1,2].map(r=>({r,directArcs:0,factoredArcs:0,adaptiveArcs:0,strictStates:0,supportChecks:0,cutChecks:0,flowChecks:0,membershipChecks:0})),supplement:[],lowerBoundFamily:0,mismatches:0};
 st.newR=[0,1,2].map(r=>({r,oldEdges:0,newEdges:0,adaptiveEdges:0,strictStates:0,liveClasses:0,width:0,posetEdges:0,rawInc:0,compressedInc:0,terms:0,chainChecks:0,closedChecks:0,cutChecks:0,flowChecks:0,memberChecks:0}));
 function assign(c,ss){const slots=[];for(let p=0;p<c.length;p++)for(let k=0;k<c[p];k++)slots.push(p);const own=Array(slots.length).fill(-1);function aug(j,seen){for(let i=0;i<slots.length;i++)if(!seen[i]&&(ss[j]>>slots[i]&1)){seen[i]=true;if(own[i]<0||aug(own[i],seen)){own[i]=j;return true}}return false}for(let j=0;j<ss.length;j++)ck(aug(j,Array(slots.length).fill(false)),"matching");const root=Array(ss.length),spare=c.slice();for(let i=0;i<slots.length;i++)if(own[i]>=0){root[own[i]]=slots[i];spare[slots[i]]--}return {root,spare}}
 // Sink is n; source is appended after all auxiliary vertices. -1 denotes a hard edge.
 function builder(n,b){let next=n+1;const edges=[],nodes=new Map(),blocks=[];for(let i=0;i<n;i+=b){let m=0;for(let j=i;j<Math.min(n,i+b);j++)m|=1<<j;blocks.push(m)}
 function subset(m){if(pc(m)===1)return bits(m)[0];if(nodes.has(m))return nodes.get(m);const v=next++;nodes.set(m,v);let lo=m&-m;edges.push([v,subset(lo),-1],[v,subset(m^lo),-1]);return v}
 return {edges,blocks,subset,newNode:()=>next++,size:()=>next}}
 function reach(n,edges,from,hard=false){const seen=new Set([from]),q=[from],adj=new Map();for(const [u,v,w] of edges){if(hard&&w!==-1)continue;if(w===0)continue;if(!adj.has(u))adj.set(u,[]);adj.get(u).push(v)}for(let i=0;i<q.length;i++)for(const v of adj.get(q[i])||[])if(!seen.has(v)){seen.add(v);q.push(v)}return seen}
 function zeroGraph(n,ss,root,spare,b){const D=Array(n).fill(0);for(let j=0;j<ss.length;j++)D[root[j]]|=ss[j]&~(1<<root[j]);let a=builder(n,b),direct=[];for(let p=0;p<n;p++){if(spare[p]){direct.push([p,n,1]);a.edges.push([p,n,1])}for(const q of bits(D[p]))direct.push([p,q,1]);for(const block of a.blocks){const mask=D[p]&block;if(mask)a.edges.push([p,a.subset(mask),1])}}
 return {direct,block:a.edges}}
 function weighted(n,ss,root,spare,d){const deg=Array.from({length:n},()=>Array(n).fill(0)),maps=Array.from({length:n},()=>new Map());for(let j=0;j<ss.length;j++)for(const q of bits(ss[j]&~(1<<root[j])))deg[root[j]][q]++;for(let p=0;p<n;p++)for(let q=0;q<n;q++)if(deg[p][q]>=d)maps[p].set(1<<q,d);
 for(let j=0;j<ss.length;j++){let p=root[j],m=0;for(const q of bits(ss[j]&~(1<<p)))if(deg[p][q]<d)m|=1<<q;if(m)maps[p].set(m,(maps[p].get(m)||0)+1)}
 const groups=new Map();for(let p=0;p<n;p++)for(const [m,w] of maps[p]){if(!groups.has(m))groups.set(m,[]);groups.get(m).push([p,w])}return {groups,a:spare.map(x=>Math.min(x,d))}}
 function factor(n,groups,a,b){const B=builder(n,b),direct=[],zs=[];let dn=n+1;for(let p=0;p<n;p++)if(a[p]){B.edges.push([p,n,a[p]]);direct.push([p,n,a[p]])}
 for(const [m,rr] of groups){const v=B.newNode(),u=dn++;zs.push([v,m,rr]);for(const [p,w] of rr){B.edges.push([p,v,w]);direct.push([p,u,w])}for(const q of bits(m))direct.push([u,q,-1]);for(const block of B.blocks){let mask=block&m;if(mask)B.edges.push([v,B.subset(mask),-1])}}
 return {edges:B.edges,size:B.size(),direct,zs}}
 function flow(n,G,delta,forced=null){const s=G.size,t=n,L=s+1,M=1+G.edges.reduce((a,e)=>a+Math.max(0,e[2]),0)+delta.reduce((a,x)=>a+Math.abs(x),0),a=Array.from({length:L},()=>Array(L).fill(0));let offset=0;function add(u,v,w){if(u!==v)a[u][v]+=w}for(const [u,v,w] of G.edges)add(u,v,w<0?M:w);for(let p=0;p<n;p++){let x=delta[p];if(x<0){add(s,p,-x);offset+=x}else add(p,t,x);if(forced!==null){if(forced>>p&1)add(s,p,M);else add(p,t,M)}}let f=0;for(;;){let prev=Array(L).fill(-1),Q=[s];prev[s]=s;for(let i=0;i<Q.length&&prev[t]<0;i++)for(let v=0;v<L;v++)if(a[Q[i]][v]>0&&prev[v]<0){prev[v]=Q[i];Q.push(v)}if(prev[t]<0)break;let d=Infinity;for(let v=t;v!==s;v=prev[v])d=Math.min(d,a[prev[v]][v]);for(let v=t;v!==s;v=prev[v]){let u=prev[v];a[u][v]-=d;a[v][u]+=d}f+=d}let rs=Array.from({length:n+1},(_,i)=>{let q=[i===n?s:i],seen=new Set(q);for(let j=0;j<q.length;j++)for(let v=0;v<L;v++)if(a[q[j]][v]>0&&!seen.has(v)){seen.add(v);q.push(v)}return seen});return {v:f+offset,member:u=>{for(let p=0;p<=n;p++)if(p===n||(u>>p&1)){if(rs[p].has(t))return false;for(let q=0;q<n;q++)if(!(u>>q&1)&&rs[p].has(q))return false}return true}}}
 function check(n,c,ss){
 const N=1<<n, vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length);
 st.states++;st.referenceCuts+=N;if(Math.min(...vals)<0)return;st.ordinaryStates++;
 const {root,spare}=assign(c,ss);
 for(let r=0;r<=2;r++){
  const d=r+1,S=st.newR[r],low=Array.from({length:N},(_,u)=>u).filter(u=>vals[u]<=r);
  const col=Array.from({length:n},(_,p)=>low.map(u=>(u>>p)&1).join(""));
  const rep=Array(n).fill(-1), reps=[],by=new Map();
  for(let p=0;p<n;p++)if(col[p].includes("1")){if(!by.has(col[p])){by.set(col[p],p);reps.push(p)}rep[p]=by.get(col[p])}
  const implies=(p,q)=>low.every(u=>!(u>>p&1)||!!(u>>q&1));
  const match=Array(n).fill(-1);
  function aug(p,seen){for(const q of reps)if(p!==q&&implies(p,q)&&!seen.has(q)){seen.add(q);if(match[q]<0||aug(match[q],seen)){match[q]=p;return true}}return false}
  for(const p of reps)aug(p,new Set());
  const next=Array(n).fill(-1);for(const q of reps)if(match[q]>=0)next[match[q]]=q;
  const chains=[];for(const p of reps)if(match[p]<0){let a=[];for(let q=p;q>=0;q=next[q])a.push(q);chains.push(a)}
  const w=chains.length,m=reps.length;ck(chains.flat().length===m,"chain partition");
  const hard=[],aux=[],unary=Array(n).fill(0),terms=new Map(),inc=Array.from({length:n},()=>Array(w).fill(0));
  const hardset=new Set();function arc(p,q){if(p!==q){const key=p+","+q;if(!hardset.has(key)){hardset.add(key);hard.push([p,q,-1])}}}
  for(const ch of chains)for(let i=1;i<ch.length;i++)arc(ch[i-1],ch[i]);
  for(const p of reps)for(const ch of chains){const q=ch.find(q=>implies(p,q));if(q!==undefined)arc(p,q)}
  const posetArcs=hard.length;ck(posetArcs<=m*w,"hard bound");
  for(let p=0;p<n;p++){if(rep[p]<0)arc(p,n);else if(rep[p]!==p){arc(p,rep[p]);arc(rep[p],p);}}
  for(let p=0;p<n;p++)if(rep[p]>=0)unary[rep[p]]+=spare[p];
  for(let j=0;j<ss.length;j++){
   const p=rep[root[j]];if(p<0)continue;
   const support=bits(ss[j]).map(q=>rep[q]);
   if(support.includes(-1)){unary[p]++;continue}
   const rem=new Set(support.filter(q=>!implies(p,q)));
   let mask=0;
   for(let i=0;i<w;i++){const q=chains[i].find(q=>rem.has(q));if(q!==undefined){mask|=1<<q;inc[p][i]++}}
   if(mask){const key=p+","+mask;terms.set(key,(terms.get(key)||0)+1)}
  }
  let total=0;
  for(const p of reps){ck(unary[p]<=r,"live unary bound");for(let i=0;i<w;i++){ck(inc[p][i]<=r,"chain multiplicity bound");total+=inc[p][i];S.chainChecks++}}
  ck(total<=r*m*w,"total incidence");
  let size=n+1;for(const p of reps)if(unary[p])aux.push([p,n,unary[p]]);
  let compressedInc=0;
  for(const [key,weight] of terms){const [p,mask]=key.split(",").map(Number);let v=size++;aux.push([p,v,weight]);for(const q of bits(mask)){aux.push([v,q,-1]);compressedInc++}}
  const G={edges:hard.concat(aux),size};
  const W=weighted(n,ss,root,spare,d),oldG=factor(n,W.groups,W.a,1);
  S.oldEdges+=oldG.direct.length;S.newEdges+=G.edges.length;S.adaptiveEdges+=Math.min(oldG.direct.length,G.edges.length);S.strictStates+=Number(G.edges.length<oldG.direct.length);
  S.liveClasses+=m;S.width+=w;S.posetEdges+=posetArcs;S.rawInc+=total;S.compressedInc+=compressedInc;S.terms+=terms.size;
  const evals=[];
  for(let u=0;u<N;u++){const invalid=hard.some(([p,q])=>(u>>p&1)&&(q===n||!(u>>q&1)));
   let v=invalid?d:bits(u).reduce((s,p)=>s+unary[p],0);
   if(!invalid)for(const [key,weight] of terms){const [p,mask]=key.split(",").map(Number);if((u>>p&1)&&(mask&~u))v+=weight}
   if(!invalid){ck(v===vals[u],"closed exact");S.closedChecks++}
   ck(Math.min(d,v)===Math.min(d,vals[u]),"capped energy");S.cutChecks++;evals.push(v);
  }
  if(st.ordinaryStates%17===1){
   const p=st.states%n,q=(p+1)%n,delta=Array(n).fill(0);delta[p]=-Math.min(c[p],r);delta[q]=7;
   const truth=vals.map((v,u)=>v+bits(u).reduce((s,p)=>s+delta[p],0)),best=Math.min(...truth);
   const sol=flow(n,G,delta);ck(sol.v===best,"edited flow");S.flowChecks++;
   for(let u=0;u<N;u++){ck(sol.member(u)===(truth[u]===best),"edited projected member");S.memberChecks++}
  }
 }
 }
 for(const {n,m,c,N,M,A} of models){const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
 for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}st.originalSubsets++}
 function state(R,F){st.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;st.selectedQueries++;if((st.selectedQueries-1)%11===0){st.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(st.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
 state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}}
 ck(st.originalSubsets===376960&&st.residualStates===2920&&st.selectedQueries===11016&&st.sampledQueries===1002&&st.states===5010&&st.referenceCuts===211840&&st.ordinaryStates===4880,"frozen counters");

 return {models:st.models,originalSubsets:st.originalSubsets,residualStates:st.residualStates,selectedQueries:st.selectedQueries,sampledQueries:st.sampledQueries,states:st.states,referenceCuts:st.referenceCuts,ordinaryStates:st.ordinaryStates,radii:st.newR,mismatches:0};
}
console.log(JSON.stringify(replay(),null,2));
```

Actual output:
```json
{
  "models": 350,
  "originalSubsets": 376960,
  "residualStates": 2920,
  "selectedQueries": 11016,
  "sampledQueries": 1002,
  "states": 5010,
  "referenceCuts": 211840,
  "ordinaryStates": 4880,
  "radii": [
    {
      "r": 0,
      "oldEdges": 48591,
      "newEdges": 22085,
      "adaptiveEdges": 22085,
      "strictStates": 4149,
      "liveClasses": 504,
      "width": 437,
      "posetEdges": 70,
      "rawInc": 0,
      "compressedInc": 0,
      "terms": 0,
      "chainChecks": 517,
      "closedChecks": 5389,
      "cutChecks": 210788,
      "flowChecks": 288,
      "memberChecks": 12756
    },
    {
      "r": 1,
      "oldEdges": 46658,
      "newEdges": 22522,
      "adaptiveEdges": 22504,
      "strictStates": 4088,
      "liveClasses": 4064,
      "width": 3921,
      "posetEdges": 192,
      "rawInc": 294,
      "compressedInc": 294,
      "terms": 268,
      "chainChecks": 7139,
      "closedChecks": 10797,
      "cutChecks": 210788,
      "flowChecks": 288,
      "memberChecks": 12756
    },
    {
      "r": 2,
      "oldEdges": 48139,
      "newEdges": 24496,
      "adaptiveEdges": 24443,
      "strictStates": 3840,
      "liveClasses": 9253,
      "width": 9087,
      "posetEdges": 211,
      "rawInc": 1716,
      "compressedInc": 1612,
      "terms": 1230,
      "chainChecks": 24696,
      "closedChecks": 27097,
      "cutChecks": 210788,
      "flowChecks": 288,
      "memberChecks": 12756
    }
  ],
  "mismatches": 0
}
```

## 6. Next
Prove or refute a worst-case subquadratic positive-radius network bound on the remaining wide-poset instances; investigate how to represent weighted biclique or low-cut joint relation families without losing two or more simultaneously crossing branch units. Benchmark constrained-flow preprocessing and repeated-query amortization against GDR/GDS at larger input sizes. Do not re-prove GDS zero-radius bound or redo this replay merely to resume. Preserve original physical archive gap and unresolved native attribution.
