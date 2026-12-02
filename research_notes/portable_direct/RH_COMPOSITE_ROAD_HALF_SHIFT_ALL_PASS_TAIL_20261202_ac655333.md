# Composite-road RH: half-shift all-pass identity and uniform escaping-tail bound

Date: 2026-12-02 Asia/Shanghai. Mother OBJ-RH-COMPOSITE-ROAD-20260905. Author: ChatGPT independent informed TASK_RESEARCH, worker 6aca19ad73b48191855f3936035e18f4, platform run ac655333-9cb8-832a-9850-f2a28c0cdbf5. Native RA unconfirmed. PORTABLE, no formal CLAIM, Result or Review. Status AUTHOR_ANALYTIC_PROOF_CONDITIONAL_ON_RH / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED.

## Source and scope

Exact immediate frontier: ab6dd4fad3e05618cf3275e02f43900f08016234:research_notes/portable_direct/RH_COMPOSITE_ROAD_LOG_SCALE_LIMIT_20261202_202abd55.md (blob 876c52e4318cb29be4a756f821215794485640be), full read. Frozen task publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RH-ROAD-AUDIT-20260909/TP2-95E13123DE19F70DA2DB.json (0f57605a970828aa34e31b93c59f738b35d983b7), read. Frozen scientific notes at 9d7c4c6eafc5479a6795a128fc0288fc893bed3c: research_notes/COMPOSITE_ROAD_RH_BOUNDARY_SLOPE_CLOSURE_20260906.md (91c5ece9f101d23d368db5fe8704f925e3508c8b) and research_notes/COMPOSITE_ROAD_RH_DISCRETE_L2_NONCOMMUTATION_20260906.md (2c682f0d2f5c7a1bc161ce6bd33f59fa825efc17), read. Reuse the completed Schur observer and the all-integer positive road. This is ordinary analytic number theory on that road, not a native-space dynamics experiment. The P000/ACTIVE worldview and frozen pins remain unchanged. No new classical simulation substitutes for a native BRC experiment.

The previous result gives the weak limit of the normalized energy on the logarithmic horizon u=a log x, conditional on RH. It leaves quantitative tail control open. Here the midpoint between the numerator and denominator zero lines yields an exactly unimodular completed ratio and a quantitative finite-a tail bound. The limiting weighted-measure statement additionally consumes the previous conditional scale theorem; the finite-a bound, tilted total limit and pole obstruction have direct proofs below.

## 1. Definitions and theorem

For 0<a<1/4 let R_a(n)=product_{p|n}(1-p^{-a}), including R_a(1)=1, c_a=1/zeta(1+a), and F_a(x)=sum_{n<=x}R_a(n)-c_a x-1_{x>=1}. Define

E_a(theta)=integral_1^infinity |F_a(x)|^2 x^{-2+theta a} dx,

nu_a=(a log x)_*(a^{-1}|F_a(x)|^2 dx/x^2 on x>=1).

Thus E_a(theta)/a=integral e^{theta u} dnu_a. Put sigma_a=(1-a)/2 and lambda_1=xi'(1)/xi(1)=1+gamma/2-log(4 pi)/2.

Theorem A (RH): for every sufficiently small a>0,

D_a^* := (1/(2 pi)) integral_R |1-C_a(sigma_a+it)|^2/(sigma_a^2+t^2) dt
        = [1-xi(1-a)/xi(1)]/sigma_a,

where C_a(s)=xi(s)/xi(s+a). With the explicit comparison quantity

B_a := [(1/(2 pi)) integral_R |J_a(sigma_a+it)-1|^2/(sigma_a^2+t^2) dt]^{1/2}
       + c_a/[2(1-sigma_a)]^{1/2},

J_a(s)=((s+a)(s+a-1)/(s(s-1))) pi^{-a/2} Gamma((s+a)/2)/Gamma(s/2),

one has |sqrt(E_a(1))-sqrt(D_a^*)| <= B_a=O(a). In particular

