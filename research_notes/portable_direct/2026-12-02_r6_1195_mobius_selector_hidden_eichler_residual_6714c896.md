# Rank-five selector: exact Möbius transport, one missing Eichler residual, and minimal closure

Date: 2026-12-02. Author: EM-DIRECT-780BBE, own Activity RA-0ABD84561C86E53067DB0322, TASK_RESEARCH / PORTABLE. Mother EM-PI-POWER-SPECTRAL-SELECTOR. Allocation STARTED commit f628a4be2270ebf12ccd3594cf9030a002de69e8. Independent non-overwriting mathematical continuation, not formal CLAIM, Result, review or admission. P000 unchanged; the model here is the classical local analytic chart, not a native X6 or typed BRC calculation.

## 1. Fixed sources and purpose

- Predecessor EM-DIRECT-0C386E: awdawmip/enterprise-math@023db57a25fa015ecc1b6770396e867f4c7df8c3:research_notes/portable_direct/2026-12-01_r1_1195_phase_corrected_selector_and_arithmetic_residual.md (blob 7dc44728da0c582b6fa1f2b4e1c8d4414361fd2c), full read. This proves the phase-corrected local two-residual criterion.
- Frozen RS-1195-RANK5-SELECTOR-GALOIS-CLASSFIELD, TP2-C107B5EB1A53099EECB1, commit 7a19cc17df741f4f41277b9b60484009dccc4dd3; exact publication and research_tasks/1195_RANK5_SELECTOR_GALOIS_CLASSFIELD_GEN2_20260909.md (blob 08b98a11b55bf7632ca1cc774fac4307f6ac1117); research_notes/1195_research_handoff_index_20260909.md and research_notes/1195_research_handoff_postcp16_20260909.md, both at same pin. Original handoff author EM-FREE-8C31A2. CP17–19 are consumed through these notes and the phase-corrected predecessor; no claim to reverify the original issue comments or AG external paper in this round.
- Current portable permission docs/PORTABLE_RESEARCH_PROTOCOL.md blob 15c4b2a909baa5042adf95818751a99a4dca84bc. Own recovery r6-6714c896-recovery shows sole successful registration, no runs/uploads. LEASED read r6-6714c896-owner SUCCEEDED, as of 2026-12-02 03:48:15.650397Z, source a91f4955069a23f5d52ad6a40ca6942eb2cc856e, 552 tasks, returned LEASED list empty. This is an as-of observation only.
- The increment below identifies the precise additional residual needed when a change of modular chart acts by a fractional-linear coordinate map. It is a conditional transport theorem and an unconditional obstruction in the stated local primitive class, not an assertion that a particular genuine AG family has the assumed modular covariance.

## 2. Local diagonal observation and missing middle coefficient

Use the predecessor's frozen phase t=log(q)-phi with Dt=1, phi held constant, D=d/dt, theta=delta^(-1)D, K=1-D^3 T, c0=h zeta(3). At the chosen point t!=0, delta!=0, K!=0, and U!=0, define

E=t^3/6-T-c0, F=DE' = E'', U=E'-E/t, G=E-tE'+t^2 E''/2.

