# EC49 — Flow-atom splitting under common minimum languages

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed portable TASK research, external finite directed-cut observer only. No native attribution or shared CLAIM.

Predecessor (read directly): cff788622658db11f7c4fc5a685695ae488edf7f:research_notes/portable_direct/EC49_RECURSIVE_MINIMUM_LANGUAGE_AND_HIGH_LAYER_HARDNESS.md, blob bc1d485e9347cd0aef26d6e9d360af3c962084b4. Retain its frozen seed 20261128, 350 models, 1002 positions and trajectories; no replay or change. Historical native frontier 25<=M14<=27; next 2046; no new native BRC operation. This is supplementary abstract graph mathematics, not a new physical model or frozen experiment.

Normative reads: account main a1426ff6393d7eb15c62b609c952d69531c9a835 (bootstrap/manual blob equality verified on this immutable ref; role, worldview/P000, math/code/output/journal/activity entries); EM main 00cca8ff60583bc6e120e7c501b2f01c409e9a65 (continuation, portable, research method, P000 V5, joint observer and heartbeat/residual contracts). Authenticated control reads: original r4-20261130-2132Z-leased SUCCEEDED, fixed projection as_of 2026-11-30T21:33:57.621566Z, completed 21:35:14.902167Z, 552 total, LEASED filter empty, Source 00cca8ff60583bc6e120e7c501b2f01c409e9a65; exact topic r4-20261130-2132Z-ec49 SUCCEEDED / NO_CANONICAL_PUBLICATION_DIRECTORY at 21:33:08.060068Z, same Source. Own Researcher/session capability not established. No shared mutation. Activity association and canonical integration pending.

## 1. Scope and definitions

Use the predecessor's normalized nonnegative projected directed cut energies h(U) (integer reference) and K(U) (rational candidate), U subset of common free ports P, independent hidden nodes, fixed source/sink. Subtract each graph's own unconstrained minimum once; equivalently replace by the residual capacity network after an exact maximum flow. These projected energies are nonnegative submodular functions: take minimizing extensions for two sets, uncross their full cuts, then lower-bound by the projected minima for intersection and union. Let T_r retain values <=r and return TOP otherwise.

Assume their zero languages agree, a necessary condition for complete fidelity at any integer r>=0. Let A be the forced-in ports, B the forced-out ports and F=P minus (A union B). The following splitting theorem holds on the zero-anchor slice U=A union X, X subset F. In particular it holds globally if h(empty)=h(P)=0. In a pinned cell with common minimum j, apply it to the shifted energies h-j and K-j, restricted to that cell; the remaining radius is r-j.

On F, write R for the directed implication graph given by reachability in the normalized reference residual network, restricted to F (equivalently the projected zero language entails u implies v). The zero language on this slice consists precisely of successor-closed subsets of R. Proof: all zero cuts are residual-closed; a terminal assignment extends by taking residual reachability closure of the required source/selected terminals iff no excluded terminal is reached. Forced bits and constants are respected. In particular empty and F are zero in this slice. No vertex in F is reachable from a forced-in port or source, and no forced-out port or sink is reachable from F, otherwise it would itself be forced. Candidate has the same projected zero language, so every such zero separator has K=0 as well.

## 2. Flow-atom splitting theorem (arbitrary hidden reference and candidate)

For any X subset F, choose a maximum flow in the normalized reference residual graph with A union X forced in, B union (F minus X) forced out, and source/sink fixed. Use hard pin capacities > sum of finite residual capacities. Its value is h(A union X). Decompose the flow into positive weighted paths from pinned positive to pinned negative vertices, omitting cycles. This can be done by successive bottleneck subtraction on positive flow arcs, using at most the number of augmented positive flow arcs in path pieces. No path can join a forced endpoint to an opposite pinned endpoint: reachability would violate one of the two extreme zero assignments described above. Thus every path starts at u in X and ends at v in F minus X; retain its weight and endpoints, and the fact that the whole path family is jointly capacity-feasible. Do not replace by independent pairwise maxflows.

