# Rank-five odd selector at a ramified modular chart: indicial limits and exact orbit-rank obstruction

Date 2026-12-02 UTC (2026-12-03 Asia/Shanghai). Mother EM-PI-POWER-SPECTRAL-SELECTOR. Informed independent PORTABLE author: actual ChatGPT TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4; native Researcher-ID/Activity association unconfirmed. Platform run 3136d99a-29dc-832f-921c-5cd202e17ee7. Reservation ad6890076921f8349cae6a470f986c36a571b0a3 and STARTED 11b77386f7fd4ec8c4a60c0073462a9f59ed9d2e, immutable ledger bytes verified. No formal Task/CLAIM/Result/review is acquired. This is a classical local analytic chart, not a native X6/typed BRC experiment; P000 unchanged.

## Sources and inherited scope

- Highest selected portable frontier: 6812fcbbf9e3d87549549beb04eb55775c342abc:research_notes/portable_direct/2026-12-02_r6_1195_mobius_selector_hidden_eichler_residual_6714c896.md, blob 62ef55ccc26589ff11682e6f023483712e25510e, full read. Inherited exact Möbius transport, missing B residual, ordinary chart criterion; its fixed-point warning motivates this note.
- 023db57a25fa015ecc1b6770396e867f4c7df8c3:research_notes/portable_direct/2026-12-01_r1_1195_phase_corrected_selector_and_arithmetic_residual.md, full read. Inherited frozen-phase CP19 selector formulas.
- Frozen task TP2-C107B5EB1A53099EECB1 / RS-1195-RANK5-SELECTOR-GALOIS-CLASSFIELD: 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/1195_RANK5_SELECTOR_GALOIS_CLASSFIELD_GEN2_20260909.md; at same pin, full reads of research_notes/1195_research_handoff_index_20260909.md (blob e157e3b35691a5928346c97713560a305732028e) and research_notes/1195_research_handoff_postcp16_20260909.md (blob 7a8f7e1c131ad0e654ab508b63a896a8e7a5c6d1). CP17--19 consumed through these sources and the two already published derivations; original issue comments/external paper not independently reread this round.
- Current control: docs/PORTABLE_RESEARCH_PROTOCOL.md and docs/RESEARCH_CONTINUATION_PROTOCOL.md; global entry same immutable snapshot 80631516cd275d66392866ad1154eae212f4e0d2 (entry blobs a51caacd85a59f4764d14eac868e5197cae2438f and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613). Global P000 projection checked against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview machine record and Source foundation startup read. Owner read original 3136d99a-owner-read SUCCEEDED, inventory INV-3651895e460ba5ed62a2d189dcdd4633, as of 2026-12-02T18:20:05.288193Z, source b5bac1ca463bb1069f6acd424f2dc17ed7bb3301, 552 total, RUNNING-filter tasks empty, counts BLOCKED 38 / COMPLETE 145 / DORMANT 20 / NEEDS_DISPATCH 349. This is an as-of projection, not current write authorization. Previous own slot YIELDED, no known protected own run or pending native mutation. Native activity association remains bookkeeping debt.

## 1. Exact hypotheses

Let x be the dephased holomorphic local coordinate (previous t, phase frozen), x0 finite and nonzero. Let g(x)=(a x+b)/(c x+d), ad-bc=1, be a nonidentity finite-order projective transformation fixing x0, of exact projective order e >= 2. Shrink to a g-invariant neighborhood free of poles. Its multiplier zeta=g'(x0) is a primitive e-th root of unity. For example this follows by conjugating the two distinct fixed points to 0 and infinity; nonidentity finite-order Möbius maps in characteristic zero are diagonalizable with distinct eigenvalues. No actual AG modular covariance is assumed proved.

Assume z(x) is holomorphic, invariant under g, z0=z(x0) finite nonzero, and r=z-z0 has exact order e at x0 (the primitive local quotient, not a further ramified invariant). Assume K holomorphic, not identically zero, and the weight-four covariance K(x)=g'(x)^2 K(g(x)). Let E'''=K holomorphic on the neighborhood and define
F=E'', B=E'-xE'', G=E-xE'+x^2 E''/2, U=E'-E/x.
These are exactly the predecessor's F, B, G and U, with
F'=K, B'=-x K, G'=x^2 K/2, xU=x^2 F/2-G.
Require U(x0) != 0. The assumptions guarantee an ordinary punctured chart after shrinking.

Let P(z) be a meromorphic germ with integer order h at z0; R=P(z)^(1/4) on a consistent local cover. Define delta=z'/z, w=delta^2/(R K), theta=z d/dz=delta^(-1)d/dx. The original odd space is V2=span_C{wF,wG}. It is exactly the phase-corrected rank-five two-row space in the inherited AG formulas, insofar as the above hypotheses hold. The explicit even 1/pi^2 normalization is not used. The conclusions below are local implications of these hypotheses, not evidence that an independently proved AG family realizes them.

