# OAI023: smooth multiplicative calibration and a hybrid dispersion stability bound beyond the 0.40 cutoff

2026-12-02. Mother MP-OAI023-CUBIC-GAUSS. Author EM-DIRECT-780BBE, Activity RA-0ABD84561C86E53067DB0322; informed PORTABLE research, no native Task/CLAIM/Result/Review. AUTHOR_ANALYTIC_PROOF / CONDITIONAL_ON_FROZEN_EXTERNAL_ESTIMATES / EXACT_FINITE_AUTHOR_CHECK / NOT_REVIEWED. Classical Eisenstein arithmetic and complex amplitudes only, not native X6 arithmetic or a P000 modification.

## Sources and scope

- Allocation reserve 2712ab12e6c1686b04d25d0d3f7accac13fd655f and start e9dbf43c3acec88f5293296cea6305d05dd3c3f7, verified complete ledger bytes. Own recovery r6-c396895b-recovery returned no native runs, uploads or unresolved own mutations; LEASED query r6-c396895b-owner-read SUCCEEDED, fixed as-of 2026-12-02T10:54:29.646076Z, 552 total tasks and empty leased projection, no live-write authority inferred.
- Frozen Task reference enterprise-math@7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-OAI7-023-A-20261007-6F2A81.md, blob 1b24dfdab86eaa33878cae859fdd7e7c4056b2e2. Publication TP2-015DC762EF197B716138; not claimed. Existing external source map blob ce7a7b09af1be6e8f7db1f38be4ce17c6f2d1f77. Prior portable source 1bc31b2a31c10d83da8817f4d14a4b85277d5ec2:research_notes/portable_direct/OAI023_ORIENTED_CUBIC_GAUSS_EXACT_RESIDUAL_20261201.md (blob 2876fa4481eb29cc7c7273df36a30f2232becc8a); latest driver calculation at e9dbf43c3acec88f5293296cea6305d05dd3c3f7:research_notes/driver/2026-12-02_portfolio_e37119_rotation3/gauss.md (blob 747fc9956dc2ac4ef4480bd8a7b6b4e7d8088f46). Its finite precision bound was restricted to B<=X^0.40 because the difference coefficients need not have the required convolution structure. This note addresses that exact unresolved point; no assertion of novelty in the wider literature.
- Frozen external source openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a, preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex blob 033c7021b8bf7ef3d22253e1e8dabf237f177a04, Proposition Dispersion estimates (1),(2); dual.tex blob 8dcddce96894146ca745b8227c922c34f5990dcf, admissible prime convolution definition and Exceptional character moments; background-type1.tex blob 3d31d5791ef3cf55c9608066997f9dc6c6bb861a, Heath-Brown cubic large sieve. The external estimates are used conditionally at their stated scope, not newly proved or canonically admitted here.
- Current global canonical main entry verified at 88e3c9c8974d6ed0299ac9da6b4739b45429bf9e; P000 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview and applicable current EM rules read. Signed amplitude versus positive mass distinguished.

## 1. Exact admissibility decomposition

Use the frozen section's AB~X, X^0.32<=B<<X^0.5, H=B^2/A bounded below by a positive constant, Q=AB H^(1/3)=A^(2/3)B^(5/3), L=log X. W is the fixed smooth nonnegative radial weight with uniformly bounded derivatives. Let the squarefree restricted ordered prime convolution be

beta(b)=mu^2(b) sum_(pi_1...pi_k=b) product_j w_j(N(pi_j)/F_j),

where k<=k0 is fixed, the F_j product is comparable to B, every supported prime norm is at least X^c for fixed c>0, weights have compact fixed positive norm supports, and every fixed derivative has uniform fixed log-power bounds. The sums have primary prime generators, as in the source. Let G be the normalized true Gauss phase on squarefree elements, |G|=1; assume the approximate unit phase at each prime is G(pi) r(pi), with |r|=1, and the exact original cubic reciprocity factors are retained in multiplicative assembly. Then Ghat(b)=G(b) product_(pi|b) r(pi) for squarefree b. This uses the existing twisted multiplicativity without changing its cocycle.

For each dyad j, suppose a norm-only smooth ideal calibration s_j(x), |s_j(x)|=1 on the supported primes, is consistent on overlaps (same prime has the same calibration s(pi)). Suppose for some 0<eta_s<=1 the functions d_j=(s_j-1)/eta_s and s_j have all fixed derivatives bounded by fixed log-powers uniformly; supports of products with w_j unchanged. Let eta_r>=0 satisfy |r(pi)-s(pi)|<=eta_r. The case eta_s=0 means s=1 and no smooth-error term. The bounds hold also when w_j is complex; if real weights are required, split each factor into real/imaginary parts, a fixed number of summands. Define G_s(b)=G(b) product s(pi).

For every ordered tuple, the exact identity

product s_i - 1 = sum_(j=1)^k (product_(i<j) s_i)(s_j-1)

