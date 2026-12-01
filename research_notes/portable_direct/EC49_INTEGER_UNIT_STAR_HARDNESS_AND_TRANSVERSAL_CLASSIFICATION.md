# EC49 — Integral unit-star hardness and exact integer-incidence classification

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External terminal cut observer; no native BRC execution or transfer. Informed portable TASK research; actual researcher identity unconfirmed; no shared CLAIM or formal Result.

Source inputs: actual predecessor f56faf24634731453a0083ac601bb0c3c989cea9:research_notes/portable_direct/EC49_HEAVY_OVERLAP_GAP_FPT.md (blob 6ab232af7004849acc3127dd3ae4b5ff046c0861); earlier promised hardness c13da050d24d4eb5bc9b4a729e2152004b257861:research_notes/portable_direct/EC49_PROMISED_HIGH_LAYER_CLIQUE_HARDNESS.md (blob 14600236d782c2f8838ceec01ac45a6d3fdb70f1). Preserve historical frozen seed 20261128, 350 models, 1002 positions and trajectories, BRC 25<=M14<=27, next physical 2046; no replay or repin. Current normative snapshots GK main b57704a8ab8353ba503b617bf50aba5f80c3df0b and EM main fe1568ec7bd2b484a19db1475e4a776800ed4664 (protocol blob 2d02155f580b582c0f900ae2be45ed14c22fe41d). P000, heartbeat, joint relation, residual preservation and ACTIVE worldview read. This independent continuation does not claim a native model correspondence. Exact topic r4-20261201-0332-ec49-topic SUCCEEDED, no canonical publication directory at that EM Source at 2026-12-01T03:34:44.191095Z; no owner authority. LEASED query r4-20261201-0332-owner-read pending at last observation before proof; consume original receipt, not replay.

## 1. Exact scope and improvement

Reference H is a directed unit star, with free center y and free leaves e, fixed s,t isolated. When y is excluded, h(S)=|S|. When y is included, h=K=0. Candidate C is the incidence DAG from predecessor, with leaf ingress e->a_e capacity 1, a_e->b_v capacity 1 for each resource in N(e), and b_v->y capacity c_v. Every N(e) is nonempty; c_v positive integer. The normalized projected cut is K(S)=min_{T subset S} (|S minus T|+C(T)), C(T)=sum_{v in union_{e in T} N(e)} c_v. Observer T_r(x)=x for x<=r and TOP for x>r. The previous note proves a general criterion: failure iff a nonempty T exists with |T|<=r+1, C(T)<=r and C(T)<|T|. Previous integer hardness used scaling by k, giving reference edge capacity k and radius Theta(k^3). Here the reference stays unit, all candidate capacities integer, the radius Theta(k^2), every port touches exactly three resources, and all lower layers are faithful. We also obtain W[1] membership for integer incidence with arbitrary binary weights and no fixed arity/frequency bound.

## 2. Integer common-resource shift: promised hardness

Take k-Clique with even k>=4 (the restriction is W[1]-hard: if k is odd add one universal vertex and increase target by 1; small k are polynomial). Write M=k(k-1)/2, r=M-1, d=(k-2)/2, c=k/2-1. For each edge e={u,v} of the simple input graph, create one leaf port and its incidence ingress. Resources are all original vertices, each of capacity d, plus one common resource z of capacity c. Set N(e)={u,v,z}. For any nonempty T, C(T)=d |N_G(T)|+c. C(empty)=0. All capacities positive integers, and d*k+c=M-1.

Literal candidate DAG: for each e, ingress arc of capacity 1, three resource arcs of capacity 1, and each resource-to-y arc of capacity d or c. The incidence formula follows by optimizing ingress: when a leaf is selected, the minimum ingress cost is zero iff all its resources are selected, otherwise one; when unselected, leave its ingress unselected. Minimize over resource selections, or equivalently over covered selected leaves T. This also shows K is monotone in S. Zero language identical: when y is excluded, K(S)>0 for nonempty S since all resource weights positive; when y included choose all hidden nodes. Reachability between free ports is exactly leaf->y and there are no other implications. K<=h globally by T empty.

Density lemma: let t=|T|<=M and v=|N_G(T)|. If T nonempty and v<k, then t<=v(v-1)/2<=dv<C(T) since c>=1. If v=k, C(T)=M-1, hence t>C(T) iff t=M, forcing all edges of a k-clique. If v>k then C(T)>=M-1+d>=M, impossible for t<=M. T empty is nondeficient. Thus every S with |S|<=r is exactly faithful for every graph. If G has a clique, choose its M edges: all proper T are nondeficient, the whole set costs M-1, so K(S)=r<h(S)=r+1. If G has no clique then every S with |S|<=M is exactly faithful; every larger S contains a size-M subset, so K(S)>=M>r by monotonicity. Empty graphs and |E|<M are covered.

