# Clausen–Swisher: forced symmetric-square equation and descending boundary reconstruction

2026-12-02. PORTABLE, informed independent ChatGPT derivation, research4; not a native researcher CLAIM, Result, blind test, or independent review. Mother ENTERPRISE_BOTTOM_LAYER_LOGIC_BLIND_VALIDATION. Platform run f61fb1cb-9434-832d-99d7-d411a0676a13. Reserve verified 96ceae1895abde9aeff628a5ebb57dc2f46cb367; start verified 5af7145957eea7e8766d992dfdf11c2035a547a5. Native owner read r4-f61fb1cb-owner-read SUCCEEDED, fixed inventory INV-d10c9b366566b6c638c80116ca90f710 as of 04:26:52Z, LEASED list empty; read-only, not authority. Exact task read r4-f61fb1cb-task-read initially QUEUED; no native mutations.

## Frozen inputs and attribution

- 9617894d8215f25bcf5c2b7a321648416f4f1d3b:research_notes/portable_direct/CLAUSEN_SWISHER_EULER_SHORT_BOUNDARY_20261202_59e8a726.md (blob fcce02022ffba7a2c51f3a9c4a5c188551d52a51): prior finite Euler transfer, reversed-tail recurrence, valuation zones, Wilson normalization, and target-class unit slope.
- fcde513e7e6305545c8fd646c8dc0afb39d52e16:research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_MINUS_FINITE_CLAUSEN_SWISHER_BRIDGE_RETURN_20260829.md (blob 667f05f5af432be32a442463613ae354efe69023), unreviewed singular-boundary certificate RR-D082EB0CD630968536FB.
- 1d46c909e5a5304babd04f0f6bcb5a74345b4cc7:research_tasks/ENTERPRISE_BRC_HALF_COUPLING_INERT_MINUS_FINITE_CLAUSEN_SWISHER_BRIDGE_V2_20260828.md (blob 8d6e5f569e8333cba7e5e43ba49c3bcb266d21f7); prior reviewed CM parent return same commit research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_MINUS_SECOND_ORDER_CM_JACOBI_LIFT_RETURN_20260828.md (blob fe19503d38bd17eb213f94ecd925b2a213ce2e39).
- External hypergeometric arithmetic only; no native BRC run or physical claim. P000 unchanged. Current control rules separate from frozen science.

## 1. Exact characteristic-zero forced polynomial identity

Let p=6m+5 be prime, a=5/6,b=2/3, theta=z d/dz. Put
$$q_k=\frac{(a)_k(b)_k}{(k!)^2},\quad Q=\sum_{k=0}^{p-1}q_kz^k,\quad Y=(1-z)Q^2,$$
$$C=(p-1+a)(p-1+b)q_{p-1},\quad
L_Q=\theta^2-z(\theta+a)(\theta+b),$$
$$L_3=\theta^3-z(\theta+1/2)(\theta+1/3)(\theta+2/3).$$
Exact coefficient recurrence gives L_Q Q=-C z^p. We prove the full forced identity
$$\boxed{L_3Y=-Cz^p\{6(1-z)\theta Q+2p(1-z)Q-4zQ\}.}$$

Proof: formal power series F=(1-z)^(1/2) Q satisfies
$$[\theta^2-z(\theta+1/6)(\theta+1/3)]F=(1-z)^{1/2}L_Q Q.$$
This follows by conjugating theta to theta-s/2, s=z/(1-z), using theta s=s(1+s). In normalized form theta^2 F=A theta F+B_0F+E, with A=s/2, B_0=s/18, E=-Cz^p/(1-z)^(1/2). Differentiate F^2 three times and substitute:
$$[\theta^3-3A\theta^2-(4B_0+\theta A-2A^2)\theta-(2\theta B_0-4AB_0)]F^2
=6(\theta F)E+2F\theta E-4AFE.$$
Multiply by 1-z, use theta E=(p+s/2)E and theta F=(1-z)^(1/2)(theta Q-sQ/2). The left becomes L_3 Y, and the right becomes the displayed forcing polynomial. All steps are exact, without discarding high coefficients.

## 2. Mod-p inhomogeneous equation for the entire high boundary

