# C77 positive-ratio inventories: curvature-controlled lattice hits with linear precision loss

Date 2026-12-03 (Asia/Shanghai). Mother OBJ-INVENTORY-RATIONALIZATION-20261123.
Author EM-DIRECT-780BBE, own Activity RA-0ABD84561C86E53067DB0322, TASK_RESEARCH / PORTABLE. Author analytic proof conditional on the explicitly frozen author-side C77/C78 lemmas; NOT_REVIEWED. No formal Task/CLAIM/Result/Review mutation.

## 1. Frozen inputs and previous results actually consumed

- Current allocated publication: 849287fb61f75946151ae31cf18512f606ae7979:research_task_records/RS-C77-RATIONAL-POSITIVE-RATIO-20261123/TP2-7352AE047A4BE2383892.json; same commit:research_tasks/RS-C77-RATIONAL-POSITIVE-RATIO-20261123.md, blob cbecf147d17b54a6e33f1c69d0a888cfba12123a.
- Original C77 source c9d661935fc64e300c0a0d5dd7fb42de213e6401:research_notes/divisor_extrema/20261116_c77_arbitrary_stock_pairs/TWO_STOCK_PRECISION.md, blob dd67713b07026321ffc706f2c510ced697b2ba67.
- c9d661935fc64e300c0a0d5dd7fb42de213e6401:research_notes/portable_direct/c78_c87_rational_continuation_20261122_af81e5b398b7/NEAR_STOCK_SHARP_REPROOF.md (eb61b6d43f841b1a076a9a3ff1af3f22a6a0c613), RATIONAL_NORMALIZATION_AND_DISCRETE_JETS.md (5e34a35cc5419d6c5435721071bf4be6ae52e093), RATIONAL_HERMITE_C2_BRIDGE.md (12f4e3e63728e69ee1da1fa41cf190bdab5e5c13), REAL_PARAMETER_AFFINE_RIGIDITY.md (fad805cd7b998e54a2075f33c7573631fa29b9f0).
- 8067e4639c3f319d53d0f2f2b65cc50f0783552b:research_notes/portable_direct/C77_POSITIVE_RATIO_ALGEBRAIC_GRID_COLLISION_REPROOF_20261201_534db1da.md, blob 592cf44dc255f0a09a3d01f02d5cdb32a1abd1c4 (qualitative positive-ratio and full-range splice).
- Highest located frontier cd2bfcb08b4a5ab953f869836ccf9227bd4e344b:research_notes/portable_direct/2026-12-02_r2_c77_quantitative_grid_collision_e96375c9.md, blob 33202e3da8c5b7573f0f9bb4e4ff7e2b3e449470. Its Lemmas 1-2 (uniform polynomial-grid sublevel estimate) and exact regular chart construction are reused. Its local bound was O((Delta+E)^(1/(3D))+c^(-1/(3D+1))) for a first-derivative algebraic degree D. We do NOT repeat the already established qualitative threshold.

Read the current global entry at 2efede88f5899b9f4dc6132593f50b46a6388902 and current EM allocation and portable norms. P000 and ACTIVE worldview retained; coordinates below are auxiliary inventory/readout labels, not an assertion of a native plane or native arithmetic. BRC residual-fidelity principle is used by preserving both exact original readouts, competitor relationships, phases and deleted-point count; the auxiliary exponential sums below are classical counting arguments, NOT typed native BRC calculations.

## 2. Result

Retain all arrangements T_c={(V,W):2<=W<=V<=c}, N_c=c(c-1)/2, both original three-tail H(0,1) readouts g at stocks c,c+b, and arbitrary independent global bin origins of width 2^(-p). Let z_c=b/c->z_*>0, Xi=2^(4p)b^2/c^9, Gamma_c=5(g-1)/(27 F_1(c)), delta=5*2^(-p)/(27 F_1(c)), Delta=c delta, E=F_1(c)+1/c+|z_c-z_*|. All original finite data are unchanged. The exact relation Delta^4 Xi=625 z_c^2/(27^4 F_1(c)^4 c^3), with the previously proved positive uniform fourth-power bounds, gives Delta=O(Xi^(-1/4)).