holds, including all tuples contributing to the same b. Hence beta(b)(G_s(b)/G(b)-1)=eta_s sum_j beta_j(b), where beta_j is the same squarefree-restricted prime convolution with w_i replaced by w_i s_i for i<j, by w_j d_j at j, and left unchanged for i>j. Every beta_j is an admissible convolution: product norm lengths, support, prime lower bound, smoothness and fixed divisor bounds are all retained, without an additional cutoff coupling products. The claim also covers fixed finite sums of admissible convolutions by linearity and the triangle inequality. No SW assertion for beta_j is needed.

## 2. Hybrid stability, including the high-B regime

Define F_u(a)=sum_b beta(b)(Nb)^(iu)G(b) conjugate(chi_b(a)), M_u(a)=c_* conjugate(G(a))(Na)^(-1/6) S(u), S(u)=sum_b beta(b)(Nb)^(iu-1/6), and norm ||V||^2=sum_a mu^2(a) W_A(a)|V(a)|^2. Fhat and Mhat are obtained by changing G to Ghat only, S unchanged. Assume for all primes needed to form the a-phases that the approximate phase ratios differ from 1 by <=eta_a; allow eta_a=0 for exact model phases. All phases remain unit length; exact original reciprocity factors remain fixed.

For every epsilon>0 and appropriate fixed constants C,C_e, under |u|<=L^C_u and all the original support conditions, the following bound holds:

    | ||Fhat-Mhat|| - ||F-M|| |
      <= O( sqrt(Q) [ eta_s L^C + eta_r X^epsilon L^C + eta_a L^C ] ).

Proof. Use the identity in section 1 and apply frozen dispersion Proposition (1) to each beta_j with the original F_u operator, followed by triangle inequality in the square norm. Since mu^2<=1, the uncorrected positive-square bound applies and gives ||F_s-F|| << eta_s sqrt(Q)L^C. Unlike a generic pointwise coefficient perturbation, this exact decomposition stays within the convolution class required when B>X^0.40.

For the arbitrary residual, telescope the product of unit factors to get |Ghat(b)-G_s(b)|<=k0 eta_r. The coefficients of Fhat-F_s therefore have squared sum << eta_r^2 B L^C: on the squarefree support of the fixed-k convolution the number of tuple factorizations is at most k!, weights are log-bounded, and the Eisenstein lattice has O(B) elements of norm comparable to B. The same second-moment estimate holds for fixed finite sums of such convolutions. By cubic reciprocity, chi_b(a)=chi_a(b) on these primary elements, with both zero when not coprime; use the conjugate form of Heath-Brown's cubic large sieve, which requires both variables squarefree and is applicable to our true mu^2 norm. Its bound is

    ||Fhat-F_s||^2 <<_e (AB)^(2e) (A+B+(AB)^(2/3)) eta_r^2 B L^C.

Since H is bounded below, A <= C(AB)^(2/3); since B<<X^0.5 and AB~X, B<=C(AB)^(2/3) as well. Thus ||Fhat-F_s|| <<_e eta_r X^e sqrt(Q)L^C. This step does NOT assume that the residual coefficients are admissible prime convolutions, and does NOT prove the same unweighted positive square without mu^2. It is the precise place where a small power loss remains.

For the model, |Ghat(a)-G(a)|<=eta_a times the number of distinct prime factors, which is O(log(2A)) on the squarefree support. The trivial divisor/support bound |S(u)|<<B^(5/6)L^C and the lattice sum sum_a W_A(a)(Na)^(-1/3)<<A^(2/3) yield ||Mhat-M|| << eta_a sqrt(Q)L^C. Reverse triangle inequality now proves the result.

Corollary. If the true beta additionally satisfies all frozen corrected-dispersion Proposition (2) conditions (SW including coprimality exclusions, low norm height, roughness, H>=L^C_g and fixed W), then ||F-M||^2<<Q L^-K for fixed K. Choose eta_s,eta_a << L^(-K/2-C), and eta_r << X^-epsilon L^(-K/2-C) to preserve O(Q L^-K) for the approximate corrected square. In the pure norm-smooth case eta_r=0 no extra power-accuracy requirement is present. In the general case eta_r can be controlled by sufficiently fine power precision, but a log-only precision assertion for arbitrary orientation errors is not proved. Constants and the exponents depend on the actual fixed weight/seminorm and divisor bounds; this is not a numerical finite threshold. No claim that arbitrary recalibration preserves SW.

Concrete sufficient smooth calibration class: for a real smooth h_j on the fixed norm support with uniformly log-bounded derivatives and bounded absolute value, take s_j(x)=(1+i eta_s h_j(x))/(1-i eta_s h_j(x)). Then |s_j|=1 and (s_j-1)/eta_s=2i h_j/(1-i eta_s h_j), with bounded fixed derivative log powers since the denominator has modulus at least 1. This is an external complex phase calibration, not a native rotation primitive. It shows the condition is nonempty. Measured channels can be converted to unit phases by the prior two-channel inverse; its absolute channel errors alone do not imply the smoothness hypothesis.

## 3. Exact orientation obstruction and residual lower bound

