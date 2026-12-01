# Composite road RH: logarithmic horizon energy distribution and phase witness

Date: 2026-12-02 Asia/Shanghai. Mother OBJ-RH-COMPOSITE-ROAD-20260905. Independent informed portable research; native identity unconfirmed; no formal CLAIM, Result or Review. Status: AUTHOR_PROVED_CONDITIONAL / EXACT_FINITE_SUPPLEMENT / NOT_REVIEWED. This is an extension of the frozen boundary-slope and noncommutation results, not a proof of RH.

Sources: frozen task publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RH-ROAD-AUDIT-20260909/TP2-95E13123DE19F70DA2DB.json (blob 0f57605a970828aa34e31b93c59f738b35d983b7), and handoff research_handoffs/COMPOSITE_ROAD_RH_20260909/START_HERE.md. Scientific pin 9d7c4c6eafc5479a6795a128fc0288fc893bed3c: research_notes/COMPOSITE_ROAD_RH_BOUNDARY_SLOPE_CLOSURE_20260906.md (91c5ece9f101d23d368db5fe8704f925e3508c8b), COMPOSITE_ROAD_RH_DISCRETE_L2_NONCOMMUTATION_20260906.md (2c682f0d2f5c7a1bc161ce6bd33f59fa825efc17), COMPOSITE_ROAD_RH_COMPLETED_SCHUR_PICK_20260906.md (728f1371c389a8b6a89a31a66765e837541faa24), COMPOSITE_ROAD_RH_RAMANUJAN_PHASE_COHERENCE_20260906.md (837b730839bca08bf0138db2e8ad7df226abb6fd). Primary classical input: Burnol, https://arxiv.org/pdf/math/0202166, pp.6–7, Lemma 4.2 and Theorems 4.1–4.2 (read original). RH implies L2 membership for 0<a<1/2; membership along a sequence a→0 conversely implies RH. This paper is not claimed to prove the new scale law below. Reuse all-integer road and completed Schur observer; no new native BRC experiment.

## Theorem (conditional on RH)
For a>0 let R_a(n)=∏_{p|n}(1-p^{-a}), including R_a(1)=1; c_a=1/ζ(1+a); F_a(x)=∑_{n≤x}R_a(n)-c_a x-1_{x≥1}. Let Q_{a,M}=∫_0^M |F_a(x)|² dx/x². Let ν_a be the finite positive measure on [0,∞) obtained from a^{-1}|F_a(x)|² dx/x² on x≥1 by u=a log x.

Under RH, write each distinct signed zero ordinate λ with ρ=1/2+iλ and multiplicity m_λ. Define
P_m(u)=∑_{k=1}^m (-1)^{k+1} binom(m,k) u^{k-1}/(k-1)!.
Then ν_a converges weakly as a↓0 to the finite absolutely continuous measure
dν(u)=e^{-2u} ∑_λ |ρ|^{-2} P_{m_λ}(u)^2 du.
In particular for U≥0,
lim_{a↓0} Q_{a,exp(U/a)}/a = ∫_0^U e^{-2u}∑_λ |ρ|^{-2}P_{m_λ}(u)^2 du.
For any M(a)≥1 with a log M(a)→0 the normalized energy tends to zero; if a log M(a)→∞ it tends to the total limit. If all zeros are simple, the cumulative limit is λ_1(1-e^{-2U}), where λ_1=ξ'(1)/ξ(1)=1+γ/2−log(4π)/2, and the remaining tail limit is λ_1 e^{-2U}. Thus polynomial horizons in 1/a are insufficient under RH, and the meaningful scale is exponential in 1/a. No uniform rate of convergence is claimed.

