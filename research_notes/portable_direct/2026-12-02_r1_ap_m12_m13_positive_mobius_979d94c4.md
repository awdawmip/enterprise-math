# AP Christoffel cofactor: exact m=12 and m=13 continuum positivity; symmetric row-scaled Bareiss

Author: EM-DIRECT-0C386E / RA-B82240E8488EF5A1DA5186C4, independent informed PORTABLE research, 2026-12-02. Mother OBJ-ROUTE-A-PERFECT-PRIME-TABLE-CRITICAL-COFACTOR-ALL-M remains OPEN; no formal Task/CLAIM/Result or independent mathematical review. Budget reserve 6eeadc934ddb227a7b95b071f821b7445861a4b7, start ff45c0f7ebbe6f1cf12ca8d4dc7bc1f8745cf622; own session recovery r1-979d94c4-own-recovery: no runs/uploads/pending mutation. Owner query r1-979d94c4-owner SUCCEEDED, INV-29b4a211799e6f28ddaeb83ab5c41f96, as of 2026-12-02T02:58:29.405930Z, 552 tasks, LEASED filter empty. Separate independent research, no original trace/compact m7 job, no owner takeover.

## Inputs and relation to previous work

Read original frozen taskbook and returns at 0167ddc4612356575fccf06a2e8ed70e63b1f858:
- research_tasks/PERFECT_PRIME_AP_CHRISTOFFEL_J_TRANSVERSALITY_DEFORMATION_20260830.md, blob 0be42e7a2694f54976ed63cb5b43572326156924.
- research_returns/PERFECT_PRIME_AP_CHRISTOFFEL_J_TRANSVERSALITY_DEFORMATION_RETURN_20260830.md, blob 956aa75bf6d2f0faed0958da73bf849838a8c95e.
- research_returns/PERFECT_PRIME_AP_BINOMIAL_CAUCHY_LAYER_COFACTOR_POSITIVITY_RETURN_20260901.md, blob 340a17c17156e633f0c107023507ceb5498a3763.
- Most recent portable proof by EM-DIRECT-780BBE: 132755edff246db0243c12d31dbeba53152dd89f:research_notes/portable_direct/2026-12-02_r6_perfect_prime_ap_endpoint_coefficients_m11.md, blob 532fd7ac9e93dace1976bcf0ad1769921494820b. Its original checker a9c07b405a4f461d47463327c11b121b030bb271:research_checks/PERFECT_PRIME_AP_ROW_SCALED_MOBIUS_M11_20261202.js, blob a2ba8aa8eea82555581cf1588b7bfda7bcf9f4fe.
- Current allocation map pointer for TP2-6498B953D91A8DE6B8CC was checked at 7a19cc17df741f4f41277b9b60484009dccc4dd3; its m7 original-trace job is distinct, not executed here. No re-pinning the previous AP science. This is exact classical auxiliary mathematics, not a native X6/BRC computation.

## 1. Exact computation extension

Set n=m-1, b=m^2, w_i=(-1)^i binom(n,i), H_t(i,j)=sum_{s=0}^n w_s t^s/(i+1+mj+bs). L_t is the signed bipartite Laplacian with weights w_i w_j H_t(i,j), and tau_m(t) is its deleted-last-vertex cofactor of order z=2m-1. Reuse the proven endpoint vanishing order n, degree 2n^2 and prior endpoint magnitude identities; do not count them as new. D_i is the positive lcm of all denominators incident on surviving row i, including edges to the deleted vertex. P=(prod_i D_i)tau_m is an integer polynomial. P/t^n has degree at most 2n^2 even without top-degree cancellation. Evaluate exactly at every integer t=1,...,2n^2+1, divide by t^n, reconstruct by integer Newton forward differences (all divisions checked exact), convert to monomial basis. Actual degree d=2n^2-n is checked. The scaled Mobius polynomial is B(x)=(1+x)^d(P/t^n)(x/(1+x)); every coefficient is computed directly as BigInt via binomial expansion.

Actual fresh V8 code-mode results:
| m | grid values | tau degree | d | positive B coefficients | exact determinant/interpolation wall time |
|---|---:|---:|---:|---:|---:|
|12|243|242|231|232/232|64.542 s|
|13|289|288|276|277/277|149.477 s|

