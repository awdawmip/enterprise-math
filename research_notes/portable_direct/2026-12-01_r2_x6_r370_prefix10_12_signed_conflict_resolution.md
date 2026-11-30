# X6 R370 — prefixes [0,10]–[0,12], signed conflict certificates and a split-needed fixed point

2026-12-01. Independent informed TASK_RESEARCH; author proof and exact computation, NOT_REVIEWED. Static auxiliary observer scope, no native dynamics or residual attribution. P000 unchanged. Main global bootstrap/manual blobs 25ae05640c7920104820dba91a1df5e9fafca25e / 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 matched immutable 81790887bbf13042f020b4b606cc3cf975c6e98e. V4 projection c6d4d2d79b09537bdae55253baef9c28583e44dc matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; V5 current blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488 and frozen foundation startup 82e46598110f3420963acb939e8d1aabd565427c:e187042f8b16f974c962609b9c69c457e6a84a02 read. ACTIVE worldview, role, research-method, continuation, portable, residual-first, joint observer and math evidence rules consulted. BRC considered; reuse fixed exact static auxiliary recurrence rather than assert a native BRC operation.

Native identity-only status succeeded (authenticated transport, no execution authorization). Original read r2-20261201-0108-x6-read SUCCEEDED 2026-11-30T17:08:56.721775Z at c6fd3a5fa307e490a9ddf3e302a90596fb2008e6, NO_CANONICAL_PUBLICATION_DIRECTORY. Native owner projection not evaluated, actual lane researcher identity and Activity unconfirmed. No new identity or protected control mutation. Independent append-only preservation. Parent R369 main/immutable blob 300ebe5965edb4c790c746a1c3afb19c2bad4837, commit 7bc7acac2435b333121212a2d2817bc6ab04a15c, research_notes/portable_direct/2026-12-01_r2_x6_r369_prefix09_abstract_completion_propagation.md. Bounded search for matching R370 prefix10 returned no hits; not proof of global absence.

Frozen inputs (a,b,c,d in the code below), exact blobs verified on retrieval:
- 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f)
- f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c)
- dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06)
- 9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8)
Fixed 51 endpoints, 49 edges, 98 directed germs, 47 joint labels, 1028 rays, 2225 linear partitions. No repin.

## 1. Finite continuation

Used the unchanged R368 rejecting cover and local endpoint-18 refinement, FIFO256 across batches of 48, reset between prefixes. Exact BigInt. For each p=10,11,12 enumerate every [0,p,k,l], p<k<l<=50. Distinct from prior prefixes and pilot sets. Results:

|p|sets|collinear|admissible|initial closed|hard|chambers|capacity|recursive|open|initial checks|initial misses|cross hits|
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|10|780|59|721|721|0|30477|29553|924|0|474170|1641|719|
|11|741|48|693|688|5|29495|27838|1650|7|895843|2905|1296|
|12|703|6|697|697|0|31936|29398|2538|0|892888|2940|2137|

Additional initial fields [distinct,hits,comparisons,added]: p10 [30093,772,102303,149]; p11 [29095,1385,267637,248]; p12 [31349,2232,443103,267]. All five hard pencils contain 18. For p11 and last endpoint 22,25,27,40,41 respectively, gap counts 1,2,2,1,1; local arc counts 1,2,2,2,1; local point counts 0,0,0,1,0; local checks 2272,4450,4450,2381,2225. All closed, 9 local representatives, 1 duplicate, 17 recurrence misses, no full fallback. Author comparators on these five: whole selective 282 arcs+58 points, 247548 checks, 615 misses; full 301 arcs+77 points, 268588 checks, 647 misses; zero survivors in both. Actual production checks 2278679 (2262901 initial +15778 local). All 2224 new four-sets accounted for, 113 geometry exclusions, 2111 admissible pencils closed. Cumulative admissible closed 10633=8522+2111; geometric exclusions 22323, remaining admissible 216944 of 227577. Mother 1<=K6<=2 unchanged. Next prefix [0,13].

## 2. Signed conflict resolution and trace replay theorem

Let G be the fixed directed germ set, F=F5 the inherited downward-closed necessary feasibility predicate. A signed pair (U,V), U and V disjoint, is a conflict certificate when no partition (A,B) of G satisfying F(A),F(B) extends it. It excludes every larger signed pair with compatible orientation, as well as the swapped pair under branch symmetry. This is a rejecting cover, not a quotient of full state.

