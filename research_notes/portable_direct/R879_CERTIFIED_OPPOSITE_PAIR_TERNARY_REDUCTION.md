# R879 — Certified opposite-pair cancellation and a reduced ternary backdoor

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Independent informed portable auxiliary scalar relation research, not a shared Task or native BRC computation. Own recovery metadata for EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91 verified (no runs, execution_authorized=false). Previous owner query r3-20261129-r878-running-read SUCCEEDED, empty RUNNING filter as-of 2026-11-28T23:23:37.622531Z; current r3-20261129-r879-running-read admitted QUEUED. No shared ownership mutation.

Predecessor R878: fb794ebcc6d1118cf7576052144d65792a457ab4:research_notes/portable_direct/R878_TERNARY_OBSTRUCTION_ANCHORED_PIVOT.md (full read, blob 11b526aa79ad75cf72889795dd4a84d8e1d980c6). Reuse R869: c67a66e95828f8586e3242ebe6d88730cdaef508:research_notes/portable_direct/R869_REFERENCE_LIFT_CUT_QUOTIENT.md, section 1. R877 binary FPT oracle remains an author-proof dependency, not an executed or independently reviewed oracle. Global current rule snapshot cad4e8831bddb8ea34d8f03da14ca3bd52e8737b, P000 V4 and ACTIVE worldview; frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389, P000 V5, joint observer, P000_DISCRETE_DIRECTION_TRIADIC_BALANCE_20260905.md read. Frozen generated startup and separate residual companion return 404; no repin. Current continuation, portable, residual and BRC-only scope rules read. Port memory lookup found a frozen auxiliary spectral observer and X6 six-pair observer, not a source defining admissible primitive force triples; those later notes were consulted only as navigation, not imported into frozen scientific premises. P000 explicitly distinguishes TRIADIC_CLOSURE_E from classical vector sum and leaves actual admissible triples for subsequent construction.

## 1. A computable certificate reducing genuine ternary interaction without a vertex hitting set

Let the finite mixed scalar model of R878 have explicit distinct integer domains, loopless indexed binary factors E and indexed ternary factors T with three distinct variables. Costs are arbitrary binary-encoded integer unary functions. Define S_E(x)=sum_E |x_u+x_v-t_e| and S_T similarly. Fix a cap K and a binary feasible reference X with k0=S_E(X)<=K, obtained conditionally via R868. If no such X exists there is no full feasible assignment. Put B=K+k0<=2K, d=x-X. Every binary budget-K assignment obeys sum_E |d_u+d_v|<=B. This applies even if X violates all ternary factors.

Use R869's unit-capacity signed two-sheet lift H. For each binary edge uv add (u,+)(v,-) and (u,-)(v,+), retain multiplicities. Set z(v,+)=d_v and z(v,-)=-d_v. For a lift component C, T_C=B if its sign-mirror is disjoint, and T_C=2B otherwise. The integer coarea bound lambda(a,b)|z_a-z_b|<=T_C holds for all binary budget-K assignments, with lambda the original H edge mincut; across different components no certificate is inferred.

Define a pinned vertex v if lambda((v,+),(v,-))>B (same component); by 2lambda|d_v|<=2B this forces x_v=X_v. Define a certified opposite pair {u,v} if (u,+),(v,-) share a component C and lambda((u,+),(v,-))>T_C. It forces d_u+d_v=0, so x_u+x_v=X_u+X_v. Sign mirror makes the condition symmetric. Both tests are sufficient, not necessary; alternate exact certificates may replace them if established for the same binary cap. For each ternary factor (u,v,w,t), perform one of these operations:
* If it contains a pinned vertex u, replace it by indexed binary factor (v,w,t-X_u).
* Otherwise, if it contains a certified opposite pair {u,v}, replace it by indexed unary factor (w,t-X_u-X_v).
* Otherwise keep the joint factor unchanged.

For every x with S_E(x)<=K, the original signed factor residual equals its transformed signed residual term by term. Retain E unchanged, retain all original variable domains and costs, keep factor IDs and reduction witnesses. Since residual terms are nonnegative after absolute value, every solution of either full instance has S_E<=K. Therefore the two budget-feasible assignment sets are literally equal, not just equipotent; exact residual histogram, any original signed factor residual, arbitrary unary-cost minima, optimum witnesses and all observers of the original assignment via the retained factor decoder agree. For a unary absolute residual |x_w-t'| use a new private zero variable with zero cost, so the extension is unique. No assumption of native primitive two-force balance follows: this is scalar factor substitution under an exact certified constraint.

