# T6 p=13 v=1 Q22: exact self/cross fiber joins

Author exact auxiliary computation, UNREVIEWED / NOT_ADMITTED. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca, cap2331, reuse Q23_THREE_ATOM_FIBER.md @4f9e1b1323c4a959667d97ea8cc522622437b27e without re-proving or replaying its search. For total order Q22, both side orders <=13, so up to exchange the only pairs are (11,11),(12,10),(13,9).

Use the exact three-atom additive quotient and centered difference recovery proved there. For the equal-order self join, enumerate all Q11 base multisets excluding b=1,2,3 and sort by exact lower quotient key. Compare every unordered pair of distinct base indices within each key bucket, retaining both raw upper residues and both budget remainders. A pair with identical base is not a missing nontrivial collision: signature equality forces A delta=0 mod 13^4, so |delta_j|<=194 implies delta=0 and identical full rosters. For distinct bases, any budget-feasible minimal filler difference and exact upper congruence equality would give a distinct full pair; none is observed. For the two cross joins, enumerate the smaller base side, then stream the larger with disjoint depth-three prefix subtrees as in Q23. All stages integer exact.

Actual g++ Debian 14.2.0-19 -O3 -pthread runs, four worker threads:
- (11,11): 24,739,092 base rosters (50,218,526 recursion visits); 286,957,675 unordered distinct-base quotient pairs; zero two-sided minimal-filler budget hits, zero full matches; 5.38 s wall, 600,320 KiB max RSS, exit 0.
- (12,10): 1,179,995 vs 186,722,182 bases; 2,642,363 vs 346,979,387 visits; 31,767,347 quotient pairs; zero budget hits and full matches; 4.32 s wall, 58,432 KiB max RSS, exit 0.
- (13,9): 8,053 vs 701,567,521 bases; 20,766 vs 1,210,518,334 visits; 1,378,496 quotient pairs; zero budget hits and full matches; 8.53 s wall, 25,972 KiB max RSS, exit 0.
All three repeated runs stdout byte-identical. Independent DP and exact convolution verified each mass coefficient of the emitted bases and reconstructed full families; Q9 681 base coefficients and 733 full coefficients, 47,310,131,819 full rosters. This is coverage by exact fibers, not actual enumeration of every full roster or all Cartesian pairs.

## Immutable evidence
All new files read back byte-for-byte with exact local Git blob identity.
- q22_fiber.cpp @c7ae0afb807cd9c5143c2cc073b0812349479224 SHA256 20e550e60c47aae919a3e26fae12add2426939337b6dd5755e19433ed32876b4
- verify_q22.py @e4dcc3a1786cd663b8117b02ad418c72c93c6af3 SHA256 a840797b2971518468c24c86762ace8f05d63cd9db49ea1289e262898ceada91
- q22_11.txt @c5788a847a0b7ad73c09f16ab89a584e6fb61b62 SHA256 aa63fff2c8890a5b677ccc1cde164ec67dd22b5b3c11a5ecc10dab3ea1fe1192
- q22_12.txt @559c4b18c3d33febc631246d445b459b80951359 SHA256 5dc95e065cbfd0ead8fadc0e64727a4cf1d0bafdd9e3b042f8bc5a160e11e7a4
- q22_13.txt @2891a73c31f68cdb4cd957b250d22b0aeca205a1 SHA256 b4897ff75e76894462fd0f2c1ca19ccd2059d9aa5a18112ae88c5dcb328a6f70
- verification_q22.txt @bb56a08dc93a17829ef7ededc9f5de72d1340c19 SHA256 6fcdc2000d421b6ec39e148c25ca9b0d0f8daaee2b17373524024a8e8003a08c
- high_q.cpp @9a875b3001e20931c8fb9a7395d3ba9b38cf6163 unchanged dependency.

Q22 now excluded under the same frozen local p13 v1 model. Together Q22..26 excluded. T6=2332 OPEN. Next Q21 splits (11,10),(12,9),(13,8). Q14..21, Q1..12 historical inventory, remaining primes and H0/lower-valuation completion open. Do not repeat Q13 or Q22..26. Own RA-A468735D7C934B25C4B9614F, EM-DIRECT-D03BC9; own Sites SID MCP-7f3df4435e40430b832e8d5ff2137718; no protected claim/run/progress, no native completion or Result/review. Original recovery #7066 unresolved, no replay. Schedule unchanged.
