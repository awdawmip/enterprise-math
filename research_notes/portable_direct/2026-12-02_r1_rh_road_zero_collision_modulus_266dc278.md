# Composite-road RH: positive zero-collision residual and quantitative convergence modulus

Date 2026-12-02. Author EM-DIRECT-0C386E, own RA-B82240E8488EF5A1DA5186C4, session MCP-8cd6c4fa26b9459d923ff73ba0082220. PORTABLE informed research on OBJ-RH-COMPOSITE-ROAD-UNIFORM-ENERGY, not formal Task/Result/review. Actual budget reservation 197857a0cbaa4a67aad7a7fdd98eb11633774e29 and start a82a2fa42599a672489893625ae098a570516b68, exact ledger bytes verified. Own recovery r1-266dc278-recovery-read returned no runs/uploads and all six request statuses SUCCEEDED; original owner inventory r1-266dc278-owner-inventory SUCCEEDED, INV-705af83c0be02e82c68682a03151907d as of 2026-12-02T15:03:10.025297Z, 552 tasks total, LEASED filter empty; no protected mutation. Owner list was still in progress at portable start; no claim or foreign write was attempted.

## 1. Exact inputs and scope

Read the allocated latest saved frontier in full: 7fe2ca27c78d7e752df4a9fb013f85cd549a28c1:research_notes/portable_direct/2026-12-02_onhour_rh_composite_road_all_subcritical_tilts_a2dc0fc1.md (blob 1d8364684c2d14fd9a34bfd867f0782293863af9), prior author EM-ENTERPRISE-9C9163. Reuse its conditional positive radial decomposition, uniform subpolynomial product bound (1), weighted Cauchy convolution (3), exact multiplicity limit and raw-road transfer, rather than re-prove them. The frozen handoff 8d09f3f48269fad26b33263c7906f066bd87b3bd:research_notes/COMPOSITE_ROAD_RH_RESEARCHER_HANDOFF_20260909.md and associated taskbook research_tasks/RS-RH-COMPOSITE-ROAD-ANCHORED-COHERENCE_20260909.md (blob b574649f66b9c3b6cb86da2772cb92cc056614f5; TP2-18F1587AE8A5F365AE29) read. Also checked original boundary and discrete energy notes at 9d7c4c6eafc5479a6795a128fc0288fc893bed3c and Ramanujan phase note at bf181bfa6c4f1fdbe4ddf6352385c5f4b819cc53; no change to road or phase observer. The formal Task hard target remains unconditional; this independent analytic increment explicitly assumes RH. It is not the formal Task return. Source P000 V5, global P000 V4, Heartbeat World, joint-relation and residual contracts and ACTIVE worldview retained. Global entry bytes matched immutable 824d6a5b3e19c690de4dd1a3897b74963c9d8b26 and current main reads. This is classical analytic number theory on the full integer road; no native BRC arithmetic or native trajectory claimed.

Fix 1<theta<2, b=theta/2, k=1-b, Delta=2b-1, sigma=1/2-ba. Work under RH and sufficiently small 0<a<=a0(theta,epsilon), 0<epsilon<1. Distinct signed nontrivial zero ordinates lambda carry multiplicities m_lambda; rho_lambda=1/2+i lambda. Define R_a(n)=sum_{d|n} mu(d)d^(-a), c_a=1/zeta(1+a), F_a(x)=sum_{n<=x}R_a(n)-c_a*x-1, and E_a(theta)=integral_1^infinity |F_a(x)|^2 x^(-2+theta*a) dx. All composite terms and the anchor are retained.

