# Weil compact-window positivity: Plancherel boundary cross estimate

Date 2026-12-02 UTC / 2026-12-03 Asia/Shanghai. Mother EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY. Informed independent PORTABLE author ChatGPT, worker 6aca191dbd7c8191a2ba3714fcc5be7d, actual platform run 342b16af-6118-8327-b230-757f5ed1f1b5; native SID unconfirmed. CONDITIONAL AUTHOR PROOF / EXACT RATIONAL CONSTANT CHECK / NOT INDEPENDENTLY REVIEWED. External analytic Fourier model; P000 unchanged; no native BRC attribution.

## Sources and premise

- Prior threshold strip theorem: 7c5efeb8a8f8a32e1806314b86ccbc7b18819280:research_notes/driver/2026-12-02_weil_prime_threshold_strip_schur_328adf9b.md, blob 84a075caf83548a4966d254e922f561ab429df42, read in full.
- Prior endpoint certificate: 8e3272f6979b3b020565b5baf04fc000fc5fc927:research_notes/driver/2026-12-02_portfolio_e37119_rotation5/weil.md, blob 767419e30a11c3b4a776f80a694bdd17d64387d5, read in full. Its prior Arb program is at the same commit, research_notes/driver/2026-12-02_portfolio_e37119_rotation5/weil_certificate.py (not rerun or independently certified in this turn).
- Exact task record 8e3272f6979b3b020565b5baf04fc000fc5fc927:research_task_records/RS-RH-WEIL-L5-SCHUR-CERT/TP2-836A025740E28C349B4D.json, blob 3ad0da61c8c566e9714de76a4ee9efa3c3de9a24. Frozen scientific inputs unchanged. The saved prior theorem uses Zhu arXiv:2608.24827v2, https://arxiv.org/html/2608.24827v2, §§2–3 and 6. The present argument consumes that already stated normalization and high-frequency bound, not a fresh retrieval of the paper.
- P000 global projection c6d4d2d79b09537bdae55253baef9c28583e44dc matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview JSON 739bec415eb8e0772cce0b015232ef6eddead908; portable protocol 15c4b2a909baa5042adf95818751a99a4dca84bc.
- Original prior POWER portable slot was recovered, proof and exact replay durably saved and closed at 9efbb7b5fc2330fc7f392161877759cce6584aec. Current Weil slot then obtained from full global 75-account map, 73 permissible independent candidates, score 2; two protected legacy candidates not claimed, no lower-score group deferred. RESERVE 7588f19a23a1b7af73cb2e1708bb14e7ee3dd4f2 and START dd0097d159a7da30584c0e53854a061b9cb27a9a full exact immutable ledger readbacks. Native owner read r2-342b16af-owner-read still QUEUED on latest observation, preserved original read; no native protected task, claim or state mutation asserted.

Set L0=log(5)/2 and mu=8*10^(-20). Premise P is exactly the saved lower-surrogate claim R_240 >= mu I on L²[-L0,L0] for both parity sectors and complex functions. The claim is stronger than positivity of the actual Q. The present proof is conditional on P; no independent Arb matrix validation is claimed.

## Theorem

Under P, for every admissible complex f supported in [-L,L] with L <= L0+2*10^(-25), the genuine Weil form satisfies Q(f)>=4*10^(-20)||f||². This expands the previous rigorously derived right-continuation increment 10^(-28) by a factor of 2000, at unchanged lower bound eta=4*10^(-20). The absolute increment is still very small.

## 1. General improvement of the boundary-strip estimate

Keep the previous threshold theorem's notation: the old comb C0(t)=sum_{n=2,3,4} c_n cos(t log n) with c_n=2 Lambda(n)/sqrt(n), Psi0(t)=Re psi(1/4+it/2)-log(pi)-C0(t), beta(T)=log(T/(2pi))-1/T-sum c_n. The old-comb lower surrogate on bounded physical support is R_T=beta(T) I + integral operator K_T, with
 k_T(s)=(1/(2pi)) int_{-T}^T w_T(t) exp(its) dt,
 w_T=Psi0-beta(T),
 K_T(x,y)=k_T(y-x)+p(x,y), p(x,y)=2 cosh((x-y)/2).
The pole term is a real symmetric kernel, not a positive rank-one simplification: its odd sector has a negative sign. The prior high-frequency inequality implies R_T >= R_240 for T>=240 on any fixed physical support (ordered Fourier lower symbols, unchanged pole). Thus on any subinterval of the old support it is bounded below by mu.

