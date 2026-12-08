# Author cross-check: complete triprime coefficient

Date: 2026-12-08. Checker: /root/layer_generating, same author team.
This is not an independent Review.

Read the full current arithmetic/COMPLETE_TRIPRIME_COEFFICIENT.md, with
particular attention to §3 rather than merely comparing decimal constants.

1. The \(1/6\) in the unordered simplex integral is retained. Three single
   faces and three pair faces therefore leave the factor \(1/2\) in (3.1).
2. On the truncated simplex the single faces fix one coordinate to \(r\),
   and the pair faces fix the omitted coordinate to \(1-r\). The two
   displayed one-dimensional integrals have the correct denominators.
3. Integrating \(1/[a(r-a)]\) between \(\epsilon\) and \(r-\epsilon\) gives
   \(2r^{-1}\log((r-\epsilon)/\epsilon)\). Subtracting the complementary
   face cancels the divergent \(\log\epsilon\) terms exactly, giving (3.1).
4. The written uniform convergence and two interior anchoring values
   justify passing from the truncated second derivatives to (3.2).
5. Symmetry makes the half-interval logarithmic square integral equal to
   \(\zeta(2)\). With \(c_3(0)=c_3(1/2)=0\), the derivative constant is
   exactly \(-\zeta(2)\), agreeing with the generating-function coefficient.
6. Setting \(u=(1+v)/2\) introduces the stated atanh-square integral and
   constant \(-\zeta(2)/6\); no factor 2 is missing.
7. The actual arithmetic inference fixes \(j=3\), and the \(j\ge4\) tail
   comes from exact total-source subtraction. It does not interchange
   an infinite factor-layer sum with the \(X\) limit.
8. The three source pair groups used in (5.5) are disjoint and are all
   off-diagonal. Thus their signed mixed sums can be added as a lower
   bound for the nonnegative termwise-positive budget.

The independently derived third coefficient agrees analytically, not
only numerically, with this branch's (6.2). No second execution of the
triprime certificate was needed for this proof check.
