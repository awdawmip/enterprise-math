# EC49 — Heavy-overlap witnesses: integral full fidelity and promised high-layer FPT

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External incidence-cut observer only. No native transfer, shared CLAIM, formal Result, or independent review.

Predecessor actually read: 5e70f49ea85a8941acb8cc7a3d0541c3ff62e049:research_notes/portable_direct/EC49_LINEAR_RADIUS_ETH_AND_BOUNDED_RESOURCE_FREQUENCY.md. Retain its frozen historical science: seed 20261128, 350 models, 1002 positions and trajectories, BRC 25<=M14<=27, next 2046; no replay or repin. Current behavioral snapshots GK main 588bd20c83b7c9913031b06db5c37a526fac1894 and EM main 5640a78bad19d00b223f82e4b94e9b5a1b3ba3b5. P000 and ACTIVE worldview read; model is an external combinatorial cut model, not native BRC arithmetic. Authenticated control transport; research identity unconfirmed. Exact topic lookup r4-20261201-1035-ec49 SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY at EM snapshot above, observed 2026-12-01T02:36:33.427339Z. LEASED read r4-20261201-1035-leased last observed RUNNING, no claim or authority inferred. Preserve original receipt.

## 1. Model and exact finite witness

Let E index ports, with a common sink port y, reference unit arcs e->y. Candidate is the predecessor incidence DAG: e->a_e capacity 1, a_e->b_v capacity 1 for each v in N(e), b_v->y positive rational capacity c_v. Each neighborhood nonempty. For y selected both residuals zero. Otherwise h(S)=|S| and K(S)=min_{T subset S} (|S minus T|+C(T)), where C(T) is the capacity of the union of resources of T, abbreviated R(T). This follows by minimizing over selected hidden resources and ingress nodes; an ingress costs zero iff all its resources can be selected or it is unselected, else the cost is one. Fixed s,t isolated and normalization zero. The observer retains values <= integer r and maps larger values to TOP. Resource frequency f=max_v |{e:v in N(e)}|, no bound on port neighborhood size or on overlap-graph degree.

The exact failure criterion from the earlier note is a nonempty T, |T|<=r+1, C(T)<=r, C(T)<|T|. For completeness: a low-layer failure has a minimizing T with C(T)<|T| and |T|<=r; a high-layer failure S has a minimizing T with |S minus T|+C(T)<=r, hence C(T)<|T|, C(T)<=r. If |T|>r+1 shrink it to size r+1 using monotonicity of C. Conversely every stated T fails at its own port state. Choose an inclusion-minimal deficient subset of such T, preserving the cost bound. Every proper subset A has C(A)>=|A|.

## 2. New gap-to-overlap theorem

For any inclusion-minimal deficient witness T of size k<=r+1, write g=|T|-C(T)>0. For every nontrivial partition T=A disjoint union B, exact weighted inclusion-exclusion gives

  W(A,B) = weight(R(A) intersection R(B)) = C(A)+C(B)-C(T) >= |A|+|B|-C(T)=g.

For every nonempty proper prefix A of T, W(A,B)<=sum_{e in B} weight(R(A) intersection N(e)). Thus some e in T minus A has overlap at least g/|T minus A| >= g/(r+1). This is a joint relation statement, not a bound on the number of shared resource nodes or their bit precision.

For any A with C(A)<=r, sum_{e outside A} weight(R(A) intersection N(e)) <= (f-1) C(A) <= (f-1)r, since each already covered resource occurs in at least one selected port, leaving at most f-1 external occurrences. Therefore the number of external ports with overlap >= eta/(r+1) is at most floor((f-1)r(r+1)/eta), for any eta>0.

Algorithm: start each singleton; discard A if |A|>r+1 or C(A)>r. Report when A satisfies the exact witness criterion (for promised high-only search, require size r+1). Otherwise, branch by adding each outside port whose overlap is at least eta/(r+1), until |A|=r+1. If there is an inclusion-minimal bounded witness with g>=eta, a branch stays inside that witness at each step, by the preceding cut argument, and eventually finds it or an earlier valid witness. All reported witnesses are exact. Completeness for general rational full fidelity requires a bound on the gap of some inclusion-minimal witness; a gap of an arbitrary nonminimal witness is NOT sufficient. With B=max(1,floor((f-1)r(r+1)/eta)), at most |E| sum_{i=0}^r B^i nodes are visited even without memoization. Each node can scan the input incidence lists and use exact rational arithmetic in poly(L) bit complexity (sum of input denominator bit lengths bounds the required product denominator bit length). No dependence on physical hidden degree, number of tiny overlaps, or expanded resource copies in the parameter exponent.

