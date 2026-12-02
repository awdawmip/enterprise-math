# A3 Beltrami reference: sharp single-shift helicity bound and exact shell reconstruction cost

Date: 2026-12-02.
Mother: EM-NS-BRC-JITTER-REGULARITY-PROGRAM-20260917.
Author: ChatGPT independent informed TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4; native RA unconfirmed.
Status: AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_GEOMETRY_CHECK / PARTIAL / NOT_REVIEWED.
Platform run c75de63b-e078-8321-9412-7d6aa19f92d2. PORTABLE independent analysis; no formal Task, CLAIM, Result, review, or changes to other authors' work.

## 1. Fixed input and previous frontier

Exact prior note b30a708c934dc82391cab1ddbe87f3083b431fad:research_notes/portable_direct/2026-12-02_r6_ns_a3_helicity_defect_causal_inverse_bd07e7f0.md, by EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322. Consume its (1)-(8) at their stated scope. Original task RS-NS-BRC-CAUSAL-SYMMETRIC-FEEDBACK-20260917, TP2-8C2E04B5D6F90123BC45, fixed source 4f5fd023a67bf7ac0ce6c7472d6574a05b717e64, taskbook research_tasks/NS_BRC_CAUSAL_SYMMETRIC_FEEDBACK_20260917.md blob 64f23d53294d05090e04a39e3e2ca6db32357fbb. Also read research_notes/ns-spectral-reference-20260909.md at this same pin, especially (6)-(11),(18)-(22). Do not rebase the scientific input.

Classical normalized three-torus; mean-zero real solenoidal fields, viscosity nu>0, P=sqrt(2). Reference v=A exp(-2 nu t) a, A>=0, with six unit-magnitude positive-helicity Fourier coefficients at p=+/- (1,1,0), (1,0,1), (0,1,1), conjugate negative frequencies. curl v=P v. Lambda=sqrt(-Delta), F=curl-P I, K the orthogonal projection onto the entire zero-defect shell, Q=I-K. On Q, z=|F|^(1/2)Qh, J=sign F and W=|F|^(1/2) Q Leray(v cross .) Q |F|^(1/2). Prior identity z_t+nu Lambda^2 z=WJz+|F|^(1/2)Qg; Hermitian part has only cross-sign blocks, norm ||W_+-||. We retain signed/helical relations and the forced shell; we do not run a native Heartbeat/BRC simulation, and make no claim about native residual attribution. This is the classical problem explicitly specified in the fixed task. P000 and ACTIVE worldview unchanged. No historical priority claim.

## 2. Sharp uniform bound for one reference shift

THEOREM. For each reference frequency p of length P, normalized to a unit reference coefficient, the operator from the negative-defect space to the positive-defect space for that shift has norm exactly c*=3 sqrt(3)/8. This is a sharp single-shift constant, not a claim of equality for the six-shift sum. In particular ||W_+-(t)|| <= c* S(t), S=6 A exp(-2 nu t), replacing the previous coefficient 1 by c*.

Proof. Use the prior exact helical triple-product (3), with input q, output k=p+q, Q0=|q|, K0=|k|, d=|p cross q|; input helicity s, output helicity t. Positive-defect output necessarily t=+1, K0>P. For negative helicity s=-1 the coefficient after weighting is
 a(p,q)^2 = d^2 (K0+P-Q0)^2 (K0-P)(Q0+P)/(8 P^2 Q0^2 K0^2).
Zero or collinear excluded modes give zero. Set x=Q0/P, y=K0/P, b=y-x, u=y+x. Triangle inequality gives -1<=b<=1, u>=1; y>1. Heron's identity, from d^2=P^2 Q0^2-(p.q)^2, gives d^2=P^4 (u^2-1)(1-b^2)/4. Substitution using P^2=2 yields exactly
 a(p,q)^2 = [(1-b^2)(1+b)^2/4] *
 [(u^2-1)(u^2-(b-2)^2)/(u^2-b^2)^2].