The certification costs at most O(n^2) capped maxflows, each at most 2B+1 integral augmentations plus O(n+m) graph work per augmentation (parallel capacities aggregated without losing original factor labels). R869's threshold classes alternatively supply opposite-pair tests with O(n) capped flows; the stronger self-pinning tests add O(n) flows. Domain/cost copying and target shifts are polynomial in input bit length. No exhaustive feasible-state search is required for the certificate. This is a direct reuse of R869; new content is the mixed-arity reduction and reduced backdoor parameter.

## 2. Reduced backdoor theorem, including disconnected binary skeletons

Let T' be only the triples not reduced above, h the size of a vertex hitting set H0 for T'. If T' is empty, query R877 on the transformed binary network with private zero variables. It is conditionally K-only FPT for exact counts/minima even with a disconnected or empty binary skeleton, using supplied/obtainable reference and certificates. Empty domains and infeasible references are handled by returning zero.

If E is connected, apply R878's anchor palette to H0, rather than to all original triples. Given an anchor a, for each x_a in D_a every vertex has at most 4K+1 candidates by binary tree path propagation. Enumerate H0, fix its coordinates, substitute the remaining triples and invoke R877, preserving unique lifts and factor labels. Branch count <=|D_a|(4K+1)^h; a size-h hitting set can be found by branching on an uncovered triple, <=3^h leaves. No need to pin variables in triples already reduced. Hence conditional FPT(K,h) in this broader class. The new h can be zero while the original minimum hitting set is arbitrarily large.

More generally if every member of H0 lies in a nonbipartite connected component of E, then no large root-domain enumeration is needed: for each v in that component take a path to an odd cycle, alternately sum cycle equations to get |d_c|<=B/2 on the cycle and propagate to v. Choose a shortest path from v to the cycle; its edge set is disjoint from the cycle, so |d_v| <= path variation + half cycle variation <=B. Thus every H0 vertex has <=2B+1 candidates even if E is disconnected; at most (4K+1)^h branches. If some H0 vertices lie in bipartite components with externally fixed anchors, their palettes obey the same bound. Without fixed anchors, the generic disconnected case would incur a product of root-domain sizes; no FPT claim for arbitrary such components. All these oracle conclusions depend on R877/R868; the exact substitution itself is unconditional.

## 3. Strict gain over the R878 parameter: disjoint triples with zero reduced backdoor

For arbitrary m>=3 and cap K>=0, form distinct a_i,b_i,z_i (i=1..m). Add K+1 parallel binary edges a_i b_i of target zero, one b_i z_i of target zero, and bridges a_i b_(i+1) for i<m. Add one ternary factor a_i+b_i+z_i=0 per i. Domains a_i,z_i={0,1}, b_i={-1,0}; reference all zero, B=K. E connected bipartite. The indexed parallel edges imply |a_i+b_i|=0 for every binary-budget feasible assignment, so all triples reduce to |z_i|. Their original hitting set minimum is exactly m (disjoint triples), reduced h=0. This illustrates strict unbounded separation of the parameters; no claim about unavoidable running time of every R878 implementation.

For K=2 and m>=3, eliminate b_i=-a_i. Remaining slack is sum_i (|z_i-a_i|+z_i)+sum_i |a_i-a_(i+1)|. If a_i=1 its local cost is 1 regardless of z_i, if a_i=0 cost is 2z_i. Any nonempty run of ones has cost at least its length plus boundary transitions. With m>=3 and cap2, only a single endpoint one is possible; each has two z choices. All-zero a with one z=1 gives m assignments of slack2. Thus exact histogram is (1,0,m+4). For m=40, 120 vertices, 199 binary edges, 40 pairwise disjoint triples; certified reduction produces 40 unary factors and zero remaining triples; independent exact DP agrees with (1,0,44).

## 4. Bridge to actual typed triads: what was and was not established

The frozen P000 definition requires three nonzero primitive actions AND TRIADIC_CLOSURE_E; it does not specify that a primitive force equals a scalar variable in the mixed sum model. Nor does fixed triadic arity assert a connected binary skeleton or a small hitting set. The R878 hardness is therefore only an auxiliary obstruction. The present certificate is a concrete sufficient bridge criterion: if a typed native-to-scalar observer is proved and the allowed future operations preserve the certified binary constraints and factor decoder over the declared scope, then a genuine triple whose two scalar readouts have certified constant sum can be evaluated as a unary readout without erasing the native triad or its provenance. Otherwise retain the actual joint relation. No new native BRC or classical reference run was performed. Next: locate the precise admissible triple interface at the frozen source, establish the native-to-scalar observer and check the constant-pair criterion or an alternate exact joint factorization. In parallel the R877 proof/oracle still needs independent audit and full implementation.

