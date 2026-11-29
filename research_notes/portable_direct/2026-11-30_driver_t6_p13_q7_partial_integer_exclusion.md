# T6 unrestricted p13 Q7 partial exact exclusion
2026-11-30; same EM-DVR-DEBB5E; shared informed author context, not independent decisive review. Continue full Q6 proof at 3ceaea61449e9ed5ebfc2d40fce67aea561d5c41:research_notes/portable_direct/2026-11-30_driver_t6_p13_q6_exact_integer_exclusion.md, same hypotheses and exact integer-scaled affine method. Executed identical source b202aa37925191756856bc48af36f8ac4e980ded:research_notes/portable_direct/2026-11-30_driver_t6_p13_exact_integer_affine.py (blob c895bf0968593cef6303fc0d349e1354e208c610) with argument 7.
Run reached tool timeout; only completed flushed split outputs below count. No claim for interrupted (3,4); resume exactly that split, do not redo three complete splits.
Exact determinant 13^21; min D floor 18515039; max radius 10867122; scales bit lengths 23/1211/1211/3676. Full side rosters q0..7 = 1,12,90,520,2535,10908,42614,153960 verified by independent integer DP.
(0,7): 153960 pairs, 447638 nodes, 2 relaxed leaves, 0 admissible, 3.9074s.
(1,6): 380472 pairs, 1005734 nodes, 6 relaxed leaves, 0 admissible, 8.6970s.
(2,5): 644760 pairs, 1610793 nodes, 4 relaxed leaves, 0 admissible, 14.2888s.
Raw leaves (A,B,u,masses):
[],[14,15,15,16,19,28],[36,16,1,-22,-11,15,-8,7,-7,5,-5,-1],[3391,5608]
[],[17,17,17,27,28],[14,19,22,-13,-23,17,-4,2,-4,1,3,-3],[3549,4797]
[15],[16,17,29,35],[72,-6,8,3,-1,-1,7,-6,-13,3,-6,-3],[2532,4991]
[16],[15,15,27,29],[26,23,24,21,4,-7,3,3,3,-5,6,1],[5267,2298]
[17],[14,24,59],[6,27,30,-2,11,-3,-7,-12,-8,-2,-3,0],[2811,5069]
[18],[15,19,23,24,30],[-61,17,9,-16,-16,-4,7,3,3,-9,-2,1],[2442,5763]
[20],[14,18,18,24,36],[97,-12,-4,14,6,-1,10,7,2,-2,4,-2],[4942,2522]
[20],[16,16,17,44],[-12,-8,12,-14,6,-9,-1,9,11,0,-1,2],[3612,3188]
[14,14],[18,19,19,20,22],[48,2,-17,-6,1,16,-11,-9,2,-1,4,-2],[3084,4577]
[17,19],[14,15,21,28],[128,1,-18,1,-16,4,6,5,0,2,1,3],[4306,2718]
[19,22],[17,33,36],[-38,10,-6,-3,19,0,3,1,1,1,3,-9],[3041,3347]
[21,21],[14,16,16,33],[12,-12,-7,4,1,8,4,2,1,0,5,-11],[2964,3294]
Every leaf checked all original congruences, exact norm, and actual weighted side masses. Thus if a surviving 13-divisor has Q=7, only (3,4) or its symmetric counterpart remains. Q>=7, Q!=13 remains the full bound; no global closure.