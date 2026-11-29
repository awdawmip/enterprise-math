# EC49GDL — Bounded signed-edit residual layers and disjoint crossing templates

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary integer Hall model only. Predecessor: ced1da0c8b76fcbb9cd0f50a351f66cba51bc759:research_notes/portable_direct/EC49GDK_HALL_MINIMUM_CUT_LATTICE.md (blob 4c5430c95a370c19bc26b8ade42b1632f127cc05). Preserve original generator, seed 20261128, sample order and capacity trajectory. BRC16943 archive not recovered; historical 25<=M14<=27, next physical structure 2046 unchanged.

## 1. Exact bounded horizon for signed capacity edits

Let P be finite nonempty, integer nonnegative capacities c, fixed labeled nonempty supports E_j; h(U)=c(U)-sum_j 1[E_j subset U], mu=min h over all U including empty. Let delta be a signed integer capacity edit with c+delta nonnegative. Write N(delta)=sum_p max(-delta_p,0), P(delta)=sum_p max(delta_p,0), beta=min{delta(U): h(U)=mu}. Then every minimizer of h+delta obeys

0 <= h(U)-mu <= R(delta):=beta+N(delta) <= P(delta)+N(delta).

Proof: an old minimizer with delta(U)=beta gives upper bound mu+beta for the new minimum; delta(U)>=-N(delta), so h(U)<=mu+beta+N(delta) at every new minimum. beta>=-N(delta) gives nonnegative R. For ordinary Hall, empty is an old minimizer, hence beta<=0 and R<=N(delta). Thus in this case retaining all original gap levels 0,...,r suffices to recover the exact new minimum, *all* minimizers and their multiplicities after any signed edit with total negative mass <=r, regardless of positive mass. If the observer asks only ordinary Hall legality, levels 0,...,r-1 suffice (a previously higher integer gap cannot become negative). For strict Hall, require checking nonempty cuts and the nonempty baseline separately; do not equate strict with ordinary. For arbitrary mu, the L1 edit budget suffices, and the sharper R can be computed using the old GDK lattice. This is a base-relative horizon; a succession of updates is covered by the net edit from that base while it remains in the stated budget, not arbitrary unbounded drift.

Sharpness for minimum family: take two ports p,q each of capacity r>=1, model A with r labels supported on {p,q}, model B with r-1. All nonempty cuts have gap >=r in both, so layers 0,...,r-1 are identical. Decreasing p by r is admissible in both; {p,q} becomes a zero cut only in A. Hence even exact truncated lower layers cannot generally reconstruct all new minimizers. For ordinary legality and r>=2, use r+1 vs r pair labels at capacities r,r: the first distinguishing gap is r-1 versus r; decreasing p by r produces a negative cut only in the former. For r=1 take capacity 1 and either one singleton or none; without retaining zero-layer info legality differs. No claim of minimum representation for other edit languages.

## 2. Weighted residual crossing templates

Use GDK's canonical Hall lift, any maximum s-t flow, and its positive residual digraph with aggregated parallel capacities w_e in positive integers. For any network cut X (s in X,t outside), its excess above minimum network cut equals sum of w_e over arcs leaving X. For fixed original U, the minimum lift is unique by GDJ, so min excess over lifts equals h(U)-mu. Noncanonical lifts can occur at positive excess; do NOT equate arbitrary lifted cut counts with original state counts.

For each subset J of positive residual arcs with w(J)<=r, remove J and impose inclusion of s and every tail of J, exclusion of t and every head of J. All forward-closed sets of the remaining digraph satisfying these pins are exactly the cuts whose set of outgoing positive residual arcs is J. Necessity and sufficiency follow arc by arc. Feasible iff the closure of the inclusion pins avoids the exclusion pins. The family is represented by its forced-in/out sets and free SCC DAG, using the GDK closure construction after deletion. These families are pairwise disjoint in the lifted domain. Projecting onto ports can overlap: the exact truncated original energy is the minimum w(J) over all compatible templates; membership of U is tested by adding included port pins U and excluded pins P\U. This gives a precise bounded observer factorization without deleting original labels or claiming a global state quotient.

At r=1, only the zero template and individual unit residual arcs can occur. A candidate arc e=(a,b) of weight 1 is feasible iff in R-e there is no path from {s,a} to {t,b}. In particular, an alternate path a->b rules it out. For r=2 the only additional cases are a single weight-2 arc or two distinct weight-1 arcs. For arbitrary r the candidate count is at most sum_{i=0}^r binom(m,i), m the number of positive residual arcs (integer weights are essential). Building each template by SCC/reachability costs O(V+m); can store just deletion/pins plus original graph and construct on demand. This is an exact fixed-r polynomial-size candidate description, NOT a bound polynomial jointly in r or an assured performance improvement over fresh min-cut.

## 3. Signed-edit optimizer and multiplicity correction