Write g_k=(1/2)_k(1/3)_k(2/3)_k/(k!)^3, G=sum_{k=0}^{p-1}g_k z^k. The low coefficients of Y are G by formal Euler-Clausen. By the prior valuation zones, q_k has valuation 0 for 0<=k<=m, 1 for m+1<=k<=(p-2)/3, and 2 thereafter through p-1. Products of two valuation-one terms have degree at most 2(p-2)/3<p-1; all high coefficients at degrees >=p therefore have valuation at least 2. Terms of degree >p+m vanish mod p^3: surviving products can only pair a unit coefficient with a valuation-two coefficient. Thus uniquely
$$Y-G\equiv p^2 z^p R(z)\pmod{p^3},\quad \deg R\le m.$$
Let U=Q mod p, u_j its coefficients (units for 0<=j<=m). Prior Wilson normalization gives q_{p-1}/p^2=1 mod p, whence C/p^2=1/18 mod p. Also v_p(g_{p-1})>=3, so L_3G=0 mod p^3 by its exact terminal recurrence. Since theta(z^p R)=z^p(theta+p)R, reduction of the forced identity yields
$$\boxed{L_3R=\frac29 zU-\frac13(1-z)\theta U\quad\text{in }\mathbb F_p[z].}$$
In particular, the degree <=m boundary is determined by the low polynomial and this differential equation, rather than independently storing a reverse high-coefficient stream.

## 3. Descending scalar recurrence (unique solution)

Set r_j=u_j f_j, 0<=j<=m. The top coefficient is r_m=-2u_m, since the only surviving valuation-two pair at highest degree p+m in Y is the negative shifted pair q_m q_{p-1} in either order (also valid m=0). For 1<=j<=m compare z^j coefficients:
$$j^3 r_j-(j-1/2)(j-2/3)(j-1/3)r_{j-1}
=(2/9+(j-1)/3)u_{j-1}-ju_j/3.$$
Use u_j/u_{j-1}=(j-1/6)(j-1/3)/j^2 and divide by u_{j-1}(j-1/3). Simplifying the forcing gives 1/(18j). Therefore
$$\boxed{f_m=-2,\qquad f_{j-1}=
\frac{j(j-1/6)f_j-1/(18j)}{(j-1/2)(j-2/3)}.}$$
Every denominator is nonzero modulo p throughout the specified descending range. This proves uniqueness of the degree <=m solution (the top coefficient fixes r_m and the recurrence fixes the rest). The z^0 equation is identically zero; existence already follows from exact Y-G. The relation at j=m+1 also holds because j-1/6=p/6=0 mod p. Consequently the entire retained high polynomial is reconstructed from the single short sequence; it can be evaluated coefficientwise for any z in F_p. This is an independent, exact boundary representation, not an assertion that other scientific information can be discarded.

## 4. Consequence for the frozen weighted identity

Define B_E=(1/2) sum_{j=0}^m (6j+1) u_j f_j 2^(-j) mod p. Since theta z^p=p z^p and 2^(-p)=1/2 mod p, this equals the earlier boundary exactly. With W=sum_{k=0}^{p-1}(6k+1)g_k 2^(-k), L=3Q'(1/2)-(5/2)Q(1/2), the earlier identity becomes
$$W\equiv Q(1/2)L-p^2 B_E\pmod{p^3}.$$
Generate u_m in one forward pass, then recover u_{j-1} by inverting its unit coefficient ratio during the descending f pass; maintain 2^(-j) by doubling. The boundary evaluation needs O(m+1) field operations (inversions counted as field operations), O(1) live field residues excluding input/output storage; the prior boundary method also had linear field-operation complexity. No improved asymptotic time is claimed. The new value is the exact forced differential relation and single descending normalized recurrence, which eliminates the separate reversed-coefficient and convolution accumulators, while permitting reconstruction of every retained boundary coefficient.

On the target classes p=17,23 mod 24, Q(1/2) is divisible by p and L is a unit by frozen predecessor. The remaining obligation is still Q(1/2)/p=(-1+p B_E)L^(-1) mod p^2, equivalent to W=-p mod p^3. Not proved here. Next test a rational differential reduction R=A(z)U+B(z)theta U with explicit pole/boundary conditions, or solve the first-order f recurrence in a summable form; then attempt the remaining scalar lift. Do not equate a shorter boundary algorithm or finite tests with a proof of the all-prime conjecture.

## 5. Actual exact verification

The following V8 BigInt verifier computes full coefficient convolution independently of the descending recurrence and checks modular identities for every prime p=6m+5 up to 401, including p=5. The differential identity is proved over Q above; finite checks below are modulo p^3, not a characteristic-zero computational proof. No Python or native BRC execution used. Code, input range and complete output are preserved here.


