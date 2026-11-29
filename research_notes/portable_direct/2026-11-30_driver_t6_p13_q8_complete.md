# T6 p13 unrestricted six-positive-moment exclusion: Q8 complete

Driver EM-DVR-DEBB5E; shared informed context; preserve original contributors EM-X6-FB6990 and EM-T6SM-B134BD. This is a driver-authored exact computational extension, not an independent decisive review of the extension.

## Proposition and dependencies

Let A,B be positive exponent multisets, each sum <=2331, with H_k(A)=H_k(B), k=1..6, H_k=sum (e/(e+1))^k. Cancel common atoms. No maximal-prime or H0 restriction. Retain the prior proof excluding 13^2 and higher valuation and deriving the necessary congruences on once-13 denominators from integer reciprocal differences. For high atoms d=13a, a>=14, 13 does not divide a, put q=floor(a/13), cost=13a-1, Q=q_A+q_B. The low signed multiplicities u_s (s=1..12) must satisfy
sum_s u_s s^{-k}+sum_{a in A_high}a^{-k}-sum_{a in B_high}a^{-k}=0 mod 13^k, k=1..6.
Separate actual mass budgets must hold, even if additional other-prime atoms are present.

This unit excludes the last two Q8 unordered splits (3,5),(4,4). Prior Q8 splits (0,8),(1,7),(2,6) were excluded in f4f80dd2e595a1aa0082b41136d6eb66ae1d40e5, 14545055eca09c1a1a7c7c71dc1107b8503af7e3, 30ae681cda4f240a5952e918b856d20196b16c0e. Consequently, combining the prior Q0..7 and Q13 proofs, a surviving normalized 13-divisor requires Q>=9 and Q!=13. No claim about five moments only, other primes or global T6=2332.

## Exact coverage and search

Use the exact sibling source d5821d8fffa6e93981117337c45ad3764b822c75:research_notes/portable_direct/2026-11-30_driver_t6_p13_q8_split17.py, SHA256 28d69e99f08ecf2de7792fe8e68e19b03060ab52797ca2d56c100eb41226c2d4. The local bytes matched this digest. The source generates a saturated 12-dimensional mixed-modulus kernel by successive mod-13 constraints, verifies determinant 13^21 and all 72 kernel congruences, and constructs exact affine cosets. Weighted Gram-Schmidt min D floor 18515039 > 2*2331^2=10867122; residue denominator L=4826809=13^6. Hence at each reversed Gram-Schmidt step, only the floor/ceil nearest integer shifts can satisfy the squared radius. No floating-point decision. For high masses m_A,m_B the necessary radius is R=(2331-m_A)^2+(2331-m_B)^2, because the weighted low positive/negative L1 sums are separately bounded. The last-coordinate circular residue distance delta obeys di_last*T^2*delta^2 <= R*K with exact scaling from the sibling. Precompute integer isqrt thresholds. For each remaining candidate run the original exact full recursion and validate all six congruences, norm and both side masses at every leaf.

New direct parallel exhaustive enumeration of disjoint high rosters, no approximate interval-index assumption: in (3,5) all ordered cross-domain pairs, in (4,4) only i<j, excluding shared high atom support. By cancellation the same roster is impossible here (positive Q4), and exchanging A,B negates u and interchanges identical bounds, so unordered enumeration is complete. Each high atom has cost 13a-1<=169q+155<=324q. Thus for q<=5 the high-mass cutoff is inactive (<=1620). Independent bivariate generating polynomial for a high atom of order q is 1+sum_{r>=1}X^{rq}+sum_{r>=1}Y^{rq}; truncate to degrees (qa,qb). Coefficient counts all disjoint ordered pairs, divide by two only for equal split. Independent roster DP also agrees. Every index interval is disjoint and covers [0,520) or [0,2535), respectively. All 80 parts returned normally.

## Actual execution, 2026-11-30 UTC+8

Executed exact script ea6c10583afa0a8bda3331b06930899a47ed7d49:research_notes/portable_direct/2026-11-30_driver_t6_p13_q8_splits35_44.py. Local SHA256 a0913ac688a7b1326cb5d1298b04c8f2ef7a8bd9550b80226424cb791c96b738, Git blob e50c43fe6ff2e5a430e01905529cd8dca2480dd5 matched exact GitHub readback. Run python script 3 5 and 4 4 on Linux with sympy and fork multiprocessing, sibling source fixed as above.

| split | rosters | disjoint pairs, independent DP agrees | last filter hits | recursion nodes | relaxed leaves | admissible | loop elapsed s |
|---|---|---:|---:|---:|---:|---:|---:|
|3,5|520 x 10908|3263400|2028548|6098527|8|0|17.885710266|
|4,4|2535 x 2535|1803027|1105460|3298020|0|0|8.749528714|

Total 5066427 disjoint pairs, 3134008 hits, 9396547 recursion nodes, 8 relaxed leaves, 0 admissible. Full coverage per interval below: entries are [lo,hi,pairs,hits,nodes,leaves].