## 3. Integer full fidelity

If all resource capacities are positive integers, C(T) is integer, so every minimal deficient witness has g>=1. Set eta=1. Full fidelity in this incidence family is FPT(r,f), time O(|E| sum_{i=0}^r max(1,(f-1)r(r+1))^i poly(L)), even with arbitrary binary integer capacities and unbounded neighborhood arity. r=0 is immediate under the nonempty positive-neighborhood model; f=1 can be handled by singleton checks. This is a genuine scope separation from the predecessor's rational full-fidelity co-W[1]-hardness at f=2. No claim for all-integer general DAG or arbitrary reference networks.

## 4. Fully faithful low-layer promise: arbitrary positive rational resource weights

Suppose K(S)=|S| for all |S|<=r (equivalently C(T)>=|T| for all |T|<=r). If high-layer failure exists, the exact criterion forces a witness |T|=r+1 with C(T)<=r. Every r-subset has cost at least r, so by monotonicity C(T)=r (r>=1); every such r-subset has the same union resource set as T because weights are positive. Consequently no resource appears exactly once among the selected ports; this is necessary and not alone sufficient. Every proper subset is nondeficient, g=1, and the gap-to-overlap theorem applies without any numerical precision condition.

Hence promised high-layer failure detection is FPT(r,f) for arbitrary positive rational weights, by the same eta=1 search. The promise is assumed, not certified by this algorithm; the full rational problem still has the predecessor's linear ETH lower bound. An unconditional output T of size r+1 and C(T)<=r is always a real high-layer error. A no-witness answer is complete under the promise. This explains why the previously hard promised incidence construction with edges as ports necessarily uses unbounded resource frequency for a parameterized hardness result unless FPT=W[1].

## 5. Frequency two: stronger direct component characterization under the promise

With f<=2, build the undirected pair graph on ports: add an edge for every resource occurring at exactly two distinct ports. Mark a port if a private resource occurs only there. A promised witness T, size r+1, C(T)=r, contains no marked port and is closed under pair-graph adjacency (no resource occurs once in T), hence a union of components. If it were more than one component, each component would be a proper subset of size <=r; disjoint resource sets across components would imply C(T)>=sum component sizes=r+1, contradiction. Conversely a component with no marked ports, size r+1 and total incident resource weight r yields a high-layer error at its own state. Thus under the promise, the high-layer problem for f<=2 is solvable in polynomial bit time by connected components plus exact summation (linear graph work). This does not certify the low-layer promise.

## 6. Exact finite checks

ES2020 BigInt for resource weights, overlap and cut values. Exhaust all 3^7 assignment vectors of weights in {0,1,2} to the 7 possible nonempty 3-port resource profiles (discard models with empty neighborhoods); 400 deterministic generated 4..8 port attempts with scale denominators 1 or 13 (frequency-generation choice correlated with denominator, not exhaustive); 18 planted cycle/universal-resource models on 2..10 ports. Compare direct exhaustive subset minimum against exact failure criterion, overlap split bound, integer search, promised rational/integer search and pair component test. All r=0..n. The finite harness precomputes subset union costs for comparison; the theoretical algorithm computes each visited union directly, not the full table. No expanded network maxflow or native BRC run, no measured asymptotic speed claim. Output from actual execution, repeated consistently:

```json
{"models":2524,"integerModels":2316,"rationalModels":208,"radiusCases":11328,"cutStates":60024,"subsetTerms":1006308,"fullIntegerCases":9868,"fullIntegerFailures":73,"promiseCases":11247,"promiseFailures":38,"pairPromiseCases":3981,"pairPromiseFailures":19,"branchNodes":14056,"splitChecks":8278,"overlapDegreeChecks":13937,"assertionFailures":0}
```

