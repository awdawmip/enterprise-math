# W59A — exact gap moments, sharp all-degree certificate gain, and boundary crossover

2026-12-03 (UTC+08). Author EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322, TASK_RESEARCH / PORTABLE. Mother EM-FREE-W59A-ISSUE1159-WALLIS-SINE-ROTATION. Earlier authors and all original scientific pins retained; no formal Task/CLAIM/Result or review. AUTHOR_ANALYTIC_PROOF / EXACT_FORMAL_COEFFICIENT_CHECK / NOT_REVIEWED. P000 and ACTIVE worldview retained. This is an internal analytic observer result with an auxiliary positive moment measure, not a new physical state or numerical phase computation. No numerical evaluation of pi, tau, radicals, or native BRC inputs. The internal phase transfer remains conditional on the pinned phase identity.

## 1. Exact frozen inputs and prior frontier

- d3105f65ba8158abcb046e1ba21c42839980a33d:research_notes/portable_direct/2026-12-02_r1_w59a_moment_residual_certificates_f76291b0.md (blob 60c5244203417cc4331200a4a7795ca5730e05f9): prior optimal squared-polynomial certificate, strict improvement and degree-one O(k^-2) ratio; its scaled rounding result is retained.
- fd07b3c9a4311e4aa401c790eb774e131d4ef054:research_notes/SINGLE_SCALE_FORMAL_PHASE_COMPLETION_CERTIFICATES_20260905.md (SC-3--SC-10): exact internal phase coefficients and transfer.
- b7338e1519e9abd573162fd05cd3ac33c399a351:research_notes/portable_direct/W59A_SPECTRAL_ALL_ORDER_CERTIFICATE_20261202_6bb2320c.md: all-order filter and previous finite error certificate.
- 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/EMW59A_1159_HIGH_ORDER_PRECISION_RG_20260909.md, original taskbook (not claimed).
- Current BRC-only method docs/HEARTBEAT_BRC_ONLY_ARITHMETIC.md blob 86ff3369864dd16135f494c643f08f2dcfb2888f and research_constraints/heartbeat_brc_only.json blob cf736004cf72d7e5119de4de8abd48b6f5917396 read. Only analytic proof and auxiliary rational coefficient identities checked, not a native or classical numerical reference run.

Let c_j=2/(j^2 binom(2j,j)); ell(u)=sum_{j>=1}c_j u^j, 0<u<4. For k>=1 the prior tilted measure of Z=s*t*(1-t) on [0,1/4], obtained from independent uniform auxiliary variables s,t by weighting by Z^(k-1)/c_k, gives moments M_i=c_(k+i)/c_k. For degree d>=1 and a=1/u, the prior certificate writes
1/(1-u Z)=(1-p(Z)^2)/(1-uZ)+p(Z)^2/(1-uZ)
for p(a)=1, deg p<=d. The known polynomial part has degree <=2d-1; the residual expectation yields bracket width c_k u^k E_k[p(Z)^2] u/(4-u). The minimum rho(k,d,u) is the Christoffel extremum over p; the old monomial p(z)=(uz)^d has rho_old=u^(2d)M_(2d). Define G(k,d,u)=rho/rho_old, exactly the ratio of bracket widths for the same coefficient list c_k,...,c_(k+2d). No bit-cost or universal algorithmic optimality inferred from this ratio.

## 2. Exact gap moment theorem (new)

Write W=4Z and Y=1-W, and denote the rising factorial by (a)_n, (a)_0=1. Under the tilted measure s and t remain independent, with respective densities k*s^(k-1) and t^(k-1)(1-t)^(k-1)/B(k,k). Put V=(2t-1)^2; a two-branch change of variables shows V has Beta(1/2,k) density. In particular W=s(1-V) and Y=(1-s)+sV. Beta integral ratios give, for integer j>=0,

E_k[W^j] = k/(k+j) * (k)_j/(k+1/2)_j,
E_k[Y^j] = j!/(k+1)_j * sum_(m=0)^j [(k)_m/(k+1/2)_m] [(1/2)_m/m!].     (1)

Indeed expand ((1-s)+sV)^j, use E[s^m(1-s)^(j-m)]=(k)_m (j-m)!/(k+1)_j and E[V^m]=(1/2)_m/(k+1/2)_m. All terms are nonnegative. The identity sum_(m=0)^j (1/2)_m/m!=(3/2)_j/j! follows by induction: the difference of consecutive right sides equals (1/2)_j/j!. Thus

0 < E_k[Y^j] <= (3/2)_j/(k+1)_j,     k^j E_k[Y^j]=(3/2)_j+O_j(1/k).      (2)

The bound is strict for j>=1. It avoids the cancellation in the alternating binomial formula for gap moments; it is a specification for coefficient generation, not a measured roundoff result.

