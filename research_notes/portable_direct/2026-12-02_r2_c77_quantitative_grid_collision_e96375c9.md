# C77 positive-ratio inventory: quantitative collision counting on fixed regular compacts

2026-12-02. Mother OBJ-INVENTORY-RATIONALIZATION-20261123. Informed PORTABLE author: ChatGPT, worker 6aca191dbd7c8191a2ba3714fcc5be7d, existing platform run e96375c9-6a44-832e-a01a-da3ba8f10756. Native researcher identity and Activity association unconfirmed; no native CLAIM or Result/Review mutation. This is an author proof extending an existing author-side C77 reproof, NOT_REVIEWED.

## Inputs and actual continuation

The shared ledger already recorded this very run STARTED at 2026-12-02T02:09:57.790Z, selected service score 1, deferred lower group PO-X6-SPATIAL-FOUNDATION-CONSISTENCY-20260905. Original reserve commit 29ae0296209f69a45ff5b0d2f35023fc0d4888eb and start commit 402e7f7a63a10b6a3abb5222b978061184183884 were read, as was the current run in ledger revision 239 (blob 1c004728345a246a0324cfa765934364b1cb471e). Same platform ID verified in progress via peek for the 02:10 UTC occurrence. No reserve/start replay. Original exact owner read r2-e96375c9-c77-owner-read SUCCEEDED, observed 02:11:14.740009 UTC: READY/NEEDS_DISPATCH, actor/claim null, publication TP2-7352AE047A4BE2383892. This is only a read observation; no formal task permission claimed.

Immutable selected frontier (read in full):
8067e4639c3f319d53d0f2f2b65cc50f0783552b:research_notes/portable_direct/C77_POSITIVE_RATIO_ALGEBRAIC_GRID_COLLISION_REPROOF_20261201_534db1da.md, blob 592cf44dc255f0a09a3d01f02d5cdb32a1abd1c4, author worker 6aca19ad73b48191855f3936035e18f4. That author proved qualitative o(c^2) separated-branch collision counting and the positive-ratio/full-range splice, not a new threshold. We retain those results and strengthen the local counting estimate. Fixed taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-C77-RATIONAL-POSITIVE-RATIO-20261123.md, blob cbecf147d17b54a6e33f1c69d0a888cfba12123a. Fixed inputs at c9d661935fc64e300c0a0d5dd7fb42de213e6401:research_notes/portable_direct/c78_c87_rational_continuation_20261122_af81e5b398b7/:
- RATIONAL_NORMALIZATION_AND_DISCRETE_JETS.md (5e34a35cc5419d6c5435721071bf4be6ae52e093), especially (4.1)-(4.2);
- RATIONAL_HERMITE_C2_BRIDGE.md (12f4e3e63728e69ee1da1fa41cf190bdab5e5c13), (5.4)-(5.5);
- REAL_PARAMETER_AFFINE_RIGIDITY.md (fad805cd7b998e54a2075f33c7573631fa29b9f0).
The exact finite normalization, limit, rank and affine-rigidity lemmas are consumed at their saved author-proof scope. P000 and ACTIVE worldview unchanged. (x,y) are auxiliary inventory/readout coordinates, not a native plane, not a compression of the full X6 state. Both original readouts and all original grid arrangements stay in the problem. No BRC execution claim.

Original integer arrangements T_c = {(V,W):2<=W<=V<=c}. Stocks c,c+b, 1<=b<=c, z_c=b/c->z_*>0. Let Xi_c=2^(4p)b^2/c^9. Exact normalized readouts Gamma_c = 5(g-1)/(27 F_1(c)), bin width delta_c=5*2^(-p)/(27 F_1(c)), independent arbitrary origins. Same bin implies both coordinate differences <=delta_c. The frozen finite relation is (c delta_c)^4 Xi_c = 625 z_c^2/(27^4 F_1(c)^4 c^3), and F_1(c)^4 c^3 is bounded above and below positively. Thus Delta_c=c delta_c=O(Xi_c^(-1/4)). We assume Xi_c->infinity for the rate below. Limit pair P=(G_1,G_t) with t=(1+z_*)^(-15/4), G_t(x,y)=|R_t(x^(1/4),y^(1/4))|, R_t as in frozen frontier. The true finite node values are retained by P_c, the two Hermite interpolants. On enlarged fixed regular sign rectangles, the saved estimates give
E_c=F_1(c)+c^(-1)+|z_c-z_*|,  ||P_c-P||_{C^2} <= C E_c.
The constant depends on fixed margins. This is a consumed bound, not newly derived here.

## Lemma 1: uniform polynomial grid sublevel bound, including degree drops

