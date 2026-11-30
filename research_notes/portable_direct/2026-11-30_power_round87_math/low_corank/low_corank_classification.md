# Complete recovery for quadratic Veronese input corank at most three

Date: 2026-11-30. Task: `RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129`.

This is an external auxiliary algebra result over characteristic zero. Its variables are polynomial coordinates, with no assertion that they are native X6 spatial coordinates. This note advances the actual low-corank portion of the task. It reuses the previously published finite-quotient certificate checker and does not repeat the earlier degree-seven family, whose input corank was seven.

## 1. Precise input and theorem

Let

\[
P_{\leq2}=\mathbb Q[x_1,\ldots,x_n]_{\leq2},\qquad
N=\binom{n+2}{2},\quad n\geq1.
\]

The input is any finite list of rational polynomials \(f_1,\ldots,f_m\) of total degree at most two. Form their coefficient matrix \(A\) in the **complete** monomial list consisting of the constant, all linear monomials, and all quadratic monomials. Put

\[
V=\operatorname{span}_{\mathbb Q}\{f_i\},\qquad
r=N-\operatorname{rank}A=\dim\ker A,
\qquad I=(f_1,\ldots,f_m).
\]

Thus \(r\) is an input row-space codimension. It is not defined as the dimension of the quotient algebra.

**Theorem.** If \(r\leq3\), precisely one of the following occurs:

1. \(I=(1)\), with an explicit unit-ideal identity.
2. \(\mathbb Q[x_1,\ldots,x_n]/I\) is nonzero and finite-dimensional, of length \(1\leq\mu\leq r\). One can recover its full multiplication algebra, including nonreduced multiplicities, using rational linear algebra on a space of dimension at most three.
3. \(I\) is exactly the vanishing ideal of a rational affine line. Its quotient algebra is \(\mathbb Q[t]\), and necessarily \(r=3\).

In particular, a finite complex solution set has at most \(r\) distinct points. The positive-dimensional alternative contains the entire line with its reduced scheme structure: an extra isolated point or an embedded thickening does not occur in this input scope.

The classification, the ideal, and the recovered algebra are unchanged by any invertible rational change of input row basis or by adding redundant rows. Integer boxes and polynomial congruences can be applied completely after this algebraic classification.

## 2. Affine reduction leaves at most two variables

Let \(P_{\leq1}\) be the affine-linear polynomial space. Then

\[
\dim(V\cap P_{\leq1})
\geq\dim V+\dim P_{\leq1}-\dim P_{\leq2}
=n+1-r.
\]

If these affine-linear equations are inconsistent, their rational row span contains a nonzero constant and supplies the unit witness. Otherwise their common affine space has dimension

\[
k=n-\dim(V\cap P_{\leq1})\leq r-1\leq2.
\]

Solve them by rational row reduction, choosing the free parameters among the original coordinates. Write

\[
x_i=c_i+\sum_{j=1}^{k}b_{ij}y_j.
\]

Restriction to this affine space is a surjective map

\[
\rho:P_{\leq2}(x)\longrightarrow P_{\leq2}(y).
\]

Consequently

\[
\operatorname{codim}\rho(V)\leq r.
\]

The eliminated affine-linear relations belong to the original ideal. Therefore the substitution identifies the original quotient with the quotient by the restricted polynomials; it is not merely a necessary-condition projection. If the restricted row space now has further affine-linear relations, eliminate them too. Each nonterminal step removes at least one variable, so this process terminates. Every resulting row identity is retained in the original generators.

