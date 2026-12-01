# EC49 — Small fixing certificates, incidence overload witnesses and complexity boundary

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Informed portable TASK research, external directed terminal cut observer; no shared CLAIM, no formal Result, no native physical transfer.

Predecessor read: c13da050d24d4eb5bc9b4a729e2152004b257861:research_notes/portable_direct/EC49_PROMISED_HIGH_LAYER_CLIQUE_HARDNESS.md, blob 14600236d782c2f8838ceec01ac45a6d3fdb70f1. Frozen historical inputs (seed 20261128, 350 models, 1002 positions and trajectories, BRC 25<=M14<=27, next 2046) unchanged. New experiments below are independent supplementary abstract-cut inputs only, not replay or repin. Current normative entry pair verified immutable global main 4e88dbb1b7df66e2fcc5e63917dc7c655054df7b and EM protocol at e29d96346aea2702e0b274691a44fefb9e93738d; P000 V4/V5, ACTIVE worldview, native and joint/residual contracts read. Backend authenticated transport but own researcher identity unconfirmed. Exact topic request r4-20261201-0833-ec49 SUCCEEDED at 2026-12-01T00:34:06.085926Z, NO_CANONICAL_PUBLICATION_DIRECTORY on the cited EM Source. LEASED read r4-20261201-0833-leased was still RUNNING at last check before this publication; terminal receipt to be recorded separately. No shared mutation.

## 1. General bounded-fixing certificate and W[P] upper bound

Let H and C be finite directed networks with common p free ports P and fixed s,t, nonnegative integer reference and nonnegative rational candidate capacities. Let h,K be projected cut values minus their respective global minima. Let T_r retain exact values <= integer r and map everything greater to TOP. Define FAIL as existence of U with T_r(h(U)) != T_r(K(U)). A partial fixing Q is a nonempty Boolean subcube of the port assignments, specified by fixed 0 and 1 ports.

Theorem. FAIL iff there exists a partial fixing of at most 2r ports such that one of these holds: (i) its two minima a=min_Q h, b=min_Q K differ and min(a,b)<=r; (ii) a=b<=r but the exact minimizer languages differ. In particular FAIL belongs to W[P] with parameter r; full fidelity belongs to co-W[P]. Together with the predecessor, general FAIL is W[1]-hard and in W[P]; exact class is open.

Proof. Either local discrepancy gives an actual bad assignment: in (i) take a minimizer for the smaller value; in (ii) take a state in the symmetric difference of the minimizer sets. Conversely start with a bad assignment U and the unrestricted cube. If neither discrepancy holds and both minima are above r, no bad assignment exists there. Otherwise minima coincide at integer j<=r and their minimizer languages coincide. If j=r then every minimizer has identical exact value and every other state is TOP on both sides; the entire cube is faithful. Thus a cube containing U and no discrepancy must have j<r, and U is outside the common minimum language. This language is a conjunction of implications on the free ports and constants s,t. Indeed max-flow residual reachability describes the minimum cuts as closed sets; projection to the visible vertices gives exactly closure under induced reachability. For sufficiency of closure take all vertices reachable from the selected visible ones (including s), and note no excluded visible vertex is reached. Fixed-port constraints are encoded by contracting into s,t or exact sufficiently large capacities; finite rational capacities are evaluated exactly. Pick an implication violated by U, force its antecedent to 1 and consequent to 0 (constants require no new fixing). The new nonempty cube contains U, excludes every former reference minimizer, and its integer reference minimum increases by at least one. Starting at j=0, after at most r such steps one of the two discrepancies must occur. Each step fixes at most two ports. This proves the assertion, including r=0 and forced ports.

