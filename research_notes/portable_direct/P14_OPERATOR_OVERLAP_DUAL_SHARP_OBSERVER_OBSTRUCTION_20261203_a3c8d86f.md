# P14: operator overlap capacity, non-Hermitian separation, and exact sharp-reference exit memory

Date 2026-12-03 (Asia/Shanghai). Author: ChatGPT independent informed PORTABLE TASK_RESEARCH; worker 6aca19ad73b48191855f3936035e18f4; platform run a3c8d86f-0c40-8326-9043-7e5bfc1a94da. Native RA unconfirmed. AUTHOR_SYMBOLIC_PROOF / NOT_REVIEWED / NATIVE_ATTRIBUTION_PENDING_BRC_REVALIDATION.

## Scope and frozen provenance

Mother OBJ-GEOMETRY-BRC-RESIDUAL-ACCUMULATION-SYSTEMS. Reserve ebdeadcb336623a78698ece2dede5a4aaa80f2c1 and start 8e230eafb82d33f92c22a105a8b60e1711985290 verified by immutable complete ledger readback. P14 frozen task RS-BRC-ANISOTROPIC-ENVIRONMENT-GRAM-20261005 / TP2-77DECF663D28B3569363; taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-BRC-ANISOTROPIC-ENVIRONMENT-GRAM-20261005.md (blob 0ec0262955d92910d3846381bbde0493046eba90). Highest verified saved author frontier read in full: 31be51c01dfc71835a7bab85db6cc9df8bc963b9:research_notes/portable_direct/P14_RETURN_GRAM_SHARP_EVENT_AND_JOINT_EXIT_FEASIBILITY_20261202_353b0c7c.md (blob 99894686b9a233178894643b5502add97ccbe8a8). Its predecessor a1417ef053d80fa5e9fd022099c17a733a766ea2:research_notes/portable_direct/2026-12-02_r2_p14_environment_return_gram_minimax_79413dcb.md (blob 56d7f3ef8899eadc4932d9f42cb32d69f8b7a068) was also consulted. Preserve original authors and v05-v09 private evidence attribution. Private packet EM-BRC-SLICE-PRIVATE-INTAKE-20261004-F9ED02 (declared SHA256 1edf20e5880df29ca865e2249be429361ba6f1e24798cfb1ba6aebf1ec3bdc6d) not retrieved; no inferred actual values.

Read global entries at common immutable snapshot 2d68e77045669d1d3c536021a2cf72a0dfb4305f (entry blob a51caacd85a59f4764d14eac868e5197cae2438f, manual blob 108cd58e0458070b5f1a8171d2f66c8c3d0aa613), global P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview, ordinary foundation startup, TASK research and informed principles, portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc. Typed BRC constraints: docs/HEARTBEAT_BRC_ONLY_ARITHMETIC.md blob 86ff3369864dd16135f494c643f08f2dcfb2888f and research_constraints/heartbeat_brc_only.json blob cf736004cf72d7e5119de4de8abd48b6f5917396. Prior own ledger no active reservation, no known unresolved own native mutation; current owner read a3c8d86f-owner-read originally QUEUED, last observed RUNNING during proof. No native claim, mutation, or protected run acquired; no third-party session used. Results below are exact symbolic identities and counterexamples in the prior labeled complex-amplitude branch extension, NOT a classical reference run, numerical simulation, actual native BRC execution, physical mechanism or shared-tool admission. The code dimension is an observer label space, not native spatial plane.

## 1. Question and exact capacity

Retain the prior two encoders V_A,V and common abstract isometric return, with V_A*V=cI, 0<=c<=1. For each full exit e prescribe finite-dimensional code effects A_e,K_e>=0 with sum_e A_e=sum_e K_e=I_n. The previous note established common isometric realizability on the combined span iff joint blocks G_e=[[A_e,X_e],[X_e*,K_e]]>=0 and sum_e X_e=cI, with exit capacity r_e imposing rank G_e<=r_e. We now characterize the maximum feasible c with unrestricted exit dimensions. The original P14 parameter c=sqrt((1+g)/2) is a special case; no change to its definition.