Therefore promised high-layer failure is W[1]-hard, and full fidelity co-W[1]-hard, even with a unit reference star and an integer candidate of resource arity exactly 3 and identical projected zero language. Input size polynomial; r=Theta(k^2). Replacing each resource-to-y integer capacity m by m internally vertex-disjoint directed two-edge paths of unit capacity preserves every projected cut exactly: each path contributes 1 iff its endpoint bits cross in forward direction, after minimizing its own middle vertex. This yields simple DAGs with every positive arc of capacity 1 on both sides, same r, same projected zero language, polynomial output (m=O(k)). Arity statement applies to original weighted-resource representation; unit-arc expansion is a separate graph representation. No bounded-frequency claim: common z and vertex resources can have high frequency.

Standard external basis: Clique is W[1]-complete and has no f(k)n^{o(k)} algorithm unless ETH fails; Chen, Huang, Kanj, Xia, Strong computational lower bounds via parameterized complexity, JCSS 72 (2006), DOI 10.1016/j.jcss.2006.04.007; also Marx, Can You Beat Treewidth?, Theory of Computing 6 (2010), Theorem 1.5, https://toc.cs.uchicago.edu/articles/v006a005/. Hence even all-unit promised networks and integer full fidelity exclude f(r)L^{o(sqrt(r))} unless ETH fails. This improves the radius in the old integer scaling and does not establish a linear-r ETH bound for integer capacities.

## 3. Exact W[1] membership for arbitrary integer incidence

Parameter r; r=0 trivial since resources nonempty/positive. Use exact bounded witness criterion above. Preprocess: remove ports with C({e})>r from *witness search* (not from the original network), since C is monotone. Every remaining port touches at most r distinct resources, each with integer weight in [1,r]. Fix a deterministic ordering of each neighborhood. A witness has t<=r+1 distinct ports. Construct a finite disjunction of multicolored clique instances as follows.

Guess t in [1,r+1], lengths l_i in [1,r], an equivalence relation on the sum l_i<=r(r+1) labeled incidence positions (no two slots in a single list equal), and a positive integer weight in [1,r] for each equivalence class. Retain guesses whose sum of class weights is <=r and <t. The number of guesses is a computable function of r only, independent of input. For each color i create a vertex for each port whose sorted list has length l_i and whose resource weights match all its guessed slot weights. Connect vertices of different colors iff they represent distinct ports and every pair of slots from those two lists names the same actual resource exactly when the guess declares them equivalent. Do not connect same-color vertices. A multicolored clique of size t realizes the entire guessed equivalence relation (pairwise checks cover all cross-list pairs; within lists distinctness is guaranteed). Its exact weighted union equals the guessed class sum. Conversely any witness induces such lengths, weights and equality pattern and hence a clique. Each graph costs at most O(p^2 r^2) comparisons with polynomial bit cost, where p=number of ports. Combine the disjunction into one ordinary Clique instance of size r+1 target: pad each component with r+1-t private universal dummy vertices mutually adjacent, keep components disjoint; graphs are t-partite so no clique larger than t before padding. For r>=1 a target clique lies in one component. Size and time f(r)poly(L). This proves W[1] membership for integer incidence failure and co-W[1] membership for fidelity. The above hardness gives completeness, even within arity<=3. The promised high-error restricted decision also has W[1] membership by retaining only t=r+1 and class sum=r under the low-layer promise, and the reduction supplies hardness. This promise membership is a W[1] algorithm/reduction correct on promise inputs, not a promise certification.

## 4. Hall/transversal matroid coordinate

For any positive integer incidence model let p=|E|. Replace resource v by min(c_v,p) distinct unit slots, each adjacent in a bipartite graph to every port using v. This expansion is polynomial even with arbitrary binary weights: at most p slots per original resource and p times the original incidence edges. For every S, maximum matching of ports in S into slots equals min_{T subset S} (|S minus T|+slot_count(N(T))) by max-flow/min-cut (or Hall deficiency theorem). Truncating c_v at p cannot alter the original min: any T meeting a truncated resource pays at least p, while the T empty term costs |S|<=p; all other terms unchanged. Thus matching rank equals K(S) exactly, simultaneously for every port subset. Equivalently K is the rank function of the transversal matroid represented by this bipartite graph. With the usual convention of infinite girth for a free matroid, full T_r fidelity is equivalent to matroid girth>r+1. Proof: if any dependent set has size<=r+1 then its rank is <=size-1<=r, hence fails; otherwise every subset of size<=r+1 is independent and every larger subset has rank>=r+1 by monotonicity. Under low-layer promise, a high-layer failure means girth exactly r+1. Therefore small Hall obstructions / transversal matroid circuits are an exact coordinate for this integer family. It preserves all projected cut values and hence port fixed-subset minimization and port unary-cost addition; no claim about independently observing hidden resources. The representation does not remove the known W[1] hardness. This supplies a complete parameterized classification for the incidence family, not for general directed projected cut networks. Previous FPT(r,f) under bounded frequency remains intact.

## 5. Actual exact supplementary finite checks

All labeled simple graphs n=1..5, k=4 and 6, all selected edge states, direct T enumeration and independent resource-set cut enumeration, plus an augmenting-path maximum matching on expanded slots. Also deterministic generated graphs n=6,7 including complete and one-edge-deleted graphs, k=4,6,8, checking empty/full/singleton/complement/sampled port states and including all target clique edge sets so existence is witnessed; no complete state enumeration claimed there. Arithmetic is exact integer JS Number in this bounded domain (n<=7, <=21 edge bits, weights <=3). No native computation; no proof of arbitrary network membership. Actual execution output:

