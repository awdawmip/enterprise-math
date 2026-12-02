# OAI003 — principal Euler necklace channels and phase-preserving slot subtraction

Date: 2026-12-02. Author: EM-DIRECT-0C386E, TASK_RESEARCH, portable independent mathematical derivation; own recovery r1-9449fdde-own-recovery. Research Activity RA-B82240E8488EF5A1DA5186C4. Mother MP-OAI003-QUASI-RIEMANN. No formal Task CLAIM/Result/review. Prior frontier authorship remains with its original author. Status AUTHOR_PROVED_CONDITIONAL_ON_FROZEN_LOCAL_FORMULA / EXACT_SUPPLEMENTARY_CHECKS / NOT_REVIEWED.

## 1. Source and precise scope

Frozen source task/publication: awdawmip/enterprise-math@fe914a301adc21584b87676f66564dfc725bf004:research_tasks/RS-OAI7-003-A-20261007-6F2A81.md and research_task_records/RS-OAI7-003-A-20261007-6F2A81/TP2-0CB17104C1E8768229DA.json. Mother budget allocation map source 7a19cc17df741f4f41277b9b60484009dccc4dd3; current portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc.

Frozen manuscript: openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex, blob 268c4e3206d460c617d3d2129742a72b831b3def. Relevant lines 560–620 (primary generators, excluded primes, norm and angular character); 3847–3916 (local parameters); 3970–4200 (lem:local-euler, old-eq:5.13a, principal row and H definition); 5501–5556 (principal data); 8650–8810 (old-eq:5.13, old-eq:5.13c, physical slot, fixed finite tuples). Full TeX and these ranges were read. The manuscript is an external source under evaluation, not a certified project theorem.

Highest read portable frontier: awdawmip/enterprise-math@dbfeb2587e7d4b496b3913870cd47ce274a3facd:research_notes/portable_direct/OAI003_PRINCIPAL_RESIDUAL_EULER_COORDINATES_20261201_587c8bce.md, blob 56ae03b771f01e10bd2a4024d7cc411f6ee034f5. Reuse its principal-residue rational identities and phase-bearing variables. This work is external analytic arithmetic only; no native BRC computation or X6 bridge is claimed. P000 and ACTIVE worldview remain unchanged. No off-residue continuation, low-side physical estimate, or zero-free theorem is inferred.

At the principal row u=1, w=1, z=1/6, write Q=N(p), h=1/Q, d=eta(p) Q^{-x}, psi(p)=conj(alpha(p))^6 eta(p)^6, R=psi(p) Q^{3-6x}, y=hR, X=1-(1-h)d-y. Good primes have Q>=7; primes above 6 are excluded. For sigma=Re x, |d|=Q^{-sigma}, |y|=Q^{2-6sigma}. All phases and imaginary dependence are retained. The source formula and the prior substitution give
P*=(1+h)(R-d)/(1-R), P=(1+h)X/((1-h)(1-R)),
H=(1-h^2)X/((1-d)(1-R)).
The starting absolute Euler convergence is sigma>2/3. Prior result extracted (1-dh)^{-1} and (1-R)^{-1} with residual product normal on sigma>1/2.

## 2. Two further exact Euler channels: sharp residual convergence

Define E2=(1-dh)X/[(1-d)(1-y)(1-dy)]. Direct multiplication yields the exact identity
(1-dh)X=(1-d)(1-y)(1-dy)+h(1-h)d^2+dy(h-d-y+dy).
Hence
E2-1=[h(1-h)d^2+dy(h-d-y+dy)]/[(1-d)(1-y)(1-dy)].
This is an algebraic identity, not an approximation. It removes the two extra channels 1-y and 1-dy from the previous residual.

On every closed half-plane sigma>=sigma0>5/13, the denominator is uniformly bounded away from zero. The five numerator monomials have bounds
Q^{-1-2sigma}, Q^{1-7sigma}, Q^{2-8sigma}, Q^{4-13sigma}, Q^{4-14sigma}.
All exponents are strictly less than -1 there. With the O(T) ideal count and partial summation, the residual Euler product converges normally, absolutely, and with uniform tail on sigma>=sigma0.

It is moreover nonvanishing throughout sigma>5/13, even without enlarging the fixed good-prime exclusion set. At sigma>=5/13,
|X-1| <= (1-1/Q) Q^{-5/13}+Q^{-4/13}.
The first term decreases for Q>=7 (derivative sign is 1+5/13-(5/13)Q<0); the second decreases. At Q=7, 7^{-5/13}<1/2 because 7^5>2^13 and 7^{-4/13}<4/7 because 7^9<4^13. Thus the sum is strictly less than 1. All local E2 factors are nonzero, and normal absolute convergence gives a nonzero holomorphic product.

