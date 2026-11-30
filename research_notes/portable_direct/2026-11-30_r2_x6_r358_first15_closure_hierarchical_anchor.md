# X6 R358 — first endpoint 15 closure and hierarchical anchor gate tradeoff

2026-11-30. Author computation and proof, NOT_REVIEWED. Informed independent TASK_RESEARCH on the same finite auxiliary static observer algebra; no native dynamics, native residual attribution or shared Task/CLAIM/Result/Review mutation. Researcher-ID and Activity association unconfirmed. Parent R357 at e86cafded346e5b22cce094674204ff1385ad0f2:research_notes/portable_direct/2026-11-30_r2_x6_r357_first14_closure_multi_anchor_trial.md (blob fc58540488258a080eaa705181a695cc1675e719), matched main. Current Source a5b0c7f359b6de8b0a80436767c012960ffb9295. Exact read r2-20261130-1307-x6-read SUCCEEDED 2026-11-30T05:07:53.348905Z, NO_CANONICAL_PUBLICATION_DIRECTORY; owner projection not evaluated, execution authorization false. Backend transport authenticated, not researcher authority. Global main entry blobs matched snapshot 9720bfc7d3b2835c322e7414b3788f59960d4731 (bootstrap 25ae05640c7920104820dba91a1df5e9fafca25e, manual 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); P000 V4 projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source foundation startup e187042f8b16f974c962609b9c69c457e6a84a02, ACTIVE worldview and applicable informed research, continuation/portable, method and evidence rules read. Frozen R354 executable at 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md, blob 74919f1ff542f7d56ecb2f55025909937bd2506f. P,E,N, 98 oriented germs, 47 joint labels, bank of 2225 observations and necessary recurrence unchanged.

## Finite closure

All first=15, second=16..47, third through fifth increasing indices up to 50. Coverage C(35,4)=52360; each prefix j covers C(50-j,3). Inherit R333 pencil uniqueness/completeness and high-zero delegation and R354/R357 test: no collinear triple on a nonsingular conic, construct primitive projective coefficients, assert exact zero set and nonzero determinant, evaluate oriented germ signs by first nonzero coefficient, cross-check joint label count on each distinct root mask. Both sign branches must pass the necessary depth-5 recurrence; a failure on either excludes the root. Every exact-five candidate excluded, zero coarse survivors; no midpoint refinement needed. All scientific arithmetic in inherited solver uses exact BigInt (bounded popcount uses exact 32-bit operations). Mother bound 1<=K6<=2 unchanged; no claim on <=4 endpoint roots or internal nonlinear observations.

Rows: second,combinations,admissible,high,direct,recursive. All survivors zero.
```json
[[16,5984,4879,1,4502,376],[17,5456,4387,0,3968,419],[18,4960,3906,2,3155,749],[19,4495,2939,0,2677,262],[20,4060,2714,4,2294,416],[21,3654,2563,0,2396,167],[22,3276,2398,1,2150,247],[23,2925,2011,0,1885,126],[24,2600,560,0,531,29],[25,2300,1545,0,1292,253],[26,2024,1323,0,1241,82],[27,1771,1261,0,1136,125],[28,1540,1025,0,876,149],[29,1330,871,0,851,20],[30,1140,723,0,663,60],[31,969,598,0,590,8],[32,816,458,0,396,62],[33,680,359,0,358,1],[34,560,262,0,253,9],[35,455,166,0,145,21],[36,364,139,0,133,6],[37,286,89,0,85,4],[38,220,9,0,9,0],[39,165,37,0,31,6],[40,120,4,0,3,1],[41,84,19,0,14,5],[42,56,1,0,1,0],[43,35,5,0,5,0],[44,20,0,0,0,0],[45,10,0,0,0,0],[46,4,0,0,0,0],[47,1,0,0,0,0]]
```
Batch fields: lo,hi,classes,high,c0,uniqueMasks,checks,calls,checksum. Each batch bank=2225, rays=1028, exactMaskChecks=uniqueMasks.
```json
[[16,16,4878,1,261,4434,875627,1728,"65571c9c7125e92edc91b55ef784eb01"],[17,22,18900,7,872,16904,5870343,9952,"5909ab7ea49b97dedb8dc6d32a805bdc"],[23,32,10375,0,650,8928,2162603,3587,"773f8f41358429d06a75170059078fe9"],[33,47,1090,0,0,1045,290010,690,"abcdc229b1114226181625bba5ddde7d"]]
```
Totals:
```json
{
  "combinations": 52360,
  "admissible": 35251,
  "high": 8,
  "direct": 31640,
  "recursive": 3603,
  "classes": 35243,
  "c0": 1783,
  "uniqueMasks": 31311,
  "checks": 9198583,
  "calls": 15957,
  "survivors": 0,
  "cumulativeCombinations": 2024428,
  "cumulativeClasses": 1644448,
  "remaining": 324632
}
```

## Hierarchical gate lemma and exact no-hit criterion

