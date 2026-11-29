# R880 - Exact median-quotient residual for triple coordinate observers and a bipartite lift

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Independent informed portable research, no shared Task claim or native BRC execution. Own session recovery metadata verified for EM-DIRECT-82A007 / RA-708BCC309CE076D8BB599B91, no own runs, execution_authorized=false. Previous owner query r3-20261129-r879-running-read SUCCEEDED with empty RUNNING filter as of 2026-11-29T00:22:39.072540Z. Current query r3-20261129-r880-running-read admitted QUEUED; do not infer current empty list from that admission.

Sources: global canonical entry pair verified at 8eff7ffb53e4932c73ae644bedc8c48b744b71c3, P000 V4, ACTIVE worldview, current research/method/portable and residual rules. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json (V5), definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json, definitions/P000_DISCRETE_DIRECTION_TRIADIC_BALANCE_20260905.md, definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md sections 5-8 and definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md sections 3,6-8. Generated frozen startup and separate residual companion not available at that pin; no repin. The native coordinate observer can3 is explicit; admissible force TRIADIC_CLOSURE_E is still open. Prior R879: 6c8980f6eb9d0dc89f523426b2f7192f36842c79:research_notes/portable_direct/R879_CERTIFIED_OPPOSITE_PAIR_TERNARY_REDUCTION.md. R876: 07c1e6045b371322a3df93484f2a4630c900441c:research_notes/portable_direct/R876_RECURSIVE_UNBREAKABLE_BAG_BIPARTITE_FPT.md (author-proof oracle; not independently reviewed or executed). R877: c5e12a3bc5936f95d5b5d20c1e7647d2e6e77ff4:research_notes/portable_direct/R877_TWO_REFERENCE_SIGNED_BAG_FPT.md. Search for median quotient/range residual/pairwise difference in memory and repository found no matching entries; not an exhaustive novelty audit.

## 1. A coordinate-observer residual with an exact binary factorization

Let a,b be signed integer triples. Write can3(a)=a-min(a)*(1,1,1), the frozen relative slice observer, not full Cell identity. Define a proposed integer relative observer distance
 Q(a,b)=min_{h in Z} sum_{i=1}^3 |a_i-b_i-h|.
This is a new choice of residual metric on the relative coordinate quotient, not a redefinition of the frozen native Euclidean squared component metric or a primitive force predicate. It is invariant under independent common shifts of either argument. It vanishes exactly when their can3 readouts coincide. It satisfies the triangle inequality by adding minimizing common shifts, so it is a metric on the quotient by the diagonal subgroup.

Set e_i=a_i-b_i and let e_(1)<=e_(2)<=e_(3) be their order statistics. For any h the first and last absolute deviations sum to at least e_(3)-e_(1); at h=e_(2) the middle term vanishes and equality holds. Thus
 Q(a,b)=max(e)-min(e)= (|e_1-e_2|+|e_1-e_3|+|e_2-e_3|)/2.
The unique minimizing integer common shift is e_(2), including ties. This is an exact observer factorization, not an assertion that generic ternary constraints are pairwise. The three signed differences obey the cycle identity (e_1-e_2)+(e_2-e_3)+(e_3-e_1)=0; do not treat them as independent variables. From two differences, say e_1-e_3, e_2-e_3, the entire relative residual can3(e) is reconstructed. The original signed e vector requires one repair coordinate, e_3 (or its median), and is not recoverable from Q alone.

For a genuine centered native three-axis slice the raw triples embed by J_S into signed X6 with omitted relative coordinates zero as in the frozen definition. For a selected observation of an arbitrary full state the other coordinates remain unspecified. The formula above is a symbolic theorem about the frozen coordinate observer and the declared metric. It neither identifies a carrier return with a native return nor identifies force quanta with scalar coordinates.

## 2. Unbounded overlapping triple-observer networks

Consider a finite indexed family of triples T over explicit finite signed-integer domains D_v with distinct variables in each triple; each triple f has an observed target t_f in Z^3 (a min-zero representative can be used). The scalar variables can represent shared coordinate readings in an assembly; a single X6 Cell has six coordinates. No such assembly is presumed a native interaction law. Let R(x)=sum_f Q(x|_f,t_f). Costs c_v(x_v) arbitrary binary-encoded integers. For a declared cap K, replace each triple by its three indexed oriented difference factors
 |x_u-x_v-(t_{f,u}-t_{f,v})|.
Choose a consistent orientation per pair occurrence; keep the original factor ID and three signed residuals. The total S_diff=2R exactly for every assignment. Duplicate pair occurrences are not deduplicated. This retains the complete objective, not merely its zero set, and the original variables, hence permits reconstruction of the joint relative observer. No generic sum-of-three constraint has been reduced.

