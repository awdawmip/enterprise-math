# X6 R357 — first endpoint 14 closure and multi-anchor bucket tradeoff

2026-11-30. Author computation and proof, NOT_REVIEWED. Informed independent TASK_RESEARCH auxiliary static observer algebra; no formal Task/CLAIM/Result/Review mutation; Researcher-ID and Activity association unconfirmed. Parent R356 at 508bd5663bb9fc751715d0a730e2afd07474071c:research_notes/portable_direct/2026-11-30_r2_x6_r356_first13_closure_anchor_index.md, blob aea971b593c5b5bd9ec0f4ed5462a8da79000b79, matched control Source 3f2426dbc499d9a4d85c1e4a00c2c77733330d63. At this Source the complete portable_direct Git tree had no later R2 R357+ file. Frozen R354 executable at 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md, blob 74919f1ff542f7d56ecb2f55025909937bd2506f. P,E,N, 98 oriented germs, 47 joint labels, pencil and necessary recurrence unchanged. Exact native query r2-20261130-1238-x6-read SUCCEEDED, observed 2026-11-30T04:38:30.360787Z, Source 3f2426dbc499d9a4d85c1e4a00c2c77733330d63, NO_CANONICAL_PUBLICATION_DIRECTORY, native owner projection not evaluated and execution authorization false. Backend client identity check succeeded but not researcher authorization. Global main entry blobs matched immutable snapshot 9720bfc7d3b2835c322e7414b3788f59960d4731 (bootstrap 25ae05640c7920104820dba91a1df5e9fafca25e; manual 108cd58e0458070b5f1a8171d2f66c8c3d0aa613). Global P000 V4 projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source P000 V5, Heartbeat, joint preservation, residual fidelity and ACTIVE worldview, continuation/portable protocols and current research method read. This is the existing finite auxiliary observer algebra, not a native time evolution or native BRC residual attribution.

## Finite closure

All first=14, second=15..47, third through fifth increasing indices up to 50. Coverage C(36,4)=58905; prefix j covers C(50-j,3). As in R356, inherit R333 pencil uniqueness and completeness, exclusion of collinear triples, delegation of >5-zero cases to R333. For admissible exact-five roots construct primitive projective coefficients, assert exact zero set and nonsingular determinant, compute both signs on every oriented germ, cross-check label capacity on every distinct root mask. Run the unchanged necessary recursive test on both masks where direct capacity does not exclude. All exact-five candidates excluded; zero coarse survivors, so no refinement necessary. All operations are exact BigInt in the inherited solver, executed on new input only. No new claim for <=4 zero roots or internal nonlinear observations. Mother bound 1<=K6<=2 unchanged.

Rows fields: second, combinations, admissible, high, direct, recursive. All survivors zero.
```json
[[15,6545,4675,4,4196,475],[16,5984,5144,0,4993,151],[17,5456,5077,0,4693,384],[18,4960,4558,2,3834,722],[19,4495,3534,2,3322,210],[20,4060,3284,5,3051,228],[21,3654,3093,2,2979,112],[22,3276,2941,4,2595,342],[23,2925,2489,0,2412,77],[24,2600,1521,0,1492,29],[25,2300,1907,0,1808,99],[26,2024,1161,1,1120,40],[27,1771,1621,4,1475,142],[28,1540,1360,0,1243,117],[29,1330,1174,2,1166,6],[30,1140,755,0,712,43],[31,969,889,0,853,36],[32,816,604,0,559,45],[33,680,604,0,596,8],[34,560,486,0,447,39],[35,455,362,1,311,50],[36,364,307,0,303,4],[37,286,229,0,229,0],[38,220,79,0,79,0],[39,165,121,0,120,1],[40,120,40,0,40,0],[41,84,64,0,64,0],[42,56,16,0,16,0],[43,35,25,0,25,0],[44,20,4,0,4,0],[45,10,3,0,3,0],[46,4,3,0,3,0],[47,1,0,0,0,0]]
```
Batches fields: second lo,hi,classes,high,c0,uniqueMasks,checks,calls,checksum. Each batch bank=2225, rays=1028, exactMaskChecks=uniqueMasks.
```json
[[15,15,4671,4,228,4232,1990315,3482,"3c110b25ca7e7050381bda65fa6ee6e4"],[16,21,24679,11,1435,21906,4234401,7257,"ba367b64104f5bdd0e9738c0f2edf849"],[22,31,15807,11,2018,13772,1903083,3006,"d33f5196171fa30372022de384c5f667"],[32,47,2946,1,0,2706,460326,891,"32a586cb67182a77534f3e309b9c690c"]]
```
Totals:
```json
{
  "combinations": 58905,
  "admissible": 48130,
  "high": 27,
  "direct": 44743,
  "recursive": 3360,
  "classes": 48103,
  "c0": 3681,
  "uniqueMasks": 42616,
  "checks": 8588125,
  "calls": 14636,
  "survive": 0,
  "cumulativeCombinations": 1972068,
  "cumulativeClasses": 1609205,
  "remaining": 376992
}
```

## Multi-anchor bucket extension and exact cost criterion

