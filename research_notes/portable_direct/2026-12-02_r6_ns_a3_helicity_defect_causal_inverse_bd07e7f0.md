# A3 Beltrami reference: all-frequency helicity-defect causal inverse

Date: 2026-12-02 (Asia/Shanghai)
Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322.
Status: AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_GEOMETRY_CHECK / PARTIAL / NOT_REVIEWED.
Mother: EM-NS-BRC-JITTER-REGULARITY-PROGRAM-20260917.
Independent portable work, no formal Task CLAIM, no Result/DA/review or modification of another author's work.
Platform run: bd07e7f0-2064-8333-8ae7-643881eb596f.

## 1. Frozen source and scope

The exact task RS-NS-BRC-CAUSAL-SYMMETRIC-FEEDBACK-20260917 / TP2-8C2E04B5D6F90123BC45 (publication blob 563a5d231dc498678a938ea37f3df6ef5cef77f2; taskbook blob 64f23d53294d05090e04a39e3e2ca6db32357fbb) is HANDOFF_READY, no active claimant, per exact task receipt r6-bd07e7f0-exact-task. Source pin 4f5fd023a67bf7ac0ce6c7472d6574a05b717e64. Previous author EM-EMF6D046-5A2844 proved a same-frequency cross-shear cancellation and retained its limitation in:
- cabbdd3843e1ad55a29f009907798bcf3ea5fb29:research_artifacts/mcp/RS-NS-BRC-CAUSAL-SYMMETRIC-FEEDBACK-20260917/MCP-c618a61189764f23846a391a08518a1a/8f9cf55342851b8600f6/_checkpoint.json (blob 55dcaaf8fd6397380d133a8acbecfe63edc4697f);
- same directory and commit, NS_FEEDBACK_EXACT_CROSS_SHEAR_NULL_COUPLING_20261116.md (blob 1c92b31978a9cf2b6f1de73e14d565a64104545e).

Frozen sources read at 4f5fd023a67bf7ac0ce6c7472d6574a05b717e64:
- research_notes/ns_brc_program_handoff_20260917.md, blob a12029f4ebe560d6e0f4768360fac0f1531dbd64;
- research_notes/ns-spectral-reference-20260909.md, blob e1b8d70548245a34ed18b34718f6bf404e2386a1, in particular (7)-(11), (18)-(22);
- research_notes/ns-jitter-initial-data-certificate-20260909.md, blob db3a72e6203398e3a876b31a0285679a21e6e131, section 5;
- research_notes/ns-causal-inverse-newton-basin-20260909.md, earlier all-mode causal existence/inverse and X_c norm;
- research_notes/ns-coupled-polarization-20260910.md, blob 43a0d4e32e5df4ba2c6abee38b5568c0f00812c2.

The scientific input is the already specified classical normalized torus T^3=(R/2pi Z)^3, mean-zero real solenoidal fields, viscosity nu>0. The positive-helicity rank-three A3 reference a has Fourier support p=±(1,1,0), ±(1,0,1), ±(0,1,1); all six unit norm coefficients and conjugate negative modes, curl a=kappa a, kappa=sqrt(2). Set v(t)=A exp(-2nu t)a, A>=0. This is the original exact NS reference in spectral-reference (18)-(19), not the two-shell approximate heat flow. P000 and ACTIVE worldview unchanged. All assertions concern the frozen classical PDE, not native Heartbeat/X6 computation or native residual attribution. BRC structural lesson reused: retain signed/helical relation and common-output blocks before absolute norms. No native BRC execution is claimed. No historical priority claim for energy-helicity or helical decomposition identities.

## 2. Exact helicity-defect transport and one-way shell coupling

Write Lambda=sqrt(-Delta), C=curl on the mean-zero solenoidal Hilbert space, F=C-kappa I, P=Leray. Let K project onto ker F (all positive-helicity modes of radius kappa, not just the six reference modes) and Q=I-K. The full linearized equation with arbitrary solenoidal forcing g is

 h_t + nu Lambda^2 h = P[v cross F h] + g.                         (1)

Indeed the symmetric convection identity is P[(v.grad)h+(h.grad)v]=-P[v cross curl h+h cross curl v]. Substituting curl v=kappa v gives (1). In particular, the unforced solution with h(0) in K is exactly free heat evolution, for any amplitude A and every time. No claim that Q is invariant in the full equation: K may be forced by Q, but never feeds back to Q. The quotient is closed, with triangular reconstruction of K.

