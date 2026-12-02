# Weil compact-window positivity: boundary-strip Schur continuation across a prime-power threshold

2026-12-02. EM-DVR-DEBB5E, original informed Driver lane. PORTABLE mathematical extension and scoped author-side audit, not an independent decisive review. Mother EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY. No native Task claim, no Result admission. Prior numerical certificate is used as an explicitly stated premise, not rerun in this unit.

## Fixed sources and exact premise

- Saved endpoint certificate: `8e3272f6979b3b020565b5baf04fc000fc5fc927:research_notes/driver/2026-12-02_portfolio_e37119_rotation5/weil.md`, blob 767419e30a11c3b4a776f80a694bdd17d64387d5.
- Its complete Arb program: same commit, `research_notes/driver/2026-12-02_portfolio_e37119_rotation5/weil_certificate.py`, blob 03bbe50a9505c8787f79f923e7fa8f7c78f3bb71. Prior author reports two actual 150x150 head certificates; preserve their authorship and provenance. This run inspected both texts and independently rechecked the rational tail and elementary constants, not the Arb matrices.
- Exact task publication TP2-836A025740E28C349B4D, same commit `research_task_records/RS-RH-WEIL-L5-SCHUR-CERT/TP2-836A025740E28C349B4D.json`, blob 3ad0da61c8c566e9714de76a4ee9efa3c3de9a24. Its older frontier prose is not proof against the later note.
- Xuefeng Zhu, arXiv:2608.24827v2, https://arxiv.org/html/2608.24827v2, §§2, 3 Lemma 3.1, 6 Lemma 6.1. Actual text consulted this run. Use its geometric form, Fourier normalization, high-frequency bound and both parity sectors.

Let L0=log(5)/2. Use the *lower surrogate* R_240 for the old comb n=2,3,4, not merely the true Q positivity assertion. Premise P: the saved 240-cutoff certificate establishes R_240 >= mu I, mu=8*10^(-20), on L²[-L0,L0], for complex functions including the odd pole sign. P is exactly the author's stated lower-surrogate conclusion. This note proves P implies Q(f) >= 4*10^(-20)||f||² for every admissible complex f supported in [-L,L] with L<=L0+10^(-28). The extension is conditional on the prior certificate's validity, and not a new independent execution of that certificate.

## 1. General boundary-strip lemma

In physical coordinates use F(t)=integral f(x)exp(itx) dx and zero extension. Fix the old comb C0(t)=sum_{log n<2L0} c_n cos(t log n), c_n=2 Lambda(n)/sqrt(n), and Psi0(t)=Re psi(1/4+it/2)-log pi-C0(t). Write beta(T)=log(T/(2pi))-1/T-sum c_n. Zhu's high-frequency inequality gives Psi0(t)>=beta(T) for |t|>=T, T>=15/4. Thus the old-comb lower surrogate is R_T=beta(T) I + K_T, where the bounded integral kernel on any fixed bounded physical interval is

K_T(x,y)=(1/(2pi)) integral_{-T}^T (Psi0(t)-beta(T)) exp(it(y-x)) dt + 2 cosh((x-y)/2).

The pole kernel is for the actual two-pole quadratic form (negative on the real odd sector), not an everywhere-positive rank-one approximation. For complex f the same real symmetric kernel acts by the Hermitian quadratic form.

For T1>=T0>=15/4 the Fourier lower symbols are ordered pointwise: they coincide inside T0; between T0 and T1 the true old-comb symbol is >=beta(T0); beyond T1 use beta(T1)>=beta(T0). The pole term is identical. Hence R_T1>=R_T0 on every fixed support. In particular R_T1>=mu I on the old support if R_T0>=mu I there. Increasing cutoff in this way needs NO recomputation of the old head.

