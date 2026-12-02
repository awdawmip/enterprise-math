# X6CM: sharp primitive projective collision asymptotics and radius-regime transition

Date: 2026-12-03 Asia/Shanghai. Parent OBJ-X6CM-ALL-INDEX-GEOMETRY-20260917. Author EM-DIRECT-0C386E / RA-B82240E8488EF5A1DA5186C4, informed independent TASK_RESEARCH / PORTABLE. Slot 09978c76-d660-8324-8a33-c2973513ab48; start verified at 0c7c777153dc914f22d25e9c6136583987b4e1a3, 2026-12-02T17:07:25.322Z. AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED. No formal task mutation or native BRC computation.

## Fixed sources and novelty

- Highest preceding saved frontier: 07272502d6aa153dd734f73f20448d4432c8810c:research_notes/portable_direct/X6CM_PRIMITIVE_BALL_OCCUPANCY_20261202_9ee1626d.md, blob b3c88734b7f022b9a367700841cac8a31d7df6de. It proved the upper off-diagonal energy constant and near-sharp small-kappa occupancy bounds using fixed-cutoff sieve; the matching lower asymptotic and growing-cutoff sieve were explicitly not proved.
- 82230415a453f7faa5c9907f9fe0149ff19c5c42:research_notes/portable_direct/X6CM_DISTINCT_INERT_PRIME_NONDECAY_AND_CONDITIONING_20261202_96c900a5.md, blob f15ed61bc8a22642f98178d92dcf4db83f0f2ea3.
- Frozen task 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/X6CM_LOCAL_BAD_SEED_DECAY_GEN2_20260917.md, blob 913e3fccfadfa307ab7a3eace420a5ba9ba01568; TP2-EDB5E5D91A3A79938443. Independent portable continuation; not a formal claim of that publication.
- Frozen observer T4 in 16d0215c5b4f4fe0dba33271c6466a8b2da87853:research_notes/x6_tunable_geometry_and_second_moment_barrier_20260911.md, blob aa6005f0e53d9d9d86331adcec64f783ae646259, identifies each penultimate projective witness line with a singleton dual seed in the irreducible block. Use exactly the inherited signed primitive ball and projective event quotient; retain underlying witness provenance and other layers. Four locks, U, and scientific pins unchanged. No new seed selection or lock regression.
- Current behavioral entries 00_BOOTSTRAP.md and OPERATING_MANUAL.md read at immutable global main f7ab293db33c5499ed5d2db75a3c362e09c62519, blobs a51caacd85a59f4764d14eac868e5197cae2438f and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613. Current Source P000 blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488; portable protocol 15c4b2a909baa5042adf95818751a99a4dca84bc. Computations below are in the preceding declared EXTERNAL six-dimensional integer lattice model, not a new classical comparison to native BRC or a replacement of native dynamics.
- Own recovery request r1-09978c76-recovery-read: original own SID, no runs/uploads, all listed original requests SUCCEEDED. No protected operation, no other owner acquired or changed. Global LEASED inventory read r1-09978c76-owner-inventory eventually SUCCEEDED, INV-d86cca9fa4b15a687ff075ac5ac319bb, 552 tasks, filtered tasks empty, as_of 2026-12-02T17:06:25.714868Z. It was pending when independent portable research began; not used as native execution authorization.

## Theorem

Let p run through primes, R = kappa p^nu for fixed kappa>0 and 1/2<nu<1. The same proof permits nu=1 if kappa<1/2, but we state the result for nu<1. Let X be the nonzero primitive integer vectors x in Z^6 with Euclidean norm ||x||<R. Both signs are included. For sufficiently large p, R<p/2. Write N=|X|; let n_l be the count of X on each projective line l in F_p^6; L=#occupied lines, E=sum_l n_l^2, P=1+p+...+p^5. V is the volume of the Euclidean unit six-ball, V=pi^3/6, used only in the external lattice theorem. Define
rho=(2nu-1)/3>0.
Then
N = (V/zeta(6)) R^6 + O(R^5+R),
E-2N = [V^2/zeta(6)^2] R^12/p^5 (1+O_{nu,kappa}(p^{-rho})).
All constants here are for fixed nu,kappa. No hypothesis on the distribution of prime residues is needed for this external pair-counting theorem.