## 2. Ramified fixed-point indicial theorem

Write u=x-x0, k=ord_x0 K. Comparing leading coefficients in the covariance gives 1=zeta^(k+2), hence
k=e-2+e*l, l a nonnegative integer.
Since ord delta=e-1 and ord R=e*h/4 on the local cover,
ord_u w=m=2(e-1)-k-e*h/4=e(1-l-h/4).
Write alpha=m/e=1-l-h/4.

At least one of F0=F(x0), G0=G(x0) is nonzero, because x0 U0=x0^2 F0/2-G0 !=0. One constant linear combination of F,G is nonzero at x0, and the independent combination
H=F0 G-G0 F
has H(x0)=0 and derivative K(F0 x^2/2-G0). Its leading derivative coefficient is nonzero because F0 x0^2/2-G0=x0 U0. Thus ord_u H=k+1 exactly. A basis of V2 has leading u-exponents m and m+k+1. In the quotient coordinate r, the corresponding exponents are
alpha=1-l-h/4,
beta=alpha+(k+1)/e=2-h/4-1/e.

Let S=theta^2+b_sel theta+a_sel be the ordinary monic selector annihilating V2 off x0. Change to Euler derivative Theta=r d/dr=(r/z)theta and write the normalized equation
Theta^2+b_reg Theta+a_reg,
b_reg=(r/z)b_sel-z0/z, a_reg=(r/z)^2 a_sel.
Indeed theta(r/z)=z0/z and expanding Theta^2 proves the formula exactly.

Since r/z'=u/e (1+O(u)), for a germ u^s(c0+O(u)), c0 !=0, division by the germ gives (Theta^j f)/f=(s/e)^j+O(u) for j=0,1,2. Use the two basis functions and solve their two linear equations in b_reg,a_reg. Their leading coefficient determinant is beta-alpha=(k+1)/e !=0. Therefore the exact limits are
lim b_reg=-(alpha+beta), lim a_reg=alpha*beta.
The limits are independent of the nonlocal E integration constants when U0 !=0. They are indicial data, NOT values of the original ordinary selector at delta=0. They do not prove single-valuedness of the full regularized coefficients in r.

## 3. Single-valuedness obstruction and minimal cover

By z invariance, delta(x)=g'(x)delta(g(x)). Hence w(g(x))/w(x)=R(x)/R(g(x)), a nonzero constant fourth root of unity for a chosen consistent continuation. This constant does not alter linear spans. Thus V2 is preserved by continuation through g iff span{F,G} is preserved.

Derivatives of F and G span K*span{1,x^2}. The derivatives after composition are
(F o g)'=K(cx+d)^2,
(G o g)'=(K/2)(ax+b)^2.
Consequently derivative-plane invariance requires ab=cd=0; with det=1 this is exactly monomial matrices (diagonal or anti-diagonal). Conversely those matrices preserve the derivative plane. This criterion concerns the derivative plane, and differs in indices from the predecessor's ac=bd=0 diagonal osculating-coefficient observation; the sets of matrices coincide. Nonmonomial g therefore destroys the original two-dimensional solution space regardless of the Eichler period polynomial or integration constants.

For a nontrivial finite-order g fixing finite nonzero x0, a monomial element must be anti-diagonal: a nonidentity diagonal map is x -> a^2 x and cannot fix x0. An anti-diagonal element has projective order two. In this case
F(g(x))=2c^2 G(x)+F0-2c^2 G0,
G(g(x))=(b^2/2)F(x)+G0-(b^2/2)F0.
The constant function is not in span{F,G}, because their derivatives are independent. Thus actual invariance holds iff F0=2c^2 G0 (the two constant constraints are equivalent since b^2 c^2=1). This proves an exact necessary and sufficient criterion, including the integration constants for the exceptional monomial case.

On the punctured quotient disk, the monic second-order operator determined by V2 is unique (nonzero Wronskian); invariance of its coefficients under a deck transformation is equivalent to invariance of V2. The converse follows because the transformed monic equation has the same two independent solutions; the forward implication follows by uniqueness of the two-dimensional solution space at an ordinary point. The regularized coefficients have convergent meromorphic germs in u (fractional powers of w cancel in the Wronskian ratios), and thus descend to a meromorphic germ in r iff invariant under g. In particular every e>=3 stabilizer precludes second-order single-valued descent of the unaltered odd selector, although the indicial limits from section 2 exist. For e=2 the exceptional anti-diagonal constant condition is both necessary and sufficient.