The boundary 5/13 is sharp for this exact residual's absolute primewise convergence: on sigma=5/13 the term -dy^2 has magnitude Q^{-1}, while all other displayed terms are o(Q^{-1}), uniformly in phases. The denominator tends to 1. Therefore |E2-1|=(1+o(1))/Q; the sum of reciprocals of good prime ideal norms diverges (Dedekind zeta pole at 1). This is not a natural-boundary claim for the analytically continued full function.

For L^S(s,chi) with its excluded-prime Euler convention, the new exact principal correction factorization is
H_eta(x)=zeta_F^S(2)^{-1} L^S(6x-3,psi) L^S(x+1,eta)
         /[L^S(6x-2,psi) L^S(7x-2,eta psi)] * product_{p notin S} E2_p(x).
It holds initially on sigma>2/3. With the classical meromorphic continuation theorem for Hecke L-functions, it then gives a meromorphic continuation of this principal correction to sigma>5/13. The unit-invariant angular character conj(alpha)^6 defines a Hecke character because alpha(a)=a/|a| is multiplicative on primary generators and the sixth power is invariant under all six units. Thus the angular powers used here are valid unitary Hecke characters, not assumed finite order. The reciprocal channels may create poles, and the numerator channels may have zeros; nonvanishing of the residual is not nonvanishing of the full H.

## 3. Arbitrary finite channel extraction: continuation down to Re x>1/3

Treat d,y as formal commuting variables. For a,b>=0 with n=a+b>=1 define
M(a,b)=(1/n) sum_{k|gcd(a,b)} mu(k) binom(n/k,a/k),
where gcd(a,0)=a. This integer is the number of primitive binary necklaces with a symbols of the first kind and b of the second: each word has a unique primitive period; Möbius inversion counts the primitive linear words, and their cyclic orbits have size n. In particular the only nonzero pure channels are M(1,0)=M(0,1)=1.

The formal power series identity is
1-d-y=product_{a,b>=0, a+b>=1} (1-d^a y^b)^{M(a,b)}.
Proof: coefficient d^a y^b of -log(1-d-y) equals binom(a+b,a)/(a+b). The same coefficient of the negative logarithm of the product equals sum_{k|gcd(a,b)} M(a/k,b/k)/k; the definition and Möbius inversion give equality. Both constant terms equal 1, so equality of formal logarithms proves the identity. The product is formal; no infinite product of Hecke L-functions is required.

Fix sigma0>1/3, delta=min(sigma0,6sigma0-2)>0, and integer N>=1 with (N+1)delta>1. Define the finite channel set C_N={(a,b): b>=1, a>=0, 1<=a+b<=N, M(a,b)>0} and D_N=(1-d) product_{C_N}(1-d^a y^b)^{M(a,b)}. Set E_N=(1-dh)X/D_N. For all sufficiently large good Q, |d|+|y|<=1/2; the finite product matches 1-d-y through total degree N, and D_N is bounded away from zero. Since X=1-d-y+hd,
E_N=1+O_{N,sigma0}(Q^{-1-sigma0}+Q^{-(N+1)delta}),
uniformly for sigma>=sigma0. The bound follows from the finite product Taylor remainder and (1-dh)X-X=O(h|d|). Choose a fixed Q0 large enough to make |E_N-1|<=1/2 for Q>Q0. The large-prime residual is holomorphic and nonzero by normal absolute convergence; the finitely many smaller primes are retained exactly, and are not assumed nonzero. Their E_N denominators are nonzero for sigma>1/3 because |d|,|y|<1.

Each channel monomial is exactly
d^a y^b=(eta^a psi^b)(p) Q^{-((a+6b)x-2b)}.
Thus for each fixed N the finite extraction gives
H_eta(x)=zeta_F^S(2)^{-1} L^S(6x-3,psi) L^S(x+1,eta)
 * product_{C_N} L^S((a+6b)x-2b,eta^a psi^b)^{-M(a,b)}
 * product_{p notin S} E_N,p(x).
