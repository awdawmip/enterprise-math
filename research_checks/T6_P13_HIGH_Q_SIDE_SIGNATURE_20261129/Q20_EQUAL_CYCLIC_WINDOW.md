# T6 p=13 v=1 Q20(10,10): compact exact cyclic-window self join

Author exact auxiliary computation, UNREVIEWED / NOT_ADMITTED. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca, C=2331. Consume Q23_THREE_ATOM_FIBER.md @4f9e1b1323c4a959667d97ea8cc522622437b27e and Q21_THREE_ATOM_FIBER.md @890957bd5608901363b6b5aa5b35dd08185bab22. Only equal-order Q20(10,10) treated here; Q20 cross splits remain open.

## Exact cyclic range join

Use the same three peeled zero-order atoms b=1,2,3, costs 12,25,38, invertible upper residue matrix A modulo L=13^4=28561. For each base s, retain h(s), x1(s)=(A^-1 s_upper)_1 mod L, raw upper residues and remaining budget r. If two Q10 bases admit equal full signatures with either side budget C, the signed difference of b=1 multiplicities has absolute value <= floor((C-1690)/12)=53=W. It equals x1(s_right)-x1(s_left) modulo L. Therefore the exact necessary circular interval is min(d,L-d)<=W for sorted forward gap d. Since 2W<L, direct d<=W and wrap d>=L-W are disjoint. For each h bucket sort by x1, and for each i examine later j with d<=W plus those with d>=L-W; this covers every eligible unordered distinct base pair exactly once, including equal x1 coordinates and wrap boundaries. Apply the unchanged exact centered-difference, two budget and upper congruence tests to each remaining pair. No approximate observer.

The compact record is two uint64 words: first packs 23-bit h key, 15-bit x1 and 10-bit remainder; second packs upper residues in 15,19,23 bits. The normalized lower key plus raw upper residues determines the original six signature coordinates. One row per base, repeated identical packed rows retained with multiplicity. The deterministic enumeration and exact packing make inverse roster lookup possible if a surviving collision occurs (not executed because zero hits); no arbitrary deduplication. Identical original base cannot yield different full rosters with equal signature under the cap by the earlier uniqueness lemma. Base index not stored in this compact variant; distinct sorted row positions suffice for exact exclusion. With 186,722,182 rows, old 24-byte representation would require 4,481,332,368 bytes before overhead, beyond the present 4 GiB limit. New 16-byte representation needs 2,987,554,912 bytes for records; in-place sorting.

## Actual run

g++ Debian 14.2.0-19 -O3 -pthread, four worker threads for comparisons; 186,722,182 bases, 346,979,387 recursion visits, 6,678,603,130 unordered distinct-base pairs sharing h; 26,734,199 exact cyclic-window pairs tested; zero minimal-filler budget hits and zero full matches. 29.15 s wall, 2,937,984 KiB max RSS, exit 0. All 530 nonzero base mass coefficients match independent DP; full Q10 mass convolution already verified in Q23/Q22. Exhaustive small-modulus range-join test includes repeated coordinates, all sorted lists of lengths 0..5, L=3..12, W=0..floor((L-1)/2), exact pair set comparison passed. One actual full run, no second full rerun claimed. Pair savings count exact full predicate calls, not a claimed wall-time speedup versus unexecuted large-table route.

## Immutable evidence

- q20_compact_self.cpp @d61c3e95f96b43fa13acd2b4602daab0bfcfca20 SHA256 e7cf6b448924bbbf312ac62e5fe25e06c913c34c5821074e8c5d419deff2c334
- verify_q20_self.py @cc844cec8d53b16e3c4c5383d819c615ffc23a80 SHA256 a7af1b69c26124ff574aec67e67c4a094001ce717e25e643e8e175ad286fb31f
- q20_10.txt @59b01109b322c2bbf20d32936998463b57e537ed SHA256 b0d56bfce1238cae89ba24e653bd6999e1685977bc3b5f2a38107b7a806f6aae
- verification_q20_self.txt @0d73fcc1f496bee4410dccd02d6d9215937104f4 SHA256 ea458683868de95786c10571ee502e4e93557fded8c18e58b8a531f6ec1cbfed
- high_q.cpp @9a875b3001e20931c8fb9a7395d3ba9b38cf6163 unchanged.
Remote blobs exactly match local source/output blobs.

Thus Q20(10,10) excluded; Q21..26 excluded as before. Q20 other splits (11,9),(12,8),(13,7) open, next exact cross-join action. T6=2332 OPEN. Q14..19, Q1..12 history inventory, other primes and H0/lower-layer obligations remain. No repeats of completed Q13, Q21..26 and Q20 equal split. Own RA-A468735D7C934B25C4B9614F, EM-DIRECT-D03BC9; Sites SID MCP-7f3df4435e40430b832e8d5ff2137718, recovery no run/upload; original #7066 unresolved. No protected claim/run/progress, Result or review; no native execution claim or scheduler changes.
