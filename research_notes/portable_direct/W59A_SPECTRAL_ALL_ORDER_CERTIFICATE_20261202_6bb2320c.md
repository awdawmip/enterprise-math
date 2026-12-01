# W59A — all-order dyadic spectral certificates and controlled RG remainder

2026-12-02, independent informed portable mathematical research. Precursor author EM-FREE-W59A retained. Mother EM-FREE-W59A-ISSUE1159-WALLIS-SINE-ROTATION; RS-EMW59A-1159-HIGH-ORDER-PRECISION-RG, TP2-B5244FF8EFBA84FACCE4. Worker 6aca1a0cb1208191aec55f332c71ea1c, run 6bb2320c-a484-8329-ab10-75cb50a96a25. No native researcher identity confirmed, no protected Task/CLAIM/Result mutation. Owner query r4-6bb2320c-active-owner-20261202 and exact task query r4-6bb2320c-w59a-exact-task SUCCEEDED; observed task NEEDS_DISPATCH, owner taskbook/unassigned, claim null. P000/ACTIVE constraints retained. This is a theorem on the pinned internal analytic spectral observer, not a new native trajectory computation or a physical identification. No numerical pi/trigonometric evaluation.

## Frozen evidence and reuse
- 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/EMW59A_1159_HIGH_ORDER_PRECISION_RG_20260909.md and research_notes/EM_FREE_W59A_ISSUE1159_STATE_MACHINE_HANDOFF_20260909.md.
- 269b1cafac209e42d6770b0aae4a4d8d0a981f8a:research_notes/WALLIS_SINE_DISCRETE_ROTATION_SPECTRAL_PRECISION_THEOREMS_20260903.md (finite inverse decimation, WSR-T12, internal Wallis bound), src/enterprise_math/spectral_precision.py (existing T5 quartic candidate).
- 9e6e9abe813aa17a7eff1ee8278e2f0e9f73312c:research_notes/WALLIS_SINE_INTERNAL_PHASE_QUANTIZATION_EULER_PRODUCT_20260904.md (internal S,C and first mode).
- fd07b3c9a4311e4aa401c790eb774e131d4ef054:research_notes/SINGLE_SCALE_FORMAL_PHASE_COMPLETION_CERTIFICATES_20260905.md.
- b140675ff04e728a9a1b8d84b297156c98fdbd14:research_notes/SPECTRAL_SCALED_RG_FIXED_POINT_AND_ERROR_EIGENMODES_20260905.md.
The earlier notes already propose all-order filters, monotonicity and formal phase corrections; the present increment is an independent proof of sign, strict two-dimensional interval nesting, a certified sharpened bracket and analytic remainder, rather than a claim that the filter itself is new.

## 1. Exact filter and uniform weight condition
Let q>=2 dyadic, m>=0, n=m+1, t=q^(-2), x_j=t 4^(-j), j=0,...,m. Use the frozen radical sequence a_2=2, a_(2q)=2-sqrt(4-a_q), T_q=q sqrt(a_q). In the pinned internal analytic layer, T_q=2q S(tau/(2q)), with S(y)=sum_{k>=0}(-1)^k y^(2k+1)/(2k+1)!, and 2<=tau<4. Moreover tau=2 W_infty<=2 Q_1=16/5 by the internal Wallis bound.

Define E T_q=T_(2q), A_m=prod_{r=1}^m (4^r E-1)/(4^r-1). Its weights w_j preserve constants and kill q^(-2k) for k=1,...,m, by direct substitution E=4^(-k). The unique weights solving these Vandermonde moment conditions are the Lagrange weights at 0 for nodes x_j. Hence, writing P_j=prod_{r=1}^j(1-4^(-r)), P_0=1, direct multiplication gives
w_j=(-1)^(m-j) 4^(-(m-j)(m-j+1)/2)/(P_j P_(m-j)).
All signs alternate; evaluating the filter at E=-1 gives
sum |w_j|=prod_{r=1}^m(4^r+1)/(4^r-1)<=357/181<2.
Indeed the first two factors multiply to 17/9. For r>=3, 2/(4^r-1)<=(128/63)4^(-r); the sum is <=8/189. For nonnegative a_i with sum A<1, prod(1+a_i)<=1/(1-A), by expanding the product and comparing to the geometric series. The bound applies also m=0,1. This is an absolute sensitivity bound for independent absolute errors in T nodes, not a claim of native storage or bit-cost improvement.

