# EC49 — Linear-radius ETH lower bound and bounded-resource-frequency W[1] completeness

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External terminal-cut observer only; no native transfer, no shared CLAIM, no formal Result.

Predecessor: 87d4f18abc89bc980afc7b7337e8c79ce9f3d19a:research_notes/portable_direct/EC49_SMALL_FIXING_AND_INCIDENCE_OVERLOAD_COMPLEXITY.md (blob 958f2653829e56a3c5829314b689d21326d380da), actually read. Preserve frozen historical science (seed 20261128, 350 models, 1002 positions and trajectories, BRC 25<=M14<=27, next 2046); no replay, new native experiment or repin. Current normative snapshots GK main cea3e7de52998b232a08ab591718bd42be234845 and EM main 0afc64c7aca5db113a082c955c6953489915db0b. P000, worldview, joint/residual constraints consulted. Backend transport authenticated; researcher identity unconfirmed; exact topic lookup r4-20261201-0927-ec49 SUCCEEDED with NO_CANONICAL_PUBLICATION_DIRECTORY at EM snapshot above, 2026-12-01T01:29:33.631754Z. Original LEASED query r4-20261201-0927-leased was RUNNING on last read; consume that receipt separately. No shared state mutation.

## 1. Result: tight linear ETH exponent for the general problem

Let FAIL be existence of a port assignment U for which T_r(h(U)) != T_r(K(U)), where h is the normalized integer reference terminal cut, K the normalized rational candidate terminal cut, T_r retains exact values <=r and replaces larger values by TOP. The previous construction had radius Theta(k^2) from k-Clique and required resources of unbounded occurrence. We now reduce with r=k, even in an incidence network with uniform positive resource capacity, each resource adjacent to at most two ports, unit reference star, same zero language, and candidate DAG.

Given a simple graph G=(V,E), n=|V|, 2<=k<=n (trivial other cases handled separately), define D=4kn^2, B=D+k(k-1)-1, W=2k. Put one unit-ingress port p_v per graph vertex and common port y; reference p_v->y has capacity one. Candidate incidence model from predecessor: p_v->a_v of capacity one; a_v->b_z capacity one for each resource z in N(v); b_z->y capacity 1/D. For each edge ij introduce W distinct shared resources adjacent to precisely i,j. For each vertex i introduce B-W deg(i) private resources adjacent to it only. Private count strictly positive since B-W(n-1)>0. Every neighborhood has B resources, every resource occurs once or twice, and graph size O(nD+n^2 W)=O(kn^3), polynomial even when explicitly expanded. Fixed s,t isolated, so both global minima are zero. The overlap graph on vertex ports is exactly G. All capacities have polynomial binary encoding length.

When y=1 both residuals zero. When y=0 and S denotes selected vertex ports, reference h(S)=|S| and predecessor incidence theorem gives
  K(S)=min_{T subset S} (|S minus T|+C(T)),
where C(T) is the capacity of the union of all resources in neighborhoods of T. (For fixed selected resource set, each selected ingress port costs zero iff all its resources are selected and otherwise one; optimize to obtain formula.) Each resource has occurrence <=2, so for t=|T| and e(T) induced graph edge count:
  D C(T)=B t-W e(T).
Consequently
  D(C(T)-t)= k[t(k-1)-2e(T)]-t.
For t<k and t>0 this is at least t[k(k-t)-1]>0. At t=0 it is zero. At t=k the expression is -k for a clique, and >=k otherwise (at least one missing edge). For every T, since e(T)<=n(n-1)/2 and B>=D, C(T)>=t-2k e(T)/D >t-1/4. Therefore for every S,
  |S|-1/4 < K(S)<=|S|.
(Strict lower bound follows for all finite choices T, including empty.) In particular all h>k remain TOP, and all h<k have exact equality because all nonempty T subsets of S have positive surplus. If |S|=k, proper T have nonnegative surplus, so K(S)=k-k/D exactly when S is a k-clique, and K(S)=k otherwise. Thus the complete set of failing port states is exactly y=0 with a k-clique selected. Same zero language follows directly and K<=h globally. This is a stronger lower-layer promise h<r, but NOT the earlier high-layer promise h<=r; here errors occur at the critical low layer, with tiny rational deficit k/D. Scaling by D would make capacities integral but r' depends on n, so this does not prove a linear-radius ETH bound for all-integer networks or the fully low-layer-faithful high-layer subproblem.