Runnable evidence:
```javascript
function experiment(){
 const out={models:0,integerModels:0,rationalModels:0,radiusCases:0,cutStates:0,subsetTerms:0,fullIntegerCases:0,fullIntegerFailures:0,promiseCases:0,promiseFailures:0,pairPromiseCases:0,pairPromiseFailures:0,branchNodes:0,splitChecks:0,overlapDegreeChecks:0,assertionFailures:0};
 const ck=(b,m)=>{if(!b)throw Error(m)},pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
 function model(n,D,R){
  let N=1<<n,all=N-1;if(Array.from({length:n},(_,i)=>R.some(([m,w])=>(m&(1<<i))&&w>0n)).includes(false))return;
  let f=Math.max(...R.map(([m])=>pop(m))),C=Array(N).fill(0n),K=Array(N).fill(0n),B=BigInt(D);
  for(let s=0;s<N;s++){for(const [m,w] of R)if(m&s)C[s]+=w;let best=B*BigInt(pop(s));for(let t=s;;t=(t-1)&s){let v=B*BigInt(pop(s)-pop(t))+C[t];if(v<best)best=v;out.subsetTerms++;if(!t)break}K[s]=best;out.cutStates++}
  out.models++;if(D===1)out.integerModels++;else out.rationalModels++;
  function search(r,high){
   let k=r+1,cap=B*BigInt(r),seen=new Set();
   function visit(s){
    if(seen.has(s)||C[s]>cap||pop(s)>k)return false;seen.add(s);out.branchNodes++;
    let a=pop(s);if(high?a===k:C[s]<B*BigInt(a))return true;
    if(a===k)return false;
    let count=0,found=false;
    for(let i=0;i<n;i++)if(!(s&(1<<i))){
      let v=1<<i,ov=C[s]+C[v]-C[s|v];
      if(ov*BigInt(k)>=B){count++;if(visit(s|v))found=true}
    }
    ck(count<=Math.max(0,f-1)*r*k,"weighted degree");out.overlapDegreeChecks++;return found;
   }
   for(let i=0;i<n;i++)if(visit(1<<i))return true;return false;
  }
  function pair(r){
   let pending=all,hit=false;
   while(pending){let s=pending&-pending;for(;;){let old=s;for(const [m] of R)if(pop(m)===2&&(m&s))s|=m;if(s===old)break}
    pending&=~s;
    if(pop(s)===r+1&&C[s]===B*BigInt(r)&&!R.some(([m])=>pop(m)===1&&(m&s)))hit=true;
   }return hit;
  }
  for(let r=0;r<=n;r++){
   let cap=B*BigInt(r),bad=false,high=false,promise=true,criterion=false;out.radiusCases++;
   for(let s=0;s<N;s++){let h=B*BigInt(pop(s));if(h<=cap&&K[s]!==h){bad=true;promise=false}if(h>cap&&K[s]<=cap){bad=true;high=true}
    if(s&&pop(s)<=r+1&&C[s]<=cap&&C[s]<h){criterion=true;let minimal=true;for(let t=(s-1)&s;t;t=(t-1)&s)if(C[t]<B*BigInt(pop(t)))minimal=false;
     if(minimal){let gap=h-C[s];for(let a=(s-1)&s;a;a=(a-1)&s){let b=s^a;ck(C[a]+C[b]-C[s]>=gap,"split deficit");out.splitChecks++}}
    }
   }
   ck(bad===criterion,"overload equivalence");
   if(D===1){out.fullIntegerCases++;if(bad)out.fullIntegerFailures++;ck(search(r,false)===bad,"integer search")}
   if(promise){out.promiseCases++;if(high)out.promiseFailures++;ck(search(r,true)===high,"promised search");if(f<=2){out.pairPromiseCases++;if(high)out.pairPromiseFailures++;ck(pair(r)===high,"pair component")}}
  }
 }
 for(let g=0;g<2187;g++){let x=g,R=[];for(let m=1;m<8;m++){let w=x%3;x=Math.floor(x/3);if(w)R.push([m,BigInt(w)])}model(3,1,R)}
 let seed=20261201;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 for(let z=0;z<400;z++){let n=4+z%5,D=z%2?13:1,f=1+z%4,R=[];for(let j=0;j<4*n;j++){let m=0,k=1+rnd(Math.min(f,n));while(pop(m)<k)m|=1<<rnd(n);R.push([m,BigInt(1+rnd(3*D))])}model(n,D,R)}
 for(let k=2;k<=10;k++){let R=[];if(k===2)R.push([3,1n]);else for(let i=0;i<k;i++)R.push([(1<<i)|(1<<((i+1)%k)),BigInt(k-1)]);model(k,k===2?1:k,R);model(k,1,[[((1<<k)-1),BigInt(k-1)]])}
 return out;
}
console.log(JSON.stringify(experiment()));
```

## 7. Next research question

Can bounded weighted overlap mass replace frequency for general projected DAG cuts (rather than incidence coverage), using a suitable submodular joint separation certificate? Also investigate the unresolved W[1] membership for arbitrary binary rational weights, and general integer-only full fidelity. The promised high-layer linear ETH lower bound in unbounded-frequency networks remains open; any bounded-frequency attempt now faces the proved FPT algorithm. Preserve the gap distinction: a vanishing rational minimal defect may be computationally hard even though all unit-gap minimal defects are locally searchable in bounded-frequency incidence networks. No formal review or canonical acceptance claimed.