(3,5):
```json
[[0,13,84669,54614,168208,0],[13,26,63634,40669,124663,0],[26,39,63634,40343,122157,0],[39,52,65219,40913,123413,0],[52,65,65219,40378,121032,0],[65,78,68389,41599,122935,0],[78,91,103689,67149,205823,0],[91,104,79484,50566,154299,0],[104,117,63634,40006,121944,0],[117,130,65219,40727,122481,0],[130,143,65219,40147,120093,0],[143,156,68389,41342,122210,0],[156,169,103689,66835,207058,0],[169,182,77899,49015,148480,0],[182,195,63634,39557,118572,2],[195,208,65219,40168,120506,1],[208,221,68389,41354,122478,1],[221,234,98504,62759,190428,0],[234,247,83084,51961,156286,0],[247,260,65219,40306,120197,0],[260,273,65219,39642,117400,0],[273,286,85824,53746,161927,0],[286,299,94179,58613,176618,1],[299,312,66804,40828,121365,0],[312,325,66804,40235,118341,1],[325,338,96919,61144,185346,0],[338,351,83084,50684,151112,0],[351,364,66804,40177,118618,0],[364,377,93749,58701,179480,0],[377,390,84669,51497,151650,0],[390,403,74729,44951,132528,0],[403,416,100519,62343,187032,0],[416,429,74729,44331,129850,0],[429,442,102104,63265,188896,0],[442,455,85824,52223,155051,0],[455,468,94179,56772,168347,1],[468,481,103689,64330,190536,0],[481,494,100089,61556,186129,0],[494,507,103689,63736,189002,1],[507,520,137759,89366,276036,0]]
```

(4,4):
```json
[[0,64,86030,54428,165435,0],[64,128,82280,51819,156908,0],[128,192,73279,45698,137002,0],[192,256,72994,45309,136124,0],[256,320,72994,44947,134637,0],[320,384,80756,49688,148789,0],[384,448,81326,49560,147242,0],[448,512,96162,59417,178370,0],[512,576,74317,46469,140006,0],[576,640,62781,38990,117512,0],[640,704,55941,34493,102189,0],[704,768,60501,37089,109843,0],[768,832,58962,35643,106025,0],[832,896,67455,40991,120780,0],[896,960,77031,47732,143294,0],[960,1024,53832,33072,98628,0],[1024,1088,42528,25776,77017,0],[1088,1152,43248,26074,77515,0],[1152,1216,48696,29351,86090,0],[1216,1280,54192,32720,96689,0],[1280,1344,49296,30163,90257,0],[1344,1408,38340,23326,69574,0],[1408,1472,33480,20079,58620,0],[1472,1536,38320,22853,67565,0],[1536,1600,44240,27034,80595,0],[1600,1664,28442,16940,50157,0],[1664,1728,27164,16227,47876,0],[1728,1792,30440,18130,53377,0],[1792,1856,30352,18387,54509,0],[1856,1920,19606,11562,33956,0],[1920,1984,22834,13624,39896,0],[1984,2048,20092,12048,35613,0],[2048,2112,16272,9742,28577,0],[2112,2176,16168,9682,28657,0],[2176,2240,13154,8033,23800,0],[2240,2304,9851,5933,17368,0],[2304,2368,8603,5309,15790,0],[2368,2432,6697,4225,12725,0],[2432,2496,3771,2512,7848,0],[2496,2535,600,385,1165,0]]
```

All relaxed leaves, with exact high multisets A,B; signed low vector u; side masses:
```json
[{"A":[16,17,24],"B":[18,18,51],"u":[-21,48,2,6,5,3,3,-5,-6,4,3,5],"mass":[4858,2591],"admissible":false},{"A":[16,18,18],"B":[15,23,24,36],"u":[42,26,-10,10,1,-3,-8,-8,8,1,4,1],"mass":[4181,3425],"admissible":false},{"A":[16,19,24],"B":[17,25,25,33],"u":[25,-4,3,-2,-10,-8,-9,9,3,4,1,1],"mass":[3266,3564],"admissible":false},{"A":[16,22,25],"B":[14,14,17,17,23],"u":[-18,19,11,8,5,-13,0,7,5,3,4,2],"mass":[5003,2317],"admissible":false},{"A":[17,38],"B":[14,55],"u":[-28,-26,-5,9,-7,3,-10,10,-1,1,7,1],"mass":[3711,3535],"admissible":false},{"A":[18,21,24],"B":[14,15,20,23,25],"u":[-62,-31,4,-2,5,4,1,-2,0,-1,9,-1],"mass":[2964,3367],"admissible":false},{"A":[23,23,23],"B":[15,15,15,21,25],"u":[20,-4,0,11,2,2,-4,12,-1,0,6,4],"mass":[4685,1754],"admissible":false},{"A":[25,29],"B":[15,15,22,34],"u":[3,25,-21,-13,2,-12,3,2,1,-7,-1,0],"mass":[2081,4544],"admissible":false}]
```
Every leaf violates at least one original budget. No task completion, Result acceptance, or independent decisive review is inferred. Next: Q9 and higher (except Q13); use shared verified sources to avoid repeating completed work.
