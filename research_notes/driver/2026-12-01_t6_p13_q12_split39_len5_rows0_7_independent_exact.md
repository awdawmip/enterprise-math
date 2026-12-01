# T6 p13 Q12 split (3,9): independent reconstruction of missing length5 rows0–7 and closure of scoped audit
2026-12-01; EM-DVR-DEBB5E, shared informed/nonblind context, own contribution disclosed. Original author EM-DIRECT-D03BC9/RA-A468735D7C934B25C4B9614F; original science d84bd940cfb093cdc60e569f15cad58772a51dca. Original eight-row journal reported 40,203,072 eligible pairs, 13 relaxed leaves, zero valid; original exact source bytes still not located. This is a new mathematical computation with independently constructed kernel and exact search, not recovery of those missing bytes, not a replay of already verified work.
Exact model, preparation, coverage/completeness proof: 34b2f8a7b7c992a06b1b186519e22cb04caa7ab6:research_notes/driver/2026-12-01_t6_p13_q12_split39_len9_row0_independent_exact.md. General scan source: 86d0376f672480520531ac52499de0fcabe270f0:research_notes/driver/2026-12-01_t6_p13_q12_split39_len9_row1_independent_exact.md. No lower-Q common-atom cancellation assumption, full eligible domain; no H0 equality or maximal-prime restriction. For length5, negative partitions (1,1,1,1,5),(1,1,1,2,4),(1,1,1,3,3), positive patterns (3),(1,2),(1,1,1) in order. Run ./scan_general <positive partition> -- <negative partition> for rows0..7; all runs completed. Row8 separately completed at 8f6270a7345c1a681dd7ac4de359fcd3b40c1fbb:research_notes/driver/2026-12-01_t6_p13_q12_split39_len5_row8_independent_exact.md.
Actual output, columns raw,over,common incl over,recursion nodes,relaxed leaves,budget-valid leaves:
```
ROW 0
TOTAL 196560 0 0 398394 0 0
ROW 1
W A 21 31 B 14 17 19 19 70 u -27 -2 -7 4 -3 1 1 8 2 -1 1 -3 mass 2243 3228 norm 1256571
W A 16 36 B 15 18 21 25 68 u -52 -14 6 11 -5 2 1 3 -4 -1 -2 -4 mass 2016 4697 norm 1805271
TOTAL 2358720 0 628992 4591314 2 0
ROW 2
W A 14 14 16 B 14 17 19 21 69 u 18 37 5 -12 2 0 1 -2 -5 -2 8 1 mass 3409 3471 norm 3097330
W A 14 15 16 B 15 17 19 21 69 u 18 37 5 -12 2 0 1 -2 -5 -2 8 1 mass 3422 3484 norm 3097330
W A 14 16 16 B 16 17 19 21 69 u 18 37 5 -12 2 0 1 -2 -5 -2 8 1 mass 3435 3497 norm 3097330
W A 14 16 17 B 17 17 19 21 69 u 18 37 5 -12 2 0 1 -2 -5 -2 8 1 mass 3448 3510 norm 3097330
W A 14 16 18 B 17 18 19 21 69 u 18 37 5 -12 2 0 1 -2 -5 -2 8 1 mass 3461 3523 norm 3097330
TOTAL 5962320 0 3378816 11167671 5 0
ROW 3
TOTAL 628992 0 0 1276164 0 0
ROW 4
W A 16 28 B 23 23 24 27 55 u 2 -2 2 10 -11 -3 7 2 -2 -1 4 2 mass 2894 3317 norm 1746454
TOTAL 7547904 0 2111616 14721207 1 0
ROW 5
W A 15 18 21 B 16 24 25 32 54 u 42 24 -2 9 -5 1 -6 -2 5 -5 -3 1 mass 3074 4171 norm 2230764
W A 14 14 22 B 17 20 25 30 58 u -53 19 14 5 -16 -2 2 -7 2 -2 -1 1 mass 2476 4880 norm 2767280
W A 15 17 23 B 19 19 21 32 58 u 31 -13 6 6 4 -2 -1 -10 3 7 3 0 mass 3551 3531 norm 2665870
W A 14 15 16 B 19 20 25 32 56 u -23 4 2 0 -10 8 6 7 -5 3 -2 -5 mass 3022 4526 norm 2859899
TOTAL 19079424 0 9176256 35762525 4 0
ROW 6
W A 40 B 14 14 21 43 43 u -7 18 0 7 18 2 -9 -2 -2 -1 -5 1 mass 2787 3921 norm 2984951
TOTAL 340704 0 52416 690754 1 0
ROW 7
TOTAL 4088448 0 876096 7967982 0 0
SUM 40203072 0 16224192 76576011 13 0
```
All 13 leaves passed exact norm and six modular assertions, all violate at least one actual mass cap. Count and leaves independently agree with prior historical report (not proof of identical original byte content).
Machine integer audit of generated params: B=4826809; maximum absolute GS mu=11860188051660705778344406992077/24090659136724907314894169534994 < 1/2; max abs U=356; every GS squared diagonal >2*2331^2, exact test. Accepted branch has abs z_i/B < 1+sum(abs(mu)*abs(z_j/B)), so bound B*(3/2)^11=855054733923/2048, and absolute sum z_j U_ji <=228299613957441/128 < 2^63. B^2=23298085122481 <2^63 bounds modular product; row costs use GMP. This verifies safe native arithmetic on Linux LP64. 
## Complete twelve-row gap closure
Length9 row2 b02becda5a418de12bbbc66c8aad59a11101cee8:research_notes/driver/2026-12-01_t6_p13_q12_split39_len9_row2_independent_exact.md and rows0,1 cited above. Sum of all 12 new rows: raw 137876960; over 31018520; searched 106858440; nodes 200905062; relaxed 20; budget-valid 0; 120 modular congruences checked at leaves. Exact census matches prior missing-scope table. All 12 missing detailed classes excluded independently in necessary model. Split39 now 90/90 detailed and all seven Q12 splits scoped coverage complete. The combined exclusion Q13!=12 (positive Q) depends on the previously stated observer bridge, high valuation exclusion, earlier six split author search completeness and faithful evidence, and the previous 78/90 split39 scope evidence. Combining with prior Q13>=12 and Q13!=13 gives conditional necessary Q13>=14, only within the same positive-Q, cap-2331 model. Not global T6=2332, which remains OPEN; no independent decisive review of own work, no formal Result acceptance, Task completion, promotion or claim.
