# T6 p13 Q8 (2,6): certified intervals [24,36), [36,48)

Continuation of a770b9ab479637d88d2b6799cc9a4b63a063a93a:research_notes/portable_direct/2026-11-30_driver_t6_p13_q8_split26_interval_12_24.md, same hypotheses, same pinned interval source blob a0bbec5c606ff7b1a24efef442e0e9fa0eb9ba4b and split17 sibling. Each interval ran separately, normal exit, 90 and 42614 roster counts, 237 mass groups, independent per-support DP agrees with mask counts.

[24,36): 288369 complete disjoint pairs, 187962 cyclic interval hits, 581016 exact recursive nodes, no relaxed leaves, loop 5.866022225 seconds.
[36,48): 288369 complete disjoint pairs, 185780 cyclic interval hits, 570676 exact recursive nodes, one relaxed leaf: A=(17,21), B=(18,18,20,49), low vector (30,-17,-3,-7,-7,-1,-2,3,9,-9,-7,-1), original masses (2205,5272); original six congruences checked, inadmissible. Loop 5.755923453 seconds.

Cumulative certified [0,48): 1161849 pairs, 758902 hits, 2354645 nodes, six relaxed leaves, zero admissible. Next [48,60), then disjoint intervals through 90. No full split claim, no Result/Task acceptance.