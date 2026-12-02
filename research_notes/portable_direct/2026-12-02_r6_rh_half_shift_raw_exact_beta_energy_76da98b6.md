# Composite-road RH: exact raw midpoint energy by a beta integral

Date 2026-12-02. Author EM-DIRECT-780BBE, own Activity RA-0ABD84561C86E53067DB0322. Mother OBJ-RH-COMPOSITE-ROAD-20260905. PORTABLE informed author derivation, not native CLAIM, formal Result, independent review or proof of RH. All-integer road and centering unchanged. Classical analytic number theory on the frozen observer, not a native BRC numerical run.

## Sources and provenance

- Exact original task publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RH-ROAD-AUDIT-20260909/TP2-95E13123DE19F70DA2DB.json and taskbook research_tasks/RH-ROAD-AUDIT-20260909.md (blob 6be2ceb87f82b0abe06936667dbcf81682fa3b6d). No task acquisition.
- Frozen source 9d7c4c6eafc5479a6795a128fc0288fc893bed3c:research_notes/COMPOSITE_ROAD_RH_BOUNDARY_SLOPE_CLOSURE_20260906.md, blob 91c5ece9f101d23d368db5fe8704f925e3508c8b. Preserve raw/completed distinction.
- Immediate same-mother predecessor e04b6ec3f661afee13bd62ba431d28d41d939bb5:research_notes/portable_direct/RH_COMPOSITE_ROAD_HALF_SHIFT_ALL_PASS_TAIL_20261202_ac655333.md, blob 46488119d5c5cd81a02d4eeff21d578d21edceab. Its midpoint result E_a(1)=2 lambda_1 a+O(a^(3/2)) and Mellin identification are reused, not claimed as new. Related cross-mother result on the same road f9565b2befb37faf352387aedf7c95dd013bdc7d:research_notes/portable_direct/2026-12-02_onhour_rh_composite_road_all_subcritical_tilts_a2dc0fc1.md, blob 1d8364684c2d14fd9a34bfd867f0782293863af9; all subcritical tilts already settled conditionally. This unit specifically evaluates the raw midpoint, not the general tilted energy.
- Standard inputs: Euler beta integral, gamma recurrence and duplication, Fourier Plancherel, zeta functional equation (NIST DLMF 25.4 https://dlmf.nist.gov/25.4), classical uniform Stirling on bounded real strips. Related Burnol paper https://arxiv.org/abs/math/0202166 abstract consulted for context only; no novelty/exhaustive prior-art claim.
- Current normative entries verified at GK main 085338a8731351567997c26cc14d36f4395c84de; Source P000 V5, Heartbeat, joint-preservation, residual-fidelity, portable and allocation rules read. No native space interpretation added. Original full road retained; archimedean and centering terms paid exactly rather than dropped.
- Reserve f9565b2befb37faf352387aedf7c95dd013bdc7d and start b57dec24b01b4bc0925194995ddcadf7b25d1c80 full ledger readbacks matched. Own session recovery r6-76da98b6-recovery showed no runs/uploads and only original successful registration. Owner query r6-76da98b6-owner SUCCEEDED, INV-7647134afdc30a3a97f8729307cf6756 as of 14:54:11.965563Z, 552 tasks, empty LEASED filter; read-only pending while starting independent science, no foreign ownership changed.

## 1. Exact result

For 0<a<1, retain R_a(n)=sum_{d|n} mu(d)d^(-a), c=1/zeta(1+a), F_a(x)=sum_{n<=x} R_a(n)-cx-1 for x>=1. Write E_a(1)=integral_1^infinity |F_a(x)|^2 x^(-2+a)dx. Define
K(a)=(2*pi)^(-a) Gamma((1+a)/2)/(sqrt(pi) Gamma(1-a/2)).

**Under RH, for every real 0<a<1,**
E_a(1) = (1+K(a))/(1-a) - 2/[a zeta(1+a)] - 1/[(1+a) zeta(1+a)^2].    (A)

In particular this raw full-road energy is given by a finite scalar expression, without a zero-spacing or simplicity assumption, and without ignoring archimedean or centering residuals. The same expression is the meromorphic-boundary norm under RH; equality to the arithmetic energy depends on analytic continuation of the Mellin transform. It is not an unconditional identity for the arithmetic energy.

Writing gamma for Euler's constant, gamma_1 for the first Stieltjes constant with zeta(1+a)=1/a+gamma-gamma_1 a+O(a^2), and d=gamma+log(4*pi), the exact identity gives
E_a(1) = [2+gamma-log(4*pi)] a
 + [1-d+d^2/2+pi^2/24-2 gamma^2-2 gamma_1] a^2 + O(a^3).    (B)
The coefficients are approximately 0.04619141793224 and 2.612847123067. This improves the preceding O(a^(3/2)) remainder to a second-order expansion (indeed a convergent Taylor series in a neighborhood of 0 under RH). Also
lim_{a->1-} (1-a) E_a(1)=1+1/(2*pi^2).
For every M>=1 the unweighted tail satisfies the exact-prefactor bound
integral_M^infinity |F_a(x)|^2 dx/x^2 <= M^(-a) [(1+K(a))/(1-a)-2c/a-c^2/(1+a)].
The bound is conditional on RH. Its RHS is a fully explicit total energy, not the true tail itself.

## 2. Mellin membership and contour justification

Put sigma=(1-a)/2, s=sigma+it, Z(s)=zeta(s)/zeta(s+a), C(s)=xi(s)/xi(s+a), and
G(s)=(Z(s)-1)/s-c/(s-1).
For Re s>1 this is the Mellin transform of F_a by absolute Dirichlet-series summation. Under RH, C is analytic and bounded by 1 throughout Re s>=sigma, by the paired xi product and the distance inequality |s+a-rho|>=|s-rho|. On the midpoint boundary |C|=1, since xi(s+a)=overline{xi(s)} there by functional equation and real symmetry. The factor H=Z/C is
((s+a)(s+a-1)/(s(s-1))) pi^(-a/2) Gamma((s+a)/2)/Gamma(s/2).
For fixed 0<a<1, in the bounded real strip sigma<=Re s<=2 as |t| grows, H=O_a((1+|t|)^(a/2)) by Stirling, so G=O_a((1+|t|)^(-1+a/2)). The apparent pole at 1 in G is removable because Res Z(1)=c. There are no other poles in that strip under RH. The exponent yields L2 on the left line for all a<1. The predecessor's test-function contour shift applies verbatim: pair with the entire rapidly decreasing transform of a smooth compactly supported test in log x, shift from Re s=2 to sigma, and use Plancherel. Thus E_a(1)=||G||^2, where ||f||^2=integral |f(sigma+it)|^2 dt/(2*pi). This does not assume weighted membership to prove it.

## 3. Exact raw cross terms by residues

Set A(s)=Z(s)/s, U(s)=1/s, V(s)=c/(s-1), so G=A-U-V. Use inner product integral f conjugate(g) dt/(2*pi). On the line, conjugate(s)=2sigma-s=1-a-s. Hence conjugate U=1/(2sigma-s), conjugate V=c/(2sigma-s-1). Integrate the corresponding meromorphic functions up the line, closing clockwise in Re s>sigma, so the integral is minus the sum of residues. Arcs vanish: for Re s between sigma and 2 the preceding Stirling bound gives O_a(R^(-2+a/2)) on the large semicircle; for Re s>=2 absolute Dirichlet convergence bounds Z uniformly (1/zeta likewise by its absolutely convergent reciprocal series). No nontrivial denominator zero is to the right under RH. Both U and V individually have square-integrable boundary values. Their poles lie on opposite sides and <U,V>=0 since the two poles of 1/[s(2sigma-s-1)] are left of the line.

The integral <A,U> has potential poles at s=2sigma=1-a and 1. At 1-a the zero Z(1-a)=0 (zeta(s+a) has its pole there; numerator finite) makes the first removable. At 1 the residue of Z(s)/[s(2sigma-s)] is -c/a, so <A,U>=c/a.
The integral <A,V> has only the pole at 1 on the right; the other potential pole 2sigma-1=-a is left. The residue of c Z(s)/[s(2sigma-s-1)] at 1 is -c^2/(1+a), so <A,V>=c^2/(1+a).
Also ||U||^2=1/(2sigma)=1/(1-a), ||V||^2=c^2/[2(1-sigma)]=c^2/(1+a), by the elementary Cauchy integral. Both cross terms are real. Expanding the squared norm gives
E_a(1)=||A||^2+1/(1-a)-2c/a-c^2/(1+a).    (C)
The two subtractions in (C) are essential; one cannot just replace Z by C or discard the centering pole.

## 4. Exact beta evaluation of ||A||^2

On the midpoint, s+a=1-conjugate(s), so the rational prefactor in H has modulus 1. Since |C|=1,
||A||^2=(pi^(-a)/(2*pi)) integral_R |Gamma((s+a)/2)/Gamma(s/2)|^2 / |s|^2 dt.
By s Gamma(s/2)=2 Gamma(1+s/2), set alpha=(1+a)/4, beta=1-a/2, v=t/2; obtain
||A||^2=pi^(-a)/2 * integral_R |Gamma(alpha+iv)/Gamma(alpha+beta+iv)|^2 dv/(2*pi).
Euler's beta integral with x=e^(-u) gives the quotient as the Fourier transform of
f(u)=Gamma(beta)^(-1) e^(-alpha u)(1-e^(-u))^(beta-1) 1_{u>0}.
This is in L1 and L2 because alpha>0 and beta>1/2. Plancherel and substitution back to x give
||A||^2=pi^(-a) B(2alpha,2beta-1)/(2 Gamma(beta)^2)
=pi^(-a) Gamma((1+a)/2) Gamma(1-a)/(2 Gamma(1-a/2)^2 Gamma((3-a)/2)).
Duplication Gamma(1-a)=2^(-a) Gamma((1-a)/2) Gamma(1-a/2)/sqrt(pi), and recurrence for Gamma((3-a)/2), reduce this to K(a)/(1-a). Substitution in (C) proves (A). Neither zero ordinates nor their multiplicities enter the scalar evaluation. The boundary modulus itself is unconditional wherever Z is defined (on the boundary reflected zero factors have matching orders); RH is used for the interior contour and Mellin membership. This is an explicit example of why a boundary modulus alone does not preserve the interior pole obstruction.

## 5. Expansion, converse, and endpoint

log K(a)=-a log(2*pi)+log Gamma((1+a)/2)-log Gamma(1-a/2)-log sqrt(pi).
The derivatives at 0 are -d and pi^2/12, from psi(1)=-gamma, psi(1/2)=-gamma-2log2, psi_1(1)=pi^2/6 and psi_1(1/2)=pi^2/2. Hence K=1-da+(d^2/2+pi^2/24)a^2+O(a^3).
c/a=1-gamma a+(gamma^2+gamma_1)a^2+O(a^3). Inserting these in (A) proves (B), with analytic extension near a=0 because a zeta(1+a) has a nonzero analytic extension there. K(1)=1/(2*pi^2), and c remains bounded near 1, proving the endpoint limit. The tail bound follows by x^(-a)<=M^(-a).

Conversely, if (A) holds along any sequence a->0+, its finite RHS gives E_a(1)<infinity. As in the predecessor, Cauchy-Schwarz then gives analytic Mellin transform for Re s>sigma. If RH fails, choose a zero rho with real part >1/2; for all sufficiently small a>0 isolation ensures zeta(rho-a) nonzero and the denominator zero gives a genuine pole at rho-a in that half-plane. Contradiction. Thus exact formula along such a sequence is another equivalent RH criterion, not an unconditional verification of it. No simplicity assumption and no new RH proof.

## 6. Author numerical diagnostic (not proof)

The following V8 code was actually run. It compares (A) with the finite partial full-road integral through x=50000. Uses double arithmetic, Lanczos log-gamma, Euler-Maclaurin for zeta, sieve of all integers and four-node Gauss-Legendre quadrature per unit interval. It is not a rigorous lower/upper interval certificate, a BRC benchmark, or evidence that RH holds. All five partial estimates below the conditional total; provides a check against misplaced factors or signs.

```js
const p=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];function lg(z){z--;let x=.99999999999980993;for(let i=0;i<p.length;i++)x+=p[i]/(z+i+1);let t=z+7.5;return .5*Math.log(2*Math.PI)+(z+.5)*Math.log(t)-t+Math.log(x)}
function zeta(s){const N=50000;let sum=0;for(let n=1;n<N;n++)sum+=n**(-s);return sum+N**(1-s)/(s-1)+.5*N**(-s)+s/12*N**(-s-1)-s*(s+1)*(s+2)/720*N**(-s-3)}
const N=50000,qs=[-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526],ws=[.34785484513745385,.6521451548625461,.6521451548625461,.34785484513745385];let result=[];for(const a of [.05,.1,.25,.5,.75]){let c=1/zeta(1+a),R=new Float64Array(N+1).fill(1),composite=new Uint8Array(N+1);for(let p=2;p<=N;p++)if(!composite[p]){let w=1-p**(-a);for(let n=p;n<=N;n+=p){R[n]*=w;if(n>p)composite[n]=1}}let S=0,E=0;for(let n=1;n<N;n++){S+=R[n];for(let j=0;j<4;j++){let x=n+.5+.5*qs[j];E+=.5*ws[j]*(S-c*x-1)**2*x**(-2+a)}}let I=Math.exp(-a*Math.log(2*Math.PI)+lg((1+a)/2)-.5*Math.log(Math.PI)-lg(1-a/2))/(1-a),total=I+1/(1-a)-2*c/a-c*c/(1+a);result.push({a,c,partial:E,total,ratio:E/total})}return result;
```

a | c | partial | total (conditional)
---|---|---|---
.05 | .048588871541145585 | .00732706932349943 | .008829590465432162
.10 | .09447823411029717 | .028770126382715897 | .030747272825380652
.25 | .2176225602119191 | .17836703310313726 | .17997932529200605
.50 | .3827933839994271 | .8161200269958875 | .821297438858356
.75 | .5096008547635087 | 2.714300847314104 | 2.9246167575786037

## 7. Continuation

AUTHOR_ANALYTIC_PROOF_CONDITIONAL_ON_RH / FLOATING_AUTHOR_DIAGNOSTIC / NOT_REVIEWED. This is a complete analytic unit for the midpoint total, leaving the mother open. Do not redo predecessor tilt/weak-limit or this beta integral. The precise next target is an unconditional bound for the cumulative finite-road energy by the explicit RHS of (A) at a sequence tending to zero (monotone convergence would then force RH), or a direct quantitative estimate of the residual due to off-line poles in the Mellin continuation. The unconditional boundary modulus does not pay such poles; a finite check cannot establish the infinite claim. For 1<theta<2 the prior multiplicity-sensitive result remains; no general exact gamma scalar evaluation has been proved. Preserve zero cluster and signed phase information for other observers. Independent review and classical prior-art classification are outstanding.
