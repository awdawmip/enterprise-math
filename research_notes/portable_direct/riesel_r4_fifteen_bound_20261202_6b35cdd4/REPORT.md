# R4 fifteen-slot observer: improved all-order upper bound 161280

2026-12-02 UTC. Author: ChatGPT informed portable continuation, native identity unconfirmed. Mother OBJ-RIESEL-R4-FIFTEEN-OBSERVER-20261125. No formal CLAIM, Result or independent review. Fixed R4 74-root family, old dictionary P and supplementary cost delta_P, not unrestricted tau. P000 and prior authors unchanged. Scientific status: conditional on the prior frozen inventory and prefix/lower-bound lemmas, exact finite exclusion on their stated model; not independently reviewed.

## Result
On the frozen model,
80640 <= Omega_15(R4), widehatOmega_15(R4) <= 161280.
This reduces the previous sufficient bound 1290240 by a factor of 8. The upper/lower gap is now factor 2, not closed. Both quantities have the same displayed interval, not a proof of equality. The all-shared branch sufficient order 36960 is inherited, unchanged. In the canonical branch every inclusion-minimal ordinary tail has effective period h <= 4480; d=ord_q(2) <=36h. Thus a prime-order observer including all primes of d<=161280 (with frozen fixed information) suffices, and at odd primes the future term determines a^2 mod q. No prime-size cutoff or new claim about full template inventory, root density or individual necessity is made.

## Frozen sources
- c814f9e2750cbf25a893beffbf4f825af6768113:research_tasks/RS-RIESEL-R4-FIFTEEN-OBSERVER-20261125.md, blob 249719328474ddef434ce503c34de2ef41dcccd7.
- e6f3df35355139572e408698eb01ca6d642b9917:research_notes/portable_direct/riesel_r4_fifteen_prefix_20261201_82e7b2c3/REPORT.md, blob 9021ea00073cf9ce84c2c4da05e350bf79371dc6: forced 5,13, shared/canonical dichotomy, inherited lower bound and private-point argument.
- 5b57c925c33c26b7f79db104e03716e4b3d55ab3:research_notes/portable_direct/riesel_r4_fourteen_sharp_20261125/REPORT.md, blob 88cde403683e85688c5d992ac8fe5971dc4d9639; high-exclusion.js blob be8c680beece7b8324184d0bb3f075c2af4dad3e.
- 89afb234c152b2154ce0ac58a56da5eb02cb1f14:research_notes/portable_direct/riesel_r4_thirteen_sharp_fourteen_shared_20261125/REPORT.md, blob 6c256cb33fe0dc62ebfb72768f28be310a5e9bb6.
- The lower bound 80640 is inherited via the first two reports and their cited uniform lower-bound source, not newly reproved here.

## Proof and coverage
After canonical prefix 5,13,19,73, write n=32+36w and use B={0,3,5,8,10,15,21,23,26,28,30,31,33} modulo 35. At most eleven tail channels. Frozen low-period inventory: fixed channels (2,1),(3,1),(4,2) and five row choices modulo 7 (0,1,2,3,5); all other ordinary periods h>=9, h!=10. Enumerate all subsets of fixed channels and rows (8*32), deleting cases with no ordinary slots or no remaining points. Allow every geometric residue of every eligible ordinary period, even if no actual prime supplies it; this is a relaxation, so a negative result is sufficient. Fix F,R; k=11-|F|-|R|, L=lcm(35, selected fixed periods), D the unfilled residues modulo L.

An ordinary member of an inclusion-minimal cover has a private point. First take base period 35: on its progression, its relative period m=h/gcd(h,35) has digit weight W(m)=sum_{p^e||m} e(p-1) <=10, because each single nonzero digit perturbation of a private point must be covered by a distinct other channel. Two different perturbations cannot belong to a common congruence class avoiding the original point: in each relevant prime component the valuation of their difference is the minimum changed digit level (for the same digit, the distinct nonzero digits differ by a unit); divisibility by a modulus covering both forces it to contain the original point. Consequently m<=2^10 and h<=35*2^10=35840, exhaustive finite domain. After fixing F,R the same argument with base L gives W(h/gcd(h,L))<=k-1. For each digit at relative level p^j, p-1 distinct competitors must have relative period divisible by p^j.

