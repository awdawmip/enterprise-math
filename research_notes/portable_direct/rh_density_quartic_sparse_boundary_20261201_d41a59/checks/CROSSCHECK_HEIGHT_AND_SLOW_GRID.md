# Author crosscheck: height transfer and an attained spectral edge

Date: 2026-12-01. Contributor: source_recovery, shared-context author collaboration.
This records mathematical crosschecking, not an independent Review or a formal Result.

Read the current `quartic_transfer/HEIGHT_TO_WINDOW_TRANSFER.md`,
`same_kernel_sparse/ATTAINED_EDGE_SLOW_GRID.md`, R12's general finite-height
identity and tail bound, and the frozen predecessor
`6ae1850089e8bcc735d70884b6abe5a585872a2f:research_notes/portable_direct/rh_arbitrary_power_sampling_fourier_20261201_56ed42/arbitrary_power/ARBITRARY_POWER_SAMPLING.md`.

## 1. Height-to-window transfer

No constant, integration or quantifier defect was found in the stated transfer.

For H>=H0=3*10^12, L=log H>28, the inherited all-zero counting bound gives
R_H<L/H. The draft's replacement 2.32L+6.932<3L is valid already for L>28;
its further upper bound (L+1)/(3H)+3L/H^2 is below L/H on this domain.

Equation (119) and Table 4 of Chourasiya--Simonic v2 give A<17 and B<6
throughout 5/8<=sigma<1. Here a=(8/3)(1-sigma) is in (0,1] and
p=6-4sigma is in (2,7/2]. Thus the entire density bound is at most
23 t^a(log t)^p. The reflected tail has the already-checked factor eight.
The integral denominator obeys 2-a-p/L>7/8, so

\[
8\cdot23\cdot\frac87=\frac{1472}{7}<212.
\]

Writing V_H=H^(8/3)L^4 is exact because
H^(a-2)L^p=(L^2/H^2)V_H^(1-sigma). This verifies the uniform density
envelope and its constant 212.

The estimates q_(5/8)(x)<=9(4x)^(1/8) and
partial_sigma q_sigma(x)<=9 log(4x)(4x)^(sigma-1/2) follow from
4+3sqrt(2)<9 and nonnegative logarithms for x>=1. Layer-cake integration
is valid for the positive finite measure: below 5/8 it pays q_(5/8)
times the full mass, and above 5/8 it integrates the strict tail. There
is no atom at sigma=1 because nontrivial zeros have real part below 1.

For z=4X/V_H>1, the integral's algebraic factor is

\[
\frac{V_H}{\sqrt{4X}}\frac{z}{\log z}
=\frac{\sqrt{4X}}{\log z}.
\]

Consequently 1908=9*212 is correct. The resulting upper envelope is
monotone in the real x parameter before setting x=X. Evaluating it at
X controls every real 1<=x<=X, not a discrete set.

For X=H^(4-eta), 0<eta<=1, log z has leading coefficient
4/3-eta>=1/3. Its logarithm ratio is bounded for all sufficiently large
H, and the two terms become

\[
O_\eta\bigl(LH^{-1/2-\eta/8}+L^2H^{-\eta/2}\bigr).
\]

This converges to zero. The inherited finite-height low-spectrum bound
was originally proved for a general H satisfying finite-height RH;
using it at variable H does not extend an H0-only numerical conclusion.
The established initial interval and the analytic interval starting at
10^14 overlap. Therefore the quantifiers are correctly
"for each eta there is an effective H_eta, for all H>=H_eta,
RH(H) implies the stated inequality for all real x in the window."
This does not claim that unbounded heights have been verified.

## 2. Stronger explicit logarithmic window

The root author's additional corollary was checked directly. Put

\[
X_H=\frac{H^4}{10^{10}(\log H)^4},\qquad L=\log H\ge200,
\quad C=\log(4\cdot10^{-10})>-24.
\]

Then

\[
\log z=\frac43L-8\log L+C,
\quad
4\log z-\log(4X_H)=\frac43L-28\log L+3C.
\]

At L=200, log 200<6 gives the latter expression greater than 80/3.
Its derivative is 4/3-28/L>0 throughout L>=200. Also log(4X_H)>0.
Thus log z>0 and log(4X_H)/log z<4 for every L>=200.
The second term of the height envelope is consequently bounded by

\[
1908\cdot2\cdot10^{-5}\cdot4=0.15264.
\]