Thus FAIL is W[1]-hard with r=k. Standard k-Clique ETH lower bound (no f(k)n^{o(k)} time) implies no f(r)L^{o(r)} algorithm for FAIL or fidelity, even on the above uniform frequency-two incidence family. The earlier general bounded-fixing algorithm has L^{O(r)} upper bound. These match in exponent order for general rational fidelity, conditional on ETH. The previous promised high-layer lower bound remains separate at exponent sqrt(r).

References for external complexity facts: Chen, Huang, Kanj, Xia, Strong computational lower bounds via parameterized complexity, JCSS 72 (2006), 1346–1367, DOI 10.1016/j.jcss.2006.04.007; current corroborating lecture including grouping-clause proof https://iuuk.mff.cuni.cz/~koutecky/paralg2627-graph/lecture-2-proving-the-hard-side.html ; standard W[1]-complete Clique/Multi-Colored Clique (Cygan et al., Parameterized Algorithms, Springer 2015). No independent proof review claimed.

## 2. Exact W[1] membership for every fixed resource frequency f, uniform capacity, unbounded neighborhood arity

Let m denote explicit resource count, E the indexed ports, d>0 the common rational capacity, each resource occurring in at most a fixed constant f neighborhoods. By the predecessor overload criterion, FAIL iff a nonempty T of size t<=r+1 has C(T)<=r and C(T)<t. Unlike the previous bounded-neighborhood-arity result, we now permit arbitrarily large neighborhoods.

For t ordered distinct port slots x_1,...,x_t use exact truncated inclusion-exclusion:
  C(T)/d = sum_{nonempty I subset [t], |I|<=f} (-1)^{|I|+1} a_I,
  a_I=|intersection_{i in I} N(x_i)|.
All intersections of >f distinct slots are empty. This preserves joint relations through order f; in particular for f=2 the sufficient coordinate is singleton cardinalities and pair intersections. It preserves the complete projected cut function, and any subsequent port-only fixing or additive port charges followed by minimization; individual resource updates are outside this quotient.

For membership, enumerate t<=min(r+1,|E|) (r=0 immediate). Use t port-ID variables, pairwise inequality constraints, and one variable a_I in [0,m] for each I of size at most f. Extensional relation between a_I and its selected |I| port IDs gives the exact intersection cardinality. Enumerate these relations in O(|E|^f poly(L)) time (f fixed; no FPT(r+f) claim for variable f). Order all J<=2^t terms and introduce prefix sums s_j in integer interval [-Jm,Jm], s_0=0. Each arithmetic constraint s_j=s_{j-1}+sign(I_j)*a_{I_j} is an explicit ternary relation, polynomial in m times a parameter-only factor. Last sum s_J must satisfy d*s_J<=r and d*s_J<t, exactly via integer numerator/denominator comparison. Number of variables and constraints depends only on r and fixed f; each relation has arity at most max(f+1,3). Reduce to Multi-Colored Clique: one color per constraint (include a unary domain constraint for each variable if needed), one vertex per satisfying local tuple, with edges between different colors iff they agree on all common variables. A clique selecting one per color is exactly a consistent satisfying assignment. Pad each t case to a common parameter-bounded number of colors with universally compatible dummies and take disjoint union of cases; a clique of the common size exists iff any case satisfies. This is an explicit FPT many-one reduction for fixed f, not merely bounded nondeterminism. For f>=2 hardness follows from section 1, and fidelity is co-W[1]-complete; for f=1 union costs additive and checking each singleton against unit reference is sufficient for r>=1 (r=0 always faithful). Uniform capacity is material to the polynomial prefix-sum domains; arbitrary binary rational weights are not covered by this membership argument.

## 3. Exact evidence

Executed deterministic integer arithmetic in an ES2020 JavaScript host. All labeled graphs on 1..5 vertices, all k=2..n, plus 80 deterministic generated graphs on 8..12 vertices. Count resource copies via exact profile multiplicity (no explicit expanded-network maxflow run). All integers are exactly representable in this finite test; D<=6912 and values well below 2^53. Compare independent private/shared resource union sum with closed formula, direct subset minimum against subset min-transform for all small instances, and exact claimed layer values for all cases. Finite checks support the proof, not a substitute for it. No runtime performance claim, no native BRC computation.