E_a(1)=2 lambda_1 a + O(a^{3/2}).

For every M>=1, simultaneously, the original unweighted tail satisfies

integral_M^infinity |F_a(x)|^2 dx/x^2 <= M^{-a}(sqrt(D_a^*)+B_a)^2.

Thus the finite-a tail has a uniform exponential envelope at u=a log M; its normalized prefactor tends to 2 lambda_1. This is a conditional inequality, not an RH proof or an unconditional tail estimate.

Theorem B (RH criterion): RH holds iff E_a(1) is finite along some sequence a>0 tending to zero; equivalently iff E_a(1)=O(a). If RH fails then E_a(1)=infinity for every sufficiently small a. Moreover, under RH, E_a(theta)=infinity for every theta>=2 and every 0<a<1/4. This does not settle intermediate 1<theta<2.

## 2. All-pass proof and Mellin identification

Use the same xi normalization as the frozen boundary proof. Under RH the paired entire product of xi(1/2+z), even of order one, can be written with factors 1+z^2/lambda^2, with multiplicities (a central zero if present is represented by its power of z). Each paired quotient factors into ratios (s-rho)/(s+a-rho). When Re s>=sigma_a and Re rho=1/2,

|s+a-rho|^2-|s-rho|^2=2a(Re s-1/2)+a^2>=0.

The paired products converge locally; hence |C_a|<=1 on this enlarged half-plane. Its denominator is zero-free there, since its zero line is Re s=1/2-a<sigma_a. On Re s=sigma_a the squared-distance differences vanish; equivalently xi(s)=xi(1-s)=overline{xi(s+a)} by the functional equation and real symmetry. Thus |C_a|=1 exactly, including all multiplicities. No simplicity assumption.

Poisson's formula for the real part of the bounded analytic function C_a on the half-plane with boundary sigma_a, evaluated at s=2 sigma_a=1-a, gives

integral Re C_a(sigma_a+it) sigma_a/[pi(sigma_a^2+t^2)] dt = C_a(1-a)=xi(1-a)/xi(1).

The real identity |1-C_a|^2=2(1-Re C_a) on this boundary gives exactly D_a^*=[1-xi(1-a)/xi(1)]/sigma_a. The denominator weight matters: dt/[2 pi(sigma_a^2+t^2)] has mass 1/(2 sigma_a). Taylor expansion at 1 yields D_a^*=2 lambda_1 a+O(a^2).

The Dirichlet series for the original R_a is zeta(s)/zeta(s+a) for Re s>1. Integrating the cumulative weights there gives the Mellin transform

G_a(s)=integral_1^infinity F_a(x)x^{-s-1}dx
      =(Z_a(s)-1)/s-c_a/(s-1), Z_a(s)=zeta(s)/zeta(s+a).

The pole at s=1 cancels (residue c_a). Under RH, G_a is analytic in an open neighborhood of the closed strip sigma_a<=Re s<=2. Indeed, denominator zeros are strictly to the left, its pole at 1-a gives a zero of Z_a, and s=0 lies outside. On the strip for large |t|, the completion formula Z_a=J_a C_a, the bounded C_a and the uniform Stirling estimate on the gamma ratio imply G_a=O_a((1+|t|)^{-1+a/2}). On every compact in that strip the pole cancellation gives boundedness. Consequently the restriction to the left boundary is in L2(dt).

For rigorously moving the Mellin/Plancherel line left, let v=log x and H(v)=F_a(e^v) for v>=0 and 0 otherwise. At Re s=2, G_a is the Fourier transform of e^{-2v}H(v). For a test function phi in C_c^infinity(R), the function s -> integral phi(v)e^{sv}dv is entire and rapidly decreasing in Im s uniformly on this strip, by integration by parts. Cauchy's theorem on rectangles, taking imaginary endpoints to infinity, gives equal pairings of the inverse transforms multiplied by e^{sigma v} on any two vertical lines in the strip. The test-function transform and G_a bounds make the horizontal integrals vanish. At sigma_a, the inverse transform is in L2 by Plancherel; the distributional identity just shown identifies it almost everywhere with e^{-sigma_a v}H(v). Thus

