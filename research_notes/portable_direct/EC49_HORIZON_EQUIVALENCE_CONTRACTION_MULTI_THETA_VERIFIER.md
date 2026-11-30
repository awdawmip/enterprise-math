# EC49 — Horizon equivalence contraction and multi-theta bond verifier

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite cut observer; no native BRC execution or physical transfer. Predecessor: 98e6f3a07eee8b3789de0bf99d45e8604fac2fac:research_notes/portable_direct/EC49_ZERO_EXTREME_BOND_DECOMPOSITION_CACTUS_VERIFIER.md, blob b0a0509149235ee1b46b6dd14fb70fe106309e0a. Frozen seed 20261128, 350 models, 1002 positions and trajectories unchanged; no replay. BRC16943 archive not recovered here, historical 25<=M14<=27 and next structure 2046 unchanged. Account entry snapshot 483f98a0e97ba7b70849afea1354adc6884c15e7, Source normative snapshot 7d950743617b6805597d37c73744ee18ea7ac6e0; global P000 V4 projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5, ACTIVE worldview, joint-preservation and portable rules read. Native identity-only status succeeded without research authority. Exact topic receipt r4-20261130-1035Z-ec49as SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY at Source 5a96b6b39833d2830f4a86aaef425885f2ca6077 (10:35:39 UTC); owner query r4-20261130-1035Z-leased last observed WAITING_RESOURCE / EVENT_READ_CONTROL_BUSY, same ID automatic resume, no current owner conclusion. Independent portable work; no shared claim, replacement identity, task creation, or formal acceptance.

## 1. Exact horizon equivalence quotient, arbitrary directed reference

Let H be a finite nonnegative integer directed capacity graph, fixed source s and sink t, free terminal set P, other vertices hidden. Write d(X) for raw cut capacity, feasible X contains s and excludes t, m=min d(X), h(U)=min_{X feasible, X cap P=U}d(X)-m. Candidate K is its own globally normalized projected rational cut function, nonnegative submodular. Fix integer r>=0. All cuts with d(X)<=m+r form nonempty family F_r (contains an unrestricted minimizer). Declare vertices u~v iff their membership agrees in EVERY X in F_r. This is an equivalence relation, including fixed vertices. Compute it polynomially by testing for each ordered pair whether the minimum cut subject to s,u selected and t,v excluded is <=m+r; contradictory pins are infeasible, treated as +infinity. Both directional tests above threshold mean equivalence. These are ordinary exact mincuts with pins, not a new NP-hard optimization.

Contract equivalence classes, aggregate arcs with unchanged direction/capacity, drop loops; s and t remain distinct since F_r nonempty. All raw low cuts are constant on classes, and every quotient cut lifts to an original raw cut of exactly equal cost. In particular the quotient baseline is m. A terminal assignment is consistent iff terminals in one class agree, and terminals in fixed classes take their forced value. Let free quotient terminals be all nonfixed classes meeting P, and iota map their assignments back to consistent original assignments. It is a lattice embedding (preserves unions and intersections, adds fixed selected terminals). Then T_r(h(iota(V)))=T_r(h_Q(V)), where T_r records exact values <=r and a separate top otherwise. Inconsistent U necessarily has h(U)>r. Proof: every quotient raw cut lifts, and an original minimum cut with value <=m+r descends; these two facts give equality when either is low and otherwise both top. This is NOT equality at arbitrary higher radii.

Therefore upper fidelity is equivalent to h_Q(V)<=r => K(iota(V))<=h_Q(V). The restricted candidate is nonnegative submodular and evaluated via the original normalization. Do not subtract its new restricted minimum unless it is proved zero: this would change the observer. Lower fidelity still requires verification over the whole original terminal domain; quotienting reference alone does not rule out low candidate values on inconsistent states. The candidate full lower verifier from the earlier cut-flow result is retained. This quotient certifies the declared cut observer only, not deletion of underlying path provenance or future operations outside the fixed radius.

## 2. Exact criterion for recovering double zero, including nonzero original extremes

