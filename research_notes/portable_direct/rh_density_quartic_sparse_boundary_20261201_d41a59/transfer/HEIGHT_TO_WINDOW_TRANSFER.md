# From a verified zero height H to a quartic-over-logarithmic sign window

Date: 2026-12-01 (Asia/Shanghai). Researcher-ID: EM-DIRECT-D41A59 / TASK_RESEARCH.
Authorship: root derivation in the present shared-context research collaboration.
Status: written proof and shared-context author cross-check complete;
independent Review NOT_REVIEWED.

## Scope and existing inputs

The object is the unchanged scalar observation on the project's retained integer
road, embedded along the same fixed native X6 axis as the preceding research:

\[
G(x)=\sum_{n\ge1}(1-\mathbf1_{\mathbb P}(n)\log n)\Omega_x(n),
\quad
\Omega_x(t)=
\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{otherwise}.
\end{cases}
\]

The classical zeta transform is an auxiliary analytic observation, not an
identification of the full native state. The complete integer background is
retained. No spatial coordinate, composite direction, or source weight is erased.

Reuse the R12 finite-height identity and the current reflection/density-layer
identity. Put H0=3*10^12. For H>=H0, suppose all nontrivial zeros with
|Im rho|<=H have real part 1/2. This is a finite-height hypothesis at the stated H;
the unconditional numerical application in the companion certificate uses H=H0.

Let
\[
L=\log H,\qquad R_H=\sum_{|\gamma|>H}\gamma^{-2}.
\]
The R12 explicit counting estimate implies, for H>=H0,
\[
R_H\le {\log(H/(2\pi))+1\over\pi H}
       +{2.32\log H+6.932\over H^2}< {L\over H}.\tag{1}
\]
Indeed L>28, pi>3, and 2.32L+6.932<3L; hence the displayed upper bound is
at most (L+1)/(3H)+3L/H^2<L/H.

The new external input is Chourasiya--Simonic, arXiv:2507.15184v2,
Section 6, equation (119), Table 4 (printed page 31): for every sigma in
[5/8,1), T>=H0, the applicable table row gives
\[
N(\sigma,T)\le A_\sigma T^{\frac83(1-\sigma)}
 (\log T)^{6-4\sigma}+B_\sigma(\log T)^2,
\quad A_\sigma<17,\quad B_\sigma<6.\tag{2}
\]
The paper counts multiplicities and includes beta>=sigma; this also bounds the
strict beta>sigma subset used below. All table intervals together cover [5/8,1].
Source: https://arxiv.org/pdf/2507.15184v2 .

## 1. A continuous density envelope with explicit constants

Push the mass gamma^-2 of every zero above H to
u=max(beta,1-beta) in [1/2,1). Call the resulting positive measure mu_H.
Its total mass is R_H. For sigma>1/2, conjugation and functional-equation
reflection give
\[
\mu_H((\sigma,1))
=4\sum_{\substack{\gamma>H\\\beta>\sigma}}\gamma^{-2}
\le8\int_H^\infty {N(\sigma,t)\over t^3}\,dt.\tag{3}
\]
The finite-height hypothesis makes N(sigma,H)=0. The nonpositive lower-end
Stieltjes term can also simply be dropped. Equality conventions at an isolated
ordinate do not affect the integral.

For sigma in [5/8,1), put a=(8/3)(1-sigma), p=6-4sigma. Then
0<a<=1 and 2<p<=7/2. Since t>=H0>e, (2) implies
N(sigma,t)<=23 t^a(log t)^p. On writing t=H exp(v),
\[
\begin{aligned}
\int_H^\infty t^{a-3}(\log t)^p\,dt
&=H^{a-2}\int_0^\infty e^{-(2-a)v}(L+v)^p\,dv\\
&\le {H^{a-2}L^p\over2-a-p/L}.
\end{aligned}\tag{4}
\]
Here (1+v/L)^p<=exp(pv/L), and
2-a-p/L>=1-(7/2)/28=7/8. Combining (3)--(4), with
\[
V_H=H^{8/3}L^4,
\]
gives the convenient uniform bound
\[
\boxed{\mu_H((\sigma,1))
\le212\,{L^2\over H^2}\,V_H^{1-\sigma}
\quad(5/8\le\sigma<1).}\tag{5}
\]
The constant 212 is a rounded-up rational majorant of 8*23*8/7.