Choose p(z)=[(1-4z)/(1-4/u)]^d. It satisfies p(a)=1. Dividing its norm by rho_old yields the finite explicit inequality

G(k,d,u) <= E_k[Y^(2d)] / [(1-u/4)^(2d) E_k[W^(2d)]]
<= (3/2)_(2d)/(k+1)_(2d) * (k+2d)/k * (k+1/2)_(2d)/(k)_(2d) * (1-u/4)^(-2d).     (3)

Together with the earlier strict G<1 this already extends the O(k^-2) result to O_(d,u0)(k^-2d) for any fixed d and 0<u<=u0<4 (including the first-mode domain u<=2). It is valid at every k>=1; u=0 is the exact zero tail, where the ratio is not defined.

## 3. Sharp constant and limiting polynomial (new)

Let X=kY, and use the real polynomial inner product from its law under E_k. By (2), each fixed moment of X converges with error O_j(1/k) to (3/2)_j. These are the moments of the auxiliary positive density x^(1/2)e^(-x)/Gamma(3/2) on x>0 (integration by parts). This measure has positive definite moment Gram matrices in every finite degree: a nonzero polynomial cannot vanish on the whole interval. The same holds at finite k since the gap law has interval support. Denote the degree-j monic orthogonal polynomial and its squared norm by P_(k,j), h_(k,j). For fixed j, solve the monicity and orthogonality linear equations using moments through 2j. Positive definiteness of the limiting Gram matrix and continuity of matrix inversion imply all coefficients and the norms converge with error O_j(1/k).

The limiting monic polynomials P_j and norms h_j are explicit. With alpha=1/2,
P_j(x)=(-1)^j x^(-alpha)e^x (d/dx)^j [e^(-x)x^(j+alpha)],
h_j=j! (3/2)_j.
The product rule gives a monic degree-j polynomial with coefficient of x^i equal to (-1)^(j-i) binom(j,i) (3/2)_j/(3/2)_i. Integration by parts j times against x^i, i<j, proves orthogonality; all boundary terms vanish at infinity by the exponential and at zero by powers at least alpha+1. For the norm use P_j minus x^j of degree <j and integrate against x^j: the derivative gives j!, and the remaining integral is Gamma(j+alpha+1)/Gamma(alpha+1). This derives the Laguerre norm without invoking an external approximation theorem.

The normalization point in the X coordinate is -k b with b=4/u-1>0. Re-expanding any admissible polynomial in the orthogonal basis and applying Cauchy-Schwarz gives the exact kernel identity
rho(k,d,u) = [sum_(j=0)^d P_(k,j)(-kb)^2/h_(k,j)]^(-1).
For fixed d and 0<u<=u0<4 we have b>=4/u0-1>0. The monic leading term at j=d is (-kb)^d(1+O_(d,u0)(1/k)), uniformly even as u decreases to zero, by bounded lower coefficients; every j<d contributes at most O_(d,u0)(k^-2) relative to it. Norm convergence then yields
rho(k,d,u)=d!(3/2)_d (kb)^(-2d)(1+O_(d,u0)(1/k)).
Since E_k[W^(2d)]=1+O_d(1/k), division by rho_old=(u/4)^(2d)E_k[W^(2d)] gives the sharp ratio

G(k,d,u) = [d!(3/2)_d / (1-u/4)^(2d)] k^(-2d) [1+O_(d,u0)(1/k)].     (4)

The leading constant is optimal within the already specified squared-polynomial bracket family, because the exact minimum is used. This is a fixed-degree asymptotic, not a uniform-in-d asymptotic. The first three constants before the (1-u/4)^(-2d) factor are 3/2,15/2,315/4. The proof shows why the loss of k^-2 per additional degree is intrinsic to this optimal bracket family. It is not a new claim about arbitrary approximation algorithms.

## 4. Branch-edge crossover (new, auxiliary observer domain)

For any sequence 0<u_k<4 with k(4/u_k-1)->lambda in [0,infinity), the evaluation point of the kernel remains bounded. By the same finite moment/Gram convergence, rho_old->1, and
G(k,d,u_k) -> [sum_(j=0)^d P_j(-lambda)^2/(j!(3/2)_j)]^(-1).     (5)

At lambda=0, P_j(0)=(-1)^j(3/2)_j, so the sum is sum_(j=0)^d (3/2)_j/j! = (5/2)_d/d!, again by induction. Hence the limiting ratio is d!/(5/2)_d, strictly positive (e.g. 2/5,8/35,16/105 for d=1,2,3). This identifies the precise failure of uniform k^-2d improvement over the entire open interval 0<u<4: the boundary layer of size 1/k has a nonvanishing relative gain at fixed degree. This is a statement about relative widths; the common u/(4-u) factor can diverge and no finite absolute endpoint-width statement at u=4 is asserted. No evaluation at the branch point or extrapolation of this domain to a native state is made. The original first-mode interval u<=2 is outside that layer.

