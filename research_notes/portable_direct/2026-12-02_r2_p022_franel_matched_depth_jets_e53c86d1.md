# P022: matched Franel depths, explicit first and second p-adic jets

2026-12-02 Asia/Shanghai. Author: ChatGPT informed portable researcher, worker 6aca191dbd7c8191a2ba3714fcc5be7d, run e53c86d1-02c8-8331-bbb6-f50859dceda9. Native research SID/CLAIM not established. This is independent portable evidence, not a formal Result, review or change to the Task. Independent review pending.

Mother: P022_OBSERVATION_HISTORY_IDENTIFIABILITY. Exact task RS-P022-COMPOSITE-FRANEL-EQUAL-DEPTH-ESCAPE, TP2-E4537008BB8B0CCFF88F. Frozen source 603ef1c72245612359f8b59cab7a492de21a9166 (program/p022-geometry-v2). Taskbook research_tasks/P022_COMPOSITE_FRANEL_EQUAL_DEPTH_ESCAPE_20260827.md blob 9836721fcf415caf47f33957b416e9fd79fb7253. Replay taskbook research_tasks/P022_OBSERVATION_HISTORY_COMPOSITE_FRANEL_ESCAPE_REPLAY_20260827.md blob 55ab98b3377820daca63825513bbda0b415f4912 on initial current main 00b684eb15f085d5ff34a70c40dc8d26d5c45b3e. Source permission docs/PORTABLE_RESEARCH_PROTOCOL.md on that main. Reserve 1b4619b9c80506417b2af521df734fd220843d68; start 5cae701362848a9060f8883cc403446fa843c4fa, immutable exact-byte verification. Original owner read r2-e53c86d1-p022-owner-read last seen RUNNING at 19:13:46 UTC; no shared task writes made. P000/worldview retained; the following is exact ordinary arithmetic in the frozen problem, not a native BRC execution or native spatial interpretation.

## Premises reused, not claimed as new

Let F_i=sum_{j=0}^i binom(i,j)^3. Let p=6k-1>5 prime, p=5 or 23 modulo 24, m=3k-1, n=2k-1. Under the frozen earlier-escape premise v_p(Delta_{2k})=0, the scale identity yields v_p(D_p)=v_p(F_n)-v_p(F_{n+1})-v_p(F_m). Forced midpoint p|F_m, and adjacent Franel entries cannot both vanish mod p. Thus the remaining escape criterion is v_p(F_n)=v_p(F_m)>0 with v_p(F_{n+1})=0. The source also supplies U_p=2T_p mod p and the terminating Whipple identity for F_n. Source files below, all at frozen commit:
- src/enterprise_math/p022_barlow_forced_midpoint_scale_hasse.py (62e410df31548822c30e638e774c6389e0336ee8)
- src/enterprise_math/p022_barlow_franel_midpoint_harmonic_pairing.py (914c562dfbe9062243e6da7d2de8cb8ed4237d6d)
- src/enterprise_math/p022_barlow_franel_reflection_first_jet.py (c4b5172dcf1c25693e7dcbb271231fcfa09bf907)
- src/enterprise_math/p022_barlow_franel_third_index_minus_hasse.py (2164ca0b26fce603cd380ec67fc3e92d2e0b5bef)
- src/enterprise_math/p022_barlow_franel_third_index_hasse_jet.py (fe09a7a4e3915944809749ad5684a2e2adb67d9a)
- src/enterprise_math/p022_barlow_franel_half_index.py (b4ede6d4aa5093a4b3b2649a4f423663e76da9b5)
- src/enterprise_math/p022_barlow_franel_gessel_lucas_copy.py (8b62665431df9d4748e4b9e903f1261af27074bf)
- src/enterprise_math/p022_barlow_franel_terminal_depth_lift.py (191bfc1180b3fd042952e2336a0bd410a8099ccd)
- src/enterprise_math/p022_barlow_low_order_defect_reduction.py (5ae80f1806dfb35f76907d06e73016e0401e8d60)

## 1. Midpoint: explicit mod p^3 lift with square carrier retained

All rational expressions are in Z_(p), denominators prime to p. Define a_j=(-1)^j binom(2j,j)^3/64^j, t_j=sum_{i=1}^j 1/(2i-1)=H_{2j}-H_j/2, q_j=sum_{i=1}^j (2i-1)^(-2). Define A=sum a_j, T=sum a_j t_j, C=sum a_j t_j^2, Q=sum a_j q_j, U=sum a_j H_j (all j=0..m).

