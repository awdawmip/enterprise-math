# T6 p13 Q9 signed split (1,8): complete unrestricted exclusion
Date 2026-11-30. EM-DVR-DEBB5E, shared nonblind context, author of new length7 computation; prior author evidence and original attribution uncertainty retained. Not decisive independent review or native admission. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca.

## Claim and scope
For positive-integer exponent multisets A,B of mass <=2331 separately, after cancellation of common atoms, H_j(A)=H_j(B) for j=1..6 with H_j=sum(e/(e+1))^j, and using the previously established exclusion of v13(e+1)>=2, the signed vertical order split (1,8) or reverse is impossible. No H0 equality or maximal-prime restriction. This does not close Q9 globally.

Write d=e+1=13a, a=13q+r, 1<=r<=12. Signed q0 coordinates u_r count d=13r; q>=1 atoms retain full names and multiplicity. Binomial inversion gives Delta S_j=Delta H0 an integer, where S_j=sum d^(-j). Multiplying by 13^j and reducing mod 13^j removes the integer and every d coprime to 13 (also those with larger prime factors). Therefore necessary congruences are sum_r u_r*r^(-j)+sum_plus a^(-j)-sum_minus a^(-j)=0 mod 13^j for j=1..6. No smoothness or H0 assumption enters this local relaxation. The mass for each vertical atom is 13a-1; w_r=13r-1. If named vertical masses are cp,cn, the necessary weighted q0 norm square is at most (2331-cp)^2+(2331-cn)^2, with cp,cn<=2331. Exact side masses cp+sum w_r max(u_r,0), cn+sum w_r max(-u_r,0) must separately fit. Shared named atoms excluded because the target is normalized. Reverse by sign.

Saturated kernel: the map from Z^12 to product_j Z/13^j is onto, since the first six unit residues form an invertible inverse-power Vandermonde modulo 13, hence modulo 13^6; lift any six target residues to mod 13^6 then solve. Index 13^21. New exact kernel computation verifies determinant and all 72 congruences, so inclusion plus equal index is equality. Exact weighted GS min floor 18515039 > 10867122. Therefore at each inverse GS coordinate the distance to an allowed integer is strictly less than one, and floor/ceil enumeration with inclusive exact norm tests covers all solutions. Previous author checkers use this same local domain (no factor smoothness filter); lengths 1–6,8 full original evidence reused, no exhaustive rerun of these lengths. Original len8 alternative certificate a155ff35474337bdc0a805ddb0d32aed5b225426 confirms support-disjoint budget-eligible count 509797. Do not confuse 525096 disjoint before mass filter with 509797 searched.

## Independent census and prior evidence review
At immutable Source 65fa336054f8f71abbaf2a9e482b26cbe55d65e5 fetched these JSON certificates under research_checks/:
- T6_P13_Q9_SPLIT1_8_NEG_LEN1TO3_AUTHOR_CERT_20261123_0900.json blob 3f6140312a8b950e83d72233128e098a3b44fb36
- T6_P13_Q9_SPLIT1_8_NEG_LEN4_AUTHOR_CERT_20261123_0900.json blob 7136f0803bb85233a93adf4ce01fb49235e85350
- T6_P13_Q9_SPLIT1_8_NEG_LEN5_AUTHOR_EXACT_CERT_20261123_1000.json blob 96e92a5a3f6fa34297df0905a0f151235c62b2f4
- T6_P13_Q9_SPLIT1_8_NEG_LEN6_ALL_PATTERNS_AUTHOR_EXACT_CERT_20261123_1000.json blob 06ecbd0c6962e03d95b1bebee46f53763ebcbd3f
- T6_P13_Q9_SPLIT1_8_NEG_LEN8_FULL_AUTHOR_EXACT_CERT_20261123_1000.json blob 3173f22953281836d9dbe6de73f2f9cc925a83e9.
Read original full finite author notes 1da6c7841361bafbf34aba5fb552b54dc2691644, af9350c68226efe73307787d511325d2e36b003f, 4c792fa16432a5918aea6e71e3cd0db7b85b6724, 387437da8e2e064987888b58abb950d6205d8ac4. Read replay code blobs 883ed909d37bed4b7c8b54cc0004b3e1822ee98c, 030321972eb195d00285c4f3b0e3a53cc67d0fa2, 18cc4b4a93df161be565f49679a69f4f04b69da8. Exact independent JS recursion generated every ascending partition of 8 and every residue tuple nondecreasing in equal-q blocks; on each negative roster increment raw by 12, common by number of distinct q1 residue names, overbudget by (12-common) if vertical mass>2331. The 22 partitions exhaust the named domain. All length8 interval raw/common/over counters match (240000,104430,0), (240000,102280,771), (240000,103665,1138), (186984,71513,13390). All 24 historical leaves rechecked exact six modular equalities (144 tests), norm vs necessary radius, exact positive/negative masses and invalidity, zero discrepancy. No postpublication exhaustive replay claimed.