## 5. Executed exact auxiliary checks

Deterministic seed 8792026; 180 small mixed networks with arbitrary parallel edges, connected/disconnected skeletons, odd cycles, nonzero reference slack, signed 51-digit cost values. Original complete assignment enumeration checks the certificates on every binary budget-feasible assignment, the original/transformed signed residuals and full histograms and minima. Tests include nonreducible triples left intact, not an execution of the R877 oracle. Structured family uses independent analytic and DP checks. Exact safe integers for small domains/capacities and BigInt for costs and large-family counts. Actual output:
```json
{
  "cases": 180,
  "assignments": 47034,
  "budget_feasible": 285,
  "cut_checks": 4364,
  "certified_triples": 589,
  "pinned_triples": 180,
  "cancelled_triples": 449,
  "remaining_triples": 131,
  "profiles": 360,
  "signed_factor_checks": 1140,
  "large_family": {
    "vertices": 120,
    "binary_edges": 199,
    "disjoint_triples": 40,
    "minimum_original_pivot_cover": 40,
    "remaining_triples": 0,
    "hist": [
      "1",
      "0",
      "44"
    ]
  }
}
```

Reproduction (JavaScript, no dependencies):
```js
function verify879(){
 const ck=(b)=>{if(!b)throw Error("assertion failed")};
 const cart=(D,visit,a=[])=>{if(a.length===D.length){visit(a);return}for(const z of D[a.length])cart(D,visit,[...a,z])};
 const residual=(F,x)=>F.reduce((s,[vs,t])=>s+Math.abs(vs.reduce((r,v)=>r+x[v],0)-t),0);
 const stats={cases:0,assignments:0,budget_feasible:0,cut_checks:0,certified_triples:0,pinned_triples:0,cancelled_triples:0,remaining_triples:0,profiles:0,signed_factor_checks:0,large_family:null};
 function cert(n,E,B){
  let N=2*n,A=Array.from({length:N},()=>Array(N).fill(0));
  for(let [[u,v]] of E){for(let [a,b] of [[2*u,2*v+1],[2*u+1,2*v]]){A[a][b]++;A[b][a]++}}
  let C=Array(N).fill(-1),id=0;
  for(let u=0;u<N;u++)if(C[u]<0){C[u]=id;let q=[u];for(let a of q)for(let b=0;b<N;b++)if(A[a][b]&&C[b]<0){C[b]=id;q.push(b)}id++}
  function flow(s,t,cap){if(C[s]!==C[t])return 0;let R=A.map(a=>a.slice()),v=0;while(v<=cap){let p=Array(N).fill(-1);p[s]=s;let q=[s];for(let a of q){for(let b=0;b<N;b++)if(R[a][b]&&p[b]<0){p[b]=a;q.push(b)}if(p[t]>=0)break}if(p[t]<0)break;let h=Infinity;for(let b=t;b!==s;b=p[b])h=Math.min(h,R[p[b]][b]);for(let b=t;b!==s;b=p[b]){R[p[b]][b]-=h;R[b][p[b]]+=h}v+=h}stats.cut_checks++;return v}
  let fixed=Array.from({length:n},(_,u)=>flow(2*u,2*u+1,B)>B);
  let cancel=Array.from({length:n},()=>Array(n).fill(false));
  for(let u=0;u<n;u++)for(let v=u+1;v<n;v++){let T=C[2*u]===C[2*u+1]?2*B:B;cancel[u][v]=cancel[v][u]=flow(2*u,2*v+1,T)>T}
  return {fixed,cancel}
 }
 function transform(T,X,F){return T.map(([vs,t])=>{let u=vs.find(v=>F.fixed[v]);if(u!==undefined){stats.pinned_triples++;return [vs.filter(v=>v!==u),t-X[u]]}for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(F.cancel[vs[i]][vs[j]]){stats.cancelled_triples++;return [vs.filter((_,k)=>k!==i&&k!==j),t-X[vs[i]]-X[vs[j]]]}stats.remaining_triples++;return [vs,t]})}
 let seed=8792026;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 for(let run=0;run<180;run++){
  let n=3+rand(4),K=run%3,D=Array.from({length:n},()=>[-2,0,3]),X=D.map(d=>d[rand(d.length)]),E=[],T=[];
  for(let v=1;v<n;v++){if(run%5===0&&v===n-1)continue;let u=rand(v),m=1+rand(6);for(let j=0;j<m;j++)E.push([[u,v],X[u]+X[v]])}
  if(run%4===0)for(let [u,v] of [[0,1],[1,2],[0,2]])for(let j=0;j<5;j++)E.push([[u,v],X[u]+X[v]]);
  if(K&&E.length&&run%2)E[0][1]+=1;
  for(let j=0;j<4;j++){let a=rand(n),b=rand(n),c=rand(n);while(b===a)b=rand(n);while(c===a||c===b)c=rand(n);T.push([[a,b,c],X[a]+X[b]+X[c]+rand(5)-2])}
  let B=K+residual(E,X),F=cert(n,E,B),U=transform(T,X,F);stats.certified_triples+=U.filter(([v])=>v.length<3).length;
  let P=()=>Array.from({length:K+1},()=>[0,null]),orig=P(),red=P(),C=D.map((d,i)=>d.map((_,j)=>BigInt((i+1)*(j-1))*10n**50n+BigInt(rand(17)-8)));
  const add=(P,k,x)=>{if(k>K)return;let c=x.reduce((s,v,i)=>s+C[i][D[i].indexOf(v)],0n);P[k][0]++;if(P[k][1]===null||c<P[k][1])P[k][1]=c};
  cart(D,x=>{stats.assignments++;let k=residual(E,x);if(k<=K){stats.budget_feasible++;for(let u=0;u<n;u++){if(F.fixed[u])ck(x[u]===X[u]);for(let v=u+1;v<n;v++)if(F.cancel[u][v])ck(x[u]+x[v]===X[u]+X[v])}for(let j=0;j<T.length;j++){let signed=([vs,t])=>vs.reduce((s,v)=>s+x[v],0)-t;ck(signed(T[j])===signed(U[j]));stats.signed_factor_checks++}}
   add(orig,k+residual(T,x),x);add(red,k+residual(U,x),x)
  });for(let k=0;k<=K;k++){ck(orig[k][0]===red[k][0]&&orig[k][1]===red[k][1]);stats.profiles++}stats.cases++;
 }
 // 40 disjoint triples, 120 original vertices. Bipartite connected skeleton, K=2.
 // Strong pair (a_i,b_i) linked by 3 indexed copies; z_i attached to b_i.
 // Bridge a_i--b_(i+1). Zero reference; all values 0 or +/-1 as appropriate.
 let m=40,K=2,n=3*m,E=[],T=[],X=Array(n).fill(0);
 for(let i=0;i<m;i++){let a=3*i,b=a+1,z=a+2;for(let j=0;j<K+1;j++)E.push([[a,b],0]);E.push([[b,z],0]);if(i+1<m)E.push([[a,3*(i+1)+1],0]);T.push([[a,b,z],0])}
 let F=cert(n,E,K),U=transform(T,X,F);ck(U.every(([vs,t],i)=>vs.length===1&&vs[0]===3*i+2&&t===0));ck(T.length===m);
 // Independent exact DP: each a_i in {0,1}, b_i=-a_i, z_i in {0,1}.
 // Sum cost of each local pair of weak terms: |z_i-a_i|+z_i; bridge |a_i-a_(i+1)|.
 let dp=Array.from({length:2},()=>Array(K+1).fill(0n));
 for(let a=0;a<=1;a++)for(let z=0;z<=1;z++){let s=Math.abs(z-a)+z;if(s<=K)dp[a][s]++}
 for(let i=1;i<m;i++){let nx=Array.from({length:2},()=>Array(K+1).fill(0n));for(let a=0;a<=1;a++)for(let b=0;b<=1;b++)for(let z=0;z<=1;z++)for(let k=0;k<=K;k++){let s=k+Math.abs(a-b)+Math.abs(z-b)+z;if(s<=K)nx[b][s]+=dp[a][k]}dp=nx}
 let hist=Array.from({length:K+1},(_,k)=>dp[0][k]+dp[1][k]);
 // For m>=3, any nonzero a run consumes length + one or two bridge transitions.
 // k=0: all zero; k=1: none; k=2: one endpoint a=1, z choice 2 each, OR all a=0 and one z=1 (m choices).
 ck(hist[0]===1n&&hist[1]===0n&&hist[2]===BigInt(m+4));
 stats.large_family={vertices:n,binary_edges:E.length,disjoint_triples:m,minimum_original_pivot_cover:m,remaining_triples:0,hist:hist.map(String)};
 return stats;
}
console.log(verify879());
```