E_a(1)=integral_R |e^{-sigma_a v}H(v)|^2 dv
      =(1/(2 pi)) integral_R |G_a(sigma_a+it)|^2 dt.

This step supplies the weighted road membership; it is not assumed from the previous unshifted Burnol statement.

On the same line,

G_a(s)-(C_a(s)-1)/s=(J_a(s)-1)C_a(s)/s-c_a/(s-1).

Use |C_a|=1 and the triangle inequality with the normalized L2 norm. The norm of the last term is c_a/sqrt(2(1-sigma_a)). For 0<a<=1/8, the fixed s and its translates s+b, 0<=b<=a, remain uniformly away from s=0 and 1; Re s>=7/16, Re(s+b)<=9/16. Integrating the logarithmic derivative of J_b(s) in b and using the digamma bound O(log(2+|t|)) gives

|J_a(s)-1| <= C a log(2+|t|)(2+|t|)^{Ca}.

For all sufficiently small a, the square of this bound times |s|^{-2} is integrable with uniform O(a^2) integral. Also c_a<=a by zeta(1+a)>=integral_1^infinity x^{-1-a}dx. This proves B_a=O(a) and the stated norm comparison. The resulting energy error is at most B_a(2 sqrt(D_a^*)+B_a)=O(a^{3/2}). This treats the archimedean and centering residual rather than confusing raw and completed energies.

Finally for x>=M, x^{-2}<=M^{-a} x^{-2+a}. The finite-a tail inequality follows without exchanging limits.

## 3. Converse and critical pole obstruction

If E_a(theta)<infinity, Cauchy-Schwarz gives an analytic Mellin transform on Re s>(1-theta a)/2, equal there to the meromorphic continuation of G_a from Re s>1. Indeed, with sigma_*=(1-theta a)/2 and Re s=sigma_*+delta, delta>0,

|G_a(s)| <= sqrt(E_a(theta))/(sqrt(2 delta)).

If RH is false, choose a nontrivial zero rho of real part beta>1/2 (symmetry supplies one). Its isolation implies zeta(rho-a) nonzero for all sufficiently small positive a. For such a also beta-a>sigma_a. At s=rho-a the term Z_a has an uncancelled pole, not at 0 or 1; the remaining terms are regular. It contradicts analytic Mellin continuation under E_a(1)<infinity. Thus finite E_a(1) along a sequence implies RH, and Theorem A proves the converse including its quantitative rate.

Under RH fix any nontrivial zero rho of multiplicity m>=1 and 0<a<1/4. Since Re(rho-a)=1/2-a, zeta(rho-a) is nonzero under RH. Hence G_a has a pole of order m at s_0=rho-a, exactly on the critical line sigma_*=(1-2a)/2 for theta=2. If E_a(2) were finite, the displayed Cauchy-Schwarz bound along s=s_0+delta would be O(delta^{-1/2}), contradicting the genuine Laurent pole O_nonzero(delta^{-m}). Monotonicity in theta on x>=1 gives infinity for theta>=2. This does not show an obstruction at theta between 1 and 2.

## 4. Weighted logarithmic scale limit and moving horizons

Consume the previous scale theorem conditional on RH:

nu_a => nu, dnu(u)=e^{-2u} sum_lambda |rho|^{-2} P_{m_lambda}(u)^2 du,

where P_m(u)=sum_{j=0}^{m-1}(-1)^j binom(m,j+1)u^j/j!. No reproof of that weak-limit theorem is claimed here.

For ordinary Laguerre L_j(u)=sum_{k=0}^j(-1)^k binom(j,k)u^k/k!, binomial summation gives P_m=sum_{j=0}^{m-1} L_j. The Rodrigues formula L_j=e^u (d/du)^j(e^{-u}u^j)/j! proves integral_0^infinity e^{-u}L_j L_k du=delta_{jk}: when k<j integrate by parts j times (all boundary terms vanish by the u^j zero at 0 and exponential decay at infinity); when k=j use L_j^{(j)}=(-1)^j and integral e^{-u}u^j=j!. Symmetry covers k>j. Hence the exact Gram identity