Actual output:
```json
{"graphs":1099,"instances":4386,"states":261256,"unionChecks":261256,"subsetChecks":1011330,"lowLayerChecks":155234,"highLayerChecks":65109,"criticalLayerChecks":40913,"cliqueInstances":1850,"failingStates":7601,"assertionFailures":0}
```

Executable code:
```javascript
function run(){
 let out={graphs:0,instances:0,states:0,unionChecks:0,subsetChecks:0,lowLayerChecks:0,highLayerChecks:0,criticalLayerChecks:0,cliqueInstances:0,failingStates:0,assertionFailures:0};
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const pop=x=>{let c=0;for(;x;x&=x-1)c++;return c};
 function instance(n,E,k,brute){
  const D=4*k*n*n,B=D+k*(k-1)-1,W=2*k,N=1<<n,deg=Array(n).fill(0);
  for(const [i,j] of E){deg[i]++;deg[j]++}
  const priv=deg.map(x=>B-W*x);ck(priv.every(x=>x>0),"private positive");
  let C=Array(N),F=Array(N),clique=false;
  for(let s=0;s<N;s++){
   let t=pop(s),e=0,u=0;
   for(let i=0;i<n;i++)if(s>>i&1)u+=priv[i];
   for(const [i,j] of E){const a=(s>>i)&1,b=(s>>j)&1;if(a||b)u+=W;if(a&&b)e++}
   ck(u===B*t-W*e,"union formula");out.unionChecks++;
   C[s]=u;F[s]=u-D*t;
   const isClique=t===k&&e===k*(k-1)/2;
   if(t<k)ck(F[s]>=0,"lower layers");
   if(t===k){ck((F[s]<0)===isClique,"critical overload");if(isClique)clique=true}
   if(t>k)ck(u>D*k,"large union");
  }
  for(let i=0;i<n;i++)for(let s=0;s<N;s++)if(s>>i&1)F[s]=Math.min(F[s],F[s^(1<<i)]);
  let fail=false;
  for(let s=0;s<N;s++){
   let t=pop(s),K=D*t+F[s],h=D*t;
   if(brute){let q=Infinity;for(let a=s;;a=(a-1)&s){q=Math.min(q,D*(t-pop(a))+C[a]);out.subsetChecks++;if(!a)break}ck(q===K,"subset min")}
   let internal=0;for(let [i,j] of E)if((s>>i&1)&&(s>>j&1))internal++;
   let critical=t===k&&internal===k*(k-1)/2;
   ck(K<=h,"upper side");
   if(t<k){ck(K===h,"low");out.lowLayerChecks++}
   if(t>k){ck(K>D*k,"high");out.highLayerChecks++}
   if(t===k){ck(K===(critical?h-k:h),"critical value");out.criticalLayerChecks++}
   let bad=t<=k?K!==h:K<=D*k;ck(bad===critical,"exact failing states");if(bad){fail=true;out.failingStates++}out.states++;
  }
  ck(fail===clique,"decision");out.instances++;if(clique)out.cliqueInstances++;
 }
 for(let n=1;n<=5;n++){let all=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)all.push([i,j]);for(let g=0;g<(1<<all.length);g++){let E=all.filter((_,i)=>g>>i&1);out.graphs++;for(let k=2;k<=n;k++)instance(n,E,k,true)}}
 let seed=20261201;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 for(let z=0;z<80;z++){let n=8+z%5,E=[],k=2+z%(n-1),density=(1+z%9)/10;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<density||z%10===0&&i<k&&j<k)E.push([i,j]);instance(n,E,k,false)}
 return out;
}
console.log(JSON.stringify(run()));
```

## 4. Next question

General FAIL W[1]-hard and in W[P]; still decide general membership/hardness. The linear ETH exponent is now settled up to constants for rational exact full fidelity, not for integral-only capacity or the promised high-layer problem. Can the latter attain linear-radius reduction without a tiny rational low-layer defect? For arbitrary rational incidence weights and fixed frequency, investigate locally checkable weighted arithmetic (or stronger parameter complexity obstruction); explicit fixed-f uniform proof already resolves one substantial case. No formal Result/review/activity association claimed; independent audit before canonical integration.