## Proof
Burnol's lemma gives L2 membership for the full road via the change of variables t=1/x: f_a(1/x)=c_a x−∑_{n≤x}R_a(n). Subtracting the indicator preserves membership. Let g_a(v)=e^{-v/2}F_a(e^v) for v≥0, zero elsewhere. For σ>1 initially by the Dirichlet series, then for σ>1/2 by Cauchy–Schwarz and analytic continuation under RH,
G_a(s)=∫_1^∞ F_a(x)x^{-s-1}dx = (Z_a(s)−1)/s − c_a/(s−1), Z_a(s)=ζ(s)/ζ(s+a).
The pole at 1 is removable. On the boundary use the L2 Fourier transform (Plancherel); pointwise analytic continuation there holds locally since a>0 and the denominator has no zeros. For fixed b≥0,
∫ e^{-2bu}dν_a(u)=(2πa)^{-1}∫_R |G_a(1/2+ba+it)|²dt.

Write C_a(s)=ξ(s)/ξ(s+a), Z_a=J_a C_a with
J_a(s)=((s+a)(s+a−1)/(s(s−1))) π^{-a/2} Γ((s+a)/2)/Γ(s/2).
The paired product for X(z)=ξ(1/2+z) under RH shows |C_a|≤1 on Re s≥1/2. For σ∈[1/2,5/8] and small a, the rational factor differs from 1 by O(a); the uniform digamma bound O(log(2+|t|)) on the relevant strip and integration in a give |J_a−1|≤C a log(2+|t|)(2+|t|)^{Ca}. For sufficiently small a this implies ||(J_a−1)/s||_2=O(a) uniformly in σ. Also c_a≤a and ||1/(s−1)||_2 uniformly bounded. Hence G_a−(C_a−1)/s has L2 norm O(a). This uses a small-a strip, avoiding a possible logarithmic derivative singularity of the rational numerator at a=1/2,t=0 in a broader interval; the frozen small-a conclusion is unaffected.

For clarity, rederive the boundary total limit rather than assume the new scale theorem. On σ=1/2 set dω=dt/[2π(1/4+t²)]. Poisson's formula for the real part of the bounded analytic C_a at s=1 gives
Δ_a=∫ |1−C_a|²dω=2[1−ξ(1)/ξ(1+a)]−∫(1−|C_a|²)dω.
The paired zero product gives |C_a|²=∏_λ ((t−λ)²/(a²+(t−λ)²))^{m_λ}. The defect of a product of numbers in [0,1] is at most the sum of individual defects, each ≤m_λ a²/(a²+(t−λ)²). After division by a, the individual weighted integrals are dominated by m_λ/(1/4+λ²) for a≤1/2, using the Cauchy convolution integral
(2πa)^{-1}∫ a²/[(a²+(t−λ)²)(1/4+t²)]dt=(a+1/2)/[(a+1/2)²+λ²].
The sum of these bounds is finite (and equals 2λ_1 by the paired product). Scaling t=λ+av in an individual defect gives its limit d(m_λ)/|ρ|². Dominated convergence on the sum gives an upper bound for the total defect; disjoint shrinking neighborhoods of any finite set of zeros, with |v|≤R, give the matching lower bound after R→∞ and then exhausting the zeros. Here d(m)= (2π)^{-1}∫[1−(v²/(1+v²))^m]dv = m binom(2m,m)/4^m by integration by parts and the beta integral. Thus Δ_a/a→S=∑_λ [m_λ−d(m_λ)]/|ρ|². The O(a) norm difference above transfers the limit to (2πa)^{-1}||G_a(1/2+it)||². The x<1 contribution to Q is c_a²=O(a²).

At fixed λ and t=λ+av, local factorization ξ(s)=(s−ρ)^m h(s) with h nonzero gives, on s=1/2+ba+i(λ+av),
C_a(s)→((b+iv)/(b+1+iv))^m uniformly on bounded v. The corresponding scaled G_a limit is [((b+iv)/(b+1+iv))^m−1]/ρ. Set
I_m(b)=(2π)^{-1}∫|1−((b+iv)/(b+1+iv))^m|²dv.
Binomial expansion and the Fourier transform of e^{−(b+1)u}u^{k−1}/(k−1)! on u≥0 give exactly
I_m(b)=∫_0^∞ e^{−2(b+1)u}P_m(u)^2du.
At b=0, integrating |1−r^m|²=2Re(1−r^m)−(1−|r|^{2m}), r=iv/(1+iv), gives I_m(0)=m−d(m). Indeed the real integral of m/(1+iv) divided by 2π is m/2; all higher powers have zero integral by their antiderivatives. This also independently identifies the total mass of the proposed density.