Resolution rule: if g is absent from U union V and (U union {g},V) and (U,V union {g}) are conflicts, then (U,V) is a conflict because any complete partition makes exactly one of these assignments. More generally if C+=(P union {g},Q), C-=(R,S union {g}) are conflicts with g absent from P,Q,R,S and (P union R) disjoint from (Q union S), the pair (P union R,Q union S) is a conflict by the same two-case proof. Thus retain only actual signed supports, not the initial zero set or geometric chamber. Single-germ forced propagation of R369 is a special path in this proof system.

Trace replay: a trace consists of forced assignments (g,side), each justified by failure of F on the opposite current mask augmented by g, and a final g with both augmented masks infeasible. Replay on any disjoint signed pair, even a subset/intersection of training masks, rechecks those failures in order. If a forced g is already on the desired side, nothing changes; if it is already on the forbidden side, the failed F test proves immediate conflict. If a test does not fail, this trace is not a certificate for that pair. Induction shows that every successful trace replay excludes all abstract completions. The trace may be reused across zero counts and pencils without knowing the omitted geometry, provided the entire bank and recurrence are unchanged. For a trace of h forced assignments plus a final conflict, at most h+2 F calls suffice (short-circuit possible). Finding a trace costs more. Pair intersection is not automatically a conflict: it must be re-proved by replay. A certificate antichain can remove a pair when another certified pair is contained in it in either orientation.

## 3. Training-only intersection certificates; held-out transfer failed

Targeted reconstruction of only the previously known hard p9 pencils (14), to recover their initial oriented gap masks and propagation traces for the new generalization question. No repeat of the p9 full classification. Generate 24 successful traces, forced counts [1,6,2,5,3,4,7,3,3,6,7,0,3,3,6,7,2,0,6,6,4,4,3,0], 777174 successor checks including replay. All 24 initial certificates are distinct and each covers just its own training gap. Intersect each pair of original training masks in both orientations; only try intersections with at least 50 assigned germs, skip any already covered in the tested orientation. Replay the first trace exactly. 267 attempts, 16 successes, 425482 extra successor checks. 40 certificates before dominance, 23 in the oriented-inclusion antichain. Antichain sizes (assigned germs) [82,81,82,82,82,81,83,80,81,80,80,79,81,80,80,81,81,80,82,79,81,80,81]. Train hit counts [1,2,1,2,1,1,2,2,2,1,1,4,1,1,1,2,1,1,3,3,2,2,1,4]. None of the seven held-out p11 hard gaps is covered, before OR after intersection learning. The training-derived supports remain too large for this cross-prefix change. Do not claim successful out-of-prefix transfer or acceleration. Full experiment 1550112 checks, 4062 misses, including a separate held-out propagation diagnostic (six successful, one stuck). This counts the shared-memo experiment, not initial mask reconstruction.

Held-out oriented masks (hex, first positive/second negative, zero-based gap index):
- [0,11,18,22] gap0: 3fdf4cfe30041824f30003fca / 20b3004aeaa29300afdc034
- [0,11,18,25] gap0: 1ce3a30c0aea8082c0afdc03a / 231c4cf2f0043a2c3b0003fc4
- [0,11,18,25] gap1: 1ce2a30c0aea8082c0afdc03a / 231d4cf2f0043a2c3b0003fc4
- [0,11,18,27] gap0: ca0b30c0aea8093c0afdc03a / 335f4cf2f004182c3b0003fc4
- [0,11,18,27] gap1: c20b30c0aea8093c0afdc03a / 33df4cf2f004182c3b0003fc4
- [0,11,18,40] gap0: 1ce3a30c0aea8082c0afdc03a / 231c5c72f0043a3d3b0003fc4
- [0,11,18,41] gap0: 3fdf4cfe30041824f30003fca / 201100caeaa29b08afdc034

## 4. Exact fixed-point counterexample and one-split closure

