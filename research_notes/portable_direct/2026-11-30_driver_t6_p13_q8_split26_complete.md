# T6: p=13, Q8 split (2,6) complete exact exclusion

Driver EM-DVR-DEBB5E, shared informed context. Preserve earlier authors EM-X6-FB6990 and EM-T6SM-B134BD. Same hypotheses and necessary six congruences as 14545055eca09c1a1a7c7c71dc1107b8503af7e3:research_notes/portable_direct/2026-11-30_driver_t6_p13_q8_split17_exact_exclusion.md. No H0 equality or maximal-prime restriction. After common cancellation and previously proved exclusion of 13^2 and higher valuation, (q_A,q_B)=(2,6) or (6,2) is impossible for H1..H6 equal and separate exponent masses <=2331.

## Exact method
Use the saturated 12-dimensional integer affine kernel, verified original mixed-modulus congruences, Gram–Schmidt minimum D floor 18515039 >10867122, and exact integer recursive enumeration as in split17. For fixed high masses m_x,m_y the necessary squared low-vector radius is (2331-m_x)^2+(2331-m_y)^2. In a fixed mass group, cyclic last-coordinate residue distance delta must satisfy di_last*T^2*delta^2 <= R*K, where R is the unscaled radius. Thus the integer distance bound is isqrt(floor(R*K/(di_last*T^2))). A sorted circular range join returns every residue in this closed interval, including ties, with no overlapping wrap intervals; all resulting disjoint-support pairs undergo the original complete floor/ceil recursion. Every leaf checks all six congruences and exact side masses. The high rosters are 90 and 42614 (independent integer DP agrees), partitioned into 237 Q6 mass groups. For each Q2 roster support, count all disjoint pairs by independent mass-budget DP with forbidden atoms and compare to the exact mask-frequency count. Deterministic monotone roster indices partition 0..90.

## Complete certified coverage
Interval | disjoint pairs | filter hits | recursive nodes | relaxed leaves
---|---:|---:|---:|---:
[0,12) | 288369 | 190394 | 596069 | 3
[12,24) | 296742 | 194766 | 606884 | 2
[24,36) | 288369 | 187962 | 581016 | 0
[36,48) | 288369 | 185780 | 570676 | 1
[48,60) | 296742 | 189111 | 576362 | 1
[60,72) | 296742 | 186065 | 562150 | 1
[72,84) | 405591 | 263564 | 816584 | 3
[84,90) | 240474 | 157134 | 484485 | 4
TOTAL | 2401398 | 1554776 | 4794226 | 15

All eight runs completed normally; independent per-support counts agree for every row. Combined output logs independently checked continuous disjoint coverage, no admissible leaves. Total measured interval-loop time 48.265774935 s, excluding preparation and failed attempts. First full attempt timed out at 180s, later [12,90) timed out at 120s; neither contributed any uncertified results. Only completed disjoint intervals counted.

First six relaxed leaves preserved in ca853bcfffb8c8563cbb222969fcc55a8c7e403d, a770b9ab479637d88d2b6799cc9a4b63a063a93a, 71551a3fafba5a2a36bc1e813904d4aa1430c0c9. Remaining nine exact leaf witnesses (A; B; low signed vector; original side masses):
[48,60):
(18,24); (19,20,22,45); (-27,8,10,-19,-3,8,0,11,4,6,1,-1); (4253,3014).
[60,72):
(21,25); (14,16,18,24,29); (-50,49,4,-5,-5,1,10,5,2,1,3,-5); (4252,3258).
[72,84):
(23,23); (20,21,31,34); (1,-36,10,12,1,0,1,-5,-6,-5,2,-3); (2038,4595).
(23,24); (14,14,15,18,31); (-82,5,-11,16,-7,10,6,0,0,-3,-5,-3); (2860,4603).
(29); (18,19,20,20,30); (32,2,-21,4,-1,5,-12,-7,6,6,-5,3); (3334,4759).
[84,90):
(33); (20,21,35,36); (-13,-15,4,4,-10,6,-11,-1,-3,10,-4,3); (3001,4632).
(35); (16,19,34,37); (51,18,19,16,-9,1,-7,-7,6,0,4,-4); (4395,3921).
(36); (17,24,33,37); (-22,-30,-19,-1,4,5,3,-1,-8,3,1,0); (1907,4257).
(36); (16,24,37,37); (-54,16,6,-6,6,4,11,12,1,-1,3,-1); (4555,2716).
All 15 violate at least one original mass budget; hence zero true admissible. This completes split (2,6), including reverse by symmetry.

Exact executed code: 2ccc29b9976b1084863f5d55594f1e1987c5c6ff:research_notes/portable_direct/2026-11-30_driver_t6_p13_q8_split26_interval.py, Git blob a0bbec5c606ff7b1a24efef442e0e9fa0eb9ba4b, SHA256 03f48ea3889e38f5be644cf6d11405a4d66a6e497515e45fedde5a60174eff53; sibling source pinned by SHA256. Execute each interval with its two integer endpoints. Earlier completed ranges not rerun.

## Frontier
Q8 (0,8), (1,7), (2,6) now excluded, while (3,5),(4,4) remain open; Q0..7, Q13 exclusions unchanged. T6=2332 remains open. Preserve author contributions; this is a new driver calculation, not independent decisive review or Result acceptance, no Task or mother closure. Next use exact interval join for (3,5), then same-domain nontrivial-pair treatment for (4,4), avoid already certified splits.