Fix a bounded rectangle I x J and integers r,s>=1. Let Q_a(X,Y) have separate degrees <=r,<=s. Assume its maximum absolute monomial coefficient is at least A>0 for every a in a given parameter set. Then, for 0<=eta<=A and integer c>=1,
  # { (x,y) in (I x J) intersect c^(-1)Z^2 : |Q_a(x,y)|<=eta }
  <= C c^2 [ (eta/A)^(1/(r+s)) + 1/c ].
C depends only on r,s and the fixed bounded rectangle, not on a or which coefficient supplies the lower bound.

Proof of the one-variable ingredient: if a polynomial p of degree at most d>=1 has coefficient max >=B, and d+1 points in a fixed bounded interval are mutually separated by at least ell, the Lagrange interpolation formula bounds each coefficient of p by C_d max_i |p(t_i)|/ell^d. Indeed all numerator polynomial coefficients of product_{j != i}(X-t_j) are bounded solely by d and the interval radius, and the denominator is at least ell^d in absolute value. Set ell=(2 C_d u/B)^(1/d) when u>0. A maximal ell-separated subset of |p|<=u grid points therefore has at most d elements; the intervals of radius ell around them cover all points. This gives <=C(c (u/B)^(1/d)+1) points. For u=0 use the at-most-d exact roots; for u/B>1 use the trivial grid count. The proof also covers polynomials of lower degree, including nonzero constants, by using the same upper degree d.

Write Q_a=sum_j p_{a,j}(X)Y^j and choose a j for which some coefficient of p_{a,j} has modulus >=A. For eta>0 set B=A(eta/A)^(r/(r+s)). The number of rows with |p_{a,j}(x)|<=B is O(c(B/A)^(1/r)+1); charge all O(c) columns there. On every remaining row the Y-polynomial has coefficient max >B, so at most O(c(eta/B)^(1/s)+1) columns are bad. Both exponents equal (eta/A)^(1/(r+s)). The additive errors are O(c). For eta=0 either p_{a,j}(x)=0 (at most r rows) or Q_a(x,Y) nonzero (at most s zeros), giving O(c). This proof does not require that leading degrees stay fixed as a varies.

## Lemma 2: uniformity for ALL bounded real levels of a nonconstant algebraic derivative

Let S be a separated regular inverse branch of P, as in sections 5-6 of the frozen frontier. On a sufficiently small enlarged rectangle one derivative f=partial_i S_j is a nonconstant algebraic analytic germ. The prior proof supplies a nonzero polynomial Q(X,Y,Z) with Q(x,y,f)=0 on the rectangle and Q(X,Y,a) not identically zero for every fixed real a (irreducibility of its minimal polynomial over R(X,Y), after clearing denominators). This is a crucial hypothesis: without it a constant rational derivative can have a positive-density resonant lattice.

Let B_0>=1 bound |f| on the rectangle, and let a range over [-B_0-2,B_0+2]. The coefficient vector of Q(X,Y,a) is a finite vector of continuous polynomials in a, never the zero vector. Its max norm therefore has a strictly positive minimum A_Q on this compact level interval. If |f-a|<=u<=1, then |Q(x,y,a)|<=L_Q u by a bounded Z derivative on the compact ranges. Taking r=max(1,deg_X Q), s=max(1,deg_Y Q), d=r+s, Lemma 1 gives, uniformly over ALL such a,
  # {nodes: |f-a|<=u} <= C_Q c^2 (u^(1/d)+1/c).
For large u use a trivial bound. This is stronger than the frozen proof's statement for each fixed finite set of levels: constants no longer depend on the number or denominators of rational levels. Coefficients may be real and not computable; compactness establishes a positive constant but not a numerical value for arbitrary noncomputable t.

## Lemma 3: quantitative separated-branch lattice hits

On a fixed smaller source rectangle, the actual finite inverse correspondence S_c is defined with margin and converges in C^1 to S. Let e_c=||S_c-S||_{C^1}. The frozen local inverse construction and the C^2 bound above give e_c<=C E_c: the inverse Lipschitz estimate first bounds the location difference by O(||P_c-P||_infty); the derivative formula DS_c=(DP_c(S_c))^(-1)DP_c(p), the uniformly bounded inverses, and the bounded second derivatives of P then yield the C^1 estimate. Every same-bin hit with a grid competitor on the other chart satisfies dist(c S_c(p),Z^2)_infty <= K Delta_c.

Set u_c=Delta_c+e_c, and let M>=2 be an integer with M<=c. Group rows in direction i into blocks of at most M consecutive nodes. Suppose two hits p and p+k e_i/c, 1<=k<M, are in one block. By the fundamental theorem of calculus applied to the auxiliary correspondence, and a fixed Lipschitz bound L for f,
  |c(S_{c,j}(p+k e_i/c)-S_{c,j}(p))-k f(p)|
     <= k e_c + L k^2/(2c).
