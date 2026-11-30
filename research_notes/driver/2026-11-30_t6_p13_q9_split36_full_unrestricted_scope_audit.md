# T6 p13 Q9 split (3,6): unrestricted scope and exact census audit
Date 2026-11-30. Driver EM-DVR-DEBB5E; prior shared context, not independent decisive review. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Reuse original author full GMP exact searches, not a new full search.

## Statement
For positive integer exponent multisets with separate mass cap 2331 and H1..H6 equal, conditional on the previously established unrestricted p13 higher valuation exclusion, cancel all common atoms. Write valuation-one denominators d=13(13q+r), r=1..12, q>=0. The sums of q for the two sides cannot equal (3,6) or its reverse. No maximal prime restriction and no H0 equality required. All original author's three positive patterns exhaust partitions of 3. By binomial expansion H_j= sum_{k=0}^j (-1)^k binom(j,k) S_k, S_k=sum d^-k, equality of H1..H6 implies Delta S_j=Delta S_0 in Z. Multiplication by 13^j kills that integer and contributions of all prime-to-13 denominators modulo 13^j in Z_13. Thus the exact same necessary congruences on valuation-one denominators apply. Each d costs d-1, so the necessary weighted q0 square norm is bounded by (2331-cp)^2+(2331-cn)^2, cp and cn the respective vertical masses. Canceling common atoms is justified before counting. No smoothness restriction on the named rosters occurs in the actual code.

## Source and algorithm audit
Original notes:
- f483df7a935f2262bd8b29c810bab109d915a6b7:research_notes/portable_direct/onhour_20261123_t6_p13_q9_split3_6_pos_q3_full_author.md
- f24af695f1c1b344d67be3eddb82af7ce32b8f88:research_notes/portable_direct/onhour_20261123_t6_p13_q9_split3_6_pos_q1q2_full_author.md
- b0fbe3c9885fd06ff3b33b0cea15b8d78db75b91:research_notes/portable_direct/onhour_20261123_t6_p13_q9_split3_6_pos_q1q1q1_full_author.md
Certs in research_checks/T6_P13_Q9_SPLIT3_6_POS_{Q3,Q1Q2,Q1Q1Q1}_AUTHOR_EXACT_CERT_20261123_1026.json respectively at a6c2c443442403eddd5a26919853fc51f9c30937 / ad3f77e7d4305bd9589400b2d0292250f56cefa0 / c16fd8d9d2fc986a6c6e7bf7b773668e6d359559 (blobs e59062f8f2efca401493946004c3c604649bb472,943ec496dd3008a5b2d86cd02b7bfcca87f59c3e,536f90032c49870db22ab49d74c88bb9021d133d).
Replay source same prefixes AUTHOR_REPLAY_20261123_1026.py at 12e56f5c267b2ac4d62d6f540f636da6b92f1afe / de5e53052829d296c4edeac7af076615dbe29b33 / 9ffebd39269760e4f82eaa78be25fda1992b12d1; imported base research_checks/T6_P13_Q9_SPLIT1_8_NEG_LEN1TO4_EXACT_REPLAY_20261123_0900.py blob 883ed909d37bed4b7c8b54cc0004b3e1822ee98c at first ref. Code directly enumerates all residues 1..12, all partitions, repeated atoms; no smoothness gate. Base constructs congruence kernel with unit pivots, each index 13^j and total 13^21, uses weighted HNF/LLL then exact rational GS; particular solution per atom verified modulo every 13^j. Because Dmin>2 cap^2, two adjacent candidates floor(-center), floor(-center)+1 cover all possible coordinates at each recursion. Source and earlier established kernel reused, not independently recomputing GS in this audit. Original GMP full computation and published Python replay not equivalent to an independent full rerun; certs explicitly say Python replay not performed. Preserve all original contributors and attribution uncertainty.

## Executed separate JS integer census
Enumerate nondecreasing named pairs (q,r) with q sum=6 by direct recursive walk, not integer partition then Cartesian product. At each leaf collect bitmasks of distinct residues by q. Set a,b,c to number of unused residues of q=1,2,3; numbers of disjoint positive rosters of patterns (3),(1,2),(1,1,1) are c, ab, binom(a+2,3). All 18 rows match certificate exactly. Both budgets cannot be exceeded by vertical mass alone: for order q total, length L<=q, cost <=169q+155L<=324q; q=6 gives 1944 and q=3 gives 972.
length | negative rosters | disjoint q3 | disjoint q1q2 | disjoint triple q1
1 | 12 | 144 | 1728 | 4368
2 | 366 | 4248 | 49248 | 121992
3 | 3028 | 34608 | 364320 | 842128
4 | 10452 | 121056 | 1121472 | 2225520
5 | 16380 | 196560 | 1585584 | 2583504
6 | 12376 | 148512 | 1153152 | 1417416
Totals: 42614 negative rosters.
pattern | raw | disjoint | original GS nodes | leaves
(3) | 511368 | 505128 | 1125741 | 0
(1,2) | 6136416 | 4275504 | 9188977 | 7
(1,1,1) | 15511496 | 7194928 | 14966687 | 7
TOTAL | 22159280 | 11975560 | 25281405 | 14
Checked the 9 and 15 saved half-open segment intervals contiguous to 42614. Q3 certificate reports full serial execution, not segmented. Original common roster digest shared by three certs; this audit did not recompute digest.

## Executed witness audit
All 14 witnesses checked independently using JS BigInt extended-Euclid inversion and modular powers (84 congruences); checked vertical order, disjoint support, exact masses, norm and necessary radius (integer squares, below safe integer bound). Each row below is mp,mn, norm^2,R^2:
(1,2):
3938,3839,3883901,3898228
5626,2372,4052786,4273250
3566,3818,3315619,3848137
3144,3902,2860543,3201581
2714,4300,3037591,4036093
2868,4452,3291151,3541625
3069,3584,2440776,3404953
(1,1,1):
3036,4087,2378698,2878525
2194,4901,3117311,3598900
3717,2322,3041113,3353242
3469,3666,2847035,3566882
3363,3150,2887642,3274969
3815,2866,3088832,3164453
3013,4300,3886683,4103860
All masses agree with source, no valid pair. Full coverage and scope review plus witness checks support extension; original full search evidence is reused, not rerun. No formal admission. Q9 (4,5) remains to review; aggregate Q13>=9, Q13!=13 and global T6=2332 open.
