# QFT two-arm row consistency: exact Gram obstruction, weighted triangle repair and feedback holonomy

Date 2026-12-03 (Asia/Shanghai). Author: ChatGPT informed portable researcher, worker 6aca191dbd7c8191a2ba3714fcc5be7d, actual platform run b0fa5347-59f8-8332-9bd8-02a0f79b3dbd. Mother PO-QFT-NATIVE-APPROX-SAMPLING-20260927. Related Task RS-QFT-MASS-WEIGHTED-APPROX-CERT-20260927, publication TP2-96E6EEEAE62D04B03180. Native SID/activity unconfirmed; no native claim, no protected task update, no independent review. Equal-share reserve 49e386c0fdd032193ad83a572a4fae867a7f5768, start 693684836635ab9c2912c2eb9a136d26091e318f. Previous owner inventory request r2-342b16af-owner-read recovered SUCCEEDED with 552 tasks, no LEASED at its observation; new read r2-b0fa5347-owner-read was RUNNING at 22:13:06Z, not a fresh owner authorization.

## 1. Exact frozen inputs and what changes

- 86022c1ee4de09a9c9055f4c6806a5d35459edfc:research_notes/directed_recovery/20260927_C6438C/qft_row_queries/point_queries/MASS_WEIGHTED_APPROXIMATION_BOUND.md (blob 32b746b30b9a0602715e44c662cae5c5a15044a0); same commit qft_row_queries/README.md (c60da0b31a4024ecedc8aad8bb43d1333f0d2d38), definitions/RESIDUAL_FAITHFUL_DISCRETE_RELATIONAL_SYSTEM.json (de980f972de840c55d2535dbf4e40be7e03659ed).
- f3647b84b1306e2e86b116c104a913d0761d71a1:research_tasks/RS-QFT-MASS-WEIGHTED-APPROX-CERT-20260927.md (76a6aef211ee84a777baaa2050dc74feee1321d7).
- 3f96a994c136d05388eaade2d1eb9f5247e38614:research_notes/portable_direct/QFT_ONHOUR_EDGE_GAUGE_COHERENCE_CUT_20261202_adb3107a.md (32661959055dd6cb96daf9d7c1b401b89ca5613a), previous positive gauge and sign-cut results.
- 8cd411afd0d74800c34bd416255f7a3f90425adc:research_notes/driver/2026-12-02_portfolio_e37119_rotation3/qft.md (8c2c98432444f2f308afd442bd1468bace2c0aa7). Its abstract three-vertex identity-feedback example with target probabilities (1,1,1/2) proves inconsistency and a 1/10 lower bound when energies are equal. We sharpen that lower bound, remove equal-energy necessity, solve a weighted repair problem, and extend the obstruction to nonflat feedback.

All results below are SYMBOLIC AUTHOR PROOF inside the source two-arm algebra, or an explicitly identified abstract row-family relaxation of it. The continuous Hilbert embedding is an auxiliary proof of a kernel inequality, not a new physical coordinate, not a native propagation rule, and not a BRC execution. P000 and frozen inputs unchanged. No numerical reference run, pi/trigonometric expansion or non-BRC native computation has been performed. The original N21/a2/t4/D61 nonzero-feedback typed benchmark remains pending.

## 2. Energy-independent Gram theorem

Fix a public history and a finite set of labels. For a directed edge e:u->v, let T_e be a linear norm-preserving, invertible real orthogonal (or complex unitary) feedback map on the full common row carrier. The frozen source has one T_h at the fixed depth. Denote row by x_v, energy X_v=||x_v||². Write the two-arm plus probability p_e=1/2+Re<x_v,T_e x_u>/(X_u+X_v) on positive denominator, and 1/2 on a double zero. Define q_e=2p_e-1. Retain all labels and rows; no residual coordinate is deleted.

For a nonzero row x define a unit vector in an auxiliary real Hilbert space:
    Phi(x)(t)=sqrt(2) exp(-t||x||²) x, t>=0,
with the real part of the original inner product integrated over t. Its squared norm is 2||x||² integral_0^infty exp(-2t||x||²)dt=1.
For nonzero x,y,
    <Phi(x),Phi(y)> = 2 Re<x,y>/(||x||²+||y||²).
This follows by evaluating the elementary convergent integral. Phi(Tx)=T Phi(x) under the pointwise lift of any orthogonal/unitary T. If one row is zero, the target q is zero. At distinct zero vertices assign mutually orthogonal auxiliary unit vectors, orthogonal to the nonzero lift; extend feedback by identity on these extra coordinates. This realizes q=0 also between distinct double-zero endpoints. No claim for zero self-loops: those retain the original fair fallback separately.

Suppose the graph is flat: there are norm-preserving maps R_v with T_e=R_v R_u^{-1} on each edge. This includes identity feedback. Then z_v=R_v^{-1}Phi(x_v) are unit vectors, and q_e=<z_v,z_u>. In particular, the full symmetric matrix of all pairwise q-values has a positive-semidefinite (PSD) completion with unit diagonal, regardless of row norm variation. For graph cycles with inconsistent orientations or nontrivial feedback holonomy, the flat hypothesis must be checked, not inferred.