For every free quotient terminal class, ask if it can be selected in some original zero-residual cut and excluded in some original zero-residual cut. Then the quotient projected h_Q has both extreme values zero iff all such classes pass. Necessity immediate. Sufficiency: minimum raw cuts form a lattice by cut submodularity and fixed pins; intersect all relevant zero cuts for all-free-excluded, union for all-free-selected. With no free terminal classes either extreme is the same empty assignment, zero. Equivalently, each terminal fixed throughout the zero-cut family must already be fixed throughout F_r. A terminal globally forced in all low cuts is fused to s or t by the quotient. Thus nonzero original extremes caused by terminal constraints stronger than the declared radius can be removed exactly. E.g. s->p capacity r+1 and an independent free terminal q, original h(empty)=r+1, while quotient pins p selected and both free extremes zero. Counterexample to unconditional removal: s->p capacity 1 at r>=1, both p labels occur at low cost, but only selected at zero; the quotient cannot have double zero. If the criterion succeeds, apply predecessor residual fixed-side trimming and bond upper verifier without any candidate baseline change. The bond proof needs only nonnegative submodularity of the candidate, so the lattice restriction is sufficient.

Cost: one baseline and O(n^2) pinned reference maxflows for maximal equivalence, polynomial capacity bit complexity (integer, binary encoded). Any subset of certified class contractions is safe for truncation, although not necessarily sufficient for the zero-extreme criterion. Pairwise unpinned directed mincut lower bounds >r in a graph of baseline zero can be used as cheaper sufficient certificates. For the original full lower verification, use the original joint width; no claim that simultaneous candidate terminal fusion preserves its treewidth.

## 3. Multi-theta blocks: exact compression of many parallel paths

Work on the predecessor's double-zero trimmed reference R, or any baseline-zero graph obtained by the preceding reduction followed by its trim. A multi-theta block consists of q>=2 internally vertex-disjoint simple paths between two distinct hubs a,b, lengths l_i>=1, no extra edges; at most one length-one path in simple weak support. Assume BOTH directed capacities on each path adjacency are positive integers (aggregate parallels before counting); orientation of each path is a to b. Let F=sum_i min_{edge along path i} c_forward and B=sum_i min c_backward. For every cut separating a from b in the forward orientation, each path must cross at least once forward; its outgoing cost is >= its forward bottleneck. Likewise reverse orientation >= B. Therefore if F>r and B>r, hubs agree in every low raw cut and may be contracted. This uses actual integer relation capacities, not approximation. In particular q>r suffices. The contraction converts each internally disjoint path into a cycle attached at the common hub, or a bridge if length two after collapsing opposite parallel adjacencies, or a discarded loop for length one. The result is cactus. This avoids enumerating exponentially many hub-separating bonds. Original terminal assignments inconsistent with the certified equality are high; restrict the candidate by the lattice embedding as above, retaining original baseline.

For a noncontracted multi-theta block there are exactly 2*product_i l_i oriented bond shores with hubs opposite: along each path choose exactly one crossing edge; each shore is connected to its own hub. If a path crossed more than once an intervening shore segment could not reach its own hub, contradicting connectedness. Conversely all such choices yield two connected shores. Hubs on the same side: the opposite connected shore lies wholly inside the interior of a single path and is a nonempty contiguous interval. The count over both orientations is 2*sum_i binom(l_i,2). These counts include all raw bonds, not just low cost. They are necessary only as enumeration bounds; tests use actual directed cut capacity <=r.

Now allow a graph built by gluing such blocks, bridges and cycles along individual articulation vertices with a block-cut forest. Contractions occur within blocks, so attached blocks remain connected at single vertices and cannot create cycles through different old blocks. Every bond belongs to a single block, with forced extension to the attached components (predecessor block argument). For q>r contraction always applies. Assume for each remaining multi-theta block all except its two longest paths have length <=ell (ell>=1). Its split bond count is <=2*l_1*l_2*ell^max(0,r-2) with l_1,l_2 the two largest lengths. Same-hub count and post-contraction cactus count are O(sum l_i^2). Summing over blocks bounds total oriented bond tests by O(m_edges^2 * ell^max(0,r-2)) plus component anchors, where m_edges is weak edge count before contraction. Use enumeration of intervals and path edge tuples, extend to attached components, check costs and evaluate K by polynomial exact mincut. Block decomposition is polynomial; the promised path-block type can be certified by degree-two internal paths and two hubs, treating ordinary cycles separately. For two paths, no short path bound is needed. Thus upper verification FPT(r,ell) on the stated bidirectional multi-theta block class, independent of candidate treewidth, capacity precision, maximum path count, and lengths of the two longest paths per block. With all lengths <=ell this is also valid. Combining with previous global lower verifier gives full FPT(r,w,ell) for original joint width w under these hypotheses. This is not a general width-2 result: if q<=r and many path lengths unbounded, direct product enumeration remains XP. One-way zero capacities may prevent contraction even with large q; the directional bottleneck test remains sound, but the FPT count using q<=r requires the bidirectional integer hypothesis.

