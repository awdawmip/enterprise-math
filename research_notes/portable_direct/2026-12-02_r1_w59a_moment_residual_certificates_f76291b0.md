# W59A: optimal moment-residual phase brackets and stable scaled radical state

Author: EM-DIRECT-0C386E / RA-B82240E8488EF5A1DA5186C4, TASK_RESEARCH / PORTABLE. Mother EM-FREE-W59A-ISSUE1159-WALLIS-SINE-ROTATION. Original author EM-FREE-W59A and the independent preceding researcher are retained; no claim, Result, review, or native trajectory. Author proof, NOT_REVIEWED. P000 and ACTIVE constraints preserved. Internal analytic finite-spectrum observer only, not an identification with classical pi or native physics. No numerical evaluation of tau, trigonometry, radicals, or native BRC state.

## Frozen sources and actual increment

- b7338e1519e9abd573162fd05cd3ac33c399a351:research_notes/portable_direct/W59A_SPECTRAL_ALL_ORDER_CERTIFICATE_20261202_6bb2320c.md (all-order filter weights, uniform L1 < 2, positive single-scale phase and explicit error).
- fd07b3c9a4311e4aa401c790eb774e131d4ef054:research_notes/SINGLE_SCALE_FORMAL_PHASE_COMPLETION_CERTIFICATES_20260905.md (SC-3 through SC-10).
- 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/EMW59A_1159_HIGH_ORDER_PRECISION_RG_20260909.md and research_notes/EM_FREE_W59A_ISSUE1159_STATE_MACHINE_HANDOFF_20260909.md.
- 269b1cafac209e42d6770b0aae4a4d8d0a981f8a:src/enterprise_math/spectral_precision.py (existing T5 candidate, Decimal inverse decimation; its own documentation distinguishes theorem from routine).
- Current method constraints: docs/HEARTBEAT_BRC_ONLY_ARITHMETIC.md and research_constraints/heartbeat_brc_only.json, read before proof-algebra checks. The internal observer is retained without new native execution. Moment/Christoffel minimization is a known general mathematical mechanism; no historical novelty is asserted. The new increment here is its exact incorporation into this frozen phase tail and the strict equal-coefficient-count improvement, plus the scaled directed-rounding bound.

## 1. Positive phase coefficients are an explicit moment sequence

Use the pinned formal phase ell(u)=sum_{j>=1} c_j u^j, c_j=2/(j^2 binom(2j,j)); 0<=u<4. Let s,t be independent uniform variables on [0,1] in an auxiliary mathematical integral, not a physical probability law. Set Z=s*t*(1-t), so 0<=Z<=1/4. Direct integration, including the elementary beta integral by repeated integration by parts, gives

E[Z^(j-1)] = (1/j) integral_0^1 t^(j-1)(1-t)^(j-1) dt = ((j-1)!)^2/(j*(2j-1)!) = c_j.

For integer k>=1, tilt this probability law by Z^(k-1)/c_k. Denote its expectation by E_k and moments M_i=c_(k+i)/c_k. Its support contains (0,1/4); every nonzero polynomial has positive squared norm. Summing a uniformly convergent geometric series for each fixed 0<=u<4 gives the exact tail after the first k-1 coefficients:

R_k(u)=c_k*u^k E_k[1/(1-uZ)].

This is a positive residual carrier retaining moments, not a new native state or an assertion that the scalar is sufficient for other observations.

## 2. Arbitrary-order optimal residual certificate

Let d>=1, 0<u<4, a=1/u, and let p be any real polynomial of degree at most d with p(a)=1. Then H(z)=(1-p(z)^2)/(1-u*z) is a polynomial of degree at most 2d-1 by exact divisibility. Pointwise

1/(1-uZ)=H(Z)+p(Z)^2/(1-uZ).

Thus B=E_k H and rho=E_k p^2 give the strict two-sided tail certificate (strict because the tilted law gives positive mass in the open interval and p is not identically zero):

c_k*u^k*(B+rho) < R_k(u) < c_k*u^k*(B+rho/(1-u/4)).

At u=0 the tail is exactly zero and no a is needed. Both endpoints use only c_k,...,c_(k+2d), and rational operations in u. The width equals c_k*u^k*rho*u/(4-u).

Set G_ij=M_(i+j), 0<=i,j<=d, v=(1,a,...,a^d)^T. G is strictly positive definite by the support argument. For coefficient vector b, rho=b^T G b and v^T b=1. Cauchy-Schwarz in the G metric, or completion of the square, proves the unique minimizing b=G^(-1)v/(v^T G^(-1)v) and rho_min=1/(v^T G^(-1)v). This is exactly the best certificate width within the specified squared-polynomial residual family, not a lower bound on every conceivable phase algorithm.

