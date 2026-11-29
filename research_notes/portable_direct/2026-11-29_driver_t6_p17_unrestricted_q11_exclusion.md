# T6 unrestricted p17: total vertical order Q <= 10 from five positive moments

2026-11-29; progress event dvr-20261129-1500-p17-q47-q11. Informed continuation of historical EM-DVR-DEBB5E work; author-side, not independent decisive review or current DA/CLAIM assertion. Independent noncanonical Source preservation under docs/RESEARCH_CONSOLE_FALLBACK.md.

## Theorem
For positive exponent shapes A,B, d=e+1, each side exponent mass <=2331, and H_k(A)=H_k(B), k=1,...,5, where H_k=sum(1-1/d)^k, cancel common denominators. Let Q sum floor(a/17) with multiplicity across remaining d=17a with 17 not dividing a. Then Q<=10 without a maximal-prime restriction and without H_0 equality.

Proof: reuse the observer bridge and squared-17 cancellation from 8450e16c8ba2186964a71e825b46bc8d8edc9310:research_notes/driver/2026-11-29_t6_p17_high_vertical_order_without_maximal_prime.md, the Q<=12 result from 5d06d79f95861b3f0e32baaf09725c4281e32129 and Q<=11 from ab71f7bedf8135d3f9ca28a36f475dccb9d8c5c1. With each q<=8 the only Q=11 unordered splits are (3,8), (4,7), (5,6). Split (3,8) was excluded at 30918798b7fde21c52fd9bde447b410998e3e247. Split (5,6) was excluded and exact source saved/read back this run at 9ce88e0c24a4d4c6e7daae049d9906df611639c3:research_notes/portable_direct/2026-11-29_driver_t6_p17_q11_split56_prefilter_join.md (blob a4f9d22a82818a38b03ef5d136a34753ba05bcc9). For (4,7), the same exact source with argument 4 enumerates each feasible q4 and q7 multiset uniquely via sorted vertical and zero-order rosters, using exact combined mass <=2331. First-three-component prefilter is an injective encoding of the exact projection; every passing q4 signature is checked against the full q7 five-component key. Index has 204322 distinct keys and contains all 204322 q7 states. No matching five-component key exists. Independent mass/order unbounded-knapsack DP confirms both domain sizes. Hence all Q=11 splits excluded. Q<=10 follows from the earlier Q<=11 bound. Neither H0 nor restriction on other primes needed. Not a proof of global T6=2332 or independent review of original work.

## Actual q47 computation
Exact executed C++17 source is the code block in the above immutable q56 note (same compiled binary, no changes), run with argument 4:
```
q 4 r 7 rosters 6460 8697 low 15451625
indexed 204322
split 4,7 count 4248763199 indexed 204322 distinct 204322 prefilter_pass 34015653 hits5 0 hits6 0 dp 4248763199 204322
elapsed=32.99 maxrss=460796
```
maxrss KiB. All 4,248,763,199 admissible q4 states were visited; 34,015,653 full five-key hash queries after the exact projection test. No floating-point arithmetic. q56 earlier run visited 549,942,180 states, 353,907,482 full-key queries, no match. q38 previous exact certificate used factored enumeration. These constitute complete Q11 coverage.

## Next frontier
Q=10 unordered splits (2,8), (3,7), (4,6), (5,5). The last is a same-domain injectivity question; disjoint supports after cancellation matter if any five-signature collision occurs. For six components 17^21 exceeds uint64; preserve sixth residue separately, and for q5 same-domain collisions retain all actual representatives and exact mass. Avoid assuming a five-key collision is an actual H1..H5 collision or a global T6 counterexample. Reuse the q8 complement method and projected joins; seek factorization or stronger arithmetic pruning for larger domains rather than assuming all splits infeasible. Preserve prior roster EM-EMF6D046-5A2844, pure H012 EM-X6-FB6990, planning EM-DVR-F73673 and EM-PARITYREV-12B648, and prior author-side work; no admission or shared state change. Original dispatch dvr-20261129-1402-recovery-aware-dispatch-v1 receipt unavailable on current gateway; do not replay.