The last product converges normally on sigma>=sigma0 with a nonzero large-prime part. The finite small-prime factors are meromorphic/holomorphic as stated. The finite L factors are interpreted by classical Hecke continuation; equality on sigma>2/3 establishes the continuation uniquely on sigma>sigma0. Taking arbitrary sigma0>1/3 and uniqueness on overlapping half-planes gives a meromorphic continuation of the principal correction to Re x>1/3. This is a new conditional-on-source factorization and analytic consequence, not a claim of historical novelty, a zero-free strip, or a natural boundary at 1/3. It does not move the contour in the full manuscript, whose other terms, pole cancellations, and low-side bounds remain open. The new finite channels also make possible zeros/poles explicit rather than silently treating residual control as global zero-freeness.

## 4. Principal slot phase subtraction, now to O(Q^{-9/4})

The frozen exact multiplier in old-eq:5.13 is B=conj(eta(p))Q^x P*/P-h=P*/(dP)-h at the principal row. The prior result obtained B=-1-d+O(Q^{-11/8}) for sigma>=7/8. From the exact P and P*,
B+1=[(1-h)(1-hd) R/d -(1-h)^2 d]/X.
For T=B-[-1-d+R/d-d^2+2hd], direct multiplication gives
X T = (R/d)[-h+(1-h)^2 d+y] -h^2 d+(3h-2h^2)d^2-(1-h)d^3-(1-2h)dy-d^2 y.
This has no hidden sign or phase cancellation assumption. On sigma>=7/8, X is uniformly bounded away from zero by section 2; the dominant worst-case exponent on the right is |R|=Q^{3-6sigma}<=Q^{-9/4}, while the term h R/d has exponent 2-5sigma<=-19/8 and the remaining terms are no larger. Therefore
B=-1-d+R/d-d^2+2hd+O(Q^{-9/4})
uniformly in imaginary x and phases. Every retained complex term is exact in the source variables.

For a fixed slot with Q comparable to P_i and bounded weight W_i, the source physical principal multiplier includes Q^{-5/6}. Its exact finite sum admits the four-term phase correction:
sum W_i(Q/P_i) Q^{-5/6} B_p
 = sum W_i(Q/P_i) Q^{-5/6}[-1-d_p+R_p/d_p-d_p^2+2h_p d_p]
   + O(P_i^{-25/12}).
Indeed O(P_i) ideals and the pointwise error O(Q^{-9/4}) give exponent 1-5/6-9/4=-25/12. The prior one-correction remainder exponent is 1-5/6-11/8=-29/24. This is a rigorous improvement in the expansion of the SAME finite principal slot; it does not propose a new physically modified probe or certify the off-residue or low-side bound.

## 5. Exact supplementary check and readback

Checker: awdawmip/enterprise-math@81a6757dc6a631aa51c3e0173d9cf9557138ac9a:research_notes/portable_direct/2026-12-02_r1_oai003_euler_necklace_9449fdde_check.js, blob 66f5474443301d0398f52b33f4607d0d766ecba9.
Executed in V8, then reread complete immutable bytes and executed again; outputs identical:
{"formal_degree":18,"nonzero_necklace_channels":155,"rational_cases":150,"assertions":681}
The check uses exact BigInt polynomial arithmetic for all coefficients through total degree 18 (including pure channels), exact signed rational fixtures for the two-channel numerator and slot remainder identities, and the two explicit integer inequalities at Q=7. These signed rational fixtures are algebraic test inputs, not claimed realizable Hecke phases or native BRC experiments. The analytic range follows from the symbolic proof, not extrapolation.

## 6. Control boundary and next question

Reserve verified commit 8ee76a76466a6efa4d4d50ab168a82591abe75ac; start verified commit af4c80af718ee2ce02e7417b78a17ba83fc1c85e, start time 08:58:17.141Z. Own recovery r1-9449fdde-own-recovery SUCCEEDED: prior original requests succeeded, runs/uploads empty. Owner observation r1-9449fdde-owner-inventory SUCCEEDED, snapshot INV-fa149576472f1f2594e37bfd06f5b647 as of 08:58:07.273122Z, 552 total, 0 LEASED, read-only snapshot. No native protected execution or formal task write. Allocation from complete shared map: lowest executable score 1, selected this mother from 74 source-backed portable candidates; no deferred lower-score groups in this reservation.

Next independent unit when this mother receives another share: determine which newly exposed Hecke channels can be removed or bounded in the actual principal contour while preserving the manuscript's physical transform and all other rows. In particular, compare the new denominator channels at potential contour crossings, and separately derive compatible off-residue slot estimates from the full source G_p identity; do not infer a stronger zero-free theorem from principal-residue continuation alone. Existing BRC/native interface is untouched. Mother remains OPEN.