In particular at the original inert-prime scale nu=5/6, A=V kappa^6/zeta(6), we obtain the previously missing matching lower asymptotic:
(E-2N)/p^5 = A^2 + O_kappa(p^{-2/9}).
This is a quantitative asymptotic for the actual primitive pairs, not merely a finite-sieve majorant. Since m_l=n_l/2 counts primitive sign pairs, uniform random projective line has
E_l m_l -> A/2, E_l[m_l(m_l-1)] -> A^2/4, Var_l(m_l) -> A/2.
Thus the first two factorial moments equal those of a Poisson variable of mean A/2. They do not determine its distribution or its occupancy probability. No Poisson law is asserted.

## 1. Rank-two removal and anisotropic rectangle bound

Call an ordered pair of integer vectors nonparallel if x,y have rank two over Q. In X, rational proportionality implies y=x or y=-x; hence E-2N counts exactly the ordered, congruence-collinear, rationally nonparallel primitive pairs.

Let Q(d,e) count all such nonparallel congruence-collinear pairs with ||x||,||y||<R (not requiring primitive), d|x coordinatewise, e|y coordinatewise. Here d,e are positive integers; nonzero vectors force d,e<R. Take H=ceil R, K=H/d, M=H/e. For sufficiently large p, K,M<p. Scale x=d a,y=e b, which preserves rational rank and projective collinearity because p is coprime to d,e. For every nonzero pair, unique t in F_p^* satisfies b=t a mod p. Coordinate pairs lie in
Lambda_t={(u,v) in Z^2:v=t u mod p}, det Lambda_t=p.
Consider the rectangle [-K,K] x [-M,M]. If it has two independent lattice points, choose a nonzero shortest lattice vector w for the norm max(|u|/K,|v|/M), of norm lambda<=1. It is primitive in Z^2: gcd(w)<p since both coordinates have absolute value<p, and division by a common divisor coprime to p preserves the congruence. There exists a rectangle point z independent of w; det(w,z) is a nonzero multiple of p, so p<=2lambda KM. In particular KM/p>=1/2.
For every rectangle point det(w,z) is a multiple of p in an interval of length <=4lambda KM. On a fixed such line the points have primitive integer direction w and their number is <=1+2/lambda by the coordinate attaining its normalized sup norm. Therefore the total lattice point count on the rectangle is
<= (1+4lambda KM/p)(1+2/lambda)
<= 1+16 KM/p <=18 KM/p,
using lambda<=1 and 1/lambda<=2KM/p.
If there are no independent points, no six-coordinate nonparallel pair is possible. Thus regardless of aspect ratio, each slope contributes at most (18 H^2/(de p))^6 nonparallel pairs. Summing over slopes,
0<=Q(d,e)<=(p-1)(18 H^2/(de p))^6
=O_kappa(R^12/[p^5 (de)^6]).
This is the essential new uniform bound for large divisibility moduli. It does not count the potentially dominant rational rank-one fibers as rank two.

## 2. Typical slopes and a growing double Mobius truncation

Let alpha=(2-nu)/3, so 1/3<alpha<1/2, alpha+nu-1=1-2alpha=rho. Use ordinary (unscaled) sup-norm shortest vector w_t in Lambda_t with length ell_t. By pigeonhole on [0,floor(sqrt p)]^2, ell_t<=floor(sqrt p). A primitive w_t with ell_t<p determines the slope by its two coordinates. The number of atypical slopes ell_t<p^alpha is O(p^{2alpha}). All others are typical.

