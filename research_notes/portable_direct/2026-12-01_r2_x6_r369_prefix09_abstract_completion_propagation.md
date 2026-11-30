# X6 R369 — prefix [0,9] closure and geometry-free completion propagation

2026-12-01. Independent informed TASK_RESEARCH, NOT_REVIEWED. Static auxiliary observer only. P000 unchanged. Global canonical main entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 match immutable 81790887bbf13042f020b4b606cc3cf975c6e98e; read current role, method, continuation, portable, math evidence, residual and ACTIVE worldview. P000 V4 projection c6d4d2d79b09537bdae55253baef9c28583e44dc verified against canonical 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. Source V5 foundation startup e187042f8b16f974c962609b9c69c457e6a84a02 matches frozen 82e46598110f3420963acb939e8d1aabd565427c. BRC considered; actual computation reuses inherited joint residual recurrence in auxiliary model, not native dynamics.

Original read r2-20261201-0005-x6-read SUCCEEDED 2026-11-30T16:05:37.933121Z, Source cddcdcce6a3af1a12860aecd522d66ce0a60536e, NO_CANONICAL_PUBLICATION_DIRECTORY. Native operational/owner projection not evaluated. Transport authenticated, no verified lane identity/claim, no shared control mutation; Activity association pending. Parent R368 below; no matching R369 prefix09 found in bounded GitHub search.

Frozen sources (a,b,c,d respectively):
- 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f)
- f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c)
- dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06)
- 9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8)
All four blobs matched during the first execution. Same 51 endpoints, 49 edges, 98 directed germs, 47 joint labels, 1028 rays, 2225 linear partitions. No repin.

## 1. Geometry-free completion obstruction theorem

Let G be the frozen complete directed germ set and F=F_5 the inherited necessary residual feasibility predicate, with R364 downward monotonicity: Y subset X and F(X) imply F(Y). A partial root is a pair of disjoint masks U,V; an admissible abstract completion is any partition A,B of G with U subset A, V subset B and F(A),F(B). This is a relaxation: no quadratic-realizability constraints are imposed. Every nonsingular exact-four-zero root compatible with U,V must be such a completion if its necessary feasibility checks pass.

For any unassigned germ g, if not F(U union {g}), every admissible completion must put g into B. If not F(V union {g}), it must put g into A. If both fail, no admissible completion exists. Proof: inclusion in the respective completed side and downward monotonicity give a contradiction. Updating a forced side preserves the entire set of admissible completions, because the forced assignment is already necessary for every member of that set. Repeat until a contradiction, a full assignment, or a fixed point. At most |G minus (U union V)| forced assignments occur along an unbranched path. A fixed point with unassigned germs is not a feasibility certificate; if needed, split on one unknown germ, recursively check both alternatives. Only when both are excluded is the parent excluded. A fully assigned pair with F on both sides is an abstract witness, not a geometric or native feasible root.

This is a rejecting cover in the entire partial-sign fiber, even across distinct pencils and across different zero counts sharing its two masks. The proof retains germ IDs and the original joint-label bank; it is not a lossless observer quotient. Unlike R368 it needs no root computation for the omitted germs; it can rule out all sign assignments, even ones which no quadratic realizes. A contradiction trace of at most h+1 steps for h unknown germs can be replayed by at most 2(h+1) calls to the inherited F verifier (plus original premises), even though discovering that trace may cost many more calls. The actual implementation tries both sides for each scanned unknown, restarting on each forced assignment; one unbranched search takes O(h^2) F calls plus their full recurrence costs. Geometry-specific refinement remains a cheaper fallback or first choice in the observed regime. The theorem depends on R364 monotonicity and R354 recurrence coverage; it is not a new native BRC or K6 global theorem.

## 2. Exact computation [0,9]

All C(41,2)=820 sets [0,9,k,l], 10<=k<l<=50, were tested. 69 collinear; 751 admissible; 737 closed by initial endpoint-only stage, 14 hard pencils. Initial FIFO256, batches 48: cap=29155, rec=2513, open=24, chambers=31692, distinct=31234, checks=1883652, calls=5213, hits=2093, cross=1978, comp=539798, added=360. All hard pencils include endpoint 18. Local R368 refinement using only the 12 added germs at endpoint 18 produced 42 arcs +18 singleton points =60 representatives, 18 repeated masks, no singular event, 60885 successor checks, 118 calls, zero unresolved. Whole selective comparator 797 arcs+163 points=960 valid, 456281 checks, 1009 calls, zero survivors. Full comparator 845 arcs+211 points=1056 valid, 501020 checks, 1046 calls, zero survivors. Actual geometric production checks=1944537. No full fallback required. Author checks, not independent review.