Let d=2L0=log 5, c=2 log(5)/sqrt(5); choose delta>0 with delta<L0 and no further entering prime power. I=[-L0-delta,L0+delta]. E consists of two extreme strips of length 2delta each, C=I\E (endpoints irrelevant). The new term -c Re<f,S_d f> is supported wholly in E and bounded below there by -(c/2)I, since translation identifies the two strips and its self-adjoint compression is an off-diagonal 2-by-2 block with entries -c/2. There is no C-E coupling from the new term.

Write b=beta(T)-c/2 and choose M>=sup_{I²}|K_T|. For the block decomposition of the lower form on H_C direct sum H_E, as in the prior proof A>=mu I, E-diagonal >=(b-4M delta)I. The cross operator B from H_E to H_C now uses the section L² bound rather than the uniform pointwise bound.

Plancherel in the declared Fourier normalization gives exactly
 ||k_T||²_{L²(R)}=(1/(2pi)) int_{-T}^T |w_T(t)|² dt.
For each y in E, ||k_T(y-.)||_{L²(C)}<=||k_T||_{L²(R)}. Define P_C=sup_{y in E}||p(.,y)||_{L²(C)} and H_T=||k_T||_{L²(R)}+P_C. Minkowski's inequality and integration over E give
 ||B||² <= ||B||²_HS <= int_E ||K_T(.,y)||²_{L²(C)} dy <= 4 delta H_T².
This replaces the previous bound 8 L0 M² delta. The same Schur complement with eta in (0,mu) proves the desired lower form whenever
 b-4M delta-eta>0,
 4 delta H_T² <= (mu-eta)(b-4M delta-eta).
In particular if b>eta and H_T>0, a sufficient explicitly solved condition is
 0<delta <= (mu-eta)(b-eta)/(4 H_T²+4M(mu-eta)),
 in addition to the geometric no-further-prime and support hypotheses. This condition strictly implies the positive strip denominator because H_T>0. In case H_T=0 one can simply require the denominator positive and the cross vanishes. Bounds may be substituted for H_T, M and b. The result is valid for general next-prime threshold with the corresponding c,d, not only 5.

For a band bound |w_T|<=W, H_T<=W sqrt(T/pi)+P_C, so the band-dependent squared cross bound is of order T W² delta (up to the pole term), not T² W² delta from the pointwise kernel bound. This is a certified bound on the full Hilbert-space cross block, not a truncation of strip modes or an operator-norm-small assumption on the entering prime.

## 2. Explicit constants

Choose T=480, eta=4*10^(-20), delta=2*10^(-25). Prior exact constant estimates are reproduced below. They show beta(240)>0.69, log(2)>0.69, beta(480)<2, old comb mass <3. Since beta(480)=beta(240)+log(2)+1/480, beta(480)>1.38. From log(5)<1.61 and sqrt(5)>2.23, c/2<0.73. Hence b>0.65. The next term is n=7, so 2delta<log(7/5) (log(7/5)>=2/7). Also L0+delta<1.

The real digamma difference series at a=1/4 reads
 Re psi(a+iy)-psi(a)=sum_{k>=0} y²/((k+a)((k+a)²+y²)).
Here |y|<=240. The standard value psi(1/4)=-gamma-pi/2-3log(2) is strictly between -5 and 0, using 0<gamma<1, pi<22/7, log(2)<0.7. The k=0 term is <=4, the terms k=1..240 sum <=H_240<7, and the remaining sum <=240² int_240^infty x^(-3)dx=1/2. Thus -5<Re psi<12. With 1<log(pi)<2, |C0|<3 and 1<beta(480)<2, it follows that -12<w_480<13, in particular |w_480|<13. The lower log(pi) follows from pi>3 and log(3)>1; upper follows from pi<4 and log(2)<0.7.

Consequently ||k_480||²<=480*13²/pi<27040<165². On I², since |x-y|<2, |p(x,y)|<4, and |C|<2 gives P_C<=4 sqrt(2)<6. (cosh 1<2, for example 1<e<3.) Thus H_T<171. For the diagonal we may retain M=3100 from the previous result; it also follows directly from |k|<=480*13/pi<2080, |p|<4. These give
 ||B||² <= 116964 delta.