Next: remove the short-path restriction for low-multiplicity theta blocks, or find a counterexample to polynomial-size inference; also handle nonzero extremes not forced beyond r. No formal Result or independent review claimed.

## 4. Actual finite supplementary calculation

The following independent BigInt enumeration checks the horizon quotient, exact truncation and upper equivalence, zero-extreme criterion, multi-theta bond counts and directed bottleneck contraction. It uses exact raw cut enumeration rather than production maxflow; polynomial preprocessing and FPT count are mathematical proofs, not performance benchmarks. General test family includes nonzero original baselines/extremes, random fixed pin arcs, candidate perturbations and high precision D. Theta family is single-block only; multi-block theorem is proved, not separately benchmarked. No original frozen inputs replayed.

```javascript
function experiment(){
 let seed=2026113010;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};const O={generalModels:0,generalHorizons:0,rawCuts:0,quotientRawCuts:0,terminalTruncationChecks:0,upperEquivalenceChecks:0,zeroExtremeCriteria:0,nonzeroExtremeRescued:0,thetaModels:0,thetaBonds:0,thetaBondFormulaChecks:0,thetaHorizons:0,thetaHeavyContractions:0,thetaProjectionChecks:0,thetaUpperChecks:0,disagreements:0};
 const ok=(p,m)=>{if(!p){O.disagreements++;throw Error(m)}};
 const bit=(x,i)=>(x>>i)&1;
 const cost=(E,x)=>E.reduce((a,[u,v,c])=>a+(bit(x,u)&&!bit(x,v)?c:0n),0n);
 const min=(a,b)=>a===null||b<a?b:a;
 function table(n,E,P,s=-1,t=-1,quot=false){let a=Array(1<<P.length).fill(null),raw=[];for(let x=0;x<1<<n;x++){if((s>=0&&!bit(x,s))||(t>=0&&bit(x,t)))continue;let d=cost(E,x),u=P.reduce((m,p,i)=>m|(bit(x,p)<<i),0);raw.push([x,d]);a[u]=min(a[u],d);O[quot?"quotientRawCuts":"rawCuts"]++}let base=a.reduce(min,null);return {base,a:a.map(v=>v-base),raw}}
 function quotient(n,E,C){let map=[],labels=[];for(let i=0;i<n;i++){let k=labels.indexOf(C[i]);if(k<0){k=labels.length;labels.push(C[i])}map.push(k)}return {map,n:labels.length,E:E.filter(([u,v])=>map[u]!==map[v]).map(([u,v,c])=>[map[u],map[v],c])}}
 function lift(Q,P,F,v,s){return P.reduce((a,p,i)=>a|((Q.map[p]===s?1:F.includes(Q.map[p])?bit(v,F.indexOf(Q.map[p])):0)<<i),0)}
 const trunc=(x,r)=>x>r?"top":x.toString();
 for(let j=0;j<96;j++){
  let n=6+j%3,k=2+j%3,P=Array.from({length:k},(_,i)=>i),s=n-2,t=n-1,D=j%3===0?10n**35n+19n:7n,E=[];
  for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rnd(5)===0)E.push([u,v,1n+BigInt(rnd(5))]);
  if(j%4===0)E.push([s,0,7n]);if(j%4===1)E.push([0,t,7n]);
  let H=table(n,E,P,s,t),CE=E.map(([u,v,c])=>[u,v,c*D]);if(j%3!==0)CE.push([rnd(n),rnd(n),1n+BigInt(rnd(10))]);let K=table(n,CE,P,s,t);
  for(let r=0n;r<=3n;r++){
   let low=H.raw.filter(([,c])=>c-H.base<=r),zero=H.raw.filter(([,c])=>c===H.base);
   let signatures=Array.from({length:n},(_,i)=>low.map(([x])=>bit(x,i)).join(""));
   let Q=quotient(n,E,signatures),S=Q.map[s],T=Q.map[t],F=[...new Set(P.map(p=>Q.map[p]).filter(p=>p!==S&&p!==T))];
   ok(S!==T,"pins");let Z=table(Q.n,Q.E,F,S,T,true);ok(Z.base===H.base,"baseline");
   let image=new Map;for(let v=0;v<1<<F.length;v++){let u=lift(Q,P,F,v,S);image.set(u,v);ok(trunc(Z.a[v],r)===trunc(H.a[u],r),"quotient truncation")}
   for(let u=0;u<1<<k;u++){ok(image.has(u)||H.a[u]>r,"inconsistent low assignment");O.terminalTruncationChecks++}
   let orig=H.a.every((h,u)=>h>r||K.a[u]<=h*D),comp=Z.a.every((h,v)=>h>r||K.a[lift(Q,P,F,v,S)]<=h*D);ok(orig===comp,"upper");
   let freeZero=F.every(c=>{let p=P.find(p=>Q.map[p]===c);return zero.some(([x])=>bit(x,p))&&zero.some(([x])=>!bit(x,p))});
   let extreme=Z.a[0]===0n&&Z.a.at(-1)===0n;ok(freeZero===extreme,"zero extremes");if(extreme&&(H.a[0]!==0n||H.a.at(-1)!==0n))O.nonzeroExtremeRescued++;
   O.generalHorizons++;O.upperEquivalenceChecks++;O.zeroExtremeCriteria++;
  }O.generalModels++;
 }
 function bonds(n,E){let und=E.filter(([u,v])=>u<v).map(([u,v])=>[u,v]); // each test support has both directions; duplicates harmless
  let all=(1<<n)-1;function connected(x){let z=x&-x,old=0;while(old!==z){old=z;for(let [u,v] of und){let e=(1<<u)|(1<<v);if((x&e)===e&&(z&e))z|=e}}return z===x}
  let B=[];for(let x=1;x<all;x++)if(connected(x)&&connected(all^x))B.push(x);return B}
 for(let j=0;j<60;j++){
  let q=2+j%4,lens=Array.from({length:q},()=>2+rnd(2));if(j%5===0)lens[0]=1;
  let n=2,E=[],forward=0n,back=0n;
  for(let l of lens){let a=0,fw=null,bw=null;for(let i=0;i<l;i++){let b=i===l-1?1:n++,c=1n+BigInt(rnd(4)),d=1n+BigInt(rnd(4));E.push([a,b,c],[b,a,d]);fw=min(fw,c);bw=min(bw,d);a=b}forward+=fw;back+=bw}
  let B=bonds(n,E),same=B.filter(x=>bit(x,0)===bit(x,1)).length,opposite=B.length-same;ok(opposite===2*lens.reduce((a,b)=>a*b,1),"split count");ok(same===2*lens.reduce((a,l)=>a+l*(l-1)/2,0),"same count");O.thetaBonds+=B.length;O.thetaBondFormulaChecks+=2;
  let P=Array.from({length:Math.min(n,5)},(_,i)=>i),H=table(n,E,P),D=10n**35n+19n,CE=E.map(([u,v,c])=>[u,v,c*D]);if(j%2)CE.push([0,n-1,1n]);let K=table(n,CE,P);
  for(let r=0n;r<=4n;r++){
   let heavy=forward>r&&back>r,C=Array.from({length:n},(_,i)=>heavy&&i===1?0:i),Q=quotient(n,E,C),F=[...new Set(P.map(p=>Q.map[p]))],Z=table(Q.n,Q.E,F,-1,-1,true);
   if(heavy)O.thetaHeavyContractions++;
   let image=new Map;for(let v=0;v<1<<F.length;v++){let u=lift(Q,P,F,v,-1);image.set(u,v);ok(trunc(H.a[u],r)===trunc(Z.a[v],r),"theta truncation");O.thetaProjectionChecks++}
   for(let u=0;u<1<<P.length;u++)ok(image.has(u)||H.a[u]>r,"theta inconsistent");
   let BB=bonds(Q.n,Q.E),tests=K.a[0]===0n&&K.a.at(-1)===0n;
   for(let x of BB){let d=cost(Q.E,x);if(d<=r){let v=F.reduce((a,p,i)=>a|(bit(x,p)<<i),0);tests=tests&&K.a[lift(Q,P,F,v,-1)]<=d*D}}
   let upper=H.a.every((h,u)=>h>r||K.a[u]<=h*D);ok(tests===upper,"theta bond upper");O.thetaUpperChecks++;O.thetaHorizons++;
  }O.thetaModels++;
 }
 return O
}
console.log(experiment())
```

Actual output:
```json
{
  "generalModels": 96,
  "generalHorizons": 384,
  "rawCuts": 46064,
  "quotientRawCuts": 54291,
  "terminalTruncationChecks": 3584,
  "upperEquivalenceChecks": 384,
  "zeroExtremeCriteria": 384,
  "nonzeroExtremeRescued": 222,
  "thetaModels": 60,
  "thetaBonds": 5046,
  "thetaBondFormulaChecks": 120,
  "thetaHorizons": 300,
  "thetaHeavyContractions": 252,
  "thetaProjectionChecks": 5108,
  "thetaUpperChecks": 300,
  "disagreements": 0
}
```