```json
{
  "exhaustiveGraphParameterPairs": 2198,
  "sampledGraphParameterPairs": 144,
  "cliqueYes": 98,
  "cliqueNo": 2244,
  "portStates": 129349,
  "coverageSubsets": 2105482,
  "resourceCuts": 4759660,
  "matchingChecks": 129349,
  "lowPromiseChecks": 122698,
  "highErrorStates": 281,
  "zeroChecks": 129349,
  "assertionFailures": 0
}
```

Runnable code:
```javascript
function experiment(){
 const pop=x=>{let a=0;for(;x;x&=x-1)a++;return a};
 const out={exhaustiveGraphParameterPairs:0,sampledGraphParameterPairs:0,cliqueYes:0,cliqueNo:0,portStates:0,coverageSubsets:0,resourceCuts:0,matchingChecks:0,lowPromiseChecks:0,highErrorStates:0,zeroChecks:0,assertionFailures:0};
 const ck=(x,m)=>{if(!x)throw Error(m)};
 function model(n,es,k,exhaust){
  const M=k*(k-1)/2,r=M-1,d=(k-2)/2,c=k/2-1,m=es.length;
  const cost=(v)=>v===0?0:d*v+c;
  let clique=false;const tests=new Set([0,(1<<m)-1]);
  for(let W=0;W<(1<<n);W++)if(pop(W)===k){
   let S=0;es.forEach((e,i)=>{if((e&W)===e)S|=1<<i});
   if(pop(S)===M){clique=true;tests.add(S)}
  }
  if(exhaust){out.exhaustiveGraphParameterPairs++;for(let S=0;S<(1<<m);S++)tests.add(S)}
  else{out.sampledGraphParameterPairs++;for(let i=0;i<m;i++){tests.add(1<<i);tests.add(((1<<m)-1)^(1<<i))}for(let j=0;j<40;j++)tests.add(rnd(1<<m))}
  out[clique?"cliqueYes":"cliqueNo"]++;
  const slots=es.map(e=>{const a=[];for(let z=0;z<c;z++)a.push(n*d+z);for(let v=0;v<n;v++)if(e&(1<<v))for(let z=0;z<d;z++)a.push(v*d+z);return a});
  function matching(S){
   const owner=Array(n*d+c).fill(-1);let total=0;
   function aug(i,seen){for(const v of slots[i])if(!seen[v]){seen[v]=true;if(owner[v]===-1||aug(owner[v],seen)){owner[v]=i;return true}}return false}
   for(let i=0;i<m;i++)if((S>>i&1)&&aug(i,Array(owner.length).fill(false)))total++;
   return total;
  }
  let bad=false;
  for(const S of tests){
   const h=pop(S);let b=h;
   for(let W=0;W<(1<<n);W++){let cnt=0;for(let i=0;i<m;i++)if((S>>i&1)&&((es[i]&W)===es[i]))cnt++;b=Math.min(b,h-cnt+cost(pop(W)));out.resourceCuts++}
   if(exhaust){let a=h;for(let T=S;;T=(T-1)&S){let u=0;for(let i=0;i<m;i++)if(T>>i&1)u|=es[i];a=Math.min(a,h-pop(T)+cost(pop(u)));out.coverageSubsets++;if(!T)break}ck(a===b,"coverage vs resource cuts")}
   ck(matching(S)===b,"matching");out.matchingChecks++;out.portStates++;
   ck((b===0)===(S===0)&&b<=h,"zero and upper");out.zeroChecks++;
   if(h<=r){ck(b===h,"low promise");out.lowPromiseChecks++}
   else if(b<=r){ck(clique,"sound high error");bad=true;out.highErrorStates++}
  }
  ck(bad===clique,"clique equivalence (all clique witnesses included)");
 }
 let seed=20261201;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>1)%n}
 for(let n=1;n<=5;n++){const edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push((1<<i)|(1<<j));for(let G=0;G<(1<<edges.length);G++){const es=edges.filter((_,i)=>G>>i&1);for(const k of [4,6])model(n,es,k,true)}}
 for(let n=6;n<=7;n++){const edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push((1<<i)|(1<<j));for(let j=0;j<24;j++){const es=edges.filter((_,i)=>j===0|| (j===1?i!==0:rnd(100)<55+j));for(const k of [4,6,8])model(n,es,k,false)}}
 return out;
}
console.log(JSON.stringify(experiment(),null,2));
```

## 6. Next

General integer networks beyond the incidence/matching-rank family: determine whether unit-star reference with arbitrary candidate admits a useful gammoid or small circuit representation and W[1] membership; distinguish membership from lower bound already proved here. Seek a stronger ETH lower bound for promised high-layer integer failure, or a matching algorithm in the arity-three construction. Arbitrary binary rational weight W[1] membership remains open. No new BRC frontier, no change of P000, no independent review or canonical integration.