Augment R by adding the reverse implication v->u for every positive path with endpoints u,v. Original R already has u->v. Take SCCs C_1,...,C_l in any topological order (edges forward); every chosen flow path has both endpoints in the same SCC. Define S_i=union_{j>i} C_j, X_i=(X intersect C_i) union S_i. Let w_i be the total flow-path weight whose endpoints lie in C_i.

Then the exact identities and inequality are:

    h(A union X_i) = w_i  for every i,
    sum_i h(A union X_i) = h(A union X),
    K(A union X) >= sum_i K(A union X_i).

Proof. Every suffix S_i is R-closed and thus a common zero state (with A included). Work in the slice, suppressing A. Starting from X, uncross with S_1: the union is X_1 and intersection leaves only the later components. Because f(S_1)=0, submodularity gives f(X)>=f(X_1)+f(X intersect S_1) for either f=h or K. Repeat on the intersection with S_2,...; the last residual is X_l. Thus both functions satisfy the displayed superadditivity. On the other hand every original path counted in w_i still has selected start and excluded end in X_i, and the subfamily is capacity-feasible. Every extension cut for X_i must pay at least w_i. Hence h(X_i)>=w_i. Since sum_i w_i=h(X), all inequalities on the reference side are equalities, including each component. The same proof holds for rational flows; integer reference ensures integral masses. The candidate need not have the same hidden topology or any width bound.

The construction for a *given* X uses one exact constrained flow, its polynomial path decomposition, terminal reachability, SCCs, and O(p) sets. This is not an algorithm for finding X without search. One may compute path decomposition from a nonnegative feasible flow after cancelling antiparallel net traffic; no independent path capacities are added.

## 3. Consequence for the promised high-layer obstruction

Suppose h(U)=K(U) whenever h(U)<=r in the slice. If a high-layer violation exists, h(A union X)>r and K(A union X)<=r, the splitting theorem produces at least one i with w_i>r and K(A union X_i)<=r. Otherwise all pieces have h<=r and agree, yielding K(X)>=sum_i h(X_i)=h(X)>r. Nonnegativity gives K(X_i)<=K(X)<=r for every i. Thus the high-layer search can restrict to witnesses supported in one augmented implication SCC, with later components fully selected and earlier components fully excluded, for the endpoint family of an optimal reference flow. For X_i the retained path subfamily itself has maximum value w_i, by the theorem. Its endpoints are all in one SCC of the newly augmented implication graph because the SCC's internal paths use only original R arcs and reverse endpoints of retained paths. Other SCCs may refine. This establishes a genuine single-atom witness, not merely a union of independently possible local endpoint patterns.

In the special case of a reference unit directed matching and r>=1, every flow atom has mass <=1, so no high-layer violation is possible under the low-layer promise, even if the candidate has arbitrary hidden nodes. The prior Clique reduction uses exactly this matching reference; it therefore cannot be upgraded to promised hardness while preserving the reference matching and low-layer agreement. More generally if every flow atom for every X has mass <=r, the high-layer implication holds. The latter is a sufficient structural condition, not a claimed efficient test for arbitrary graphs.

## 4. Exact global additive decomposition by zero-language weak components

Let B_1,...,B_m be the weak components of R on F. Every union of these blocks is a common zero state. For either f=h,K on the slice, let B be any union of blocks, B^c its complement in F. Submodularity gives
    f(X) <= f(X intersect B)+f(X intersect B^c)  (disjoint union, f(empty)=0);
    f(X) >= f(X intersect B)+f(X union B)  (uncross with B);
    f(X union B)=f(X intersect B^c).
For the last equality, submodularity applied to X intersect B^c and B gives <=; applied to X union B and B^c gives >= since f(F)=f(B^c)=0. Thus f(X)=f(X intersect B)+f(X intersect B^c). Iterate:
    f(X)=sum_i f(X intersect B_i).
This is stronger than flow-atom superadditivity for these fixed disjoint blocks. It follows solely from the common zero language and submodularity; hidden structures need not physically factor. It preserves the full projected cut function, hence every truncated observation and every future minimization over declared terminal constraints or addition of declared terminal-only cost factors. It does not preserve internal hidden-node observers.

