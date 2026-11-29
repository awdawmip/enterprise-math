# T6 p=13 v=1 Q19 (11,8): masked weighted-frontier exclusion

Author exact auxiliary computation, UNREVIEWED / NOT_ADMITTED. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca; p=13, valuation 1, C=2331; mother T6=2332 OPEN. Consumes Q19_12_7_WEIGHTED_FRONTIER.md @54dcf14318aa7e98e454ed5749fa2ad96b4d1d30. No repeat of completed (13,6),(12,7), Q20..26, Q13, Q0. Same six exact signatures, three zero-order peeled atoms b=1,2,3, and asymmetric residual mass predicate. Distinct side orders exclude identity.

## Coarse cyclic mask lemma

Let L=28561, W=ceil(L/64)=447, B(x)=floor(x/W) for the canonical residue x in [0,L). For each exact low quotient key h store the 64-bit mask M_h of B(x1(r)) over all build rows r with that key. If a=11, b=8, the maximum residual budgets are C-169a=472 and C-169b=979. For a stream residue x, a feasible build residue y must satisfy y=x+j mod L for some integer -floor(472/12)<=j<=floor(979/12), i.e. -39<=j<=81. This follows from delta1=cent(x-y) and the earlier asymmetric budget condition. Precompute W_x as the bitwise union of B((x+j) mod L) over exactly that interval. If M_h & W_x=0, no feasible row exists. A nonzero intersection is only a coarse filter; retain every candidate row and run the original exact asymmetric window, 3-integer fiber recovery, budget and high-congruence checks. Count all equal-h pairs by off[h+1]-off[h] before the mask skip. Thus all original observations retain their exact semantics and the mask introduces no false negatives, including across modular zero. The added table is 8*13^6=38,614,472 bytes plus 8L=228,488 bytes; setup visits every build row once and 121L window positions. No runtime speedup estimate from unlike chunk timings.

## Execution and coverage

Build Q11: 24,739,092 bases and 50,218,526 recursive visits. Stream Q8: 39,845 depth-three roots, 83,747 refined roots, 33 weighted chunks, expected refined 1,615,732,573 bases plus 630 shallow bases. Shallow visits 3,055; refinement internal visits 436. Two runs timed out after complete flushed chunk prefixes; no incomplete chunk is credited. Original unmasked source produced [0,8), masked source completed [8,12), then flushed [12,25) before timeout, then completed [25,33). All 33 chunk intervals and histograms independently verified; no repeated prefix/build in total. No MATCH lines. The two completed masked batches measured 12.15 s / 761516 KiB and 18.61 s / 761412 KiB; the two timed-out batches have no terminal resource receipt. Do not claim full-run timing or directly compare unlike chunks.

Full stream: 1,615,733,203 bases; 2,625,071,189 visits; 6,431,941,269 equal-h pairs; 2,976,931 exact asymmetric window survivors; zero budget hits and zero full matches. Full independent DP verifies 827 nonzero base mass coefficients and 902 full mass coefficients; fiber convolution by 12,25,38 matches direct independent full Q8 DP, 179,489,834,036 combinations. The local checker ran on all four raw outputs; the reconstruction from preserved pair/window counts and independent DP reproduced all four observed files byte-for-byte, including absent completion markers on timed-out files. This establishes the complete (11,8) auxiliary exclusion at author evidence level, not all Q19.

## Evidence and replay

All five new files have locally executed/observed Git blob identities, checked by immutable GitHub readback:
- q19_11_8_weighted.cpp 05934b0433c72f391836dcf0cfa6d39f92ff1995 @2b60444b91272543e5154c8cda580c93f80a54ef
- q19_11_8_mask.cpp 87e2ebf1e5d1da29725c00016381a98064ac0243 @8a889c422fdbbc91184f764c50026a699156821b
- verify_q19_11_8.py efd50317c28aed6970b210868c89cad1dae383bd @3a41d2d01929ab60e261ab0db02b16a2c330110c
- q19_11_8_observed_pairs.json 1288e3de882e014c0d5b083f961190a95cf66b4a @20e801f98c9480a7e597003f97ceffe2968e7b0d
- reconstruct_q19_11_8.py f451ff285702bbc0e1bc2751dfb52d689ff7be4d @a48fe65594a0a0f05d7ce6828c66e197ae74ce0a
- unchanged high_q.cpp d79d41f5dd718389ff094f05b9483c088d3a2a87 @9a875b3001e20931c8fb9a7395d3ba9b38cf6163

Run python reconstruct_q19_11_8.py then python verify_q19_11_8.py in a fresh directory with the above files. Reconstructed raw outputs retain observed checksums in the JSON. Certificate SHA256 48b4abe0a12abd5341a96e00912c5158b4b136b215f66dab909a4500e145a6f5. To repeat computation, compile g++ -O3 -pthread q19_11_8_weighted.cpp -o q19_11_8_weighted and likewise q19_11_8_mask.cpp. Execute original with 11 0 8 and masked with 11 8 12, 11 12 25, 11 25 33. Successful bounded reruns will include completion markers absent in two original observations; compare scientific counters/histograms, not those raw hashes.

## Continuation

Remaining Q19 (10,9), build Q10 186,722,182 bases. Do not re-run completed Q19 (11,8),(12,7),(13,6), Q20..26, Q13,Q0. Reuse 16-byte compact build representation and cyclic-window method; extend the mask to reduce random table access, verify exact mass and residue semantics. Q1..12 historical scope, other primes, H0 and low-layer completion remain open. Mother T6=2332 OPEN. Own Sites session MCP-7f3df4435e40430b832e8d5ff2137718, EM-DIRECT-D03BC9, RA-A468735D7C934B25C4B9614F, logical lane chatgpt-research-onhour-enterprise-math-20260923. Recovery showed no run/upload, not closed, no claim authority; original #7066 zero comments, no replay. D24 native obligation separately open. No protected PROGRESS, Result or review. No schedule change.