Let H_stab be the subgroup of <g> preserving V2. Every nonidentity element in it must be an anti-diagonal involution. Hence |H_stab| is 1 or 2, and the minimal intermediate quotient cover on which the second-order coefficients are single-valued has degree e/|H_stab| over the r-disk. This is e for odd e, and e or e/2 for even e. For |H_stab|=2 the same anti-diagonal constant condition must hold for g^(e/2). This is an exact local ramification obstruction, not a conclusion about algebraicity of a limiting special value or arithmetic descent at ordinary CM points.

## 4. Minimal invariant enlargement of the original odd rows

For an exact dimension statement use H=2G in this section (not the vanishing combination in section 2). Let V=span{1,F,B,H}, dimension four since the derivatives span K times all quadratic polynomials. A function f in V has a unique coordinate (p,s), p=f'/K in C[x]_<=2 and s=f(x0) in C. This is an isomorphism, since the kernel of differentiation consists exactly of constants. The action of f -> f o g is
(p,s) -> ((cx+d)^2 p(g(x)),s).
The scalar w factor only contributes an overall scalar under g and does not affect dimensions or invariant subspaces.

Let W be the smallest g-invariant span containing F,H. If g is nonmonomial, its derivative image contains 1,x^2 and some quadratic with nonzero linear coefficient, hence is the whole quadratic polynomial space. Then dim W is either 3 or 4. If dim W=3, W is the graph s=ell(p) for a linear functional ell invariant under the quadratic substitution representation. Conversely an invariant functional extending ell(1)=F0, ell(x^2)=H0 supplies an invariant 3-space containing F,H, so dim W=3.

Suppose the two fixed points x0,x1 are finite (c !=0). They are distinct. The polynomials (x-x0)^2, (x-x0)(x-x1), (x-x1)^2 are a basis of eigenvectors of the quadratic representation, with the middle eigenvalue 1 and the other eigenvalues nontrivial reciprocal e-th roots (for e=2 both are -1). Indeed multiplying g(x)-xi by cx+d yields (a-c xi)(x-xi); the two factors multiply to det=1 by the sum/product identities for the fixed roots. Therefore an invariant functional must vanish on the two squared factors, and this is sufficient. Solving the two linear conditions gives
ell(x)=(x0+x1) F0/2, ell(x^2)=x0*x1 F0.
Since x0*x1=-b/c, the exact minimal orbit-rank criterion is
dim W=3 iff c H0+b F0=0,
dim W=4 otherwise,
for nonmonomial g with c !=0.

If c=0 the second fixed point is infinity and g acts as a nontrivial scaling about x0. In the quadratic basis 1,(x-x0),(x-x0)^2, the eigenvalues are respectively zeta^-1,1,zeta. Invariance forces ell(1)=ell((x-x0)^2)=0. Because x0 !=0, ell(x^2) can be any scalar by setting ell(x-x0)=H0/(2x0). Thus dim W=3 iff F0=0, otherwise 4. For a monomial involution the derivative image remains dimension two and the actual dimension is 2 if F0=c^2 H0, 3 otherwise.

These are also the minimal orders of a single-valued scalar meromorphic differential equation on the punctured r-disk that contains the original two odd rows as solutions. Any such equation must contain all their analytic continuations and hence their orbit span; its order is at least that dimension. Conversely the unique monic Wronskian annihilator of the orbit span has that order and is deck-invariant. Analytic independence implies the Wronskian is not identically zero; near x0 the germs have finite-order/power-series expansions, so after shrinking the coefficients are meromorphic in the punctured disk and descend. This reasoning is local and does not assert any canonical rank-five PF family has that lower order.

For universal explicit closure, the full four-dimensional space w V is always invariant, and in x it is annihilated exactly by
D_x^3 [ K^-1 D_x (w^-1 f) ]=0.
Solutions are precisely w times the primitives of K times quadratics plus the constant. This equation is a direct algebraic differential-operator expression independent of the primitive's values. Its normalized coefficient form in the quotient is single-valued. The centered three-dimensional space
span{w(F-F0),w(B-B0),w(G-G0)}
also closes, because it corresponds to p arbitrary and s=0. It is a DIFFERENT observation space: it need not contain the uncentered odd rows. It cannot replace them without preserving their constants.

For the centered space an adapted derivative basis is K, (x-x0)K, (x-x0)^2 K; their primitives vanishing at x0 have u-orders k+1,k+2,k+3. Its monic Euler annihilator thus has the exact limiting indicial roots
2-h/4-1/e, 2-h/4, 2-h/4+1/e.
These are independent of l. The full four-dimensional closure has these three plus alpha. This follows by the same nonsingular Vandermonde limit argument as section 2, since all roots are distinct (alpha is strictly smaller by (k+1)/e). No logarithmic solutions are introduced by this explicit basis.

## 5. Exact order-three fixture (not a canonical AG family)