## 2. Integrating the actual reflection weights

Define the normalized reflection envelope
\[
q_\sigma(x)=2\cosh((\sigma-\tfrac12)\log(4x))
 +3\sqrt2\cosh((\sigma-\tfrac12)\log(2x))
 +2\cosh((\sigma-\tfrac12)\log x).
\]
The unknown high-zero contribution to G(x)/sqrt(x) has absolute value at most
\[
E_H(x)=\int q_u(x)\,d\mu_H(u).
\]
For x>=1 and sigma>=1/2,
\[
q_{5/8}(x)\le9(4x)^{1/8},\qquad
0\le\partial_\sigma q_\sigma(x)
\le9\log(4x)(4x)^{\sigma-1/2}.\tag{6}
\]
These follow term by term from cosh(y)<=exp(y), sinh(y)<=exp(y), and
4+3sqrt(2)<9. Layer-cake integration with the positive measure gives
\[
E_H(x)\le q_{5/8}(x)R_H+
\int_{5/8}^1\partial_\sigma q_\sigma(x)
\mu_H((\sigma,1))\,d\sigma.\tag{7}
\]
All quantities in the right side of (7) are nondecreasing in x>=1, so an endpoint
upper bound at X covers every real 1<=x<=X.

Put z=4X/V_H. If z>1, (5)--(7) and
integral_(5/8)^1 z^sigma d sigma=(z-z^(5/8))/log z<=z/log z yield
\[
\boxed{
E_H(x)\le9(4X)^{1/8}R_H+
1908\,{L^2\over H^2}\sqrt{4X}
 {\log(4X)\over\log(4X/V_H)}
\quad(1\le x\le X,\ 4X>V_H).
}\tag{8}
\]
This estimate has no spectral discretization loss. It is deliberately less
optimized than the finite table-row certificate, whose sharper constants are
retained in the companion source.

## 3. The nearly quartic transfer

Fix 0<eta<=1 and take X=H^(4-eta). Then
\[
\log(4X/V_H)=(4/3-\eta)L-4\log L+\log4.
\]
For all sufficiently large H this is positive, and the logarithm ratio in (8)
stays bounded by a constant depending only on eta. Using (1), therefore,
\[
\boxed{
\sup_{1\le x\le H^{4-\eta}}E_H(x)
=O_\eta\bigl(LH^{-1/2-\eta/8}+L^2H^{-\eta/2}\bigr)
\longrightarrow0.
}\tag{9}
\]
The constants in (8) make this an effective implication. No asymptotic zero-density
constant is hidden inside (5) or (8).

To state the sign consequence for the full interval, reuse the R12 established
G(x)>sqrt(x)/50 on [1,3*10^19]. On x>=10^14 the existing prime-square bound gives
\[
{G(x)\over\sqrt x}\ge
\delta_* -{2\sqrt2\over1280}-4\sqrt2R_H
-{2\over10^7}-E_H(x),
\qquad \delta_*>0.2199792174430834736.
\tag{10}
\]
The first three constant deductions leave a limit above 0.2177, and (9) tends to
zero. The old initial interval overlaps [10^14,infinity), so there is no gap.

**Theorem.** For every fixed eta in (0,1], there is an effective H_eta such that,
for every H>=H_eta, finite-height RH(H) implies
\[
\boxed{G(x)>\sqrt x/50\quad\hbox{for every real }1\le x\le H^{4-\eta}.}\tag{11}
\]
For eta>1 the corresponding weaker window follows by applying eta=1.
This is a transfer theorem parametrized by an actually verified height. It makes
no assertion that arbitrarily large H have already been verified. The concrete
unconditional endpoint in this research batch comes from its separately evaluated
H=3*10^12 density certificate.

