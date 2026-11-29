# T6 unrestricted p17: complete Q=8 exclusion, Q<=7 under five positive moments

Progress-Event-ID: dvr-20261129-2300-p17-q8-full. Continuing Driver author-side evidence, shared informed context. Preserve prior contributor identities, no independent decisive review or Task claim. Original observer bridge, squared-17 exclusion after cancellation, separate exponent mass budgets <=2331 and equality H1..H5 retained; no maximum-prime or H0 restriction.

## Proposition

For each side U let q(U)=sum floor(a/17) over once-17 atoms d=17a, 17 not dividing a, each mass 17a-1. For the cancellation-normalized pair, Q=q(A)+q(B). Prior Q<=8 at 9dd0f2aa86748c0f10560260b37fff2af2d7983e. If Q=8, up to interchange the exhaustive splits are (0,8),(1,7),(2,6),(3,5),(4,4). Prior proofs exclude first two at 81c51e026e15316f670a66f6bd17c980a304b9ba, (2,6) at f1f1de17eaa88d46d350e432c84e4317f2cbc326, and new complete (3,5) at 0d10aa6952bf3a7ce28feb90e8d41aa5436746c6. Here the remaining equal split is excluded, implying Q<=7.

## Equal-split proof and exact join

Let s(U) be the additive five-adic signature, s_k=sum a^(-k) mod 17^k. A true observer collision implies equality of these signatures by the existing bridge. Remove a=1,2 from both sides; denote signed counts (left minus right) x,y. Their cost bounds imply |x|<=145, |y|<=70. Cancellation permits restoration of x,y on only the appropriate side (mass contributions 16 and 33). For a reduced signature s use the linear functions Y(s)=(s_5-s_4)/(c_5-c_4) mod M and X(s)=s_4-c_4 Y(s) mod M, where M=17^4 and c_k=2^(-k) mod17^k, reduced mod M for rows 4,5. Since c_5-c_4 is a unit modulo 17, both maps are well-defined and additive. Projection P_k(s)=s_k-X(s)-c_k Y(s) mod 17^k for k=1,2,3 kills signatures of 1 and 2. For a pair of reduced states s,t, any solution of all five congruences must have P(s)=P(t). Its x,y are uniquely determined in their centered ranges by X(t-s),Y(t-s). With these choices row 4 holds mod M; P equality forces rows 1..3 at their original moduli, since X,Y are additive and return the removed atom coefficients. Explicitly check row 5 mod17^5, not just mod M. Separate restored budgets are checked. Thus packed storage of rows 4,5, mass and the exact common projection key loses no information relevant to the five congruence test.

Every reduced q=4 multiset is uniquely enumerated via nondecreasing positive roster (a>=18, 17 not dividing a) and nondecreasing zero-order multiset a=3..16; necessary remaining mass pruning 289 per positive order, since 17a-1>=289 floor(a/17). The previous full reduced count 138213037 and complete positive roster count 6460 agree. Partition by first projection coordinate b=0..16: every true matching pair lies in exactly one bucket. For a bucket, visit all reduced states, index only those in it by remaining two coordinates, and for each new state inspect all earlier states in the same exact projection key, then insert. This covers every unordered pair of distinct reduced multisets once. Identical reduced states cannot give a cancellation-normalized q=4 pair because they necessarily share a positive atom. They are correctly skipped, not reported as counterexamples. Support is encoded exactly (up to 4 positive atoms in one byte each, 14 low presence bits); no approximate hashing. Signed restoration already ensures disjointness of a=1,2, and disjoint support of the remaining states is explicitly checked on all exact nonself hits. In fact all exact nonself hit counts are zero, even before this last check.

Each bucket's state count is independently asserted against an integer unbounded-knapsack DP tracking order, mass and first projection residue. In each run the enumerated total is independently checked as well. All 17 buckets are disjoint and exhaustive; sums equal full reduced count. Full signature check uses quotient identities above, exact integers, and no floating error.

## Execution

Source f379f45faa242640c7fb606b116de0350f9c466e:research_notes/portable_direct/2026-11-29_driver_t6_p17_equal_split_bucket_join.cpp, Git blob 405a0aa2e5a5db2a821e0cd6c43919798799f976, SHA256 61c1fbf6592f92b0ae64f036dda05df4904c11aea8340bfddc8705b7a0c3f57e; exact local/source blob match after publication. g++ -O3 -std=c++17 -Wall -Wextra, assertions enabled. Execute /usr/bin/time -f 'elapsed=%e maxrss=%M exit=%x' /tmp/qequal_bucket 4 B for B=0..16 (bucket0 serial; 1..16 max four local processes). Every execution exited 0, reported all_reduced=138213037, rosters=6460, dp_bucket equal bucket_reduced, exact_nonself=0, support_overlap=0, disjoint_hits=0. The earlier unpartitioned q4 invocation timed out at 180 s with no completed output and is not credited. Its q6 sanity execution was a development test only, not a new exclusion. Actual bucket ledger, columns bucket, reduced states, projection pairs, signed-bounds survivors, restored-budget survivors, elapsed seconds:

```
0 8129000 23429356 433 6 5.47
1 8128876 23431834 481 6 6.4
2 8131319 23480088 467 4 6.13
3 8133344 23487784 453 11 6.27
4 8132547 23466841 481 3 6.23
5 8126736 23435863 457 2 6.04
6 8126440 23450959 369 8 5.96
7 8125795 23405120 437 9 6.09
8 8134663 23469417 482 3 5.91
9 8134997 23504156 436 7 5.76
10 8133664 23484162 418 8 5.75
11 8128064 23426483 479 5 5.75
12 8125316 23436490 434 4 5.52
13 8126617 23446380 425 8 5.79
14 8133660 23458792 499 7 5.82
15 8133911 23469074 468 1 6.24
16 8128088 23449048 423 4 6.04
TOTAL 138213037 398731847 7642 96 101.17
```

Peak single-process RSS 167576 KiB. Total distinct reduced states 138213037 (each bucket scans the full domain to select its own states; do not claim 17x new scientific states), projection pairs 398731847, signed-bound survivors 7642, both budget survivors 96, exact nonself hits zero. Thus (4,4) impossible under the stated hypotheses, and all five Q=8 splits excluded. This proves Q<=7. No claim that the global T6 threshold 2332 is closed; the Q=7 splits (0,7),(1,6),(2,5),(3,4), lower-prime/H0 completion and nonauthor review remain open. Preserve original RR/DR and contributor history. This is scientific Source publication and author-side computation, not native Result acceptance, Task completion, independent decisive Review, Working Truth or mother closure.