For integer reference and nonnegative candidate, complete T_r fidelity on the slice is equivalent to checking T_r fidelity of each restricted block function (others set to the empty slice anchor). Necessity follows by restricting to one block; sufficiency: if any reference block cost exceeds r, corresponding candidate cost exceeds r; otherwise all block values are exactly equal and their sums agree. If a block fails, its isolated assignment is a full witness. Thus when no forced ports exist, after comparing zero languages, use at most sum_i 2^|B_i| pairs of exact constrained mincuts, with O(p^2) projected implication comparisons, to decide full fidelity. This is FPT in max weak-component size b, with complexity O(p 2^b poly(L)) independent of r, capacity denominator, hidden count and treewidth. More generally replace each block enumeration by the prior recursive XP verifier using its local number of ports, subtracting the common anchor once (do not renormalize other cells). For general forced ports the result applies only to the slice, or as a local reduction in the prior recursive algorithm: branches violating forced bits are still required.

Unit matching now has a polynomial full-fidelity test for arbitrary r, even with hidden candidate: compare zero languages, check at most four port assignments per pair. This also proves low-layer equality at r>=1 already forces equality at *all* energies in this family.

## 5. Sharp obstruction: connected flow atoms can hide a high-layer error

For any r>=1 and m>r, reference has m leaf ports x_i and one sink-side port y, all freely observable; unit arcs x_i->y. Candidate introduces hidden z, arcs x_i->z of capacity 1 and z->y of capacity r. With y=1 both functions are zero. With y=0 and t selected leaves, h=t and K=min(t,r). Thus K=min(h,r) on every assignment and low layers exactly agree, but selecting r+1 leaves with y=0 gives h=r+1, K=r. The positive reference flow paths all terminate at y. Their reverse endpoint implications merge the selected leaves and y into one SCC, mass r+1. This realizes the promised high-layer obstruction without contradicting the single-atom theorem. The example has reference and candidate trees individually. It refutes any assertion that unit flow paths may always be split into independent low-layer witnesses under the promise. It does not establish W[1]-hardness.

## 6. Verification and next problem

Independent exhaustive projected cut tables were computed for 150 deterministic generated network pairs with 2–6 ports and up to 2 hidden reference vertices, including rational candidates, graph copies, tiny capacity perturbations and alternate hidden candidate topology with identical projected zero language; plus 5 matching families and all star cases 1<=r<=4, r<m<=7. Fixed source/sink in the supplementary examples are isolated, so baselines and forced sets are empty. Every terminal state was checked against maxflow, the flow-atom SCC split, exact conservation, candidate superadditivity, block additivity and the high-layer consequence where the low-layer promise held. D=10^35+19, exact BigInt arithmetic. Finite checks support the proof only on this generated scope; the general statements follow from the above derivation. The code below is standalone Node.js compatible.

Next: find a parameterized way to search for a single high flow atom under the low-layer promise, including the case of forced-bit violations (not covered by the global anchor slice). Explore whether endpoint SCC closure admits bounded representatives for an optimal flow of mass r+1 without losing candidate feasibility. General FPT(r) and promised W[1]-hardness remain open. Do not replay the frozen physical experiments.

Actual output:
```json
{
  "models": 173,
  "portStates": 6864,
  "rawCuts": 63400,
  "flows": 6864,
  "pathPieces": 14749,
  "atomicPieces": 5395,
  "nontrivialSplits": 549,
  "referenceEqualityChecks": 30204,
  "candidateLowerChecks": 6864,
  "weakComponentChecks": 6864,
  "promiseChecks": 173,
  "promisedHighViolations": 516,
  "atomicHighWitnessChecks": 516,
  "matchingChecks": 1364,
  "starChecks": 1928,
  "maxPorts": 10
}
```

