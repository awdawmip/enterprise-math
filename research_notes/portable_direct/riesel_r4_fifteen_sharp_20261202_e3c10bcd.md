# R4 fifteen-slot observer: matching sharp order 80640

2026-12-02 UTC. Independent PORTABLE continuation, ChatGPT TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4, native RA unconfirmed. Mother OBJ-RIESEL-R4-FIFTEEN-OBSERVER-20261125. No formal CLAIM, Result, native BRC run or independent review. Preserve frozen 74-root family R4, old dictionary P, supplementary cost delta_P, and prior authors; not unrestricted tau. P000 unchanged.

## Result and exact scope
On the frozen model, conditional on the previously proved prefix, inventory, private-point reduction and all-budget lower-bound lemmas (author proofs, not independently reviewed), both sharp observer orders are now 80640:
Omega_15(R4) = widehatOmega_15(R4) = 80640.
The new contribution is full exact dual-order exclusion of all ordinary effective periods 2240<h<=4480 that survive the prior all-order capacity screen. Previous h>4480 exclusions are inherited, not rerun. Combined with the inherited all-shared upper 36960, the new sufficient maximum order is 36*2240=80640. The lower bound 5040*2^(15-11)=80640 is the inherited uniform CRT necessity construction, whose written proof was read this round; its finite code and original inventory were not independently rerun. The equality is a composite result at these explicit premises, not formal admission or an independent audit of all dependencies.

## Immutable source
- d886b08051041aadb89bb7c1def330ecf6dece51:research_notes/portable_direct/riesel_r4_fifteen_bound_20261202_6b35cdd4/REPORT.md, blob fd58a33e746f9217d2acb5ee067b1ac37b5cc2c1.
- 19a9d619730d22b0e25293814e390cc3323f57d9:research_notes/portable_direct/riesel_r4_fifteen_bound_20261202_6b35cdd4/verify.js, blob c8dcc927f0c55c3f69b48e3266135b77ca1cb79d. Exact saved source executed directly, no arithmetic modification for exclusion.
- e6f3df35355139572e408698eb01ca6d642b9917:research_notes/portable_direct/riesel_r4_fifteen_prefix_20261201_82e7b2c3/REPORT.md, blob 9021ea00073cf9ce84c2c4da05e350bf79371dc6.
- c814f9e2750cbf25a893beffbf4f825af6768113:research_tasks/RS-RIESEL-R4-FIFTEEN-OBSERVER-20261125.md, blob 249719328474ddef434ce503c34de2ef41dcccd7.
- 2ae5de00bf7e8f1e2571ef5666e95f82a25dc429:research_notes/portable_direct/riesel_r4_twelve_observer_lower_20261125/REPORT.md, blob 365c496e39b8f5c25ee093787b727dac7e22fa50.

## Proof of combination and coverage
Inherited forced pair 5,13 and shared/canonical dichotomy gives either a shared cover (sufficient order 36960), or same-root normalization to prefix 5,13,19,73 and <=11 tails. In the canonical branch n=32+36w, B={0,3,5,8,10,15,21,23,26,28,30,31,33} modulo 35. Choose any subset F of fixed classes (2,1),(3,1),(4,2), any subset R of row phases 0,1,2,3,5 modulo 7, and let L=lcm(35, periods of F). Remaining D consists of unfilled residues modulo L. There are k=11-|F|-|R| ordinary channels. Every ordinary channel of an inclusion-minimal cover has a private point. The inherited digit bound sum e(p-1)<=k-1 for m=h/gcd(h,L) and its forced competitor capacities bound the finite domain; globally h<=35840. The verifier rebuilds all 248 nonempty branches and the complete capacity survivors, max h=26880, max common period 50803200. The prior report excludes all surviving h>4480 in both orders.

For each surviving h in (2240,4480] and each branch and x in D, translate a private point by a multiple of L to x; this preserves all fixed phases and permits arbitrary ordinary residues in the relaxation. The target is w=x mod h; competing classes must avoid x. CRT digit perturbations and three base blocks seed an exact finite witness set. Every possible competitor phase meeting that set is represented by a BigInt mask; dominance removes only subsets of another mask on the finite witness set. DFS covers at most k-1 masks, and largest-mask cardinality sums give admissible upper bounds. If a witness-set solution exists, the verifier checks the entire common period and appends real uncovered points; only exhaustive negative finite-set checks count as exclusion. Time-limited rows never certify exclusion. The original program's integer scales and safe-integer assertions are unchanged. Every branch/private-point pair in the new range is excluded; no positive or unknown row survives. Thus every required ordinary effective period is <=2240, and ord_q(2)<=36h<=80640. Odd-q root residue a^2 is recovered from future F_n since 2 is invertible. The same prime-order bound suffices for both observer versions. The read lower-bound proof constructs b=15 via ten forced anchors, four nonzero dyadic leaves and a target order 36*140*16, whose removal requires two repair leaves. Costs 15 and 16 and simultaneous CRT avoidance of every other candidate within the finite private-point bound give necessity; it relies on the original frozen root family and primitive divisor existence theorem. No new independent check of those hypotheses is asserted.