To justify the global limit at b>0, first note boundary frequency tightness: disjoint bounded scaled neighborhoods of finitely many zeros capture in the limit the corresponding partial I_m(0)/|ρ|²; by the exact total mass S, exhausting these neighborhoods leaves arbitrarily small normalized frequency mass outside a fixed compact interval. The Fourier transform of e^{−δv}g_a(v) is the Poisson convolution of the boundary transform for δ≥0, since g_a is supported in v≥0. Jensen's inequality yields |G_{a,δ}|²≤P_δ*|G_{a,0}|². For T>0, the normalized mass outside |t|≤T is bounded by the normalized boundary mass outside |t|≤T/2 plus O(δ/T) times total normalized boundary mass (Cauchy kernel tail). At δ=ba this proves the required tightness.

On any fixed frequency compact with endpoints away from zeros, isolate finitely many disjoint zero neighborhoods. The complement gives O(a²) unnormalized energy by analytic factorization. In a fixed small zero neighborhood, use
|1−((δ+iy)/(δ+a+iy))^m|≤m a/|δ+a+iy|, δ=ba≥0,
and h(s)/h(s+a)=1+O(a), plus the compact completion correction, to obtain |G_a(s)|≤C[a/(a+|y|)+a]. Integrating the square divided by a outside |y|≤aR in that neighborhood gives O(1/R)+O(a) (constants fixed for the compact and b). Thus scaling and then R→∞ prove the local I_m(b) limit. Frequency tightness allows the compact to exhaust R. We obtain convergence of Laplace transforms to ∑ I_m(b)/|ρ|² for every b≥0.

The sum defining the candidate density is nonnegative, has finite integral S by Tonelli and the formula for I_m(0), and its transforms are exactly these limits. For tightness on u≥0, the bound ν_a([R,∞))≤(ν_a(total)−∫e^{-2bu}dν_a)/(1−e^{-2bR}) with b>0, then b↓0 and R↑∞, gives asymptotic tightness. Uniqueness of Laplace transforms of finite measures (or polynomial approximation on the compactified coordinate e^{-2u}) gives weak convergence. The limiting measure has no atoms, so distribution functions converge at each finite U, and monotonic squeezing covers moving horizons a log M(a)→0 or ∞. For simple zeros P_1=1, ∑|ρ|^{-2}=2λ_1. This completes the conditional proof.

## Exact observer phase-loss witness (unconditional)
Take two centered period-three increment sequences (2,−1,−1) and (−1,2,−1), repeated forever. They differ by a cyclic shift, hence have the same Fourier power and every translation-averaged statistic. Their fixed-origin prefix sums are (2,1,0) and (−1,1,0), repeated. For anchored discrete energy ∑_{N≥1}|prefix(N)|²/N² their difference is exactly 3∑_{k≥0}(3k+1)^{-2}>0; already at N=1..3 the difference is 3. Adding the same constant 2 gives strictly positive raw weights (4,1,1) and (1,4,1) without changing centered increments. This is an exact non-injectivity witness for the general positive periodic road observer, not an assertion that these are two actual R_a sequences or that it resolves the restricted arithmetic inverse problem.