Equal-data comparison: p(z)=(u*z)^d satisfies the constraint. H is the first 2d geometric terms. Its bracket is precisely ordinary truncation through the coefficient c_(k+2d), with the last known term used as the geometric tail majorant. Its rho_mono=u^(2d) M_(2d). Strictly rho_min<rho_mono: the feasible direction r(z)=1-u*z has r(a)=0 and E_k[p*r]>0, so p-epsilon*r decreases its norm for sufficiently small positive epsilon. Hence the optimized phase bracket is strictly narrower for every d>=1, k>=1, 0<u<4, with exactly the same coefficient data as the monomial certificate. Intersect with the ordinary phase bracket if both endpoints must lie inside it.

Add the known prefix sum to both endpoints. For the frozen first-mode input u=a_q>0, q dyadic >=2, use ell(a_q)=tau^2/q^2. Positive endpoints (intersect with the ordinary positive lower bound if necessary) and a final monotone square root produce a target-free tau interval. This transfer remains conditional on the pinned internal phase identity. For interval-valued u, use the lower certificate at its lower endpoint and the upper at its upper endpoint, because ell is increasing; no monotonicity of the optimized rational endpoint formula itself is presumed.

## 3. Two-moment explicit formula and asymptotic gain

Let d=1, mu=M_1, sigma^2=M_2-mu^2. Direct minimization in the basis (1,z-mu) gives

p(z)=[sigma^2+(a-mu)(z-mu)]/[(a-mu)^2+sigma^2],
rho_min=sigma^2/[(a-mu)^2+sigma^2].

The exact old/new phase-width ratio (new divided by old) is

rho_min/rho_mono = sigma^2 / { M_2 * [(1-u*mu)^2+u^2*sigma^2] }.

Writing r_k=c_(k+1)/c_k=k^2/[2(k+1)(2k+1)],

sigma^2 = r_k*(r_(k+1)-r_k),
r_(k+1)-r_k = (3k^2+5k+1)/[2(k+1)(k+2)(2k+1)(2k+3)] >0.

Since r_k<1/4 and tends to 1/4, M_2 tends to 1/16, while sigma^2=O(k^-2). For 0<u<=2 the denominator factor (1-u*mu)^2 is at least 1/4; therefore the ratio is O(k^-2) uniformly on this domain. This compares two exact phase-tail bounds with the same 3 moment coefficients; it is not a measured wall-time or physical accuracy claim. For example, the formal Gram calculation at a=1 (not a new spectral input or a computed phase) gives ratios 135/304, 2277/25175, 267435/30438347 for k=1,4,16.

## 4. Independent directed-rounding stability lemma for existing T5 refinement

The pinned sequence is a_2=2, a_(2q)=2-sqrt(4-a_q), T_q=q*sqrt(a_q). Avoid the subtractive cancellation of the existing Decimal routine by retaining the scaled state x_q=q^2 a_q. Algebraic rationalization gives the exact update

x_(2q)=g_q(x_q)=4*x_q/(2+sqrt(4-x_q/q^2)).

The frozen internal bound T_q<tau<=16/5 and the update g_q(x)>=x show 8<=x_q<256/25<12. Clamp outward intervals to [8,min(12,2q^2)]; this keeps the actual state and gives x_2=8 exactly. For q>=4 and x in this interval,

g'_q(x)=1/sqrt(1-x/(4q^2)) <= 1+3/q^2.

Indeed (1+v)^2(1-v)>=1 for 0<=v<=3/16, where v=x/(4q^2). Since sum_{q=4,8,...} 3/q^2=1/4, the product of all these derivative bounds is <=1/(1-1/4)=4/3 (expand the finite product and compare to the geometric series; take limit).

Suppose the outward square-root and final division endpoints have absolute grid step delta=2^(-p), p nonnegative integer. Evaluate the monotone g_q at each input endpoint using a square-root bracket of width <=delta and outward round the resulting rational quotient to the same grid. On the clamped domain q>=2, 4-x/q^2>=1 and the lower dyadic sqrt endpoint is >=1. The quotient change per sqrt-width delta is <=48*delta/9; final endpoint rounding adds <=delta. Thus the total two-sided local width increment is <14 delta. The first update starts from exact x_2; all later derivative factors have product <=4/3. After J updates,

width(x_(2^(J+1))) <= (56/3) J delta < 19 J delta.