For a fixed depth and finite witness bucket G with nonempty anchor H contained in every witness, partition G into r nonempty children G_i, sizes n_i, whose additional anchors B_i are subsets of each witness in G_i (B_i may be empty). Test H first; only if H subset X, test each B_i subset X, then the complete witnesses in surviving children. This exactly preserves existence of W subset X: every such W passes both gates, and a hit still requires the complete inclusion. R348 gives the false conclusion. Thus FIFO insertion/eviction can preserve full witnesses and the result regardless of bucket grouping. An empty witness, if applicable, is checked separately; F_d(empty)=true here.

For a no-hit query X (or a complete scan), with one unit per gate or complete comparison, flat parent cost = 1 + I_H sum_i n_i. Hierarchical cost = 1 + I_H (r + sum_i n_i I_Bi). Difference hierarchy minus parent:
  Delta_h(X)=I_H [r - sum_{i:B_i not subset X} n_i].
Hence conditional on the parent passing, subdivision pays iff skipped complete comparisons exceed r. For an arbitrary no-hit distribution, let p=Pr(H subset X); if p>0, expected savings iff sum_i n_i Pr(B_i not subset X | H subset X)>r. If p=0, neither method has retrieval advantage. Weighted versions replace r by sum of child gate costs and n_i by the corresponding complete-test costs. If parent has one child, use the same criterion (one gate can still be valuable). Unlike R357 flat multi-anchor splitting, the hierarchy never charges child gates when parent fails. Early-exit hits and mutation costs require direct measurement; this formula does not assert runtime improvement.

## Executed comparison

On new prefix [15,16] baseline excluded 4878 classes, 1 high delegated, 4434 unique masks, 875627 capacity checks, 1728 calls, checksum 65571c9c7125e92edc91b55ef784eb01. Single-anchor (MODE=1) versus hierarchical 2-anchor (MODE=2), FIFO32 per depth. Both returned identical full row, checksum, counts, 591054 checks, 1590 calls, 317 false witness hits, 809 learned and 691 evicted. Fields: mode,parentGates,childGates,fullChecks,hits,learned,evicted,anchorExtractions,mapCreateDeleteEvents.
```json
[[1,9651,0,11840,317,809,691,809,386],[2,9651,3564,8733,317,809,691,1618,504]]
```
Retrieval totals: 21491 versus 21948. Hierarchical saved 3107 full checks but added 3564 child gates, net +457 tests (2.13%); also more extraction and map mutation. Map events count bucket create/delete only, not total maintenance or timing. FIFO itself reduced capacity checks by 284573 (32.50%). Retain singleton as default for now. A child gate can be enabled only in buckets where measured conditional rejection mass warrants its cost, rather than universally. No stable runtime claim.

## Reproduce

Extract first actual JS fence from pinned R354 (regex `/\x60\x60\x60js\n([\s\S]*?)\n\x60\x60\x60/`), take text before 'function refine'. Use the unchanged run(P,E,N,15,lo,hi) for [[16,16],[17,22],[23,32],[33,47]]. For the two cache variants replace the entire original single-line function can(s,d) with the following; add gates,childGates,wchecks,hits,learned,evicted,extract,maintenance before stats in the run return object. Declare MODE=1 or 2 outside run, execute run(P,E,N,15,16,16).
```js
let fifo=Array.from({length:6},()=>[]), groups=Array.from({length:6},()=>new Map()), gates=0,childGates=0,wchecks=0,hits=0,learned=0,evicted=0,extract=0,maintenance=0;
function can(s,d){let m=memo[d],v=m.get(s);if(v!==undefined)return v;calls++;let c=count(s);if(c>2**d-1)v=false;else if(c<=d)v=true;else{
 let w=fifo[d],g=groups[d];for(const [a,children] of g){gates++;if((s&a)!==a)continue;for(const [b,ws] of children){if(MODE===2){childGates++;if((s&b)!==b)continue}for(const z of ws){wchecks++;if((s&z)===z){hits++;m.set(s,false);return false}}}}
 v=false;let cap=2**(d-1)-1;for(const [a,b] of (c===2**d-1?S:Q)){checks++;let x=a&s,y=b&s,cx=count(x),cy=count(y);if(cx>cap||cy>cap)continue;if(cx<cy)[x,y]=[y,x];if(can(x,d-1)&&can(y,d-1)){v=true;break}}
 if(!v){if(w.length===32){let [z,a,b]=w.shift(),ch=g.get(a),ws=ch.get(b);ws.delete(z);if(!ws.size){ch.delete(b);maintenance++}if(!ch.size){g.delete(a);maintenance++}evicted++}
 let a=s&-s,t=s^a,b=MODE===2?(t&-t):0n;extract+=MODE;if(!g.has(a)){g.set(a,new Map());maintenance++}let ch=g.get(a);if(!ch.has(b)){ch.set(b,new Set());maintenance++}ch.get(b).add(s);w.push([s,a,b]);learned++}}
 m.set(s,v);return v}
```

Next first=16, second=17..47; 324632 five-point combinations remain. Prioritize finite closure; optional adaptive gate cost experiment only on new input. Independent review and Activity association pending.
