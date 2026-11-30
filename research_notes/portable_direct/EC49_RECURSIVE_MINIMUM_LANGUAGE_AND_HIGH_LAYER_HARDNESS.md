# EC49 — Recursive minimum languages and the parameterized obstruction to isolated high-layer verification

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut observer, not native physical attribution. Informed portable TASK research; no verified own research session or shared CLAIM. Exact predecessor read: 5d84953f41d27c79d726d64f57d67bfa52f71e84:research_notes/portable_direct/EC49_RESIDUAL_IMPLICATION_CELLS_FIXED_RADIUS_XP.md (blob f616536ca747dba5852a60ec9375e4850ff18367). Frozen seed 20261128, 350 models, 1002 positions and trajectories retained without replay. Historical native frontier 25<=M14<=27, next 2046; no new native BRC operation.

Normative snapshots: global main 73233408230925203187ad1dd1677c99c6a62f1f, bootstrap/manual blobs verified at the same immutable snapshot; global P000 V4, ACTIVE worldview, role and informed research entries, math/output/code/journal/activity rules. EM main ed4ae384c181f816b566f164c97df9b839f50a3b, continuation and portable protocols, Source P000 V5, joint observer and heartbeat/residual contracts, research method. Original owner query r4-20261130-2032Z-leased SUCCEEDED; fixed projection 2026-11-30T20:33:22.435571Z, completed 20:34:39.880958Z, 552 total, no LEASED rows. Exact topic r4-20261130-2032Z-ec49 SUCCEEDED / NO_CANONICAL_PUBLICATION_DIRECTORY at 20:32:44.201313Z, pinned Source above. Read-only authenticated Sites client, no own session capability established. No shared mutation; Activity association and canonical integration pending.

## 1. A smaller width-free XP algorithm: recursive minimum-language subtraction

Use the predecessor's definitions: H with nonnegative integral capacities, C with nonnegative rational capacities, arbitrary independent hidden vertices, common free terminals P (p=|P|), fixed source/sink. h(U), K(U) are projected cut minima minus their respective unconstrained cut baselines. T_r retains values <= integer r and maps larger values to TOP. Normalize each network once using its exact maximum flow. Scale candidate by positive common denominator D (product of input denominators suffices), so comparison uses integer D*h versus scaled K. Do not renormalize when imposing constraints.

Theorem A. Complete fidelity is decidable in O((p+2)^(2 min(r,p)) poly(L)) time for binary input length L, with witness extraction on failure. More precisely each recursion node uses two constrained exact mincuts, projected reachability and implication entailment, and branches at most (p+2)^2 times. For r=0 there is only the root. The polynomial factor has degree independent of r, and no treewidth bound. This replaces the previous crossing-set times flow-pin witness enumeration and does not require any separate high-layer test.

Proof. A cell is a nonempty family of all terminal assignments obeying a fixed set of pins. Start with no pins. Compute a=min_{U in cell} h(U), b=min_{U in cell} K(U), using fixed baselines. The constrained mincut uses hard arcs of capacity 1+sum of normalized finite residual capacities (or their scaled candidate units); feasible pins give a cut below that capacity. If a,b>r, all observations agree on the cell. If a!=b and min(a,b)<=r, an assignment attaining the smaller minimum is a witness, since its other value is at least the larger minimum. If a=b=j<=r, compute projected minimizer languages A={U in cell:h(U)=j}, B={U in cell:K(U)=j}. By predecessor section 3, each is an exact directed implication language: restrict constrained residual reachability to the terminals and fixed s,t. A feasible language entails u->v iff s reaches v OR u reaches t OR u reaches v. (The latter includes reflexive reachability.) Compare both entailments; if one fails, take the reachability closure of s and u in the other language, giving a minimizing port assignment violating the failed implication. Its other energy is strictly larger than j, hence it is a true truncated mismatch even if the larger value exceeds r.