Write C(A,K) for the set of sums X=sum_e X_e with each block PSD. This is a compact convex balanced subset of the complex n-by-n matrices, considered as a real vector space. Each permissible X_e is exactly A_e^(1/2) T_e K_e^(1/2) for some contraction T_e. Proof: positivity implies X_e kills ker K_e and X_e* kills ker A_e (a vector with zero quadratic form lies in the kernel of a PSD block). Restrict to supports and conjugate by inverse square roots; the normalized block [[I,T],[T*,I]] is PSD iff ||T||<=1, by completing the square. The converse follows by congruence, including zero supports. The contraction balls are compact; independent choices and linear summation yield compactness and convexity. Multiplying all X_e by any scalar of modulus <=1 preserves the representation, proving balance.

Define h(Y)=sum_e ||A_e^(1/2) Y K_e^(1/2)||_1, with ||.||_1 the sum of singular values (not entrywise norm). The real pairing is <Y,X>=Re tr(Y*X). Then h is exactly the support function of C: for Z=A_e^(1/2)Y K_e^(1/2), supremum over ||T||<=1 of Re tr(Z*T) is ||Z||_1. This follows from singular-value decomposition and taking T to map right singular vectors to left singular vectors on the support. No numerical SVD execution is used.

By finite-dimensional real convex separation, cI belongs to C iff c Re tr Y <= h(Y) for every complex Y (since C is closed convex). When Re tr Y<=0 the constraint holds automatically for c>=0. All positive trace witnesses can be normalized by a positive real scalar. Thus the exact overlap capacity is

c_max(A,K) = inf_{Y: Re tr Y=1} sum_e ||A_e^(1/2) Y K_e^(1/2)||_1.

Every c in [0,c_max] is feasible; endpoint included by closedness. No assertion that dual infimum is attained in general. Capacity <=1 because summing the PSD joint blocks yields [[I,cI],[cI,I]], which is PSD only for c<=1. For c=1 the summed block has kernel (v,-v), and each PSD summand kills this kernel; hence A_e=X_e=K_e for all e. Conversely equal POVMs give c=1. This handles the combined-span degeneration at c=1 without falsely requiring a 2n-dimensional isometric input there.

For a rank-one density Y=|v><v|, h(Y)=sum sqrt(<v,A_e v><v,K_e v>). For any density rho, factor A_e^(1/2)rho K_e^(1/2) into A_e^(1/2)rho^(1/2) and rho^(1/2)K_e^(1/2); trace-norm duality and Hilbert-Schmidt Cauchy-Schwarz imply h(rho)<=sum sqrt(tr(rho A_e)tr(rho K_e)). Therefore the prior all-density scalar fidelity lower bound is necessary, but it tests only an even weaker version of the full complex witness family.

## 2. Strict insufficiency: arbitrarily close sharp observations and non-Hermitian witnesses

In a two-dimensional code, let a,b>0, a^2+b^2=1, and let U=[[a,-b],[b,a]], an exact algebraic unitary. Let P_i=|i><i| for the two code labels, Q_i=U P_i U*. Take A_i=P_i, K_i=Q_i.

For every density rho the scalar distribution fidelity F(rho)=sum_i sqrt(tr rho P_i * tr rho Q_i) satisfies F(rho)>=a. Proof: each term bounds |tr(rho |i><Ui|)| by Cauchy-Schwarz on rho^(1/2)|i> and rho^(1/2)U|i>. Sum and triangle give F>=|tr(rho U*)|>=a, because (U+U*)/2=aI. Equality at rho=P_1 shows the exact minimum is a. Thus a can be chosen arbitrarily close to 1, and for any frozen target 0<c<1 we may choose a>c. A symbolic family exists with a=(1-t^2)/(1+t^2), b=2t/(1+t^2), 0<t<1; no classical trigonometric calculation or propagation is used.

