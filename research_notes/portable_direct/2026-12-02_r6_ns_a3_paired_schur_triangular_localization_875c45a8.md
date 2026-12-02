# A3 Beltrami reference: opposite-shift Schur bound and quadratic-error radial localization

Date 2026-12-02. Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322, independent PORTABLE research. Mother: EM-NS-BRC-JITTER-REGULARITY-PROGRAM-20260917. Status: AUTHOR_ANALYTIC_PROOF / PARTIAL / NOT_REVIEWED. No Task, CLAIM, Result or review mutation.

## 1. Fixed scientific input and attribution

Consume the latest durable frontier ab9277b781b8dc20af37ea2775b2f083e3a7242f:research_notes/portable_direct/NS_A3_SHARP_SHIFT_AND_SHELL_CAUSAL_BOUND_20261202_c75de63b.md (blob c39a21f4380a102a0efd167ad7696118321c1ecc, author worker 6aca19ad73b48191855f3936035e18f4), especially sections 2, 4, 5, and its next question. Its predecessor is b30a708c934dc82391cab1ddbe87f3083b431fad:research_notes/portable_direct/2026-12-02_r6_ns_a3_helicity_defect_causal_inverse_bd07e7f0.md (blob 9498a6fc453c6ef8ce9df799b11e37e0f4a6fd3b), especially (2),(3),(5),(8). Read both exact artifacts. Original task RS-NS-BRC-CAUSAL-SYMMETRIC-FEEDBACK-20260917 / TP2-8C2E04B5D6F90123BC45, frozen 4f5fd023a67bf7ac0ce6c7472d6574a05b717e64:research_tasks/NS_BRC_CAUSAL_SYMMETRIC_FEEDBACK_20260917.md (blob 64f23d53294d05090e04a39e3e2ca6db32357fbb), and research_notes/ns-spectral-reference-20260909.md (blob e1b8d70548245a34ed18b34718f6bf404e2386a1), sections 2,5,6. The latter already has a finite-core viscously shifted estimate; the result here is for the bounded cross-defect operator itself, with no viscous shift needed for the localization error, and uses opposite-shift geometry.

Classical normalized three-torus, real mean-zero solenoidal fields, viscosity nu>0, P=sqrt(2). Fixed reference v=A exp(-2nu t) a, with six unit-magnitude positive-helicity coefficients at p=+/- (1,1,0),(1,0,1),(0,1,1), conjugate negatives. Lambda=sqrt(-Delta), F=curl-P I, K projects onto the full zero-defect shell, Q=I-K. In z=|F|^(1/2)Qh, J=sign F, W=|F|^(1/2) Q Leray(v cross .) Q |F|^(1/2), the Hermitian part of WJ consists of the two cross-sign blocks, with norm ||W_+-||. Let T be the fixed, normalized negative-to-positive block at reference a, so W_+-(t)=A exp(-2nu t)T. Input fibers have dimension one except |q|=1, where both helicities are negative defect and the input fiber has dimension two. Output fibers have dimension one, positive helicity and |k|>P. Retain original phases in T and all finite compressions.

All new assertions are symbolic theorems for this already specified classical PDE. No classical numerical simulation, new reference computation, pi or trigonometric expansion, or typed native BRC run was performed. No native residual attribution or P000 change. This is a residual-faithful structural reduction of the frozen classical operator, not a claim that it implements native BRC.

## 2. Global opposite-shift Schur theorem

Write x=|q|/P, y=|k|/P, b=y-x, u=y+x for k=q+p. Triangle inequality gives |b|<=1. Denote by a(k,q) the norm of the complete input-to-output block of T, including both input helicities if |q|=1; absent blocks have norm zero. The predecessor gives for negative-helicity input, y>1,
 a(k,q)^2 = [(1-b^2)(1+b)^2/4] *
 [(u^2-1)(u^2-(b-2)^2)/(u^2-b^2)^2].