For each feasible J with w(J)<=R(delta), minimize delta(U) over its closure family. This is a minimum-weight closure problem: aggregate original port weights per SCC; auxiliary vertices carry zero weight; reduce to an ordinary s-t mincut with hard precedence edges (capacity greater than total absolute finite weights). Forced contributions are constants. The global edited optimum is min_J [mu+w(J)+min delta(U)]. The bound of section 1 ensures all true edited minimizers appear. Conversely every lifted candidate has base energy >=h(U), hence cannot produce a spurious smaller optimum. Every lifted global winner must be the unique canonical lift of its original U: replacing a noncanonical lift with the canonical one strictly reduces energy while leaving delta unchanged; that canonical winner lies inside the retained horizon. Consequently across globally winning templates, projected original U are disjoint and each is counted once. Within such a winning template, optimal closure cuts can be counted with the mincut lattice of its closure optimization, or the existing bounded-treewidth GDJ counting machinery when an appropriate decomposition is available. General poset counting remains nontrivial. No summing raw positive-layer projections or independent marginal counting.

The replay below tests projection via closure, not a separate optimized minimum-weight closure solver: for each template its feasible original port projections are enumerated, then exact edit optimization is compared to direct original cut enumeration. The general closure reduction and count argument are mathematical proofs, not measured performance. The code retains all residual arcs and label data. No native BRC operation is claimed.

## 4. Actual exact finite replay