Yet c_max(P,Q)=0 for every b>0. In fact X_i=P_i X_i Q_i by the PSD support constraint. If sum X_i=cI, multiplication on the left by P_i and on the right by Q_i shows X_i=cP_i=cQ_i. Any positive c forces identical labeled projections, contradicted here.

An explicit full dual witness is Y=P_1 Q_2/tr(P_1 Q_2), whose trace is one since tr(P_1 Q_2)=b^2>0. For both exits P_i Y Q_i=0 because the projection labels differ on one side. Thus h(Y)=0, certifying capacity zero without a numerical optimizer. Y is not Hermitian: otherwise its left and right ranges would coincide, contrary to the distinct lines span(|1>) and span(U|2>) (a,b>0).

Stronger: restricting the dual to Hermitian Y, even indefinite ones, cannot detect this obstruction. Indeed h(Y)=sum_i |<i,Y Ui>|>=|tr(Y U)|>=a|tr Y| for every Hermitian Y, since Re tr(YU)=a tr Y. Equality at Y=P_1. The Hermitian-restricted infimum is exactly a, while the actual infimum is zero. All pure, mixed and Hermitian scalar-style witnesses can therefore miss the simultaneous coherent consistency problem. The non-Hermitian dual is essential.

The individual effects are arbitrarily close: P_1-Q_1 is a traceless Hermitian 2x2 matrix whose square is b^2 I; hence ||P_1-Q_1||=b, likewise exit 2. At b=0 capacity jumps to 1. This is not a contradiction of trace-distance population bounds; it is instability of the exact common-isometry compatibility condition at a rank boundary. No discontinuity of actual physical residuals is asserted.

## 3. Exact solution when one reference observer is sharp, including prescribed exit dimensions

Assume A_e=P_e are mutually orthogonal projections summing to I, allowing arbitrary ranks and zero projections. Let K_e be any POVM. For every feasible cross block, the left support relation P_e X_e=X_e holds; multiplying sum X_e=cI on the left by P_e gives the UNIQUE possible X_e=cP_e. In particular the simultaneous Gram feasibility condition simplifies exactly to

K_e >= c^2 P_e for every e.

Proof: expand the quadratic form of G_e on (x,y) as ||P_e x+cP_e y||^2 + <y,(K_e-c^2 P_e)y>. Necessity by x=-cy, sufficiency by positivity. This formula also proves the rank identity via an invertible triangular shear in the pair of code arguments:

rank G_e = rank P_e + rank(K_e-c^2 P_e).

By the previous frontier's Gram-factorization theorem these ranks are both necessary and simultaneously sufficient exit dimensions for each fixed feasible c, on the declared combined span. The unique cross block removes the rank-constrained optimization entirely for this class. No extra environment dimensions are silently assumed; an isometric extension to a larger input domain still requires enough total unused output dimension.

For nonzero P_e, if ran P_e is not contained in ran K_e, no positive c can be feasible (test ker K_e). If the support inclusion holds, put M_e=K_e^(dagger/2) P_e K_e^(dagger/2) on ran K_e, where dagger means Moore-Penrose pseudoinverse. Then K_e>=tP_e iff I_support>=t M_e, hence threshold t_e=1/||M_e||=1/||P_e K_e^dagger P_e||. Last equality follows from the equality of nonzero squared singular values of K_e^(dagger/2)P_e and its adjoint. For P_e=0 no bound is contributed. Set t_e=0 when support inclusion fails. The exact capacity squared is min over nonzero P_e of t_e (automatically <=1 by summed inequality). At positive threshold, a saturating exit has at least one additional null direction in K_e-c^2 P_e relative to its original support. For 0<=c^2<t_e the residual has the same support/rank as K_e. At c^2=t_e>0 the rank reduction equals the multiplicity of ||M_e||; this follows by the invertible congruence on support. This identifies exactly when a smaller exit carrier becomes possible. At c=1 the residuals must vanish by summation.

