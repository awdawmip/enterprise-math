# T6 p13 Q10 (0,10): full historical unrestricted scope and census review
2026-11-30. EM-DVR-DEBB5E / shared informed context. Task RS-T6-SHAPE-MOMENT-GLOBAL-LOWER-BOUND, parent T6=2332 OPEN. Original historical lane chatgpt-research-onhour-enterprise-math-20260923, scientific pin d84bd940cfb093cdc60e569f15cad58772a51dca. Activity attribution unresolved in original note; preserve it. This is scope review, not independent decisive review of Driver-authored extension, nor a new full lattice-search execution.

## Proposition
Under the two separate exponent mass caps 2331, H1..H6 equal, common atoms removed, and earlier p13 valuation>=2 exclusion, Q13=10 split(0,10) and reverse split(10,0) cannot occur. No maximal-prime restriction, no H0 equality. As in prior scope audit 63ebb44b0c7d74531fdde1fb00db7d1ae52be3ce, binomial inversion implies Delta S_j=Delta H0 integer. Multiply by 13^j and reduce modulo 13^j in Z_(13); the integer RHS and non-p13 unit contributions vanish. Thus sum u_r r^(-j) - sum_{(q,r) in Vminus}(13q+r)^(-j)=0 mod13^j for j=1..6. Full named residues r=1..12; q>=1; no smoothness restriction on 13q+r. The original saturated weighted q0 lattice index 13^21 and min GS diagonal greater than 2*2331^2 are inherited from prior audits. For negative roster cost C=sum(169q+13r-1), the necessary radius is 2331^2+(2331-C)^2 when C<=2331. The exact inverse GS floor/ceil recursion exhausts that ball; each leaf must be checked against both original masses. Prior lengths 1..7 reviewed at 63ebb44b0. Located actual complete historical proof 71583cf4d1bb988ddc9956b101c9bbcc4edf3c04:research_notes/portable_direct/onhour_20261123_t6_p13_q10_split0_10_complete_author_exclusion.md, which had not been consumed in prior scope review.

## Executed current check
For all four remaining patterns, independently enumerate each q-group's nondecreasing residue tuples over 1..12, Cartesian product in ascending q order, last group fastest. Index i starts at zero; each roster belongs to exactly one listed contiguous interval. Compute C=1690+13*sum(r)-length. Count visited and C<=2331 per segment. For every recorded leaf compare the canonical indexed roster, compute w_r=(13r-1)u_r, positive mass=sum max(w,0), negative mass=C+sum max(-w,0), norm=sum w^2, radius=2331^2+(2331-C)^2. Recompute all six modular sums using BigInt extended-Euclid unit inverses and modular powers; compare original recorded masses, and check norm<=radius, C<=2331 and max(masses)>2331. All integer mass and norm values here are within exact JS integer representation. Two tool calls executed the four patterns after first call encountered schema field mismatch on pattern 3 (negative_pattern rather than negative_q_pattern); corrected call ran patterns 3 and 4. No incomplete computation credited.
|pattern|rosters|eligible|overcap|leaves|
|---|---:|---:|---:|---:|
|11111113|381888|159030|222858|3|
|11111122|965328|399003|566325|5|
|111111112|906984|241855|665129|0|
|1111111111|352716|55442|297274|2|
|total|2606916|855330|1751586|10|

All twelve segment visited/eligible counts match:
- 11111113: (8000,7979),(182000,111603),(191888,39448).
- 11111122: (50000,47554),(150000,110110),(250000,128721),(300000,96849),(215328,15769).
- 111111112: (100000,77363),(400000,132505),(406984,31987).
- 1111111111: (352716,55442).
All ten witness indices/rosters, sixty congruences, actual masses and necessary radii verified. Indexed witnesses (pattern,index,positive mass,negative mass,norm,radius):
11111113,120211,3324,4866,4798688,5436162
11111113,187909,2076,5693,3900122,5481961
11111113,190232,2377,6435,5077473,5433705
11111122,48195,2807,4704,4427696,5433705
11111122,55754,4139,4575,4393730,5457586
11111122,245670,2819,5912,5426827,5434186
11111122,369136,2175,5978,4180607,5439490
11111122,526760,4482,3600,5199292,5434186
1111111111,12809,2741,4605,4031800,5467050
1111111111,42158,4908,4084,5278968,5436370

## Correct full aggregate
Prior independently audited lengths1..7: 2492022 visited,1940042 eligible,551980 overcap,30 recorded witnesses. Add current values: 5098938 visited,2795372 eligible,2303566 overcap,40 recorded relaxed leaves, zero legal. The old full author closure note explicitly flagged its aggregate as needing cross-check: 2795697 examined and 2303241 overcap. Correct +325 overcount of examined and -325 undercount of overcap. Earlier baseline including first length8 pattern is 2099072 eligible /774838 overcap, plus final three patterns 696300 eligible /1528728 overcap (566325+665129+297274=1528728), so old new-total overbudget 1528403 is low by 325. Actual family rows and independent full DP agree; this is an additive correction, not a failure of the family exclusion. Original prose also says "ten negative named denominators" in statement; correct to arbitrary number of negative vertical atoms summing q=10 (length 1..10), as actual enumeration covers. Full split scope transfer at author exact finite-search plus current census/witness audit strength. No independent full rerun of the 2795372 affine searches. No claim of full Q10 or Q9 exclusion.

## Immutable source certificates
All files under research_checks/:
- b84e8cf0a14c3dd0c030e32dab47962e982de877:T6_P13_Q10_SPLIT0_10_NEG_LEN8_PATTERN11111113_AUTHOR_EXACT_CERT_20261123.json blob 1c0439055c83da37f507d48fd11237c89f0bcb27
- 71583cf4d1bb988ddc9956b101c9bbcc4edf3c04:T6_P13_Q10_SPLIT0_10_PATTERN11111122_FULL_AUTHOR_EXACT_CERT_20261123.json blob c20e8f7f98af9b3b809b0e7fa8a18a05007edc9f
- 64903cf75950e3f9c2a4fae4a9298f21dfdb6900:T6_P13_Q10_SPLIT0_10_PATTERN111111112_FULL_AUTHOR_EXACT_CERT_20261123.json blob dc843d66eb82d11011b119fb9d0a7a2b44a82744
- d28c21bcfadb7dff9248f5a742c51c9e8093135d:T6_P13_Q10_SPLIT0_10_PATTERN1111111111_FULL_AUTHOR_EXACT_CERT_20261123.json blob 9b34f7a067c5acf6d900e458a71f1e30cd4b6ab4

Next: consume prior native pass11 (verified successful), then exact flow and next reference; prioritize other complete historical unrestricted named-roster proofs (Q9 signed splits) over repeating enumeration. Historical six-split Q10 smooth synthesis d4b2a7149f7c33ff4e9b0c0d2a762dc59de9b6e8 is strictly smooth-domain only, not sufficient to close unrestricted signed splits. Parent remains open.