The remaining row space \(V'\) contains no nonzero affine-linear polynomial.

### No remaining variable

The remaining equations are constants. They certify either the zero ring or a single rational point.

### One remaining variable

Projection to the quadratic homogeneous coefficient is injective on \(V'\), since its kernel would be an affine-linear relation. Hence \(\dim V'\leq1\).

If \(V'=0\), there are no remaining equations and the original ideal is exactly the affine-line ideal. Since restriction has codimension three in \(\mathbb Q[t]_{\leq2}\), this forces \(r=3\).

Otherwise \(V'\) is spanned by one monic quadratic \(g(t)\). The quotient is \(\mathbb Q[t]/(g)\), of length two, with its usual companion multiplication matrix. Repeated and irreducible quadratics are retained exactly.

### Two remaining variables

Now \(\dim P_{\leq2}(s,t)=6\). The restricted row space has dimension at least \(6-r\geq3\). Its projection onto the three-dimensional homogeneous quadratic space is injective, because no affine-linear relation remains. Thus

\[
r=3,\qquad\dim V'=3,
\]

and the quadratic projection is an isomorphism. Rational row reduction supplies exactly three relations

\[
q_{20}=s^2-\ell_{20}(s,t),\quad
q_{11}=st-\ell_{11}(s,t),\quad
q_{02}=t^2-\ell_{02}(s,t),
\]

where each \(\ell\) is affine-linear. Every polynomial therefore reduces to the span of \(1,s,t\). This proves the finite length bound of three, but the three provisional vectors need not be independent. The following quotient finds every further relation exactly.

## 3. The invariant commutator quotient

Set \(E=\mathbb Q^3\) with basis \(e_0,e_s,e_t\), corresponding to \(1,s,t\). Form column multiplication matrices \(T_s,T_t\) by

\[
T_s e_0=e_s,\quad T_t e_0=e_t,
\]

and use the three quadratic reductions for their other columns. These provisional matrices need not commute.

Let \(W\) be the smallest vector subspace of \(E\) that contains every column of

\[
C=T_sT_t-T_tT_s
\]

and is invariant under both \(T_s\) and \(T_t\). Obtain \(W\) by adjoining independent columns and their images until the dimension stops growing. Only a three-dimensional space is involved.

**Claim.** There is a canonical algebra isomorphism

\[
\boxed{\mathbb Q[s,t]/(q_{20},q_{11},q_{02})\simeq E/W.}
\]

The product on \(E/W\) is the one induced by polynomial multiplication; it is not coordinatewise multiplication on a product of fields.

**Proof.** Let \(B\) denote the polynomial quotient and let \(\pi:E\to B\) send the three basis vectors to \(1,s,t\). The quadratic reductions give

\[
\pi(T_s v)=s\pi(v),\qquad\pi(T_t v)=t\pi(v).
\]

They also show that \(\pi\) is surjective. Thus every commutator column lies in \(\ker\pi\), and this kernel is invariant under both provisional matrices. Hence \(W\subseteq\ker\pi\).

On \(E/W\) the induced matrices commute. The map

\[
p\longmapsto p(\overline T_s,\overline T_t)\overline e_0
\]

annihilates the three original quadratic relations. Commutation extends their annihilation to all polynomial multiples, so this map factors through \(B\). It is inverse to the map induced by \(\pi\): both composites fix \(1,s,t\) and their corresponding vectors. This proves the claim.

If \(W=E\), the quotient is zero. Otherwise a complement to \(W\), chosen to contain \(e_0\), gives a genuine basis and commuting multiplication matrices. The quotient retains nilpotents, so the dimension is scheme length rather than merely the number of distinct roots.

In every finite case the quotient is generated as a vector space by the image of \(P_{\leq2}/V\). Consequently its length is at most the original input corank \(r\), proving the stronger bound in the theorem.

## 4. Explicit identities in the original input generators

The implementation carries original-generator witnesses through every operation.

Affine row reduction records the rational coefficients of each linear relation. For an elimination \(x_j\mapsto h\), the identity

\[
p-p|_{x_j=h}=(x_j-h)q
\]

is exact polynomial division; it updates the witness for the restricted row and the original-coordinate parameterization.

For the two-variable step, let \(\phi:E\to\mathbb Q[s,t]\) send a vector to its affine-linear polynomial. The initial border witnesses are vectors of polynomials \(H_{i,j}\) satisfying

\[
x_i b_j-\phi(T_i e_j)=\sum_a H_{i,j,a}f_a,
\quad x_i\in\{s,t\},\quad b=(1,s,t).
\]

For the \(j\)-th commutator column, a witness is

\[
tH_{s,j}-sH_{t,j}
-\sum_k(T_t)_{kj}H_{s,k}
+\sum_k(T_s)_{kj}H_{t,k}.
\]

If \(\phi(v)=\sum_a h_a f_a\), an invariant-closure image \(T_i v\) has witness

\[
x_i h-\sum_jv_jH_{i,j}.
\]

Thus the whole subspace \(W\) comes with explicit original-ideal identities. When the unit is in \(W\), linear algebra produces \(1=\sum_a h_a f_a\). Otherwise quotient reduction produces every border identity for the final basis, including multiplication by every original coordinate.

The resulting finite certificate is checked by the previously published routine: all border identities, commutation, generator annihilation, and cyclic basis normalization are verified exactly. In the line case, all identities

\[
x_i-(a_it+b_i)=\sum_a h_{ia}f_a
\]

and the vanishing of every \(f_a\) under the full parameterization are checked. Together these verify ideal equality in both directions.

## 5. Complete integer recovery, boxes and congruences

### Finite algebras

Use the already published finite-certificate point reader. Every integer coordinate must be an integer root of the relevant multiplication matrix's characteristic polynomial. Intersect the corresponding **joint transpose eigenspaces** to retain joint consistency. The unit is cyclic, so every nonzero joint eigenvector normalizes to an evaluation vector. This gives all distinct integer points, including points on nonreduced components. Multiplicities remain recorded by the algebra rather than being repeated in the point list.

Apply the original closed coordinate box and original integer-polynomial congruences to those exact points.

### Rational affine lines

The parameter \(t\) is one of the original coordinates, so every integer point has \(t\in\mathbb Z\). Write each coordinate as \(a_it+b_i\). Choosing a positive denominator \(D_i\) gives

\[
A_it+B_i\equiv0\pmod{D_i}.
\]

Each linear congruence is either inconsistent or reduces to a residue class. The generalized Chinese remainder theorem combines them. The complete integer locus is empty or

\[
\boxed{\boldsymbol x=\boldsymbol u+k\boldsymbol v,\qquad k\in\mathbb Z,}
\]

with \(\boldsymbol u,\boldsymbol v\in\mathbb Z^n\). A finite closed coordinate box gives an exact closed integer interval for \(k\), using rational ceilings and floors. Every additional polynomial congruence becomes an integer polynomial congruence in \(k\). The implementation can return this compact exact description or enumerate the finite interval with all requested congruences retained.

No sampling or fixed search cap is used for this declared input class.

## 6. Boundary at input corank four

In two variables, take

\[
I=(xy,\;x(x-1)).
\]

The two input rows are independent in the six-dimensional full quadratic monomial space, so \(r=4\). Its zero set is

\[
\{x=0\}\ \cup\ \{(1,0)\},
\]

an affine line plus a separate point. The \(r\leq3\) classification therefore has a concrete scope boundary. The reference solver reports this input as outside its proved scope.

## 7. Cost and input boundary

The small final algebra does not remove the input cost. The full coefficient matrix has \(m\) rows and \(N=\binom{n+2}{2}\) columns. Finding its rank and affine-linear row intersection requires exact rational row reduction; coefficient bit lengths matter. The reference implementation augments that matrix with an identity matrix to preserve sources, so its first augmented matrix has size \(m\times(N+m)\). Affine substitution and any subsequent row reduction also contribute to the cost.

After this reduction, the invariant-quotient stage uses matrices of size at most three and retains at most three independent relation vectors. In a finite case, each coordinate characteristic polynomial has degree at most \(\mu\leq r\). The simultaneous eigenspace construction retains at most \(\mu\) nonzero branches at each coordinate, since different eigenvalue prefixes have linearly independent joint eigenspaces. The number of actual distinct points is at most \(\mu\).

For the line alternative, the compact lattice and congruence description is exact even for a very large box. Explicit point enumeration takes work proportional to the number of integer parameter values tested; no constant candidate bound is claimed for a positive-dimensional line.

The input consists of the already justified exact polynomial equations, or their exact vanishing matrix. Constructing that matrix from a number-theoretic instance remains a separate part of the parent algorithm. The present theorem establishes the complete recovery cost and output for its declared input class.

## 8. Implementation and focused verification

Files:

- `low_corank_veronese.py`: exact classifier, original-generator certificates, line CRT/box/congruence interface.
- `verify_low_corank.py`: focused regression script.
- `low_corank_verification.json`: exact outputs and certificates from that script.

Dependency: `certified_quotient.py` from the previous Source-published return, commit `79aae2f81aafc231ec43b366c1cc578e3c34c8ac`, path `research_artifacts/mcp/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129/MCP-e36d62c8a4d34974bb72b0e8105da257/33252e3fff6ad90039ba/certified_quotient.py`. This bundle includes the unchanged original bytes beside the new module solely as a portable dependency. Its previous scientific scope is unchanged.

The script completed 14 exact cases under SymPy 1.14.0:

1. The previously published three-point triangle, input corank three.
2. An invertible input row-basis change of that same problem.
3. A nonreduced length-three point.
4. A noncommuting provisional basis whose correct quotient has length two.
5. A noncommuting provisional basis whose correct quotient has length one.
6. A unit ideal detected by commutator closure, with explicit identity for one.
7. A finite quadratic algebra with irrational points and no integer point.
8. A three-variable input of corank two with two prescribed integer points.
9. Box and congruence filtering of that finite input.
10. A rational affine line with nontrivial integrality CRT, finite box and polynomial congruence.
11. A rational affine line whose coordinate-integrality congruences are inconsistent.
12. A four-variable input of corank one.
13. Input corank zero.
14. One variable with no equations, giving the full line.

The corank-four line-plus-point example was also checked as an out-of-scope input. Tests verify the original-generator certificates; no polynomial-system solver is used as the implementation's oracle. The implementation uses no Groebner computation and no Macaulay degree loop. This report is author-checked mathematics and computational evidence; independent admission and POWER integration retain their actual separate statuses.