The second factor lies in [0,1]; the first has maximum 27/64. Thus a(k,q)<=c*=3sqrt(3)/8, and a(k,q)<=(1+b)/2. The prior complete joint row norm at |q|=1 has the same c* bound (for |k|^2=3,5, respectively squared norms 1/sqrt(6)-1/6 and 1/sqrt(10)-1/20). For these exceptions b>1/2: sqrt(3)>1+sqrt(2)/2 because 3/2>sqrt(2). Hence (1+b)/2>3/4>c*. Zero blocks satisfy the latter bound as well. This retains the joint two-helicity fiber rather than treating it as two independent scalar rows.

For fixed output k, pair opposite reference shifts p,-p. Their two b values satisfy
 b_p+b_-p = (2|k|-|k-p|-|k+p|)/P <=0
by convexity of the norm. Therefore their total block norm is <=1. Summing the three opposite pairs yields uniform row sum <=3. Every fixed input q has at most six output fibers and each block <=c*, so its column sum is <=6c*. The block Schur inequality follows by Cauchy-Schwarz: for a finitely supported vector z, ||(Tz)_k||^2 <= (sum_q a(k,q)) sum_q a(k,q)||z_q||^2, then sum over k. It extends by density.

THEOREM 1:
 ||T|| <= C := sqrt(18 c*) = sqrt(27 sqrt(3))/2 < 6c*.
This is phase-uniform for the six frozen unit coefficients, with no Fourier cutoff. Strict comparison follows since 6c*>3. Relative to the preceding triangle bound the factor is C/(6c*)=sqrt(4/(3sqrt(3))). No sign or phase is removed before forming the exact Hermitian cross-defect block. The same Schur bound holds for any submatrix obtained by masking individual frequency-pair blocks, a fact used in section 4.

The previous all-frequency lower witness sqrt(23)/4 <= ||T|| is still valid. This proof does not find the exact norm.

## 3. Analytic high-high tail with an explicit uniform constant

For integer R>=2 let H_R^in and H_R^out project onto normalized radii x>=R and y>=R respectively. Set M=sqrt(15/2). Then

THEOREM 2:
 ||H_R^out T H_R^in|| <= D_R := M sqrt(1+1/R) sqrt(1+1/[2(R-1)]).

Proof: here x,y>=R and there is only the negative-helicity input. The exact coefficient formula inherited from the helical triple product can be written in two ways. For fixed k let c=(p.k)/(P|k|); then d=|p cross q|=|p cross k| and
 a^2=(1-c^2)(1+b)^2 (y-1)(x+1)/(4 x^2).
Since y-1<=x and b=y-|k-p|/P<=c (use |k-p|/P>=y-c), it follows that
 a <= sqrt(1+1/R) (1+c)sqrt(1-c^2)/2.
An omitted entry can be bounded by this nonnegative expression too. Thus an opposite pair contributes at most sqrt(1+1/R) sqrt(1-c^2).

For fixed q let c=(p.q)/(P|q|); the same coefficient reads
 a^2=(1-c^2)(1+b)^2 (y-1)(x+1)/(4 y^2).
Since x+1<=y+2, (y-1)(x+1)<=y^2+y, giving the same factor sqrt(1+1/R). Now b=y-x=c+epsilon, with
 epsilon=(1-c^2)/(y+x+c), 0<=epsilon<=[1-c^2]/[2(R-1)]
by y>=x+c>0. Opposite shifts therefore contribute <=sqrt(1+1/R) sqrt(1-c^2) (1+1/[2(R-1)]), allowing omitted blocks by the same nonnegative majorant.

For the three positive reference directions and any unit direction omega, c_i=(p_i.omega)/P satisfies
 sum_i c_i^2 = [1+(omega_1+omega_2+omega_3)^2]/2 >=1/2.
Cauchy-Schwarz yields sum_i sqrt(1-c_i^2) <= sqrt(3*(3-1/2))=M.
Thus tail row and column sums are bounded by M sqrt(1+1/R) and M sqrt(1+1/R)(1+1/[2(R-1)]), respectively. Apply the block Schur inequality. This pays the entire infinite tail without extrapolating finite calculations. In particular limsup_{R->infinity} ||H_R^out T H_R^in|| <= M; D_R<C for sufficiently large R, so finite and infinite scales are separated. No assertion that M is sharp.

