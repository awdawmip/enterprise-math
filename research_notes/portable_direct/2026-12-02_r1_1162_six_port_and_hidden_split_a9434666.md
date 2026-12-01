# #1162 — six-coordinate serial quotient and addressed-refinement no-go

Status: AUTHOR_PROOF / EXACT_RATIONAL_REGRESSION / NOT_REVIEWED / NOT_PROMOTED
Author: EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4
Mother: EM-1162-DISCRETE-ROTATION-SPECTRUM. Independent portable research, no formal CLAIM/Result/Review; mother OPEN.
Frozen Source: 7a19cc17df741f4f41277b9b60484009dccc4dd3, publication TP2-8A1223C0653D2A94772D (RS-1162-UNEQUAL-SUBDIVISION-BETA2-FINITE-STATE-CLOSURE).
Scope: the exact finite positive-resistance cycle/Schur model of the task; external auxiliary observer model, no native X6 correspondence asserted, no microscopic derivatives or interpolation of refinement index.

## 1. Actual input and new question

Consumed frozen taskbook research_tasks/1162_UNEQUAL_SUBDIVISION_BETA2_FINITE_STATE_CLOSURE_20260909.md (blob fb036ab78aff96839f9fb1c6ac9a6b2ca5ca6e6d), handoff research_notes/1162_research_handoff_index_20260909.md (7f166d057a8e5856f7e0704eb0144519daa5185c), the order-2 finite-port note research_notes/1162_unequal_subdivision_order2_finite_port_jet_20260908_b62d.md (809fdc5fed0f9045eb1cd5c6355336e502465e6e), all-order series composition research_notes/1162_series_path_all_order_port_composition_20260908_b62d.md (5c47ed974533e5696e6849597b79cf0d9eb4b8fa), equal subdivision note research_notes/1162_all_order_equal_subdivision_schur_modes_20260908_b62d.md (fc60d438e8fdb7ce0f73f44b3214d50bfe1d454e) and matrix-Stieltjes note research_notes/1162_matrix_stieltjes_port_moments_20260908_b62d.md (02aa767fd04bbd7882b8b5182219318aad186f1a). Do not rerun their completed theorems. New question: can the one-shot six-coordinate quotient remain safe for future serial operations, and what if a future operation addresses a hidden individual edge?

## 2. The six-coordinate quotient is serial-safe for the beta2 language

Let r>0 be a path's total resistance, h its hidden vertex count, K(t)=r^(-1)J+tP-t^2Q+t^3T+O(t^4), J=[[1,-1],[-1,1]], P=P1, Q=P2, T=P3, and l(X)=1^T X 1. Put z=l(T). The frozen path identity gives h=l(P), h1=r P12, h2=h1^2-r Q12. The reduced state is (r,h,P,Q,z), six effective real coordinates at fixed r,h: two from P, three from Q, one from z. It is endpoint-labelled.

For serial A then B with joined vertex hidden, write KA=[[a,b],[b,d]], KB=[[e,f],[f,g]], Delta=d+e+t. Frozen exact Schur identity: KC11=a-b^2/Delta, KC12=-bf/Delta, KC22=g-f^2/Delta. Compute P_C,Q_C with coefficients through t^2 using only P,Q of both paths and the finite reciprocal recurrence. Define D0=1/rA+1/rB, D1=1+P_A22+P_B11, U=1+P_A12+P_A22+P_B11+P_B12, V=Q_A12+Q_A22+Q_B11+Q_B12. Then

z_C = z_A+z_B+2UV/D0+U^2 D1/D0^2.

Proof: put u=b+f+Delta, so l(KC)=l(KA)+l(KB)+t-u^2/Delta. Exactly u(0)=0, u=Ut-Vt^2+O(t^3), Delta=D0+D1t+O(t^2). The t^3 coefficient yields the displayed expression. In particular the two oriented directions of T in ker(l) cannot propagate into z_C through any number of serial joins. r_C=r_A+r_B and h_C=h_A+h_B+1. Reversal swaps 11 and 22 of P,Q, preserves z,r,h. Induction proves arbitrary finite serial closure, associativity on realizable states, and exact indistinguishability for all subsequent serial joins/reversals followed by a beta2 readout. This is a new safe-quotient proof beyond the previous conservative warning that the full oriented P3 was needed by the full port composition formula. It does NOT assert that the full oriented P3 can be reconstructed, or that all future matrix-valued observers are preserved.

## 3. Global cycle readout and exact update

For any cycle of labelled modules with at least two retained distinct vertices, split the cyclic list into two nonempty contiguous arcs and serially combine each arc; reverse one to orient both from the same first endpoint to the second. Let their reduced states be A,B. n=h_A+h_B+2, S=r_A+r_B, g=1/r_A+1/r_B, M=I+P_A+P_B, U=Q_A+Q_B, z=z_A+z_B. For symmetric two-by-two X,Y define B(X,Y)=X11 Y22+X22 Y11-2X12 Y12. Coarse Schur matrix =gJ+tM-t^2U+t^3(T_A+T_B)+O(t^4). Its first three determinant coefficients are