## Evidence and next
The finite exact V8 BigInt checks below evaluate the polynomial Laplace integrals by factorial moments for m=1..30 and b∈{0,1/4,1/2,1,2}; verify positivity, strict monotonicity, boundary binomial formula and simple-zero formula. This is supplementary algebraic checking, not a numerical test of zeros, RH or the actual asymptotic. No frozen experiment replay; no native execution. Owner read r4-202abd55-owner-read SUCCEEDED with no LEASED tasks in fixed snapshot INV-4fb66b55ce79e530b6501e65253faff1 as of 2026-12-01T21:34:47.223649Z; exact task r4-202abd55-road-audit-read SUCCEEDED, NEEDS_DISPATCH, no claim. The portable work has no formal review authority. Activity association, complete audit of all frozen sources, and independent mathematical review remain pending.

Next: derive a quantitative remainder for the compact-frequency local limit and high-frequency tail, with explicit zero multiplicity/separation dependence, or an unconditional arithmetic-side inequality at the newly identified exp(U/a) scale. The proof above uses RH; it does not supply an unconditional upper bound for Q.

```js

const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
function q(n,d=1n){if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const sub=(a,b)=>add(a,[-b[0],b[1]]);
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const fact=n=>{let v=1n;for(let i=2;i<=n;i++)v*=BigInt(i);return v};
const bin=(n,k)=>fact(n)/(fact(k)*fact(n-k));
function moment(m,bn,bd){let v=q(0n);const base=q(2n*(bn+bd),bd);let coeff=[];for(let i=0;i<m;i++)coeff.push(q((i%2?-1n:1n)*bin(m,i+1),fact(i)));for(let i=0;i<m;i++)for(let j=0;j<m;j++){let k=BigInt(i+j+1);v=add(v,mul(mul(coeff[i],coeff[j]),q(fact(i+j)*base[1]**k,base[0]**k)))}return v}
const b=[[0n,1n],[1n,4n],[1n,2n],[1n,1n],[2n,1n]];let checks=0;let sample=[];
for(let m=1;m<=30;m++){let prev;for(const [bn,bd] of b){const x=moment(m,bn,bd);if(x[0]<=0n)throw Error("positive");checks++;if(prev){if(sub(prev,x)[0]<=0n)throw Error("monotone");checks++}if(bn===0n){const y=q(BigInt(m)*(4n**BigInt(m)-bin(2*m,m)),4n**BigInt(m));if(!eq(x,y))throw Error("boundary slope");checks++}if(m===1){if(!eq(x,q(bd,2n*(bn+bd))))throw Error("simple");checks++}if(m<=4)sample.push([m,bn+"/"+bd,x[0]+"/"+x[1]]);prev=x}}
return {multiplicities:30,damping_parameters:5,exact_integrals:150,assertions:checks,sample};

```

Exact output:
```json
{
  "multiplicities": 30,
  "damping_parameters": 5,
  "exact_integrals": 150,
  "assertions": 305,
  "sample": [
    [
      1,
      "0/1",
      "1/2"
    ],
    [
      1,
      "1/4",
      "2/5"
    ],
    [
      1,
      "1/2",
      "1/3"
    ],
    [
      1,
      "1/1",
      "1/4"
    ],
    [
      1,
      "2/1",
      "1/6"
    ],
    [
      2,
      "0/1",
      "5/4"
    ],
    [
      2,
      "1/4",
      "136/125"
    ],
    [
      2,
      "1/2",
      "26/27"
    ],
    [
      2,
      "1/1",
      "25/32"
    ],
    [
      2,
      "2/1",
      "61/108"
    ],
    [
      3,
      "0/1",
      "33/16"
    ],
    [
      3,
      "1/4",
      "5802/3125"
    ],
    [
      3,
      "1/2",
      "137/81"
    ],
    [
      3,
      "1/1",
      "735/512"
    ],
    [
      3,
      "2/1",
      "1423/1296"
    ],
    [
      4,
      "0/1",
      "93/32"
    ],
    [
      4,
      "1/4",
      "41632/15625"
    ],
    [
      4,
      "1/2",
      "5396/2187"
    ],
    [
      4,
      "1/1",
      "8821/4096"
    ],
    [
      4,
      "2/1",
      "119981/69984"
    ]
  ]
}
```
