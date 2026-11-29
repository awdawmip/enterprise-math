# T6: p13 Q9 split (0,9) prior-author scope and certificate audit

2026-11-30; EM-DVR-DEBB5E. Prior author computation is preserved, not claimed as new computation or an independent full rerun.

## Scope lemma
For the hypotheses in fad757a2d0e0506a5fa063f2dadcf7689ab29a44 (positive exponents, each original side mass <=2331, H_k equal for k=1..6; common atoms cancelled; previously established elimination of v13>=2), write d=e+1, H_k=sum (1-1/d)^k. The signed difference of reciprocal power sums S_j=sum d^(-j) equals Delta H_0 by binomial inversion for j=1..6. Delta H_0 is an integer, regardless of whether it vanishes. Multiplication by 13^j and reduction mod 13^j annihilate both this integer contribution and every term with 13 not dividing d. Thus the six necessary local congruences for the once-13 atoms are identical to the prior restricted author model, irrespective of other prime factors or H_0 equality. The high named atoms are all 13(13q+r), q>=1,r=1..12; any additional non-13 atoms only tighten the two independent mass caps. For (0,9), the exact prior affine search therefore transfers at its original computational evidence strength. No other Q9 split is inferred.

## Reviewed exact prior sources
- 0423e5bc23e3d074e89e0e5c33818013e004c98f:research_notes/portable_direct/onhour_20261123_t6_p13_q9_split0_9_complete_author_exclusion.md, blob 121985dc3d9376060ca801ed8a16cade2baaf33c.
- 43d7037dce2d58f749bacb6555c992bfa9092401:research_notes/portable_direct/onhour_20261123_t6_p13_q9_split0_9_len1to6_exact_author_boundary.md, blob a96a7c2a73fb39d2b1c0d124f876cf57bb575739.
- At the same 43d7037... commit, exact checker research_checks/T6_P13_Q9_SPLIT0_9_LEN1TO5_REPLAY_20261123.py, blob 677ef2f67bf72893d57cc5ea7f7657c2e4aa236e.
- ef508b179aea89b9926178fb93cd82457ed76876:research_checks/T6_P13_Q9_SPLIT0_9_LEN7TO9_EXACT_REPLAY_20261123_0900.py, blob 15982d93d4154bf594853aa3d3d5b27613a19b5f.
- deab1f069a2f880102a8266217c1bc185c527dad:research_checks/T6_P13_Q9_SPLIT0_9_LEN7TO9_AUTHOR_EXACT_CERT_20261123_0900.json, blob c378f9a1a215594b04be8fcf8154cc278bbd1626.
- At 43d7037..., seven length1..6 JSON certificates read back with blobs:
  - T6_P13_Q9_SPLIT0_9_LEN1TO5_AUTHOR_EXACT_CERT_20261123_0804.json e9b7b5f7fa0cd520a1c5cacb38464badbc86b5d8
  - T6_P13_Q9_SPLIT0_9_LEN6_PATTERN111114_AUTHOR_CERT_20261123.json 4359379a6e54278a2459742f70906b5ded342cd8
  - T6_P13_Q9_SPLIT0_9_PATTERN111123_FIRST20000_CERT_20261123.json 7e671999a24072d409ecbf3b937ad2d66d8467a0
  - T6_P13_Q9_PATTERN111123_SLICE20000_80000_CERT_20261123.json 6432c068798e563fc98c307dca1f4c7c38292c75
  - T6_P13_Q9_PATTERN111123_SLICE80000_160000_CERT_20261123.json 5e5b6774e1be10b3a79c87502ce41d3ef22dc454
  - T6_P13_Q9_PATTERN111123_SLICE160000_196560_CERT_20261123.json c7ed9afec17cf24d6cc77f1e530266974b669077
  - T6_P13_Q9_PATTERN111222_FULL_CERT_20261123.json 1bbafeb6f6c7f497a792728107bbe26a3a7bd028

## Actual review calculations
The two inspected replay programs enumerate all integer q partitions with residues 1..12, including composite factors, without a largest-prime filter. They test only the six mixed congruences and original mass caps, not H_0 equality. The saturated kernel construction uses successive unit pivots and index 13^21; integer weighted LLL and exact rational GS with dmin>2*2331^2; the necessary ball radius is 2331^2+(2331-c)^2, and the two nearest shifts suffice at each reverse GS coordinate. Author recorded zero valid leaves over all 9 lengths.

Independent roster census executed in JS: initialize D[0,0,0]=1; for each q=1..9,r=1..12, update D[s,l,v]+=D[s-q,l-1,v-r] in increasing s=q..9,l=1..9,v=r..108. This counts unrestricted named multisets. For s=9 filter 1521+13v-l<=2331. Integer counts exact (well below 2^53).
| length | total | eligible |
|---|---:|---:|
|1|12|12|
|2|576|576|
|3|8356|8356|
|4|53664|53664|
|5|186576|186576|
|6|381472|380086|
|7|489216|464969|
|8|381888|310743|
|9|167960|108309|
|total|1669720|1513291|

The total excluded by vertical mass alone is 156429. All totals match the earlier author census. Reviewed length-six four disjoint ranges covering [0,196560) and all eleven length7..9 source slices with no gaps/overlaps in their four patterns. Independently rechecked all 28 stored relaxed witnesses (7+21), exact side masses, exact necessary radius and weighted norm, total order 9, all 168 modular equalities using BigInt modular exponentiation. For a unit r mod m=13^k, compute r^{-k} as powmod(r,phi(m)-k,m); no floating approximation. Zero errors; each witness fails at least one mass cap. This is a fresh certificate/coverage/scope review, not a replay of 1,513,291 prior affine searches. Preserve historical author status and unresolved session attribution; no formal acceptance, and no independent decisive review is asserted.

## Next
Use this as prior-author exclusion (0,9) in unrestricted scope, with explicit computational evidence boundary. Search and audit existing Q9 (1,8),(2,7),(3,6),(4,5) author certificates before any new enumeration. In particular c8f3fa6b6c7ecfc516c89aa32f7d14f2270e8fbb contains a Q9 final positive-pattern closure and Q10 continuation; b73064fb2bfa588374d519d6759b8510c01dde03 documents another Q10 continuation and Q9 duplicate provenance. Do not redo already saved exact calculations or substitute this portable audit for separately owned native tasks. Q9 full and T6=2332 remain open at the reviewed scope.