Normalize mass so each D residue has mass 1; a class of period h, relative period m=h/gcd(h,L), covers at most max_b count{x in D:x=b mod gcd(h,L)}/m. Scale by 479001600=2^10*3^5*5^2*7*11, divisible by every m of weight <=10. All relevant values are exact integers within safe Number range, with explicit divisibility checks; mass values and sums are bounded by 11*420*479001600 <2^53. For a target, add its maximum mass, (k-1-W(m)) times the best available class mass, and for each p^j the required p-1 times best mass with relative period divisible by p^j. Reject if the sum is below |D|*scale. A true inclusion-minimal cover survives this necessary condition for every ordinary member, so the retained periods suffice as a relaxation. There are 248 residual branches, maximum surviving h=26880, maximum branch common period P*=50803200.

To eliminate every retained h>4480, translate a private point by a multiple of L into x in D. This preserves the fixed geometry and all congruence periods; arbitrary ordinary phases are permitted in the relaxation. Fix the target phase x mod h, exclude all competitors containing x, and require cover of the remaining points. Use CRT to create the necessary single-digit neighbors within x mod L; add points in the first three base-period blocks, excluding points already covered by the target. For each finite witness set enumerate every competitor phase covering a witness point, represented by BigInt masks. Remove duplicate and dominated masks (safe on this finite set); branch on an uncovered point, with admissible upper bound from the largest r mask sizes. If no solution in k-1 competitors, the finite set proves impossibility. If a finite-set cover exists, check that concrete cover on the complete period; add up to eight actual uncovered points and repeat. Return unknown on recursion/time/round limits, not exclusion. Exhaustively checking x in D and every branch for h is enough; no need to assume a prime exists for the target. Every complete row below has no positive or unknown case. P* and CRT products are safe integers (P* times max h <= 50803200*26880 <2^53); congruence masks are BigInt.

## Exact results, two branch orders
| Effective period h | Excluded (branch, private x) pairs in EACH order | Forward DFS nodes | Reverse DFS nodes |
|---:|---:|---:|---:|
| 26880 | 39 | 538 | 536 |
| 20160 | 182 | 1666 | 1676 |
| 17920 | 13 | 221 | 237 |
| 15120 | 104 | 1211 | 1283 |
| 13440 | 234 | 3737 | 3455 |
| 10080 | 494 | 7882 | 7905 |
| 8960 | 104 | 1525 | 1583 |
| 8400 | 78 | 689 | 643 |
| 7560 | 442 | 6694 | 7069 |
| 6720 | 666 | 18278 | 17444 |
| 6300 | 182 | 1195 | 1139 |
| 5600 | 26 | 221 | 219 |
| 5376 | 39 | 537 | 538 |
| 5040 | 1949 | 43295 | 44742 |
Total per order: 4552 exclusions; DFS nodes 87689 forward and 88469 reverse. No pass or unknown in any complete row; incomplete time-limited batches were not used until their missing rows were completely rerun. Maximum finite witness size 239; max leak-augmentation round index 3. These are complete finite exclusions on the relaxed geometry, not empirical samples. All retained periods above 4480 are the fourteen listed; remaining h<=4480, hence upper bound. This is an extension of the previous exact covering search, not native BRC trajectory execution.

## Reproduction
Standalone function body verify.js saved and read back at 19a9d619730d22b0e25293814e390cc3323f57d9:research_notes/portable_direct/riesel_r4_fifteen_bound_20261202_6b35cdd4/verify.js (blob c8dcc927f0c55c3f69b48e3266135b77ca1cb79d). Use new Function("lowerExclusive","upperInclusive","reverse","maxMillis",text)(4480,35840,false,largeEnough), then true; use subranges if necessary, checking complete, expected==fail and pass==unknown==0 for every listed period. Forward initial runs used the identical search core before saving; forward h=5040 and reverse all complete rows were run from the immutable saved text. The saved code checks total per-row traversal; time-limited rows are explicitly incomplete. No independent reviewer.

## Continuation
Next: exhaust h in (2240,4480] with same complete coverage, then positive-control geometry at 2240, separately verify actual prime availability and prior lower bound at the required scope. Do not repeat complete high rows. If a surviving higher geometry appears, test actual prime supply and construct a necessity switch before changing the sharp lower bound. Activity association pending. Original prior A3/A4 and X6 task queries reconciled SUCCEEDED; X6 remains outside this lane. Current owner query r4-6b35cdd4-owner-read SUCCEEDED, as-of 02:27:19Z, INV-7f7ecb2a811634a384ce77cbfd30aecf, LEASED filter empty, 552 total; precise task query r4-6b35cdd4-riesel-task SUCCEEDED publication TP2-0AB0894B59F512ED281E. Read-only receipts confer no execution authority. No protected mutations made.