Conversely, in the abstract unrestricted real row model (no dimension, coordinate-ring, update-law or history-coupling restriction), any such unit-diagonal PSD completion gives a real Gram representation. Choose equal positive row energies and undo the frame transforms R_v (or work in the common frame). Then its edges have exactly the specified probabilities. If an equal-energy total mass M_h>0 is prescribed, choose each energy M_h/n. The converse is stated in a flat representation admitting the resulting Gram rank; if the actual carrier has smaller dimension, it is only a necessary relaxation.

Thus unknown or unequal row energy cannot repair an infeasible correlation matrix. With fixed nonzero energy labels, one can test the stronger raw Gram matrix G with diag G=X_v and G_uv=(X_u+X_v)(p_e-1/2) in the flat frame. Interval-valued p produces linear intervals for G_uv. The rank of G must additionally fit the actual realified row dimension. Zero-energy vertices enforce fair incident edges and can be removed from the raw Gram test. With no rank or row-domain constraint, PSD completion is sufficient in the real auxiliary model. A negative principal minor gives a local necessary obstruction, not an assertion of global native realizability when all tested minors are nonnegative.

For a flat triangle, put a=q_01,b=q_12,c=q_02. The exact rank-free criterion is a,b,c in [-1,1] and
    1+2abc-a²-b²-c² >= 0,
equivalently (c-ab)² <= (1-a²)(1-b²).
Proof: the unit-diagonal 3x3 Gram matrix is PSD iff all principal minors are nonnegative. This checks all minors, including boundary cases a=±1 or b=±1. At fixed nonzero known energies the analogous inequality uses normalized raw Gram entries, not the q-values without rescaling.

## 3. Sharp uniform repair of the saved triangle

Take the previous driver's target p_01=p_12=1, p_02=1/2. Let eta be a common bound on absolute probability error of any consistent row family on this flat triangle, allowing arbitrary unequal norms. For eta<1/2, q_01,q_12 >= 1-2eta and |q_02|<=2eta. Using the Gram theorem and Cauchy-Schwarz,
    2(1-2eta) <= <z_1,z_0+z_2> <= sqrt(2+2q_02) <= sqrt(2+4eta).
Squaring gives 1-10eta+8eta²<=0. Thus
    eta >= eta* = (5-sqrt(17))/8.
The same lower bound holds trivially if eta>=1/2.

Equality is attained in the unrestricted equal-norm two-real-dimensional auxiliary model. Let t=2eta*, take two unit endpoints z_0,z_2 with inner product t, and z_1=(z_0+z_2)/||z_0+z_2||. Then q_01=q_12=sqrt((1+t)/2)=1-2eta*, q_02=t. All three probability errors equal eta*. Such rows are deterministic functions of the public labels; they do not depend on private paths. This is a symbolic algebraic construction, not a statement of native coordinate realizability. In particular the old 1/10 necessary bound is strictly smaller than eta* (substitution in the polynomial gives a positive value at 1/10, and the smaller root lies above it). The result applies even when arbitrary nonzero row energies or zero rows are allowed, because the Gram theorem still gives the necessary inequality for nonself edges.

## 4. Exact mass-weighted repair on the same triangle

Let A,B,C>0 be fixed public edge weights. They may be the reference proposal masses, not masses recomputed from the approximate row. Define the weighted absolute discrepancy to the target above:
    L=A|p_01-1|+B|p_12-1|+C|p_02-1/2|.
For normalized weights this is the TV of the single-edge-label-plus-bit joint laws under the same label marginal. It is not automatically a terminal bit-marginal lower bound after future steps.

For fixed t=q_02 in [-1,1], maximize A q_01+B q_12 over the middle vector. By Cauchy-Schwarz the maximum is sqrt(A²+B²+2ABt), attained by choosing z_1 proportional to A z_0+B z_2. When that sum vanishes, the objective is zero for every z_1. Therefore the sharp rank-free minimum is
    L_min = (A+B-sqrt(A²+B²+2AB t*)+C t*)/2,
where
    t* = clip_[0,1] (((AB/C)^2-A²-B²)/(2AB)).
Proof: the cost at fixed t is half of A+B-sqrt(A²+B²+2ABt)+C|t|. On [-1,0] it is decreasing (the square root is nondecreasing and |t| decreasing). On [0,1] the function is convex, with derivative C-AB/sqrt(A²+B²+2ABt) before the factor 1/2. Its unique unconstrained critical point is the displayed value; clipping gives the minimum. This also handles critical points exactly on the boundaries. For t>=0 the maximizing sum is nonzero. If a weight vanishes the corresponding optimization can be treated directly; the formula here assumes all positive.

In particular, if C>=AB/sqrt(A²+B²), t*=0; if C<=AB/(A+B), t*=1. This explicitly identifies the weight-price transition at which a consistent row should spend error on the closing edge rather than the two deterministic target edges. For the previous driver's uniform label weights A=B=C=1/3, t*=0 and
    L_min=(2-sqrt(2))/6.
