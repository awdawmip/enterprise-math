# T6 p17 Q8 split (3,5): complete exact exclusion

Progress event dvr-20261129-2300-p17-q8-split35-complete. Continuing own Driver shared informed context; no Task claim, no independent decisive review. Preserve original contributors and earlier accepted evidence.

## Proposition and scope

Under the established exact observer bridge and exclusion of denominations divisible by 17^2 after cancellation, two side exponent masses at most 2331 and equality of H1,...,H5 imply that their once-17 signatures agree modulo 17^k in each coordinate k=1,...,5. No maximum-prime restriction or H0 equality is used. Write q(U)=sum floor(a/17) for once-17 atoms d=17a with 17 not dividing a, weight 17a-1. No such pair of multisets with (qA,qB)=(3,5) exists, nor (5,3) by interchange.

The exact signed two-atom quotient method is as established in 368295cbb170cb7f01ecc0975091a6cba733ff85 and the split26 proof f1f1de17eaa88d46d350e432c84e4317f2cbc326. Remove a=1,2 from both sides, and recover signed counts x,y from coordinates 4,5 modulo 17^4. Invertibility of 2^-5-2^-4 mod17 makes recovery unique inside |x|<=floor(2331/16), |y|<=floor(2331/33); cancellation-normalized separate side weights are checked, and all five congruences are verified, including the fifth at its original modulus. The projection is additive and kills the removed atoms, so no solution can evade a projection match. Each remaining roster is uniquely enumerated in nondecreasing order; pruning w+c+289(q-h)>2331 is necessary because each unit of remaining vertical order costs at least 289 (17a-1>=289 floor(a/17) for nonmultiple a). Each roster's low-atom subdomain is counted by independent unbounded knapsack prefix DP. Whole q5 reduced index is checked against integer DP in each run. The q3 full reduced count from the prior complete DP is 364778450. Disjoint, adjacent intervals cover all 1088 q3 positive rosters, with every local count independently asserted; their sum equals the full reduced count. All congruence hits zero. Previous timed-out invocation contributes no evidence.

## Exact executed source and ledger

Source fca3dd6ada272fe2db2ee02659e228e0fe749220:research_notes/portable_direct/2026-11-29_driver_t6_p17_q8_split35_interval.cpp. Local git hash-object 5bd3adab566024467d7c39d76b247fccd23dda38 and SHA256 c5f26f268d6b868d051d33da866a689175be18c7ad0c2162ffdf28b88b0f3807 exactly match prior source evidence. g++ -O3 -std=c++17, assertions enabled. Complete right reduced count 27016827, full left 15553612455, full right 549942180. Each row is a completed invocation; the first is preserved prior evidence, not rerun. Columns: start, stop, reducedA, projection_pairs, signed_bounds, budget_pass; exact_hits=0 in every row.

```
0 32 30247833 33746603 239 0
32 128 37924092 42327475 46 0
128 384 112348088 125855815 709 0
384 640 79803398 89605621 653 20
640 896 50239660 56314866 239 0
896 1088 54215379 60775813 704 0
TOTAL 364778450 408626193 2590 20
```

Earlier exact readbacks: [0,32) 79dfc412c033004bbc68286934b33e0c0510e51d; [32,128) 8a407207acbfc63af36fb330762fc917f96191f8; [128,640) 42015438ee9724a97585327d4655ef28d82753d0.

Final two actual invocations:
```
qa=3 qb=5 rostersA=1088 rostersB=30040 interval=[640,896) selected=256 expected=50239660 reducedA=50239660 reducedB=27016827 projection_pairs=56314866 signed_bounds=239 budget_pass=0 exact_hits=0 fullA=15553612455 fullB=549942180
elapsed=12.80 maxrss=834944 exit=0
qa=3 qb=5 rostersA=1088 rostersB=30040 interval=[896,1088) selected=192 expected=54215379 reducedA=54215379 reducedB=27016827 projection_pairs=60775813 signed_bounds=704 budget_pass=0 exact_hits=0 fullA=15553612455 fullB=549942180
elapsed=13.82 maxrss=834944 exit=0
```

The 20 budget survivors in [384,640) fail the full congruences. No actual equality survives. This proves the entire (3,5) split exclusion; it does not prove Q<=7. Q<=8 remains, with only (4,4) open at Q=8. Equal split needs explicit nontrivial disjoint-support handling; self matches are not counterexamples. H0 and lower-prime completion, independent review, and global T6=2332 remain open. No formal acceptance.
