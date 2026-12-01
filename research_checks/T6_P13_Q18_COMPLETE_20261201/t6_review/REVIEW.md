# Independent review of the reconstructed Q18 (9,9) join

Science pin: `d84bd940cfb093cdc60e569f15cad58772a51dca`.
Scope: exact integer auxiliary side-signature model; no native experiment and no new mother-problem exclusion claim.

## Enumeration and continuation order

Every base word is a nondecreasing multiset of integers `4 <= b <= 179`, with `13` not dividing `b`.  Define `q(b)=floor(b/13)` and `w(b)=13*(b mod 13)-1`.  A Q9 base word satisfies `sum q(b)=9` and `sum w(b)<=810`.  Its actual mass is `1521+sum w(b)`; its remaining free-fiber budget is `810-sum w(b)`.

Rank order is the ordinary lexicographic order of the sorted words, with a word preceding each of its proper extensions.  The DFS implements this by emitting when the remaining q is zero before visiting any children; atoms are traversed in increasing b.  Removing b=1,2,3 is essential to this rank universe.

An independent coefficient DP for

`product_(b>=4,13∤b) (1-X^q(b)Y^w(b))^-1`

gave the following totals, summing exact reduced-mass coefficients within the respective budgets:

| q | reduced budget | base words |
|---:|---:|---:|
| 8 | 979 | 1,615,733,203 |
| 9 | 810 | 701,567,521 |
| 10 | 641 | 186,722,182 |

The current continuation convention is `rank_L < rank_R`.  Therefore a right interval `[lo,hi)` covers exactly `sum(r for r in range(lo,hi))=(hi-lo)*(lo+hi-1)/2` unordered distinct pairs.  The opposite convention is mathematically equivalent for a full join, but it cannot replace this convention midway through a right-ranked continuation without changing interval coverage.  The reconstructed left walker restricts ranks to `[0,hi-1)`, carries the exact subtree rank into parallel jobs, and uses the strict threshold `rank_L+1` in the sorted right-key search.  These choices are consistent.

## Exact free-fiber criterion

Let `f_j=(j^(-k) mod 13^k)_(k=1..6)`, for j=1,2,3, and let `L=13^4=28561`.  The matrix having rows k=4,5,6 and columns j=1,2,3, reduced modulo L, is invertible.  Its inverse is

```
14281  14278      3
28497    256  28369
14645  13187    729
```

For a raw side signature S, let x(S) be the inverse-matrix solution from its last three components, with each coordinate in `[0,L)`.  Its first three invariant components are `h_k=S_k-sum_j x_j f_(j,k) mod 13^k`.  The remaining high residues give `z5=(S5-sum x_j f_(j,5) mod 13^5)/L` and `z6=(S6-sum x_j f_(j,6) mod 13^6)/L`.

The atom-level normalization replaces only the first three components by h and keeps the last three raw components.  It is additive, so summing normalized atoms gives the correct normalized signature.  Do not normalize this accumulated signature a second time.

For left/right base words, a budget-feasible free-fiber match exists if and only if there is an epsilon vector in `{-1,0,1}^3` such that

1. `h_L=h_R`;
2. `z5_L=z5_R+sum epsilon_j*f_(j,5) mod 13`;
3. `z6_L=z6_R+sum epsilon_j*f_(j,6) mod 169`;
4. `delta_j=x_Rj-x_Lj-L*epsilon_j` obeys `sum fw_j*max(delta_j,0)<=rem_L` and `sum fw_j*max(-delta_j,0)<=rem_R`, where `fw=(12,25,38)`.

Indeed, the completed side equation is `S_L+sum positive(delta_j)*f_j = S_R+sum negative(-delta_j)*f_j`.  The fourth-component equation determines delta modulo L.  All budget-feasible delta coordinates have absolute values at most 67,32,21 respectively, far below L/2, so this lift is unique.  Dividing the fifth and sixth residual equations by L gives the two z equations above; the h equations give the first three congruences.

The right-row epsilon prefilter is complete:

- epsilon=0 is always permitted for preliminary indexing;
- epsilon=-1 can be feasible only when `x_Rj < floor(810/fw_j)`, with thresholds 67,32,21; the strict inequality is correct since the least possible positive delta is `x_Rj+1`;
- epsilon=+1 can be feasible only when `x_Rj+floor(rem_R/fw_j)>=L`; equality is feasible and must be included.

The old (10,8) kernel used left budget 641 in the epsilon=-1 condition.  The reconstructed Q9 kernel correctly changes that bound to 810.  Keeping the old literal would omit valid carry cases.

## Direct versus packed assumptions

The direct predicate first compares h, solves the last-three-component difference modulo L, selects the centered lift, checks both budgets, then verifies the fifth/sixth congruences explicitly.  Its use of the low-three-component key assumes atom-level normalization has already been performed.

The packed predicate replaces the explicit high-congruence check with an exact full key, together with the recorded epsilon.  Its key is `h*2197+z5+13*z6`, where `0<=h<13^6`, `0<=z5<13`, `0<=z6<169`; this encoding is injective.  The packed predicate is therefore equivalent to direct under the stated coordinate and budget bounds.  A truncated checksum would not be a valid replacement.

