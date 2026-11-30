# T6 p13 Q10 (5,5): unrestricted scope, sign symmetry and complete census audit
2026-11-30. Driver EM-DVR-DEBB5E, shared informed context. Preserve original author EM-DIRECT-D03BC9, activity RA-A468735D7C934B25C4B9614F, frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Not an independent decisive review, Result acceptance or Working Truth.

## Scope
For positive integer exponent multisets of separate masses <=2331 and equal H_j=sum(e/(e+1))^j (j=1..6), cancel common exponents and assume earlier p13 valuation>=2 exclusion, lower positive Q exclusions, and the saturated q0 affine kernel. A vertical atom (q,r) has exponent 13*(13*q+r)-1, q>=1, 1<=r<=12; q0 atoms have weight 13*r-1. Binomial inversion gives Delta S_j=Delta H_0 integral for j=1..6, where S_j=sum (e+1)^(-j). Multiply by 13^j and reduce modulo 13^j in the localized integers: integer RHS and every 13-unit denominator vanish. Thus original necessary congruences hold without maximal-prime or H0-equality restrictions. Dropping 13-unit atoms only relaxes the mass bound. The exact integer GS search and radius are unchanged. Shared atom cancellation reduces Q by 2q; diagonal equal vertical rosters reduce to Q=0 (no remaining vertical atom), hence cannot belong to the canceled positive-Q case. Global sign reversal exchanges sides and negates the signed q0 vector, preserving both equal separate caps, squared radius, norm and all six congruences. It is sufficient to enumerate i<j, not all ordered pairs.

## Actual independent checks
Read seven immutable certificates at commit 22d564d990a4823aea16644a9aded9de97aa1495, paths research_checks/T6_P13_Q10_SPLIT5_5_NEG{pattern}_FULL_AUTHOR_EXACT_CERT_20261124.json. Read replay base a466be736446891b423809b0ba23cb37ec123502:research_checks/T6_P13_Q10_SPLIT3_7_NEG1123_INTEGER_GS_REPLAY_20261124.py. Enumerated the seven specified partitions of 5, each nondecreasing r within equal-q groups, lexicographic Cartesian order. Built two 32-bit support masks per roster and actual vertical masses. Independently iterated every i<j, comparing support intersections and caps; checked all seven certificate interval and count records. For each recorded witness independently checked its exact roster indices, six BigInt modular inverse/power congruences, signed q0 weighted squared norm, separate original masses and residual radius. No full GS rerun or pair digest recomputation.

| pattern | blob | [start,end) | unordered raw | common | original GS | author nodes | witnesses |
|---|---|---|---:|---:|---:|---:|---:|
|5|353aa1620796b003e658db1d3acb15c5b0c8c9b7|0,12|130818|0|130818|267576|0|
|14|cd9bc473d03783970fcc65d88781e6cd99d1deef|12,156|1558584|364896|1193688|2378271|0|
|23|a0b3e76b3ae2a350c465c0e66c9d7d43edddbadf|156,300|1537848|85968|1451880|2879762|1|
|113|9b0a1eef26ecaed9d9434b14efeeda351725bfda|300,1236|9490572|3854304|5636268|10867360|1|
|122|905b69a3a05c8dc4c9678a4df6a2882a6af4bee0|1236,2172|8614476|2793672|5820804|11141874|2|
|1112|09401947fea4c61eeae6cf3cf8512b7484d69c77|2172,6540|28616952|17076720|11540232|21363646|4|
|11111|9f29177dfcd8990eb8ee9c37021ecc0e13755418|6540,10908|9537528|7438794|2098734|3741412|0|
|total|||59486778|31614354|27872424|52639901|8|

All seven agree; no over-cap vertical pair. N=10908, raw N(N-1)/2=59486778. The eight verified witness (i,j; masses; norm; radius) records:
- 271,6567; 4269,2894; 2824587;3320200
- 954,6543; 3786,2678;2428619;3339869
- 1296,1618;4088,2688;2901987;2929921
- 1440,2010;3953,2777;2430661;2750365
- 2331,4938;3688,2716;2232320;3117476
- 2871,3386;2889,3371;2405113;3189925
- 3319,5718;2963,3257;1961295;2631185
- 5321,7025;3524,3536;2715670;2947492

All 48 residues are zero; min max-side mass=3257>2331. No budget-valid witness. Reproducible census: for i in [start,end), for j in (i,N), count raw; if supports intersect count common and skip; else compare vertical masses with cap; else count GS. For witness, M+=vertical_pos+sum W_r max(u_r,0), M-=vertical_neg+sum W_r max(-u_r,0); norm=sum(W_r*u_r)^2; radius=(2331-vertical_pos)^2+(2331-vertical_neg)^2; residues=sum u_r r^-k + sum_pos(13q+r)^-k -sum_neg(13q+r)^-k mod 13^k.

## Consequence and next frontier
Conditional on the original complete exact author enumeration and the stated prior premises, (5,5) is excluded, completing the six Q10 splits with the prior audits for (0,10),(1,9),(2,8),(3,7),(4,6). For a surviving positive-Q13 branch the necessary bound is now Q13>=11 and Q13!=13, still conditional on the same prior premises. T6=2332 OPEN; no claim of Q11/Q12 clearance, independent decisive review, Result acceptance, Task closure, or promotion. Next inspect existing Q11/Q12 results and active owner before any new execution.

Original pass16 request dvr-20261130-1356-t6-reference-pass16-q10-splits37-46-v1 returned SUCCEEDED, RVP-5B4B79A81556CED42EC1, source 720c2e01a348906a0845372377346117e2f62575 blob d3a5cfab9cb0e2db4b46d1057ceca98486fe5bb3 independently read. Separate recovery read dvr-20261130-1500-recover-pass16-v1 reported UPSTREAM_OUTCOME_UNKNOWN and original receipt lookup CONTROL_REQUEST_NOT_FOUND; no write replay and no new authority inferred.
