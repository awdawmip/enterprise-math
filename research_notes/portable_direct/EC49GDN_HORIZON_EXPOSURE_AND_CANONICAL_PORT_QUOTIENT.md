# EC49GDN — Exact bounded-horizon exposure and canonical port quotient

2026-11-29. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / NOT_REVIEWED. Auxiliary integer Hall model, not native BRC arithmetic. Exact predecessor 1952fce9cb10c9942abcc58e3c6e04417562f255:research_notes/portable_direct/EC49GDM_SINGLE_CUT_HORIZON_QUOTIENT.md (blob d3efaf2a8ba8597e5a1d092ed6ad9fbe8538269e). Frozen generator, seed 20261128, original sampling and capacity trajectory unchanged. BRC16943 original archive not recovered; historical 25<=M14<=27 and next physical structure 2046 unchanged.

## 1. Every low-energy port cut is observable, not merely a sufficient candidate

Let P be a finite set of ports, c nonnegative integral capacities, E_j nonempty supports of distinct labels (repetition allowed), h(U)=sum_{p in U} c_p - #{j:E_j subset U}. Assume ordinary Hall feasibility, i.e. h(V)>=0 for every V, so h(empty)=0 is a global minimum. For integer r>=0, let admissible net edits d be integral, c+d>=0 coordinatewise, with negative mass N(d)=sum max(-d_p,0)<=r, no upper bound on positive edits. Observer returns minimum and entire minimizing family of h+d. Claim:

Union over admissible d of Argmin(h+d) = L_r={U:h(U)<=r}.

Necessity: empty remains zero, so if U is a minimizer then h(U)+d(U)<=0, whence h(U)<=N(d)<=r.

Sufficiency, stronger exact exposure cost: fix U with h(U)=b. The subproblem consisting of labels wholly supported inside U has a feasible integral assignment to capacity slots in U, by capacitated Hall (for any family of labels, its union V subset U has enough slots because h(V)>=0). Let l_p be the occupied slots at p in this assignment. Set d_p=l_p-c_p on U and d_p=b+1 outside U. The negative mass is c(U)-number of internal labels=b exactly. All capacities after edit are nonnegative. For V subset U, every label wholly supported in V is assigned inside V, hence h(V)+d(V)>=0. At U equality holds. For V not subset U, original h(V)>=0 and d(V)>=b+1-b=1. Thus ordinary Hall remains feasible and U is a zero cut, with no minimizer using an outside port. Empty also minimizes. This constructs an edit with exactly b negative units, and necessity proves b is the least possible negative mass that makes U a minimizer. Empty works with b=0. Positive edits can even be bounded individually by r+1. This is a witness for every original port set in L_r, not an assertion about every noncanonical auxiliary lift.

Consequence: for models on the same P and fixed base capacities c, the truncated port function h_r(U)=min(h(U),r+1) is an exact and necessary invariant of the declared minimum-and-full-family edit observer. Sufficiency follows directly from the empty competitor: h>r and its clipped counterpart both remain strictly positive under all allowed edits; below or at r costs coincide. Necessity follows from recovering h_r(U) as the least negative mass of an edit exposing U, with r+1 if no such edit exists. Therefore observational equivalence iff truncated functions agree. This is minimality in the information/equivalence sense, not a minimum-bit or minimum-edge claim. It is specific to ordinary Hall and the allowed positive edits. The same exposure theorem is false with negative-only edits: c=(1,1), two labels supported on both ports, U={p}; h(U)=1 and any negative-only edit exposing U would need remove 1 at p, but then the full set has energy -1 while U has 0 (additional reductions cannot repair this). No extension to negative base minima claimed.

## 2. Canonical maximal safe port merging and forced exclusion