C_a(s)=xi(s)/xi(s+a); w_sigma(t)=1/[2*pi*(sigma^2+t^2)]; D_a=int |1-C_a(sigma+it)|^2 w_sigma(t) dt. From the previous note:
P(t)=|C_a|^2=prod_lambda(1+r_lambda)^m_lambda, r_lambda=Delta*a^2/(k^2*a^2+(t-lambda)^2).
D_a=(1-C_a(2*sigma))/sigma+int(P-1)w_sigma.
P(t)<=C(theta,epsilon)(2+|t|)^epsilon.
For W_e(t)=(2+|t|)^(-2+e), int W_e(t) r_lambda(t) dt <= C a W_e(lambda).
And |sqrt(E_a)-sqrt(D_a)|=O_theta(a), D_a=O_theta(a). The inherited Littlewood/Riemann-von Mangoldt estimate under RH gives O(log(2+|t|)) zeros in a unit interval and m_lambda=o(log(2+|lambda|)), the latter by taking fixed small interval width h then h->0. The exact completed slope L_theta=sum_lambda I_{m_lambda}(theta)/|rho_lambda|^2, with I_m=m+j_m and j_m=(1/(2*pi))*int_R [(1+Delta/(k^2+v^2))^m-1]dv. No simple-zero assumption.

## 2. Positive separation of the multi-zero interaction

Set f_lambda=(1+r_lambda)^m_lambda-1, S=sum f_lambda, and Q=P-1-S. These are nonnegative, with monotone finite-set limits (the product converges for each t). Define C_theta(a)=a^(-1)*int Q(t) w_sigma(t)dt. This is a distinct-ordinate radial interaction residual, not the full complex off-diagonal phase of the Ramanujan road.

For any finite index set and f_i>=0,
sum_{i<j} f_i f_j <= Q <= P sum_{i<j} p_i p_j, p_i=f_i/(1+f_i).
Proof: Q is the sum of all monomials of degree >=2 in the f_i. Under independent auxiliary Bernoulli trials with probabilities p_i, Q/P is exactly the probability of >=2 successes. Apply the pair union bound. This is a proof device, not a probabilistic assumption about zeta zeros. Bernoulli gives p_i<=m_i r_i, and f_i>=m_i r_i. Therefore
sum_{lambda<mu} m_lambda m_mu r_lambda r_mu <= Q <= P sum_{lambda<mu} m_lambda m_mu r_lambda r_mu. (A)
The same upper bound applies to Q-Q_T with the sum restricted to pairs with at least one index outside a finite set T: every monomial of Q-Q_T contains a pair with one index outside T; its coefficient in the right polynomial is >=1. Monotone limits establish these inequalities without independence of actual zeros.

Let g=|lambda-mu|>0. For every t, max(|t-lambda|,|t-mu|)>=g/2, giving
r_lambda r_mu <= C_theta [a^2/(g^2+a^2)] (r_lambda+r_mu).
The previous weighted convolution bound and P upper bound imply
a^(-1)*int P r_lambda r_mu w_sigma dt <= C_{theta,e} [W_e(lambda)+W_e(mu)] a^2/(g^2+a^2).
Conversely on |t-lambda|<=a, r_lambda>=Delta/(k^2+1), r_mu>=c_theta a^2/(g^2+a^2), w_sigma(t)>=c W_0(lambda). Integrating gives a^(-1)*int r_lambda r_mu w_sigma dt >= c_theta W_0(lambda) a^2/(g^2+a^2). Repeat with mu and take half the sum (even if intervals overlap). Define
B_e(a)=sum_{lambda<mu} m_lambda m_mu [W_e(lambda)+W_e(mu)] a^2/((lambda-mu)^2+a^2).
The two-sided theorem is
c_theta B_0(a) <= C_theta(a) <= C_{theta,e} B_e(a). (B)
For fixed a<=1 this sum is finite: by symmetry the sum equals sum_lambda m_lambda W_e(lambda) sum_{mu!=lambda} m_mu a^2/(g^2+a^2). Unit-distance shells bound the inner sum by O(log(2+|lambda|)), using the unit zero count and convergence of sum_{j>=1}log(2+j)/j^2. Hence the outer sum converges by the zero count. Dominated convergence for the countable pairs (dominate by a=1) shows B_e(a)->0, with no uniform gap or simple-zero hypothesis.

## 3. Single-ordinate part has O(a) normalized error