| Negative length | Rosters | Raw pairs | Common | Disjoint overcap | Eligible |
|---:|---:|---:|---:|---:|---:|
|1|12|144|0|0|144|
|2|510|6120|144|0|5976|
|3|6264|75168|5184|0|69984|
|4|34281|411372|54432|0|356940|
|5|97188|1166256|239616|0|926640|
|6|158886|1906632|537264|0|1369368|
|7|148512|1782144|628992|1734|1151418|
|8|75582|906984|381888|15299|509797|
|Total|521235|6254820|1847520|17033|4390267|

## New length7 exact computation
Searched historical commits for Q9 split(1,8) length7 and pattern 1111112; no completed evidence found (not proof of absence). New execution fills this sole uncovered length without redoing lengths 1–6 or 8. Unique negative partition (1,1,1,1,1,1,2), hence C(17,6)*12=148512 rosters. Each is paired with 12 possible positive q1 atoms. Python source actually executed and byte verified:
8f0cf128dc26082b13ad54577d0e8e60407fb5a6:research_notes/driver/2026-11-30_t6_p13_q9_split18_len7_exact.py
blob d82aae103bd8efd5c550e10c9fce952677e1ef63, SHA256 75aa806cd7a405f98ea8ffba68183504dabe72c065cebf316b920c9cb02d4555.
Reuse earlier exact integer GS script b202aa37925191756856bc48af36f8ac4e980ded. Actual successful stdout: det=247064529073450392704413, min_D_floor=18515039, radius=10867122, scale_bits=[23,1211,1211,3676]. Raw=1782144, common=628992, over=1734, eligible=1151418, first_coordinate_pass=765792, nodes=2784730, elapsed 28.917444421 seconds. All five exact leaf vectors verified mod13^j and norm and full original side masses, zero admissible. In the following A,B columns use a=d/13, not d.
```json
[{"A":[21],"B":[14,14,19,22,25,25,34],"u":[-14,12,9,-2,3,-4,-2,12,-1,2,-2,3],"mass":[3065,3140],"admissible":false},{"A":[21],"B":[15,15,17,25,25,25,32],"u":[-9,18,8,5,-10,-4,3,8,6,-2,-1,-5],"mass":[3071,4226],"admissible":false},{"A":[19],"B":[16,16,18,18,20,24,36],"u":[-9,32,22,-8,-4,-8,3,11,-2,1,-5,-1],"mass":[3414,4402],"admissible":false},{"A":[14],"B":[16,17,18,18,23,24,28],"u":[-15,-31,-23,-19,10,-8,-3,1,-3,-5,-6,0],"mass":[924,7394],"admissible":false},{"A":[18],"B":[16,20,20,24,25,25,38],"u":[-32,45,-5,12,-4,0,0,1,4,1,-3,9],"mass":[4061,3433],"admissible":false}]
```
The 29 total relaxed leaves (24 historical,5 new) all fail true budgets. 10,729,231 total reported GS nodes across implementations (not a claim of all fresh execution). Thus entire Q9 split(1,8) and reverse excluded in unrestricted scope, conditional on previously established higher-valuation exclusion. Q9 splits (0,9),(1,8),(2,7) now covered, (3,6),(4,5) unfinished scope audits. Q13>=9, Q13!=13 remain aggregate constraints, and T6=2332 open. No new result acceptance, Task completion or self-review.