Here u^2-(b-2)^2=4(y-1)(x+1)>0 and both numerator factors of the second ratio are <=u^2-b^2, because b^2<=1 and (b-2)^2>=b^2. The ratio lies in [0,1]. The scalar polynomial (1-b)(1+b)^3/4 has maximum 27/64 on [-1,1], at b=1/2 (differentiate or factor). Hence a<=c*.

The one exceptional joint-column case is Q0=1: positive helicity is also negative defect and cannot be discarded or bounded as if the two helicities were independent output rows. Write K0^2=j. As in the prior note, j=3 or 5, d^2=2 or 1 respectively. The squared full row norm, from its (5), is
 d^2 (K0-P)[(P+1)(K0+P-1)^2+(P-1)(K0+P+1)^2]/(16 K0^2).
The numerator inside the factor d^2 simplifies exactly to 2 P K0(K0^2-1)-4, since P^2=2. The two values are P/(2 sqrt(3))-1/6 and P/(2 sqrt(5))-1/20. Both <27/64, already from P/(2 sqrt(3))=1/sqrt(6)<27/64 (4096<4374). Thus the bound holds for the joint input space. Fixed p shifts q injectively into k, so the norm is the supremum of these row norms, not the sum over q.

Sharpness: for p=(1,1,0) choose q_n=n(1,0,1); the angle cosine p.q_n/(P|q_n|)=1/2. All other p are related by signed coordinate permutations, giving identical witnesses. Then Q0 tends to infinity, b=(|q_n+p|-|q_n|)/P tends to 1/2, u tends to infinity, and the exact ratio tends to 1. Negative helicity input, positive output gives norm approaching c*. This is a lattice sequence on the original torus. No finite-frequency extrapolation.

For the six-shift norm, triangle inequality after the exact signed Hermitian reduction gives the claimed upper bound. It does not discard an interference term before the Hermitian reduction; further cancellations among the six shifts may improve the bound.

## 3. A nonzero all-frequency lower witness for the combined operator

At any time with A>0, normalize by A exp(-2 nu t). For q_n=n(1,-1,0) and a unit negative-helicity input, all six outputs k=q_n+p are distinct. Their squared coefficients sum exactly (no same-output cross terms). For a unit limiting direction omega, cosines C_p=omega.p/P, the single-shift squared limit from section 2 is (1-C_p^2)(1+C_p)^2/4. Each opposite pair contributes (1-C_p^4)/2. For the three positive reference directions the cosines are (0,1/2,-1/2). Thus
 lim ||W_+- z_n||^2/[A exp(-2nu t)]^2 = 1/2+15/32+15/32 = 23/16.
The same bound holds on real fields: take conjugate negative-frequency input at -q_n, and normalize both; the output sets are disjoint for large n. Therefore
 sqrt(23)/4 <= ||W_+-(t)||/[A exp(-2nu t)] <= 9 sqrt(3)/4.
The lower bound is phase-independent under the frozen unit coefficient hypothesis. It proves the cross-sign Hermitian block cannot vanish or have an amplitude-independent instantaneous norm in this metric. It does NOT prove exponential causal amplification: the witness frequencies also have growing viscous loss, and time propagation is not determined by a numerical abscissa alone.

## 4. Sharp single-shift forced-shell reconstruction bound

THEOREM. In the same fixed model, for the forcing from Q to K,
 ||K Leray(v cross FQh)||_(Hdot^-1/2) <= c_K S(t)||z||_2,
 c_K=2^(1/4)/2.
The coefficient c_K is sharp for a single p normalized to unit amplitude. Previously used c_K=sqrt(3).

Proof. Now output k has |k|=P and positive helicity. Let q=k-p, Q0=|q|. The K-output shell contains every radius-P positive-helicity mode, not just the reference six. Since k,p integer and both length P, Q0^2=4-2 k.p lies in {0,2,4,6,8}. q=0 is absent, q^2=8 is collinear. The input has Q0>=P, with both helical signs except the zero-defect positive sign at Q0=P. Pairing (3) with Hdot^-1/2 output weight P^-1/2 and input FQh=J |F|^(1/2) z, the squared complete row norm is
 d^2[(Q0-P)(2P+Q0)^2+(Q0+P)(Q0-2P)^2]/(8 P^5 Q0^2)
 = d^2 Q0/(4 P^5).
