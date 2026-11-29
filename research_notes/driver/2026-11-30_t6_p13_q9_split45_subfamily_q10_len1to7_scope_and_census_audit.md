# T6 p13: historical Q9 subfamily and Q10 (0,10) lengths 1–7 scope and census review

2026-11-30. Driver EM-DVR-DEBB5E, shared informed context. Mother RS-T6-SHAPE-MOMENT-GLOBAL-LOWER-BOUND remains OPEN. Prior author computations and attribution preserved; not an independent decisive review of the Driver's own scope synthesis.

## Scope transfer
Let positive integer exponent multisets A,B have separate masses <=2331, common atoms cancelled, H_k=sum (e/(e+1))^k equal for k=1..6. Binomial inversion gives Delta S_j=Delta H0 in Z for S_j=sum (e+1)^(-j), j=1..6. With earlier p13 valuation>=2 exclusion, multiply by 13^j and reduce mod 13^j in Z_(13). Non-p13 denominators and integer RHS vanish. Thus the exact mixed congruences used by historical maximal-p13 H0..H6 checks remain necessary without maximal-prime/H0 restrictions. Write p13 denominators 13(13q+r), 1<=r<=12, cost 169q+13r-1. For fixed positive/negative vertical rosters with costs c+,c- <=2331, weighted q0 vector w_r u_r, w_r=13r-1, necessarily has squared norm <=(2331-c+)^2+(2331-c-)^2. This follows by bounding positive and negative weighted l1 sums separately and l2 by l1. Reuse previously audited saturated 12D kernel index 13^21 and exact GS min >2*2331^2; nearest floor/ceil at each reverse GS coordinate exhausts this necessary ball (coefficient deviation <1). Source replay at b73064fb2bfa588374d519d6759b8510c01dde03:research_checks/T6_P13_Q9_SPLIT1_8_NEG_LEN1TO4_EXACT_REPLAY_20261123_0900.py (blob 883ed909d37bed4b7c8b54cc0004b3e1822ee98c) reviewed: builds exact modular kernel, particular offsets, checks both budgets; Q10 length1..5 wrapper extends cache to q10 and invokes signed pair search (blob 46af4197f88b3661f02f971fffa0c40bbd4db280). No new exhaustive GS rerun claimed.

## Q9 (4,5) positive q-pattern (1,1,1,1) only
Historical full certificate a30fecd1a206a3d6b5fd6f1c4b1e86e547a20dc7:research_checks/T6_P13_Q9_SPLIT45_POS1111_FULL_AUTHOR_COMPACT_CERT_20261123.json (blob 00d9cd1509b6c6e80b58ad14bf80d83ea75d9ee0). Proof fae5aa69f087624bf457e75e1876a8f28f5e360e, path research_notes/portable_direct/onhour_20261123_t6_p13_q9_split45_pos1111_full_exact_author_closure.md. Prior duplicate rerun does not imply independent referee or new discovery. Current actual JS audit enumerated 1365 nondecreasing positive residue multisets; if k distinct residues, disjoint negative count is [x^5](1-x)^(-(12-k))*product_{q=2..5}(1-x^q)^(-12). Compute by ascending unbounded integer DP over each allowed type. All 12 segment counts matched:
intervals [0,48),[48,56),[56,202),[202,325),[325,440),[440,575),[575,725),[725,875),[875,1025),[1025,1175),[1175,1325),[1325,1365).
Disjoint counts respectively 256479,39769,611250,503058,578909,543072,706156,646095,675080,731067,735118,235787. Total 6261840 of 14889420 raw pairs. All six recorded relaxed witnesses rechecked exact mass, norm bound and six mixed congruences using BigInt modular inverses; none satisfies both budgets. Scope extends to unrestricted p13 and H1..H6 for THIS subfamily only; other positive q partitions require their own exact evidence reads before full split or Q9 claim.

