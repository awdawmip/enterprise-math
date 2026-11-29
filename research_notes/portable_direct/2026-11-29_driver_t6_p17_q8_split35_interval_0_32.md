# T6 p17 Q8 split (3,5): certified initial interval

Progress event dvr-20261129-2200-p17-q8-split35-interval. Same hypotheses and exact quotient method as f1f1de17eaa88d46d350e432c84e4317f2cbc326:research_notes/portable_direct/2026-11-29_driver_t6_p17_q8_split26_quotient_exclusion.md. Shared informed Driver contribution; not an independent decisive review, no Task claim.

Previous full (3,5) invocation timed out without a complete count. This execution instead enumerates the first 32 positive rosters, in the deterministic nondecreasing recursive order of the existing source, zero-based half-open [0,32). The right q5 index is complete (27016827 reduced states, matches integer DP). For each selected left positive roster of weight w, the independently computed low-atom unbounded-knapsack prefix count at 2331-w is the exact number of low multisets; summing these values proves the expected count for that interval. The program asserts that exactly the selected roster count and expected reduced-state count were visited. The exact quotient join checks all candidates, signed multiplicity bounds, separate budgets, and all five congruences.

Executed source: fca3dd6ada272fe2db2ee02659e228e0fe749220:research_notes/portable_direct/2026-11-29_driver_t6_p17_q8_split35_interval.cpp; blob 5bd3adab566024467d7c39d76b247fccd23dda38, matched local Git blob; SHA256 c5f26f268d6b868d051d33da866a689175be18c7ad0c2162ffdf28b88b0f3807.
g++ -O3 -std=c++17, assertions enabled; ./q35_interval 3 5 0 32.

```
qa=3 qb=5 rostersA=1088 rostersB=30040 interval=[0,32) selected=32 expected=30247833 reducedA=30247833 reducedB=27016827 projection_pairs=33746603 signed_bounds=239 budget_pass=0 exact_hits=0 fullA=15553612455 fullB=549942180
elapsed=8.13 maxrss=834944 exit=0
```

Thus only the stated interval is excluded; (3,5) is not yet completely excluded. Next deterministic interval starts at 32; total 1088 rosters, complete reduced left domain 364778450 (previous full DP). Keep intervals disjoint and verify their union and summed counts before a whole-split theorem. Earlier timed-out run contributes no evidence. Q<=8 remains, (4,4) open, T6=2332 open. No formal acceptance or control mutation.