Define lambda(p,q)=min{h(U):p in U,q not in U} for distinct original ports; add a dummy always-out port t and define lambda(p,t)=min{h(U):p in U}. For all r, the relation p implies q in every possible future optimal port set iff lambda(p,q)>r; p always out iff lambda(p,t)>r. For distinct ports p,q equality of membership in every future optimal set iff both directed separations exceed r. Add t to the equivalence relation for forced-out ports. The equivalence classes are exactly the equal columns of the binary incidence table of L_r (t is the all-zero column). Thus this is the unique coarsest port partition allowing lossless original optimal-set recovery by constant membership on each class. Distinct classes have an explicit admissible edit and minimizing set separating them, by section 1. The result is independent of root assignments, base flow and auxiliary graph. It only minimizes port-identification partitions, not arbitrary encoded representations or number of auxiliary nodes. Pair implications alone do not encode the full weighted sublevel function.

Compute lambda on the GDM full base residual graph R by a constrained s-t minimum cut: add a sufficiently large capacity s->p and q->t (omit latter for q=t). Minimum is lambda since minimizing over lifts recovers h(U) at mu=0. A finite safe forcing capacity is 1+sum of all base residual capacities: a cut respecting both pins exists and costs at most that sum. The same threshold tests may use GDM's capped quotient since every original cut of gap <=r survives exactly, and all others cost >=r+1; inconsistent pins in one contracted class have no such cut. Obtain all pair tests using at most |P|^2 constrained maxflows (|P|(|P|-1) ordered pairs plus |P| singleton tests), plus polynomial class construction. This is a more expensive preprocessing route than GDM's linear high-arc SCC rule; no speedup is implied. Contracting the newly identified port classes and merging forced-out ports into t on the residual graph preserves all edited winners: every winner satisfies the class equalities, so restriction cannot discard an optimum or introduce a false one. Sum arcs and signed edit weights by class and retain original port map; original labels remain for expanded horizons. No claim about auxiliary-only equivalence or complete graph minimality.

Strict example: two ports p,q with capacities (2,2) and three distinct labels with support {p,q}. h(empty)=0,h(p)=h(q)=2,h(pq)=1. At r=1 the exact partition is {p,q} and {t}. In the canonical lift rooted at p, unary weights (-1,2), three root->aux unit edges and hard aux->p,q edges. A base flow of one unit along s->p->a1->q->t exhausts source capacity. All outgoing residual arcs of p and q have capacity at most 1. Neither port can reach t or the other by high arcs >=2. GDM retains three projected classes p,q,t; exact port partition retains two. Both ports remain jointly observable, e.g. decrease p by one unit, yielding zero on {p,q}. This is a strict improvement in the safe port-identification relation, not a runtime comparison.

## 3. Frozen exact finite replay

The following script preserves the exact GDM model generator, sample and capacity trajectory. It skips the 130 negative-base states for the new theorem. Independent enumeration computes h, all low-layer sets and pair separation minima. Integral slot matching constructs the minimum-negative-mass exposure witness and checks every cut of the edited instance. Independent Edmonds–Karp constrained flows check exact separation minima. The high-arc comparator uses GDM's residual graph and threshold reachability, restricted to original ports plus the out sentinel. Counts of classes include that sentinel but exclude the always-in source and auxiliary-only classes; do not read these as total quotient graph sizes. Counts are cumulative over each radius and ordinary Hall state. A separate explicit strict example is checked and reported separately. Integer Number arithmetic is exact on this small frozen range; no native BRC arithmetic, runtime or physical memory benchmark. The proof supplies the general statement, the replay checks the implementation on its actual finite scope.