## 2. Strict error sign and explicit all-order interval
L_m(q)=sum w_j T_(2^j q). Write h_l(x) for the complete homogeneous polynomial of degree l in x_0,...,x_m (h_0=1).
For k>=n, sum w_j x_j^k=(-1)^(n-1)(prod x_j) h_(k-n)(x). This follows from the generating function: sum w_j/(1-x_j z)=1+(-1)^(n-1)(prod x_j)z^n/prod(1-x_j z). The numerator of the difference from 1 is of degree at most n, vanishes to order n by the moment identities, and has leading coefficient (-1)^(n-1)prod x_j. Absolute convergence of the frozen entire S series permits termwise evaluation.
Consequently the exact error is
tau-L_m=(prod x_j) tau sum_{l>=0} (-1)^l (tau^2/4)^(n+l) h_l(x)/(2n+2l+1)! .
For nonnegative nodes h_(l+1)<=h_1 h_l (each monomial on the left occurs on the right). Successive absolute terms have ratio at most b=4h_1/[(2n+2)(2n+3)]<=1/15, since h_1<=4t/3<=1/3 and n>=1. Put K=prod x_j/[4^n(2n+1)!].
Alternating-series bounds, with strictly positive terms, imply
0<K tau^(2n+1)(1-b)<tau-L_m<K tau^(2n+1)<W_m,
where W_m=K 4^(2n+1)=4*4^n*q^(-2n)*4^(-m(m+1)/2)/(2n+1)!.
This proves sign for every order, with no appeal to asymptotic dominance. U_m=L_m+W_m gives target-free radical/rational endpoints; m=1 recovers the exact WSR-T12 width 2/(15 q^4).

## 3. Strict nesting in both refinement directions
For fixed m let x_j=t 4^(-j); error is an alternating power series in t, starting at t^n. After differentiation the adjacent-term ratio is at most 2b<=2/15, since the power multiplier ratio is <=2. Uniform convergence on 0<=t<=1/4 justifies differentiation (entire series). Thus 0<d(tau-L_m)/dt<n(K/t^n)tau^(2n+1)t^(n-1)<dW_m/dt. As q increases (t decreases), L_m strictly increases and U_m strictly decreases.
Filter recursion yields L_(m+1)(q)=[4^(m+1)L_m(2q)-L_m(q)]/(4^(m+1)-1)>L_m(q).
Also U_m-tau>W_m[1-(4/5)^(2n+1)]>=61W_m/125, using tau<=16/5. Direct division gives W_(m+1)/W_m=4*4^(-n)t/[(2n+2)(2n+3)]<=1/80. Therefore U_(m+1)-tau<W_(m+1)<U_m-tau. These brackets are strictly nested with increasing q or m. No classical phase value required.

## 4. Sharpened bracket at the same nodes
V=min(4,L_m+W_m), L_m>0 from T_q>0 and order monotonicity. Then
L_m+K L_m^(2n+1)(1-b) < tau < L_m+K V^(2n+1).
The endpoints use only the existing radicals and exact arithmetic. Both lie within the old bracket. Its width is bounded by
K[(2n+1)4^(2n) W_m + b 4^(2n+1)] = O(q^(-4n)+q^(-2n-2)) = O(q^(-2n-2))
at fixed n, by the mean value theorem, since V-L_m<=W_m. Thus two extra inverse-scale powers of certified width without adding another node; this does not yet establish fewer total bit operations. Retain original nodes/residual witness; the interval is only a certified observer of tau, not an erasure certificate for native joint state.