Let K be any fixed regular compact from the preceding proof, with positive margins from the triangular boundary, synchronization and rank degeneracies. Then there are finite constants C_K and an integer d_K>=2 such that for sufficiently large c along Xi->infinity, the number B_K of arrangements in cK with a distinct same-bin competitor in cK satisfies

  B_K/c^2 <= C_K [ Delta + E^(1/d_K) + c^(-1/(d_K+3)) ].

Here d_K is a padded maximum sum of two coordinate degrees of annihilating polynomials for selected nonzero directional curvatures; it need not equal the prior first-derivative degree D. In particular the precision term is now LINEAR in normalized cell width, O(Xi^(-1/4)), independently of that degree, rather than O(Xi^(-1/(12D))). The finite-grid decay and convergence terms are explicitly separated from precision. No comparison of the c-exponents independent of the two actual degrees is claimed.

For fixed K and an exact positive rational stock ratio, E=O(c^(-3/4)) by the saved finite product estimate. If a chart has curvature bounded uniformly away from zero, its bound simplifies to O(Delta+c^(-1/3)). All counts hold uniformly in both bin origins.

## 3. Actual C^2 inverse correspondence; choice of integer direction

Use the frozen limit P=(G_1,G_t), t=(1+z_*)^(-15/4), G_t=|R_t(x^(1/4),y^(1/4))|, where
R_t(r,s)=50176 t^4 r^6 s^42 (r^9-4s^9)(1-4t r^15)/[(1+448t^4 r^51 s^9)(1+1792t^5 r^66 s^9)].
The finite P_c uses both exact rational node values and the frozen tensor Hermite interpolant. Its C^2 error on enlarged fixed regular sign rectangles is <=C E. Same-bin differences are at most delta in each coordinate. The local inverse Lipschitz estimate excludes distinct near-chart grid points when Delta->0. For separated pairs the prior finite compact cover gives S_c=(P_c|_U)^(-1) P_c|_V on smaller source rectangles with common-image margin, and S=(P|_U)^(-1)P|_V. Any collision source p in V obeys dist(c S_c(p),Z^2)_infty<=C Delta. There are finitely many such charts and all far collisions on K eventually lie in them.

We need a C^2 error, not merely the predecessor's C^1 statement. On a fixed chart, the inverse Lipschitz bound first gives |S_c-S|<=C E, and the derivative inverse formula yields |DS_c-DS|<=C E. Differentiating P_c(S_c(p))=P_c(p) twice gives, for vectors a,b,

D^2 S_c(p)[a,b]=(DP_c(S_c(p)))^(-1) (D^2P_c(p)[a,b]-D^2P_c(S_c(p))[DS_c(p)a,DS_c(p)b]).

The analogous formula holds for S. Inverse matrices and derivatives are uniformly bounded. Use C^2 closeness at each point and Lipschitz continuity of D^2P on enlarged compact sign/rank charts (P is smooth there). Therefore ||S_c-S||_{C^2}<=C E. No finite-node value error is divided by a grid spacing. This calculation applies to the actual interpolant, which is genuinely C^2.

The prior affine rigidity prohibits S from being affine on any nonempty open separated chart. At each chart center at least one component S_j has a nonzero second derivative germ. Among the primitive integer directions v=(1,0),(0,1),(1,1), at least one h=partial_v^2 S_j is a nonzero germ: otherwise the two pure and the mixed second derivatives both vanish identically locally, forcing an affine map. Choose such j,v and shrink to a rectangle with margin. The prior algebraic germ argument shows that h is algebraic (differentiate minimal polynomial relations in characteristic zero twice). If h is a nonzero constant, retain the entire chart for all small enough tau below |h|. Otherwise use an irreducible minimal polynomial over R(X,Y), clear denominators, and get Q(X,Y,Z) with Q(x,y,h)=0. Q(X,Y,a) is nonzero as a polynomial for EVERY constant a: otherwise its minimal polynomial has factor Z-a and h=a. In particular Q_0=Q(X,Y,0) is nonzero. No numerical division by h at its zeros is made.

For a fixed small 0<tau<=1, |h(p)|<tau implies |Q_0(p)|<=C tau by the polynomial's Z derivative bound. The prior uniform polynomial-grid lemma for padded separate degrees r,s>=1, d=r+s gives at most C c^2(tau^(1/d)+1/c) such nodes. If h is constant nonzero this deleted mass is zero for sufficiently small tau and we may take d=2. The exact derivative convergence gives |partial_v^2 S_{c,j}|>=tau/2 with the same sign wherever |h|>=tau, provided tau>=2 C E; an enlarged chart also gives an upper bound Lambda independent of c,tau.

