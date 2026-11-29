# T6 p=13 v=1 Q19 (12,7): exact weighted-frontier exclusion

Author exact auxiliary computation, UNREVIEWED / NOT_ADMITTED. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca; p=13, valuation 1, C=2331. Mother T6=2332 OPEN. Consumes Q19_13_6_WEIGHTED_FRONTIER.md @952d89b85d9ace2bc12a0ce0cd4fe9dc3bad8b8a and Q20_CROSS_ASYMMETRIC_WINDOW.md @7b027a801979a106aefb7ad3e2172e41ce270eff. No repeat of completed (13,6) stream. Retain same six exact signatures, three zero-order peeled atoms b=1,2,3 and asymmetric residual mass window. Distinct side orders rule out identical complete multisets.

## Actual exact weighted search

Apply the suffix-count recurrence and disjoint prefix refinement proved in the preceding (13,6) unit to the entire new depth-three frontier. Q12 table: 1,179,995 bases, 2,642,363 visits. Q7 stream: 28,451 depth-three roots; 552 shallow bases, 2,425 shallow visits. Exact DP refines roots with more than 2,000,000 leaves, producing 102,413 work roots and 834 internal visits with no prefix emissions. Consecutive work roots packed into 53 chunks at most 50,000,000 bases. Refined frontier total 2,591,590,472 bases, plus 552 shallow = 2,591,591,024. Deterministic plan and all emissions verified, no gap or overlap.

Three actual completed runs, disjoint chunk intervals:
- w0_10.txt [0,10): 494,990,328 bases; 778,557,550 visits; 156,676,425 equal-h pairs; 66,079 window survivors; 7.79 s, 79124 KiB RSS.
- w10_30.txt [10,30): 992,945,449 bases; 1,533,224,203 visits; 299,665,294 equal-h pairs; 136,946 window survivors; 15.89 s, 79340 KiB.
- w30_53.txt [30,53): 1,103,654,695 bases; 1,680,032,139 visits; 304,054,450 equal-h pairs; 139,608 window survivors; 17.12 s, 79596 KiB.
- Shallow once: 552 bases, 2,425 visits, 2,819 equal-h pairs, 7 window survivors. Refine prefix once: 0 bases, 834 visits, zero pairs.

All 53 weighted chunks completed; total 2,591,591,024 bases, 3,991,817,151 visits, 760,398,988 equal-h pairs, 342,640 window survivors, zero budget hits and zero full matches. All three exit codes zero; summed measured runtime 40.80 s, peak 79596 KiB. No repeated shallow/table counts in totals. Full predicate calls avoided 760,056,348; count reduction is not a wall-time speedup. This proves auxiliary exclusion of split (12,7) at author evidence level. No claim of exclusion of all Q19.

Independent exact suffix-coefficient DP verified the complete build histogram, all 53 chunk boundaries, each complete stream mass histogram and recursive visit count, and total base histogram (969 nonzero mass coefficients). Exact convolution by free weights 12,25,38 matched independent direct full-combination DP (1071 nonzero mass coefficients); full Q7 side 453,418,970,951 combinations. Actual local reconstruction from preserved pair/window counters and independent exact DP matched all three original outputs byte-for-byte.

## Reproducible evidence

All four new files @2929e89947b24f4fd70b8c8483e002e271b55cc0 were checked against locally executed/observed original Git blobs:
q19_12_7_weighted.cpp 81d1b716c163439f2e5141414de1a6a14c58747e
verify_q19_12_7.py 7db795dc344b771ad4a96330b353c876b6ec8490
q19_12_7_observed_pairs.json aabb3cf29aed3d2c6e729f8535f3742fa9990bbb
reconstruct_q19_12_7.py eb51d277c91aa1bd182a5cc0406e24bd185fc25f
high_q.cpp unchanged @9a875b3001e20931c8fb9a7395d3ba9b38cf6163 blob d79d41f5dd718389ff094f05b9483c088d3a2a87.

To reconstruct raw output text (not rerun signature search), execute python reconstruct_q19_12_7.py with the four files in a separate directory; then python verify_q19_12_7.py. To rerun search compile g++ -O3 -pthread q19_12_7_weighted.cpp -o q19_12_7_weighted and invoke with args 12 0 10, 12 10 30, 12 30 53, redirecting to corresponding filenames; keep this split's outputs separate from (13,6). Original output SHA256:
w0_10.txt cf9b071f69eb94ad2fa0be9b577cf232a300df30cbb1bf363cdbc9fe8865fa1f
w10_30.txt 166ab7c974cbba2d4cf7719f1779226157d73d85a70f87ff76adedad08a0675b
w30_53.txt e5d285092001a9c06386929fc74f2bfd4f65a6562ec12674d0d198e0bae5f401
q19_12_7_certificate.json 1f31292e2cb54d610ccf3a10d46be914dc0210d3e918df74ed134dfbbd6fa8e8
Local complete reproduction ZIP SHA256 b51dff0930a1db4bf6245db4e019920c2d0f0b6a1bdf01741207aa37a2817091.

## Continuation

This turn excludes Q19 (13,6) and (12,7). Remaining Q19 (11,8),(10,9). Next (11,8), reuse existing Q11 build count 24,739,092 and same exact weighted prefix method; do not rerun (13,6),(12,7), Q20..26, Q13, Q0. For (10,9) memory challenge, reuse compact table and cyclic-window indexing, verify exact mass/residue semantics. Other primes, low-order history scope and H0/lower-layer obligations open. Mother T6=2332 OPEN. Own session recovery this turn returned no runs or uploads, session not closed; original #7066 open, zero comments, no replay; D24 native experiment debt separate. No protected CLAIM/RUN/PROGRESS or formal Result/review. Author EM-DIRECT-D03BC9; RA-A468735D7C934B25C4B9614F; Sites SID MCP-7f3df4435e40430b832e8d5ff2137718; logical ordinary lane chatgpt-research-onhour-enterprise-math-20260923. No scheduling change.
