# Root author check: actual smooth diagonal transfer

Date: 2026-12-05, Asia/Hong_Kong. Author: root / EM-DIRECT-E7559A.
This is an author-team mathematical check, not an independent Formal Review.

The final checked proof is
`diagonal/ROUGH_SQUARE_MEAN_AND_RETAINED_DIAGONAL.md`, SHA256
`946b73e1b00b1cea8d021a78e80f578a14f363a2af38f07c93f7a42b4aa51bfc`.
The final finite period certificate is
`2375a9c843f63e6971671426ec167794bc579fcf491bc6ffd05daf08a32ee6c1`.

## Scope actually read and checked

The root read the complete final proof and the load-bearing ranges in Hooley's
author paper, section 3, equations (26)–(55), as well as Walker's section 3
correction of the Euler factors. The check used the unconditional inner estimate;
Walker's RH-conditional stronger proposition is not an input.

1. The Ramanujan coefficient identity yields the exact period square mean only
   after the common wheel factors are combined. The disjoint good/bad indicators
   imply `h_R=M_W(R)+b_W(R)` with a nonnegative bad square mean. The single-prime
   annulus and nonnegative union bound have the stated factors `1/p`.
2. The harmonic convolution for `f_W` has the modified local coefficient `-1/p`
   at primes dividing W. Its weighted absolute mass controls both finite
   harmonic error and the completed tail, uniformly in W. The double divisor
   sum costs `1/P_W`, giving the full error in (3.5). Fixed-W limits were not
   substituted for the growing-W estimate.
3. The inner Dirichlet series is initially absolutely valid for real part above
   1; the Euler factors then give analytic continuation. The odd factors are
   inverses and prime 2 is treated separately. Their dependence on any integer
   k is bounded by `s(k)`, including the case `k>x` needed by the argument.
4. In the restricted quadratic form the inner parameter is `rho*v*W`; the
   outer v is not silently required to be coprime to W. Its mean estimate gives
   `s(W)^2` for the quadratic form. The extra restricted zeta factor gives the
   third power in the actual source estimate.
5. The low-frequency bound keeps `R^beta/beta` and both Perron truncation fees.
   The high-frequency estimate uses the absolute divisor quadratic form,
   `R^(2 beta) log^5(eR)`, rather than extending the zero-free estimate beyond
   its proved height.
6. The original squared kernel vanishes with its first derivative at the two
   outer endpoints. Its inner derivative jump has magnitude 6. Two integrations
   by parts give the stated usable Mellin bound `4096/(1+t^2)`. Together with
   the zeta growth bound for `|t|>=2`, this pays the tail `T^(-7/8)` and the
   horizontal contour edges.
7. The low-frequency exponent is negative for every fixed `r_0<1`; choosing A
   sufficiently large also pays the high-frequency exponent. Constants remain
   uniform in R and W when the explicit `s(W)^3` factor is retained. The
   elementary split at `max(2,log W)` then absorbs any fixed polynomial W.
8. Integration over the original real window gives `d b_W(R)` for the bad
   diagonal. Subtracting this from the full actual diagonal retains the correct
   sign and the constant `(3/2) I log(2)^2`; it does not replace an interval
   mean by an unproved period mean.
9. The uniform period error tends to zero under `R asymp X^r`, `W<=X^w`,
   `w<r`. The complete paid region `r>=1/2`, `0<=w<=r`, `5r+3w<4` has that
   strict separation. Combining the actual diagonal with the already proved
   bad-block energy gives `C_bad=-d b_infinity(W)+o(1)`.
10. The ultimate negative sign requires a wheel eventually containing 2. It
    concerns the continuous bad-block off-diagonal only. The remaining actual
    good-source correlation, mixed term, and a discrete diagonal analogue are
    not asserted to have been bounded by this proof.

The sampling author separately checked the uniform dispersion and the final
signed corollary, with the final proof hash bound in its own record. The root's
unified replay regenerated all three finite certificates byte exactly and bound
11 shared coefficient/period rows. Those finite checks do not numerically
certify the zero-free constants or a finite onset for the asymptotic theorem.

Result: the checked analytic chain is accepted at author-team proof scope.
No new formal Result, independent Review, or extension of the finite positivity
endpoint is claimed.
