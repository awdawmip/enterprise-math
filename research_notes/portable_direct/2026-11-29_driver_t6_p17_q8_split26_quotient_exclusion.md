# T6 p17 Q8 split (2,6): exact quotient exclusion

Progress event dvr-20261129-2200-p17-q8-split26. Same informed Driver author-side context; no independent decisive review, no Task CLAIM. Prior own lane journal 5637dc9ede98d008f8919eafde72b34cacc48f63:journal/enterprise-math/2026-11-29/20261129T2105p0800-driver-t6-q9-full-q8-first-two.md. Backend identity check unavailable on original receipt read; this is portable scientific evidence only.

Use the same hypotheses as 9dd0f2aa86748c0f10560260b37fff2af2d7983e:research_notes/portable_direct/2026-11-29_driver_t6_p17_unrestricted_q9_full_exclusion.md, including the observer/squared-17 bridge, canceled common denominators, separate mass <=2331 and H1..H5 equality, no maximal-prime or H0 restriction. Let q=sum floor(a/17) over p17 atoms d=17a, 17 not dividing a. Apply the two-atom quotient proved in 368295cbb170cb7f01ecc0975091a6cba733ff85:research_notes/portable_direct/2026-11-29_driver_t6_p17_q9_split27_quotient.md. Remove atoms 1,2 from both sides, index by additive projection modulo 17,289,4913, and recover signed multiplicities x,y from rows 4,5 modulo 83521. Centered recovery is unique because |x|<=145, |y|<=70. Enumerate every reduced multiset with weights 17a-1, separate budget 2331, positive vertical roster and sorted low atoms 3..16; all projection matches are checked against both restored budgets and all five original congruences. Cancellation makes the signed-budget test necessary; even without enforcing disjoint support of remaining atoms, zero hits exclude the split.

Executed original C++ source, not a changed program:
d1e89c97c09b7afeffbc10a86f8ed14032fbdd53:research_notes/portable_direct/2026-11-29_driver_t6_p17_two_atom_quotient_join.cpp
Git blob e1b28d0e0ec970856c0d39cbff279c8f65ce2654 (matched locally by git hash-object).
SHA256 68ad9f83b5aaff27f30a40e266e2ff033163120ae5bdfe4296561ed0bd16f840.
Compiled g++ -O3 -std=c++17 with assertions enabled. Actual stdout and /usr/bin/time:
```
qa=2 qb=6 rostersA=152 rostersB=47628 reducedA=547228856 reducedB=2124187 projection_pairs=48448113 signed_bounds=573 budget_pass=0 exact_hits=0 fullA=30964104903 fullB=25406103
elapsed=29.54 maxrss=154112 exit=0
```
Enumeration counts matched in-program integer unbounded knapsack DP; no pair survived the two separate restored budgets. Therefore (2,6) and its reverse are excluded under the stated hypotheses. Combined with prior (0,8),(1,7), this leaves (3,5),(4,4) open at Q=8. Q<=8 and T6=2332 OPEN. Preserve exact contribution history and independent-review obligation. No formal Result acceptance or control mutation asserted.