The first term is at most
9(4*10^-10)^(1/8)sqrt(L)exp(-L/2)<10^-6, since
sqrt(L)exp(-L/2) decreases on L>=200. Likewise
4sqrt(2)R_H<=6Lexp(-L)<10^-6.
Using the inherited bounds gives the strict lower reserve

\[
0.219979-0.002211-0.0000002-0.15264-0.000001-0.000001
=0.0651258>0.06.
\]

Hence, for every H>=exp(200), finite-height RH(H) implies
G(x)>sqrt(x)/50 for every real 1<=x<=X_H. On the analytic portion
10^14<=x<=X_H it even gives G(x)>0.06sqrt(x).
This explicit logarithmic window can be the main transfer theorem;
the nearly quartic power window follows for sufficiently large H.

For any fixed epsilon>0, taking X=H^4/L^(4+epsilon) also gives
E_H(X)=O_epsilon(L^(1/2-epsilon/8)H^(-1/2)+L^(-epsilon/2)) -> 0.
All assertions in this section retain their finite-height hypothesis.

## 3. Attained-edge slow meshes

The slow-mesh theorem is valid under its explicit attained-edge
hypothesis. The frozen predecessor proves K_M(rho)!=0 for every zero
with real part in (1/2,1); thus an attained Theta>1/2 contributes a
nonzero edge coefficient. This justifies V>0, rather than merely
assuming that an attained zero survives the multiplier.

Absolute coefficient summability gives a uniformly convergent real
almost-periodic edge series A(t). For the lower-real-part terms,
dominated convergence applies to the fixed summable coefficient
sequence after multiplying by exp(-Theta*t). This proves r(t)->0
even without a spectral gap and with infinitely many edge zeros.

All edge frequencies are nonzero; equal frequencies are merged with
their actual multiplicities. Therefore M(A)=0 and
M(A^2)=sum |c_rho|^2=V>0. With C=sum |c_rho|, one has
mu=M(A_-)=M(A_+)>=V/(2C). Continuous composition preserves uniform
almost periodicity, so these means exist.

For h=log 2, the midpoint quadrature error on every window is bounded
by a single modulus of continuity at h/(2m_k). It tends to zero for
any sequence of finite positive integers m_k->infinity. Cesaro
averaging the window means gives exactly the long-interval Bohr mean,
up to a vanishing initial interval and the vanishing quadrature errors.
No quantitative growth rate, monotonicity or non-aliasing hypothesis
on m_k is needed.

With a=V/(4C) and p_k the fraction of occurrences having A<=-a,
the proof gives liminf (1/K)sum p_k>=delta, where delta=V/(4C^2)>0.
For an explicit window-density conclusion, take d=delta/2 and
S={k:p_k>=d}. Since

\[
\frac1K\sum_{k\le K}p_k
\le d+(1-d)\frac{\#(S\cap[1,K])}{K},
\]

the lower natural density of S is at least
delta/(2-delta)>0. This verifies the transition from a positive Bohr
mean to a positive lower density of windows with a fixed fraction of
negative sample occurrences.

The predecessor's actual integer grid has step
r_k=2^floor(k/2), which divides X_k=2^k and includes both endpoints
X_k and 2X_k. Nearest-grid rounding therefore has error at most
r_k/2<=sqrt(X_k)/2. The established global Lipschitz bound changes G
by O(sqrt(X_k)); after division by X_k^Theta this tends to zero because
Theta>1/2. Also n/y->1 uniformly. Thus the indicated negative
inequality persists with a smaller fixed c>0. Repeated rounded nodes
must retain multiplicities and weights 1/m_k, exactly as the draft
states.

Each indicated occurrence contributes at least c^2 X_k^(2Theta-1)
to its unweighted summand. A fixed fraction therefore gives the
budget lower bound on S. Absolute summability and the explicit
O(sqrt(x)) remainder give |G(x)|=O(x^Theta), proving the matching
upper exponent. Replacing A by -A proves the positive-side statement;
its positive-density window set may be different.

No unresolved defect was found. Two minor editorial improvements
were sent to the root author: state K_M(rho)!=0 explicitly before
asserting V>0, and replace the comma in the displayed exponential
e^(i Im(rho),t) by multiplication. Neither changes the argument.

The theorem does not assert that zeta's supremal real part is
attained, and it gives no arbitrary-slow-mesh conclusion in the
unattained-edge case.