Generalize R356 singleton anchors: choose any nonempty H(W) subset W for each nonempty false witness W, group by H(W), G_H={W:H(W)=H}. A query X contains a false witness iff some H subset X and some W in G_H satisfy W subset X. Necessity follows from H subset W subset X; sufficiency from the full test and R348 inclusion monotonicity. Thus one may use up to k anchors (deterministically the k least set bits); group key is the full anchor bitmask. Keep the complete witness; the anchor is only a retrieval gate. Empty witnesses, if applicable, need a separate unconditional case; F_d(empty)=true here. FIFO stores the key with its witness, so eviction need not recompute it.

The finer filter need not improve total work. For a fixed cache, let a single anchor bucket G split into r nonempty finer-key buckets G_i of sizes n_i with key H_i containing the original key H. For a query X with no witness in this cache (or if scanning all candidates without early exit), replacing the bucket by a flat finer index changes the number of gate plus full comparisons by exactly
  Delta(X) = (r-1) - 1_{H subset X} * sum_{i: H_i not subset X} n_i.
Indeed the original costs 1 + |G|*1_{H subset X}; the replacement costs r + sum_i n_i*1_{H_i subset X}. In a no-hit query distribution, expected benefit exists exactly when the expected saved full comparisons exceed r-1. If costs of gates and full tests differ, weight the two terms accordingly; construction, allocation, key extraction and eviction are additional costs. For hits, early termination changes the examined prefix, so the full-scan criterion is not a measured runtime predictor for arbitrary queries. A hierarchical index can avoid charging r child gates when H is absent, but needs its own evaluation. Proof is a scope-specific retrieval equivalence; no native observer erasure, no claim of new canonical tool.

## Executed multi-anchor experiment

New prefix [14,15] baseline: 4671 exact-five classes excluded, 4 high delegated, 4232 distinct masks, 1990315 capacity checks, 3482 calls, checksum 3c110b25ca7e7050381bda65fa6ee6e4. Four FIFO32 variants use k=1,2,3,4 anchor bits per witness, retaining complete witnesses and storing the anchor on the FIFO entry. All variants independently produced identical classification, checksum, mask counts, 1300908 checks, 3125 calls, 751 false hits, 1497 learned and 1369 evicted. Fields k,gateChecks,gateSkip,wchecks,whits,wlearned,wevicted,anchorExtractions,groupsCreated:
```json
[[1,19029,51952,26611,751,1497,1369,1497,178],[2,28659,58331,21022,751,1497,1369,2994,318],[3,34858,61993,17733,751,1497,1369,4491,450],[4,39710,64295,15415,751,1497,1369,5978,544]]
```
Counted retrieval tests (gate+full): 45640,49681,52591,55125 respectively. k=4 reduces full tests from 26611 to 15415 but total tests increase by 9485. Even excluding the additional anchor extractions and groups created, this flat finer-index strategy loses on this prefix. Cache use itself reduces capacity checks from 1990315 to 1300908 (34.64% approx). The k=1 variant is the best counted retrieval strategy among these four on this new prefix. This is an operation-count result, not a stable runtime or universal complexity conclusion.

## Reproduction

Extract first JS fence from pinned R354; use everything before 'function refine' (P,E,N and run). For baseline append:
```js
for(const [lo,hi] of [[15,15],[16,21],[22,31],[32,47]]) console.log(JSON.stringify(run(P,E,N,14,lo,hi)));
```
For multi-anchor variants replace the entire single-line function can(s,d) with the following code. Add the counters gateChecks,gateSkip,wchecks,whits,wlearned,wevicted,anchorExtractions,groupsCreated immediately before stats in the run return object. Set K=1,2,3,4 in separate executions, then run(P,E,N,14,15,15).
```js
let witness=Array.from({length:6},()=>[]),groups=Array.from({length:6},()=>new Map()), gateChecks=0,gateSkip=0,wchecks=0,whits=0,wlearned=0,wevicted=0,anchorExtractions=0,groupsCreated=0;
function anchor(s){let a=0n;for(let i=0;i<K&&s;i++){let b=s&-s;a|=b;s^=b;anchorExtractions++}return a}
function can(s,d){let m=memo[d],v=m.get(s);if(v!==undefined)return v;calls++;let c=count(s);if(c>2**d-1)v=false;else if(c<=d)v=true;else{
 let w=witness[d],g=groups[d];for(let [a,ws] of g){gateChecks++;if((s&a)!==a){gateSkip+=ws.size;continue}for(let z of ws){wchecks++;if((s&z)===z){whits++;m.set(s,false);return false}}}
 v=false;let cap=2**(d-1)-1;for(const [a,b] of (c===2**d-1?S:Q)){checks++;let x=a&s,y=b&s,cx=count(x),cy=count(y);if(cx>cap||cy>cap)continue;if(cx<cy)[x,y]=[y,x];if(can(x,d-1)&&can(y,d-1)){v=true;break}}
 if(!v){if(w.length===32){let [z,a]=w.shift(),ws=g.get(a);ws.delete(z);if(!ws.size)g.delete(a);wevicted++}let a=anchor(s);if(!g.has(a)){g.set(a,new Set());groupsCreated++}g.get(a).add(s);w.push([s,a]);wlearned++}}
 m.set(s,v);return v}
```
Next: first=15, second=16..47. Remaining 376992 five-point combinations; prioritize closure. Retain single-anchor index as tested default for cache experiments; if worth investigating, compare hierarchical gate splitting with query-dependent cost including maintenance on NEW input only. Independent review and Activity association remain pending.