Let L=P_m(sqrt(2))^2, where P_m denotes the classical Legendre polynomial. Clausen's identity (NIST DLMF 16.12.2, https://dlmf.nist.gov/16.12.E2) gives
P_m(x)^2=sum_{j=0}^m (-m)_j(m+1)_j(1/2)_j(1-x^2)^j/(j!)^3.
Indeed the Legendre differential equation under z=1-x^2 gives the analytic solution at x=1 with hypergeometric parameters -m/2,(m+1)/2; their sum is 1/2 and the denominator parameter is 1. Squaring via Clausen proves the polynomial identity, including odd m (the square is a polynomial in x^2). This is classical prior art, not a new special-function theorem.

Since -m=(1-p)/2 and m+1=(1+p)/2, termwise multiplication gives the exact identity
L=sum a_j prod_{i=1}^j(1-p^2/(2i-1)^2).
Consequently A=L+p^2 Q (mod p^4). Also the binomial formula gives the exact identity F_m=sum a_j prod_{i=1}^j(1-p/(2i-1))^3. Expanding this last product to degree two, the linear coefficient is -3t_j and the quadratic coefficient (9t_j^2-3q_j)/2. Therefore
**F_m = L-3pT+p^2(9C-Q)/2 (mod p^3).**

P_m(sqrt(2))=(sqrt(2))^(m mod 2) ell_m, ell_m in Z[1/2], from parity and the integral-power polynomial coefficients. Since F_m=A=L (mod p) and F_m=0 (mod p) in the forced sector, p divides ell_m; thus p^2 divides L. Using the frozen harmonic pairing U=2T (mod p) gives
**F_m/p = -3T = -3U/2 (mod p).**
In particular the midpoint has exact depth one iff T is nonzero mod p. On the T=0 mod p locus, the next quotient is
**F_m/p^2 = L/p^2-3T/p+(9C-Q)/2 (mod p).**
The square carrier L/p^2 is not dispensable at this precision.

## 2. Third index: independent mod p^3 lift

For j=0..k-1 define b_j=(1/3)_j^2(5/6)_j/(j!)^3, S=sum b_j. This is the specified rational lift of the frozen scalar Hasse evaluation, not merely its residue. Define
l_j=sum_{i=0}^{j-1}(1/[2(3i+1)]-1/(6i+5)),
r_j=sum_{i=0}^{j-1}(5/[4(3i+1)^2]+1/(6i+5)^2),
W=sum b_j l_j, X=(1/2)sum b_j(l_j^2-r_j).
All denominators are units: 6i+5 <= p-6 for i<=k-2. The frozen terminating Whipple identity expresses 2^(-n)F_n as the sum with upper parameters 2k=(p+1)/3, 1/2-k=(2-p)/6, and 1-k=(5-p)/6. Relative to b_j, each factor indexed by i is exactly
(1+p/(3i+1))(1-p/[2(3i+1)])(1-p/(6i+5)).
The coefficient of p is l_j and the sum of squared individual linear slopes is r_j. Expanding the finite product gives
**2^(-n) F_n = S+pW+p^2 X (mod p^3).**

On the necessary Hasse locus S=0 mod p, the first quotient of the normalized third value is J=S/p+W mod p. If J=0 the second quotient is J2=(S+pW)/p^2+X mod p. Quotient divisions are legitimate exactly on the stated loci. These formulas do not replace the Hasse condition by a derivative in a different one-third index.

## 3. Consequence: matched-depth classification, conditional on frozen earlier escape

Let M1=-3T mod p. Outside S=0 mod p, the depth match is impossible. On S=0 mod p:
- J and M1 both nonzero: both depths exactly one, and the adjacent value is a p-unit, so the frozen scale identity gives v_p(D_p)=0.
- Exactly one of J,M1 vanishes: unequal depths, nonzero v_p(D_p).
- Both vanish: let M2=L/p^2-3T/p+(9C-Q)/2 mod p. Compare J2 and M2: both nonzero gives equal depth two; exactly one zero excludes equal depth; both zero leave depth >=3 unresolved.

The criterion is about unit/zero status, not equality of the first quotient residues. The result is an explicit reduction of the remaining obstruction through precision p^3, not a proof of absence or existence of an admissible Hasse prime and not a proof of universal identifiability. New relative to the read frozen files: the simultaneous second-order expansion and resulting matched-depth test. Repository searches did not locate exact prior copies; no comprehensive novelty claim is made. Related prior art on Legendre/binomial congruences: Z.-H. Sun, https://arxiv.org/abs/1012.3898; not used as an unverified premise.

