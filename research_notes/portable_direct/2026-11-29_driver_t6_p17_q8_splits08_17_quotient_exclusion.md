# T6 unrestricted p17 Q8 splits (0,8) and (1,7) excluded

Progress event dvr-20261129-2105-p17-q8-first-two. Same informed Driver author-side context, preserve prior contributor history; no independent review or Task claim. Prior new Q<=8 proof: 9dd0f2aa86748c0f10560260b37fff2af2d7983e:research_notes/portable_direct/2026-11-29_driver_t6_p17_unrestricted_q9_full_exclusion.md. Same separate mass <=2331, H1..H5 equality, observer/squared-17 bridge and cancellation, unrestricted maximum prime and H0. Apply the proven two-atom quotient construction and exact signed multiplicity reconstruction from 368295cbb170cb7f01ecc0975091a6cba733ff85 to the two further splits. For q=0 the positive roster is empty, and the same low recursion enumerates all residual multisets; entry assertion alone is extended from qa>=1 to qa>=0. Both independent DP reduced counts match the enumeration.

Actual sources: for (0,8) b6d67699a6c2e959390856db7aa814d8b24ae722:research_notes/portable_direct/2026-11-29_driver_t6_p17_two_atom_quotient_join_q0.cpp, blob 07433924c0955d520b7217151be9cbc1b957612a, local SHA256 2e649215f091969923fd39c635e4cf0972d44743867d2d565e42971902ab5ed7; for (1,7) d1e89c97c09b7afeffbc10a86f8ed14032fbdd53:research_notes/portable_direct/2026-11-29_driver_t6_p17_two_atom_quotient_join.cpp, blob e1b28d0e0ec970856c0d39cbff279c8f65ce2654. Each compiled g++ -O3 -std=c++17 with assertions enabled and executed under /usr/bin/time -f 'elapsed=%e maxrss=%M', exit 0.
```
qa=0 qb=8 rostersA=1 rostersB=1 reducedA=191645964 reducedB=1 projection_pairs=6 signed_bounds=0 budget_pass=0 exact_hits=0 fullA=18349394075 fullB=1
elapsed=12.05 maxrss=96000
qa=1 qb=7 rostersA=16 rostersB=8697 reducedA=462001557 reducedB=35580 projection_pairs=683924 signed_bounds=2 budget_pass=0 exact_hits=0 fullA=34086191006 fullB=204322
elapsed=30.12 maxrss=97024
```
Thus both splits and their reversals are excluded; Q<=8 remains, and Q8 splits (2,6),(3,5),(4,4) are OPEN. For equal split (4,4), the existing unequal-side join must not mistake identical multiset self-matches for counterexamples; use cancellation-normalized disjointness or a proven injectivity test retaining exact identities. Global T6=2332 remains OPEN. These two later results are not yet in the pending pass5 request (its scope is complete Q9).