## 5. Exact auxiliary coefficient check

The following BigInt rational proof-algebra checker was actually run in code-mode, after correcting a syntax error in the first attempted version (no mathematical output from that first attempt). It compares the nonnegative formula (1) to the independently expanded alternating binomial formula, tests (2), and checks the limiting monic orthogonality/norm and kernel-at-zero identity through degree 8. It does not evaluate ell, tau, radicals, trigonometry or native BRC inputs. Analytic proof above supplies general coverage. Results: 408 finite moment cases (k=1..24,j=0..16), 9 limiting degrees (0..8), 879 assertions, all passed. Norms and zero-edge ratios at degrees 1..6 respectively: 3/2,2/5; 15/2,8/35; 315/4,16/105; 2835/2,128/1155; 155925/4,256/3003; 6081075/4,1024/15015.

```js
function verify(){
 const gcd=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],sum=a=>a.reduce(add,Q(0));
 const fac=n=>{let v=1n;for(let i=2;i<=n;i++)v*=BigInt(i);return v},bin=(n,m)=>fac(n)/(fac(m)*fac(n-m)),rise=(a,n)=>{let v=Q(1);for(let i=0;i<n;i++)v=mul(v,add(a,Q(i)));return v};let checks=0;const ck=b=>{checks++;if(!b)throw Error("check "+checks)};
 const W=(k,j)=>mul(Q(k,k+j),div(rise(Q(k),j),rise(Q(2*k+1,2),j)));
 function Y(k,j){let terms=[];for(let m=0;m<=j;m++)terms.push(div(mul(rise(Q(k),m),rise(Q(1,2),m)),mul(Q(fac(m)),rise(Q(2*k+1,2),m))));return mul(div(Q(fac(j)),rise(Q(k+1),j)),sum(terms))}
 for(let k=1;k<=24;k++)for(let j=0;j<=16;j++){
  ck(eq(Y(k,j),sum(Array.from({length:j+1},(_,m)=>mul(Q((-1n)**BigInt(m)*bin(j,m)),W(k,m))))));
  ck(le(Y(k,j),div(rise(Q(3,2),j),rise(Q(k+1),j))));
 }
 const M=j=>rise(Q(3,2),j);
 const P=d=>Array.from({length:d+1},(_,i)=>mul(Q((-1n)**BigInt(d-i)*bin(d,i)),div(rise(Q(3,2),d),rise(Q(3,2),i))));
 let examples=[];
 for(let d=0;d<=8;d++){let p=P(d);ck(eq(p[d],Q(1)));for(let j=0;j<d;j++)ck(eq(sum(p.map((a,i)=>mul(a,M(i+j)))),Q(0)));
 let norm=sum(p.flatMap((a,i)=>p.map((b,j)=>mul(mul(a,b),M(i+j)))));ck(eq(norm,mul(Q(fac(d)),M(d))));
 let ker=sum(Array.from({length:d+1},(_,j)=>div(M(j),Q(fac(j)))));ck(eq(ker,div(rise(Q(5,2),d),Q(fac(d)))));if(d>=1&&d<=6)examples.push({d,norm:norm.join("/"),edge:div(Q(1),ker).join("/")});
 }
 return {checks,finiteMomentCases:24*17,limitDegrees:9,examples}
}
```

## 6. Resource boundary and next problem

The new positive gap moments avoid subtractive moment cancellation. The sharp coefficient-data width law extends the previous d=1 estimate to arbitrary fixed degree, and the crossover shows exactly where the uniform improvement does not extend. For the existing internal first-mode phase identity ell(a_q)=tau^2/q^2, one can use the same certified bracket transfer; do not confuse its phase-width ratio with a proved identical ratio for a rounded final tau interval. Next: derive a degree-growing bound and a directed-rounding, full bit-cost certificate for the existing T5 subtool using the positive gap-moment representation, retaining the actual authorized typed input and all relevant residuals. No new native BRC execution, no proof of physical state completeness or acceptance. Mother OPEN.

Own session recovery request r6-9d5ff835-recovery-read returned only the original successful session registration, no runs/uploads/pending mutations. Owner request r6-9d5ff835-owner-read SUCCEEDED, fixed snapshot INV-a092d2d6ae9a226a98ee6260d217621a as of 2026-12-02T18:56:22.408192Z, 552 total tasks and empty LEASED filter. No formal Task mutation or owner takeover. Equal share reserve c6a11e2d9b44c3933f5ab7ef22b23198c7e56d1a and start 6f011e88bfafcfbd35a9430c54d932b24503c8cb each verified by full immutable ledger readback; real worker and run preserved.