Executable evidence:
```javascript
function experiment(){
 const D=10n**35n+19n;let seed=0x49120532;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/4294967296)};const check=(x,m)=>{if(!x)throw Error(m)};
 const stats={models:0,portStates:0,rawCuts:0,flows:0,pathPieces:0,atomicPieces:0,nontrivialSplits:0,referenceEqualityChecks:0,candidateLowerChecks:0,weakComponentChecks:0,promiseChecks:0,promisedHighViolations:0,atomicHighWitnessChecks:0,matchingChecks:0,starChecks:0,maxPorts:0};
 function table(n,p,E){return Array.from({length:1<<p},(_,U)=>{let v=null;for(let a=0;a<1<<(n-p);a++){let X=U|(a<<p),c=0n;for(const [u,w,k] of E)if((X>>u&1)&&!(X>>w&1))c+=k;stats.rawCuts++;if(v===null||c<v)v=c;}return v})}
 function reach(n,E){const R=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j));for(const [u,v,c] of E)if(c>0n)R[u][v]=true;for(let k=0;k<n;k++)for(let i=0;i<n;i++)if(R[i][k])for(let j=0;j<n;j++)R[i][j] ||= R[k][j];return R}
 function endpointFlow(n,p,E,U){
  stats.flows++;const s=n,t=n+1,N=n+2;const orig=Array.from({length:N},()=>Array(N).fill(0n));
  let M=1n;for(const [u,v,c] of E){orig[u][v]+=c;M+=c}for(let i=0;i<p;i++)if(U>>i&1)orig[s][i]=M;else orig[i][t]=M;
  const R=orig.map(a=>a.slice());let value=0n;
  function path(A){const par=Array(N).fill(-1),q=[s];par[s]=s;for(let i=0;i<q.length&&par[t]<0;i++)for(let v=0;v<N;v++)if(par[v]<0&&A[q[i]][v]>0n){par[v]=q[i];q.push(v)}return par[t]<0?null:par}
  function bottleneck(A,par){let c=null;for(let v=t;v!==s;v=par[v]){let k=A[par[v]][v];c=c===null||k<c?k:c}return c}
  for(let par;(par=path(R));){let c=bottleneck(R,par);value+=c;for(let v=t;v!==s;v=par[v]){R[par[v]][v]-=c;R[v][par[v]]+=c}}
  const F=orig.map((a,u)=>a.map((c,v)=>c>R[u][v]?c-R[u][v]:0n));const paths=[];let sum=0n;
  for(let par;(par=path(F));){let c=bottleneck(F,par),v=par[t],u=v;while(par[u]!==s)u=par[u];check(u<p&&v<p&&(U>>u&1)&&!(U>>v&1),"flow endpoints");paths.push([u,v,c]);sum+=c;for(let w=t;w!==s;w=par[w])F[par[w]][w]-=c}
  check(sum===value,"path flow mass");stats.pathPieces+=paths.length;return {value,paths};
 }
 function components(p,R,weak=false){const groups=[],used=Array(p).fill(false);for(let i=0;i<p;i++)if(!used[i]){let G=[i];used[i]=true;for(let k=0;k<G.length;k++)for(let j=0;j<p;j++)if(!used[j]&&(weak?(R[G[k]][j]||R[j][G[k]]):(R[G[k]][j]&&R[j][G[k]]))){used[j]=true;G.push(j)}groups.push(G)}return groups}
 function mask(G){return G.reduce((a,i)=>a|1<<i,0)}
 function model(n,p,H,nC,C,kind,r=1){
  stats.models++;stats.maxPorts=Math.max(stats.maxPorts,p);const h=table(n,p,H),K=table(nC,p,C),R=reach(n,H).slice(0,p).map(row=>row.slice(0,p)),RC=reach(nC,C);
  const all=(1<<p)-1;check(h[0]===0n&&h[all]===0n&&K[0]===0n&&K[all]===0n,"zero extremes");
  for(let i=0;i<p;i++)for(let j=0;j<p;j++)check(R[i][j]===RC[i][j],"same zero language");
  const weak=components(p,R,true).map(mask);const promised=h.every((a,U)=>a>BigInt(r)||K[U]===D*a);stats.promiseChecks++;
  for(let U=0;U<=all;U++){
   stats.portStates++;check(h[U]===weak.reduce((a,B)=>a+h[U&B],0n)&&K[U]===weak.reduce((a,B)=>a+K[U&B],0n),"weak factorization");stats.weakComponentChecks++;
   const f=endpointFlow(n,p,H,U);check(f.value===h[U],"flow versus exhaustive projected mincut");
   const E=[];for(let i=0;i<p;i++)for(let j=0;j<p;j++)if(i!==j&&R[i][j])E.push([i,j,1n]);for(const [u,v] of f.paths)E.push([v,u,1n]);
   const A=reach(p,E),G=components(p,A); // topological order by descending number of reachable SCCs
   G.sort((a,b)=>G.length===0?0:G.filter(z=>A[b[0]][z[0]]).length-G.filter(z=>A[a[0]][z[0]]).length);
   for(let i=0;i<G.length;i++)for(let j=i+1;j<G.length;j++)check(!A[G[j][0]][G[i][0]],"topological order");
   let suffix=all,sumH=0n,sumK=0n,positive=0,highAtom=false;
   for(const group of G){const B=mask(group);suffix^=B;check(h[suffix]===0n&&K[suffix]===0n,"zero separator");const V=(U&B)|suffix;
    const mass=f.paths.reduce((a,[u,v,c])=>{check(!!(B>>u&1)===!!(B>>v&1),"unsplit endpoints");return a+((B>>u&1)?c:0n)},0n);
    check(h[V]===mass,"atom mass equality");stats.referenceEqualityChecks++;if(mass>0n){positive++;stats.atomicPieces++}sumH+=h[V];sumK+=K[V];if(h[V]>BigInt(r)&&K[V]<=D*BigInt(r))highAtom=true;
   }
   check(sumH===h[U]&&sumK<=K[U],"reference conservation and candidate superadditivity");stats.candidateLowerChecks++;if(positive>1)stats.nontrivialSplits++;
   if(promised&&h[U]>BigInt(r)&&K[U]<=D*BigInt(r)){stats.promisedHighViolations++;check(highAtom,"promised high witness atom");stats.atomicHighWitnessChecks++}
   if(kind==="matching"){check(h[U]*D===K[U],"matching exact");stats.matchingChecks++}
   if(kind==="star"){check(K[U]===D*(h[U]<BigInt(r)?h[U]:BigInt(r)),"star saturation");stats.starChecks++}
  }
  if(kind==="matching"||kind==="star")check(promised,"explicit low-layer promise");
 }
 for(let k=0;k<150;k++){
  let p=2+rand(5),n=p+rand(3),H=[];let density=1+rand(6);
  for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rand(10)<density)H.push([u,v,BigInt(1+rand(4))]);
  let C=[],nC=n;
  if(k%3===0)C=H.map(([u,v,c])=>[u,v,c*D]);
  else if(k%3===1)C=H.map(([u,v,c])=>[u,v,c*D+BigInt(rand(5))]);
  else{const R=reach(n,H);nC=p;let used=0;for(let u=0;u<p;u++)for(let v=0;v<p;v++)if(u!==v&&R[u][v]){let c=BigInt(1+rand(4))*D+BigInt(rand(5));if(used<2&&rand(3)===0){let z=nC++;used++;C.push([u,z,c],[z,v,c+D])}else C.push([u,v,c])}}
  model(n,p,H,nC,C,"random",1+rand(4));
 }
 for(let m=1;m<=5;m++){let p=2*m,H=[],C=[];for(let i=0;i<m;i++){H.push([2*i,2*i+1,1n]);C.push([2*i,p+i,D],[p+i,2*i+1,D+1n])}model(p,p,H,p+m,C,"matching",1)}
 for(let r=1;r<=4;r++)for(let m=r+1;m<=7;m++){let p=m+1,H=[],C=[];for(let i=0;i<m;i++){H.push([i,m,1n]);C.push([i,p,D])}C.push([p,m,BigInt(r)*D]);model(p,p,H,p+1,C,"star",r)}
 return stats;
}
console.log(JSON.stringify(experiment(),null,2));
```
