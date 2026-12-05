# Scoped author check: full semiprime entropy and two-term expansion

Checker: joint_residual author branch. Date:2026-12-05.
This is an author-team mathematical check, not a formal independent Review.

## Actual file and scope read

File: research_round21/FULL_SEMIPRIME_ENTROPY_AND_SIGNED_BLOCKS.md.
Initial reviewed SHA256:
94f7133a8a8ce883a96d2855076cc3b2d84e10329736b8f2a1e4356768ee9d6c.
The whole file was read. Main review scope is §§3--5, including the full
two-term formula(4.7), then §§6--7 mixed constants and integer transfer.
The root's finite R17 sample execution is not independently rerun here.

## Mathematical checks

1. The squarefree positive-mass split(3.1) is exact. Removing p-multiples from
   (R/p,R] gives the actual interval mass(3.2). Its removed mass is exactly
   [h_(R/p)^(p)-h_(R/p²)^(p)]/(p-1), bounded by the unrestricted interval
   mass. Uniform h_y expansion gives O((log p+1)/p), including R/p²<1.
   Thus(3.4) retains the important log p numerator at the small-factor end.

2. In the q<=R region, only divisors1,p,q survive. The intended(3.6)
   follows with additive errors (R/q)^(-1/4), (R/p)^(-1/4), R^(-1/4),
   L/p and L/q. The constant is -c_S, with the sign shown in the file.

3. For actual larger-prime q summation, q>=sqrt(aX). Replacement weights
   have BV norm O_f(L); the author PNT error sums to at most a constant
   times X times polynomial logarithms times exp(-c sqrt L), since
   sum_(p<=sqrt(bX))1/p=O(log L). It is o(X/L^m) for every fixed m.
   Conditions q>=p, q>R or q<=R only introduce finitely many cutoffs per p.

4. The coprimality expense(4.1) is O(X/(Lz))=O(X/L²): partial summation of
   theta(t)<<t gives sum_(p>z)(log p+1)/p²<<1/z. The q>R h-tail has
   R/p>>X^(1/3) uniformly and is negligible at this scale.

5. At the q=R cutoff face, sum_(p>=aX/R)p^(-5/4)
   <<(X/R)^(-1/4)/L. Combined with X/L*(X/R)^(1/4), this gives precisely
   O(X/L²) in(4.2). No pointwise vanishing is assumed for (q/R)^(1/4).
   The other q<=R tails have R/p>>X^(1/6); the mutual-primality corrections
   have p>>X^(1/3). They are smaller than X/L² after full summation.

6. Changing variables from q to u=pq/X supplies the factor
   X/[p log(Y/p)] in(4.3). With p<=q, the actual p ranges are
   z<p<Y/R and Y/R<=p<=sqrt Y. Each distinct semiprime is counted once.
   Squares and exact large cutoffs have their stated smaller expenses.

7. In(4.4), the lower Stieltjes endpoint uses P(log z) with the <= convention,
   hence excludes p=z exactly when z is prime. The constant -c_S cancels
   between boundary and integral. The error is dominated by
   epsilon(log z)/(ell-log z)=O(1/[L(log z)^2]); the integral remainder is
   O(1/[L² log z]), and the high boundary is O(L^(-3)).
   At the upper cutoff p=Y/R, changing strictness costs a fixed negative
   power of X and is absorbed. The epsilon bound requires sufficiently large
   X so log z>=30, which is consistent with this asymptotic theorem.

8. In(4.5), integrating dP(v) against 1/[v(ell-v)] gives the stated
   1/ell log[s_R/(ell-s_R)]. Endpoint errors are O(L^(-4)); the derivative
   term has the same or smaller order. Multiplication by O(L) is harmless
   in the final error allowance.

9. Let a=s_R/ell. The two density contributions combine exactly as
   H(a)+log(1-log z/ell)-(c_S/ell)log[a/(1-a)]. Since H'(r)=-log2 and
   a=r-r log u/L+O(L^(-2)+X^(-r)/L), the coefficient in(4.7) is
   +r log2 log u-log z-c_S log2. The displayed error is o(X/L), including
   all source and PNT expenses above. The two-term theorem is supported;
   reducing it to the leading entropy term is not necessary.

10. The exact kernel moments give(5.4) with correction
    -(2s log z+s p1(t))/L. Subtracting P and A2 from F gives(5.5), whose
    correction is +(2s log z+(s-1)p1(t))/L. The wheel terms cancel exactly.

11. The three amplitudes are 2s*(-1/3,h,1/3-h). Multiplication by
    integral chi=3/4 gives the Gram coefficient3s² v_i v_j. Thus
    M_(p,2)=-2s²hX and M_(p,>=3)=2s²(h-1/3)X, with the stated errors.
    Their sum matches the previous complete pc block. Positive parts of
    all pair terms dominate any signed subsum, so the new linear lower
    bound for the pc positive budget follows without assuming each
    >=3-factor coefficient negative.

12. The three groups are actual source subsets with square sums O(XL),
    so the existing positive-window transfer gives O(L/X). For the
    half-prime group, eventual coefficient nonnegativity and the BV
    indicator application yield absolute source mass O(X), improving the
    P,A2 transfer to O(1/X). A square p²>R uses the same exact interval
    expression h_R^(p)-h_(R/p)^(p)>=0, so it is included in this assertion.

## Required text repairs found

The initial file omitted three additive plus signs:

- In(3.6), between R^(-1/4) and L/p, making two intended additive errors
  appear multiplied.
- Before the O(...) term in each of(5.4) and(5.5).

The checker also requested an explicit §7 sentence extending the exact
nonnegative interval formula to square sources p²>R. Its algebra was checked
as in item12 above; the original displayed lemma(3.2) named q>R.

Initial disposition: TWO_TERM_MATHEMATICS_PASS; MANUSCRIPT_REPAIRS_PENDING.
The root was sent all four specific repairs. This check added no numerical
execution and did not repeat old certificate programs.

## Final affected-line readback

The root corrected all three displayed plus signs and added the square-source
identity in §7. The checker then read the affected actual lines in(3.6),
(5.4),(5.5), and §7, and computed the final reviewed file hash:

e72e6584df2d0e2f826a23405175a394e4edb12bfc808c57d5e4bc9638b85aad.

Final disposition: PASS for the stated two-term theorem, mixed-block constants,
source signs and integer transfer at this revision. The prior full semantic
review remains valid for unchanged sections; no redundant numerical execution
or new G/prime/zero query was added. This remains an author-team check only.