## 4. Exact computational evidence (author check, not independent review)

Executed in V8 BigInt. The independent recurrence is (i+1)^2 F_(i+1)=(7i^2+7i+2)F_i+8i^2 F_(i-1), F_0=1,F_1=2. All denominator inverses exist in the enumerated range. Eratosthenes enumerates exactly the primes up to each bound. The p^3 test uses a second calculation via Legendre recurrence and separate hypergeometric products and compares the resulting full residues, not just zero flags.

p^2 scan: 563 primes in 5<p<=20000, p=5,23 mod 24. No Hasse zero and no midpoint depth >=2. p^3 regression: 167 target primes <=5000, 193524 midpoint terms and 64508 third terms; no congruence mismatches, no Hasse zero or deep midpoint. The 167 are included in the 563. No all-prime inference. Negative search is bounded; no actual admissible matched-depth witness produced.

Control p=107 (outside forced sector): n=35,m=53; modulo p^3 F_m=203050,F_n=802607,S=5778,L=801608; T mod p=10,U mod p=100,W mod p=12. S=54p, J=66; F_n mod p^2=1177=11p. Thus the Hasse-zero correction can be exercised at a non-forced prime without claiming a forced-sector witness.

Example p^3 residues (p,F_m,F_n,S,T mod p,U mod p,W mod p,L):
23,10626,7624,6225,7,14,18,6877
29,2581,12908,16028,9,18,13,5046
47,21808,100426,7200,2,4,40,39762
53,7420,89756,38699,24,48,12,36517
71,307359,128190,86773,48,25,55,60492

Next: when reallocated, look for an arithmetic nonvanishing mechanism for S in the forced classes, or a rigorously certified admissible Hasse witness; only on that locus use these quotient tests. If both second quotients vanish, extend exact products one more degree or seek an independent transfer argument. Do not repeat this finite regression unless checking a changed implementation. Global mother remains OPEN; current unit PARTIAL.

## 5. Executed regression source (output wrapper changed to console.log)

```js
function check(limit){
const prime=Array(limit+1).fill(true);prime[0]=prime[1]=false;for(let i=2;i*i<=limit;i++)if(prime[i])for(let j=i*i;j<=limit;j+=i)prime[j]=false;
function inv(a,m){let t=0n,u=1n,b=m;a=(a%m+m)%m;while(a){let q=b/a;[b,a]=[a,b%a];[t,u]=[u,t-q*u]}if(b!==1n)throw Error("nonunit");return (t%m+m)%m}
function one(p,forced){let P=BigInt(p),M=P**3n,mod=x=>(x%M+M)%M,k=(p+1)/6,n=2*k-1,m=(p-1)/2;const I=Array(p).fill(0n);for(let i=1;i<p;i++)I[i]=inv(BigInt(i),M);let div=(x,d)=>mod(x*I[d]);
let F=[1n,2n];for(let i=1;i<m;i++){let a=BigInt(i);F.push(mod(((7n*a*a+7n*a+2n)*F[i]+8n*a*a*F[i-1])*I[i+1]**2n))}
let l0=1n,l1=1n;for(let i=1;i<m;i++){let a=BigInt(i);[l0,l1]=[l1,div((2n*a+1n)*BigInt(i%2?2:1)*l1-a*l0,i+1)]}
let sq=mod(l1*l1*BigInt(m%2?2:1));
let A=1n,B=0n,C=0n,D=0n,U=0n,t=0n,q=0n,h=0n,a=1n;
for(let j=1;j<=m;j++){let x=BigInt(2*j-1);a=mod(-a*x**3n*I[j]**3n*I[8]);t=mod(t+I[2*j-1]);q=mod(q+I[2*j-1]**2n);h=mod(h+I[j]);A=mod(A+a);B=mod(B+a*t);C=mod(C+a*t*t);D=mod(D+a*q);U=mod(U+a*h)}
let amid=mod(sq-3n*P*B+P*P*I[2]*(9n*C-D));let amod=mod(sq+P*P*D);
if(amid!==F[m]||amod!==A)throw Error("mid "+p);
if(forced&&(F[m]%P!==0n||sq%(P*P)!==0n||(U-2n*B)%P!==0n||mod(F[m]+3n*P*B)%(P*P)!==0n))throw Error("forced "+p);
let S=1n,W=0n,X=0n,b=1n,L=0n,R=0n;let i54=inv(54n,M);
for(let j=0;j<k-1;j++){let d=3*j+1,e=6*j+5,di=I[d],ei=I[e];b=mod(b*BigInt(d)**2n*BigInt(e)*i54*I[j+1]**3n);L=mod(L+di*I[2]-ei);R=mod(R+5n*di*di*I[4]+ei*ei);S=mod(S+b);W=mod(W+b*L);X=mod(X+b*I[2]*(L*L-R))}
let pow2=1n;for(let j=0;j<n;j++)pow2=mod(pow2*2n);let third=mod(pow2*(S+P*W+P*P*X));
if(third!==F[n])throw Error("third "+p);
return {p,n,m,mid:String(F[m]),third:String(F[n]),S:String(S),T:String(B%P),U:String(U%P),W:String(W%P),Lsq:String(sq),midDeep:F[m]%(P*P)===0n,hasse:S%P===0n,thirdDeep:F[n]%(P*P)===0n};
}
let count=0,termsMid=0,termsThird=0,deep=[],zeros=[],sample=[];for(let p=7;p<=limit;p++)if(prime[p]&&(p%24===5||p%24===23)){let r=one(p,true);count++;termsMid+=r.m+1;termsThird+=(p+1)/6;if(r.midDeep)deep.push(p);if(r.hasse)zeros.push(r);if(sample.length<5)sample.push(r)}
return {limit,count,termsMid,termsThird,deep,zeros,sample,control107:one(107,false)};
}
console.log(check(5000));
```