The inherited bit allocation is safe for Q9: x uses 15 bits per coordinate, remainder uses 10 bits (`810<1024`), epsilon uses 2 bits, and all Q9 ranks fit 30 bits (`701567521<2^30`).  The combined key needs at most 34 bits, so `(key<<30)|rank` fits uint64.  The remainder layout would need changing for lower-q budgets exceeding 1023; no such extension is used here.

## Diagonal, shared terms, and result scope

Equal base words admit only delta=0 within these budgets, hence only the trivial completed equality.  Strict `rank_L<rank_R` removes this entire diagonal without losing nontrivial matches.

Distinct base words can still contain common b values.  Any emitted MATCH must be unranked, completed with the positive/negative free multiplicities, and cancellation-normalized before reporting a disjoint upper-valuation witness.  Cancelling a common positive-q term lowers the total Q by twice its q; common q=0 terms lower mass but do not change Q.  The code's VALID count is a budget-feasible modular candidate count until this check is performed.  Searching a superset containing shared terms is sound for a zero-result exclusion; it does not certify the status of a positive hit.

Even a genuine disjoint modular witness is only necessary for the mother objective.  H0 and full rational/lower-valuation completion are additional conditions.

## Verification actually performed

`verify_q9_fiber.py` completed with PASS: the three full coefficient-DP counts above; 113 small-universe rank/unrank words; 2,000 normalization-additivity checks; 2,000 constructed genuine matches; 6,000 arbitrary direct/packed comparisons; 54 carry-boundary tests; and 405 packing-extremum round trips.

`check_kernel_samples.py` called the reconstructed kernel only in `--sample` mode at ranks 0, 1, 112, 1,000,000, 464,999,999, 465,000,000, 465,000,001, 701,567,519 and 701,567,520.  Independent calculations matched every rank, base word, remaining mass, raw six-component signature, normalized signature, fiber coordinate and full key.  The current C++ source's rank/carry logic was read directly; no completeness defect was found.

No production search interval was executed by this review.  Historical `[0,465000000)` results were not replayed or independently certified.  The reconstruction is not asserted byte-identical to the missing historical q9 kernel.  Detailed immutable-input and reconstructed-source hashes are in `verification.json` and `kernel_samples_verification.json`.

## Completed production-output coverage verification

After both root-agent production runs ended with COMPLETE, `verify_production_histograms.py` independently checked the full exact-mass histograms using generating-function suffix coefficients and whole-subtree rank-interval aggregation.  It did not execute either join again.

| Output | Right rank interval | Right base count | Left rank interval | Left base count |
|---|---|---:|---|---:|
| `tail_465M_470M.stdout` | `[465000000,470000000)` | 5,000,000 | `[0,469999999)` | 469,999,999 |
| `tail_470M_end.stdout` | `[470000000,701567521)` | 231,567,521 | `[0,701567520)` | 701,567,520 |

All 2,332 mass coefficients matched for each of these four histograms.  The independent DP's largest exact coefficient is 21,817,012 and largest cumulative suffix count is 701,567,521, safely within signed int64.  Both completed stdout files were byte-stable before and after verification.

The two contiguous, nonoverlapping right intervals cover 236,567,521 new base rows and 137,985,993,142,758,960 unordered distinct base pairs under `rank_L<rank_R`.  Both outputs report zero budget-feasible modular candidates.  The certificate is `production_histograms_verification.json`, SHA256 `fdbf251ad8fe3fc503e4aa4b1354fa378fa43f3ae7fbbb0249c8ce9b4ccbf674`.  This certifies current output coverage; it does not upgrade the missing historical prefix certificate.

## Full Q9 coverage after purposeful prefix evidence restoration

The root agent subsequently reran the missing historical prefix with the same verified reconstructed kernel, specifically to resolve the unavailable-original evidence gap.  This review did not rerun the joins.  It independently verified the two new prefix outputs by the exact-mass DP method and merged their certificate with the unchanged tail certificate, without repeating the tail histogram checks.

| Current prefix output | Right rank interval | Right count | Left rank interval | Left count | VALID |
|---|---|---:|---|---:|---:|
| `prefix_0_2325M.stdout` | `[0,232500000)` | 232,500,000 | `[0,232499999)` | 232,499,999 | 0 |
| `prefix_2325M_465M.stdout` | `[232500000,465000000)` | 232,500,000 | `[0,464999999)` | 464,999,999 | 0 |

All 2,332 coefficients of each of the four new histograms matched.  The current prefix certificate is `prefix_histograms_verification.json`, SHA256 `91e0b304aad449495abe66c6de74a432e30774013fb85128869ab69ff4de9087`.  The original tail certificate retains its original bytes and hash; its original verifier is preserved as `verify_production_histograms_tail_v1.py`.

The final `full_coverage_verification.json` is PASS, SHA256 `f952c7579545fb8e132cd1dda91c1a71974e856dfe0e40c298cdfe50c1b2ce66`.  Its four right intervals form exactly `[0,701567521)`, with 701,567,521 base rows and 246,098,492,910,258,960 unordered distinct base pairs.  All four production VALID counts are zero; all eight per-run mass histograms have independent coefficient verification.  Therefore the complete (9,9) auxiliary branch has no nontrivial budget-feasible free-fiber match, at current author-computation and independent-verifier strength.

The old missing prefix originals were not recovered.  The evidentiary gap is resolved by current, explicitly identified recomputation.  Other Q18 splits and the T6 mother problem remain outside this certificate's scope; there is no native-execution claim.