If A=B, the common minimizer family is already verified. When j=r, all other assignments have both costs >r, so the whole cell is verified. Otherwise the complement of A within the cell is exactly the union of pin subcells obtained by violating one projected implication u->v, i.e. add pins u=1,v=0. Discard contradictory pins and tautological implications. Each surviving subcell is nonempty, and excludes the complete common minimizer language. Thus its reference minimum is strictly greater than j; because H has integer capacities, the new minimum is at least j+1. Each surviving subcell also fixes at least one previously unfixed free terminal: otherwise every assignment of the parent would violate the implication, contradicting the nonempty minimizing language. Recursively verify these subcells; overlap is harmless. Induction proves necessity and sufficiency, and every rejection yields a port witness. Pin cells depend only on their pin vectors, so caching a successfully explored cell is safe. In a depth-first short-circuit implementation, a cached cell cannot be an ancestor because pins strictly progress; a previously failed cell would already terminate the search.

The root has a=b=0. Along a nonterminal branch, the integer reference minimum increases at least one and a new terminal is fixed. Depth <=min(r,p), because if the next minimum exceeds r it terminates or yields a mismatch, and the parent with a=b=r already terminates. With branching bound (p+2)^2 the geometric sum is at most 2(p+2)^(2 min(r,p)). Exact flow and hard capacity construction use polynomial bit lengths; each node requires polynomial time. For r>=1 one may use an equivalent smaller implication basis (SCC cycles, transitive reduction of condensation, and fixed-bit constraints), but no universal smaller branching bound is asserted. The code below uses all projected implications and deduplicates pin vectors.

A useful consequence is that for r=1 there are at most 1+(p+2)^2 cells and two flows per cell plus normalization. The previous algorithm had separate high witnesses of size p^4 and crossing*pin terms. This is a bound on oracle calls, not a claim of FPT(r). Joint relations are preserved by exact implication projection and by the complete complement cover, not by independent marginals.

## 2. An obstruction: the isolated high-layer subproblem is W[1]-hard

Define HIGH-VIOLATION(k): does there exist U with h(U)>=k and K(U)<=k-1? This is precisely the isolated high-layer rejection subproblem in the preceding algorithm at r=k-1, without assuming low-layer fidelity. It is W[1]-hard parameterized by k, even for integral candidates, no hidden vertices, a unit reference matching and an acyclic bipartite candidate. Standard source for parameterized Clique W[1]-completeness: MIT 6.5440 parameterized complexity lecture, https://courses.csail.mit.edu/6.5440/fall23/lectures/ ; see also Fountoulakis, Friedrich, Hermelin, On the Average-case Complexity of Parameterized Clique, https://arxiv.org/abs/1410.6400 . These sources supply the standard complexity fact only; the reduction here is supplied in full.

