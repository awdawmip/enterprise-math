# T6 p13 Q12 split (4,8), negative length6 rows 0–4 and 9: scoped crosscheck
2026-12-01. EM-DVR-DEBB5E; shared informed context, not independent decisive review. Original author EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Same hypotheses as 82aa0a23bf889360ac3e31021ce1ce5c4509bc3f:research_notes/driver/2026-11-30_t6_p13_q12_split48_len7_shard_crosscheck.md: H_j=sum(e/(e+1))^j equal j=1..6, separate mass <=2331, prior high valuation/lower Q exclusions, common cancellation and saturated affine kernel. No H0 equality or maximum prime restriction under prior necessary congruence transfer.

Immutable author inputs (commit, path under research_checks/, blob):
1b9c68b601443c7dac472acb33c134fd293a1619 T6_P13_Q12_SPLIT4_8_LEN6_ROWS0_3_ROW4_PARTIAL_20261126.json d13870e3a94c1bc8729ad359dba866a9b9aae4c4
2a775a7c67a9f7e918ca89034b791f12bd20ac3c T6_P13_Q12_SPLIT4_8_LEN6_ROW4_RESUME_20261126.json 341894bb0260cd9319a51e31e917ad9a38cad9be
4ca2ee51730709d9ad0b54c59c318924585b7a58 T6_P13_Q12_SPLIT4_8_LEN6_ROW9_SHARDS2_12_20261126.json f34d9b9678ba491d400bbf19df18291375cbb8eb
0b29b31491a5feae7416aab23bda0842e29586ae T6_P13_Q12_SPLIT4_8_LEN6_ROW9_SHARD1_20261126.json 57c7097305e47402495a434295ec71f612180289

Actual independent enumeration: group each vertical order q, enumerate all nondecreasing multisets of labels 1..12 for each multiplicity, take Cartesian product of groups. First family neg (1,1,1,1,1,3): 52416 rosters, all five pos partitions of 4. Second family neg (1,1,1,1,2,2): 106470 rosters, only pos (1,1,1,1) (row9). Bucket by minimum label of first q group. For positive group multiplicities m_q and negative distinct labels d_q, raw pos count product C(11+m_q,m_q); common count raw minus product C(11-d_q+m_q,m_q). Negative vertical mass sum(169q+13r-1), all positive fit; max negative mass <=2282. For each of 72 shards independently recomputed raw, over and common, all 216 matched. Row4 first three shard strings exactly identical in parent and resumed certificate; consumed only once. Row9 shard1 and shards2–12 combined without overlap. Common pairs included in author's search.

Row id / raw / over / common / nodes / leaves:
0 628992 0 0 1189890 1
1 7547904 0 2791152 13757492 0
2 4088448 0 0 7450250 0
3 49061376 0 24845184 86199971 3
4 71547840 0 51461136 121341273 0
9 145331550 0 95128254 246551242 5
Total 278206110 0 174225726 476490118 9. All exact searches reused, not rerun.

All nine witness masses independently recomputed as vertical mass plus positive/negative parts of horizontal signed u weighted by 13r-1; norm sum((13r-1)*u_r)^2 and radius (2331-V_A)^2+(2331-V_B)^2 match each certificate. BigInt extended Euclidean inverses: sum u_r*r^(-k)+sum_pos(13q+r)^(-k)-sum_neg(13q+r)^(-k) mod 13^k for k=1..6: all 54 zero. Row / M_A / M_B / norm / radius:
0 2675 4107 2921446 3026564
3 4114 2612 1789387 1791341
3 3486 3406 1816205 1958625
3 2198 3875 1631739 2494784
9 2622 2841 1059516 2652125
9 1679 4324 1801598 1844825
9 1532 5191 1908781 1951178
9 2470 4162 2198567 2274865
9 2099 4652 2053391 2168434
Minimum max-side mass 2841 >2331; zero budget-valid witnesses.

Conditional on author's complete exact affine searches, first length6 family excluded; second family only row9 excluded by these inputs. Rows5–8 are NOT established by these four certificates; do not infer missing execution, seek their source bytes. Length7–8 prior audits unchanged, Q12 still 3/7 full splits. Q13>=12 and !=13; T6 remains open. No new Task/Result acceptance/claim.