A second execution on the same 24 hard gaps tested geometry-free propagation, starting from the oriented initial gap masks. All 24 excluded by forced propagation alone, zero split, zero budget exhaustion, zero abstract witnesses. Aggregate 91 forced assignments, 24 two-sided conflicts, 804228 successor checks, 2386 memo misses. The new path is stronger mathematically (rejects even nonrealizable completions), but is more expensive on this input than R368 local refinement (804228 vs 60885 checks); no speed improvement claimed. Per-pencil evidence (Z=[0,9,18,last], per-gap forced counts in left-to-right order):

| last | gaps | local arcs | local points | forced counts | abstract checks | abstract calls |
|---:|---:|---:|---:|---|---:|---:|
|20|3|3|0|1,6,2|237726|729|
|22|3|10|7|5,3,4|105273|278|
|23|1|2|1|7|38125|170|
|25|1|1|0|3|38138|126|
|27|3|5|2|3,6,7|110403|369|
|28|1|1|0|0|17099|27|
|34|4|4|0|3,3,6,7|103324|338|
|37|1|1|0|2|7181|22|
|41|2|2|0|0,6|45283|139|
|43|1|2|1|6|9371|25|
|44|1|1|0|4|51719|92|
|46|1|1|0|4|25410|37|
|47|1|2|1|3|15176|34|
|48|1|7|6|0|0|0|

Three gaps close with an immediate two-sided single-germ conflict, 21 after 1–7 forced assignments. The last gap's zero incremental checks/calls is reuse of memoized F values within the same second run, not an unevaluated test.

Cumulative exact-four-zero pencils closed=8522=7771+751; geometric exclusions=22323; remaining admissible=219055 of 227577. Mother 1<=K6<=2 unchanged. Next [0,10]. Test whether propagation traces can be shrunk to a small set of common signed partial masks and reused across zero sets (including <=3 zeros); prefer local refinement for throughput unless cross-fiber certificate amortization is demonstrated. R366 exception [0,6,18,40] still needs separate scope; no universal endpoint-18 theorem claimed.

## 3. Reproducible executions

Use exact UTF-8 strings a,b,c,d at the pins above. First production execution: extract the first JS fence from d, replace the exact substring "let k=9;k<51;k++" by "let k=10;k<51;k++" and "sets.push([0,8,k,l])" by "sets.push([0,9,k,l])". Execute new Function("a","b","c",body)(a,b,c). This is exactly the production and comparator run.

Second execution below uses a,c. To extract the same initial gap generator from c, use R368's fence/base/ch0/make/ch definitions (its first four const lines). Then execute this body with those definitions in scope. It uses the same exact BigInt masks and recurrence. The returned rows include initial masks and per-gap cost. No splitting was required in this execution.

```js
const completionBody=`
const {z,gaps}=first;
const fixed=germs.reduce((s,[a,b,bit])=>!z.includes(a)?s|bit:s,0n);
const unknown=germs.filter(([a])=>z.includes(a)).sort((g,h)=>(h[0]===18)-(g[0]===18));
let rows=[];
for(let j=0;j<gaps.length;j++){
 const gap=gaps[j];let nodes=0,forced=0,splits=0,conflicts=0,witness=null,maxNodes=512,startChecks=checks,startCalls=calls;
 function solve(u,v,rem){
  if(++nodes>maxNodes)return "budget";
  while(true){
   let changed=false;
   for(let i=0;i<rem.length;i++){
    let bit=rem[i][2],p=can(u|bit,5),n=can(v|bit,5);
    if(!p&&!n){conflicts++;return "excluded"}
    if(!p||!n){if(p)u|=bit;else v|=bit;rem=rem.filter((_,k)=>k!==i);forced++;changed=true;break}
   }
   if(!changed)break;
  }
  if(!rem.length){witness=[u,v].map(s=>s.toString(16));return "abstract_survivor"}
  splits++;let bit=rem[0][2],rest=rem.slice(1),a=solve(u|bit,v,rest);
  if(a!=="excluded")return a;
  return solve(u,v|bit,rest);
 }
 let u=gap.pos,v=fixed^u;assert(can(u,5)&&can(v,5),"gap feasible");
 const outcome=solve(u,v,unknown);
 rows.push({j,outcome,nodes,forced,splits,conflicts,witness,checks:checks-startChecks,calls:calls-startCalls,initial:[u,v].map(s=>s.toString(16))});
}
return {z,rows,checks,calls};}`;
const sets=[];for(let k=10;k<51;k++)for(let l=k+1;l<51;l++)sets.push([0,9,k,l]);const go=make(ch),store=[],rs=[];for(let i=0;i<sets.length;i+=48)rs.push(...go(sets.slice(i,i+48),store));let hard=rs.filter(r=>r.open);let out=make(completionBody)(hard,null);console.log(JSON.stringify(out));
```

Note on future reuse: the initial pair of masks must be disjoint, both F feasible for propagation entry, and all unknown germs must be covered by rem. The branch solver calls recursion only after both assignments have individually passed F in the fixed-point loop; budget means unresolved. No acceptance is inferred from an abstract survivor.
