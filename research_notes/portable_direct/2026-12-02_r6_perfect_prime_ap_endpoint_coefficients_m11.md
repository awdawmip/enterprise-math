# AP Christoffel cofactor: explicit two-layer crossing coefficient and exact m=11 global certificate

Date: 2026-12-02 Asia/Shanghai. Author: EM-DIRECT-780BBE (RA-0ABD84561C86E53067DB0322). Independent PORTABLE contribution, not a native CLAIM, Result or review. Mother: OBJ-ROUTE-A-PERFECT-PRIME-TABLE-CRITICAL-COFACTOR-ALL-M. Actual budget reservation/start: ee6302f1c1868527ada7c9ce321780d719f86178 / 5a6bf81b1366401cfa2f63ae90e673ab728bbfc0. The original selected publication TP2-7A1C9E54B2306D8F41AA has a frozen return; exact current task read r6-2d7d770b-exact-task SUCCEEDED, HANDOFF_READY, NEEDS_DISPATCH, no active actor/claim, NOT_REVIEWED, original RR-B78804DDB25876AD4EE1. No native task execution or replacement of its authorship.

## 1. Source and scope

Frozen scientific files read at immutable EM commit 0167ddc4612356575fccf06a2e8ed70e63b1f858:
- research_tasks/PERFECT_PRIME_AP_CHRISTOFFEL_J_TRANSVERSALITY_DEFORMATION_20260830.md (blob 0be42e7a2694f54976ed63cb5b43572326156924)
- research_returns/PERFECT_PRIME_BETA_BERNSTEIN_OSCILLATION_ORDER_MAP_RETURN_20260830.md (f1e5b519eb27044b95760fd14310230763617f75)
- research_returns/PERFECT_PRIME_AP_CHRISTOFFEL_J_TRANSVERSALITY_DEFORMATION_RETURN_20260830.md (956aa75bf6d2f0faed0958da73bf849838a8c95e; original Result manifest matches)
- research_returns/PERFECT_PRIME_AP_BINOMIAL_CAUCHY_LAYER_COFACTOR_POSITIVITY_RETURN_20260901.md (340a17c17156e633f0c107023507ceb5498a3763)
- research_checks/PERFECT_PRIME_AP_BINOMIAL_CAUCHY_LAYER_COFACTOR_POSITIVITY_CHECK_20260901.py (prior exact finite coefficient positivity through m=10).

Reuse Cauchy endpoint identity, all-m local splitting, outer covariance reduction and known inner indefiniteness. Do not claim these again as new results. The derivative-invariant obstruction at m=3 is not a zero of the actual cofactor. This is classical exact rational/auxiliary mathematics, not a native X6/BRC transfer; no claim of factoring complexity or global mother completion.

## 2. General explicit first crossing coefficient

Let m>=2, n=m-1, b=m^2, x_i=i+1, y_j=mj, w_j=(-1)^j binom(n,j) for i,j=0,...,n. Let M_s be the signed bipartite Laplacian of the Cauchy layer H_s(i,j)=1/(x_i+y_j+bs), with edge weights w_i w_j H_s(i,j). Define
P_s(z)=prod_{i=1}^m(z+bs+i), c_s(z)=n!/P_s(z), V(z)=prod_{j=0}^n(z-y_j).
Use the same deleted last vertex cofactor convention as the inherited work. For distinct nonnegative integer s,r and a>0, consider L(epsilon)=M_s-a epsilon M_r+O(epsilon^2), with higher layers analytic at 0 in the same Cauchy-layer span (a finite analytic combination suffices). Then
\[
[\epsilon^n]\operatorname{cof} L(\epsilon)
=a^n[b(r-s)]^{2n}m^{n^2}\ell_r\prod_{j=0}^n w_j^2c_s(y_j)c_r(y_j)>0,\quad
\ell_r=m\left(br+\frac{m^2+1}{2}\right).
\]
All lower coefficients vanish. The expression also applies to the pure two-layer perturbation. This gives a magnitude, not merely the previously known nondegenerate crossing or its inertia.

Proof. The inherited polynomial-coordinate covariance reduction uses monomials g(z)=z^k, k=1,...,n, and the left evaluation Vandermonde at -x_i with determinant magnitude V_x=prod_{k=1}^n k!. For the base M_s, the right diagonal weights in the completed square are w_j c_s(y_j). The zeroth covariance is zero. Differentiate the exact conditional covariance of two layers: its first term is
\[
S_1=-a T^t U^t \operatorname{diag}(w_j c_r(y_j)) U T,
\]
where U_{jk}=y_j^k (k=0,...,n-1), and T maps the coefficients of g modulo constants to those of g(y+br)-g(y+bs). This polynomial difference has degree one lower, with leading coefficient k b(r-s) for g=z^k; therefore det T=[b(r-s)]^n n!. Higher-order layers do not enter S_1.

