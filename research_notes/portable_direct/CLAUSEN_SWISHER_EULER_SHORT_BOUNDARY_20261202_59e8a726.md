# Finite Clausen–Swisher bridge: Euler short-boundary transfer and unit-slope lift

Status: PORTABLE / AUTHOR_PROVED_EXACT_TRANSFER / NOT_INDEPENDENTLY_REVIEWED / TARGET_OPEN. External arithmetic; no native BRC execution or physical inference. Mother ENTERPRISE_BOTTOM_LAYER_LOGIC_BLIND_VALIDATION. This is informed (NONBLIND_DISCLOSED) continuation, not a blind experiment. No Task claim, Result, Activity or Working Truth promotion is asserted.

## Frozen sources and highest verified predecessor

Source 1d46c909e5a5304babd04f0f6bcb5a74345b4cc7:
- research_tasks/ENTERPRISE_BRC_HALF_COUPLING_INERT_MINUS_FINITE_CLAUSEN_SWISHER_BRIDGE_V2_20260828.md, blob 8d6e5f569e8333cba7e5e43ba49c3bcb266d21f7, publication TP2-4F101DF8AD14340C933C.
- research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_MINUS_SECOND_ORDER_CM_JACOBI_LIFT_RETURN_20260828.md, blob fe19503d38bd17eb213f94ecd925b2a213ce2e39; RR-FFAA492DFF8FEBC025B5; authorized Driver review blob 4f08f65bbb2129ae379a6e314c4abab9fd460f48.
- research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_MINUS_UNIT_TAIL_BLOCK_CANCELLATION_BRIDGE_RETURN_20260827.md, blob 4779626cd25c5d2728a039d887021dd4ed065d9e: p divides G_p on the two target classes, from Sun's proved mod-p CM vanishing (Theorem 4.5, arXiv:1104.2789v3). This exact accepted input is reused, not replaced by an assumed higher lift.
- Swisher's finite E_p=-2p mod p^3 is the frozen task input; Sun A14(ii) remains conjectural identification. No new external theorem about the target is assumed.

## The new finite transfer

Write p=6m+5 prime, N=2m+1, M=4m+3, z0=1/2. All congruences are in Z_(p). Define
q_k=(5/6)_k(2/3)_k/(k!)^2,
Q(z)=sum_{k=0}^{p-1} q_k z^k,
L=3Q'(z0)-(5/2)Q(z0).
Let W=sum_{k=0}^M (6k+1)(1/2)_k(1/3)_k(2/3)_k/(k!)^3 * 2^{-k}.
Define h_j for 0<=j<=m by
h_0=1, h_{j+1}=18(j+1)^2 h_j/((6j+7)(3j+4)) mod p.
Put
B = sum_{i=0}^m q_i [ sum_{0<=j<i} h_j (6(i-j)-11) 2^{-(i-j)} - h_i ] mod p.
Then for ALL primes p=6m+5,
**W = Q(z0)L - p^2 B mod p^3.**

Proof. The accepted Clausen formal coefficient identity for F(z)=2F1(1/6,1/3;1;z) gives F(z)^2=3F2(1/2,1/3,2/3;1,1;z). Euler's formal transformation F(z)=(1-z)^{1/2} 2F1(5/6,2/3;1;z) gives F(z)^2=(1-z) 2F1(5/6,2/3;1;z)^2. Euler here is a characteristic-zero formal identity (alternatively substitute the product into the hypergeometric differential equation and use the unique constant-one formal solution). It is applied coefficientwise only for n<p, so all factorial denominators in the truncated coefficients are p-units. The accepted cutoff says coefficients weighted for M<n<p vanish mod p^3. Thus W is the weighted evaluation (1+6z d/dz) of the degree <p truncation of (1-z)Q(z)^2.