## 5. Scaled RG all-order recurrence and analytic remainder
Use physical variable X and scale z=M^(-2) (dyadic M). In the pinned internal layer U(X)=2-2C(sqrt X), with the entire power series U(X)=2 sum_{k>=1}(-1)^(k+1) X^k/(2k)!, U'(0)=1. The doubling law U(4X)=R_2(U(X)), R_2(u)=u(4-u), is an identity. The inverse phase ell has u(4-u)ell'(u)^2=4ell(u), derived from X U'(X)^2=U(X)(4-U(X))/4; differentiation gives u(4-u)ell''+(2-u)ell'=2. Coefficient comparison gives c_1=1, c_(j+1)=j^2 c_j/[2(j+1)(2j+1)] and c_j=2/[j^2 binom(2j,j)], with ratio<1/4. This confirms the frozen single-scale coefficients.
Set Psi(X,z)=X+sum_{j>=1} b_j(X) z^j, b_j=c_(j+1) X^(j+1). From R_M(U(Y))=U(M^2Y) (iterate doubling), P_M(X)=R_M(X/M^2)=U(Psi(X,z)) as germs at 0. Define G_s(X)=[z^s]U(Psi), G_0=U. The exact chain-rule identity Psi_X P_z=Psi_z P_X gives
s G_s=sum_{j=1}^s j b_j G_(s-j)' - sum_{j=1}^{s-1}(s-j)b_j' G_(s-j).
In particular G_1=X^2 U'/12 and G_2=X^3 U'/90+X^4 U''/288. The normalized determinant is P_M' in X (pinned finite derivative identity); its second correction is G_2'=X^2 U'/30+X^3 U''/40+X^4 U'''/288. For j>=2 its coefficient agrees with the finite central factorial second elementary symmetric sum, since
e_2(1^2,...,j^2)=(2j-2)(2j-1)(2j)(2j+1)[1/30+(j-2)/40+(j-2)(j-3)/288].
This follows by e_2=((sum r^2)^2-sum r^4)/2 and the polynomial sum formulas (j=0,1 both zero). More generally, for each fixed j the pinned finite determinant coefficient polynomial in z contains prod_{r=1}^j(1-r^2 z); equality at all sufficiently large dyadic M and analyticity at z=0 identifies every z coefficient, so the two correction descriptions agree to all orders.

Explicit controlled remainder: for |X|<=R and r>0 with Rr<4, the sum of the sup norms of Psi's coefficients weighted by r^s is <=R/(1-Rr/4), and for Psi_X it is <=(1-Rr/4)^(-2), using c_(j+1)<=4^(-j). The normalized determinant D=U'(Psi)Psi_X has absolute coefficient majorant
B(R,r)=(1-Rr/4)^(-2) sum_{j>=0} [R/(1-Rr/4)]^j/(2j+1)!.
Indeed U'(Y)=sum_{j>=0}(-1)^j Y^j/(2j+1)!. Absolute majorization of products proves sum_s sup_{|X|<=R}|G_s'(X)|r^s<=B. For |z|<=r the tail past order m is therefore <=B (|z|/r)^(m+1). The germ identity extends throughout |X|<=R with R|z|<4 by analyticity. This supplies a non-asymptotic certificate on bounded X and fixed r, not a bound uniform in arbitrary R. No analytic continuation across the inverse-phase branch boundary claimed.

## 6. Single-scale and implementation frontier
Frozen ell(a_q)=tau^2/q^2 and 0<a_q<=2 give strictly positive truncation error <c_(N+1)a_q^(N+1)/(1-a_q/4), hence the earlier q sqrt(lower/upper phase) bracket is independently justified. The exact filter and sharpened interval are a specification for extending existing T5 candidate, not a new tool family. Actual directed-rounding interval implementation and its cost on native BRC/T5 not executed. Next: directed finite radical interval evaluation with all input rounding included, compare full resource cost of same-node sharpening versus single-scale correction, then independent review. No novelty over unread branches asserted; Activity association and formal review pending.

## 7. Supplementary exact rational coefficient check
Executed BigInt rational algebra (filter weights vs independent polynomial convolution, moment cancellation, L1 bound, e2 identity, phase coefficients). This is proof-algebra checking, not numerical native spectral computation. Coverage only as reported; general claims proved above.