d1=g n, d2=det M-g l(U), d3=g z-B(M,U).

Let H1=h1_A+h1_B and H2=h2_A+h2_B+h1_A h1_B. From normalized hidden determinants, e1=H1+d2/d1 and e2=H2+H1 d2/d1+d3/d1. Therefore p2=e1^2-2e2= sum_{X=A,B}(2 r_X Q_X12-(r_X P_X12)^2)+(d2/d1)^2-2d3/d1. beta2=8p2/(n^2 S^2) by the frozen normalization. All are exact finite formal coefficients. The reduced packet list remains sufficient for arbitrary successive labelled replacements whose new path packets are supplied at the retained boundaries, concatenations and reversals. One cycle read uses O(number of retained modules) field operations; no bit-complexity improvement asserted. A replacement can preserve the original coarse total resistance. This does not implement an instruction selecting a hidden edge absent from the state.

## 4. Six effective scalar coordinates are necessary for arbitrary closure contexts

For fixed positive r and hidden count h of A, suppose A,A' are indistinguishable for beta2 when closed by every positive path B (same endpoint orientation). They have the same r,h. Fix B's total s and its hidden count k=6. The frozen all-order composition note's nonzero six-coordinate Jacobian at six hidden positions (1,4,8,13,19,26)/31 proves that the possible B packet contains an open set in the six independent coordinates at fixed s,k (positive rescaling preserves rank). Thus the polynomial difference of the p2 formula vanishes identically as a polynomial in B's P on l(P_B)=k, B's arbitrary symmetric Q and z_B. This uses that n,S are fixed for this comparison. For k=7 the same open-set claim follows by adding a seventh position tending to the left endpoint: at the endpoint its harmonic row is (1,0), its Green row/column vanish, so P_B shifts by diag(1,0) and Q_B,z_B are unchanged. The old six-by-six Jacobian has the same nonzero limit, hence remains nonzero at some strictly interior added position. The Jacobian here is an algebraic dimension argument about finite path parameters, not a derivative observable under refinement.

Write D=P_A-P_A', E=Q_A-Q_A', w=z_A-z_A'. Put M'=I+P_A'+P_B, U'=Q_A'+Q_B and DeltaDet=det(M'+D)-det M'. Subtract p2 formulas. The coefficients of an arbitrary symmetric variation Y of Q_B yield

B(D,Y)=[(DeltaDet-g l(E))/n] l(Y).

This implies adj(D) is a scalar multiple of the all-ones matrix, hence D=aJ for a real a. Then DeltaDet=a l(M')=a n and the displayed relation forces l(E)=0. In the remaining identity the Q_B dependent terms cancel. The only quadratic dependence on P_B is 2a det(M')/(g^2 n); take variation diag(1,-1) along l(P_B)=k, whose determinant coefficient is -1, to force a=0. Now the P_B-linear term B(M',E) must be constant on l(M')=n; therefore E=bJ. Since D=0 the residual p2 difference becomes exactly 2b(1/g-r)-2w/n. Keep s fixed but use k=6 and 7 to vary n. It follows w=0, then b=0 because 1/g-r=-r^2/(r+s) is nonzero. Hence P_A=P_A', Q_A=Q_A', z_A=z_A'. Conversely equality suffices by sections 2–3.

This identifies the exact contextual equivalence for the arbitrary two-arm closure language, not just independence of the larger full port. On a generic six-dimensional family (the frozen Jacobian witness), any continuous real-coordinate encoding that is sufficient for this language has dimension at least six at fixed r,h, by invariance of domain (a continuous injection into fewer coordinates would embed into the same dimension with image in a proper linear subspace). This dimensional conclusion is not asserted against arbitrary discontinuous real encodings, and requires availability of the stated closure contexts. In a restricted single fixed context a smaller quotient can exist.

## 5. Addressed hidden-edge refinement is genuinely a different future language

For a labelled positive weighted N-cycle (N>=3), suppose the allowed input is only the individual edge index j (even an edge hidden by the proposed state) and rational split fraction theta in (0,1): replace r_j by theta r_j and (1-theta)r_j. No fresh packet of the hidden path is supplied. Then all future beta2 responses uniquely determine the normalized ordered resistance vector (r_j/S)_{j=1}^N. In particular there is no bounded-dimensional continuous state independent of the number of hidden edges for this language.