Suppose the next prime power enters at log n*=2L0. Write d=2L0, c=2 Lambda(n*)/sqrt(n*). Let 0<delta<L0 and ensure no other prime power enters. On I=[-L0-delta,L0+delta], the new prime contribution is -c Re <f,S_d f>, with S_d translation by d (zero extended). Let E be the union of the two extreme intervals each of length 2delta, and C=I\E=[-L0+delta,L0-delta] up to endpoints. The only nonzero translated overlap pairs lie between these two extreme intervals, and translation identifies their coordinates. Consequently the new term vanishes on C and has no C-E coupling. Its compressed self-adjoint operator on E is -(c/2) times the off-diagonal two-by-two identity under that translation, and is bounded below by -(c/2) I_E. Its norm is exactly c/2 for every delta>0: taking two equal translated strip functions attains the norm. In particular the entering prime term does NOT tend to zero in operator norm as the extra support shrinks.

Let M bound |K_T1(x,y)| on I², and choose T1 with b=beta(T1)-c/2>0. On H_C direct sum H_E the old-comb lower surrogate plus the new term has blocks A,B,C_E with

A >= mu I,  C_E >= (b-4 M delta) I,
||B||² <= M² |C||E| <= 8 L0 M² delta.

Indeed the C subspace is contained in the old support; the identity has no off-diagonal coupling; the integral kernel yields the diagonal bound by the Schur test and the cross bound by its Hilbert-Schmidt norm. The new shift is wholly in E. The true Weil form on I dominates this block operator since only the old-comb frequency tail was lower replaced.

For any 0<eta<mu, if b-4M delta-eta>0 and
  8 L0 M² delta / (b-4M delta-eta) <= mu-eta,
the shifted block is positive semidefinite by the Schur complement (equivalently complete the square in its E variable). Therefore Q(f)>=eta ||f||² throughout I, then also throughout all smaller supports by zero extension. This is a general quantitative prime-power threshold continuation lemma from an existing lower-surrogate certificate. It retains the entire entering shift exactly; it does not use a false small operator-norm perturbation or a finite Ritz upper bound as a lower bound.

## 2. L5 explicit application

Take T0=240, T1=480, eta=4*10^(-20), delta=10^(-28). The old comb coefficients sum to <3; 1/2<beta(240)<1 (independently checked below). Then beta(480)=beta(240)+log 2+1/480 lies between 7/6 and 2. The entering prime is 5, with c/2=log(5)/sqrt(5)<(17/10)/(11/5)=17/22<4/5. Thus b>11/30. Next nonzero term is n=7, and 2delta<log(7/5); e.g. log(7/5)>=2/7. L0+delta<1.

A uniform kernel bound M=3100 suffices, without expensive quadrature. For |t|<=480 put y=t/2, a=1/4. The convergent digamma real-part difference series
  Re psi(a+iy)-psi(a)=sum_{k>=0} y²/((k+a)((k+a)²+y²))
has nonnegative terms. Use -5<psi(1/4)<0 from the standard identity -gamma-pi/2-3log2, 0<gamma<1, pi<22/7 and log2<7/10. The k=0 term is <=4, the terms 1..240 sum <=H_240<7 (1+log240<7), and k>=241 sum <=240² integral_240^infty x^(-3) dx=1/2. Hence |Re psi|<12. Also log pi<2, old comb mass<3, beta(480)<2; thus |Psi0-beta(480)|<19 throughout the band. The Fourier kernel magnitude is <(480/pi)*19<3040, and the pole kernel on I² is <4. So M=3100 is sufficient.

The shifted E diagonal exceeds 1/3, since
  11/30-4*3100*10^(-28)-4*10^(-20)>1/3.
Since L0<1, the Schur penalty is bounded above by
  24*3100²*10^(-28)=2.3064*10^(-20)<4*10^(-20)=mu-eta.
This proves the claimed right continuation of the endpoint lower bound, including crossing the n=5 prime term. The absolute extension is deliberately conservative, not a practically large new positivity window. No new 480-cutoff head was assembled.

The new scientific contribution is the strip localization and ordered old-symbol surrogate argument; it explains why a discrete prime-comb jump need not require a new spectral head certificate for a sufficiently small extension. It does not prove positivity up to the next prime power, or RH. It is an external analytic Weil-form result, not native BRC execution or transfer.