The positive-helicity term automatically vanishes at Q0=P. This equality follows by expanding the bracket to 2 Q0^3. Because p.q=-Q0^2/2, d^2=Q0^2(P^2-Q0^2/4). With r=Q0/P the squared row norm is r^3(1-r^2/4)/4. For Q0^2=2,4,6,8 respectively its exact values are
 3/16, sqrt(2)/4, 3 sqrt(3)/16, 0.
The maximum is sqrt(2)/4, as can be checked by squaring the positive comparisons. It is attained for q^2=4: e.g. p=(1,1,0), k=(1,-1,0), q=(0,-2,0), and the normalized joint-helicity input aligned with the conjugate row. Fixed-p output shifts are injective, so the sharp single-shift norm is c_K. Summing p gives the theorem. The prior kernel-to-Q zero coupling is unchanged; this estimate pays the remaining Q-to-K residual.

## 5. Improved all-time causal inverse, retaining viscous gap

Use the prior spaces Y=L^2_t Hdot^-1/2 and X_c norm squared sup_t(||Lambda^(1/2)h(t)||^2+c int_0^t ||Lambda^(3/2)h||^2). Let delta=1-sqrt(2/3), Delta=1+sqrt(2), so on Q delta Lambda<=|F|<=Delta Lambda. For zero initial data, write x=A/nu and B(t)=c*S(t). With f=|F|^(1/2)Qg the quotient equation yields
 (||z||^2)' + nu ||Lambda z||^2 <= 2 Re<z,WJz> + nu^-1 ||Lambda^-1 f||^2.
This is exactly the prior Young estimate, not a changed forcing norm. Set r_+=||z_+||, r_-=||z_-||. The retained cross-block bounds 2 Re<z,WJz> <=4 B r_+ r_-. The positive-defect sector has |k|^2>=3 and negative-defect sector has |q|^2>=1. Spend only nu/4 of the remaining viscosity on a two-sector upper form, preserving 3nu/4 for the declared X_c norm. Thus
 (||z||^2)' +(3nu/4)||Lambda z||^2
 <= b(t)||z||^2 + (Delta/nu)||Qg(t)||_(Hdot^-1/2)^2,
 b(t)=[sqrt(nu^2/16+4 B(t)^2)-nu/2]_+.
Indeed the top eigenvalue of the real comparison matrix [[-3nu/4,2B],[2B,-nu/4]] equals the expression inside positive part. Its threshold is B<=sqrt(3)nu/8. This is a quadratic-form estimate, not a spectral-stability assumption.

Define u0=6 c* x, and
 Gamma(x)=(1/4) int_0^u0 [sqrt(1/16+4u^2)-1/2]_+ du/u.
It equals (1/2) int_0^infty b(t) dt by u=B(t)/nu. The integrand vanishes near zero. Hence
 Gamma(x)=0 for x<=1/18,
 0<=Gamma(x)<=3c* x=(9 sqrt(3)/8)x,
 Gamma(x)=3c* x-(1/8)log x+O(1) as x tends to infinity.
For the last identity expand sqrt(1/16+4u^2)=2u+O(1/u), integrate from the positive threshold. No commutation between time generators is used.

Integrating the inequality with the nonnegative integrating factor, and taking a supremum of the energy plus accumulated dissipation, gives
 Z:=sup_t (||z(t)||^2+(3nu/4) int_0^t ||Lambda z||^2)^(1/2)
 <= exp(Gamma(x)) sqrt(Delta/nu) ||Qg||_Y.
As before apply on symmetric Fourier Galerkin spaces and pass via the existing all-mode linearized existence/density result; all bounds are cutoff independent. The shell heat equation has zero initial data and forcing Kg plus the retained section 4 residual. Its standard X_nu heat estimate also bounds X_(3nu/4); since ||S||_(L2_t)=3 A/sqrt(nu),
 ||Kh||_X <= nu^-1/2 (||Kg||_Y+3 c_K A/sqrt(nu) Z).
On Q the metric equivalence gives ||Qh||_X<=delta^-1/2 Z. Orthogonality in both energy terms and Y therefore bounds ||G_v|| by nu^-1/2 times the Euclidean operator norm of
 [[sqrt(Delta/delta) exp(Gamma),0],
  [3 c_K sqrt(Delta) x exp(Gamma),1]].