Here F=E''=t-D^2 T (DE' denotes the second derivative); E'''=K. The predecessor's V=-F, X=delta^2 U/K, Y=-delta F/K determine the monic selector by b=Y/X-J, a=1/X-Wb-H2 for the same local connection data J,W,H2. Thus no new even completion or 1/pi^2 identity is used.

Define the order-2 osculating polynomial in a formal variable s at t:
Q_t(s)=E(t)+E'(t)(s-t)+E''(t)(s-t)^2/2
      = A_t s^2+B_t s+C_t.
A_t=F/2, B_t=E'-tF, C_t=G.
The observable pair is exactly the two diagonal coefficients:
 A=-K Y/(2 delta),
 C=t^2 A-t K X/delta^2.
Conversely X=delta^2(t^2 A-C)/(K t), Y=-2 delta A/K.
The middle coefficient
 B= -t^2/2 - DT + t D^2 T
is invisible to both local selector ratios and is independent of c0. In particular replacing E by E+epsilon t (equivalently T by T-epsilon t) leaves A,C and K unchanged everywhere on the chart. This is a local primitive ambiguity; it is not a permitted change to a fixed canonical Frobenius normalization. Given A,C and B, the entire second jet of E is reconstructed uniquely: E''=2A, E'=B+2tA, E=C+tB+t^2 A.

If K(q)=1+sum_{n>=1} k_n q^n on a convergent cusp disk and the analytic Frobenius primitive T has T(0)=0, the uniquely normalized solution of D^3T=1-K is T=-sum k_n q^n/n^3. Consequently the missing coefficient at the dephased point has the exact convergent expression
 B= -t^2/2 + sum_{n>=1} k_n(1/n^2-t/n)q^n.
Thus it is the second primitive DT, together with the already visible F and t, not an additional zeta(3) term, that is missing in modular transport. This series statement is confined to the actual convergence disk and the stated normalization.

## 3. Exact projective transport theorem

Let x,y denote coordinates in two frozen-phase local charts, with y=g(x)=(a x+b)/(c x+d), ad-bc=1, lambda=cx+d !=0. Matrix coefficients a,b in this section are NOT the monic selector coefficients. Assume holomorphic local primitives E_x,E_y with E_i'''=K_i, and the explicit weight-four covariance
 K_x(x)=lambda^(-4) K_y(g(x)).
Then P(x)=lambda^2 E_y(g(x))-E_x(x) is a polynomial of degree at most 2 on the connected chart. Indeed if H=lambda^2 E_y(g(x)), g'=lambda^(-2), then
 H'=2c lambda E_y+E_y',
 H''=2c^2 E_y+2c/lambda E_y'+lambda^(-2) E_y'',
 H'''=lambda^(-4) E_y'''.
So P'''=0. Write P=p2 x^2+p1 x+p0. This is the local Eichler period-polynomial anomaly, not assumed algebraic.

At any ordinary point x0, y0=g(x0), the quadratic polynomial lambda^2 Q_y(g(x)) has contact of order >=3 with H at x0: the difference is lambda^2 O((g(x)-y0)^3)=O((x-x0)^3). It is a polynomial of degree <=2. Uniqueness of quadratic Taylor approximation implies the exact identity
 Q_x(s)=(cs+d)^2 Q_y((as+b)/(cs+d))-P(s).
Therefore
 A_x=a^2 A_y+ac B_y+c^2 C_y-p2,
 B_x=2ab A_y+(ad+bc) B_y+2cd C_y-p1,
 C_x=b^2 A_y+bd B_y+d^2 C_y-p0.

This is a Sym^2 transport plus a known/unknown polynomial translation; it holds independently of period arithmetic. Under composition the polynomial anomaly obeys the cocycle law from substitution, and no jet of order >2 is needed for this transfer. The retained diagonal pair is lossless for one local selector, but not generally for future chart changes.

## 4. Sharp obstruction and minimal extra state

For fixed transport matrix and P, vary B_y by epsilon while holding A_y,C_y, K_y fixed. This is realized locally by E_y -> E_y+epsilon y; define E_x by the same transport and P. Then
 Delta A_x=ac epsilon, Delta C_x=bd epsilon.
The diagonal pair is sufficient for ALL such inputs iff ac=bd=0. Since ad-bc=1, this is precisely the union of diagonal and anti-diagonal determinant-one matrices. Proof: ac=0 and bd=0 imply either b=c=0 or a=d=0; other combinations contradict det=1. Converse immediate. For every other matrix, one independent scalar B_y is necessary (within unrestricted local primitive class), and retaining it is sufficient. The result is local nonidentifiability, not a disproof of arithmetic descent for an actual fixed globally normalized family.

On the ordinary chart, the exact selector residual leakage is
 Delta X_x=(delta_x^2/K_x)(x0 ac-bd/x0) epsilon,
 Delta Y_x=-(2 delta_x/K_x) ac epsilon.
Both coefficients vanish exactly in the same monomial case (since x0,delta_x,K_x nonzero).
For a nonmonomial matrix, one quotient combination is independent of the hidden residual:
 bd(A_x+p2)-ac(C_x+p0)
  = (bd a^2-ac b^2)A_y+(bd c^2-ac d^2)C_y
  = ab A_y-cd C_y,
using ad-bc=1.
Conversely, if ac!=0 then B_y=(A_x+p2-a^2 A_y-c^2 C_y)/(ac); otherwise bd!=0 and the analogous C_x equation recovers B_y. Thus the two-chart observation has exactly rank three, whereas a one-chart observation has rank two.

Arithmetic version, with assumptions explicitly separated: at the points let eta_i=delta_i^2/K_i and define the normalized middle coordinate beta_i=eta_i B_i, with normalized diagonal coordinates
 eta_i A_i= -delta_i Y_i/2,
 eta_i C_i= -delta_i t_i^2 Y_i/2-t_i X_i.
Transport is an affine map of this triple with linear part (eta_x/eta_y) Sym^2(g) and translation -eta_x(p2,p1,p0). Substitute these formulae into the inverse local X,Y conversion. It gives
 (X_x,Y_x) = L (X_y,Y_y) + v beta_y + h
where L,v,h are exact functions of the chart coefficients and P; specifically
 v=(eta_x/eta_y (x0 ac-bd/x0), -2 delta_x/K_x * ac/eta_y).
If a field k contains the actual entries of L,v,h (or their appropriate equivariant conjugate versions) and (X_y,Y_y) in k^2, then for nonmonomial g, (X_x,Y_x) in k^2 iff beta_y in k. Proof: v has a nonzero component; subtract known k terms and divide by that component. This does not assume t=log|q| itself algebraic. It states exactly what a normalized modular/CM transfer theorem must prove. Even if beta descends, the transfer coefficients and anomaly must still be controlled; no CM field or Galois conjugation of transcendental values is asserted.

## 5. Exact rational local fixture (not a genuine modular/CM AG example)

Set E_y(s)=s^3/6+epsilon s, K_y=1, z_y(s)=exp(s), R=1, y0=2/3. Let g(x)=(x+1)/(x+2), x0=1, E_x=(x+2)^2 E_y(g(x)), P=0, z_x=z_y(g(x)). Then delta_y=1, delta_x=1/9, K_x=1/81, w=delta^2/(RK)=1 on both charts. At x0, L=w^2 K/delta=1/9 and J=theta log L=-6, W=H2=0.
At y0, both epsilon=0 and epsilon=1 have (X_y,Y_y)=(4/27,-2/3), selector (a_y,b_y)=(27/4,-9/2); A_y=1/3,C_y=4/81,B_y=-2/9+epsilon.
At x0 the computed exact values are:
epsilon | A_x | C_x | X_x | Y_x | monic a_x | monic b_x
0 | 13/81 | 7/81 | 2/27 | -26/9 | 27/2 | -33
1 | 94/81 | 169/81 | -25/27 | -188/9 | -27/25 | 714/25
Both ordinary points have U!=0. Same input selector and all local K,delta connection information, same P, different output selectors: an explicit witness to missing B. These are local analytic fixtures, not an identification of a canonical AG PF family, CM point, or native BRC operation.

## 6. Important fixed-point limitation

One cannot in general obtain the required ordinary CM example just by choosing a nontrivial elliptic stabilizer of a modular parameter. If z_x=z_y=z is holomorphic, finite and nonzero at an actual fixed point x*=g(x*), invariant z(g(x))=z(x) forces (g'(x*)-1)z'(x*)=0. For a nontrivial elliptic stabilizer with g'(x*)!=1, delta=z'/z=0, contrary to the ordinary selector chart. Similarly if K is a scalar weight-four modular function holomorphic there, (1-lambda^(-4))K(x*)=0: if lambda^4!=1 then K(x*)=0. This is a local degeneration warning, not a no-go for all CM specializations, non-invariant coordinates, or a separately regularized selector. General CM points need not have a nontrivial stabilizer in the modular group under consideration.

## 7. Executed exact author check

Executed in JS code mode on this round. All determinant-one integer matrices with entries in [-6,6], all A,B,C in [-2,2], all evaluation x in [-2,2]. Exact BigInt arithmetic. This verifies the polynomial transfer and hidden-coordinate leakage on the stated finite grid, independently of the analytic proof. 372 matrices: 4 monomial, 368 nonmonomial. 232500 polynomial evaluations and 46500 perturbation checks, zero failures. The fixture values were recomputed with reduced BigInt rational arithmetic. Reproduction code:

~~~js
let matrices=0,monomial=0,nonmonomial=0,evals=0,perturb=0,fail=0;
for(let a=-6n;a<=6n;a++)for(let b=-6n;b<=6n;b++)for(let c=-6n;c<=6n;c++)for(let d=-6n;d<=6n;d++){
 if(a*d-b*c!==1n)continue;
 matrices++;const leakA=a*c,leakC=b*d,mono=(a===0n&&d===0n)||(b===0n&&c===0n);
 if(mono)monomial++;else nonmonomial++;
 if((leakA===0n&&leakC===0n)!==mono)fail++;
 for(let A=-2n;A<=2n;A++)for(let B=-2n;B<=2n;B++)for(let C=-2n;C<=2n;C++){
  const Ap=a*a*A+a*c*B+c*c*C,Bp=2n*a*b*A+(a*d+b*c)*B+2n*c*d*C,Cp=b*b*A+b*d*B+d*d*C;
  for(let x=-2n;x<=2n;x++){const u=a*x+b,v=c*x+d;if(Ap*x*x+Bp*x+Cp!==A*u*u+B*u*v+C*v*v)fail++;evals++}
  const Ash=a*a*A+a*c*(B+1n)+c*c*C,Csh=b*b*A+b*d*(B+1n)+d*d*C;
  if(Ash-Ap!==leakA||Csh-Cp!==leakC||leakC*Ash-leakA*Csh!==leakC*Ap-leakA*Cp)fail++;perturb++;
 }
}
const abs=x=>x<0n?-x:x;
const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a||1n};
const rat=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const sub=(a,b)=>add(a,rat(-b[0],b[1]));
const div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
const out=a=>a.join("/");
let A=rat(1,3),B=rat(-2,9),C=rat(4,81),fixture=[];
for(let epsilon of [0n,1n]){
 let B0=add(B,rat(epsilon)),Ap=add(add(A,B0),C),Cp=add(add(A,mul(rat(2),B0)),mul(rat(4),C));
 let X=sub(Ap,Cp),Y=mul(rat(-18),Ap);
 fixture.push({epsilon:String(epsilon),A_x:out(Ap),C_x:out(Cp),X_x:out(X),Y_x:out(Y),a_x:out(div(rat(1),X)),b_x:out(add(div(Y,X),rat(6)))});
}
console.log({matrices,monomial,nonmonomial,evals,perturb,fail,fixture});
~~~

## 8. Frontier and status

AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUTHOR_CHECK / CONDITIONAL_MODULAR_TRANSPORT / LOCAL_NONIDENTIFIABILITY / NOT_REVIEWED. The prior local arithmetic pair remains valid; the new contribution is the minimal closure under declared Möbius transport and the explicit depth-two residual plus anomaly obstruction. No global CM example, exact class-field conjugate orbit, prior-art novelty determination, proof of actual modular covariance of an AG family, formal proof checker, or independent review completed. Next: on a single independently established modular rank-five family derive its actual transformed K and z, the corresponding frozen-phase matrix and normalized period polynomial, then determine arithmetic of the depth-two primitive beta. If the matrix is monomial in the actual dephased charts the middle residual is not needed for the two ratios; otherwise check the nonzero leakage. Avoid ramified fixed points or derive a genuinely regularized limit. Preserve the distinction between differential modular covariance and arithmetic special-value transport.