For any radial admissible convolution, beta(b)=beta(conjugate(b)), by conjugating every ordered tuple. Any linear combination of such convolutions is likewise conjugation invariant. For a split prime pi and its conjugate with the same norm and nonzero equal weight (normalize to 1), set the actual relative errors to r(pi)=1, r(bar pi)=(3+4i)/5. Then the perturbation coefficients are 0 and (-2+4i)/5. No radial prime convolution or linear combination of radial convolutions can reproduce these two coefficients; even arbitrary common complex values cannot approximate them with maximum error less than half their distance, 1/sqrt(5). More generally, for every common norm-only calibration s, max(|r(pi)-s|,|r(bar pi)-s|)>=|r(pi)-r(bar pi)|/2. The bound is attained by the midpoint if arbitrary complex s is permitted, not necessarily a unit. Arbitrarily small nonzero obstruction follows by taking r(bar pi)=(1+it)/(1-it), t nonzero real tending to 0. This disproves universal preservation of the radial input class, not the analytic log-precision bound itself. The obstruction is a precise orientation residual; sign/amplitude must be retained rather than reinterpreted as mass.

## 4. Exact author checks

The following JS was executed three times with the same result. Six abstract prime labels include two conjugate pairs with equal norms 7 and 13. Norms 19 and 31 stand for individual fixed labels in this symbolic model (not an enumeration of all actual prime ideals). For each k=1,...,5, enumerate every ordered distinct tuple, with integer weights depending on position and norm; use Gaussian integer numerators over denominator 5^k, and compare both tuple-level and aggregated convolution identities. On the abstract involution the radial invariant is checked separately. These are algebraic toy-domain checks, not native BRC or estimates over the actual prime field. No floating-point phase computation. The obstruction is exact in Q(i).

```javascript
function verify(){
 const primes=[{id:0,n:7},{id:1,n:7},{id:2,n:13},{id:3,n:13},{id:4,n:19},{id:5,n:31}];
 const add=([a,b],[c,d])=>[a+c,b+d], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], neg=([a,b])=>[-a,-b], eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const D=5n, r=n=>n===7?[3n,4n]:n===13?[4n,-3n]:n===19?[5n,0n]:[0n,5n];
 const w=(j,p)=>BigInt(((j+2)*p.n)%11-5);
 let tuples=0,checks=0,groups=0;
 for(let k=1;k<=5;k++){
  let original=new Map(),perturbed=new Map(),terms=Array.from({length:k},()=>new Map());
  const inc=(m,key,v)=>m.set(key,add(m.get(key)||[0n,0n],v));
  function rec(t){if(t.length<k){for(const p of primes)if(!t.some(q=>p.id===q.id))rec([...t,p]);return;}
   tuples++;let key=t.map(p=>p.id).sort((a,b)=>a-b).join(","),base=t.reduce((v,p,j)=>v*w(j,p),1n),scale=D**BigInt(k);
   let left=t.reduce((v,p)=>mul(v,r(p.n)),[base,0n]); inc(original,key,[base*scale,0n]);inc(perturbed,key,left);
   let sum=[0n,0n];for(let j=0;j<k;j++){
    let a=t.reduce((v,p,i)=>mul(v,i<j?r(p.n):i===j?add(r(p.n),[-D,0n]):[D,0n]),[base,0n]);inc(terms[j],key,a);sum=add(sum,a);
   }
   if(!eq(add(left,[-base*scale,0n]),sum))throw Error("tuple");
   checks++;
  }
  rec([]);
  for(const [key,v] of perturbed){let rhs=terms.reduce((z,m)=>add(z,m.get(key)||[0n,0n]),[0n,0n]);if(!eq(add(v,neg(original.get(key))),rhs))throw Error("convolution");groups++;checks++;}
  for(const [key,v] of perturbed){
   let conj=key.split(",").map(Number).map(x=>x<4?x^1:x).sort((a,b)=>a-b).join(",");
   if(!eq(v,perturbed.get(conj)))throw Error("radial invariance");checks++;
  }
 }
 let gap=add([5n,0n],[-3n,-4n]);if(gap[0]**2n+gap[1]**2n!==20n)throw Error("orientation");checks++;
 return {tuples,groups,checks,failures:0,orientation_gap_squared:"4/5",min_common_approx_error_squared_lower_bound:"1/5"};
}
console.log(JSON.stringify(verify()));
```

Actual output:
```json
{
  "tuples": 1236,
  "groups": 62,
  "checks": 1361,
  "failures": 0,
  "orientation_gap_squared": "4/5",
  "min_common_approx_error_squared_lower_bound": "1/5"
}
```

## 5. Next question

Can the orientation-sensitive residual be handled with a log-power rather than X^epsilon loss using cubic character sums with prime weights in a controlled angular class? The frozen exceptional-character moment only states radial smooth norm factors, so an angular extension or a different estimate must be supplied and verified before claiming it. Alternatively quantify a low-rank separable calibration model whose residual has an independently certified L2 bound. No claim of proof of the frozen external first-moment theorem, native BRC computation, formal task completion or independent review.