The coefficients q_k have valuations 0 on [0,m], 1 on [m+1,N], 2 on [N+1,p-1]: the two first numerator crossings are 5/6+m=p/6 and 2/3+N=p/3, with no further crossing for k<p. For s>=p-1 every surviving coefficient of Q^2 modulo p^3 must come from a unit times a valuation-two term, since two valuation-one indices sum to at most 2N=4m+2<p-1; unit/valuation-one and unit/unit sums are also below p-1, and all remaining products have valuation >=3. Write c_s=[z^s]Q^2. For s=p-1+i-j, i in [0,m], j in [0,i], the contribution is 2q_i q_{p-1-j}, accounting for both orders. All high coefficients are therefore confined to this short triangle.

By Wilson's theorem, (a)_{p-1}/p = ((a+r)/p)*(-1)/(a-1) mod p where r is the unique zero index mod p in 0..p-2. This equals 1 for both a=5/6 and 2/3 (r=m,N), and ((p-1)!)^2=1 mod p. Hence q_{p-1}/p^2=1 mod p. Backward recurrence at k=p-1-j gives q_{k-1}/q_k=k^2/((k-1/6)(k-1/3)); all these factors are units for the reversed range, after cancelling the common p^2. This proves q_{p-1-j}/p^2=h_j mod p.

The exact high polynomial of (1-z)Q^2 is (1-z) sum_{s>=p} c_s z^s - c_{p-1} z^p. Weighted evaluation of (1-z)z^s at z0 is ((6s-5)/2)2^{-s}, while the final boundary term has weight -(1+6p)2^{-p}. Use 2^{p-1}=1 mod p and s=p-1+i-j; divide the high contribution by p^2, and obtain exactly B above (off-diagonal coefficient (6(i-j)-11)2^{-(i-j)}; diagonal coefficient -1). The full untruncated weighted evaluation is Q(z0)L. Subtract the high contribution to obtain the claimed formula. No analytic infinite evaluation or unaccounted finite tail is used.

The boundary B can be evaluated using O(m+1) modular operations on successive coefficients rather than a quadratic double sum. Set H0(i)=sum_{j<i}2^j h_j, H1(i)=sum_{j<i}j2^j h_j. Then
B=sum_i q_i [2^{-i}((6i-11)H0(i)-6H1(i))-h_i] mod p.
Update H0,H1 when advancing i. Only m+1 low and reversed coefficients need be retained (streamable). This is a bound on this boundary evaluation, not a claim of sublinear computation of the entire W or of an improved factoring algorithm.

## Unit-slope scalar certificate on both target classes

For p=17 or 23 mod 24, the accepted p|G_p input says sum_{k<p} [z^k]F(z)*2^{-k}=0 mod p. The formal Euler factor (1-z)^{1/2} has coefficients for k<p congruent to (1-z)^{(p+1)/2}, since k! is a unit. Q mod p is the degree-m polynomial U(z)=2F1(-m,-N;1;z). Their product has degree (p+1)/2+m=M<p. Thus G_p=(1-z0)^{(p+1)/2}U(z0) mod p. The prefactor is a unit; U(z0)=0. This preserves the old CM input exactly.

The polynomial U has U(0)=1 and satisfies the hypergeometric differential equation
z(1-z)U''+[1-(-m-N+1)z]U'-mN U=0 in F_p[z].
If U had a root of multiplicity r>=2 at z0, the coefficient of (z-z0)^{r-2} in the differential equation would be z0(1-z0)r(r-1) times its leading local coefficient, nonzero because 2<=r<=m<p. Contradiction. Thus U'(z0) is nonzero, and L is a p-unit.

Consequently the frozen bridge C_p=2W-E_p=0 mod p^3 is exactly equivalent, on both target classes, to the scalar lift
**Q(z0)/p = (-1+pB) L^{-1} mod p^2.**
Here E_p=-2p mod p^3 is the reviewed Swisher input. Division by p is well-defined mod p^2; L needs only precision p^2, which in turn uses q_k only up to N (all larger q_k vanish mod p^2). B needs only mod-p precision and m+1 coefficients on each side. This is a different exact finite observer, not a proof of the scalar lift, not a claim the original task is terminal, and not a novelty assertion relative to all literature or unobserved newer frontiers. In particular, ignoring B is invalid even for p=17 and 23 (see exact evidence).