The certificate can be checked with exact polynomial-time min-cut and residual reachability (or test every implication by an additional constrained min-cut). Rational denominators can be cleared using their product with bit length at most the total input encoding length. Guess at most 2r indices and their signs, using O(r log(p+2)) nondeterministic bits, then check deterministically in polynomial time. This is the standard bounded-nondeterminism characterization of W[P]; alternatively encode the polynomial verifier as a circuit with 2r one-hot guess groups padded by dummy positions and weighted satisfiability parameter 2r. No W[1] membership follows for unrestricted inputs since the verification can depend globally on the guessed fixing. The previous recursive XP algorithm is consistent with this result; at j=r equal languages are a terminal success without another branch.

## 2. Exact incidence overload criterion

Generalize the predecessor's candidate network: a finite indexed set E of unit-ingress edge ports, each e has a nonempty explicitly listed resource neighborhood N(e) in V, and each resource v has arbitrary positive rational capacity c_v. Candidate arcs p_e->a_e and a_e->b_v (v in N(e)) have capacity 1; b_v->y has capacity c_v. Reference arcs p_e->y have capacity 1. Fixed s,t isolated. When y=1 both values are zero. When y=0 let S be the selected ports, define C(T)=sum of c_v over the union N(T) for T subset S. Then h(S)=|S| and K(S)=min_{T subset S} (|S minus T|+C(T)). This follows by the predecessor's exact cut argument, which holds for arbitrary nonempty neighborhoods and positive capacities: for fixed selected resource set W, each selected ingress costs zero iff N(e) subset W and otherwise costs one; minimize |{e in S:N(e) not subset W}|+sum_{v in W} c_v. This proves both formulas without ideal capacities. K<=h, and K is monotone in S. Same zero language holds since each neighborhood is nonempty and each resource has positive capacity.

Theorem. FAIL iff there exists nonempty T subset E such that |T|<=r+1, C(T)<=r and C(T)<|T|. If a connected witness is required, T can additionally be connected in the port intersection graph I (edges share at least one resource). Proof: for any failing S the minimizing T has C(T)<=K(S)<=r and |T|>C(T), since K(S)<|S| in both low and high failures. If |T|>r+1, keep any r+1 of its ports, decreasing C(T) to <=r, retaining strict overload. Conversely such T itself fails: if |T|<=r then K(T)<=C(T)<|T|, otherwise |T|=r+1 and K(T)<=r. To obtain connectedness, split T into connected components in I[T]. Their resource unions are disjoint; hence C(T) and cardinality are additive. One component has strict overload and its cost is <=r. Its size is still <=r+1. r=0 cannot fail under positive capacities. These are joint union costs, not independent marginal capacity tests.

Algorithmic consequences. If I has maximum degree delta, enumerate all connected subsets of size at most r+1 using rooted depth-first tree walks of length at most 2r (every connected subset has a spanning tree). With d=max(1,delta), time O(|E| sum_{i=0}^r d^(2i) poly(L)) including graph construction and exact rational union-cost checks. Thus FAIL and fidelity are FPT(r,delta) even for unbounded neighborhood arity, arbitrary rational weights and unbounded projected zero-language degree. If each neighborhood has arity <=q and each resource occurs in <=f ports, delta<=q(f-1), giving FPT(r,q,f). This parameter acts on hidden overlap, unlike the earlier projected-star degree. No claim that all networks admit this representation efficiently.

Exact profile quotient. Group resources by their complete incidence profile P_v={e:v in N(e)} and replace each group by one resource with summed capacity; isolated profile may be deleted. For every T, a whole group is hit or not hit together, so C(T) is unchanged, and therefore K(S) is unchanged for all S. This also preserves any future port-only restrictions and unary port cost additions evaluated by minimization over the same projected cut function. It does not preserve individual hidden-resource observations or updates that distinguish members of a group. This is a scoped joint-coordinate factorization, not erasure based on equal marginal weights.

## 3. Exact W[1] class for bounded-arity uniform-resource incidence

