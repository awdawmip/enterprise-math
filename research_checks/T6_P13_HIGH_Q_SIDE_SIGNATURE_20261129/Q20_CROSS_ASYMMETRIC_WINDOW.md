# T6 p=13 v=1 Q20 cross splits: exact asymmetric residual-coordinate window

Author exact auxiliary computation; UNREVIEWED / NOT_ADMITTED. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca; p=13, v=1, cap C=2331. Consume Q21_THREE_ATOM_FIBER.md @890957bd5608901363b6b5aa5b35dd08185bab22 and Q20_EQUAL_CYCLIC_WINDOW.md @613654287b7e260a70531671357898070fe4b9ff. No repeated completed unit. Q20 cross splits (11,9),(12,8),(13,7); Q20 equal (10,10) already excluded.

## Exact asymmetric window

Retain three zero-order peeled atoms b=1,2,3, weights 12,25,38; invertible A over Z/(13^4). Let L=28561. Let left/right base signatures be s,t, budgets r,s_rem respectively, equal normalized lower key h. Any full match forces the centered signed filler difference delta=A^{-1}(t-s)_{4:6} mod L. In particular d=cent(x1(t)-x1(s))=delta_1. Since each side has budget <=2331, |delta_1|<=194<L/2; the centered lift is unique. Necessary asymmetric condition: -floor(s_rem/12)<=d<=floor(r/12). Test directly by d*12<=r and -d*12<=s_rem. This rejects no feasible fiber. Then unchanged full centered delta, sum of positive/negative filler costs, and all upper residues are checked. Equal h and upper checks imply original six residues. Nonnegative filler vectors have minimum realization delta_+,delta_-; adding common fillers cannot repair a violated budget. Distinct side orders exclude diagonal identity. All atoms b<=179 with 13 not dividing b; sorted recursive multiset traversal as before, disjoint depth-three stream jobs. No probabilistic hash or approximate observer. Original base indices and streamed roster retained when a match is found.

## Actual execution

g++ Debian 14.2.0-19 -O3 -pthread; four stream worker threads. One full run each, exit 0. The three cases respectively:
- (11,9): 24,739,092 / 701,567,521 bases; 50,218,526 / 1,210,518,334 visits; 2,668,207,420 equal-h pairs, 1,309,540 window survivors, zero budget hits/full matches; 31.92 s, 702112 KiB RSS.
- (12,8): 1,179,995 / 1,615,733,203 bases; 2,642,363 / 2,625,071,189 visits; 421,689,755 equal-h pairs, 151,943 window survivors, zero budget hits/full matches; 23.60 s, 57912 KiB.
- (13,7): 8,053 / 2,591,591,024 bases; 20,766 / 3,991,817,151 visits; 5,284,716 equal-h pairs, 2,575 window survivors, zero budget hits/full matches; 34.59 s, 23440 KiB.
Total cross: 3,095,181,891 quotient pairs; 1,464,058 full predicate candidates; 3,093,717,833 avoided, 99.9526988057% reduction in complete predicate calls (not wall-time speedup). All 3128 nonzero base mass coefficients across six sides checked against independent exact DP, and all full mass coefficients checked by exact unbounded convolution. Original triple-loop verifier hit execution time limit after all three C++ runs had finished; replaced only verifier convolution by equivalent ascending unbounded-knapsack updates for weights 12,25,38. Final verifier completed successfully. No full C++ rerun claimed.

## Source and raw-output pins

Executed q20_cross.cpp and verify_q20_cross.py @6320a1b300bad5689f1fe05ef9d1ebaaa9e8e8b0 have local/remote matching Git blobs e117e21c6bc68714cd072c555e87da2acda670ee and 2983431011e0a9a81dbd2c5081c78ab0c1d81401. high_q.cpp unchanged @9a875b3001e20931c8fb9a7395d3ba9b38cf6163, blob d79d41f5dd718389ff094f05b9483c088d3a2a87. Raw output local SHA256:
q20_11.txt 6c9d7b56c2c3773082fe5f017f75c5b771b459146ff317d9daa553297e2cf8eb
q20_12.txt 4ef7c121e82813abbe9e4d90935f94f45aed9af04759c90e0f6c84329925c083
q20_13.txt b71fbc6214a0bb34442a4fd7d9c27d6d2f11e1e0eb400ac4b82decc20e5c01c6
verification_q20_cross.txt 65fcaa0d7ae58d8d1e13b80ff45359306a642bbad97ab45067531b89397b108c
Remote text outputs reconstructed from exact observed summary and independently DP-verified histogram values; compare each Git blob against locally computed original-output blob before treating as byte-identical evidence. Local reproduction ZIP SHA256 41b1db398cf8b11868c2fb10d66d0cac77cb85aa09bd9220d6125b59a87bbb01.

Q20 now fully excluded in stated auxiliary model together with prior Q21..26, Q13 and Q0. T6=2332 OPEN. Next Q19 splits (10,9),(11,8),(12,7),(13,6). For large smaller-order base streams apply the asymmetric window; for equal/larger table memory consider packed records or stronger quotient. Q14..19, Q1..12 history scope, other primes and H0/lower-layer obligations remain. Do not redo prior exclusions. Researcher EM-DIRECT-D03BC9; RA-A468735D7C934B25C4B9614F; Sites SID MCP-7f3df4435e40430b832e8d5ff2137718; original ordinary lane chatgpt-research-onhour-enterprise-math-20260923. Own recovery returned no runs/uploads and session not closed; original #7066 still no comments, no replay. No protected CLAIM/RUN/PROGRESS, Result or independent review. D24 native benchmark obligations separate. No scheduler changes.