## Verification and remaining problem

The code below checks the Euler coefficients against independently recurrent 3F2 coefficients, the boundary against direct polynomial convolution, reverse coefficients against full p^3 arithmetic, and the scalar equivalence on target classes. The prime limit is deliberately small; no all-prime claim rests on scanning. All arithmetic for identities is exact BigInt modular arithmetic. The next mathematical step is to derive the two p-adic digits of the single Q(z0)/p lift (or find a matched existing theorem). The derivative is provably invertible, but its first digit correction and the explicit nonzero B cannot be discarded. Prior reviewed parent results remain unchanged. Exact current task query was submitted but no native execution/claim was acquired; any later predecessor discovered by its original receipt must be compared before claiming novelty.

```js
function verify(){
const mod=(x,q)=>(x%q+q)%q;
function inv(a,q){let b=q,x=1n,y=0n;a=mod(a,q);while(b){let d=a/b;[a,b]=[b,a-d*b];[x,y]=[y,x-d*y]}if(a!==1n)throw Error("nonunit");return mod(x,q)}
let primes=0,target=0,reverse=0,coefficients=0,convolution=0,scalar=0,bridgeFailures=0,nonzeroBoundary=0;const examples=[];
for(let n=5;n<=401;n+=6){let prime=true;for(let d=2;d*d<=n;d++)if(n%d===0){prime=false;break}if(!prime)continue;
primes++;let p=BigInt(n),P=p**3n,m=(n-5)/6,N=(n-2)/3,M=(2*n-1)/3;
let q=[1n],g=[1n],E=[1n],z=inv(2n,P);for(let k=0;k<n-1;k++){let t=BigInt(k);q.push(mod(q[k]*(6n*t+5n)*(3n*t+2n)*inv(18n*(t+1n)**2n,P),P));g.push(mod(g[k]*(2n*t+1n)*(3n*t+1n)*(3n*t+2n)*inv(18n*(t+1n)**3n,P),P));E.push(mod(-E[k]*(3n*t+1n)**3n*inv(27n*(t+1n)**3n,P),P))}
const zp=[1n];for(let k=1;k<=2*n;k++)zp.push(mod(zp[k-1]*z,P));
let Q=0n,Qd=0n,W=0n,Es=0n;for(let k=0;k<n;k++){Q=mod(Q+q[k]*zp[k],P);if(k)Qd=mod(Qd+BigInt(k)*q[k]*zp[k-1],P);W=mod(W+BigInt(6*k+1)*g[k]*zp[k],P);if(k<=M)Es=mod(Es+BigInt(6*k+1)*E[k],P)}
const h=[1n];for(let j=0;j<m;j++){let t=BigInt(j);h.push(mod(h[j]*18n*(t+1n)**2n*inv((6n*t+7n)*(3n*t+4n),p),p))}
let B=0n,H0=0n,H1=0n;for(let i=0;i<=m;i++){if(q[n-1-i]%(p*p)!==0n||mod(q[n-1-i]/(p*p),p)!==h[i])throw Error("reverse");reverse++;
B+=q[i]*(zp[i]*(BigInt(6*i-11)*H0-6n*H1)-h[i]);let v=h[i]*inv(zp[i],p);H0=mod(H0+v,p);H1=mod(H1+BigInt(i)*v,p)}
B=mod(B,p);if(B!==0n)nonzeroBoundary++;
const sq=Array(2*n).fill(0n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)sq[i+j]=mod(sq[i+j]+q[i]*q[j],P);
let tail=0n;for(let k=0;k<2*n;k++){let t=mod(sq[k]-(k?sq[k-1]:0n),P);if(k<n){if(t!==g[k])throw Error("coefficient");coefficients++}else tail=mod(tail+BigInt(6*k+1)*t*zp[k],P)}
if(tail!==p*p*B)throw Error("boundary");convolution++;
let L=mod(3n*Qd-5n*z*Q,P);if(mod(Q*L-p*p*B,P)!==W)throw Error("Euler");
if(mod(2n*W-Es,P)!==0n)bridgeFailures++;
if(n%24===17||n%24===23){target++;if(Q%p!==0n||L%p===0n)throw Error("simple root");let lhs=mod(Q/p,p*p),rhs=mod((-1n+p*B)*inv(L,p*p),p*p);if((lhs===rhs)!==(mod(W+p,P)===0n))throw Error("equivalence");scalar++;if(n<=47)examples.push({p:n,boundary:Number(B),Q_div_p_mod_p2:Number(lhs),L_mod_p2:Number(L%(p*p)),rhs:Number(rhs)})}
}return {prime_limit:401,primes,target,reverse,coefficients,convolution,scalar,nonzeroBoundary,bridgeFailures,examples}}
console.log(JSON.stringify(verify(),null,2));
```