Proof. For an arbitrary simple graph G=(V,E), introduce two distinct free terminals x_i,y_i for every vertex i. Fixed s,t are isolated. H contains arc x_i->y_i of capacity 1 for each i. For every unordered nonedge {i,j} with i!=j, C contains x_i->y_j and x_j->y_i, each of capacity k. Both baselines are zero (take all free terminals outside). Then h(U)=|S(U)| with S(U)={i:x_i in U,y_i notin U}; K(U)<=k-1 iff K(U)=0. If K(U)=0 and i,j in S(U), they cannot be a nonedge: x_i->y_j would cross. Thus S(U) is a clique. Conversely, for any clique S, set exactly x_i in U for i in S and exactly y_j in U for j outside S. The candidate has no crossing arc and h(U)=|S|. Hence HIGH-VIOLATION(k) iff G has a clique of size k. Graph size O(|V|^2), parameter unchanged, capacities encoded in O(log k) bits. For k>=2 the radius r=k-1 is positive; restricting to k>=2 does not affect W[1]-hardness. Therefore the isolated high-layer query is not FPT unless FPT=W[1]. Under the standard ETH consequence for Clique, no f(k) n^{o(k)} algorithm for the isolated query in vertex-count parameter n (MIT 6.890 https://courses.csail.mit.edu/6.890/fall14/lectures/L14.html); construction has 2n+2 vertices and O(n^2) input length.

Crucial scope: the reduction does NOT give W[1]-hardness for nonfidelity of the complete problem, nor for HIGH-VIOLATION promised agreement at all h<=k-1. Indeed for every nonempty G and k>=2 choose a singleton clique; h=1, K=0, already a low-layer violation. Complete verifier rejects such instances before the hard subproblem is needed. This is why the recursive simultaneous algorithm above is a useful change of route rather than attempting an unconditional FPT high-layer oracle.

## 3. Exact compatibility graph for the zero-candidate, fully observed reference

Theorem B. When H has no hidden vertices and K=0 is the target candidate language (C may have arbitrary hidden vertices), deciding exists U with h(U)>=k and K(U)=0 is W[1]-complete, parameter k. This also gives a joint relation coordinate for this restricted optimization.

Normalize H and C by separate exact maximum flows. Each positive reference residual arc e=(u,v) has integer weight c_e. In the projected candidate zero language Q, call e feasible when Q admits u=1,v=0. Build a graph whose vertices are feasible arcs; put an edge between distinct e,f iff their joint crossing pins are feasible in Q. For any chosen set of arcs, feasibility of all their crossing pins is equivalent to pairwise feasibility, because inconsistency of positive and negative pins in a feasible implication system is witnessed by a path from s or one pinned positive vertex to t or one pinned negative vertex. Such an inconsistency already occurs for one or two arcs (include fixed constants). Thus any clique can be simultaneously crossed and any simultaneous crossing set is a clique. Exact identity: max_{K=0} h equals maximum weighted clique value in this graph. For the threshold k, replace each vertex e by min(c_e,k) mutually adjacent unit copies, and replace each original edge by a complete join between its copies. Then a k-clique in the copy graph exists iff the weighted clique threshold k is achievable. Construction is polynomial times a function of k; membership in W[1] follows from parameterized Clique. Hardness follows from section 2, since its candidate condition is exactly zero. No hidden reference case is essential for this proof: when H has hidden vertices, a chosen crossing raw cut does not certify a projected minimum lower bound; use the predecessor's flow witnesses instead.

## 4. Actual exact supplementary computation

The JS code below was executed in the tool runtime, with exact BigInt flows and denominator D=10^35+19. It generated 150 small pairs (1–5 terminals, up to 2 independent hidden vertices per network), deterministic seed 0x49120330, candidate copies, +1/D perturbations and independent rational networks; all r=0,1,2,3 compared against independent raw-cut enumeration, every visited cell's minima and both minimizing languages checked on every consistent port assignment. All returned mismatch witnesses checked independently. Four larger unary-network tests (32,64 terminals, r=1) use the analytic construction, no exponential enumeration. The hard-layer reduction was independently checked for every labelled simple graph on 1..5 vertices, all port cut patterns, and every k=1..n; this is a finite supplement, not the basis of the general reductions.

Actual output:
```json
{
  "models": 150,
  "radii": 600,
  "pass": 336,
  "fail": 264,
  "rawCuts": 9164,
  "flowCalls": 7842,
  "recursiveCells": 3317,
  "memoHits": 1026,
  "branchEdges": 3739,
  "languageChecks": 135443,
  "witnessChecks": 266,
  "cellAuditChecks": 42778,
  "maxDepth": 3,
  "large": [
    {
      "p": 32,
      "perturb": false,
      "cells": 33,
      "flows": 68
    },
    {
      "p": 32,
      "perturb": true,
      "cells": 33,
      "flows": 68
    },
    {
      "p": 64,
      "perturb": false,
      "cells": 65,
      "flows": 132
    },
    {
      "p": 64,
      "perturb": true,
      "cells": 65,
      "flows": 132
    }
  ],
  "cliqueGraphs": 1099,
  "cliqueCutStates": 1065508,
  "cliqueThresholdChecks": 5405
}
```

Executable standalone evidence (Node.js compatible):
```javascript
function experiment(){
 const D=10n**35n+19n; let seed=0x49120330;
 const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
 const check=(b,m)=>{if(!b)throw Error(m)};
 const stats={models:0,radii:0,pass:0,fail:0,rawCuts:0,flowCalls:0,recursiveCells:0,memoHits:0,branchEdges:0,languageChecks:0,witnessChecks:0,cellAuditChecks:0,maxDepth:0,large:[],cliqueGraphs:0,cliqueCutStates:0,cliqueThresholdChecks:0};
 function flow(n,E){
  stats.flowCalls++; const a=Array.from({length:n},()=>Array(n).fill(0n));
  for(const [u,v,c] of E)if(u!==v)a[u][v]+=c;
  let value=0n;
  while(true){
   let par=Array(n).fill(-1),q=[0];par[0]=0;
   for(let i=0;i<q.length&&par[1]<0;i++)for(let v=0;v<n;v++)if(par[v]<0&&a[q[i]][v]>0n){par[v]=q[i];q.push(v)}
   if(par[1]<0)break;
   let d=null;for(let v=1;v!==0;v=par[v]){let c=a[par[v]][v];d=d===null||c<d?c:d}
   for(let v=1;v!==0;v=par[v]){a[par[v]][v]-=d;a[v][par[v]]+=d} value+=d;
  }
  const arcs=a.flatMap((row,u)=>row.flatMap((c,v)=>u!==v&&c>0n?[[u,v,c]]:[]));
  return {value,arcs};
 }
 function closure(n,E,T){
  const adj=Array.from({length:n},()=>[]);for(const [u,v] of E)adj[u].push(v);
  return T.map(u=>{let seen=Array(n).fill(false),q=[u];seen[u]=true;for(let i=0;i<q.length;i++)for(const v of adj[q[i]])if(!seen[v]){seen[v]=true;q.push(v)}return T.map(v=>seen[v])});
 }
 function verify(nH,H,nC,C,p,r,audit){
  const T=Array.from({length:p+2},(_,i)=>i),R=BigInt(r), RH=flow(nH,H).arcs, RC=flow(nC,C).arcs;
  const big=E=>1n+E.reduce((z,e)=>z+e[2],0n),mh=big(RH),mc=big(RC);
  const fixed=(n,E,M,b)=>flow(n,[...E,...b.flatMap((v,i)=>v<0?[]:[v===1?[0,i+2,M]:[i+2,1,M]])]);
  const entail=(Q,u,v)=>Q[0][v]||Q[u][1]||Q[u][v];
  const witness=(Q,u=0)=>T.slice(2).map(v=>Q[0][v]||Q[u][v]?1:0);
  const memo=new Set();
  function rec(b,depth){
   const key=b.join(",");if(memo.has(key)){stats.memoHits++;return null}memo.add(key);
   stats.recursiveCells++;stats.maxDepth=Math.max(stats.maxDepth,depth);
   const f=fixed(nH,RH,mh,b),g=fixed(nC,RC,mc,b),h=f.value,k=g.value;
   const A=closure(nH,f.arcs,T),B=closure(nC,g.arcs,T);
   if(audit)audit(b,h,k,A,B);
   if(h>R&&k>D*R)return null;
   if(h*D!==k)return h*D<k?witness(A):witness(B);
   for(let u of T)for(let v of T){
    if(A[u][v]){stats.languageChecks++;if(!entail(B,u,v))return witness(B,u)}
    if(B[u][v]){stats.languageChecks++;if(!entail(A,u,v))return witness(A,u)}
   }
   if(h===R)return null;
   // All assignments not in the common minimizing language violate a projected implication.
   for(let u of T)for(let v of T)if(A[u][v]){
    const child=b.slice();
    const pin=(i,x)=>i===0?x===1:i===1?x===0:child[i-2]<0?(child[i-2]=x,true):child[i-2]===x;
    if(!pin(u,1)||!pin(v,0))continue;
    check(child.some((x,i)=>x!==b[i]),"strict pin progress");
    stats.branchEdges++;const bad=rec(child,depth+1);if(bad!==null)return bad;
   }
   return null;
  }
  return rec(Array(p).fill(-1),0);
 }
 function brute(n,E,p){
  const out=Array(1<<p).fill(null);
  for(let m=0;m<1<<(n-2);m++){
   const cut=1|(m<<2);let c=0n;
   for(const [u,v,w] of E)if((cut>>u&1)&&!(cut>>v&1))c+=w;
   const key=m&((1<<p)-1);if(out[key]===null||c<out[key])out[key]=c;stats.rawCuts++;
  }
  let base=out.reduce((a,b)=>a<b?a:b);return out.map(x=>x-base);
 }
 const mask=b=>b.reduce((m,x,i)=>m+(x<<i),0);
 const bit=(m,i)=>i===0?1:i===1?0:(m>>(i-2)&1);
 const satisfies=(Q,m)=>Q.every((row,u)=>row.every((v,j)=>!v||!bit(m,u)||bit(m,j)));
 for(let i=0;i<150;i++){
  const p=1+i%5,nH=p+2+rnd(3),nC=i%3===2?p+2+rnd(3):nH;
  const gen=(n,scale)=>{const E=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rnd(100)<30)E.push([u,v,BigInt(1+rnd(4))*scale+(scale===D?BigInt(rnd(3)):0n)]);return E};
  let H=gen(nH,1n),C=i%3===2?gen(nC,D):H.map(([u,v,c])=>[u,v,c*D]);
  if(i%3===1){let u=2+rnd(p),v=rnd(nC);if(u===v)v=1;C.push([u,v,1n])}
  const hv=brute(nH,H,p),kv=brute(nC,C,p);stats.models++;
  const audit=(b,h,k,A,B)=>{
   const active=hv.map((_,m)=>m).filter(m=>b.every((v,i)=>v<0||v===bit(m,i+2)));
   check(active.reduce((x,m)=>hv[m]<x?hv[m]:x,hv[active[0]])===h,"H cell minimum");
   check(active.reduce((x,m)=>kv[m]<x?kv[m]:x,kv[active[0]])===k,"C cell minimum");
   for(const m of active){check(satisfies(A,m)===(hv[m]===h),"H exact minimum language");check(satisfies(B,m)===(kv[m]===k),"C exact minimum language");stats.cellAuditChecks+=2}
  };
  for(let r=0;r<=3;r++){
   const R=BigInt(r),mismatch=m=>hv[m]<=R?hv[m]*D!==kv[m]:kv[m]<=R*D;
   const truth=hv.some((_,m)=>mismatch(m)),bad=verify(nH,H,nC,C,p,r,audit);stats.radii++;
   check((bad!==null)===truth,"full verdict");
   if(bad!==null){check(mismatch(mask(bad)),"returned port witness");stats.fail++;stats.witnessChecks++}else stats.pass++;
  }
 }
 for(const p of [32,64]){
  const n=p+2,H=Array.from({length:p},(_,i)=>[i+2,1,1n]),C=H.map(([u,v,c])=>[u,v,c*D]);
  for(const perturb of [false,true]){
   const before=stats.recursiveCells, flows=stats.flowCalls;
   const K=perturb?[...C,[p+1,1,1n]]:C,bad=verify(n,H,n,K,p,1);
   check((bad!==null)===perturb,"large verdict");
   if(bad){check(bad.reduce((a,b)=>a+b,0)===1&&bad[p-1]===1,"large witness");stats.witnessChecks++}
   stats.large.push({p,perturb,cells:stats.recursiveCells-before,flows:stats.flowCalls-flows});
  }
 }
 // Exhaust all labelled simple graphs on 1..5 vertices; verify the hard-layer reduction.
 for(let n=1;n<=5;n++){
  const pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
  for(let g=0;g<1<<pairs.length;g++){
   const non=pairs.filter((_,i)=>!(g>>i&1));
   let omega=0;
   for(let S=0;S<1<<n;S++)if(non.every(([i,j])=>!(S>>i&1)||!(S>>j&1)))omega=Math.max(omega,Array.from({length:n},(_,i)=>S>>i&1).reduce((a,b)=>a+b,0));
   let best=0;
   for(let X=0;X<1<<n;X++)for(let Y=0;Y<1<<n;Y++){
    stats.cliqueCutStates++;
    if(non.some(([i,j])=>((X>>i&1)&&!(Y>>j&1))||((X>>j&1)&&!(Y>>i&1))))continue;
    const S=X&~Y, count=Array.from({length:n},(_,i)=>S>>i&1).reduce((a,b)=>a+b,0);
    check(non.every(([i,j])=>!(S>>i&1)||!(S>>j&1)),"feasible crossings clique");best=Math.max(best,count);
   }
   check(best===omega,"max reference cut over zero candidate language");stats.cliqueGraphs++;
   for(let k=1;k<=n;k++){check((best>=k)===(omega>=k),"threshold equivalence");stats.cliqueThresholdChecks++}
  }
 }
 return stats;
}
console.log(JSON.stringify(experiment(),null,2));
```

## 5. Frontier

General FPT(r) for complete rational fidelity remains open. New specific question: exploit agreement of all lower layers in the high-layer subproblem, or show W[1]-hardness under that promise using a different graph-representable construction. For the recursive algorithm, investigate representative implication-violation subfamilies preserving counterexample existence under the shared minimizing-language history, rather than attempting an unconditional high-layer FPT oracle already obstructed above. Keep the proved FPT(r,w) route and the width-free improved XP result separately. No canonical acceptance, independent review or native physical result claimed.