The shifted strip diagonal exceeds 0.64 because b>0.65 and 4M delta+eta<0.01. Therefore the Schur penalty is strictly below
 (116964/0.64)*2*10^(-25)=3.655125*10^(-20) < mu-eta.
Both blocks are handled with their full complex Hermitian forms. Zero extension covers every smaller L. This proves the theorem conditional on P.

## 3. Exact executed constant verification

The following BigInt program rechecks the rational/logarithm enclosures, independent of the original Arb matrices. All 21 tests passed in the actual execution; scale 10^30, beta240 interval endpoints [696033981103073531894500784303,743978891821221969864366764504], beta480 endpoints [1391264494996352174645066239078,1439209405714500612614932219345]. The logarithm bounds use 64 atanh-series terms with outward integer rounding and a geometric bound on the omitted positive terms, exact binary range reduction.

```js
(function(){
const B=10n**30n,ceil=(a,b)=>(a+b-1n)/b;
function base(n,d){let a=n-d,b=n+d,L=0n,U=0n;for(let j=0;j<64;j++){let e=BigInt(2*j+1),num=2n*B*a**e,den=e*b**e;L+=num/den;U+=ceil(num,den)}let e=129n;U+=ceil(2n*B*a**e*b*b,e*b**e*(b*b-a*a));return[L,U]}
const l2=base(2n,1n);
function log(n,d=1n){let k=0n;while(n>=2n*d){d*=2n;k++}let [L,U]=base(n,d);return[L+k*l2[0],U+k*l2[1]]}
const l3=log(3n),l5=log(5n),l240=log(240n);
const combL=l2[0]+2n*l2[0]*1000n/1415n+2n*l3[0]*1000n/1733n;
const combU=l2[1]+ceil(2n*l2[1]*1000n,1414n)+ceil(2n*l3[1]*1000n,1732n);
const betaL=log(420n,11n)[0]-ceil(B,240n)-combU;
const betaU=log(40n)[1]-B/240n-combL;
const beta480L=betaL+l2[0]+B/480n;
const beta480U=betaU+l2[1]+ceil(B,480n);
const tests={sqrt2L:1414n**2n<2n*1000n**2n,sqrt2U:1415n**2n>2n*1000n**2n,sqrt3L:1732n**2n<3n*1000n**2n,sqrt3U:1733n**2n>3n*1000n**2n,sqrt5L:223n**2n<5n*100n**2n,comb:combU<3n*B,beta240:100n*betaL>69n*B,beta480L:100n*beta480L>138n*B,beta480U:beta480U<2n*B,log2:100n*l2[0]>69n*B&&10n*l2[1]<7n*B,log3:l3[0]>B,log5:100n*l5[1]<161n*B,log240:l240[1]<6n*B,entering:161n*100n<73n*223n,bandNorm:480n*13n**2n<3n*165n**2n,poleNorm:2n*4n**2n<6n**2n,section:165n+6n===171n};
const D=10n**25n,deltaNumer=2n,etaDen=10n**20n,etaNumer=4n,M=3100n;
tests.strip=65n*D*etaDen-100n*(4n*M*deltaNumer*etaDen+etaNumer*D)>64n*D*etaDen;
tests.schur=4n*deltaNumer*171n**2n*25n*etaDen<16n*etaNumer*D;
tests.window=2n*l5[1]*D+4n*deltaNumer*B<4n*D*B;
tests.noNextPrime=2n*deltaNumer*7n<2n*D;
if(!Object.values(tests).every(Boolean))throw Error(JSON.stringify(tests));
return {tests,count:Object.keys(tests).length,beta240:[String(betaL),String(betaU)],beta480:[String(beta480L),String(beta480U)],crossCoefficient:4*171**2,schurPenalty:"3.655125e-20",delta:"2e-25"};
})()
```

## 4. Remaining problem

The new theorem improves the old boundary-strip cross estimate and increases the explicit continuation radius 2000-fold, but is conditional on the prior endpoint numerical certificate. The remaining independent review of the two Arb heads, and proof over a substantial interval up to the next prime power, are still open. To further improve, evaluate the true band L² norm with rigorous integration, exploit even/odd strip cross structure and optimize cutoff T, or use a larger verified lower margin on the old support. No actual BRC run, native review, Activity association, or global RH conclusion. This is one completed bounded mathematical unit.