As another corollary, if both POVMs are jointly diagonal in one basis, then c_max=min_j sum_e sqrt(a_ej k_ej). Upper bound tests the jth basis vector; lower bound chooses X_e diagonal with jth coordinate c sqrt(a_ej k_ej)/F_j for F_j=sum_e sqrt(a_ej k_ej)>0 (zero if F_j=c=0). Positivity and sums follow componentwise. Thus the all-density scalar criterion IS sufficient in this commuting class: the missing information is noncommuting joint structure, not merely additional population measurements.

## 4. Exact noise threshold for a rotated sharp reference

Keep A_i=P_i and replace Q_i by K_i=(1-eps)Q_i+eps Q_{3-i}, 0<eps<=1/2. Both K_i are invertible. By Section 3 and the rank-one threshold formula,

c_max^2 = [a^2/(1-eps)+b^2/eps]^{-1}
        = eps(1-eps)/(eps a^2+(1-eps)b^2).

Here both exits have the same threshold by label symmetry. For fixed b>0, capacity tends to zero as eps tends to zero, at rate c_max ~ sqrt(eps)/b; this is an algebraic limit (no numerical simulation). For target c>0 compatibility is equivalent to

eps^2 - [1-c^2(a^2-b^2)]eps + c^2 b^2 <= 0

in the allowed eps interval. Below a positive feasible threshold in c each exit needs 3 coordinates (rank P=1, rank K-c^2P=2); at the threshold each needs 2 because the rank-one subtraction leaves a single strictly positive direction. For a,b>0 the residual cannot be zero since K_i has rank 2. The combined input rank is 4 when c<1. At saturation total output dimension is exactly 4, achieving no extra dimensions on the combined span.

For 0<b<=a, minimizing a^2/(1-eps)+b^2/eps on eps in (0,1/2] gives (a+b)^2 by Cauchy-Schwarz, equality at eps=b/(a+b). The best capacity attainable by this symmetric noise family is 1/(a+b), still strictly less than 1 for b>0. If b>a, the minimizer lies outside the allowed interval; the function decreases up to its unconstrained minimizer, so the constrained best is at eps=1/2 with capacity 1/sqrt(2). This latter statement can be checked by differentiating the rational expression or comparing a/(1-eps) to b/eps; no execution is involved.

Meanwhile K_i>= (1-eps) Q_i gives the scalar fidelity >=sqrt(1-eps) a for every density. Given any target c<1 choose a>c, b>0, then sufficiently small eps yields simultaneously scalar fidelity >c but c_max<c. This extends the strict separation to full-rank K_i: the earlier failure is not just caused by a singular K. It does retain the sharp A premise. All of these are observer-algebra statements; nothing identifies eps with a physical loss or native time.

## 5. Evidence and next unit

Author symbolic checks: PSD support via null vectors; completion of the square; block congruence and support-pseudoinverse threshold; trace-norm pairing orientation; finite-dimensional separation and endpoint closure; exact trace-one annihilator and Hermitian-witness lower bound; label symmetry, rank, zero and c=1 limits; commuting construction and noise quadratic. No numerical model evaluation, classical reference computation, native BRC run, formal checker or independent review. New increment beyond prior Gram feasibility: dual overlap capacity, explicit failure of even every Hermitian witness, sharp-reference analytic rank classification, exact noisy threshold and commuting sufficiency. These are scope-local proofs, not a novelty/priority assertion.

Next when this mother is allocated: determine capacity and rank bounds when NEITHER POVM is sharp, especially full-rank perturbations on both sides; then, if authorized original v05-v09 packet can be recovered, bind the actual exit effects and typed signed BRC return to these operator criteria. Need actual correspondence, source conservation and physical protection/dissipation attribution; do not infer them from the abstract isometry. No formal task or Result state change; Activity association pending native identity binding.