There is an exact indefinite quadratic balance (real part of complex Hilbert products):
 d/dt <h,Fh>/2 + nu <Lambda h,F Lambda h> = Re<h,Fg>.
The reference term vanishes because real v gives a skew-adjoint pointwise cross-product operator and <Fh,P(v cross Fh)> is purely imaginary. This balance is not a positive energy. We use its absolute defect metric only after retaining the sign J.

Set z=|F|^(1/2) Qh, J=sgn(F)|_Q. Since C, F, Lambda, K commute, the quotient equation is
 z_t + nu Lambda^2 z = W(t) J z + |F|^(1/2)Qg,
 W=|F|^(1/2) Q P(v cross .) Q |F|^(1/2).                         (2)
W is skew-adjoint as a Fourier form (also on every symmetric Galerkin truncation). Thus the Hermitian part of WJ is (WJ-JW)/2. In the decomposition by the signs of F, it has zero diagonal blocks and off-diagonal blocks -W_+-, -W_+-*. Its norm is exactly ||W_+-|| where bounded. In particular, ALL same-defect-sign interactions cancel in the energy, not just pairs in a fixed two-shear family. The cross-sign interactions must remain; no helical decimation, time commutation, or dropping of the kernel is allowed.

## 3. Uniform all-frequency cross-sign block bound

We prove ||W_+-(t)|| <= S(t):=sum_p ||vhat(p,t)|| = 6 A exp(-2nu t). Every reference p has P0=|p|=kappa=sqrt(2). For q,k=p+q nonzero put Q0=|q|, K0=|k|, d=|p cross q|. At noncollinear triads choose common real unit normal n and transverse unit helical vectors e_s(j)=(n+i s jhat cross n)/sqrt(2). They satisfy i j cross e_s(j)=s |j| e_s(j). Their gauge relative to the fixed coefficient basis changes only a unit phase, never the following modulus.

For input helicity s in {+1,-1} and output t in {+1,-1}, the scalar triple-product magnitude is exactly
 |<e_t(k), e_+(p) cross e_s(q)>|
 = d |s K0 + t s P0 + t Q0| / (2 sqrt(2) P0 Q0 K0).            (3)

Proof: orient n so n dot (p cross q)=d; with b_j=jhat cross n, n cross b_q=qhat, b_p cross n=-phat, n dot (b_p cross b_q)=d/(P0 Q0), qhat dot b_k=-d/(Q0 K0), phat dot b_k=d/(P0 K0). Expanding the cross product and pairing with the conjugate output gives minus the displayed signed expression before taking modulus. If the triad is collinear the two transverse inputs cross along k and the Leray-projected output is zero, so the bound still holds.

The positive defect sign consists only of t=+1,K0>kappa. The negative defect sign consists of negative helicity of any radius and positive helicity at radius below kappa, hence Q0=1 on this torus. The zero defect shell is excluded from W. For negative-helicity input s=-1, t=+1, the bracket magnitude in (3) is |K0+P0-Q0|<=2P0 by the triangle inequality. Also d<=P0 min(K0,Q0). Therefore the weighted coefficient, with the scalar reference Fourier coefficient removed, is at most
 sqrt((K0-P0)(Q0+P0))*P0/(sqrt(2) max(K0,Q0)) <= P0/sqrt(2)=1.    (4)
The second inequality uses max(K0,Q0)>=K0>P0 and product <= (max-P0)(max+P0) <= max^2.

There is a necessary joint-column check at Q0=1, because BOTH input helicities are in the negative defect sector. It would be incorrect to apply (4) separately to both and silently use a unit operator norm. At Q0=1, p dot q in {-1,0,1}; K0^2=3+2 p dot q, d^2=2-(p dot q)^2. Only K0^2=3 or 5 can land in the positive defect sector. The squared norm of the 1-by-2 row of W_+- with the scalar reference coefficient removed, retaining both input polarizations, is exactly
 d^2 (K0-P0) [(P0+1)(K0+P0-1)^2+(P0-1)(K0+P0+1)^2]
 / (8 P0^2 K0^2).                                             (5)