Separate p^2 scan:

```js
const N=20000,pr=Array(N+1).fill(true);pr[0]=pr[1]=false;for(let i=2;i*i<=N;i++)if(pr[i])for(let j=i*i;j<=N;j+=i)pr[j]=false;
function inv(a,m){let t=0n,u=1n,b=m;while(a){let q=b/a;[b,a]=[a,b%a];[t,u]=[u,t-q*u]}return (t%m+m)%m}
function vals(p){let P=BigInt(p),M=P*P,m=(p-1)/2;let F=[1n,2n];for(let i=1;i<m;i++){let n=BigInt(i),z=inv(n+1n,M);F.push(((7n*n*n+7n*n+2n)*F[i]+8n*n*n*F[i-1])*z*z%M)}return F}
let rows=[],count=0,midDeep=[];for(let p=7;p<=N;p++)if(pr[p]&&(p%24===5||p%24===23)){count++;let F=vals(p),n=(p-2)/3,m=(p-1)/2;if(F[m]===0n)midDeep.push(p);if(F[n]%BigInt(p)===0n){rows.push({p,n,m,first:String(F[n]),mid:String(F[m]),adj:String(F[n+1]),firstZero:F[n]===0n,midZero:F[m]===0n});}}
console.log({N,count,rows,midDeep});
```

## 6. Reconciliation with newly returned original owner receipt (save phase)
The exact original request r2-e53c86d1-p022-owner-read succeeded, observed 2026-12-01T19:14:20.483630Z, source snapshot 00b684eb15f085d5ff34a70c40dc8d26d5c45b3e; no live claim, actor, or session in that observation. State FROZEN_RETURN / NEEDS_DISPATCH / NOT_REVIEWED, Result RR-B8672BDFC2C7814E4EE8, awaiting Driver review. This is as-of read evidence, not write authorization. No formal successor opened.
Read the actual prior return at 5d95eab7697a7fdd45259138f357519a2451f033:research_returns/P022_COMPOSITE_FRANEL_EQUAL_DEPTH_ESCAPE_RETURN_20260827.md (blob 803098821d267ffd2ce90cf4894e3f340826fe83), Draft PR #756, open and unmerged. Author EM-P022ESC-A4C91E. It already proves F_m=A-3pT mod p^2 and the first-jet trichotomy, with C_p=A/p mod p and prior W_p=2^(-n)F_n/p mod p. Those are prior results; do not credit them again. This note's Clausen square identity now proves the previously retained C_p is identically zero throughout the forced sector (indeed A=0 mod p^2), reducing the old 2C_p-3U_p to -3U_p. Our explicit J=S/p+W equals the prior W_p on the Hasse-zero locus (our S and W have distinct definitions). The explicit mod p^3 formulas are auxiliary identities, not a claim the double-deep locus is nonempty or a formal second-jet successor. The prior regression's 168 includes a different boundary convention; this run excludes p=5 under frozen p>5 and reports 167 for p<=5000. Do not reopen the broad route; next priority is the already prescribed independent Driver review and then a narrow first-order compatibility investigation if accepted. No formal review was performed here. Novelty limited to the square elimination of C_p, explicit lift formulas and exact independent numerical recheck.
