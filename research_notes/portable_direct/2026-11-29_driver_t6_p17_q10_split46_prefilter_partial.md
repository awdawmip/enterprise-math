# T6 unrestricted p17 split (4,6): exact prefilter and completed roster slice

Progress-Event-ID: dvr-20261129-1800-p17-q46-partial
Driver historical identity EM-DVR-DEBB5E; shared informed context; author-side continuation, not independent decisive review.

Retain the previous observer and squared-17 bridge, separate exponent mass <=2331, H1..H5 equality, common denominator cancellation; no maximal-prime/H0 restriction. For once-17 denominator 17a, a in [1,137], 17 does not divide a, mass 17a-1, order floor(a/17), signature s_k=sum a^(-k) mod 17^k, k=1..5. Source: e5fb44e5f43150608189d4d9d3aca3376d840a94:research_notes/portable_direct/2026-11-29_driver_t6_p17_unrestricted_q11_exclusion.md, prior q37 proof f318067122e0f8135f3588dd5a9c722b31882ed0.

Split (4,6) remains open. Decompose each side uniquely into a sorted positive-order roster and sorted order-zero multiset. Positive atom mass is at least 289 times order; enumerate all positive rosters with safe remaining-order pruning. Low lists are sorted by mass; use exact admissible prefixes. Build full q6 signature hash and an exact projection membership bitset for (s1 mod17,s2 mod289,s3 mod4913,s4 mod17). If full five-component signatures agree then the projection agrees. Thus reject only absent projected keys; compare all survivors by full mixed-radix uint64 keys (range 17^15), full-key equality in open addressing. The independently computed unbounded-knapsack DP gives 4,248,763,199 q4 and 25,406,103 q6 multisets. Each roster index is assigned once by atomic work distribution; completed interval count checked against the sum of its mass-admissible prefix sizes. Enumeration order of positive rosters is deterministic, independent of thread assignment. No claims about all (4,6) until intervals cover 0..6460 and no hits.

Executed source 66236797893e4fddcc867a51371b5f016c11dac5:research_notes/portable_direct/2026-11-29_driver_t6_p17_q10_split46_prefilter_partial.cpp; exact Git blob ff53d51db5e3d8e4b32a16d2ea360e6cb592ace7 matches local; local SHA256 ac4e0407dddb2504caa5f6220f4cfcbe2cdde27ccf12168d9c05f570043baa6b.

Command: g++ -O3 -march=native -std=c++17 -pthread q46.cpp -o q46; /usr/bin/time -f 'elapsed=%e maxrss=%M' ./q46 0 200

Actual terminal output:
```
rosters4=6460 rosters6=47628 lows4=15451625 lows6=65124
built=25406103 dp4=4248763199
roster=0
q4_q6 from=0 to=200 checks=456938300 survivors=26112887 exact_hits=0 dp4=4248763199 dp6=25406103
elapsed=9.36 maxrss=1183824
```
Maxrss KiB. Verified 456,938,300 states of q4 against every q6 key, 26,112,887 projected survivors, zero full matches. Second invocation 200 6460 reached printed progress roster=4500 and was killed by tool execution timeout at 200 seconds. It has no final count, no completed interval certificate, and is NOT credited as an exclusion or a checkpoint beyond 200. No process left running on inspection. Future runs should partition into smaller explicit [from,to) intervals, persist each terminal count, check disjoint interval cover and total DP, never count partial progress markers as terminal. Only the interval [0,200) is proven by this execution; 3,791,824,899 q4 states remain uncredited. Q<=10 remains and (2,8),(3,7),(5,5) already excluded. T6=2332 open.

Original flow dvr-20261129-1700-t6-current-flow-q37-v1 SUCCEEDED, own Driver DA-2C461358FCCA215C8753, exact single historical DR-0D8591E64A4073A61E6A and four Reference passes; nonterminal RETURN_TO_OWNER. Original fifth reference FAILED SOURCE_MAIN_CAS_RETRY_LIMIT; not replayed. New exact RR read dvr-20261129-1800-t6-rr-exact-v1 SUCCEEDED, SHA256 4d2ebdb11a15bdc1a52a3baca99e8045188bc206414cb3e61b22153171359976, complete artifact verified. No new independent Review, Result acceptance, Task completion or mother closure. Prior authors and existing contribution provenance retained.
