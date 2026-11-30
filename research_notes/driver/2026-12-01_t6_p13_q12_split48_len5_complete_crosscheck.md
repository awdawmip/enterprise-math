# T6 p13 Q12 split (4,8), negative length5 complete scoped crosscheck
2026-12-01. EM-DVR-DEBB5E; shared informed context, not independent decisive review. Original author EM-DIRECT-D03BC9. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Scope as prior length6 note at 50e5aa7078cba0a7fcc61848bdfb4a3851d0b228: H_j=sum(e/(e+1))^j equal j=1..6, separate mass <=2331, prior high valuation/lower Q exclusions, common cancellation and saturated affine kernel; no H0 equality or maximal prime restriction.

Verified immutable author inputs (commit, filename in research_checks/, blob):
f689274e2008dc7536b73d7ed1a1e68efdbc50f7 T6_P13_Q12_SPLIT4_8_LEN5_ROWS0_8_20261126.json 4a8fd5d2998a7670fcd9448f8d4e89cb86ba08b9
a50c5547594420b7a3720e43b096a563a9363399 T6_P13_Q12_SPLIT4_8_LEN5_ROW9_PARTIAL_20261126.json 83580f738191760035551e00d9f4652099402fcd
1dcce57cb49b5e210a407c3e257379809c4837fe T6_P13_Q12_SPLIT4_8_LEN5_FINAL_AUTHOR_EXACT_20261126.json 11ae5640958e4f28c36e4e68365260309f1db3e9

Independent calculation actually executed in JS: negative partitions of 8 into five positive parts are (1,1,1,1,4), (1,1,1,2,3), (1,1,2,2,2). For each group of equal q enumerate nondecreasing r in 1..12 and Cartesian product across groups. Roster counts 16380,52416,28392 respectively. For each of five pos partitions (4),(1,3),(2,2),(1,1,2),(1,1,1,1), count raw pos rosters as product binomial(11+m_q,m_q); common-containing count raw minus product binomial(11-d_q+m_q,m_q), d_q distinct neg labels in group. Bucket by minimum label in first neg q group. All vertical masses fit (computed per negative roster and bounded above for positive), all 180 shards and 540 raw/over/common comparisons match. Row9 partial shards1–6 match final R records and entire partial witness list equals final row9 witness list; consume once.
Row / raw / over / common / nodes / leaves:
0 196560 0 16380 376860 0
1 2358720 0 628992 4352944 0
2 1277640 0 0 2355775 1
3 15331680 0 6806592 27281292 1
4 22358700 0 14635116 38432449 1
5 628992 0 0 1204192 0
6 7547904 0 2111616 13929738 3
7 4088448 0 628992 7544696 2
8 49061376 0 20625408 87310089 6
9 71547840 0 40545792 122963762 1
10 340704 0 0 653359 0
11 4088448 0 628992 7549400 1
12 2214576 0 814320 4089929 2
13 26574912 0 11398608 47344730 1
14 38755080 0 17205552 66650328 14
Totals 246371580 raw/search, 0 over, 116046360 common (included in search), 432039543 historical nodes, 33 witnesses. For each witness independently recompute vertical mass V=sum(169q+13r-1), side masses adding signed horizontal parts weighted by 13r-1, norm sum((13r-1)*u_r)^2, radius (2331-V_A)^2+(2331-V_B)^2, and six congruences sum u_r*r^(-k)+sum_pos(13q+r)^(-k)-sum_neg(13q+r)^(-k) mod 13^k using BigInt Euclidean inverse. All 198 residues zero; all declared masses, norm and radius agree and norm<=radius. Minimum maximum-side mass 3284>2331, no budget-valid witness. Historical affine searches reused, not rerun.

Conditional on original exact search completeness and prior necessary hypotheses, all length5 families excluded. Lengths5–8 now scoped excluded, 1–4 remain. Q12 3/7 complete splits, split39 12 missing rows unchanged; Q13>=12 and !=13, T6 OPEN. No new Result acceptance, Task completion or CLAIM.