Exact execution output:
```json
{
  "prime_limit": 401,
  "primes": 40,
  "target": 20,
  "reverse": 1231,
  "coefficients": 7346,
  "convolution": 40,
  "scalar": 20,
  "nonzeroBoundary": 39,
  "bridgeFailures": 0,
  "examples": [
    {
      "p": 17,
      "boundary": 8,
      "Q_div_p_mod_p2": 15,
      "L_mod_p2": 9,
      "rhs": 15
    },
    {
      "p": 23,
      "boundary": 7,
      "Q_div_p_mod_p2": 38,
      "L_mod_p2": 394,
      "rhs": 38
    },
    {
      "p": 41,
      "boundary": 12,
      "Q_div_p_mod_p2": 1587,
      "L_mod_p2": 1336,
      "rhs": 1587
    },
    {
      "p": 47,
      "boundary": 19,
      "Q_div_p_mod_p2": 2174,
      "L_mod_p2": 795,
      "rhs": 2174
    }
  ]
}
```

## Closeout comparison with later frozen same-task return (not a new scientific unit)

The original exact-task query r4-59e8a726-task-read completed SUCCEEDED. It identifies the unreviewed frozen same-publication return RR-D082EB0CD630968536FB, Draft PR #814, at immutable branch head fcde513e7e6305545c8fd646c8dc0afb39d52e16. The main path is absent, but the branch record and exact return bytes were fetched: research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_MINUS_FINITE_CLAUSEN_SWISHER_BRIDGE_RETURN_20260829.md, blob 667f05f5af432be32a442463613ae354efe69023. Preserve author EM-EBP6M-0FFBAD and its strict-reduction status (not reviewed). It reduces the original bridge to a unique singular recurrence at s=(p-3)/2, with a shorter unknown companion core through (p-5)/2. It is not the Euler-square transfer above.

For direct compatibility, denote that older singular certificate by B_S=108s*a_s+R_s-p*T_(s+1), and the present short Euler correction by B_E. The predecessor's exact recurrence and backward target give a_p-T_p=P*(a_(s+1)-T_(s+1)) mod p^2, P=product_{n=s+1}^{p-1}(108n)/(2n+3), a p-unit. Its identity W=pD a_p, D=(2p+1)binom(2p,p)216^(1-p), and target D*T_p=-1 mod p^2 then imply W+p=D*P*B_S mod p^3. Our finite Euler transfer gives Q(z0)L+p-p^2 B_E equal to the same D*P*B_S mod p^3. This is an exact compatibility map under the predecessor equations, so either observer detects precisely the same failure. The present result does NOT establish a shorter unknown support than the predecessor's singular-step route; it supplies an alternative explicit mod-p boundary and unit-slope observer. No overall strict improvement or terminal proof is asserted. Future allocated work should compare these two certificates and attack the singular boundary or the equivalent scalar lift without redoing the existing reductions.

Owner inventory read r4-59e8a726-owner-read SUCCEEDED: snapshot INV-d6d17e3b654b10bdf8b5314b7a9607cd, observed 2026-12-01T20:35:59.695671Z, LEASED list empty; read-only authority. Exact task query reports no active actor or claim, state FROZEN_RETURN, review_status NOT_REVIEWED, dispatch_state NEEDS_DISPATCH. Neither read grants execution permission. No native mutation was attempted.