The left difference is within 2K Delta_c of some integer n. Hence |f(p)-n/k| <= 2K Delta_c/k+e_c+L k/(2c) <= C(u_c+M/c). This argument uses no independence or distribution assumption. For large c and u_c+M/c small, n/k lies in the bounded level interval of Lemma 2. For k<M there are O(k) allowed integers n, hence O(M^2) levels total, even counting repeats. Delete all nodes within C(u_c+M/c) of any such level of f. Lemma 2 bounds their fraction, normalized by c^2, by C M^2[(u_c+M/c)^(1/d)+1/c]. Every block has at most one remaining hit, by the preceding two-hit implication. There are O(c^2/M+c) blocks. Thus the total number H_c of hit nodes on the rectangle obeys the explicit finite inequality
  H_c/c^2 <= C [ M^(-1)+ M^2 (u_c+M/c)^(1/d) + M^2/c ].

For sufficiently large c, choose
  M=max(2, floor(min(u_c^(-1/(3d)), c^(1/(3d+1)))) ,
with the first term infinite at u_c=0. Because d>=2, for large c along u_c->0 the floor tends to infinity and M<=c. Using (a+b)^(1/d)<=a^(1/d)+b^(1/d), the two terms M^2 u_c^(1/d) and M^2 (M/c)^(1/d) are each <=1/M up to fixed constants; also M^2/c<=1/M. Consequently
  H_c/c^2 <= C [ u_c^(1/(3d)) + c^(-1/(3d+1)) ].
The displayed finite bound with free M is useful even before optimization. This exponent is a proved coarse bound, not an asserted optimal one.

## C77 application: fixed compact regular collision rate

Fix a compact K of the legal interior, separated from all synchronization and rank degeneracies, constructed as in sections 3-4 of the frozen frontier. Same/near-chart distinct grid points cannot collide for sufficiently large c by the uniform inverse Lipschitz inequality and Delta_c->0. The separated equal-image locus is compact; the frozen proof supplies finitely many separated inverse chart pairs covering it with enlarged inverse margin, and all actual separated collisions eventually lie in this cover. Refine each pair if necessary so that one nonconstant partial derivative germ satisfies the polynomial identity on its entire source rectangle. This is possible around every pair because a separated regular inverse branch cannot be affine on any open set (affine rigidity at t=1); if all derivative germs at the center were constant it would be affine locally. Thus a finite cover exists by compactness.

Let D_K>=2 be the maximum padded degree sum r+s of the selected finite collection of derivative polynomials (if no separated equal-image pairs, take D_K=2 and the separated count is zero eventually). With constants dependent on this fixed K and z_*, Lemma 3 and the frozen inverse estimate give
  # {arrangements in cK having another arrangement in cK in the same joint bin}/c^2
  <= C_K [(Xi_c^(-1/4) + F_1(c) + c^(-1) + |z_c-z_*|)^(1/(3 D_K))
             + c^(-1/(3 D_K+1))].
Every bound is uniform in both global bin origins. F_1(c)=O(c^(-3/4)) by the frozen fourth-power finite bound. For fixed ratio b/c=z_* the precision term alone contributes Xi_c^(-1/(12 D_K)). This is a quantitative strengthening of the frozen local o(c^2) estimate, not a global numerical threshold. To pass to all T_c, if the number of arrangements outside cK is R_c, the total nonunique count is at most the displayed internal count plus 2R_c: internal singletons occupy different bins, and each outside point spoils at most one. Divide by N_c=c(c-1)/2. For fixed arbitrary coverage error epsilon choose K using the prior lemma and get quantitative regular contribution plus that excluded mass. No uniform control of D_K, C_K or onset as K expands, no numerical values for A_Q or inverse margins, and no global power rate or critical Xi=Theta(1) limit are claimed. For actual fixed rational stock ratios, a future effective elimination/interval certificate could produce those constants. General positive-limit parameters need not be computable.

## Verification and next action

Complete written proof of Lemmas 1-3 and their conditional-on-frozen-lemmas application; no new finite simulation or original BRC operation performed. Internal checks: zero threshold exact root count; lower-degree specializations handled by padded degrees; rational level count O(M^2), rounding origins enter only via differences; derivative error not divided by grid spacing; use normalized delta and actual Hermite node data. New scientific increment is a uniform coefficient-floor sublevel lemma and an explicit finite regular-chart collision bound, replacing the previous fixed-M then epsilon then infinity argument. Existing C77/C78 threshold and affine rigidity credited, not re-counted as novel. Native P000/ACTIVE premises not altered. No full global finite onset claimed.

Next: obtain actual polynomial degree/coefficient-floor certificates and inverse margins for a rational fixed ratio, e.g. b/c=1, and quantify degeneration strips to upgrade the fixed-K rate to a whole-inventory estimate. Critical-window uniqueness remains OPEN. Independent mathematical Review and Activity association pending.