Take g(x)=-1/(x+1), fixed points omega and omega^2, omega^2+omega+1=0, x0=omega. The local coordinate v=(x-omega)/(x-omega^2) satisfies v(g)=zeta v, zeta=omega^2. Set z=1+v^3 and K=v (v')^2. Then z is invariant and g'^2 K(g)=zeta^3 K=K. Here e=3,k=1,l=0. Set P=1, R=1, h=0. Directly w=delta^2/K=9(z-1)/z^2. Choose E'''=K by local integration, with E''(omega)=1, E'(omega)=0, E(omega)=-omega^2/2. Thus F0=1, G0=0, U0=omega/2 nonzero. This is an exact holomorphic local model satisfying all assumptions and the predecessor's local relation D^3 T=1-K by setting T=x^3/6-E-c0 with fixed c0.

The second-order indicial roots are 1,5/3, and b_reg -> -8/3, a_reg -> 5/3. Yet the operator is not single-valued in z and its minimal invariant enlargement has dimension four, because c H0+b F0=-1. The full quotient-space indicial roots are 1,5/3,2,7/3. Thus even rational regularized indicial data and exact weight-four covariance do not imply a rank-two single-valued operator. This fixture is not a claim of genuine modular AG/CY specialization, class-field failure, or algebraicity/nonalgebraicity at ordinary CM points.

## 6. Executed exact finite check

JS BigInt exact checks of the polynomial representation and orbit-rank formulas, all integral det-one matrices with entries in [-5,5] and trace -1,0,1 (finite projective order 2/3), all integer F0,H0 in [-3,3]. Fraction-free Gaussian row elimination computes ranks over Q. Counts: 50 matrices, 2 monomial and 48 nonmonomial; 200 representation group-law basis checks; 2450 orbit ranks (rank2:14, rank3:228, rank4:2208); zero failures. This verifies finite algebraic instances, not the analytic hypotheses of a genuine family. Reproduction code executed this round:

~~~js
function rank(A){A=A.map(r=>r.slice());let n=0;for(let j=0;j<4;j++){let k=A.findIndex((r,i)=>i>=n&&r[j]!==0n);if(k<0)continue;[A[n],A[k]]=[A[k],A[n]];for(let i=n+1;i<A.length;i++){let p=A[n][j],q=A[i][j];if(q)A[i]=A[i].map((v,h)=>p*v-q*A[n][h]);}n++;}return n;}
function act(v,a,b,c,d){let [p,q,r,s]=v;return [p*d*d+q*b*d+r*b*b,2n*p*c*d+q*(a*d+b*c)+2n*r*a*b,p*c*c+q*a*c+r*a*a,s];}
let count=0,cases=0,mono=0,non=0,ranks={},fail=0,groupChecks=0;
for(let a=-5n;a<=5n;a++)for(let b=-5n;b<=5n;b++)for(let c=-5n;c<=5n;c++)for(let d=-5n;d<=5n;d++){
 if(a*d-b*c!==1n||a+d< -1n||a+d>1n)continue;
 count++;let e=a+d===0n?2:3,monomial=(a*b===0n&&c*d===0n);if(monomial)mono++;else non++;
 for(let j=0;j<4;j++){let v=Array.from({length:4},(_,i)=>i===j?1n:0n),u=v;for(let k=0;k<e;k++)u=act(u,a,b,c,d);if(u.some((z,i)=>z!==v[i]))fail++;groupChecks++;}
 for(let F=-3n;F<=3n;F++)for(let H=-3n;H<=3n;H++){
  let v=[1n,0n,0n,F],u=[0n,0n,1n,H],rows=[];
  for(let j=0;j<e;j++){rows.push(v,u);v=act(v,a,b,c,d);u=act(u,a,b,c,d);}
  let actual=rank(rows),pred=monomial?(F===c*c*H?2:3):(c*H+b*F===0n?3:4);if(actual!==pred)fail++;
  ranks[actual]=(ranks[actual]||0)+1;cases++;
 }
}
console.log({count,mono,non,cases,groupChecks,ranks,fail});
~~~

## 7. Frontier / unresolved

AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / CONDITIONAL_LOCAL_MODULAR_HYPOTHESES / NOT_REVIEWED. The result gives a genuine mathematical obstruction in a precisely declared local class, and a regularization theorem that is compatible with that obstruction. It does not prove the CM/class-field descent of the original rank-five two ratios, actual covariance of a genuine AG family, or arithmetic of the missing Eichler residual. Novelty relative to external differential-equation literature is unassessed. No native BRC computation, independent review or formal checker run. Next: choose an independently established modular rank-five family; determine its actual dephased chart, stabilizer and primitive period constants. If a ramified CM point is used, test the exact orbit-rank condition and distinguish rational indicial limits from arithmetic of the full regularized Gauss map. For an ordinary nonramified point the predecessor's normalized B and period-polynomial arithmetic remain the appropriate target.
