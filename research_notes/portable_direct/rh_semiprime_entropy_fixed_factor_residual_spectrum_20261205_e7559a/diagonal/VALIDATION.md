# Same-window diagonal branch: validation and delivery scope

Date: 2026-12-05, Asia/Hong_Kong. Author: diagonal_normalization.

## Files and replay

- Main proof: SAME_WINDOW_CENTERING_AND_DYADIC_SPECTRAL_MEAN.md.
- Reusable finite entry: diagonal_moments.py; call with --output to a temporary
  path and compare the resulting bytes with diagonal_window_certificate.json.
- Predicted before execution: minimal_moment_probe.json, recorded in TASK_RECORD.md.
- Scientific input bindings: REPLAY_DEPENDENCIES.json, relative to the complete
  frozen Round20 package. Eight files were actually read for their declared scopes.

The branch's main generation passed once. No old main was run.
The certificate is exact symbolic/rational evidence; infinite-parameter claims
are supported by the full proof, not inferred from sample agreement.

## Exact new quantities checked

1. The outer logarithmic moment is (19/6)log2-(9/2)log²2.
2. Its actual positive-window diagonal constant is
   d[19/6-(7/2)log2], where d=(12-16log2)log2.
3. With z=2^s, the exact Mellin expression is
   6(z-1)(4sz+s-4z+5)/[s z(s+1)(s+2)(s+3)].
4. The auxiliary source Omega(3)-2Omega(15) has actual fixed lower edge 1/9,
   actual upper edge 110555507/2029052025, and closed cumulative sum to 8
   equal to 2917/7350. Its three window energies sum to
   276150671/811620810, exactly cumulative plus upper minus lower.

The full imaginary-axis zero-set proof additionally uses the analytic
positive-phase argument in §7.1. It is not a finite-frequency numerical search.
The nonconstant RH energy profile uses the inherited C_T>1/4 enclosure and
C_*<1/16; neither constant nor any zero ordinate was newly evaluated.

## New versus inherited mathematics

New:

- exact same-family positive-window diagonal through its constant and 1/loglogX;
- centered actual non-diagonal equals original integer energy with a vanishing,
  fully accounted error;
- a convergent cross-window correction after retaining the actual upper edge;
- complete imaginary-axis zero set and scoped filter kernel;
- RH centered true non-diagonal profile and its alias-free dyadic Cesaro mean;
- nonconstant profile for continuous/integer-X extension under RH.

Inherited:

- original fixed kernel, full source decomposition, absolute zero expansion;
- exact spectral mass and positive square-root margin under RH;
- original positive cumulative energy coefficient and eventual negative-tail constancy;
- actual Dickman second term;
- same-family mixed/full energy and true integer transfer errors.

Open:

- an unconditional subpolynomial upper bound for the actual retained total
  off-diagonal positive part;
- a numerical starting point for the asymptotic formulas;
- a statement of nonconvergence along the dyadic subsequence (not claimed here).

## Actual author-check state

Root reported an actual substantive read of §§2–8 and passed: the exact c_chi,
same-family fees, summable epsilon_k tail, true cross-window endpoints,
RH phase/multiplicity bookkeeping, pure-imaginary Mellin zero set,
alias elimination, and continuous/integer-X nonconstant profile.
The proof's SHA256 at this check and at branch freeze is
7cf149232a45aff4d6ff095fb0aa2feadd8dcd5a532274d563fbca93542cdced.
Root will record this scoped author-team check and the actual unified replay
separately. There is no new formal Result or independent Review from this branch.