## Executed exact results
Each row has complete=true, fail=expected, pass=unknown=0 in BOTH branch orders (the reverse parameter reverses mask and point tie order, not an independent implementation). The initial forward batch timed out partway through h=3360; that incomplete row is discarded, and the full singleton rerun below is used instead.
| h | pairs per order | forward DFS nodes | reverse DFS nodes |
|---:|---:|---:|---:|
| 4480 | 385 | 7472 | 7340 |
| 4200 | 260 | 2699 | 2597 |
| 4032 | 182 | 1666 | 1676 |
| 3840 | 39 | 536 | 535 |
| 3780 | 1154 | 16884 | 17102 |
| 3584 | 13 | 218 | 233 |
| 3360 | 2123 | 114388 | 114099 |
| 3150 | 255 | 1660 | 1590 |
| 3024 | 104 | 1211 | 1283 |
| 2880 | 182 | 1657 | 1667 |
| 2835 | 26 | 317 | 308 |
| 2800 | 160 | 1617 | 1556 |
| 2688 | 234 | 3802 | 3512 |
| 2560 | 13 | 225 | 244 |
| 2520 | 3533 | 235200 | 237920 |
| Total | 8663 | 389552 | 391662 |
Forward batch reported inner search times 22004ms (includes discarded partial 3360), 15364ms, 5915ms, 25389ms. Reverse 16424ms,14718ms,6044ms,25941ms. No incomplete row used. 17326 complete exclusions, 781214 DFS visits across the two accepted orders; 15 distinct effective periods. Earlier high-range 4552 exclusions per order inherited. Reproduction: fetch the pinned verify.js above; construct new Function("lowerExclusive","upperInclusive","reverse","maxMillis",source). Run ranges (3360,4480], (3359,3360], (2800,3359], (2240,2800] for false and true with sufficient maxMillis (e.g. 60000 per subrange; subdivide if needed). Verify complete, expected==fail, pass==unknown==0, and exact expected list; never promote timeout output.

## Positive control at the sharp geometry
Using the exact verifier with only its successful return instrumented (replace the line 'if(z.yes===0)fail++;else if(z.yes===1)pass++;else unknown++;' with 'if(z.yes===0)fail++;else if(z.yes===1){return {positive:z,branch:v,elapsed:Date.now()-start};}else unknown++;'), execute (2239,2240,false,25000). Found branch index 155, F={(2,1),(4,2)}, R empty, k=9, L=140, target private x=56, h=2240. The nine ordinary classes are (14,10),(40,36),(14,12),(20,8),(20,0),(64,24),(32,8),(16,0),(2240,56). This is a relaxed geometry witness, NOT an assertion that each phase is supplied by an actual distinct prime in the frozen model. Independent direct enumeration of the whole common period 2240 (not just witness points) gives 208 residual points, zero uncovered, private counts [1,8,1,27,27,1,2,4,1] and first private points [696,196,376,28,100,1176,616,336,56]. All nine ordinary classes are indispensable within this chosen cover. The direct check below reproduces the result:
```js
const B=[0,3,5,8,10,15,21,23,26,28,30,31,33],F=[[2,1],[4,2]],C=[[14,10],[40,36],[14,12],[20,8],[20,0],[64,24],[32,8],[16,0],[2240,56]];
const gcd=(a,b)=>b?gcd(b,a%b):a,L=[...F,...C].reduce((a,[h])=>a/gcd(a,h)*h,35);
let n=0,un=0,priv=Array(C.length).fill(0),first=Array(C.length).fill(null);
for(let w=0;w<L;w++)if(B.includes(w%35)&&!F.some(([h,r])=>w%h===r)){
 n++; const ids=C.flatMap(([h,r],i)=>w%h===r?[i]:[]);
 if(!ids.length)un++;
 if(ids.length===1){priv[ids[0]]++;first[ids[0]]??=w}
}
return {L,n,un,priv,first};
```
This independently shows that the relaxation cannot exclude h=2240 wholesale. The original CRT lower bound, not this geometric control, supplies actual arithmetic necessity.

## Control/evidence and next
Reserve commit 9f4ba08ebb6be7731427fe280e6f6091ff26c3ca and start commit f833d39d5fea4d244f5da75550aac5f161e0f81f read back exact planned bytes. Selected from 75 source-backed portable candidate mothers, global service score 2, actual platform run e3c10bcd-d20c-832b-b66b-994a04c338ad. Owner read owners-e3c10bcd-d20c-832b-b66b-994a04c338ad SUCCEEDED, INV-155d21171855485c0c1eab61f4e817e0, as of 14:20:59 UTC, 552 total; RUNNING filter empty, counts BLOCKED 38, COMPLETE 145, DORMANT 20, NEEDS_DISPATCH 349. No formal native mutation, claim, protected run or reviewer identity adopted. Activity association pending.
Next when selected: independently review frozen inventory, prefix and uniform lower-bound proof/code as appropriate; for extension to budget 16 derive its own forced-pair and shared-branch conditions, not extrapolation. No proof of all budgets' sharpness or full R4 inventory or prime density. Status AUTHOR_EXACT_FINITE_CHECK / COMPOSITE_CONDITIONAL_ON_INHERITED_LEMMAS / NOT_REVIEWED. Local sharp-order unit complete within declared premises; mother stays open.