Directly reuse GDK frozen generation/sampling/capacity sequence from the cited immutable source. For every state build the canonical network and compute independent Edmonds-Karp flow. Verify canonical cut gap for every port subset; generate all templates of cost at most 2 by enumerating zero/single/pair arc deletions and closure pins; recover truncated gap for every port set. For all admissible single +1,-1,-2 edits and all distinct two-port (-1,+1) and unordered (-1,-1) edits, compare budget, exact optimum, multiplicity and complete witness set against direct h+delta enumeration. The bitmask implementation is specific to the small frozen range, no general scalable timing claim. Positive-layer projection overlap counter counts port/state pairs occurring in more than one cost-1 template, illustrating why arbitrary layer counts require care.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,negativeStates:0,referenceCuts:0,residualGapChecks:0,templateCandidates:[0,0,0],feasibleTemplates:[0,0,0],projectedMembershipChecks:0,sublevelChecks:0,editQueries:0,editBoundChecks:0,editValueChecks:0,editMultiplicityChecks:0,editWitnessSetChecks:0,firstLayerProjectionOverlap:0,maxFeasibleTemplates:0,mismatches:0};
 function check(n,c,ss){
  const N=1<<n,pm=N-1,vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length),mu=Math.min(...vals);
  stats.states++;stats.referenceCuts+=N;if(mu<0)stats.negativeStates++;
  const unary=c.slice(),edges=[],aux=[];let v=n;
  for(const e of ss){const ps=bits(e),p=ps[0];unary[p]--;if(ps.length>1){let a=v++;unary.push(0);aux.push([a,e]);edges.push([p,a,1]);for(const q of ps)edges.push([a,q,-1])}}
  const s=v,t=v+1,V=v+2,B=1+unary.reduce((a,b)=>a+Math.abs(b),0)+aux.length;
  ck(V<31,"bitmask scope");const R=Array.from({length:V},()=>Array(V).fill(0));
  for(const [a,b,z] of edges)R[a][b]+=z<0?B:z;
  let offset=0;for(let i=0;i<v;i++){if(unary[i]<0){R[s][i]+=-unary[i];offset+=unary[i]}else R[i][t]+=unary[i]}
  let flow=0;while(true){const prev=Array(V).fill(-1),q=[s];prev[s]=s;for(let i=0;i<q.length&&prev[t]<0;i++)for(let j=0;j<V;j++)if(prev[j]<0&&R[q[i]][j]>0){prev[j]=q[i];q.push(j)}if(prev[t]<0)break;let f=Infinity;for(let j=t;j!==s;j=prev[j])f=Math.min(f,R[prev[j]][j]);for(let j=t;j!==s;j=prev[j]){R[prev[j]][j]-=f;R[j][prev[j]]+=f}flow+=f}
  ck(flow+offset===mu,"base energy");
  const arcs=[],adj=Array(V).fill(0);
  for(let i=0;i<V;i++)for(let j=0;j<V;j++)if(R[i][j]>0){arcs.push([i,j,R[i][j]]);adj[i]|=1<<j}
  for(let u=0;u<N;u++){let x=u|(1<<s);for(const [a,e] of aux)if((u&e)===e)x|=1<<a;
   let gap=0;for(const [a,b,w] of arcs)if((x>>a&1)&&!(x>>b&1))gap+=w;
   ck(gap===vals[u]-mu,"canonical residual gap");stats.residualGapChecks++}
  const observed=Array(N).fill(Infinity),templates=[],overlap=Array(N).fill(0);
  function template(ids,cost){
   stats.templateCandidates[cost]++;
   const aa=adj.slice();let A=1<<s,F=1<<t;
   for(const id of ids){const [a,b]=arcs[id];aa[a]&=~(1<<b);A|=1<<a;F|=1<<b}
   function close(x){let todo=x;while(todo){let b=todo&-todo;todo^=b;let i=31-Math.clz32(b),next=aa[i]&~x;x|=next;todo|=next}return x}
   const fixed=close(A);if(fixed&F)return;
   const reach=aa.map((_,i)=>close(1<<i)),us=[];
   for(let u=0;u<N;u++){let x=fixed;for(const p of bits(u))x|=reach[p];
    stats.projectedMembershipChecks++;if(x&(F|(pm^u)))continue;
    us.push(u);observed[u]=Math.min(observed[u],cost);if(cost===1)overlap[u]++}
   ck(us.length>0,"feasible template projection");
   templates.push({cost,us});stats.feasibleTemplates[cost]++;
  }
  template([],0);const unit=[],double=[];
  arcs.forEach((a,i)=>{if(a[2]===1)unit.push(i);if(a[2]===2)double.push(i)});
  for(const i of unit)template([i],1);
  for(const i of double)template([i],2);
  for(let i=0;i<unit.length;i++)for(let j=i+1;j<unit.length;j++)template([unit[i],unit[j]],2);
  stats.maxFeasibleTemplates=Math.max(stats.maxFeasibleTemplates,templates.length);
  for(let u=0;u<N;u++){ck(observed[u]===(vals[u]-mu<=2?vals[u]-mu:Infinity),"exact truncated energy");stats.sublevelChecks++;if(overlap[u]>1)stats.firstLayerProjectionOverlap++}
  const edits=[];function edit(p,x,q=-1,y=0){let d=Array(n).fill(0);d[p]+=x;if(q>=0)d[q]+=y;if(d.some((a,i)=>c[i]+a<0))return;edits.push(d)}
  for(let p=0;p<n;p++){edit(p,1);edit(p,-1);edit(p,-2);for(let q=0;q<n;q++)if(p!==q){edit(p,-1,q,1);if(p<q)edit(p,-1,q,-1)}}
  for(const d of edits){const dv=Array.from({length:N},(_,u)=>bits(u).reduce((a,p)=>a+d[p],0)),truth=vals.map((a,u)=>a+dv[u]),best=Math.min(...truth),opts=truth.map((a,u)=>a===best?u:-1).filter(u=>u>=0);
   const beta=Math.min(...dv.filter((_,u)=>vals[u]===mu)),neg=d.reduce((a,b)=>a+Math.max(-b,0),0),budget=beta+neg;
   ck(budget>=0&&budget<=2&&opts.every(u=>vals[u]-mu<=budget),"sharp budget");stats.editBoundChecks++;
   let got=Infinity,ws=[];
   for(const {cost,us} of templates)if(cost<=budget){for(const u of us){const z=mu+cost+dv[u];if(z<got){got=z;ws=[u]}else if(z===got)ws.push(u)}}
   stats.editQueries++;ck(got===best,"edited value");stats.editValueChecks++;ck(ws.length===opts.length,"edited multiplicity");stats.editMultiplicityChecks++;ws.sort((a,b)=>a-b);ck(JSON.stringify(ws)===JSON.stringify(opts),"edited witness family");stats.editWitnessSetChecks++;
  }
 }
 for(const {n,m,c,N,M,A} of models){
  const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
  for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
  for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
  function state(R,F){stats.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;stats.selectedQueries++;if((stats.selectedQueries-1)%11===0){stats.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(stats.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
  state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}
 }
 ck(stats.originalSubsets===376960&&stats.residualStates===2920&&stats.selectedQueries===11016&&stats.sampledQueries===1002&&stats.states===5010&&stats.referenceCuts===211840,"frozen replay counters");
 return stats;
}
console.log(JSON.stringify(replay()));
```

Actual output:

```json
{"models":350,"originalSubsets":376960,"residualStates":2920,"selectedQueries":11016,"sampledQueries":1002,"states":5010,"negativeStates":130,"referenceCuts":211840,"residualGapChecks":211840,"templateCandidates":[5010,16782,40054],"feasibleTemplates":[5010,3913,7506],"projectedMembershipChecks":831864,"sublevelChecks":211840,"editQueries":207424,"editBoundChecks":207424,"editValueChecks":207424,"editMultiplicityChecks":207424,"editWitnessSetChecks":207424,"firstLayerProjectionOverlap":100,"maxFeasibleTemplates":31,"mismatches":0}
```

## 5. Control, provenance and next

Global read snapshot 1c3394f96e64784866715fba31a24e3d761c6749; current EM source 441485727d4f6b3c9935870d97ba7eeeb396c36c. Read P000 V4/V5, ACTIVE worldview, companion relation constraints, informed TASK entry and portable protocol. Exact topic read r4-20261129-0831Z-ec49as-topic-read SUCCEEDED: NO_CANONICAL_PUBLICATION_DIRECTORY at 441485727d4f6b3c9935870d97ba7eeeb396c36c, native_operational_view_evaluated=false, execution_authorized=false. Own private identity not established; no live owner projection, shared CLAIM, replacement identity, Result or Review. Independent portable continuation only. Activity association and canonical integration pending. Next: implement the actual minimum-weight closure optimization per feasible template, measure candidate/feasible template reduction on larger bounded-width inputs, and test whether first-layer templates can be batched via directed dominator/bridge structures instead of one traversal per unit arc. Preserve frozen source and original relation carrier.