Proof. The refined cycle has n=N+1 vertices and the same total resistance S. Its effective resistance matrix R(theta) has unchanged old-old entries; each new-to-old entry is d(S-d)/S, with d affine in theta and slope of magnitude r_j, since the new point lies strictly inside a fixed edge. This follows by the parallel-resistance formula for the two cycle arcs. Its theta^2 coefficient is -r_j^2/S in every new-to-old entry. New-new entry is zero. Write e for the coordinate vector of the new vertex, u=1-e, C=I-11^T/n and v=Ce. The theta^2 matrix coefficient is -(r_j^2/S)(u e^T+e u^T). Since Cu=-v, the centered coefficient is 2r_j^2 vv^T/S. The finite Laplacian pseudoinverse satisfies L^+=-CRC/2, directly from R_ab=L^+_aa+L^+_bb-2L^+_ab and L^+1=0. Thus L^+(theta) is a matrix polynomial of degree <=2 with leading coefficient -r_j^2 vv^T/S. As v^Tv=N/n, p2(theta)=Tr((L^+)^2) has fourth coefficient r_j^4 N^2/(S^2 n^2). Normalizing gives

[theta^4] beta2_j(theta) = 8 N^2/(N+1)^4 * (r_j/S)^4.

Five positive rational probes theta=1/6,2/6,3/6,4/6,5/6 give this coefficient exactly by 54 times the fourth forward difference. Since r_j>0, the positive fourth root recovers the normalized resistance. This holds for every j, so any future-sufficient state must distinguish the full labelled resistance vector. Conversely the normalized vector determines every further split and scale-free beta2. At fixed N,S the positive ordered simplex has dimension N-1; every continuous encoding sufficient for these operations needs at least N-1 real coordinates, by invariance of domain. Thus the six-coordinate state per collapsed path cannot satisfy the stronger addressed hidden-edge language in general. No claim of impossibility for arbitrary discontinuous encodings, nor for unlabelled or restricted equal-refinement input. The two languages must not be conflated: supplied replacement packet and addressed microscopic split instruction carry different information. This is a finite algebraic no-go, not a continuum derivative.

## 6. Admissibility and exact checks

Reuse the frozen matrix-Stieltjes block Hankel PSD theorem. Under the quotient the necessary 3x3 Gram matrix [[P,Q1],[1^T Q,z]] is PSD, and Q is PSD. This is a congruence of [[P,Q],[Q,T]] with diag(I,1), preserves endpoint signs, and yields z >= (Q1)^T P^(-1)(Q1) when P>0 (use the range/pseudoinverse condition for singular P). It is a necessary test, not a realization characterization.

Exact checker: ed42fc1d5aa9e8b4fcc5d82d0ebb8f0e1ec7cf8d:research_notes/portable_direct/2026-12-02_r1_1162_six_port_and_hidden_split_a9434666.js (blob d0da908c4ac29371804784c74986d3e3a131fd4c). Run in IO-free V8 via new Function(script + '; return run1162Checks();')(). Author ran before publication and on full immutable readback, matching results:
- 180 pair composition, 180 triple/associativity checks against independently formed harmonic-extension/Dirichlet-Green packets;
- 180 cycle coefficient/readout checks against independent rooted-forest deleted-edge sums;
- 900 compressed Gram principal-minor checks;
- 1032 addressed-edge fourth finite-difference tests on 96 deterministic rational cycles, all passed. These are regression checks, not the proof of the unbounded theorems.
- Fixed-total-resistance two successive unequal refinement example from three unit coarse edges: step 1 A=(1/3,2/3), B=(1/5,3/5,1/5), C=(1/7,2/7,4/7); step 2 supplies replacement components (1/12,1/4),(2/9,4/9) for A, (1/10,1/10),(1/5,2/5),(1/5) for B; C unchanged. Total S=3 both. Step1 n=8, e1=125711/66150, e2=6119443/4630500, p2=4237508251/4375822500, beta2=4237508251/315059220000. Step2 n=12, e1=33448469/11430720, e2=324491401/100018800, p2=10839588534433/5226454388736, beta2=10839588534433/846685610975232. Both exact packet results equal independent forest computations.

## 7. Evidence boundary and next

New: six-coordinate serial closure, global beta2 formula, contextual minimality, and full labelled normalized vector identifiability under addressed splits. Reuse the earlier BRC residual/observer principle and exact Schur, determinant-recovery, matrix-Stieltjes machinery. No positive scalar mass collapse, no claim of native typed BRC execution, no new classical angular compatibility, no priority or historical-first claim. Full task adjudication/independent review pending. Formal continuation read requested under original ID r1-a9434666-1162-continuation; latest observed QUEUED, no formal authority asserted. Owner list r1-a9434666-owner-list-v2 SUCCEEDED with total counts 38 BLOCKED,145 COMPLETE,20 DORMANT,349 NEEDS_DISPATCH, no LEASED count in the observed inventory. Own recovery confirmed original session, no own runs/uploads. No Task state mutation.

Next: independent review of the two exact future-language boundaries, then investigate restricted labelled refinement languages (e.g. uniform splitting on a retained module or finite families of addressed edges) and intermediate dimension bounds without redoing the completed equal-subdivision theorem. For a fixed cycle where arbitrary closure contexts cannot be chosen, the exact minimal per-module quotient may differ. The full mother remains OPEN.