For the incidence model with a common positive rational capacity d for all resources and explicit neighborhood size <=q, FAIL is W[1]-complete with parameter r+q; fidelity is co-W[1]-complete. For fixed q>=2, the same holds with parameter r alone (hardness already at q=2). Proof of membership: for each t<=r+1, enumerate arities of t ordered port slots and equivalence partitions of their total <=q(r+1) resource positions. No equal positions inside a slot, since each neighborhood is a set. Keep precisely patterns with v equivalence classes such that d*v<=r and d*v<t, compared exactly. Each pattern asks for t distinct input port IDs realizing the prescribed equality AND inequality pattern on resource positions. Construct t-colored graph whose color i consists of all input port IDs of the required arity, using a deterministic ordering of each neighborhood. Between two colors keep a pair iff their IDs differ and all cross-slot position comparisons match the partition. A multicolored clique is exactly a realizing tuple. Pad to r+1 colors with dummy vertices (or to min(r+1,|E|) if desired) and take disjoint union of the pattern graphs; a clique of the common size in this union is equivalent to any witness. The number of patterns depends only on r+q, each graph is polynomial in L with constant exponent, and the target clique size is parameter bounded. This is an FPT many-one reduction, not a guess-and-global-check argument. For r=0 decide directly. W[1]-hardness follows from the read predecessor's promise-preserving reduction with q=2 and d=(binom(k,2)-1)/k.

## 4. ETH exponent and a matching calibrated-family algorithm

Write L for binary input size. The predecessor reduction has r=binom(k,2)-1=Theta(k^2) and L polynomial in input graph size and log k. By the standard ETH lower bound for k-Clique (no f(k)n^{o(k)} time), no f(r)L^{o(sqrt(r))} deterministic algorithm for general FAIL or fidelity, even under the predecessor's low-layer promise and unit reference star. Scaling to integer capacities gives the weaker exponent r'^{1/3} for that scaled family. Conditional lower bounds only.

For the calibrated family d=r/k with r=binom(k,2)-1, the overload witness implies |N(T)|<=floor(r/d)=k. Thus enumerate resource subsets W of size <=k and count all edges whose neighborhoods lie in W. In general the incidence model has an equivalent resource-set criterion: a W with sum_{v in W} c_v<=r and number of fully contained edge ports > sum_{v in W} c_v. Necessity take W=N(T); sufficiency choose all contained edge ports, whose union costs <=cost(W), then truncate as above. The calibrated uniform family consequently has algorithm L^{O(sqrt(r))}, matching the ETH exponent order on that family (not a matching upper bound on general networks). More generally, for uniform d>0 enumerate up to floor(r/d) resources if advantageous; the upper bound uses the smaller of r+1 edge slots or floor(r/d) resource slots, capped by input size. 

References for external standard facts: Chen, Flum, Grohe, Machine-based methods in parameterized complexity theory, TCS 339 (2005), 167–199, DOI 10.1016/j.tcs.2005.02.003 (bounded nondeterminism / W[P]); Chen, Huang, Kanj, Xia, Strong computational lower bounds via parameterized complexity, JCSS 72 (2006), 1346–1367, DOI 10.1016/j.jcss.2006.04.007 (Clique exponent lower bound); Downey and Fellows, Parameterized Complexity, Springer 1999 (Clique W[1]-complete). Bibliographic and abstract searches checked this round; no full-paper independent proof review claimed.

## 5. Supplementary exact computations

Deterministic integer BigInt arithmetic, common denominator D=10^35+19. All labeled simple graphs on 1..4 resource vertices, five uniform capacities; additionally 360 deterministic generated weighted hypergraphs (1..5 resources, 1..7 indexed nonempty ports; repeated neighborhoods allowed). For each state compare resource-set cuts, subset union-cost representation and profile quotient; for every integer radius from 0 to m check direct fidelity versus bounded witness and connected-set enumeration. Separately generate small arbitrary directed networks with fixed s,t, p<=5, 1..3 hidden nodes, rational candidate; compare exhaustive projected fidelity with existence of partial-fixing certificate for r=0..3. In this test some pairs use exact reference values as candidate; the generated altered non-cut arrays are deliberately excluded. General network raw-cut count includes generating the discarded reference network arrays; no theorem is asserted for them. All general certificate cases use exact cut-derived arrays or identical copy. Finite tests support but do not replace general proofs. No large-scale timing measured.