```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let k=0;for(;x;x&=x-1)k++;return k};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const stats={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,ordinaryStates:0,negativeStatesSkipped:0,exposureWitnesses:0,exposureAllCutChecks:0,constrainedFlowChecks:0,forcedOutThresholdChecks:0,implicationChecks:0,radii:[0,1,2].map(r=>({r,states:0,sublevelSets:0,gdmPortClasses:0,exactPortClasses:0,strictlyImprovedStates:0})),counterexample:null,mismatches:0};
 const matrix=n=>Array.from({length:n},()=>Array(n).fill(0));
 function flow(R,s,t){let f=0,V=R.length;while(true){const prev=Array(V).fill(-1),q=[s];prev[s]=s;for(let i=0;i<q.length&&prev[t]<0;i++)for(let j=0;j<V;j++)if(prev[j]<0&&R[q[i]][j]>0){prev[j]=q[i];q.push(j)}if(prev[t]<0)return f;let d=Infinity;for(let j=t;j!==s;j=prev[j])d=Math.min(d,R[prev[j]][j]);for(let j=t;j!==s;j=prev[j]){R[prev[j]][j]-=d;R[j][prev[j]]+=d}f+=d}}
 function reach(R,p,r){let a=new Set([p]),q=[p];for(let i=0;i<q.length;i++)for(let j=0;j<R.length;j++)if(R[q[i]][j]>r&&!a.has(j)){a.add(j);q.push(j)}return a}
 function match(c,ss,u){
  const slots=[];for(const p of bits(u))for(let k=0;k<c[p];k++)slots.push(p);
  const labels=ss.filter(e=>(u&e)===e),own=Array(slots.length).fill(-1);
  function aug(j,seen){for(let i=0;i<slots.length;i++)if(!seen[i]&&(labels[j]>>slots[i]&1)){seen[i]=true;if(own[i]<0||aug(own[i],seen)){own[i]=j;return true}}return false}
  for(let j=0;j<labels.length;j++)ck(aug(j,Array(slots.length).fill(false)),"Hall matching");
  const d=Array(c.length).fill(0);for(let i=0;i<slots.length;i++)if(own[i]<0)d[slots[i]]--;
  return d;
 }
 function check(n,c,ss,supplement=false){
  const N=1<<n,vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length),mu=Math.min(...vals);
  if(!supplement){stats.states++;stats.referenceCuts+=N;if(mu<0){stats.negativeStatesSkipped++;return}stats.ordinaryStates++}else ck(mu===0,"supplement legal");
  const unary=c.slice(),edges=[],aux=[];let v=n;
  for(const e of ss){const ps=bits(e),p=ps[0];unary[p]--;if(ps.length>1){let a=v++;unary.push(0);aux.push([a,e]);edges.push([p,a,1]);for(const q of ps)edges.push([a,q,-1])}}
  const s=v,t=v+1,V=v+2,B=1+unary.reduce((a,b)=>a+Math.abs(b),0)+aux.length;
  const R=matrix(V);for(const [a,b,z] of edges)R[a][b]+=z<0?B:z;
  let off=0;for(let i=0;i<v;i++){if(unary[i]<0){R[s][i]+=-unary[i];off+=unary[i]}else R[i][t]+=unary[i]}
  ck(flow(R,s,t)+off===0,"base min");
  const force=1+R.flat().reduce((a,b)=>a+b,0);
  function sep(p,q){const Q=R.map(row=>row.slice());Q[s][p]+=force;if(q!==t)Q[q][t]+=force;return flow(Q,s,t)}
  const D=Array.from({length:n},()=>Array(n+1).fill(Infinity));
  for(let p=0;p<n;p++)for(let q=0;q<=n;q++)if(p!==q){
    let x=Infinity;for(let u=0;u<N;u++)if((u>>p&1)&&!(q<n&&(u>>q&1)))x=Math.min(x,vals[u]);
    D[p][q]=sep(p,q===n?t:q);ck(D[p][q]===x,"separation flow");if(!supplement)stats.constrainedFlowChecks++;
  }
  for(let u=0;u<N;u++)if(vals[u]<=2){
   const d=match(c,ss,u);let neg=0;for(let p=0;p<n;p++){ck(c[p]+d[p]>=0,"nonnegative c");neg-=d[p];if(!(u>>p&1))d[p]=vals[u]+1}
   ck(neg===vals[u],"minimum exposure cost");
   for(let z=0;z<N;z++){const f=vals[z]+bits(z).reduce((a,p)=>a+d[p],0);ck(f>=0,"exposure all cuts");if(z===u)ck(f===0,"exposure target");if(!supplement)stats.exposureAllCutChecks++}
   if(!supplement)stats.exposureWitnesses++;
  }
  for(let r=0;r<=2;r++){
   const sub=vals.map((x,u)=>x<=r?u:-1).filter(x=>x>=0);
   const exact=Array.from({length:n+1},(_,p)=>sub.map(u=>p===n?0:(u>>p&1)).join(""));
   const hi=Array.from({length:n+1},(_,p)=>reach(R,p===n?t:p,r));
   const old=Array.from({length:n+1},(_,p)=>{const x=p===n?t:p;if(hi[p].has(t))return "out";let k=x;for(let q=0;q<n;q++)if(hi[p].has(q)&&hi[q].has(x))k=Math.min(k,q);return String(k)});
   for(let p=0;p<n;p++){ck((D[p][n]>r)===sub.every(u=>!(u>>p&1)),"forced-out");if(!supplement)stats.forcedOutThresholdChecks++;
    for(let q=0;q<n;q++)if(q!==p){ck((D[p][q]>r)===sub.every(u=>!(u>>p&1)||(u>>q&1)),"implication");if(!supplement)stats.implicationChecks++}}
   for(let p=0;p<=n;p++)for(let q=0;q<=n;q++)if(old[p]===old[q])ck(exact[p]===exact[q],"GDM refinement");
   const a=new Set(old).size,b=new Set(exact).size;ck(b<=a,"coarsening");
   if(supplement&&r===1){ck(a===3&&b===2,"strict example");stats.counterexample={c,ss,values:vals,r,oldClasses:a,exactClasses:b,separation:[D[0][1],D[1][0]]}}
   if(!supplement){let z=stats.radii[r];z.states++;z.sublevelSets+=sub.length;z.gdmPortClasses+=a;z.exactPortClasses+=b;if(b<a)z.strictlyImprovedStates++}
  }
 }
 for(const {n,m,c,N,M,A} of models){
  const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);
  for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}
  for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}stats.originalSubsets++}
  function state(R,F){stats.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;stats.selectedQueries++;if((stats.selectedQueries-1)%11===0){stats.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(stats.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
  state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}
 }
 check(2,[2,2],[3,3,3],true);
 ck(stats.originalSubsets===376960&&stats.residualStates===2920&&stats.selectedQueries===11016&&stats.sampledQueries===1002&&stats.states===5010&&stats.referenceCuts===211840&&stats.ordinaryStates===4880,"frozen replay counters");return stats;
}
console.log(JSON.stringify(replay()));
```