To reuse the *sum* relation oracle of R876, construct a fresh opposite copy z_v for every variable v, domain -D_v and zero cost. Add 2K+1 indexed edges of target zero between x_v,z_v. For each oriented difference factor u,v put a sum edge between x_u,z_v with target t_{f,u}-t_{f,v}. The resulting graph is bipartite (all x on one side, all z on the other), even if the observer-overlap graph was not. Under cap 2K any violation x_v+z_v != 0 costs at least 2K+1, so z_v=-x_v is forced. Conversely every original assignment of residual <=K extends uniquely, with sum residual 2R and exactly the same cost. Thus original exact counts N_k and minima M_k are the lifted counts and minima at index 2k; odd lifted budget indices are empty. Each witness projects back uniquely and the original triple residual can be recomputed using its saved labels.

Size: at most 2n variables and 3|T|+(2K+1)n indexed edges, no domain cross product; costs and target shifts have polynomial bit length. This gives a conditional f(K) poly(input) exact algorithm via R876, independent of number of triple observations or their hitting-set size. The algebraic reduction and bijection are unconditional; the complexity claim depends on R876 author proof. This is a different, tractable class from the R878 arbitrary three-variable sum model and complements R879's constant-pair cancellation: no constant pair or pivot cover is required here.

For exact observations (K=0), solve oriented equations by graph traversal: fix a tree root per connected component, propagate offsets and check every remaining edge/cycle. If inconsistent there is no assignment. If consistent each x_v=r_C+offset_v, and valid r_C belong to intersection of shifted domains. Count by multiplying cardinalities and minimize unary cost by independent component minimization over the intersections. With unrestricted integer domains, one absolute root coordinate per connected component is necessary and sufficient to recover all coordinates; two states differing by a common component shift have identical relative observations. An anchor pin can be encoded as a singleton domain. This is an exact repair of the graph-level common-depth ambiguity, not a deletion of the original spatial state.

Connection to R879 cut payment: for a reference X with R(X)<=K, define d=x-X. The triangle inequality gives sum over indexed difference edges |d_u-d_v| <= 2K+2R(X). For any u,v in the same component with mincut lambda (multiplicity capacities), integer coarea gives lambda |d_u-d_v| <= 2K+2R(X). If lambda exceeds this bound their coordinate difference is fixed. This is a direct difference-graph specialization of the R869/R879 cut certificate. It certifies a fixed joint readout under the stated cap; it does not discard raw coordinate or factor identities. Future operations may recompute observers from the retained original state; arbitrary hidden path, phase, physical force or time data are outside this quotient.

## 3. Sharp rigidity for all twenty X6 coordinate selections

Take two signed X6 coordinates x,y relative to the same chosen anchor. Let e=x-y, and aggregate the twenty genuine coordinate selections (not a claim of twenty realized FCC carrier charts):
 A(e)=sum_{|S|=3} Q(e|_S,0).
Each of the fifteen unordered axis pairs occurs in four triples. Hence
 A(e)=2 sum_{i<j}|e_i-e_j|.
If e_(1)<=...<=e_(6), write g_i=e_(i+1)-e_(i) for 1<=i<=5. The exact gap formula is
 A(e)=2 sum_{i=1}^5 i(6-i) g_i.
Let D(e)=min_{h in Z} sum_{i=1}^6 |e_i-h| = sum_i min(i,6-i)g_i.
Then
 6D(e) <= A(e) <= 10D(e), and A(e)>=10(max(e)-min(e)).
Both constants 6 and 10 are optimal: a single central unit gap gives ratio 6; a single outer unit gap gives ratio 10. The range bound is sharp for a single outer gap. The least positive aggregate residual is exactly 10, realized by e=(0,0,0,0,0,1). Consequently A(e)<=9 forces e=h*(1,1,1,1,1,1), and retaining one absolute coordinate then certifies x=y when its difference is zero. For any cap K, max(e)-min(e)<=floor(K/10). The common diagonal itself is still invisible to these relative observations, and its native squared displacement is 6h^2. This is a relative-observer rigidity theorem and a sharp residual separation threshold; it is not a force-balance or native trajectory law.

## 4. Evidence scope and next question

Analytic proofs above use the actual frozen coordinate map. No native BRC arithmetic, classical trigonometric simulation or force experiment was executed. The following deterministic integer experiment only checks the algebraic auxiliary reduction, the gap formula and exact counting/cost bijection. The signed coordinate formula is used symbolically; these finite tests are not native residual attribution or a full R876 execution. Costs use BigInt; small domains and counts are exact safe integers. The six-gap test covers every sorted translated six-tuple with adjacent gaps in {0,1,2,3}. The triple test covers all ordered pairs in [-2,2]^3. Mixed networks use fixed seed 8802026, 3-4 variables, 1-4 indexed triples, caps 0-3, and all original and lifted assignments. No statistical generalization is claimed.

