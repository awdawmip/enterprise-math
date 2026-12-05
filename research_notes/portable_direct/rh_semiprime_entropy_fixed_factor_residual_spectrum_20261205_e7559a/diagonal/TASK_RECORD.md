# Round21 diagonal normalization task record

Date: 2026-12-05, Asia/Hong_Kong. Author branch: diagonal_normalization.
Scope: the same positive window, the actual R=floor(X^(2/3)), W=primorial(log X/60)
family, and the fixed original kernel and scalar observer. Frozen Round20 Source
97615c4bf1bcb59e2fd971c5eac726e1f0537b0c. No remote writes by this branch.

## Task-representative prediction before execution

Let psi(t)=1 on t<=1, psi(t)=2t^3-9t^2+12t-4 on [1,2], and zero afterwards.
Let chi(t)=psi(t)-psi(2t), supported on [1/2,2]. Predict exactly:

- integral chi(t)/t dt = log 2;
- integral chi(t) log(t)/t dt = (19/6)log 2-(9/2)log^2 2;
- hence the diagonal's own positive-window constant c_chi equals
  (12-16log 2)log 2 [19/6-(7/2)log 2].

Acceptance: generate both chi polynomial pieces from their original psi definition,
integrate them directly with exact symbolic arithmetic, and simplify the exact
difference from the predeclared expressions. The logarithmic moment is a new
task-relevant slice; it does not rerun an old source experiment or certify an
infinite-parameter theorem by itself. The previous source-energy and Dickman
proofs are reused at their already checked scope.

## Scope and initial source reads

Read Round20 diagonal/DICKMAN_SECOND_ORDER_AND_TRUE_SOURCE_CONSTANTS.md and
sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md; Round19
INTEGER_DIAGONALS_AND_ORIGINAL_CORRELATIONS.md and
arithmetic/POSITIVE_WINDOW_CORRELATION_CRITERION.md; Round18
diagonal/ROUGH_SQUARE_MEAN_AND_RETAINED_DIAGONAL.md.
An initial filename assumed the integer diagonal paper lived in sampling;
that read returned file-not-found and was corrected using the actual file list.
No scientific execution occurred during that path correction.

## Observed probe and main generation

The predeclared moment probe passed on its first execution. It used exactly four
symbolic definite integrals and wrote minimal_moment_probe.json.
The sole saved generator diagonal_moments.py then ran once, also passing.
It reuses the same moment problem and adds the exact rational Mellin identity
and a single genuine auxiliary source Omega(3)-2Omega(15) for the new cross-window
endpoint identity. Main output: diagonal_window_certificate.json.

Per main generation: four symbolic definite integrals, 32 rational kernel calls,
16 auxiliary squared observations, and 16 dyadic partition checks.
Before root integration, actual branch totals are eight symbolic definite
integrals and one set of those auxiliary rational observations.
Original G queries, prime-prefix sieves, certified prime logarithms,
zero queries, old Dickman integrals, and old main executions are all zero.

## Dependency discovery and exact novelty scope

The frozen Nov30 PRIME_SQUARE_BIAS_AND_SIGN_CRITERION.md §4.1 already proves
the RH positive cumulative energy coefficient and finite negative tail.
After actually reading that source, this branch explicitly reused it and told
root not to report it as a new theorem. The new contribution is the exact
same-window centering, summed moving-source correction, true centered
non-diagonal profile/mean, and complete imaginary-axis zero set of the
particular positive outer window. The stored constant certificate is read,
not regenerated, to show that at least one actual zero frequency survives
this outer window under RH.

## Verification boundary

The full infinite-parameter propositions are established by the written proof.
Finite exact checks support the new polynomial/logarithmic moment and endpoint
identities only. No finite start for the asymptotic formulas is certified.
All author review requests are separate from formal independent Review.

## Received root author check and freeze

Root actually read §§2–8 and reported PASS on the specific new formulas,
fees, endpoints, RH frequency grouping, exact Mellin zero set, alias removal,
and nonconstant continuous/integer-X profile. The main proof remains SHA256
7cf149232a45aff4d6ff095fb0aa2feadd8dcd5a532274d563fbca93542cdced.
No additional calculation or spectral extension was performed after that check.
The branch is frozen for one root unified replay and publication integration.