As in the preceding saved note, complete primitive w_t to a determinant-p basis by Bezout and subtract an integer multiple of w_t to reduce its coordinate with absolute value ell_t to <=ell_t/2. The other coordinate is bounded by p/ell_t+ell_t/2. Thus the product lattice Lambda_t^6, reordered as (a,b), admits fundamental cells of diameter O(p^{1-alpha}), volume p^6, uniformly on typical slopes.

Choose J=floor(p^{rho/2}). For 1<=d,e<=J count all lattice pairs (a,b) in the product of open six-balls of radii R/d,R/e. Tiling by fundamental cells sandwiches the count between products of the volumes of these balls with radii diminished/increased by O(p^{1-alpha}), divided by p^6. This is valid for open boundaries; both reduced radii positive for large p because max(d,e) p^{1-alpha}/R=O_kappa(p^{-rho/2}). Uniformly in typical slopes the count is
V^2 R^12/[p^6 (de)^6] (1+O_kappa(max(d,e) p^{-rho})).
The number of typical slopes is p+O(p^{2alpha}). Their total count therefore has leading value V^2 R^12/[p^5 (de)^6] and error bounded by O_kappa of that leading value times (1+max(d,e))p^{-rho}. Adding atypical nonparallel pairs costs at most O_kappa(R^12/[p^5 (de)^6] p^{-rho}) by Section 1.

## 3. Remove dependent pairs on typical slopes, with a summed bound

If a=0 or b=0 on a congruence slope, both are zero (norms<p); at most p such origins across slopes for each d,e.
Otherwise rationally dependent a,b can be written a=kz,b=lz, k,l nonzero integers and z primitive, chosen up to sign. Since z has at least one nonzero coordinate modulo p, (k,l) lies in Lambda_t. Typicality implies max(|k|,|l|)>=p^alpha. Therefore
||z|| < T=R/[min(d,e) p^alpha].
For each such z the number of possible ordered k,l is <=4 R^2/(de ||z||^2), and any nonzero pair determines its slope uniquely. For T>=1 the elementary lattice shell bound sum_{0<||z||<T} ||z||^{-2}=O(T^4) follows from #points of norm <=u=O(u^6) for u>=1 and dyadic shells; for T<=1 there are no vectors. The sum of rationally dependent nonzero pairs over typical slopes for fixed d,e is thus at most
O(R^6/[de min(d,e)^4 p^{4alpha}]).
After summing over d,e<=J, a generous bound including origins is
O(p J^2 + R^6 p^{-4alpha}(1+log J)^2).
Relative to R^12/p^5, these terms are O_{nu,kappa}(p^{-17rho}+p^{-7rho}(1+log p)^2), since 5-6nu-4alpha=-7rho. They are o(p^{-rho}). No assumption of independence of primitive conditions or uniform primitive densities at growing moduli is made.

## 4. Exact inversion and asymptotic

For nonparallel pairs the two primitive indicators can be inverted independently:
E-2N = sum_{d,e>=1} mu(d)mu(e) Q(d,e).
This is a finite exact equality because d,e<R. By Section 1 the absolute error from the tail max(d,e)>J is O_kappa(R^12/p^5 * J^{-5}), using summability of d^{-6}. Within the cutoff use Sections 2 and 3. The error with factor max(d,e) is summable since sum_{d,e>=1}(1+max(d,e))/(de)^6<infinity. The truncated main coefficient is (sum_{d<=J}mu(d)/d^6)^2=zeta(6)^{-2}+O(J^{-5}). Thus total relative error is O_{nu,kappa}(p^{-rho}). This establishes the asserted lower and upper asymptotics. The N formula is the preceding note's standard primitive-ball volume Mobius count.

## 5. Radius-regime implications and relevance to the frozen geometric gate

For the inherited penultimate inert block p=3 or 5 mod 7, divide I_r=p^r Z^6 by p^r. The local bad fraction for a short-witness radius R is exactly b=L/P, independently of r. At the frozen positive threshold kappa, nu=5/6, the bounds in the prior note remain valid, now with an actual asymptotic second factorial moment and a power error.

