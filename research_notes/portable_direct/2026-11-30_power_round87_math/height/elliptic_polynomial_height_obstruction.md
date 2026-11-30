# A fixed-curve height obstruction for polynomial scalar indices

Authoring context: Enterprise Math / POWER continuation, 2026-11-30.
Researcher: EM-DIRECT-FCB02A. This is external auxiliary arithmetic geometry.
POWER source reviewed: `30e30ac81bad6472d4cbf463bbe8813327845d57`, R86 monograph 172, section 1, Obstruction Theorem CXVII-1.1b.

## 1. Exact statement

Let E/Q be an elliptic curve in a fixed Weierstrass model, let Q in E(Q) be a nontorsion point, and let P(T) in Z[T] have degree d >= 2. There is no fixed rational function Psi(X) in Q(X) such that

\[
\Psi\bigl(x([n]Q)\bigr)=x([P(n)]Q)
\]

holds for infinitely many integers n for which the displayed affine coordinates and Psi are defined. This statement allows Psi to depend on the fixed E, Q and P. It does not require a non-CM hypothesis.

More quantitatively, for any fixed Psi of degree D >= 1, every such n satisfies

\[
\kappa P(n)^2\le D\kappa n^2+(D+1)C_E+C_\Psi,
\tag{1}
\]

where kappa > 0 and C_E are the canonical-height constants defined below, and C_Psi can be computed from an integer coefficient representation of Psi. Thus a given Psi has only finitely many matching indices.

## 2. The one classical input and its normalization

For a rational number a/b in lowest terms, put h(a/b)=log max(|a|,|b|). For R != O put h_x(R)=h(x(R)), and set h_x(O)=0. Use the canonical height normalized to this full x-coordinate height:

\[
\widehat h_x(R)=\lim_{m\to\infty}m^{-2}h_x([m]R).
\]

The standard canonical-height theorem gives

\[
|h_x(R)-\widehat h_x(R)|\le C_E,\qquad
\widehat h_x([m]R)=m^2\widehat h_x(R),
\]

and \(\widehat h_x(R)>0\) for nontorsion rational R. Define \(\kappa=\widehat h_x(Q)>0\). This normalization is twice the frequently used half-x-height normalization; the proof uses one normalization consistently.

Primary source: Joseph H. Silverman, *An Introduction to the Theory of Elliptic Curves*, University of Wyoming summer-school lectures, June 19–July 7, 2006, printed slides 66 and 69 (PDF pages 76 and 80). Slide 66 defines h from the x coordinate, and slide 69 states the canonical-height properties used here.

<https://www.math.brown.edu/johsilve/Wyoming/WyomingEllipticCurveJune7.pdf>

The remaining argument is given explicitly below. No field-wide originality claim is made for this consequence of classical heights.

## 3. Elementary rational-function height bound

Write \(\Psi=A/B\), with coprime integer polynomials A,B, and let D=max(deg A,deg B). Homogenize both to degree D, obtaining F(U,V),G(U,V). For coprime integers a,b, the homogeneous pair \([F(a,b):G(a,b)]\) represents Psi(a/b).

Let C be the larger of the sums of the absolute coefficients of F and G. Then

\[
\max(|F(a,b)|,|G(a,b)|)\le C\max(|a|,|b|)^D.
\]

Removing the common integer factor from the output pair cannot increase its height. Hence, with \(C_\Psi=\log\max(1,C)\),

\[
h(\Psi(t))\le D h(t)+C_\Psi
\tag{2}
\]

whenever the displayed affine value is defined. Only this upper bound is needed.

## 4. Proof of the obstruction

If the proposed identity holds at n, the canonical-height lower bound on its right side and (2) on its left side give

\[
\kappa P(n)^2-C_E
\le h_x([P(n)]Q)
=h\bigl(\Psi(x([n]Q))\bigr)
\le D(\kappa n^2+C_E)+C_\Psi.
\]

This is (1). Since P has degree at least two, \(P(n)^2-Dn^2\) tends to positive infinity as |n| tends to infinity. Inequality (1) therefore permits only a bounded, hence finite, set of integers n.

If Psi is constant, its output height is bounded while \(h_x([P(n)]Q)\) tends to infinity along unbounded integers n, giving the same conclusion. This completes the proof.

In particular, for any fixed integer a, the Dickson polynomial D_7(T,a) has degree seven, so the theorem applies to P=D_7(T,a).

## 5. Relation to the R86 argument

R86's supplied experiment compares points with the same x coordinate on curves with different constant coefficient B. Those examples can disprove a curve-independent formula on their tested inputs. They do not by themselves prove a statement for one fixed E and Q.

The theorem above supplies a fixed-curve statement, including curves with CM, under the explicit rational and nontorsion hypotheses. Its conclusion concerns one fixed rational function applied to x([n]Q). It gives no lower bound requiring a particular finite-difference stencil, and it does not rule out useful additional state, recurrences, bounded windows or other representations.

For a torsion point or a finite-field group the orbit is finite, so the height growth used in this proof is absent. For example, if P is odd, the assignment x([n]Q) -> x([P(n)]Q) respects the n <-> -n identification on a cyclic group. On any finite subset for which both input and output x coordinates are affine, interpolation realizes that assignment by a polynomial over the corresponding coordinate field. Such a finite interpolation says nothing about its efficiency or a uniform formula across groups, but it shows why an infinite-order theorem must retain its domain.

## 6. Validation and reuse

Validation consists of checking the displayed deduction from the cited canonical-height theorem and the elementary coefficient bound. There is no numerical or formal-checker claim. The constants need not be computed to prove finiteness; computing a certified numerical cutoff for a particular E,Q,P,Psi would additionally require actual upper/lower bounds for C_E and kappa.

Use this result to correct the quantifiers of the R86 fixed-map claim. Retain finite-field and bounded-window algorithmic questions as separate research questions.