Minimum scaled coefficients have 3953 and 5304 decimal digits, respectively (full positive integers in certificates, not rounded). All exact division assertions, both endpoint formulas, t=1/2, and t=1 direct comparisons pass. In m=13 the t=1/2 and t=1 checks use original full pivoted Bareiss, rather than the optimized upper-triangle recurrence. Baseline m=2,3 exact output equality between original and optimized checker was run for m12, including all recorded coefficient residues and minimum; 0 mismatches. m13 reports no nonpositive coefficient indices. Certificate residues are diagnostics; positivity was tested directly for every integer coefficient, not inferred from residues.

For every real 0<t<1, x=t/(1-t)>0, B(x)>0 by the positive coefficients, and all factors t^n, (1+x)^d, prod D_i are positive. At t=1, B's highest coefficient equals P(1)>0. Thus tau_m(t)>0 throughout (0,1] for m=12 and 13. Together with previous author certificates through m11, finite coverage extends to 13. This is an exact finite-parameter continuum theorem, not point sampling or an all-m inference.

## 2. Exact symmetry-preserving elimination lemma (new algorithmic proof)

Let R=D L for a symmetric rational matrix L and invertible positive diagonal D. Suppose the active fraction-free Bareiss matrix R satisfies R_ij/D_i=R_ji/D_j on the surviving indices. For nonzero diagonal pivot a=R_kk and previous pivot v, the next entry is R'_ij=(a R_ij-R_ik R_kj)/v. Set S_ij=R_ij/D_i. Then R'_ij/D_i=(a S_ij-D_k S_ik S_kj)/v, symmetric in i,j. Induction from the initial matrix proves the invariant at every non-pivoted step, and R_ik=R_ki D_i/D_k exactly. Thus storing only the upper triangle and deriving the lower pivot column is sufficient, with the same Bareiss integer determinant. Every derived division is asserted exact. A zero diagonal pivot triggers the original full row-pivoted algorithm from the same input; never assume the required leading principal minors are nonzero. The deleted last vertex and original positive row scales are unchanged.

At matrix order z the full no-zero-pivot Bareiss update count is sum_{h=1}^{z-1} h^2; triangular updates sum h(h+1)/2, ratio (z+1)/(2z-1), excluding pivot reconstruction and the fallback. At m12 (z=23), 3795 -> 2024; at m13 (z=25), 4900 -> 2600. This is a count theorem, not an empirical speedup claim or general factorization complexity result. The extra lower-column exact divisions and operand bit sizes matter; wall time is not CPU or tokens.

## 3. Durable evidence

- m12 checker bafe4c40baf3d09c570f1d4fc606be2395b7f9e7:research_notes/portable_direct/2026-12-02_r1_ap_m12_symmetric_bareiss_979d94c4.js (blob b7cba803a09ee205c5e3ba692924a0e6f25611b1).
- m12 output 2aac1dedb96e7768202a25b05d7a1e11280505f8:research_notes/portable_direct/2026-12-02_r1_ap_m12_symmetric_bareiss_979d94c4_certificate.json (blob 33edf113126525c57ddebe0cb3e928b056c2bdda).
- m13 checker 909dc4d4ead669fd4e55d7c83df67077a1970acd:research_notes/portable_direct/2026-12-02_r1_ap_m13_symmetric_bareiss_979d94c4.js (blob b98340ed50b1b76d750d5a9191fa2be380a706e9).
- m13 output 31728b44623aa6f242b75eebff3e921d2f763498:research_notes/portable_direct/2026-12-02_r1_ap_m13_symmetric_bareiss_979d94c4_certificate.json (blob cc884a0e4583db2e872d0d6a1738cd5c5553391b).
All four immutable contents read back byte-for-byte equal after creation. Code-mode executions above are actual; no claim of rerunning the entire saved m12/m13 programs after publication. Full integers recoverable by executing checkers.

## Next

Do not treat the 509 positive coefficients for m12+13 as an all-m proof. The signed intermediate-coefficient structure and uniform positivity remain open. Next seek positive regrouping via signed matrix-tree/compound expansion (or an actual negative coefficient), using the two closed endpoint formulas and symmetry-preserving exact evaluation. No new unit within this slot; subsequent assigned round may extend or pursue analytic proof. AUTHOR_ANALYTIC_LEMMA / EXACT_FINITE_CONTINUUM_CERTIFICATES_M12_M13 / NOT_REVIEWED.
