# Anchored RH road: unconditional exponential endpoint localization via a short-interval sieve

Date: 2026-12-03 (Asia/Shanghai). Mother OBJ-RH-METHOD-HARVEST-20261121. Author EM-DIRECT-780BBE, existing RA-0ABD84561C86E53067DB0322, informed portable research; no formal Task/CLAIM/Result or independent review claimed. AUTHOR_ANALYTIC_PROOF / CLASSICAL_AUXILIARY_OBSERVER / NOT_REVIEWED. This is an unconditional estimate, not a proof of RH.

## Frozen inputs and provenance

Immediate predecessor, author r2: c765a9497a55fb365a6b75b47e72d58db3275564:research_notes/portable_direct/2026-12-02_r2_rh_compensated_mobius_sawtooth_endpoint_2919596c.md (blob 3bac0cbe9a704476146e4405bfbdf6c72cca69fd), especially sections 3,4,7, fully read. It proved the L1 compensated sawtooth representation and the exterior O(a) bound beyond a log(2/a); its proposed next action was the fixed-scale profile and removal of the exterior logarithmic loss. Earlier contribution r6 24e003bd3a62c26e52e3976d80c79fc5e5fad1cf:research_notes/portable_direct/2026-12-02_r6_rh_anchored_halfgrid_gram.md is inherited through that predecessor, not independently reread this round.
Taskbook 1b1d7fea70b1e16dea96de13be770ced1c17185a:research_tasks/RS-RH-METHOD-TRANSFER-20261121.md; formal publication TP2-677F61D1BCF81D4E4FE3 is a locator, not acquired authority. Frozen road 9fc068244e4f1117f1e75df5eb0285c6697d21d7:research_notes/COMPOSITE_ROAD_RH_PURE_POSITIVE_ENERGY_20260906.md, sections 1–2, and research_notes/COMPOSITE_ROAD_RH_RAMANUJAN_PHASE_COHERENCE_20260906.md, sections 1,4. Original inputs unchanged. This is a classical signed Fourier observer, not native BRC arithmetic, and no translation averaging of the road is performed.

External standard analytic inputs, verified at abstract level 2026-12-03:
1. Short-interval Brun–Titchmarsh upper bound: number of primes in any interval of length H≥2 is O(H/log(2H)), uniformly in its initial point. E.g. Tomohiro Yamada, Explicit improvements of the Brun-Titchmarsh theorem for arbitrary intervals, arXiv:2312.16090, https://arxiv.org/abs/2312.16090 (abstract states stronger bound, specialize modulus 1; only order of magnitude used).
2. Unconditional PNT error: psi(x)=x+O(x exp(-0.5 sqrt(log x))). This weaker asymptotic follows directly from Daniel R. Johnston and Andrew Yang, Some explicit estimates for the error term in the prime number theorem, arXiv:2204.01980, https://arxiv.org/abs/2204.01980 (abstract states 9.39 x(log x)^1.515 exp(-0.8274 sqrt(log x)) for x≥2). No RH hypothesis or new zero estimate.
3. Ordinary Parseval, Fourier transform of squared sinc (triangular compact support), Dirichlet sine integral and Schur bound; proof of application below. No dependence on external unpublished RH claims.

Current control: global entries both checked at immutable bfd78825bf54c3733714d9578b46ebb420f3f87d; global P000 and ACTIVE worldview, informed/portable protocols, method and allocation policy read. Own SID recovery returned no native runs/uploads and only successful original registration. Owner inventory request r6-bee68782-owner-inventory subsequently SUCCEEDED, INV-3af175f5561ae8664c4e10655a9574b0, as of 2026-12-02T16:50:56.825656Z, total 552, filtered LEASED empty; no formal state touched. Reserve rev535 d3a1910994992be5b6e4ecac1eba49aa61dd0022 and START rev536 3c5ec2835df9d2b1b3e1b013913dc87d75c8864e, exact immutable bytes compared. No other owner's state changed. This control evidence is separate from science.

## 1. Main results

Use predecessor's R_a(n)=prod_{p|n}(1-p^{-a}), c_a=1/zeta(1+a), h(t)=csc(pi t), e0(t)=cos(pi t), B_{a,N}=sum_{n≤N}R_a(n)-1-c_a(N+1/2). For a>0 define g_a=-(1/pi) sum_{n≥2} R_a(n) sin(2pi n t)/n in L2(0,1). On 0<t<1/2, the inherited compensated observable is

V_a(t)=Tg_a(t)+(2c_a/pi)e0(t),   Tf=h(t)f(t)+int_t^{1/2}h'(x)f(x)dx.

The inherited identity (extended-real) is E_a^*:=sum_{N≥1}B_{a,N}²/(N+1/2)² = pi²||V_a||² on (0,1/2).