Actual output:
```json
{
  "incidenceModels": 735,
  "portStates": 16020,
  "coverageSubsetChecks": 172439,
  "resourceCutChecks": 209538,
  "profileCompressionChecks": 172439,
  "radiusChecks": 3169,
  "failures": 1585,
  "connectedWitnesses": 1585,
  "connectedWalks": 63262,
  "generalNetworkPairs": 135,
  "generalRawCuts": 19516,
  "generalRadiusChecks": 540,
  "partialCells": 23034,
  "generalFailures": 329,
  "assertionFailures": 0
}
```

Executable JavaScript (Node.js or other ES2020 host):
```javascript
function check(){
 const o={incidenceModels:0,portStates:0,coverageSubsetChecks:0,resourceCutChecks:0,profileCompressionChecks:0,radiusChecks:0,failures:0,connectedWitnesses:0,connectedWalks:0,generalNetworkPairs:0,generalRawCuts:0,generalRadiusChecks:0,partialCells:0,generalFailures:0,assertionFailures:0};
 let seed=20261201; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
 const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};const ck=(x,m)=>{if(!x)throw Error(m)};
 const D=10n**35n+19n;
 function run(es,w){
  const m=es.length,n=w.length,N=1<<m,V=1<<n;let union=Array(N).fill(0),sum=Array(V).fill(0n);
  for(let a=1;a<V;a++){let b=a&-a;sum[a]=sum[a^b]+w[31-Math.clz32(b)]}
  for(let s=1;s<N;s++){let b=s&-s;union[s]=union[s^b]|es[31-Math.clz32(b)]}
  let prof=new Map();for(let v=0;v<n;v++){let p=0;for(let e=0;e<m;e++)if(es[e]>>v&1)p|=1<<e;prof.set(p,(prof.get(p)||0n)+w[v])}
  let adj=es.map((e,i)=>es.map((f,j)=>i!==j&&(e&f)?j:-1).filter(j=>j>=0));
  const cost=s=>sum[union[s]];
  const K=Array(N).fill(0n);
  for(let s=0;s<N;s++){
   let best=D*BigInt(pop(s)),b2=best,b3=best;
   for(let t=s;;t=(t-1)&s){
    let c=cost(t),c3=0n;for(const [p,a] of prof)if(p&t)c3+=a;
    ck(c===c3,"profile");o.profileCompressionChecks++;
    const v=D*BigInt(pop(s^t))+c;if(v<best)best=v;
    const v3=D*BigInt(pop(s^t))+c3;if(v3<b3)b3=v3;
    o.coverageSubsetChecks++;if(!t)break
   }
   for(let W=0;W<V;W++){let c=sum[W];for(let e=0;e<m;e++)if((s>>e&1)&&(es[e]&W)!==es[e])c+=D;if(c<b2)b2=c;o.resourceCutChecks++}
   ck(best===b2&&best===b3,"projection");K[s]=best;o.portStates++;
  }
  for(let r=0;r<=m;r++){
   let bad=false,small=false,connected=false;const R=D*BigInt(r);
   for(let s=0;s<N;s++){
    let t=pop(s),h=D*BigInt(t);
    if(t<=r?K[s]!==h:K[s]<=R)bad=true;
    if(t<=r+1&&cost(s)<=R&&cost(s)<h)small=true;
   }
   // Enumerate connected vertex sets by growing along the intersection graph.
   const seen=new Set();function visit(s){if(seen.has(s))return;seen.add(s);o.connectedWalks++;let t=pop(s);if(cost(s)<=R&&cost(s)<D*BigInt(t))connected=true;if(t===r+1)return;for(let i=0;i<m;i++)if(s>>i&1)for(let j of adj[i])if(!(s>>j&1))visit(s|(1<<j))}
   for(let i=0;i<m;i++)visit(1<<i);
   ck(bad===small&&bad===connected,"radius witness");o.radiusChecks++;if(bad){o.failures++;o.connectedWitnesses++}
  }o.incidenceModels++;
 }
 for(let n=1;n<=4;n++){let all=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)all.push((1<<i)|(1<<j));for(let G=0;G<(1<<all.length);G++)for(let d of [D/3n,D/2n,D,D+1n,2n*D])run(all.filter((_,i)=>G>>i&1),Array(n).fill(d))}
 for(let z=0;z<360;z++){let n=1+rnd(5),m=1+rnd(7),es=Array.from({length:m},()=>1+rnd((1<<n)-1)),w=Array.from({length:n},()=>[1n,D/3n,D/2n,D,D+1n,2n*D][rnd(6)]);run(es,w)}
 function network(p,b,scale){let n=p+b+2,a=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rnd(5)===0)a.push([u,v,scale===1n?BigInt(1+rnd(3)):[1n,D/2n,D,D+1n,2n*D][rnd(5)]]);let vals=[];for(let s=0;s<(1<<p);s++){let best=null;for(let x=0;x<(1<<b);x++){let mask=s|(x<<p)|(1<<(p+b)),c=0n;for(let [u,v,w] of a)if((mask>>u&1)&&!(mask>>v&1))c+=w;if(best===null||c<best)best=c;o.generalRawCuts++}vals.push(best)}let base=vals.reduce((a,b)=>a<b?a:b);return vals.map(v=>v-base)}
 for(let z=0;z<180;z++){
  let p=1+rnd(5),b=1+rnd(3),N=1<<p,H=network(p,b,1n).map(v=>D*v),K=z%4===0?H.slice():network(p,b,D);
  if(z%4===1){K=H.slice();let i=rnd(N);K[i]+=1n;let base=K.reduce((a,b)=>a<b?a:b);K=K.map(v=>v-base)} // altered array is not necessarily cut-realizable; excluded from general theorem test below.
  if(z%4===1)continue;
  for(let r=0;r<=3;r++){
   let R=D*BigInt(r),bad=H.some((h,i)=>h<=R?h!==K[i]:K[i]<=R),cert=false;
   for(let mask=0;mask<N;mask++){if(pop(mask)>2*r)continue;for(let val=mask;;val=(val-1)&mask){
    let a=null,b=null;for(let s=0;s<N;s++)if((s&mask)===val){if(a===null||H[s]<a)a=H[s];if(b===null||K[s]<b)b=K[s]}
    if(a<=R||b<=R){if(a!==b)cert=true;else for(let s=0;s<N;s++)if((s&mask)===val&&((H[s]===a)!==(K[s]===b)))cert=true}
    o.partialCells++;if(!val)break
   }}
   ck(bad===cert,"general bounded fixing certificate");o.generalRadiusChecks++;if(bad)o.generalFailures++;
  }o.generalNetworkPairs++;
 }
 return o;
}
console.log(JSON.stringify(check(),null,2));
```

## 6. Continuation

General FAIL lies between W[1]-hard and W[P]; decide whether general bounded-fixing verification can be compiled into locally checkable relations or whether a stronger hardness is possible. For arbitrary incidence weights the same exact connected witness works, but W[1] membership without uniform costs is open here. Investigate overlap structures weaker than bounded intersection degree, e.g. bounded degeneracy or incidence separators; the calibrated clique family is a required obstruction. No native experiment or BRC front modification; preserve original scientific pins and the earlier proof files. Activity association and canonical integration pending; independently review this note and its predecessor before admission.