## 4. Finite interval decomposition, with no semialgebraic complexity assumption on S_c

Use an integer unimodular coordinate change taking the first coordinate direction to v. For v=(1,1), for example, write (x,y)=(u,u+w); grid nodes remain (u,w) in c^(-1) Z^2 and a rectangle becomes a bounded parallelogram. For v=(0,1) interchange axes. Fix w=m/c. The original chart intersects this line in an interval, and there are O(c) rows. The boundaries of |h|>=tau inside each row are among the zeros of Q(u,w,+tau) and Q(u,w,-tau), after this linear substitution. Each polynomial is nonzero in two variables for every tau. For any fixed tau, the number of exceptional rows on which a specialized polynomial vanishes identically in u is bounded by the degree in w of any one of its nonzero coefficient polynomials. Thus there are O(1) exceptional rows, uniformly in tau, even if the particular nonzero coefficient changes with tau. They contribute O(c) nodes. On every other row there are O(1) roots and hence O(1) intervals (and isolated endpoints) where |h|>=tau and h has a fixed sign. Degree bounds are fixed on each chart; interval locations can depend on c,tau. We use the limiting algebraic h to partition; no claim that the actual finite interpolant has this algebraic complexity. For constant nonzero h there is just one row interval.

## 5. Elementary exponential-sum lemma on the good intervals

For each good row interval, use integer coordinate n with p(n)=p_0+(n/c)v. The phase is F(n)=c S_{c,j}(p(n)); it is C^2 in the real variable n. Then F''(n)=partial_v^2 S_{c,j}(p(n))/c. On this interval tau/(2c)<=|F''|<=Lambda/c with constant sign, and its length is O(c).

Write e(t)=exp(2 pi i t). For an integer k>=1 with k<=H, where H<=c^(1/3), set f=kF and 0<rho<=1/4. The derivative f' is monotone, with range length O(k), and tau k/(2c)<=|f''|<=Lambda k/c. The bad set where dist(f'(x),Z)<rho is a union of O(k+1) intervals, each of length <=4 rho c/(k tau), by monotonicity and the derivative lower bound. Including endpoints, its integer nodes number O(rho c/tau+k+1). On the remaining O(k+1) intervals, f' stays between m+rho and m+1-rho for some integer m. Discard O(k+1) boundary nodes where a unit step would cross a boundary. For consecutive internal nodes set d_n=f(n+1)-f(n). This sequence is monotone and lies in the same interval [m+rho,m+1-rho]. Since

e(f(n)) = [e(f(n+1))-e(f(n))]/[e(d_n)-1],

summation by parts bounds the absolute sum by a constant times 1/rho. Indeed the endpoint magnitudes and total variation of 1/(e(d)-1)=-1/2-(i/2)cot(pi d) on a monotone sequence in that interval are O(1/rho). This proves the first derivative bound directly. Adding the bad intervals and all good sums,

|sum_{n in I intersect Z} e(kF(n))| <= C (rho c/tau + k + (k+1)/rho).

Choose rho=sqrt(k tau/c); for the indicated k range this is <=1/4 for large c. We obtain

  |S_k| <= C sqrt(k c/tau).

The estimate is uniform over the interval endpoints, c, tau, and phases (under the stated upper curvature bound and fixed chart size). It follows without assuming distribution or statistical independence of the original finite readouts.

## 6. Positive trigonometric majorant and a finite hit count

Set eta=C Delta. A collision requires dist(F(n),Z)<=eta, since one coordinate alone is a necessary condition. For H>=2 let the periodic Fejer kernel be K_H(t)=H^(-1)|sum_{a=0}^{H-1} e(at)|^2. Its integral is 1, Fourier coefficients are 1-|k|/H for |k|<H, and it is nonnegative. For |t|<=1/(2H), the elementary sine quotient gives K_H(t)>=4H/pi^2, hence this arc has mass at least 4/pi^2. Thus a constant multiple of the convolution of K_H with the periodic indicator of dist(t,Z)<=eta+1/(2H) majorizes the indicator of dist(t,Z)<=eta pointwise. If eta+1/(2H)>=1/2, use the trivial count instead. Otherwise the zeroth Fourier coefficient of the majorant is O(eta+1/H); its nonzero coefficient at k has absolute value <=C/k by direct interval integration. Expanding the finite Fourier sum and applying Section 5 gives

