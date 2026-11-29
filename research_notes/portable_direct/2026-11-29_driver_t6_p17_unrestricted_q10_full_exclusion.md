# T6 unrestricted p17 Q=10 complete exclusion: Q<=9 with H1..H5

Progress-Event-ID: dvr-20261129-1900-p17-q10-complete

Author-side continuation in the existing informed Driver context; no independent decisive review or Result acceptance claimed. Retain the original observer and squared-17 bridge, two exponent mass budgets <=2331, H1..H5 equal, common denominator cancellation. No maximal prime or H0 restriction. For once-17 denominator 17a, 1<=a<=137, 17 does not divide a, mass 17a-1, order floor(a/17), signature s_k=sum a^(-k) mod 17^k, k=1..5. The previous bound Q<=10 and split (2,8) exclusion are in e5fb44e5f43150608189d4d9d3aca3376d840a94 and 6597c9a122e76c9c3eaecfa202b9f52e221581b1; split (5,5) in ca0ac0f780db2f969d0dbba979ca4e7453ac54cc; split (3,7) in f318067122e0f8135f3588dd5a9c722b31882ed0. These are preserved scientific inputs, not new independent recomputations.

## Complete (4,6) exclusion

Use exact original source at 66236797893e4fddcc867a51371b5f016c11dac5:research_notes/portable_direct/2026-11-29_driver_t6_p17_q10_split46_prefilter_partial.cpp, blob ff53d51db5e3d8e4b32a16d2ea360e6cb592ace7; local reconstructed SHA256 ac4e0407dddb2504caa5f6220f4cfcbe2cdde27ccf12168d9c05f570043baa6b verified in this run. No algorithm or roster order changes. Each side is uniquely decomposed into sorted positive-order roster and sorted zero-order multiset. The complete q6 index contains all 25,406,103 admissible inputs (DP independently counts them); exact open-address hash retains full mixed-radix key, not a truncated hash. A projection of signature (s1,s2,s3,s4 mod17) can only reject an absent necessary condition. Full keys fit in uint64 (17^15 < 2^64). Every surviving q4 candidate is compared with the complete index. Each terminal interval independently checks its enumerated count against its admissible low-list prefix counts. The roster cover below is disjoint and contiguous, its total equals the independent unbounded-knapsack DP count, and every exact hit count is zero.

| roster interval | q4 checks | projection survivors | exact hits |
|---|---:|---:|---:|
| [0,200) | 456938300 | 26112887 | 0 |
| [200,400) | 255211375 | 14531168 | 0 |
| [400,1000) | 440344149 | 24631138 | 0 |
| [1000,1600) | 647164329 | 36037939 | 0 |
| [1600,2200) | 449019188 | 25074944 | 0 |
| [2200,3200) | 556510287 | 31339809 | 0 |
| [3200,4200) | 427231813 | 23733438 | 0 |
| [4200,5200) | 295230140 | 16436095 | 0 |
| [5200,6460) | 721113618 | 40296956 | 0 |
| Total | 4248763199 | 238194374 | 0 |

First interval is the prior verified terminal evidence 4bf49286c1db9b062288be5ac71c325932ec19cd; [200,400) and [400,2200) were saved and read back at e8955a3478d87ac8794563394c2c551136e60438 and 4ebcab6fcf4fcaa9e22fd640e3bc0843938f1012. The interrupted earlier [200,6460) run is NOT credited. This run completed all eight remaining disjoint intervals. Compile g++ -O3 -march=native -std=c++17 -pthread /tmp/q46.cpp -o /tmp/q46; execute /usr/bin/time -f 'elapsed=%e maxrss=%M' /tmp/q46 FROM TO. Each of the four final invocations exited zero and reported rosters4=6460 rosters6=47628 lows4=15451625 lows6=65124 built=25406103 dp4=4248763199. Actual final terminal output:
```
q4_q6 from=2200 to=3200 checks=556510287 survivors=31339809 exact_hits=0 dp4=4248763199 dp6=25406103
elapsed=10.01 maxrss=1183824
q4_q6 from=3200 to=4200 checks=427231813 survivors=23733438 exact_hits=0 dp4=4248763199 dp6=25406103
elapsed=7.75 maxrss=1183820
q4_q6 from=4200 to=5200 checks=295230140 survivors=16436095 exact_hits=0 dp4=4248763199 dp6=25406103
elapsed=6.20 maxrss=1183820
q4_q6 from=5200 to=6460 checks=721113618 survivors=40296956 exact_hits=0 dp4=4248763199 dp6=25406103
elapsed=10.92 maxrss=1183816
```

Consequently (4,6) and its reverse are impossible. The only unordered splits of Q=10 with each side <=8 are (2,8),(3,7),(4,6),(5,5). The other three were already excluded under the same assumptions. Thus Q<=9, conditional only on the same established observer/valuation bridge and prior exclusions, with no new axioms. T6=2332 itself remains open. Q=9 splits (1,8),(2,7),(3,6),(4,5) remain to be assessed; do not infer any exclusions here.

## Control
Original expanded fifth Reference dvr-20261129-1800-t6-reference-pass5-expanded-q37-q55-v2 FAILED SOURCE_MAIN_CAS_RETRY_LIMIT, original receipt read, no replay. Own custody status and recovery matched original SID. No additional independent review, new accepted Result or formal task closure asserted by this note.