The held-out gap1 of [0,11,18,27] is a counterexample to the universal sufficiency of unbranched one-germ propagation (R369 had only shown success on its training data). Starting at the above masks, force 11->3 (bit 20000 hex) positive, leaving 15 unknown germs. Every unknown passes both one-bit feasibility tests at this fixed point. Remaining unknown directed edges: 18->19,20,22,26,27,28,30,4,32,33,34,35; 0->1; 27->18,29. The fixed positive mask is c20b30c0aea8093c0affc03a; the negative mask unchanged. Split on 18->19 (bit 1000000). In its positive branch: force 27->29 negative, 18->20 positive, 18->22 positive, then both assignments of 18->26 fail. In its negative branch: force 18->20 positive, 18->22 positive, then both assignments of 18->26 fail. Exact isolated recheck: 3 nodes, 1 split, 6 forced assignments total (including the root force), 2 conflicts, 153104 successor checks, 542 misses. Hence all seven new gaps have abstract conflicts, including one requiring a split for this propagation procedure. This is not a counterexample to the geometric closure or R369's conditional theorem. It distinguishes a local propagation fixed point from satisfiability. The one-split tree is the reproducible certificate, with at most 10 failed F checks (6 forced plus 4 terminal); each successful branch test used to discover it is unnecessary for certificate replay.

Next: use signed resolution with selectively minimized load-bearing supports (especially the common final contradiction at 18->26) instead of broad training-mask intersections. Prioritize R368 for geometric throughput. Try support learning across new prefixes without using the held-out data as independent validation. Keep the earlier R366 exception and the six single-mixed strict linear cases, <=3 zeros and interior nonlinear observations open. No independent review or Activity association yet.

## 5. Reproduction

First run the following exact replacement of R368's first JS fence on the pinned a,b,c,d strings; each prefix fresh run. This is the production run and comparators.
```js
const fence=s=>s.match(/\x60\x60\x60js\n([\s\S]*?)\x60\x60\x60/)[1];
for(const p of [10,11,12]){
 const body=fence(d).replace("let k=9;k<51;k++","let k="+(p+1)+";k<51;k++").replace("sets.push([0,8,k,l])","sets.push([0,"+p+",k,l])");
 console.log(JSON.stringify({p,...new Function("a","b","c",body)(a,b,c)}));
}
```

For the two targeted certificate experiments, use the exact first four const lines of R368's fence (before "const localBody"), omitting the substring "body0=fence(b),". Those definitions create the pinned base, make, ch and gap generator. With them in scope, execute the following. The experiment outputs all antichain masks with exact trace steps, so the proof support is reconstructible, including orientation and provenance.