Actual output:
```json
{"models":350,"originalSubsets":376960,"residualStates":2920,"selectedQueries":11016,"sampledQueries":1002,"states":5010,"referenceCuts":211840,"ordinaryStates":4880,"negativeStatesSkipped":130,"exposureWitnesses":16580,"exposureAllCutChecks":860148,"constrainedFlowChecks":116846,"forcedOutThresholdChecks":67446,"implicationChecks":283092,"radii":[{"r":0,"states":4880,"sublevelSets":5389,"gdmPortClasses":5384,"exactPortClasses":5384,"strictlyImprovedStates":0},{"r":1,"states":4880,"sublevelSets":9354,"gdmPortClasses":11710,"exactPortClasses":8944,"strictlyImprovedStates":2212},{"r":2,"states":4880,"sublevelSets":16580,"gdmPortClasses":16573,"exactPortClasses":14133,"strictlyImprovedStates":2031}],"counterexample":{"c":[2,2],"ss":[3,3,3],"values":[0,2,2,1],"r":1,"oldClasses":3,"exactClasses":2,"separation":[2,2]},"mismatches":0}
```

## 4. Control and continuation

Global canonical entries verified at 1e55152050e2bbeb9c25a3939c3c2c8b833abb7e; current EM normative Source b6b574b173e5e31be9f9228a8b88184eaf4b6333. Read P000 V4/V5, ACTIVE worldview, joint relation, Heartbeat and residual constraints, informed TASK and portable protocol. Gateway em_status succeeded. Exact request r4-20261129-1027Z-ec49as-topic-read SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY at b6b574b173e5e31be9f9228a8b88184eaf4b6333; native_operational_view_evaluated=false, execution_authorized=false. Own private identity not established, no shared CLAIM, replacement identity, Result, Review or owner projection. Independent portable research only; activity association and canonical integration pending. Next: construct a compact weighted representation of h_r beyond pair merging, and test whether multi-terminal separation preprocessing can be amortized; compare total costs and treewidth on larger instances. GDM graph quotient remains useful where cheaper.