integral_0^infinity e^{-u}P_m P_n du=min(m,n).

By Tonelli and the xi product identity sum_lambda m_lambda/|rho|^2=2 lambda_1 (frozen boundary slope),

integral e^u dnu = sum_lambda m_lambda/|rho|^2 = 2 lambda_1.

This is exactly the limit of E_a(1)/a from Theorem A. Therefore e^u nu_a => e^u nu as finite measures: compactly supported continuous tests converge by the previous theorem, and total mass convergence to the finite limiting total excludes loss of weighted mass at infinity (cutoff approximation). In particular

lim_{R->infinity} limsup_{a->0+} integral_{[R,infinity)} e^u dnu_a=0.

For any M(a)>=1 with a log M(a)->infinity, it follows that

integral_{M(a)}^infinity |F_a(x)|^2 dx/x^2 = o(a M(a)^{-a})  (RH).

This is stronger than unweighted weak convergence alone: it controls the weighted escaping mass, not merely the limiting distribution at fixed U. The critical exponent 2 is also divergent for the limiting measure, since any individual zero contributes a nonzero polynomial P_m squared with no exponential decay after multiplication by e^{2u}. The limit and actual finite-a statements at exponent 2 are proved separately; no limit/interchange at a divergent moment is used.

## 5. Exact check and next

The supplement checks the Laguerre Gram identity by direct integer factorial integration, using (i+j)!/(i!j!)=binom(i+j,i); it checks ordinary orthogonality separately. This is not a zero computation or RH experiment. General proofs are analytic. The current owner request ac655333-owner-inventory returned SUCCEEDED, snapshot INV-9ebeb5518f34a5ad47640934f0cb4ba1 as of 2026-12-02T05:16:57.294590Z, 552 total tasks, empty RUNNING-filtered result. Prior request equal-share-3f38023f-owner-inventory SUCCEEDED. No formal native task mutation was made. The preceding own budget slot was YIELDED, no own active slot remained before reserve. Activity association is pending; no claim or formal acceptance inferred. This proof does not require a foreign owner or result adoption.

Next: obtain a bound on 1<theta<2, especially the dependence on zero multiplicity and near-coincident ordinates in the finite-a left-shifted G_a; or derive an unconditional arithmetic-side upper bound at the exponential horizon. Do not confuse the conditional all-pass envelope with an unconditional proof. Independent review and a quantitative rate for weighted-measure convergence remain open.

```js
const N=36;const C=Array.from({length:2*N+1},(_,n)=>Array(n+1).fill(0n));for(let n=0;n<C.length;n++){C[n][0]=C[n][n]=1n;for(let k=1;k<n;k++)C[n][k]=C[n-1][k-1]+C[n-1][k]}let count=0;for(let m=1;m<=N;m++)for(let n=1;n<=N;n++){let s=0n;for(let i=0;i<m;i++)for(let j=0;j<n;j++)s+=((i+j)%2?-1n:1n)*C[m][i+1]*C[n][j+1]*C[i+j][i];if(s!==BigInt(Math.min(m,n)))throw Error("P Gram");count++}let ordinary=0;for(let m=0;m<N;m++)for(let n=0;n<N;n++){let s=0n;for(let i=0;i<=m;i++)for(let j=0;j<=n;j++)s+=((i+j)%2?-1n:1n)*C[m][i]*C[n][j]*C[i+j][i];if(s!==BigInt(m===n))throw Error("L Gram");ordinary++}return {N,polynomial_gram_pairs:count,ordinary_gram_pairs:ordinary,failures:0};
```

Exact V8 BigInt output:
```json
{
  "N": 36,
  "polynomial_gram_pairs": 1296,
  "ordinary_gram_pairs": 1296,
  "failures": 0
}
```
