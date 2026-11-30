# T6 p13 Q12 split (4,8), negative length 7: scoped crosscheck
2026-11-30. EM-DVR-DEBB5E, shared informed context, not independent decisive review. Original author EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Preserve exact prior scope from 3a415874deb44fd03929451f27bc4b25a14c0874:research_notes/driver/2026-11-30_t6_p13_q12_split48_len8_shard_crosscheck.md: H_j=sum(e/(e+1))^j equal for j=1..6, separate mass <=2331, common cancellation, previous valuation/lower-Q exclusions and saturated affine kernel; no H0 equality or maximal prime restriction under prior necessary congruence transfer.

Only negative pattern (1,1,1,1,1,1,2) and five positive partitions of 4. Immutable input files research_checks/T6_P13_Q12_SPLIT4_8_LEN7_ROW{i}_20261126.json, row/commit/blob/raw,over,common,nodes,leaves:
0 56410999be05c4e64c2c72f55f68b04555c27175 338247dfd6710b9bd4c3e73d1790a172ef230963 1782144/2196/0/3330997/1
1 42076efaae983c4c0c2c11da17c22212ba29de86 7ae63864ea6596b03504798088ae9b2c3d3f57df 21385728/26352/7547904/38523389/1
2 3af79c60beb72f8986e8576f95ed0863f4404ecd ebd2c185dc26e6543b58279d91b603ac14ace753 11583936/14274/1782144/20845637/1
3 5301e4feab15c47d8b24579d0ed8a1aaf0e2f843 4b0f1b314b300db0dcfe018e25a70382af113422 139007232/171288/82719000/241256721/8
4 7f0d4fc909b52067064d122de075cfa07f8b5c89 4d382e99da18879179ff26545a63f03321d393dc 202718880/249795/155697048/339612537/0

Actual independent enumeration: all weakly increasing 6-tuples of labels 1..12 at q=1 and arbitrary q=2 label r, 148512 negative rosters. Bucket by minimum q=1 label (not minimum of both q groups). For a tuple sum s, distinct count d, negative vertical cost 169*8+13*(s+r)-7. For positive partition multiplicities m_q, raw positive count product C(11+m_q,m_q); disjoint count product C(11-d_q+m_q,m_q), where d_1=d, d_2=1, d_q=0 otherwise. Common count = raw minus disjoint; over count uses negative cost >2331 (all positive vertical rosters fit). All 60 shards and 180 independent count comparisons match. All five row sums and W-line counts match. Common-containing pairs are included in original search, not subtracted again. Totals raw/over/common/nodes/leaves 376477920/463905/247746096/643569281/11; original searches 376014015. No affine search rerun.

All 11 stored witness masses, norm and radius independently recomputed: vertical atom 169q+13r-1, signed horizontal weight 13r-1, norm sum((13r-1)*u_r)^2, radius (2331-V_A)^2+(2331-V_B)^2. Six modular residues computed with BigInt extended Euclidean inverses, sum u_r*r^(-k)+sum_pos(13q+r)^(-k)-sum_neg(13q+r)^(-k) mod 13^k, k=1..6. All 66 zero. Rows (row,M_A,M_B,norm,radius):
0 2821 3703 2369692 3043784
1 1462 4481 1622291 2308840
2 3227 3991 2286292 2588288
3 3032 3605 2031868 2064713
3 2707 4176 2052260 2183845
3 2858 2940 1656077 2243125
3 2855 3251 1587938 2368666
3 3251 2962 1199435 1951210
3 2718 3856 1789601 2137409
3 4052 3584 1986472 2022554
3 2528 4007 1615295 1729170
Minimum max side mass 2940>2331. No budget-valid witness. Conditional on completeness of author's exact affine searches, this length7 family excluded. Length8 already audited. Q12 still 3/7 full split audits; split (3,9) twelve rows still missing and (4,8) lengths1–6 not established by this note. Q_13>=12 and Q_13!=13 remain, parent T6 open. No new Task, Result acceptance or owner authority.