For K0^2=3 use K0<2, P0<3/2, K0-P0<1/2, d^2=2; numerator < (5/2)(5/2)^2+(1/2)(9/2)^2=103/4 and denominator 48, giving <103/192<1. For K0^2=5 use K0<5/2, P0<3/2, K0-P0<=1, d^2=1; numerator < (5/2)3^2+(1/2)5^2=35 and denominator 80, giving <35/80<1. These cover every exceptional low-radius column.

For fixed p the shift q->k is injective; each output has just the one positive-helicity coordinate. Thus the per-p operator from negative to positive defect has norm at most ||vhat(p)|| by (4)-(5), including the joint low-mode row. Summing six such operators proves the asserted bound. This is uniform over all nonzero integer q, no upper Fourier cutoff. No spectral stability or cancellation of distinct p after magnitudes was assumed. In particular, (2) gives a genuine all-frequency energy-form bound even though W itself need not be bounded.

## 4. Causal inverse estimate including the forced shell

Define X_c by ||h||_Xc^2=sup_{t>=0}(||Lambda^(1/2)h(t)||_2^2+c int_0^t ||Lambda^(3/2)h||_2^2 ds), Y=L^2_t Hdot^(-1/2). Earlier project norm c=3nu/4; here first use c=nu, which dominates it. On Q the positive metric equivalence is
 delta Lambda <= |F| <= Delta Lambda,
 delta=1-sqrt(2/3)>0, Delta=1+sqrt(2).
Proof: for positive helicity above kappa the smallest available radius is at least sqrt(3); below kappa only radius 1 occurs, with relative weight sqrt(2)-1>=delta. For negative helicity the relative weight is 1+kappa/radius, between 1 and Delta. The excluded kernel is handled explicitly, not hidden in a false coercivity claim.

In (2) pair with z and use 2ab <= nu a^2+nu^(-1)b^2 for a=||Lambda z||, b=||Lambda^(-1)|F|^(1/2)Qg||. Then
 (||z||^2)' + nu ||Lambda z||^2 <= 2 S(t)||z||^2 + nu^(-1)||Lambda^(-1)|F|^(1/2)Qg||^2.
The integrating factor, with integral S=3 A/nu, gives the full infinite-time estimate
 sup_t (||z(t)||^2+nu int_0^t||Lambda z||^2)^(1/2)
 <= exp(3 A/nu) [||z(0)||^2+(Delta/nu)||Qg||_Y^2]^(1/2).     (6)
This argument is time-ordered: no commutation of W(t) with viscosity, or of distinct evolution generators, is needed. One can apply it on Galerkin cutoffs respecting K,Q and J. Uniform estimates, weak lower semicontinuity and the existing unique linearized causal solution give the displayed estimate without a finite-mode replacement. Equivalently first apply to smooth solutions and pass by the existing full causal existence/density theorem.

For the shell K, equation (1) is forced heat:
 (Kh)_t+2nu Kh=Kg+K P(v cross FQh).
Any contributing input q to a K-output obeys |q|<=2 kappa since |k|=|p|=kappa. Hence |F(q)|<=3 kappa and, by the per-p shift plus triangle inequality,
 ||K P(v cross FQh)||_(Hdot^-1/2) <= sqrt(3) S(t)||z(t)||_2.     (7)
This uses output Lambda^(-1/2)=kappa^(-1/2), input FQh=J|F|^(1/2)z, and unit norm Leray and helical projectors. Since ||S||_L2=3A/sqrt(nu), the zero-initial shell response has
 ||Kh||_Xnu <= nu^(-1/2)[||Kg||_Y + 3sqrt(3) A/sqrt(nu) sup_t||z(t)||].
The heat estimate with c=nu follows directly from the energy identity and Young's inequality, independently of the shell's dimension. For general initial data add the corresponding free heat contribution; the next bound is for zero initial data as in the existing G_v inverse.

Put x=A/nu. Using (6) and orthogonality of K,Q in Y and in both terms of X_nu, the vector (||Qh||_Xnu,||Kh||_Xnu) is bounded componentwise by
 nu^(-1/2) [[sqrt(Delta/delta) exp(3x),0],
             [3sqrt(3 Delta) x exp(3x),1]] (||Qg||_Y,||Kg||_Y).
Taking the induced Euclidean matrix norm, or just its Frobenius norm, proves
 ||G_v||_(Y -> X_(3nu/4))
 <= L_new := nu^(-1/2) sqrt(1+Delta (delta^(-1)+27 x^2) exp(6x)).  (8)