## 4. A stronger logarithmic window and an explicit transfer function

Equation (8) also yields, for every fixed epsilon>0,
\[
X=H^4/(\log H)^{4+\epsilon},\qquad
\sup_{1\le x\le X}E_H(x)
=O_\epsilon\left(H^{-1/2}L^{1/2-\epsilon/8}
+L^{-\epsilon/2}\right)\longrightarrow0.\tag{12}
\]
Indeed the logarithm ratio in (8) tends to 3. Thus the finite-height-to-sign
window can approach the fourth power up to a logarithmic loss, rather than only
a fixed power loss.

There is also a fully explicit, deliberately conservative version. Assume
\(L=\log H\ge200\), retain the finite-height RH(H) hypothesis, and put
\[
\boxed{X_H=\frac{H^4}{10^{10}(\log H)^4}.}\tag{13}
\]
Write \(C=\log(4\cdot10^{-10})>-24\). Then
\[
\log(4X_H/V_H)=\tfrac43L-8\log L+C>0,
\qquad \frac{\log(4X_H)}{\log(4X_H/V_H)}\le4.
\]
For the second inequality, it suffices to check
\(\tfrac43L-28\log L+3C>0\). At L=200 this follows from
\(\log200<6\) and C>-24; its derivative is \(4/3-28/L>0\) thereafter.
Positivity of the denominator follows from the same bounds and its increasing
derivative. Hence the second term of (8) is at most
\[
1908\cdot2\cdot10^{-5}\cdot4=0.15264.\tag{14}
\]
The first term is at most
\(9(4\cdot10^{-10})^{1/8}\sqrt L\,e^{-L/2}<10^{-6}\), and
\(4\sqrt2R_H<6Le^{-L}<10^{-6}\). Both estimates follow at L=200
and decrease thereafter. The elementary logarithm comparisons used here follow,
for example, from the positive Taylor sums for exp(6), exp(24), exp(100), and
exp(200); the coarse bounds exp(6)>200 and exp(24)>2.5*10^9 already establish
the two logarithm claims.

In (10), use \(\delta_*>0.219979\), the square deduction below 0.002211,
and the background deduction at most 0.0000002. For all real
\(10^{14}\le x\le X_H\), this gives
\[
G(x)/\sqrt x>
0.219979-0.002211-0.15264-10^{-6}-10^{-6}-2\cdot10^{-7}
=0.0651258>0.06.\tag{15}
\]
Combining with the established initial interval yields the explicit implication
\[
\boxed{\log H\ge200\ \text{and}\ \mathrm{RH}(H)
\quad\Longrightarrow\quad
G(x)>\sqrt x/50\ \ (1\le x\le X_H,\ x\in\mathbb R).}\tag{16}
\]
The threshold here is not asserted to be currently verified. It is a proved
transfer function for any height satisfying the displayed hypotheses. The much
smaller actually verified height H0 is treated by the sharper finite table-row
certificate, rather than by this coarse uniform corollary.

## 5. What changed and what remains open

The R12 undifferentiated high-zero envelope was 12 sqrt(X) R_H; with
R_H=O(log H/H), that direct payment scales only to H^(2-eta). Reflection plus
real-part density replaces the limiting mass near beta=1 by an H^-2 scale,
leading to the quartic-over-logarithmic transfer (12)--(16).

This improvement does not require new prime samples or a new zero computation.
It requires the actual finite-height theorem and the stated zero-density source.
The arithmetic claim that the same original G has uniformly controlled negative
budget on all unbounded windows remains open. The fixed finite height is retained
in every use of (8)--(16).

Dependencies: R12 FINITE_HEIGHT_SIGN_TRANSFER.md at
awdawmip/enterprise-math@11b17f47212ecdbc90b65e8951e4f15ff5c897d8,
research_notes/portable_direct/rh_finite_height_sign_exception_counts_20261130_e7559a/finite_height/;
the current batch's DENSITY_LAYER_SIGN_TRANSFER.md;
Chourasiya--Simonic arXiv:2507.15184v2, equation (119), Table 4.