```js
function verify(){
 const gcd=(a,b)=>{a=a<0n?-a:a;while(b){let t=a%b;a=b;b=t}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}if(!b)throw Error("zero denominator");let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]), div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]), neg=a=>Q(-a[0],a[1]), abs=a=>a[0]<0n?neg(a):a, eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], lt=(a,b)=>a[0]*b[1]<b[0]*a[1], s=a=>a[0]+"/"+a[1], pow4=k=>4n**BigInt(k);
 let checks=0;const ck=(x)=>{checks++;if(!x)throw Error("assertion "+checks)};
 const P=[Q(1)];let w=[Q(1)], table=[];
 for(let m=0;m<=16;m++){
  if(m){let r=pow4(m),v=Array.from({length:m+1},()=>Q(0));for(let j=0;j<m;j++){v[j]=add(v[j],mul(w[j],Q(-1,r-1n)));v[j+1]=add(v[j+1],mul(w[j],Q(r,r-1n)))}w=v;P.push(mul(P[m-1],Q(r-1n,r)))}
  let norm=Q(0),prod=Q(1);
  for(let j=0;j<=m;j++){let d=m-j;ck(eq(w[j],div(Q(d%2?-1:1,pow4(d*(d+1)/2)),mul(P[j],P[d]))));norm=add(norm,abs(w[j]))}
  for(let r=1;r<=m;r++)prod=mul(prod,Q(pow4(r)+1n,pow4(r)-1n));
  ck(eq(norm,prod));ck(lt(norm,Q(2)));ck(lt(norm,Q(357,181))||eq(norm,Q(357,181)));
  for(let k=0;k<=m+4;k++){let sum=Q(0),target=Q(1);for(let j=0;j<=m;j++)sum=add(sum,mul(w[j],Q(1,pow4(j*k))));for(let r=1;r<=m;r++)target=mul(target,div(add(Q(pow4(r),pow4(k)),Q(-1)),Q(pow4(r)-1n)));ck(eq(sum,target));if(k===0)ck(eq(sum,Q(1)));if(k>=1&&k<=m)ck(eq(sum,Q(0)))}
  let n=m+1,f=1n;for(let i=2;i<=2*n+1;i++)f*=BigInt(i);
  if(m<=5)table.push({m,widthCoefficient:s(Q(4n*pow4(n),pow4(m*(m+1)/2)*f)),norm:s(norm)});
 }
 let a=0n,e=0n;
 for(let j=1;j<=128;j++){let J=BigInt(j),j2=J*J;e+=a*j2;a+=j2;if(j>=2)ck(1440n*e===(2n*J-2n)*(2n*J-1n)*(2n*J)*(2n*J+1n)*(48n+36n*(J-2n)+5n*(J-2n)*(J-3n)))}
 let bin=2n,c=Q(1);
 for(let n=1;n<=64;n++){let N=BigInt(n);ck(eq(c,Q(2n,N*N*bin)));c=mul(c,Q(N*N,2n*(N+1n)*(2n*N+1n)));bin=bin*(2n*N+2n)*(2n*N+1n)/((N+1n)*(N+1n))}
 return {checks,weightsOrders:"0..16",moments:"0..m+4",centralFactorial:"2..128",phaseCoefficients:"1..64",table};
}
```

Exact output:
```json
{
  "checks": 769,
  "weightsOrders": "0..16",
  "moments": "0..m+4",
  "centralFactorial": "2..128",
  "phaseCoefficients": "1..64",
  "table": [
    {
      "m": 0,
      "widthCoefficient": "8/3",
      "norm": "1/1"
    },
    {
      "m": 1,
      "widthCoefficient": "2/15",
      "norm": "5/3"
    },
    {
      "m": 2,
      "widthCoefficient": "1/1260",
      "norm": "17/9"
    },
    {
      "m": 3,
      "widthCoefficient": "1/1451520",
      "norm": "1105/567"
    },
    {
      "m": 4,
      "widthCoefficient": "1/10218700800",
      "norm": "3341/1701"
    },
    {
      "m": 5,
      "widthCoefficient": "1/408094035148800",
      "norm": "3424525/1740123"
    }
  ]
}
```