An equal-norm rank-two witness is two orthogonal endpoints and their normalized sum. This is different from the minimax optimizer: in the weighted-TV optimum the fair edge is exact and the two deterministic edges are both altered. The lower bound holds for arbitrary energies and the witness is within the unrestricted auxiliary model. If the actual native carrier or exact row energies are restricted, the true repair cost can be higher. The formula pays only the irreducible probability inconsistency, not the cost of evaluating full rows.

## 5. Nonflat ordered feedback: cycle holonomy

Take a simple directed cycle 0->1->...->m->0 (m>=2), with edge feedback T_1,...,T_m and T_0 closing. Let U_i=T_i...T_1, U_0=I, H=T_0 U_m. This is the actual ordered product, not an assumption of commutation. For the frozen one-depth uniform feedback, H=T_h^(m+1). Assume the base row is nonzero. Set z_i=U_i^{-1}Phi(x_i), with zero rows extended as above. Then path q_i=<z_i,z_(i-1)>; closing q_c=<z_0,H z_m>. Let delta_i=1-p_i>=0.

The exact path identity is ||z_i-z_(i-1)||=2 sqrt(delta_i). By telescoping and Cauchy-Schwarz,
    |q_c-<z_0,H z_0>| <= 2 sum_i sqrt(delta_i).
Moreover the base energy cancels in the lift: <z_0,H z_0>=Re<x_0,H x_0>/X_0. If [ell,u] bounds the Rayleigh range of the self-adjoint realified symmetric part (H+H*)/2 on the permissible row space, then
    dist(p_c,[(1+ell)/2,(1+u)/2]) <= sum_i sqrt(delta_i).
If the admissible rows span a restricted nonlinear set, use any sound enclosing Rayleigh interval; the interval alone need not imply attainability.

If all path p_i=1 exactly, the original identity
    2(1-p_i)(X_i+X_(i-1))=||x_i-T_i x_(i-1)||²
forces x_i=T_i x_(i-1) and equal nonzero energies. Hence the closing bit is precisely the base holonomy Rayleigh readout. Conversely in the unrestricted full linear row space, every Rayleigh value between the extreme eigenvalues of the symmetric part is achieved by a nonzero vector (take a linear combination of extreme orthogonal eigenvectors), and propagate that row along the path. This is a necessary-and-sufficient abstract exact-path criterion. It separates a genuine ordered feedback obstruction from an apparent inconsistency obtained by incorrectly setting T=I. If path errors are at most eta and closing target p* must be approximated within eta, then
    dist(p*,[(1+ell)/2,(1+u)/2]) <= eta+m sqrt(eta).
For H=I, the stronger bound 1-p_c <= (sum_i sqrt(delta_i))² follows from the squared endpoint distance. For H=-I and all rows nonzero the analogous bound is p_c <= (sum_i sqrt(delta_i))². The latter uses sign reversal on the whole lifted nonzero-row carrier, not on auxiliary zero-row basis vectors.

No native feedback spectrum or cycle length has been computed here. A sound [ell,u] must be provided by an actual typed source certificate or proven from its exact symbolic operator. For nonflat H, applying the flat Gram test to untransported q is not valid.

## 6. Verification scope, cost and next unit

Author proof checked algebraically: the normalized kernel is PSD by an explicit unit embedding, all 3x3 principal minors are characterized, Cauchy-Schwarz lower bounds have matching constructive witnesses, weighted objective reduces to a one-variable convex minimization, and holonomy uses the source's ordered composition. No machine test or independent review is claimed. The two-real-dimensional Gram witnesses are only auxiliary row-vector realizations; not native two-dimensional spatial planes. No independent classical reference calculation or native experiment was run.

A triangle obstruction needs three certified probabilities and, for flatness, a certified feedback product/frame relation. Checking the determinant uses a constant number of exact scalar operations (for rational inputs the determinant is a rational inequality); bit complexity includes the input lengths. The weighted symbolic optimum uses a fixed number of field/root operations, but realizing the auxiliary row or checking interval certificates on an entire history-label graph is separately charged. PSD completion with unrestricted ranks is not a certificate of native typed realizability, and assembling the matrix can itself require the full history x label scan. The project hard target of a low-total-cost native approximation certificate is therefore still OPEN.

Next when reallocated: obtain the original typed N21/a2/t4/D61 feedback and exact residual rows from the frozen BRC interface, identify actual P_i cycles and ordered H, and certify a nontrivial Rayleigh interval or flat cycle using actual typed operations. Then apply the symbolic tests to a public deterministic approximate full-row evaluator and charge certificate generation, verification, full label acquisition, bit lengths and actual query costs. Preserve cross-history kernel and mass-weighted error bounds; no claim of general Shor speedup. Activity association/native run/independent admission pending. Do not redo the previous gauge or point-query obstruction or the sharp triangle proof unless a genuine independent review is assigned.