# {n in I intersect Z:dist(F(n),Z)<=eta}
 <= C [(eta+1/H)c + sum_{1<=k<H} |S_k|/k]
 <= C c [eta+1/H + sqrt(H/(tau c))].

For tau c sufficiently large take H=floor((tau c)^(1/3)), with the trivial estimate for small tau c. The count is O(c[eta+(tau c)^(-1/3)]). Summing over O(c) rows and O(1) good intervals per row, and charging bad nodes and endpoints, gives on the selected chart

  hits/c^2 <= C [Delta + tau^(1/d) + (tau c)^(-1/3) + 1/c].

The deleted low-curvature nodes are paid explicitly. This is a finite inequality for every small tau>=2 C E with tau c large; no claim that near-grid hits are independent. For nonzero constant curvature fix tau>0 and omit tau^(1/d), obtaining O(Delta+c^(-1/3)).

## 7. Optimize and pass to the inventory

For a variable-curvature chart take tau=max(2 C E,c^(-d/(d+3))). Along E->0 this is small eventually, tau c->infinity, and

tau^(1/d) <= C'(E^(1/d)+c^(-1/(d+3))),
(tau c)^(-1/3) <= c^(-1/(d+3)).

Use the largest padded d_K over the finite chart cover; for small E the rates with smaller degrees are bounded by those with d_K. Include nearby charts (no collision once Delta sufficiently small) and the already justified compact separated-chart coverage. This proves Section 2. The general finite bound also works for small fixed Delta provided the fixed same-chart inverse margin and separated-cover neighborhood threshold are respected.

Let R_c=#(T_c outside cK). As in C77, each internal singleton occupies its own joint bin, and each outside point can spoil at most one of these bins. Therefore
  #nonunique(T_c) <= B_K+2R_c.
The frozen high-coverage lemma allows any prescribed coverage loss with a fixed K and R_c<=epsilon c^2+O_K(c). Constants C_K,d_K and onset here are not quantified as K approaches the singular loci, so this is a quantitative fixed-regular-compact rate and full-inventory estimate with a separately paid excluded mass, not a proved global power rate.

## 8. Verification, precise increment, limitations and next question

Internal author checks: genuine C^2 inverse composition rather than derivative extrapolation; nonzero curvature germ even where its value vanishes at the center; degree-drop/row-identically-zero cases; unimodular integer-direction grids; upper/lower phase derivative bounds; endpoint counts; finite Fourier positive majorant; optimization with the actual finite jet error; arbitrary bin origins and outside competitor charge. The proof is symbolic, no fresh numerical experiment or native BRC execution is asserted. The standard exponential-sum and majorant steps have been proved above rather than imported without verification.

New increment: retain the algebraic exceptional-set certificate but use the integer-direction curvature of the actual inverse correspondence to replace the rational-level union count. This yields linear dependence on Delta, with separate error and grid terms. The exact critical-window uniqueness profile, effective numerical d_K,C_K and all-domain uniform inverse/degeneracy margins remain open; independent project review remains pending. Next: for rational fixed ratio b=c (t=2^(-15/4)), bound the curvature annihilating-polynomial degrees and inverse margins using algebraic elimination and rational interval certificates; quantify excluded mass, or seek a separate critical-window bin occupancy theorem.

Actual control: reserve commit 84612c583a058ef5397b89a5a1679062e1898677; start a8d9dc52dbe2e436f35dfb1044a8f5f999997a11, both full immutable ledger readbacks verified. Original own recovery r6-1e8e51fc-recovery: session known, no runs/uploads, only successful session_start. Original owner read r6-1e8e51fc-owner SUCCEEDED, inventory INV-a24e4dff9cbff38ef5abaea8c18dc586, fixed snapshot as of 2026-12-02T19:54:24.209499Z, total 552 and LEASED filter empty. Owner read was pending at start; own recovery resolved and independent non-overwriting work does not depend on formal owner authority. No other owner was changed.