```js
function verify(){
const mod=(x,p)=>(x%p+p)%p;function inv(a,p){let x=1n,y=0n,b=p;a=mod(a,p);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}if(a!==1n)throw Error("nonunit");return mod(x,p)}
let primes=0,coeffChecks=0,boundaryChecks=0,forcingChecks=0,normalChecks=0;const examples=[];
for(let pn=5;pn<=401;pn+=6){let is=true;for(let d=2;d*d<=pn;d++)if(pn%d===0){is=false;break}if(!is)continue;let p=BigInt(pn),P=p**3n,m=(pn-5)/6;primes++;let q=[1n],g=[1n];
for(let k=0;k<pn-1;k++){let t=BigInt(k);q.push(mod(q[k]*(6n*t+5n)*(3n*t+2n)*inv(18n*(t+1n)**2n,P),P));g.push(mod(g[k]*(2n*t+1n)*(3n*t+1n)*(3n*t+2n)*inv(18n*(t+1n)**3n,P),P))}
let sq=Array(2*pn).fill(0n);for(let i=0;i<pn;i++)for(let j=0;j<pn;j++)sq[i+j]=mod(sq[i+j]+q[i]*q[j],P);
let y=sq.map((v,k)=>mod(v-(k?sq[k-1]:0n),P));let u=q.slice(0,m+1).map(v=>mod(v,p));let f=Array(m+1).fill(0n);f[m]=mod(-2n,p);let a=inv(6n,p),b=inv(2n,p),c=inv(3n,p);
for(let j=m;j>=1;j--){let t=BigInt(j);f[j-1]=mod((t*(t-a)*f[j]-inv(18n*t,p))*inv((t-b)*(t-2n*c),p),p)}
let R=u.map((v,j)=>mod(v*f[j],p));for(let j=0;j<=m;j++){if(y[pn+j]!==p*p*R[j])throw Error("tail coefficient "+pn+" "+j);coeffChecks++}
for(let j=m+1;j<pn;j++){if(y[pn+j]!==0n)throw Error("tail support");coeffChecks++}
let C=mod(q[pn-1]*(6n*BigInt(pn-1)+5n)*(3n*BigInt(pn-1)+2n)*inv(18n,P),P);
for(let k=0;k<2*pn+1;k++){let t=BigInt(k),prior=y[k-1]??0n,cur=y[k]??0n;
let lhs=mod(t**3n*cur-(2n*t-1n)*(3n*t-2n)*(3n*t-1n)*inv(18n,P)*prior,P);
let j=k-pn,uj=q[j]??0n,up=q[j-1]??0n;let rhs=j<0?0n:mod(-C*(6n*(BigInt(j)*uj-BigInt(j-1)*up)+2n*p*(uj-up)-4n*up),P);
if(lhs!==rhs)throw Error("force "+pn+" "+k+" "+lhs+" "+rhs);forcingChecks++}
let z=inv(2n,P),B=0n,zp=1n;for(let j=0;j<=m;j++){B=mod(B+BigInt(6*j+1)*R[j]*zp,p);zp=mod(zp*z,p)}B=mod(B*inv(2n,p),p);
let W=0n,Q=0n,Qd=0n;zp=1n;for(let k=0;k<pn;k++){Q=mod(Q+q[k]*zp,P);if(k)Qd=mod(Qd+2n*BigInt(k)*q[k]*zp,P);W=mod(W+BigInt(6*k+1)*g[k]*zp,P);zp=mod(zp*z,P)}
if(mod(Q*(3n*Qd-5n*z*Q)-p*p*B,P)!==W)throw Error("boundary");boundaryChecks++;
for(let j=1;j<=m+1;j++){let t=BigInt(j),cur=f[j]??0n;if(mod(t*(t-a)*cur-(t-b)*(t-2n*c)*f[j-1]-inv(18n*t,p),p)!==0n)throw Error("normal");normalChecks++}
if(pn<=47)examples.push({p:pn,m,B:Number(B),f0:Number(f[0]),fm:Number(f[m])});
}return {prime_limit:401,primes,coeffChecks,boundaryChecks,forcingChecks,normalChecks,examples}}
```

```json
{
  "prime_limit": 401,
  "primes": 40,
  "coeffChecks": 7346,
  "boundaryChecks": 40,
  "forcingChecks": 14732,
  "normalChecks": 1231,
  "examples": [
    {
      "p": 5,
      "m": 0,
      "B": 4,
      "f0": 3,
      "fm": 3
    },
    {
      "p": 11,
      "m": 1,
      "B": 10,
      "f0": 8,
      "fm": 9
    },
    {
      "p": 17,
      "m": 2,
      "B": 8,
      "f0": 7,
      "fm": 15
    },
    {
      "p": 23,
      "m": 3,
      "B": 7,
      "f0": 6,
      "fm": 21
    },
    {
      "p": 29,
      "m": 4,
      "B": 3,
      "f0": 4,
      "fm": 27
    },
    {
      "p": 41,
      "m": 6,
      "B": 12,
      "f0": 28,
      "fm": 39
    },
    {
      "p": 47,
      "m": 7,
      "B": 19,
      "f0": 24,
      "fm": 45
    }
  ]
}
```