## 4. Phase-preserving finite-core certificate with quadratic localization error

For integer m>=1, put L=2m-1 and w_j=min(j+1,L-j) on 0<=j<L, zero outside. Let S=sum_j w_j^2=(2m^3+m)/3 and delta=3/(2m^2+1). The zero-extended adjacent differences have squared sum 2m, so sum_j w_j w_(j+1)=S-m=(1-delta)S. Both sums are exact arithmetic identities, not numerical model calculations.

Index radial bins by n(q)=floor(|q|/P), n(k)=floor(|k|/P). All nonzero T blocks have |n(k)-n(q)|<=1 since |x-y|<=1. For each integer s define diagonal scalar multipliers M_s^in, M_s^out with weights w_(n-s) on the respective fibers. Define a bounded operator by the weak sum
 B = (1/S) sum_s M_s^out T M_s^in.
For arbitrary square-summable vectors f,g, sum_s ||M_s^in f||^2=S||f||^2 and sum_s ||M_s^out g||^2=S||g||^2, by the integer-shift identity and Tonelli. The bilinear sum converges absolutely by Cauchy-Schwarz and ||T||<=C. The two correlation identities give B=T-delta T_cross, where T_cross keeps exactly the blocks with different radial bins and sets same-bin blocks to zero. By Theorem 1, ||T_cross||<=C. This is an exact operator relation; no sign cancellation is assumed in the discarded part.

Let P_N^in/out project onto normalized radii <N and set C_N=||P_N^out T P_N^in||, retaining the full complex coefficients and both helicities where present. It is a finite matrix norm. Take N=R+L. Each window s>=R is entirely high-high, with compression norm <=D_R. Every window s<R has largest bin <=R+L-2 and hence lies inside the finite core. Its compression norm <=C_N. Since M_s is supported in its window, bilinear Cauchy-Schwarz with the preceding shift-square identity gives ||B||<=max(C_N,D_R). Consequently

THEOREM 3:
 C_N <= ||T|| <= min{ C, max(C_N,D_R)+[3/(2m^2+1)] C },
 N=R+2m-1, R>=2 integer, m>=1 integer.

If a finite calculation gives rigorous bounds c_lo<=C_N<=c_hi, substitute c_lo and c_hi on the respective sides. No finite calculation was performed here. In the regime c_hi>=D_R the additional localization budget beyond c_hi is O(m^-2). If c_lo>=D_R, the exact norm exceeds its finite-core norm by at most 3C/(2m^2+1), independent of the input cutoff or viscosity. If the finite core is below the tail bound, retain D_R rather than falsely assert a narrow two-sided enclosure. This is a quantitative, phase-resolved core-plus-infinite-tail route: it avoids throwing away relative phase within a window, and pays all cross-window relations by an explicit residual. General triangular-window localization and Schur estimates are classical techniques; no historical novelty claim.

## 5. Improved all-time inverse certificate

In the frozen trajectory spaces Y=L^2_t Hdot^-1/2, X_c^2=sup_t(||Lambda^(1/2)h(t)||^2+c int_0^t ||Lambda^(3/2)h||^2), use c=3nu/4. Retain previous metric constants delta_0=1-sqrt(2/3), Delta=1+sqrt(2), and forced-shell single-shift c_K=2^(1/4)/2. Let x0=A/nu, B(t)=C A exp(-2nu t). The prior two-sign energy proof gives
 (||z||^2)' +(3nu/4)||Lambda z||^2
 <= [sqrt(nu^2/16+4B(t)^2)-nu/2]_+ ||z||^2 + (Delta/nu)||Qg||_(Hdot^-1/2)^2.
The positive sector has squared radius >=3, the negative >=1; spend nu/4 of viscosity in the two-by-two comparison and keep the remaining 3nu/4. Theorem 1 reduces its B(t) coefficient; no time commutation. Define
 Gamma_C(x0)=(1/4) int_0^(C x0) [sqrt(1/16+4u^2)-1/2]_+ du/u.