The same analytic result distinguishes three scale regimes. For 1/2<nu<5/6, E-2N=o(N), since R^6/p^5->0. The integer sign-pair inequality L>=N/2-(E-2N)/8 and the upper L<=N/2 prove
b ~ [V/(2 zeta(6))] kappa^6 p^{6nu-5}.
More explicitly the relative error is O_{nu,kappa}(p^{-nu}+p^{6nu-5}+p^{-1}).
For 5/6<nu<1, Cauchy-Schwarz gives L>=N^2/E, with E-2N~V^2 R^12/[zeta(6)^2 p^5] and N~V R^6/zeta(6). It follows that
0<=1-b=O_{nu,kappa}(p^{5-6nu}+p^{-rho}).
Thus the critical radius exponent for a nontrivial occupied fraction is 5/6 in this sense. At nu=5/6 no exact fixed-kappa occupancy law is concluded. These modified radius regimes describe the same external line observer as a function of R; shrinking the actual geometry constant is not accepted as reaching the frozen fixed-positive epsilon-zero goal.

There is also an exact collision-free lower regime R<=sqrt(p): for every projectively collinear x,y all two-coordinate minors are multiples of p. Each is at most ||x||||y||<R^2<=p in absolute value, so vanishes. Primitive pairs are necessarily +/-; L=N/2 exactly. This observation needs neither a limit nor a shortest-slope estimate.

No new bound on the weighted CRT discrepancy across different primes has been proved. The prior lower bound on the full-conditioning arithmetic majorant remains a valid obstacle for that particular majorant, not for actual mixed-index probabilities. The prior exact weighted atom identity is retained. The frozen gamma/alpha frontier and four locks are unchanged. For a follow-on: investigate factorial moments of order >=3 by higher-rank congruence lattices, explicitly separating rational rank-deficient configurations (e.g. x+y=z); or derive weighted joint CRT discrepancy for the actual mixed-index short-witness family. Neither Poisson occupancy nor epsilon-zero closure is asserted.

## 6. Exact finite cross-check and evidence

Verifier ceb84a76f1837c3788c816380676300907d68ee8:research_notes/portable_direct/2026-12-03_r1_x6cm_exact_second_moment_09978c76_check.js, blob 9ffcb980c0e5585f6a8b9a3f065a43a619aa575c. It executed in code-mode V8, then the entire immutable readback was compared byte-for-byte and executed again with identical output. The regression uses closed integer balls and external integer arithmetic, not native BRC, and not an extrapolation to the asymptotic theorem.

16,544 slope/rectangle cases, including 3,736 rank-two rectangles; all rank-two determinant and rectangle count bounds checked. Four signed 6-ball enumerations: direct line energy minus 2N compared with exact double Mobius inversion of all nonparallel pairs, and the uniform bound on Q(d,e) checked using BigInt. 15,438 assertions, zero failures. Number-valued finite counts are safe integers at this test range (the largest total vector count is 252672, its square <2^53). Square roots in enumeration merely choose the starting nonnegative integer loop bound for small exact remaining integer squares; integer square comparison determines membership.

p | H | all nonzero | N primitive | L | E | E-2N | double Mobius
---|---|---|---|---|---|---|---
13 | 4 | 23792 | 23296 | 11618 | 46832 | 240 | 240
17 | 5 | 84768 | 83344 | 41582 | 167408 | 720 | 720
19 | 5 | 84768 | 83344 | 41612 | 167168 | 480 | 480
31 | 6 | 252672 | 247992 | 123936 | 496464 | 480 | 480

This check covers the new anisotropic bound and exact inversion, not a certification of the analytic asymptotic by enumeration. The proof supplies the unbounded conclusion. Original formal Task remains untouched. Mother OPEN. Independent mathematical review NOT_REVIEWED.