Write d_j=w_j c_r(y_j) and V_y=prod_{j<k}(y_k-y_j). Cauchy-Binet with one omitted row gives
\[
\det(U^t\operatorname{diag}(d_j)U)=V_y^2(\prod_j d_j)\sum_j\frac{1}{d_j V'(y_j)^2}.
\]
Since w_j V'(y_j)=(-1)^n m^n n!, the last sum equals
\[
\frac{(-1)^n}{m^n(n!)^2}\sum_j\frac{P_r(y_j)}{V'(y_j)}
=\frac{(-1)^n\ell_r}{m^n(n!)^2}.
\]
Indeed the interpolation remainder P_r-V has degree <=n, and its coefficient of z^n is the sum of the Cauchy offsets plus sum of the y_j, namely ell_r. Combining this with det T squared, (-a)^n, V_y^2/V_x^2=m^{m n}, and the base covariance cofactor prefactor prod_j(w_j c_s(y_j))/V_x^2 (using the Vandermonde ratio only once), gives the displayed formula. Every c_s,c_r and ell_r is positive. Hence ord_epsilon=n exactly. This argument preserves the signed contributions, and does not impose positive semidefiniteness on the inner covariance.

## 3. Consequences for the actual AP deformation

H_t=sum_{s=0}^n w_s t^s H_s, L_t=sum_s w_s t^s M_s, tau_m(t)=cof L_t, q_m=t^{-n}tau_m. The previous theorem fixes deg(tau)=2n^2 and ord(tau)=n. The endpoint formula refines both magnitudes:
\[
q_m(0)=n^n b^{2n}m^{n^2}\ell_1\prod_j w_j^2 c_0(y_j)c_1(y_j).
\]
For the reversed polynomial v^{n(2m-1)}tau_m(1/v), the reversed Laplacian after extracting (-1)^n starts M_n-nv M_{n-1}+O(v^2); the cofactor size 2m-1 is odd. Thus for d=2n^2-n,
\[
[t^d]q_m(t)=(-1)^n n^n b^{2n}m^{n^2}\ell_{n-1}\prod_j w_j^2c_n(y_j)c_{n-1}(y_j).
\]
In particular the sign at the leading end is (-1)^n. These formulae permit exact endpoint validation without full determinant interpolation, and independently certify that there is no accidental extra vanishing at either Cauchy endpoint. They do not by themselves exclude intermediate zeros.

## 4. New exact finite proof for m=11

Use the existing Mobius transform B_m(x)=(1+x)^d q_m(x/(1+x)), d=2n^2-n. If all coefficients are positive, q_m(t)>0 on 0<t<1; at t=1 positivity is the highest coefficient, and the inherited normalizers are positive, so the quotient is nonsingular on (0,1].

For computation, scale each row of the deleted cofactor matrix by its own fixed positive integer D_i: the lcm of all denominators of incident edges over all Cauchy layers (including edges to the deleted vertex in diagonal sums). Let D=prod D_i. This yields the exact integer polynomial P=D tau, with unchanged signs and degree bound n(2m-1). Rather than use rational determinants with a common global denominator, evaluate its integer matrix using pivoted Bareiss fraction-free elimination, asserting every division exact. Since the inherited order is n, P/t^n is an integer polynomial of degree at most 2n^2, even without assuming top-degree cancellation. Values at t=1,...,2n^2+1 uniquely determine it. Use Newton forward differences divided by k!, then convert to monomial coefficients by nested multiplication. Verify the actual top degree d, both explicit endpoint coefficients of section 3, and an additional independent direct evaluation at t=1/2 using denominator clearing. Compute every coefficient of the Mobius transform by the binomial expansion (no numerical approximations); cross-check its top coefficient against the direct determinant at t=1.

Actual V8 BigInt run:
| m | integer grid values | tau degree | q degree | positive Mobius coefficients | extra checks |
|---|---:|---:|---:|---:|---|
|2|3|2|1|2/2|all passed|
|3|9|8|6|7/7|all passed|
|11|201|200|190|191/191|all passed|

m=11 calculation wall time 83.011s (not CPU or token accounting). The minimum positive scaled coefficient is a 3013-digit integer recorded in the certificate, along with all coefficient residues modulo 1000000007 and row scale sizes. Residues are diagnostics, not the positivity proof: every exact coefficient was computed as BigInt and compared directly with zero. A uniform-denominator single-point benchmark took 1.407s; row-denominator single-point benchmark 0.251s in the same execution environment. These are single observations, not a guaranteed speedup; no full runtime scaling claim.

Thus, relative to the prior checked range m<=10, the new exact computation establishes the full continuum t in (0,1] at m=11 (not just sampled t). No assertion for m>=12 or all m follows. The coefficient positivity conjecture remains open.

Executable checker: a9c07b405a4f461d47463327c11b121b030bb271:research_checks/PERFECT_PRIME_AP_ROW_SCALED_MOBIUS_M11_20261202.js, blob a2ba8aa8eea82555581cf1588b7bfda7bcf9f4fe.
Full output evidence: 4eb6c5465b2d515bc2c95e72a204fc30fb7d5112:research_artifacts/PERFECT_PRIME_AP_ROW_SCALED_MOBIUS_20261202/m11_certificate.json, blob f5a122f7a025c2dd8932a6dfc0b610d3b1205638. Both immutable full contents read back equal to the written contents.

## 5. Next question and boundary

Seek a signed matrix-tree/compound coefficient expansion in which all intermediate Mobius coefficients can be regrouped into positive quantities, while maintaining the inherited indefinite inner covariance and Cauchy cancellations. Endpoint coefficients provide exact normalization for this next investigation. Finite computation may extend to m>=12 under a subsequent allocated slot; no independent review or native bridge has been completed.

Status: AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_POLYNOMIAL_CERTIFICATE_M11 / NOT_REVIEWED. No formal task status mutation or claim. Activity association remains pending separately; portable proof and checker saved. Do not repeat earlier local splitting or treat derivative singularity as an actual determinant zero.