Then Gamma_C=0 for x0<=sqrt(3)/(8C), Gamma_C<=C x0/2, and for x0->infinity
 Gamma_C(x0)= (C/2) x0 - (1/8) log x0 + O(1).
The first follows from the positive-part threshold; the last by algebraic rationalization sqrt(1/16+4u^2)-2u= (1/16)/(sqrt(1/16+4u^2)+2u)=O(1/u), integrate above the fixed threshold. The previous shell reconstruction bound is unchanged, including its full forced shell residual. It yields
 ||G_v||_(Y->X_(3nu/4)) <= nu^(-1/2) sqrt(1+Delta [delta_0^(-1)+(9sqrt(2)/4)x0^2] exp(2 Gamma_C(x0))).
Proof: use the previous energy integrating factor and zero-initial shell heat estimate with this smaller B; all other constants unchanged. All bounds uniform on symmetric Fourier Galerkin cutoffs and extend by the prior density/causal existence argument.

The large-amplitude exponential coefficient in the inverse upper certificate is now C/2=sqrt(27sqrt(3))/4, strictly smaller than 9sqrt(3)/8 of the preceding six-shift triangle certificate, and earlier 3 and about 8.713425. The zero-growth threshold rises from 1/18 to sqrt(3)/(8C). These are improvements in a proved upper certificate, not claims about true optimal causal norm. When a finite phase-resolved certified c_hi is available, replace C by any better positive upper bound from Theorem 3 in the same proof. The fixed nonlinear inverse criterion may use the minimum of all established inverse bounds with unchanged bilinear constant and residual hypotheses. The true large-amplitude scaling, two-shell non-Beltrami reference, nonlinear feedback constant, and independent scientific review remain open.

## 6. Evidence, next action and control boundary

New work: three analytic results and causal consequence. The only inputs are actual frozen source bytes, predecessor analytic identities, and the symbolic inequalities/finite-sum identities fully derived above. There is no new finite matrix spectral execution, PDE numerical experiment, BRC execution or independently reviewed theorem. No historical priority claim. BRC-only constraints docs/HEARTBEAT_BRC_ONLY_ARITHMETIC.md blob 86ff3369864dd16135f494c643f08f2dcfb2888f and research_constraints/heartbeat_brc_only.json blob cf736004cf72d7e5119de4de8abd48b6f5917396 respected; no native numerical fallback. Next when allocated: construct a phase-resolved finite block with original unit coefficients, retain complex gauges, certify its norm by exact/interval methods within actual applicable permission, and compare its certified lower/upper to D_R. Alternatively pursue a symbolic high-frequency phase-sensitive Fourier multiplier bound. Then use viscosity-weighted time-ordered propagator rather than an instantaneous numerical-abscissa lower bound to distinguish actual exponential growth from proof loss.

Global canonical entry snapshot 220bd8ca4d0a65291d32632bc2e58ba90fb217a4, bootstrap blob a51caacd85a59f4764d14eac868e5197cae2438f, manual blob 108cd58e0458070b5f1a8171d2f66c8c3d0aa613; P000 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. Active worldview read. Portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc. Own recovery r6-875c45a8-recovery returned original registered own RESEARCHER, runs=[], uploads=[], original session_start SUCCEEDED. Fresh owner request r6-875c45a8-owner-read SUCCEEDED; fixed as-of 2026-12-02T13:48:06.991891Z, 552 tasks, LEASED filter empty (38 BLOCKED,145 COMPLETE,20 DORMANT,349 NEEDS_DISPATCH); not a live write authorization. Equal-share reserve 419da7709137487366609f0ea657f48aedf5f844 rev472, start 4ae8eb4d88821230e888fb7f1967a1a3fb55a325 rev473, both complete immutable ledger readback. 75 shared budget-available mothers, 74 independent candidates, service waterline 2, no lower deferred groups. No protected native execution started, no other owner's task changed. Source save and Activity/journal association to be recorded from actual writebacks separately.