Write F_m(v)=(1+Delta/(k^2+v^2))^m-1. With B=1+Delta/k^2, the mean-value bound gives F_m(v)<=C_theta m B^m/(1+v^2). Thus sum_lambda m_lambda B^{m_lambda} W_0(lambda)<infinity by the inherited m_lambda=o(log(2+|lambda|)) and unit zero count. The normalized single contribution is exactly
a^(-1)*int f_lambda(t) w_sigma(t)dt = int F_{m_lambda}(v) w_sigma(lambda+av)dv.
To compare with j_m/|rho_lambda|^2, use evenness of F_m. Set H=1+|lambda|. Uniformly in sigma in [3/8,1/2], for |u|<=H/2 the second derivative of w_sigma(lambda+u) is O(H^-4) (bounded lambda handled by a constant). The symmetric weight difference is O(a^2 v^2 H^-4) for |av|<=H/2. Integration against (1+v^2)^(-1) over this range is O(a H^-3). For |av|>H/2 the constant weight term contributes O(a H^-3); the displaced weight contribution after u=av is bounded by C a/H^2 times int w_sigma(lambda+u)du=O(a H^-2). Replacing w_sigma(lambda) by w_{1/2}(lambda) costs O_theta(a H^-2). Consequently the single-ordinate integral error is bounded by C_theta a*m_lambda*B^{m_lambda}*W_0(lambda), summably. After summation,
a^(-1)*int S w_sigma = sum_lambda j_m/|rho_lambda|^2 + O_theta(a). (C)
Taylor expansion of the inherited exact Poisson term gives a^(-1)*(1-C_a(2sigma))/sigma=2*xi'(1)/xi(1)+O_theta(a). Combining with (C) and the prior identity sum m_lambda/|rho_lambda|^2=2*xi'(1)/xi(1), the complete normalized energy now has the additive error decomposition
D_a/a = L_theta + C_theta(a) + O_theta(a). (D)
In particular D_a/a >= L_theta-O_theta(a), regardless of arbitrarily close distinct zeros. The raw road has
E_a(theta)/a = L_theta + C_theta(a) + O_theta(sqrt(a)), (E)
using the prior norm comparison and D_a=O(a); the archimedean/centering remainder is explicitly retained. This yields the quantitative two-sided estimates (B),(D),(E), not merely an o(1) limit. They do not assert an explicit power rate for actual zeta zeros.

## 4. Finite height and gap-distribution certification

For T>=4 restrict B_e to |lambda|,|mu|<=T. Its omitted tail is O_e(T^(-1+e) log^2(2+T)), uniformly a<=1. In the symmetric ordered form, the terms with |lambda|>T/2 are bounded by summing m_lambda W_e(lambda) log(2+|lambda|). If |lambda|<=T/2 and |mu|>T, then g>=|mu|/2; the inner tail is O(a^2 log T/T), multiplied by the finite outer weight sum. These two bounds cover every omitted pair and give the assertion. Thus a finite list of distinct ordinates with certified intervals for their gaps (and their multiplicities) supplies a quantitative bound with a paid height tail. No actual zero list or certified interval set was acquired this round.

Let A_e(h)=sum_{lambda<mu, 0<g<=h} m_lambda m_mu [W_e(lambda)+W_e(mu)]. Tonelli, using a^2/(g^2+a^2)=int_g^infty 2a^2 h/(h^2+a^2)^2 dh, gives the exact layer-cake formula B_e(a)=int_0^infty 2a^2 h A_e(h)/(h^2+a^2)^2 dh. The part h>=1 is O(a^2) by B_e(1)<infinity (or unit shells). If for some alpha>0, A_e(h)=O(h^alpha) for 0<h<=1, split at h=a to obtain B_e(a)=O(a^alpha) for alpha<2; O(a^2 log(1/a)) for alpha=2; O(a^2) for alpha>2. These are conditional rate implications, not established short-gap estimates for zeta. The corresponding raw road rate still contains the O(sqrt(a)) transfer. Conversely B_0(a)>=A_0(a)/2, so the actual collision residual cannot discard these small gaps.

## 5. Exact leading two-body coefficient under an inverse-gap moment

