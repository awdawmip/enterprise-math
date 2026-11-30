# T6 p13 Q9 split (4,5): full scope-transfer and census audit
2026-11-30. Driver EM-DVR-DEBB5E, shared informed context; original author calculations reused, no independent decisive review or full GS rerun. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Parent T6=2332 remains OPEN.

## Statement
For positive integer exponent multisets A,B with separate mass <=2331 and H_k=sum (e/(e+1))^k equal for k=1..6, cancel common atoms. Conditional on previously established p13 valuation>=2 exclusion, write p13 valuation-one denominators d=13(13q+r), r=1..12, q>=0. Then (q_A,q_B) cannot be (4,5) or (5,4). No maximal-prime or H0 restriction is needed. Indeed S_j=sum d^-j, binomial inversion gives Delta S_j=Delta S_0 in Z; multiplication by 13^j and reduction modulo 13^j removes the integer RHS and non-p13 denominator contributions. The six local congruences remain necessary. Each vertical atom costs 169q+13r-1, each q0 atom costs 13r-1. Both vertical masses <=324 times their respective order, hence <=1620. For any disjoint vertical rosters P,N, the signed q0 vector u must satisfy weighted squared norm <=(2331-cP)^2+(2331-cN)^2. The previously audited saturated kernel index 13^21 and GS Dmin>2*2331^2 ensure the two adjacent candidates per reverse coordinate cover the entire necessary sphere. Author replay sources inspected: all r=1..12, repetitions allowed, no smoothness filter, exact rational comparisons, mixed congruences and true original mass checks. Earlier (1,1,1,1) audit reused as already completed, not rerun.

## Exact source pins
All six newly inspected certificates at fae5aa69f087624bf457e75e1876a8f28f5e360e:research_checks/:
- T6_P13_Q9_SPLIT4_5_POS_Q4_AUTHOR_EXACT_CERT_20261123_1058.json blob ce25890bb47c9088e654207eaf9d34539dbba413
- T6_P13_Q9_SPLIT4_5_POS_Q1Q3_FULL_AUTHOR_CERT_20261123_1106.json blob 62d49b88944e1b653080324e806627b38ec1f9ac
- T6_P13_Q9_SPLIT4_5_POS_Q2Q2_FULL_AUTHOR_CERT_20261123_1112.json blob 8674bc1f47855dbdb5ef1b533e225be41f73ab1a
- T6_P13_Q9_SPLIT4_5_POS_Q112_NEG_LEN1TO3_AUTHOR_CERT_20261123_1120.json blob 7ae8444b8ad67f321d269ae2c0d13020f1cf0608
- T6_P13_Q9_SPLIT45_POS112_NEG1112_FULL_AUTHOR_EXACT_CERT_20261123.json blob a4c70ed4aca2d0157cbe352ae1b9f06ab8a78a34
- T6_P13_Q9_SPLIT45_POS112_NEG11111_FULL_AUTHOR_EXACT_CERT_20261123.json blob fbedf2a451e353eddaaaf62caa836e867d0d20a3
Replay source files at same ref and directory:
T6_P13_Q9_SPLIT4_5_POS_Q4_REPLAY_20261123_1058.py (6a221c7bad59d957e5bf771fc280b5598093c73d)
T6_P13_Q9_SPLIT4_5_POS_Q1Q3_REPLAY_20261123_1106.py (05f9a91acc0153a260ad81fec2294b11be5897db)
T6_P13_Q9_SPLIT4_5_POS_Q2Q2_REPLAY_20261123_1112.py (aa077cc65d5e342081b8d1f40036a2959cd42643)
T6_P13_Q9_SPLIT4_5_POS_Q112_NEG_LEN1TO3_REPLAY_20261123_1122.py (e10af0c35723b983e6f15069b2d738bf7246857e)
T6_P13_Q9_SPLIT45_POS112_NEG1112_REPLAY_20261123.py (b951e954ff8326c4db815bb467ae94dff7215109)
T6_P13_Q9_SPLIT45_POS112_NEG11111_REPLAY_20261123.py (e07af9ed5dabe67edf6e0182dc5ba3c944d50f45)
Last two use previously audited base T6_P13_Q9_SPLIT1_8_NEG_LEN1TO4_EXACT_REPLAY_20261123_0900.py. Earlier positive 1111 scope audit 63ebb44b0c7d74531fdde1fb00db7d1ae52be3ce:research_notes/driver/2026-11-30_t6_p13_q9_split45_subfamily_q10_len1to7_scope_and_census_audit.md.

## Executed audit
Enumerate each negative pattern's named residue multisets by recursive nondecreasing residue walk, resetting minimum to 1 when q changes. For each negative roster, let a_q=12 minus count of distinct negative residues at q. Positive pattern with k_q occurrences of q has exactly product_q binom(a_q+k_q-1,k_q) disjoint rosters (factor 1 when k_q=0). Independent JS integer count agrees with every one of 39 rows (7+7+7+5+7+6) in the six new certificates, including the two sets of contiguous half-open intervals covering 0..4368. All vertical masses are under cap as above. Counts below raw, disjoint, original GS nodes, relaxed leaves:
(4) 130896,130752,286879,0
(1,3) 1570752,1194480,2542123,3
(2,2) 850824,776736,1645043,1
(1,1,2), negative lengths 1..3: 2032992,1512864,3222963,1
(1,1,2), negative 1112: 4088448,2369664,4889804,0
(1,1,2), negative 11111: 4088448,2018016,4063519,1
New audit subtotal 12762360,8002512,16650331,6.
Prior positive 1111: 14889420,6261840,12571951,6.
Full split aggregate 27651780,14264352,29222282,12. No budget-valid leaf in original records.
For every new leaf, independently executed JS BigInt extended-Euclidean inversion modulo 13^j and verified all six congruences (36), support disjointness, true masses and exact norm/radius. Rows mp,mn,norm^2,R^2:
3289,4693,3882842,4276864
3642,3768,3408671,4229245
3291,4452,3716602,3743125
5270,2971,3950028,3962797
3645,3638,3858259,4077184
4619,2851,3139146,3186898
No discrepancy and none within both budgets. Original GS searches not independently rerun; this is scope-transfer plus complete coverage/leaf audit. Original author and known contributor provenance preserved; uncertain attribution is not replaced by Driver authorship. The aggregate of previously audited Q0..8 and Q9 (0,9),(1,8),(2,7),(3,6),(4,5) now excludes Q<=9; previous Q=13 exclusion retained. Conditional on those antecedents, any residual p13 denominator implies Q13>=10 and Q13!=13. Q10 only (0,10) fully transferred so far; remaining split coverage requires evidence-specific audit. No Result acceptance, Working Truth, Task completion or mother closure.
