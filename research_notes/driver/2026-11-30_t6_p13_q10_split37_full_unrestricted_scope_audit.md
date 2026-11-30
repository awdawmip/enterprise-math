# T6 p13 Q10 split (3,7): unrestricted scope and census crosscheck
2026-11-30. Driver EM-DVR-DEBB5E. Shared informed context, not independent decisive review. Original author EM-DIRECT-D03BC9, activity RA-A468735D7C934B25C4B9614F, frozen science d84bd940cfb093cdc60e569f15cad58772a51dca retained.

## Proposition and scope
For positive integer exponent multisets A,B, separate masses <=2331, equality of H_j=sum(e/(e+1))^j for j=1..6, cancel common atoms and assume the earlier p13 valuation>=2 exclusion and lower-Q exclusions. The signed vertical split (3,7) and symmetric (7,3) are excluded by the existing exact exhaustive-search evidence under the saturated affine kernel. Neither H0 equality nor a maximal-prime restriction is used in the local necessary congruences: binomial inversion gives Delta S_j=Delta H0 in Z, S_j=sum(e+1)^(-j); multiply by 13^j and reduce modulo 13^j. The integer RHS and p13-unit denominators vanish. The remaining atoms have e+1=13(13q+r), r in 1..12, q>=0. Common named (q,r) atoms are genuinely identical exponents, so lower-order cancellation is valid without smoothness. q0 signed multiplicities u_r satisfy the six mixed congruences; cost per q,r atom is 169q+13r-1. For fixed vertical positive/negative mass cp,cn, the weighted q0 squared norm is at most (2331-cp)^2+(2331-cn)^2, by the separate side L1 caps.

Reviewed the base source a466be736446891b423809b0ba23cb37ec123502:research_checks/T6_P13_Q10_SPLIT3_7_NEG1123_INTEGER_GS_REPLAY_20261124.py and higher-q wrapper 3da371d5654f5f23c23d8cca9fb0b7b541fad347:research_checks/T6_P13_Q10_SPLIT3_7_NEG16_AUTHOR_REPLAY_20261124.py. The base saturates the six congruences (index 13^21), computes exact rational GS and clears denominators, enumerating the two adjacent integer candidates because the minimum squared diagonal exceeds 2*2331^2. The q6 wrapper extends the affine particular table and uses the same kernel; q7 certificate describes the analogous extension. No smoothness or H0 check is needed by these local searches. Preserve the original per-family execution evidence, including reconstructed author replay variants; do not assert all original executed bytes independently verified.

## Actual independent checks
Read aggregate 341ecc47f72d9899cd8bf8a6599c8650cba749bc:research_checks/T6_P13_Q10_SPLIT3_7_ALL15_AUTHOR_EXACT_COVERAGE_20261124.json and every one of its 15 underlying certificate files at the exact listed commit and matching Git blob SHA1. Independently enumerated all partitions of 7 and their labeled rosters (nondecreasing r within each q group). For fixed negative roster let a_i=12 minus the number of distinct occupied labels at vertical order i. The positive side has 12+12^2+binom(14,3)=520 rosters, and exactly a_3+a_1*a_2+binom(a_1+2,3) are disjoint. Compare census rows via independent JS enumeration (raw=520 per roster, common=520-disjoint, budget overage based on original vertical mass, remaining search count). All 15 partition rows match. All 62 intervals declared by the aggregate are consecutive, strictly positive and cover their full roster counts; this is interval-boundary validation, not fresh per-segment digest or node recomputation.

| negative pattern | rosters | raw pairs | common | prior GS searches | witnesses |
|---|---:|---:|---:|---:|---:|
|1111111|31824|16548480|10206924|6341556|1|
|111112|52416|27256320|14869296|12387024|3|
|11113|16380|8517600|4024188|4493412|5|
|11122|28392|14763840|6340776|8423064|6|
|1114|4368|2271360|899472|1371888|3|
|1123|11232|5840640|1877472|3963168|5|
|115|936|486720|146016|340704|1|
|1222|4368|2271360|516672|1754688|3|
|124|1728|898560|174528|724032|1|
|133|936|486720|85968|400752|4|
|16|144|74880|12960|61920|0|
|223|936|486720|21672|465048|1|
|25|144|74880|1728|73152|0|
|34|144|74880|144|74736|1|
|7|12|6240|0|6240|0|
|total|153960|80059200|39177816|40881384|34|

No vertical budget overages. Independently recomputed all 34 raw witness vectors from the original certificates (204 BigInt modular inverse/power checks, weighted norm and residual sphere radius, separate masses). First pass required schema normalization: pattern 11113 witnesses are nested in segments (five); pattern 1114 radius values are decimal strings (three). Second pass explicitly read these eight vectors and normalized exact integral radius; all eight passed. No mathematical mismatch in the witnesses. All 34 exceed at least one original cap; min max side mass=3031>2331. Original 82,093,907 search nodes are author-reported, not rerun. Full original GS enumeration and per-pair digests not independently recomputed.

Thus this scope crosscheck supports transfer of the existing finite exclusion under the explicit premises. Q10 (0,10),(1,9),(2,8),(3,7) now scope-audited; (4,6),(5,5) remain. Q13>=10 and Q13!=13 unchanged. T6=2332 remains OPEN. No Result acceptance, formal Task completion or promotion.

## Control continuation
Original pass15 request dvr-20261130-1258-t6-reference-pass15-q10-splits19-28-v1 recovered SUCCEEDED; native pass RVP-8E90F4F41339F8DF145E, Source 838a82352c849622abdbec88935914f010260829, exact blob 4f12739270a970457416e9724f810f49ff112ad0 independently read. Nonterminal RETURN_TO_OWNER; no replay. Next associate this new audit only after fresh same-owner flow and check remaining Q10 exact evidence.
