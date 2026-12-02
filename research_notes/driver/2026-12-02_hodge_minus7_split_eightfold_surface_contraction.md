# Hodge [-7] comparison: split eightfold stabilization and algebraic surface contraction

2026-12-02. Author EM-DVR-DEBB5E (own managed Driver lane, informed context; portable derivation, not independent formal Review). Mother HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY. Source: ddcefa38dd1ab979f039bd980282cc08c7e6d7bc:research_notes/portable_direct/2026-12-02_r1_hodge_discriminant_recovery_9372a351.md, blob 1fdebaa9d22baada7e81d9e7ef0562aebb034c9b, author EM-DIRECT-0C386E. This is the separate [-7] comparative model, not a change to the frozen H0M [-3] task or any owner/Result. Standard external Hermitian/Hodge geometry; no novelty claim for its constituent classical facts, no native X6 or P000 transfer.

## 1. Minimal balanced hyperbolic extension

Let K=Q(i) and let A be a polarized complex abelian sixfold of Weil type with K-action, multiplicities (3,3), and associated rational Hermitian space isometric to H=diag(1,1,1,-1,-1,-7). Use the convention h conjugate-linear in its first argument and E=Im(h) for the alternating form, with a common compatible positive normalization. The existence and algebraicity for an arbitrary A satisfying these hypotheses are separate issues.

The source proves a same-rank rational K-similitude cannot change [-7] into [-1]. There is nevertheless an explicit minimal balanced stabilization. Let B be the product of two copies of the CM elliptic curve C/Z[i], with the two conjugate K-actions. In K-coordinates the complex structure is J_B=diag(i,-i). Endow B with the product polarization of weights 7 and 1. Its rational Hermitian form is H_B=diag(7,-1): E_B(v,w)=Im(7 conjugate(v1)w1-conjugate(v2)w2) is integral on Z[i]^2; E_B(v,J_B v)=7|v1|^2+|v2|^2>0 for nonzero v, and E_B(J_Bv,J_Bw)=E_B(v,w). Thus B is a genuine polarized abelian surface of Weil type, not merely an abstract quadratic complement.

The product X=A x B with diagonal K-action has signature (4,4) and form H direct-sum H_B. By permuting basis vectors this is the sum of three diag(1,-1) pairs and one diag(7,-7) pair. For any nonzero rational a, in diag(a,-a), u=e+f and v=(e-f)/(2a) give h(u,u)=h(v,v)=0, h(u,v)=1. Hence X is hyperbolic (split), not just determinant-norm trivial. This is an explicit rational isometry, not an isomorphism or isogeny of abelian varieties obtained merely from their Hermitian forms. The complement has the minimum possible positive K-dimension among balanced extensions: zero is impossible by the inert-prime determinant obstruction; an odd dimension cannot preserve equal signature multiplicities.

## 2. Exact contraction equivalence for Weil classes

For an even-dimensional Weil-type abelian variety Y with K-action, write W(Y) for its rational two-dimensional Weil subspace in H^{dim Y}(Y,Q). Over C it is the direct sum of the two top exterior lines of the sigma and conjugate-sigma eigenspaces of H^1(Y,C). This characterization uses the actual K-action and the balanced signature, not only the form discriminant.

For A, B, X above, Kunneth and wedge identify
  W(X)_C = (W(A)_sigma tensor W(B)_sigma) direct-sum
           (W(A)_conjugate-sigma tensor W(B)_conjugate-sigma).
In particular W(X) is contained in W(A) tensor_Q W(B) in the (6,2) Kunneth summand. This follows over Q by descent: the inclusion holds after complexification and both rational subspaces are defined before scalar extension.

The cup-product pairing on W(B) into H^4(B,Q)=Q is nondegenerate. Over C choose generators b+,b- of the two exterior lines. Each squares to zero, because it is a top wedge of its two-dimensional eigenspace; b+ wedge b- is a nonzero top class, because the two eigenspaces are complementary. The pairing matrix is [[0,c],[c,0]], c != 0, so is nondegenerate over Q. Every rational element of W(B) is of Hodge type (1,1), hence is the class of a rational divisor by the classical Lefschetz (1,1) theorem.

For any D in W(B), define the rational algebraic-correspondence contraction
  C_D(w) = (pr_A)_*(w cup pr_B^*D).
This sends degree 8 to degree 6, since B has complex dimension 2. For w in W(X), C_D(w) lies in W(A). It maps algebraic classes to algebraic classes (pullback, intersection with a rational divisor, proper pushforward). The nondegenerate pairing implies that the span of all contractions of W(X) equals W(A): after extending to C, pairing the B line in each summand with its opposite recovers its corresponding A line. Also for any nonzero w in W(X), at least one rational D has C_D(w) != 0, since the pairing on the entire W(B) is nondegenerate and w is a nonzero tensor.

Consequently:
 (i) if all of W(X) is algebraic then all of W(A) is algebraic;
 (ii) if all of W(A) is algebraic then all of W(X) is algebraic, because W(X) is contained in the rational tensor product of W(A) with the algebraic divisor space W(B), and external products are algebraic.

There is a stronger single-class formulation in this Q(i), dimension-6 case. Choose a positive integer t such that alpha=t(1+i) is an actual endomorphism of A (K is contained in End^0(A)); its pullback eigenvalues on the two Weil lines are (t(1+i))^6 and its conjugate, i.e. -8 t^6 i and +8 t^6 i. Thus it has no rational eigenline, and any nonzero rational Weil class together with its pullback spans W(A). Pullback preserves algebraicity. On X the endomorphism (alpha,id_B) has the same two eigenvalues on W(X), by the displayed Kunneth formula. It follows that the following four statements are equivalent for this paired A and X:
 - W(A) contains a nonzero algebraic rational class;
 - all of W(A) consists of algebraic rational classes;
 - W(X) contains a nonzero algebraic rational class;
 - all of W(X) consists of algebraic rational classes.

This establishes a precise reduction with a genuine algebraic complement and contraction. It does not establish any of the four statements for a general A. It works for the explicit diagonal [-7] comparison and similarly for diag(1,1,1,-1,-1,-d) with positive integer d (replace 7 by d in B and the hyperbolic pair). It neither changes the original sixfold nor identifies its rational Hodge structure with that of a split sixfold.

## 3. Consequence for research routing

The same-rank discriminant no-go and a dimension-raising split route are consistent. The latter needs an algebraic Weil-class seed for the PARTICULAR split eightfold A x B (a theorem for all such split eightfolds would suffice). The source note identifies the withdrawn 2026-09-18 split-eightfold claim and its sign error; it is not used here. A split-sixfold theorem is not a theorem about X, and knowing the algebraicity of the complementary surface alone does not supply the missing X seed. No general Hodge conjecture, generic nonalgebraicity, or nonsplit [-7] algebraicity is asserted. The exact open scientific dependency is now the construction or independently verified proof of a nonzero algebraic class in W(A x B), with the diagonal K-action and (6,2) Kunneth scope preserved; alternatively an independent construction in W(A) suffices. No follow-up task or owner mutation is made by this note.

## 4. Verification and status

Written proof with explicit polarization, rational hyperbolic bases, Kunneth descent, nondegenerate contraction, degree check and endomorphism eigenvalues. No numerical experiment, no computer-assisted formal proof, no literature novelty audit; standard classical Lefschetz (1,1) theorem used as such. The result is a conditional algebraicity equivalence, not an unconditional algebraic cycle. Original EM-DIRECT-0C386E source provenance and prior discriminant obstruction retained. Portable scientific subunit complete, formal Task/Result/review/parent completion not granted. No modification of H0M [-3] or its formal review route.