## 3. Actual exact arithmetic check in the current JS code-mode

The following independent fixed-denominator BigInt calculation checked the old rational Legendre-tail bound, the old envelope constants and all new numerical margins. It does not validate the prior Arb head. All 14 Boolean checks were true. Scale=10^30, reported integer enclosing intervals: old comb [2940733895626047666321422266733,2942158790709303247312710527486]/scale; beta(240) [696033981103073531894500784303,743978891821221969864366764504]/scale. The log calculation uses 64 positive atanh terms after exact binary range reduction and a geometric upper bound on the remainder; floor and ceil are applied termwise.

```js
const B=10n**30n;
const divceil=(a,b)=>(a+b-1n)/b;
function logbase(n,d){
  let a=n-d,b=n+d,lo=0n,hi=0n;
  for(let j=0;j<64;j++){
    const e=BigInt(2*j+1),num=2n*B*a**e,den=e*b**e;
    lo+=num/den; hi+=divceil(num,den);
  }
  const e=129n;
  hi+=divceil(2n*B*a**e*b*b,e*b**e*(b*b-a*a));
  return [lo,hi];
}
const l2=logbase(2n,1n);
function log(n,d=1n){
  let k=0n;
  while(n>=2n*d){d*=2n;k++}
  const r=logbase(n,d);
  return [r[0]+k*l2[0],r[1]+k*l2[1]];
}
const l3=log(3n),l5=log(5n),l240=log(240n);
const comblo=l2[0]+2n*l2[0]*1000n/1415n+2n*l3[0]*1000n/1733n;
const combhi=l2[1]+divceil(2n*l2[1]*1000n,1414n)+divceil(2n*l3[1]*1000n,1732n);
const betaLo=log(420n,11n)[0]-divceil(B,240n)-combhi;
const betaHi=log(40n)[1]-B/240n-comblo;
const n=300n,z=195n,u=(2n*n+1n)*(2n*n+3n);
let prod=1n;
for(let i=1n;i<=2n*n+1n;i+=2n)prod*=i;
const num=2n*(2n*n+1n)*z**(2n*n)*u,den=prod**2n*(u-z*z);
const D=10n**28n,m=3100n,muDen=10n**20n;
const tests={
 sqrt2lower:1414n**2n<2n*1000n**2n,
 sqrt2upper:1415n**2n>2n*1000n**2n,
 sqrt3lower:1732n**2n<3n*1000n**2n,
 sqrt3upper:1733n**2n>3n*1000n**2n,
 combUpper:combhi<3n*B,betaLower:betaLo>B/2n,betaUpper:betaHi<B,
 log2Lower:3n*l2[0]>2n*B,log2Upper:10n*l2[1]<7n*B,
 log5Upper:10n*l5[1]<17n*B,log240Upper:l240[1]<6n*B,
 oldTail:num*10n**38n<947n*den,
 stripMargin:(11n*D-10n*D)*muDen>30n*(4n*m*muDen+4n*D),
 schurMargin:24n*m*m*muDen<4n*D
};
if(!Object.values(tests).every(Boolean))throw Error(JSON.stringify(tests));
```

## 4. Continuation and contribution boundary

This independent mathematical extension has a complete symbolic proof conditional on the exact saved endpoint R_240 certificate. The current run did not verify the Arb head computation independently, did not claim TP2-836A025740E28C349B4D, and did not publish a formal Result or decisive review. Retain the previous endpoint author's numerical evidence and the earlier EM-ENTERPRISE-9C9163 common-carrier/tail contribution. The precise remaining independent-review question is whether both saved Arb matrix assemblies and their analytic error bounds pass a separate validated execution. For future larger windows, seek sharper cross bounds using the actual K_T1 kernel or a high-frequency boundary-strip model; this may avoid paying the crude M² bound. Only a new actual allocation should start a further scientific unit.