Actual output:
```json
{
  "triple_pairs": 15625,
  "six_gap_vectors": 1024,
  "network_cases": 80,
  "original_assignments": 4698,
  "clone_assignments": 332424,
  "feasible_clone_assignments": 42,
  "profile_checks": 200,
  "odd_budget_rejections": 160212
}
```

Reproduction (JavaScript, no dependencies):
```js
function verify(){
 const ck=(b)=>{if(!b)throw Error("assertion")};
 function cart(ds,fn,a=[]){if(a.length===ds.length){fn(a);return}for(const x of ds[a.length])cart(ds,fn,a.concat(x))}
 const can=a=>{let m=Math.min(...a);return a.map(x=>x-m)};
 const qdist=(a,b)=>{let es=a.map((x,i)=>x-b[i]).sort((x,y)=>x-y),m=es[(es.length-1)>>1];return es.reduce((s,x)=>s+Math.abs(x-m),0)};
 const pairs=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)s+=Math.abs((a[i]-b[i])-(a[j]-b[j]));return s};
 let stats={triple_pairs:0,six_gap_vectors:0,network_cases:0,original_assignments:0,clone_assignments:0,feasible_clone_assignments:0,profile_checks:0,odd_budget_rejections:0};
 cart(Array(3).fill([-2,-1,0,1,2]),a=>cart(Array(3).fill([-2,-1,0,1,2]),b=>{
   let r=qdist(a,b);ck(2*r===pairs(a,b));ck((r===0)===(JSON.stringify(can(a))===JSON.stringify(can(b))));stats.triple_pairs++;
 }));
 cart(Array(5).fill([0,1,2,3]),g=>{
   let a=[0];for(let x of g)a.push(a.at(-1)+x);let r=0;
   for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)r+=qdist([a[i],a[j],a[k]],[0,0,0]);
   let d=qdist(a,Array(6).fill(0));ck(r===2*pairs(a,Array(6).fill(0)));ck(6*d<=r&&r<=10*d&&10*(a[5]-a[0])<=r);stats.six_gap_vectors++;
 });
 let seed=8802026;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 for(let run=0;run<80;run++){
   let n=3+rand(2),K=run%4,D=Array.from({length:n},()=>[-2,0,1]),T=[];
   for(let j=0;j<1+run%4;j++){let a=rand(n),b=rand(n),c=rand(n);while(b===a)b=rand(n);while(c===a||c===b)c=rand(n);T.push([[a,b,c],can(Array.from({length:3},()=>rand(5)-2))]);}
   let cost=D.map((d,i)=>d.map((_,j)=>BigInt((i+1)*(j-1))*10n**40n+BigInt(rand(19)-9)));
   let p=()=>Array.from({length:K+1},()=>[0,null]),orig=p(),red=p();
   const add=(P,k,x)=>{let c=x.reduce((s,v,i)=>s+cost[i][D[i].indexOf(v)],0n);P[k][0]++;if(P[k][1]===null||c<P[k][1])P[k][1]=c};
   cart(D,x=>{stats.original_assignments++;let r=T.reduce((s,[v,t])=>s+qdist(v.map(i=>x[i]),t),0);if(r<=K)add(orig,r,x)});
   let DD=D.concat(D.map(d=>d.map(v=>-v)));
   cart(DD,a=>{stats.clone_assignments++;let x=a.slice(0,n),z=a.slice(n);let s=(2*K+1)*x.reduce((r,v,i)=>r+Math.abs(v+z[i]),0);
     for(let [v,t] of T)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)s+=Math.abs(x[v[i]]+z[v[j]]-(t[i]-t[j]));
     if(s<=2*K){stats.feasible_clone_assignments++;ck(x.every((v,i)=>v===-z[i]));ck(s%2===0);add(red,s/2,x)}
     else if(s%2)stats.odd_budget_rejections++;
   });
   for(let k=0;k<=K;k++){ck(orig[k][0]===red[k][0]&&orig[k][1]===red[k][1]);stats.profile_checks++}
   stats.network_cases++;
 }
 return stats
}
console.log(verify());
```

Next: determine whether a typed Port/BRC observation of admissible native force triples can be related to this relative-coordinate quotient with an exact decoder; otherwise keep force incidence independent. For the explicit coordinate-observer network, investigate adding native common-depth observations or path provenance without losing the binary lift, and independently audit/implement the R876 oracle. Do not reopen the R878 generic ternary hardness or R879 certified constant-pair result as if disproved.