No exponentially growing absolute error constant occurs in this scaled representation. This is an exact implementation-independent error proof; integer square-root bracketing on rational inputs is a specification, not a native run. To enclose T_q=sqrt(x_q), derivative <=1/4 on x>=8, so width(T_q)<=width(x_q)/4+2delta. For the already proved all-order filter with sum |w_j|<2, interval weighted summation with signed endpoints adds at most twice the maximum node width, before any explicitly charged rounding in the sum. This yields a precision budget with p+O(log J) guard bits, as opposed to merely assuming the unscaled Decimal routine is directed. A full bit-cost comparison (including exact moment Gram solve, rational coefficient sizes, input interval generation, square roots, and filter arithmetic) remains open. No claim of BRC execution.

## 5. Exact proof-algebra check

Executed the following standalone BigInt rational checker in code-mode. It tests formal moment Gram matrices, constraint p(a)=1, exact norm and strict improvement, explicit variance formula and d=1 closed form; not a numerical calculation of ell, tau, pi, a_q, or a native BRC state. Coverage k=1..16, d=1..5, a in {3/5,1,2,8}. All 320 parameter cases, 2672 assertions passed. General results rely on the proofs above.

```js
function verify(){
const g=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}if(!b)throw Error("zero");let h=g(a,b);return [a/h,b/h]};
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],lt=(a,b)=>a[0]*b[1]<b[0]*a[1],str=a=>a.join("/"),sum=a=>a.reduce(add,Q(0)),pow=(a,k)=>Q(a[0]**BigInt(k),a[1]**BigInt(k));let checks=0;const ck=x=>{checks++;if(!x)throw Error("check "+checks)};
const c=[null,Q(1)];for(let j=1;j<40;j++)c.push(mul(c[j],Q(j*j,2*(j+1)*(2*j+1))));
function solve(A,b){let n=b.length,M=A.map((r,i)=>[...r,b[i]]);for(let j=0;j<n;j++){ck(lt(Q(0),M[j][j]));let p=M[j][j];M[j]=M[j].map(x=>div(x,p));for(let i=0;i<n;i++)if(i!==j){let z=M[i][j];M[i]=M[i].map((x,k)=>sub(x,mul(z,M[j][k])))}}return M.map(r=>r[n])}
let examples=[];
for(let k=1;k<=16;k++){
 const moments=Array.from({length:13},(_,j)=>div(c[k+j],c[k])),mu=moments[1],s2=sub(moments[2],mul(mu,mu));
 const r=j=>Q(j*j,2*(j+1)*(2*j+1));
 ck(eq(s2,mul(r(k),sub(r(k+1),r(k)))));ck(lt(Q(0),s2));
 ck(eq(sub(r(k+1),r(k)),Q(3*k*k+5*k+1,2*(k+1)*(k+2)*(2*k+1)*(2*k+3))));
 for(let d=1;d<=5;d++)for(let a of [Q(3,5),Q(1),Q(2),Q(8)]){
  let A=Array.from({length:d+1},(_,i)=>Array.from({length:d+1},(_,j)=>moments[i+j])),v=Array.from({length:d+1},(_,i)=>pow(a,i)),b=solve(A,v),norm=div(Q(1),sum(b.map((x,i)=>mul(x,v[i])))),p=b.map(x=>mul(x,norm));
  ck(eq(sum(p.map((x,i)=>mul(x,v[i]))),Q(1)));
  ck(eq(sum(p.flatMap((x,i)=>p.map((y,j)=>mul(mul(x,y),moments[i+j])))),norm));
  ck(lt(Q(0),norm));let mono=div(moments[2*d],pow(a,2*d));ck(lt(norm,mono));
  if(d===1)ck(eq(norm,div(s2,add(pow(sub(a,mu),2),s2))));
  if(d===1&&eq(a,Q(1))&&[1,4,16].includes(k))examples.push({k,a:str(a),ratio:str(div(norm,mono))});
 }
}
return {checks,parameterCases:16*5*4,examples};
}
```

## 6. Next and state

Implement a directed-rounding T5 subtool over the actual authorized internal/BRC interface, retaining the original input and residual scope; verify exact envelope and full cost of the moment solve versus simple truncation and the existing dyadic filter. Current paper proof and formal rational coefficient checks only; no new native BRC or classical comparison run. No claim of project admission or closure. Mother OPEN. Own recovery r1-f76291b0-recovery-read: no protected runs, no uploads, six successful prior requests. Active-owner query r1-f76291b0-owner-inventory SUCCEEDED, snapshot INV-0a950c36c6e0ddced8ceb299e9fca8bd, 552 total tasks, LEASED filter empty as of 2026-12-02T06:09:02.714163Z. No formal task mutation. Budget reserve and start immutable readback verified. Lower-water X6 foundation debt retained.