```js
const trainZ=[20,22,23,25,27,28,34,37,41,43,44,46,47,48].map(l=>[0,9,18,l]),testZ=[22,25,27,40,41].map(l=>[0,11,18,l]);
const go=make(ch),train=go(trainZ,null),test=go(testZ,null);
const code=`
const {train,test}=first;
const full=(1n<<98n)-1n, pc=s=>{let n=0;while(s){s&=s-1n;n++}return n},hex=s=>s.toString(16);
function flatten(rows){return rows.flatMap(({z,gaps})=>{let fixed=germs.reduce((s,[i,j,b])=>z.includes(i)?s:s|b,0n);return gaps.map(({pos},j)=>({z,j,u:pos,v:fixed^pos}))})}
const T=flatten(train),H=flatten(test);assert(T.length===24&&H.length===7,"gap counts");
function trace(u,v){let steps=[];for(;;){let moved=false;for(const [i,j,b] of [...germs].sort((g,h)=>(h[0]===18)-(g[0]===18))){if((u|v)&b)continue;let p=can(u|b,5),n=can(v|b,5);if(!p&&!n)return {steps,b};if(!p||!n){let side=p?0:1;steps.push([b,side]);if(side===0)u|=b;else v|=b;moved=true;break}}if(!moved)return null}}
function replay(u,v,t){for(const [b,side] of t.steps){let bad=side===0?v:u;if(can(bad|b,5))return false;if(bad&b)return true;if(side===0)u|=b;else v|=b;}return !can(u|t.b,5)&&!can(v|t.b,5)}
const certs=[],baseRows=[];let start=checks;
for(const x of T){let t=trace(x.u,x.v);assert(t&&replay(x.u,x.v,t),"trace");certs.push({u:x.u,v:x.v,t,from:x.z,j:x.j});baseRows.push(t.steps.length)}
let traceChecks=checks-start;
const original=certs.slice(),inclusion=(q,x)=>((q.u&x.u)===q.u&&(q.v&x.v)===q.v)||((q.u&x.v)===q.u&&(q.v&x.u)===q.v);
function coverage(cs,hs){return hs.map(x=>cs.filter(q=>inclusion(q,x)).length)}
let baseTrain=coverage(original,T),baseTest=coverage(original,H);
start=checks;let attempts=0,success=0;
for(let i=0;i<original.length;i++){let q=original[i];for(let j=i+1;j<original.length;j++){let x=original[j];for(const swap of [false,true]){let u=q.u&(swap?x.v:x.u),v=q.v&(swap?x.u:x.v);if(pc(u|v)<50)continue;if(certs.some(w=>(w.u&u)===w.u&&(w.v&v)===w.v))continue;attempts++;if(replay(u,v,q.t)){certs.push({u,v,t:q.t,from:q.from,j:q.j,intersection:[i,j,swap]});success++}}}}
let intersectionChecks=checks-start;
let min=certs.filter((q,i)=>!certs.some((x,j)=>i!==j&&inclusion(x,q)&&(pc(x.u|x.v)<pc(q.u|q.v)||(pc(x.u|x.v)===pc(q.u|q.v)&&j<i))));
let finalTrain=coverage(min,T),finalTest=coverage(min,H);
const independent=H.map(x=>{let t=trace(x.u,x.v);return t?{forced:t.steps.length}:null});
return {z:"experiment",train:T.length,test:H.length,traceChecks,baseRows,baseTrain,baseTest,attempts,success,intersectionChecks,certs:certs.length,antichain:min.length,finalTrain,finalTest,independent,checks,calls,coreSizes:min.map(q=>pc(q.u|q.v)),masks:min.map(q=>({u:hex(q.u),v:hex(q.v),steps:q.t.steps.map(([b,s])=>[hex(b),s]),conflict:hex(q.t.b),source:q.from,j:q.j,intersection:q.intersection??null})),testRows:H.map((x,i)=>({z:x.z,j:x.j,u:hex(x.u),v:hex(x.v),hits:finalTest[i]}))};}`;
console.log(JSON.stringify(make(code)([{train,test}],null)[0]));
```

Isolated fixed-point verification and split tree (run separately with the same four R368 const lines):
```js
const go=make(ch), row=go([[0,11,18,27]],null)[0];
const code=`
const {z,gaps}=first;assert(gaps.length===2,"gap count");
const fixed=germs.reduce((s,[i,j,b])=>z.includes(i)?s:s|b,0n),full=(1n<<98n)-1n;
const ordered=[...germs].sort((g,h)=>(h[0]===18)-(g[0]===18)),hex=s=>s.toString(16);
let nodes=0,splits=0,forced=0,conflicts=0,root=null;
function solve(u,v,depth=0){
 if(++nodes>512)return {type:"budget"};
 if(!can(u,5)||!can(v,5))return {type:"infeasible",side:!can(u,5)?0:1};
 let t=[];
 for(;;){let moved=false;for(const [i,j,b] of ordered){if((u|v)&b)continue;let p=can(u|b,5),n=can(v|b,5);if(!p&&!n){conflicts++;return {type:"conflict",t,b:hex(b),edge:[i,j]}}if(!p||!n){let side=p?0:1;t.push([hex(b),side,i,j]);forced++;if(p)u|=b;else v|=b;moved=true;break}}if(!moved)break}
 if((u|v)===full){assert(can(u,5)&&can(v,5)&&!(u&v),"witness");return {type:"witness",t,u:hex(u),v:hex(v),labels:[count(u),count(v)]}}
 const unknown=ordered.filter(g=>!((u|v)&g[2]));if(!depth)root={u:hex(u),v:hex(v),unknown:unknown.map(([i,j,b])=>[i,j,hex(b)]),t};
 let [i,j,b]=unknown[0];splits++;let p=solve(u|b,v,depth+1);if(p.type==="witness"||p.type==="budget")return p;let n=solve(u,v|b,depth+1);if(n.type==="witness"||n.type==="budget")return n;return {type:"split",t,b:hex(b),edge:[i,j],p,n}
}
let u=gaps[1].pos,v=fixed^u,result=solve(u,v);
return {z,initial:[hex(u),hex(v)],root,result,nodes,splits,forced,conflicts,checks,calls};}`;
console.log(JSON.stringify(make(code)([row],null)[0]));
```