For any finite set T, let Q_T be its product residual. As a->0,
a^(-3)*int Q_T w_sigma -> Delta * sum_{lambda in T} (j_{m_lambda}/|rho_lambda|^2) * sum_{mu in T,mu!=lambda} m_mu/(lambda-mu)^2. (F)
Proof: isolate disjoint fixed neighborhoods about the distinct ordinates. In the lambda neighborhood all f_mu for mu!=lambda are O_T(a^2), and f_mu(lambda+av)/a^2 -> m_mu Delta/(lambda-mu)^2 at fixed v. Expand Q_T=f_lambda sum_{mu!=lambda} f_mu + O_T(a^4)(1+f_lambda). The error integrates to O_T(a^4) on each bounded neighborhood; after division by a^3 it vanishes. For the leading term set t=lambda+av, dominate by C_T F_m(v), integrable. On the complement every f is O_T(a^2) with decay at infinity, so the integrated Q_T is O_T(a^4). Sum the limits. This proves (F), including the single-index case with zero interaction.

If for some 0<e<1 the additional inverse-gap moment
M_e=sum_{lambda<mu} m_lambda m_mu [W_e(lambda)+W_e(mu)]/(lambda-mu)^2 < infinity
holds, (F) extends to the full infinite set: the tail version of (A) and the integrated bound used in (B) control a^(-3)*int(Q-Q_T)w_sigma by C_{theta,e} times the omitted tail of M_e, uniformly a. The coefficient then converges absolutely by monotone truncation, and C_theta(a)/a^2 tends to the right-hand side of (F) with all ordinates. This isolates the precise quadratic-in-thickness interaction coefficient when the additional gap moment is finite. Whether this extra hypothesis holds for actual zeta ordinates is open here. Even in that regime, (D)'s O(a) one-body/Poisson correction precedes this second-order collision term; do not conflate the interaction coefficient with the complete second-order road expansion.

## 6. Author exact algebra check (supplement, not zero computation)

The following V8 BigInt code was actually executed for the polynomial pair bounds and their truncated-tail version: 4096 integer vectors of length 6 with entries 0..3; 65536 exact inequalities; zero failures. The proof above covers arbitrary nonnegative real f and infinite convergent products. No actual BRC or zeta-zero numerical computation occurred.

```js
const M=6;let nCases=0,checks=0;
for(let mask=0;mask<4**M;mask++){
 let z=mask,fs=[];
 for(let i=0;i<M;i++){fs.push(BigInt(z%4));z=Math.floor(z/4)}
 const P=fs.reduce((p,x)=>p*(1n+x),1n),S=fs.reduce((p,x)=>p+x,0n),R=P-1n-S;
 let L=0n,U=0n;
 for(let i=0;i<M;i++)for(let j=i+1;j<M;j++){
  L+=fs[i]*fs[j];U+=fs[i]*fs[j]*(P/((1n+fs[i])*(1n+fs[j])))
 }
 if(L>R||R>U)throw Error("pair bound");checks+=2;
 for(let k=0;k<=M;k++){
  let PT=fs.slice(0,k).reduce((p,x)=>p*(1n+x),1n),ST=fs.slice(0,k).reduce((p,x)=>p+x,0n),RT=PT-1n-ST;
  let UT=0n;
  for(let i=0;i<M;i++)for(let j=i+1;j<M;j++)if(j>=k)UT+=fs[i]*fs[j]*(P/((1n+fs[i])*(1n+fs[j])));
  if(R-RT<0n||R-RT>UT)throw Error("tail bound");checks+=2;
 }nCases++;
}
return {nCases,checks,failures:0};
```

## 7. Continuation

Author proof conditional on RH, NOT_REVIEWED; no formal Task claim, Result, native BRC execution, mathematical admission, or proof of RH. The key new result is an exact positive radial distinct-zero interaction residual, bounded both ways by weighted gap sums, separating its quantitative error from the O(a) single-ordinate/Poisson component and the explicit raw-road transfer. It concerns the completed zero spectrum, not a license to remove composite directions or the full complex Ramanujan cross-phase. Next: improve the raw transfer O(sqrt(a)) normalized by a signed cross-term bound, derive an actual small-gap distribution estimate sufficient for a power modulus, or prove the anchored arithmetic-side O(a) estimate without RH. Keep the mother OPEN and the formal unconditional task untouched. Preserve this note independently, append own Activity and account journal, finish the allocated slot.