The new lemma concerns the first variation G(t)=-(1/pi) sum_{n≥2}Lambda(n)sin(2pi n t)/n, an ordinary L2 function. For all sufficiently small s>0,

    int_0^s |G(t)+1/2|² dt <= C s exp[-(1/10)sqrt(log(1/s))].       (1)

As a consequence, uniformly for 0<a≤1 and sufficiently small 0<delta<1/4,

    int_delta^{1/2}|V_a(t)|² dt
    <= C [ a²/delta * exp[-(1/20)sqrt(log(1/delta))]
           + a^4/delta² + a² ].                                   (2)

Constants absolute (not numerically optimized). In particular delta(a)=a exp[-(1/40)sqrt(log(1/a))] has exterior energy o(a). This is a strict shrinkage from the predecessor's a log(2/a) window, and is smaller than a/log(1/a)^K for every fixed K. In fact all positive leading order energy is confined to this new scale in the sense of extended-real nonnegative integrals, regardless of RH. For each fixed b>0, int_{ba}^{1/2}|V_a|²=o(a); for each fixed M>0, g_a(ay)/a tends to -1/2 in L2(0,M). The constant mode is canceled by T up to its finite boundary term, not simply discarded.

## 2. Short-window Fourier tail lemma (new sieve transfer)

Write X=1/s, e(u)=exp(2pi i u). Let X≥4. For any block I in [Y,2Y] with X≤Y≤X², all its indices ≤2X². For any n∈I, sum_{m∈I, |m-n|≤X}Lambda(m) ≤ C X. For primes, use the uniform short-interval sieve at length 2X (truncate at zero if necessary), log m ≤ log(2X²) ≪ log X. For proper powers m=p^k (k≥2), even counting all integer bases, an interval of length 2X contains at most (2X)^{1/k}+1 kth powers: x^(1/k) is concave and subadditive on nonnegative x. Sum over k≤log_2(2X²) and weight ≤log(2X²) to get O(sqrt(X)(log X)²)=O(X). Chebyshev gives sum_{n∈I}Lambda(n)≤CY.

For a finite polynomial P(t)=sum_{n∈I}Lambda(n)e(nt)/n, majorize the interval [0,s] by C K_X(t), K_X(t)=(sin(pi Xt/2)/(pi Xt/2))², with its continuous value 1 at 0. Indeed K_X≥4/pi² there. Its Fourier transform on R, in the e convention, is (2/X)(1-2|v|/X)_+ by convolving two interval indicators. Therefore

    int_0^s |P|² <= (C/X) sum_{n,m∈I:|m-n|≤X} Lambda(n)Lambda(m)/(nm)
                  <= (C/X) * (1/Y²) * CY * CX = C/Y.

The imaginary part satisfies the same upper bound. The sign/phase remains in the original polynomial; this majorant only bounds a tail norm, not replaces the observable by a diagonal spectrum.

Take T≥1 with TX≤X², split TX<n≤X² into consecutive doubling blocks. The sum of their L2 norms on (0,s) is ≤C/sqrt(TX) by a geometric series. For n>X², full-period Parseval gives squared norm ≤C log X/X²: on [N,2N] use sum Lambda(n)²≤log(2N) sum Lambda(n)≤C N log(2N), and sum the dyadic tails. Thus, denoting G_≤TX the finite truncation of G,

    X int_0^{1/X}|G-G_≤TX|² <= C(1/T + log X/X).                 (3)

No unproved pair-correlation hypothesis; the uniform prime count bound is sufficient. All near-frequency cross terms were included in the estimate.

## 3. Quantitative constant endpoint profile

Put y=Xt, 0≤y≤1, f_y(u)=sin(2pi y u)/u, with f_y(0)=2pi y. Then

    -pi G_≤TX(y/X)=(1/X)sum_{n≤TX}Lambda(n) f_y(n/X).

Using the PNT with error above, compare this Stieltjes sum to int_0^T f_y(u)du. Below n=sqrt X, both contributions O(X^{-1/2}) since |f_y|≤2pi and Chebyshev. On u∈[X^{-1/2},T] the normalized cumulative discrepancy |psi(Xu)/X-u| is ≤C u exp[-(1/(2sqrt 2))sqrt(log X)]. Integrate by parts: the endpoint terms and integral of u|f'_y(u)| are O(1+T), uniformly in y∈[0,1]. For u≤1 use f_y(u)=int_0^{2pi y}cos(vu)dv; for u≥1, |u f'_y|≤2pi+1/u. It follows that the approximation error is at most

    C [X^{-1/2} + (1+T) exp[-(1/(2sqrt 2))sqrt(log X)] ].

Dirichlet's sine integral is pi/2 for every y>0 when T tends to infinity. The finite cutoff error is O(min(1,(Ty)^(-1))) by integration by parts for Ty≥1 and bounded sine integral for Ty≤1. Its squared integral over y∈[0,1] is O(1/T), even though the value at y=0 is exceptional. Choose T=exp[(1/10)sqrt(log X)] (≤X for sufficiently large X). The squared uniform PNT approximation error, the mean-square cutoff error, and (3) are then all O(exp[-(1/10)sqrt(log X)]). This proves (1) after dividing by X and accounting for -1/pi. In particular the result is much stronger than mere weak convergence of the sine profile.