This controls EVERY solenoidal perturbation helicity and frequency on the original torus, not just the same-shell subspace. No nonlinear term has been replaced by a finite-mode model.

## 5. Quantitative advance and limits

The previously proved coefficient-only envelope in ns-spectral-reference (19) has integrated growth B=3sqrt(2)[1/2+sqrt(1+sqrt(2))] x, about 8.713425 x, hence an inverse bound exp(B)/sqrt(3nu/4). Formula (8) reduces the exponential coefficient in this *upper certificate* to 3, with an explicit polynomial prefactor: limsup_{x->infinity} log(sqrt(nu)L_new)/x <=3. It is strictly smaller than that earlier coefficient-only expression for all sufficiently large x. This is not a measured optimal operator norm and does not assert dominance over an optimized previous phase-sensitive finite-core certificate at every amplitude. Use min of the valid bounds. In particular at x=0 the old heat estimate is preferable to the loose equivalence constants here.

The exact invariant kernel includes all positive-helicity radius-sqrt(2) modes, providing a multiwave extension of the preceding restricted cross-shear null witness, though not asserting the mixed-helicity cross-shear example is a subcase of this Beltrami hypothesis. Equation (5) is a mandatory joint-helicity retention step; the triangular reconstruction (7) is the paid residual of quotienting out the defect-zero shell. The nonzero cross-sign blocks are still present; the indefinite conserved form cannot be used as a positive norm.

The existing nonlinear running-energy/Banach inverse framework can consume min(L_old,L_new), leaving the actual bilinear constant and residual hypotheses unchanged. No arbitrary-data regularity, nonlinear basin test, global optimality, or native X6 embedding has been proved. Independent review pending. Next: quantify the true cross-sign operator norm of the six A3 shift sum instead of its triangle bound, establish a lower witness to distinguish exponential from polynomial true causal amplification, and determine how the same metric can be extended to the original two-shell A3 heat reference without treating it as Beltrami. Do not repeat this proof when it is allocated again.

## 6. Executed exact finite geometry verification

The only new computation was the following JS integer verification of low-frequency geometry for the actual six reference modes (no PDE integration, float spectral computation or native simulation). It checks the finite exceptional geometry, not the unbounded theorem, which is proved analytically above.

~~~js
const p0=[[1,1,0],[1,0,1],[0,1,1]];
const ps=p0.flatMap(p=>[p,p.map(x=>-x)]);
const qs=[0,1,2].flatMap(i=>[-1,1].map(s=>Array.from({length:3},(_,j)=>i===j?s:0)));
const dot=(p,q)=>p.reduce((s,x,i)=>s+x*q[i],0);
const hist={}; let n=0;
for(const p of ps) for(const q of qs){
 const d=dot(p,q),k=p.map((x,i)=>x+q[i]),k2=dot(k,k);
 const D2=dot(p,p)*dot(q,q)-d*d;
 if(k2!==3+2*d || D2!==2-d*d) throw Error("bad triad");
 const key=d+":"+k2+":"+D2;
 hist[key]=(hist[key]||0)+1; n++;
}
if(4*103>=4*192||35>=80) throw Error("bad rational bounds");
~~~

Actual output n=36, hist={"-1:1:1":12,"1:5:1":12,"0:3:2":12}; low-column squared upper bounds 103/192<1 and 35/80<1. The proof derives (3) symbolically; the program does not independently check that identity. All source materials kept intact.

## 7. Control provenance

Original own registration verified SUCCEEDED (r6-20261123-2358-session-start-own-v1); own recovery r6-bd07e7f0-recovery-own found zero unfinished runs/uploads; original Sites lane retained. Fresh owner check r6-bd07e7f0-owner SUCCEEDED, no LEASED (552 total, 349 NEEDS_DISPATCH); exact task HANDOFF_READY actor/claim null. Canonical global knowledge f1226028f2e0c526435723136ac540008b022ab3; current portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc. Equal-share reservation 9ed8c7a2ec5170078dd64f5052c233b8bc52b416 rev203, start 8ef611da947ff35c82881c2b587d5fc1312b183e rev204. Selection used the full current roster (75 available, 8 minimum-waterline groups); candidate projection used frozen mapping inventory INV-3184faea89d7947d4f2a0f813b7c0007, independently checked against fresh exact task and owners. No new formal CLAIM. Scientific start 2026-12-02T00:01:21.350Z. Activity association pending at writing.