## Q10 (0,10) lengths 1–7: count correction, scope and evidence
Read historical proof b73064fb2bfa588374d519d6759b8510c01dde03:research_notes/portable_direct/onhour_20261123_t6_p13_q10_split0_10_all_length7_author_exact_closure.md and lengths1..5 proof (same ref, path research_notes/portable_direct/onhour_20261123_t6_p13_q10_split0_10_lengths1to5_author_exact_and_len6_interrupted.md), length6 full recovery certificate d36edcc0d9d3614dfa8c4f1ea344a722a50852af:research_checks/T6_P13_Q10_SPLIT0_10_NEG_LEN6_FULL_AUTHOR_EXACT_CERT_20261123.json. Previous continuation c8f3fa6b6c7ecfc516c89aa32f7d14f2270e8fbb mistakenly reports lengths1..6 as 1617658 rosters /1510984 searched, each +400000. Correct both using independent coefficient DP and saved per-length certificate totals. Do not modify historical author records; this is an additive correction. Later author length7 note already gives the correct aggregate.

Actual executed JS integer DP: initialize D[0][0][0]=1 and zeros otherwise, for q=1..10,r=1..12, loop Q=q..10,l=1..Q,S=r..12*l ascending, add D[Q-q][l-1][S-r]. Sum D[10][l][S] over S and separately S<=floor((641+l)/13). Every row exactly matched prior census (13563eba5e16ce6959a1b0c041238ea1373bf672:research_checks/T6_P13_Q10_SPLIT0_10_INTEGER_ROSTER_MASS_CENSUS_20261123.json).
length,total,eligible:
1,12,12
2,654,654
3,10656,10656
4,79704,79704
5,324012,318951
6,802620,701007
7,1274364,829058
8,1347216,558033
9,906984,241855
10,352716,55442
Correct lengths1..6 total 1217658, eligible 1110984, mass excluded 106674; lengths1..7 total 2492022, eligible 1940042, mass excluded 551980. All lengths total 5098938, eligible 2795372, mass excluded 2303566. Remaining lengths8..10 in this historical snapshot total 2606916, eligible 855330 (not asserted currently uncomputed until later evidence is checked).

Read all 30 stored relaxed leaves for lengths5,6,7 from five certificates; lengths1..4 have none per author evidence. All rechecked exact norm, original two-sided masses, 6 modular residues (180 equalities), and stored radius where present, zero discrepancy, zero both-cap-valid. Algorithm executed in current JS context: w=(13r-1)u_r; masses c+ + sum max(w,0), c- + sum max(-w,0); norm=sum w^2; rad=(2331-c+)^2+(2331-c-)^2; for j=1..6 use extended Euclid to invert each unit mod 13^j, power j, signed sum modulo 13^j. Q9 included six additional witnesses (36 congruences). Audit certificates (all ref b73064fb2bfa588374d519d6759b8510c01dde03 except the pinned length6 above):
- research_checks/T6_P13_Q10_SPLIT0_10_NEG_LEN5_AUTHOR_EXACT_CERT_20261123.json blob acdd0d106eb29d180207fc0e049e7f69b7fa10f5
- length6 blob bccaf3e0a5303988b14418aabae78e017c956a12
- research_checks/T6_P13_Q10_SPLIT0_10_NEG_LEN7_PATTERN1111114_AUTHOR_CERT_20261123.json blob a417121e3841259cc7cb469bc5520c4f9da5f0c9
- research_checks/T6_P13_Q10_SPLIT0_10_NEG_LEN7_PATTERN1111123_AUTHOR_EXACT_CERT_20261123.json blob 679415b8232f5179a9e2db9193b7a18ca7f6d29b
- research_checks/T6_P13_Q10_SPLIT0_10_NEG_LEN7_PATTERN1111222_AUTHOR_EXACT_CERT_20261123.json blob 8bfef9406e26c56893d60698d184c87f3e70cf9f

Q10 lengths1..7 author finite exclusion transfers under scope lemma and inherited high valuation/kernel proofs. Current review validates census, necessary conditions, recorded witnesses and inspected core algorithm, not a rerun of 1940042 affine searches. Full Q10 and full Q9 remain open at this review scope. Preserve original contributors, their incomplete native attribution and original evidence strength. No accepted Result or Task completion. Prior Q9 (0,9) scope audit 4ca118f178aabc3f51da32f75a5b65faab9371dc also remains unassociated until current native flow. Next read other historical Q9 subfamilies and later Q10 certificates rather than re-execute covered domains.