In particular Frobenius norm gives the simple explicit certificate
 L_sharp = nu^-1/2 sqrt(1+Delta[delta^-1+(9 sqrt(2)/4)x^2] exp(2 Gamma(x))).
Even omitting the viscous improvement and taking Gamma=3 c* x gives a strictly smaller positive-amplitude bound than the preceding exp(3x) and 27x^2 certificate for x>0. As x->infinity,
 limsup log(sqrt(nu) L_sharp)/x <= 9 sqrt(3)/8
 versus 3 in the previous note and about 8.713425 for the original coefficient-only norm bound. The exponent constant decreases by 1-3sqrt(3)/8 (~35%). Shell prefactor coefficient 27 -> 9sqrt(2)/4 (~3.182). At small amplitude take the minimum with established heat/other bounds; no claim of optimal full causal norm. For the previously established nonlinear inverse criterion, substitute the smaller certified L with the same original bilinear constant and residual/initial hypotheses. The actual nonlinear feedback constant and arbitrary-data regularity remain open.

## 6. Actual exact finite geometry validation

The following JS checks only the lattice geometry and rational radical comparisons used in section 4 and the lower witness; the analytic derivations prove the unbounded statements. No numerical PDE integration or native BRC run was performed.

~~~js
const p0=[[1,1,0],[1,0,1],[0,1,1]],ps=p0.flatMap(p=>[p,p.map(x=>-x)]);
const shell=[];for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++)if(i*i+j*j+k*k===2)shell.push([i,j,k]);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),hist={};let n=0;
for(const p of ps)for(const k of shell){
 const q=k.map((x,i)=>x-p[i]),Q2=dot(q,q),D2=2*Q2-dot(p,q)**2;
 if(2*dot(p,q)!==-Q2||Q2!==4-2*dot(p,k)||4*D2!==Q2*(8-Q2))throw Error("geometry");
 hist[Q2]=(hist[Q2]||0)+1;n++;
}
const checks=[4096n<4374n,9n<32n,27n<32n];
if(checks.some(x=>!x))throw Error("radical comparison");
const v=[1,-1,0],cnum=p0.map(p=>dot(p,v));
if(dot(v,v)!==2||cnum.map(x=>x**4).reduce((a,b)=>a+b,0)!==2)throw Error("column lower");
return {shellPairs:n,hist,geometryChecks:3*n,radicalComparisons:checks.length,columnNumerators:cnum,lowerNormSquared:"23/16"};
~~~

Observed: 72 shell pairs, histogram {0:6,2:24,4:12,6:24,8:6}, 216 geometry checks, three exact comparisons, column numerators [0,1,-1]. No failures. The proof of the helical coefficient is inherited from the previous note, not newly independently reviewed.

## 7. Remaining scientific question and provenance

The actual six-shift norm is still bounded by a triangle sum. Next derive phase-resolved core/analytic tail or a Fourier-symbol bound for the six-shift sum, retaining the shared-output structure, and determine whether the viscously weighted propagator can avoid exponential large-amplitude loss. The lower witness above alone cannot decide that. Extension to non-Beltrami two-shell reference is also still open. No new Task or review has been created, and independent review and Activity association are pending.

Control: current portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc. Prior own slot ac655333-9cb8-832a-9850-f2a28c0cdbf5 was YIELDED with durable frontier; prior owner request ac655333-owner-inventory SUCCEEDED. Fresh c75de63b-owner-inventory SUCCEEDED, as-of 2026-12-02T06:26:42.827840Z, 552 tasks, no RUNNING returned. Reserve verified 99c8c7d3567a8dd07507475e696a663fd5eada55 revision 322, Start verified 433f358618996bf38848d7046175126753eb9762. Roster 75 available, 74 portable candidates from durable prior slots, deferred zero-waterline X6 historical protected line kept intact. Start 2026-12-02T06:26:50.724Z. Global P000 canonical blob matches projection 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. No protected native mutation; no formal attribution of this independent analysis to the previous author.