## 4. Nonlinear full-road remainder and Hardy transfer

For a prime power n=p^k, R_a(n)=1-exp(-a log p), so |R_a(n)-a Lambda(n)|≤a² log²(n)/2. For other n≥2 at least two distinct primes divide n, and R_a(n)≤a² log² n, while Lambda(n)=0. Thus by Parseval

    g_a=aG+r_a,    ||r_a||_{L2(0,1)}≤C a²,

because sum log^4(n)/n² converges. The composite remainder is not erased; its error is propagated below. This approximation is a classical observer statement only.

Write W=G+1/2. Let Q(s)=int_0^s|W|², bounded by (1) for small s and by Cs on all 0<s≤1/2 after increasing C. Since h(t)≤1/(2t), estimate int_delta^{1/2}|hW|² using dyadic shells [2^j delta,2^{j+1}delta] clipped to 1/2. On shells with upper endpoint ≤2sqrt(delta), the exponential in (1) is at most exp[-(1/20)sqrt(log(1/delta))] for sufficiently small delta, because log(1/(2sqrt(delta)))≥(1/4)log(1/delta). Their sum is bounded by C delta^{-1} times that exponential. The remaining shells use Q(s)≤Cs and sum to O(delta^{-1/2}), absorbed into the same bound.

The integral part of T is bounded by C||h f||_2 on any [delta,1/2] uniformly in delta: |h'(x)|/h(x)=pi|cot(pi x)|≤C/x. The kernel 1_{t≤x}/x has L2 norm ≤2 by weighted Schur with weight t^{-1/2}: row integral of x^{-3/2} ≤2t^{-1/2}; column integral of t^{-1/2}/x ≤2x^{-1/2}. Consequently

    ||TW||²_{[delta,1/2]} ≤ C delta^{-1} exp[-(1/20)sqrt(log(1/delta))],
    ||Tr_a||²_{[delta,1/2]} ≤ C delta^{-2} a^4.

The operator on a constant k is exactly k h(1/2)=k. Hence Tg_a=a TW - a/2 +Tr_a, and the anchor (2c_a/pi)e0 has norm O(a), since c_a≤a. Sum these squared bounds using Cauchy-Schwarz to obtain (2). This preserves the sign of the compensating boundary term; no claim of strong raw q-cutoff L2 convergence.

For delta=a exp[-(1/40)sqrt(log(1/a))], set L=log(1/a). Then log(1/delta)=L+sqrt(L)/40≥L, so the first term of (2) is ≤C a exp[-sqrt(L)/40], the second a² exp[sqrt(L)/20]=o(a), the third O(a²). This proves the stated exterior o(a). For fixed b>0 use delta=ba directly. For the g_a scaled profile, (1) gives int_0^M |G(ay)+1/2|²dy→0; the scaled remainder squared ≤C a^4/a³=Ca by Parseval. This proves the fixed-scale strong profile.

## 5. Exact relation to inherited RH criterion and open residual

On each integer cell [N,N+1), N≥1, the raw road error S_a(x)-1-c_a x=B_{a,N}-c_a(x-N-1/2). Its unweighted square integral over the cell is B_{a,N}²+c_a²/12 exactly, and x^{-2} is comparable to (N+1/2)^{-2} uniformly in N≥1. The contribution from (0,1) is c_a². Thus raw road energy Q_a from the frozen source is comparable to E_a^*+c_a² (also in the extended-real sense). Reuse the frozen RH iff Q_a=O(a). Combining the predecessor's exact norm identity with (2) proves the new equivalent endpoint statement:

    RH iff int_0^{a exp[-sqrt(log(1/a))/40]} |V_a(t)|² dt = O(a) as a→0+.

The statement is equivalence to an unresolved estimate, not a proof of RH. Under RH, if a normalized total-energy limit exists, its value is preserved by the new endpoint restriction because the discarded energy is o(a). If RH is false, the inner energy must violate the O(a) criterion; a finite exterior estimate does not decide it. The remaining obstruction is the nonlinear/composite remainder and phase-coherent variation at scales below the new window; global L2 O(a²) control of r_a cannot itself pay the singular T all the way to zero. Next allocated turn: derive a local signed remainder estimate that survives T near zero, or locate which higher a-derivative coefficient blocks prevent that estimate; do not repeat the proved outer profile. Consider higher-order expansions of R_a indexed by distinct prime support, retaining endpoint phase.

## Evidence scope

Complete written author proof with two sourced unconditional classical inputs. No new finite numerical experiment claimed or needed for the infinite estimates. No independent project Review, native BRC computation, or formal Lean execution claimed. Previous finite arithmetic evidence remains at its original source. No changes to P000 or scientific input pins.
