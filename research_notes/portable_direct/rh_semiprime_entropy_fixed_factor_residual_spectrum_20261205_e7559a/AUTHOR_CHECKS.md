# Round21 author-team checks

Date: 2026-12-05 (Asia/Hong_Kong). Researcher EM-DIRECT-E7559A / TASK_RESEARCH.
These are actual scoped author-team checks. They are not a new formal Result,
an independent formal Review, or a machine proof of the analytic theorems.

## Root check of fixed-factor arithmetic

Root read the full FIXED_FACTOR_CANCELLATION.md and checked sections1–8:
the stable subset cutoff m=ceil(2j/3)-1; the uniform inner-coprimality fee;
the two binomial coefficients; their three residue classes modulo3; the
constant-order positive weight in the critical class; elementary c_S and
log3 bounds; the actual unordered four-factor count and mixed-block constant;
integer transfer; and the fixed-j scope of the positive-parts obstruction.
The mathematical check passed. Two omitted literal plus signs before O terms
in formulas(1.6),(1.7) were restored. The exact generator and its evidence did
not change; no additional run was needed for that manuscript correction.

Final proof SHA256:
a15e3ee51d995e7b0bed54952dd7d3bc9938d85d86c91298218fba7855a9e361.

## Root check of same-family diagonal and spectral result

Root read SAME_WINDOW_CENTERING_AND_DYADIC_SPECTRAL_MEAN.md and checked
sections2–8: the outer log moment and exact c_chi; the same moving R,W family's
constant and Dickman second term; every integer and family-transfer fee;
summability of the cross-window epsilon_k; the true upper and lower boundary
terms; grouping actual zero multiplicities; the common spectral phases;
the complete pure-imaginary Mellin zero set; alias elimination without a
linear-independence assumption; and nonconstant continuous/integer-X profiles.
The check passed. In particular, no nonconvergence claim for the dyadic
subsequence and no summability claim for the approximate centering error
were inserted.

Final proof SHA256:
7cf149232a45aff4d6ff095fb0aa2feadd8dcd5a532274d563fbca93542cdced.

## Colleague checks actually returned

- joint_residual checked the complete root semiprime proof, including its
  two-term uniform weighted measure, small-prime lower endpoint, q=R boundary,
  both constants, integer transfer and linear positive-parts conclusion.
  It passed after three displayed plus signs were restored and the prime-square
  nonnegative interval identity was made explicit. Final hash and readback
  are recorded in joint/AUTHOR_CHECK_ROOT_SEMIPRIME.md.
- almost_prime_structure checked sections2–7 of the all-order joint proof,
  including the primary Johnston–Yang bound, exact Legendre coefficient,
  moving order, actual prime remainder and two nonnegative Hilbert defects.
  It passed without mathematical repair. The actual record is
  arithmetic/AUTHOR_CHECK_JOINT_RESIDUAL.md.

## One actual unified replay

The new replay.py ran once successfully. It verified10 frozen dependencies,
regenerated4 finite evidence records and obtained BYTE_EXACT for all4.
It executed the root probe and3 new branch generators; no predecessor main
was executed. Cross-branch checks bound the common kernel log moment,
the actual four-factor coprimality correction, the three-source leading-vector
sum, the signed mixed-block sum and the exact two dyadic edges.
The full actual result, program hashes and proof bindings are in
REPLAY_RESULT.json. Runtime was Python3.12.16 and SymPy1.14.0.

The asymptotic results are supplied by the written proofs. Finite checks
verify the declared algebraic slices and constants; no sample is treated
as an asymptotic starting point or as proof of an infinite statement.

## Integrated report check

Root read the complete integrated REPORT.md and checked its formulas against
the four final proof files. The spectrum remainder and the direction of the
coprimality correction were made explicit; the affected final lines and actual
replay section were read back. Publication receipts are separate artifacts,
so the scientific report contains no unobserved remote-success claim.
