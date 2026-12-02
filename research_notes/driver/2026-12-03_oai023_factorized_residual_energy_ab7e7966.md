# OAI023: factorized residual-energy certificate and radial conditional projection

2026-12-03 (Asia/Taipei). Mother MP-OAI023-CUBIC-GAUSS. Author EM-DVR-DEBB5E, own SID MCP-9b4714dc46b948afa4875a86c89c713c, Activity RA-F4BCAF5C06964965C91555CF. Informed PORTABLE mathematical extension, AUTHOR_PROVED / CONDITIONAL_ON_FROZEN_ANALYTIC_ESTIMATES / EXACT_TOY_DOMAIN_CHECK / NOT_REVIEWED. No formal Task/CLAIM/Result/Review; no assertion of wider literature novelty or native BRC interpretation. Keep signed complex phases distinct from mass.

## Inputs and allocation

- Immediate source and contribution: EM-DIRECT-780BBE, enterprise-math@b096bfa1489623c32c4e55d27b072eb1aac0c6f4:research_notes/portable_direct/2026-12-02_r6_oai023_smooth_calibration_dispersion_c396895b.md (blob 23ecc82505d77ee66f434a1ed3bfc8a3a8d20445), sections 1–3. That work proves a hybrid estimate with pointwise residual eta_r, and explains why general orientation-sensitive coefficients need not remain radial admissible convolutions. This note replaces the pointwise term with a computable mean-square certificate, admits nonunit smooth calibrations, and establishes an exact orientation floor at the ordered-tuple level. It does not claim the arbitrary orientation large sieve has no small-power loss.
- Previous oriented phase source: enterprise-math@1bc31b2a31c10d83da8817f4d14a4b85277d5ec2:research_notes/portable_direct/OAI023_ORIENTED_CUBIC_GAUSS_EXACT_RESIDUAL_20261201.md (blob 2876fa4481eb29cc7c7273df36a30f2232becc8a), read for conjugate/phase convention.
- Frozen external estimates read directly at openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a: preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex (blob 3d31d5791ef3cf55c9608066997f9dc6c6bb861a, theorem thm:cls, both variables squarefree); dispersion.tex (blob 033c7021b8bf7ef3d22253e1e8dabf237f177a04, Proposition prop:dispersion (1),(2)); dual.tex (blob 8dcddce96894146ca745b8227c922c34f5990dcf, admissible prime convolution definition). Used at stated scope, not independently reproved.
- Budget reserve 8248c9dbe33884bf40f1cf1d4584fdcd309736da and start 913a96b49e1a537a2a02f1e2f7e21f6900858917, full immutable ledger readback; platform run ab7e7966-5180-8331-a2e0-bae32edf8620; lowest score 2, 74 portable candidate mothers, A3/A4 reserved formal route not a candidate, no lower service group deferred. Own recovery found no unresolved recent own protected write; previous queue receipt dvr-queue-ab58719a showed Shor, JT2 and CFD HANDOFF_READY and no claim. Current queue request dvr-queue-ab7e7966 submitted as READ, not dispatch or CLAIM.

## 1. Exact factorized energy, no product enumeration

Keep AB ~ X, X^0.32 <= B << X^0.5, H=B^2/A >> 1, Q=A^(2/3)B^(5/3), L=log X. Let beta(b)=mu^2(b) sum_{pi_1 ... pi_k=b} prod_j w_j(Npi_j/F_j), k<=k0 fixed, prod F_j ~ B. All supports and norm smoothness as in the frozen admissible convolution. All primes primary, exact reciprocity factors unchanged, true Gauss phases unit. Set actual relative prime phases r(pi) with |r|=1. Allow a common norm-only calibration s_j on each dyad, consistent on overlap, |s_j|<=1. Write R(t)=prod_j r(pi_j), S(t)=prod_j s_j(pi_j) and w(t)=prod_j w_j(Npi_j/F_j). Let E(s) denote the unrestricted ordered-tuple energy sum_t |w(t)|^2 |R(t)-S(t)|^2, allowing repetitions in this auxiliary sum only.

For each position define finite prime sums
    M_j = sum_pi |w_j|^2,
    V_j = sum_pi |w_j|^2 |s_j|^2,
    C_j = sum_pi |w_j|^2 r(pi) conjugate(s_j(pi)).
Then exactly
    E(s) = prod_j M_j + prod_j V_j - 2 Re(prod_j C_j).          (1)
Proof: expand the square, use |r|=1, and factor the independent position sums. This is a finite algebraic identity, requiring only per-dyad prime observations (three sums each), not enumeration of products of primes. Cancellation in (1) may require exact or certified interval arithmetic for numerical evaluation; this note does not claim a floating-point relative-error bound.

For the actual squarefree b, define c_b=beta(b)(prod_{pi|b}r(pi)-prod_{pi|b}s(pi)). For a fixed b there are at most k! ordered representations by primary primes (unique factorization of ideals). Cauchy–Schwarz on the signed/complex weighted tuple contributions gives
    sum_b |c_b|^2 <= k! sum_{squarefree tuples} |w(t)|^2 |R(t)-S(t)|^2 <= k! E(s).        (2)
The restriction drops nonnegative terms; no assumption of cancellation or radial symmetry is used for (2). If multiplicities are known, k! can be replaced by their maximum. The energy is an upper bound on the actual aggregated coefficient energy, NOT its exact value or lower bound.

## 2. Conditional dispersion bound with a measurable residual

Define F, Fhat, M, Mhat and the squarefree norm as in the immediate source. Define F_s by replacing the b-side true phase by G(b) prod s(pi) only. Let s_j and d_j=(s_j-1)/eta_s have uniformly log-power bounded fixed derivatives on their fixed scaled norm supports, for eta_s>0; when eta_s=0 require s=1. Unit magnitude of s_j is unnecessary: the exact product telescoping identity used in the prior proof stays in the frozen convolution class for disk-valued s_j with these same smoothness bounds. Splitting real/imaginary weight factors into a fixed number of summands if necessary gives the same estimate
    ||F_s-F|| << eta_s sqrt(Q) L^C.

The residual Fhat-F_s has coefficients c_b (times unit factors G(b)(Nb)^(iu)), squarefree b. Reciprocity and the frozen cubic large sieve imply, for every epsilon>0 (rescale the epsilon in the squared estimate),
    ||Fhat-F_s|| <<_epsilon X^epsilon (A+B+(AB)^(2/3))^(1/2) sqrt(k! E(s))
                       <<_epsilon sqrt(Q) X^epsilon sqrt(k! E(s)/B).
Here A <= const*(AB)^(2/3) follows from H>>1 and B <= const*X^(1/2) gives B <= const*(AB)^(2/3). The norm retains the squarefree a factor; this is NOT an unrestricted positive-square estimate. With the prior a-side sup phase error eta_a and |u| <= L^C_u, its model estimate ||Mhat-M|| << eta_a sqrt(Q)L^C remains valid. Reverse triangle inequality gives
    | ||Fhat-Mhat|| - ||F-M|| |
       <<_epsilon sqrt(Q) [ (eta_s+eta_a)L^C + X^epsilon sqrt(k! E(s)/B) ].       (3)
For arbitrary fixed finite sums of admissible convolutions use the sum of their separate residual bounds, not a fictitious independence of the summands. The true corrected-square estimate still needs all original SW/roughness/gap hypotheses. No SW assumption for the perturbed coefficients is inferred.

A coarser certificate from single-prime residual squares E_j=sum |w_j|^2 |r-s|^2 is
    sqrt(E(s)) <= sum_j sqrt(E_j prod_{i!=j}M_i).                 (4)
Proof: telescope the product, use |r|=1, |s|<=1, then Minkowski in the unrestricted tuple weighted l2 space. Formula (1) is exact and can be tighter; (4) avoids subtraction of large nearly equal terms. Both handle sparse catastrophic error, unlike a uniform sup tolerance.

Corollary (sparse corruption): for any fixed delta>0, if M_j << F_j L^C and E_j << F_j X^(-2 delta) L^C, then E(s)/B << X^(-2 delta)L^C (k bounded). This holds, for example, when a bounded residual is confined in every dyad to O(F_j X^(-2 delta)) labels and the weights are log-bounded. Choosing epsilon<delta makes the residual power-small, even when individual errors are order 1. If the true corrected-square is O(Q L^-K), eta_s and eta_a are sufficiently log-small, and this sparse hypothesis holds, the approximate corrected-square is still O(Q L^-K). The arbitrary dense log-precision case is not solved.

## 3. Exact orientation floor; nonunit calibrations can be optimal

On the prime labels of a given norm n, define m(n)=average of r(pi) over these labels (one or two in this field on the primary prime support; radial weights are equal on the whole norm orbit). This is the norm-only conditional mean, |m|<=1. The weighted measure on unrestricted ordered tuples is the product of the individual |w_j|^2 measures. Conditional on the vector of norms, the mean of R(t) is prod_j m(n_j). Therefore for any radial calibration S(t) as above, with P_j=sum_pi |w_j|^2 |m(Npi)|^2, the exact orthogonal decomposition is
    E(s) = [prod_j M_j - prod_j P_j] + sum_t |w(t)|^2 |prod_j m(n_j)-S(t)|^2.       (5)
Proof: on each norm fibre the residual R-prod m has zero sum with the constant weight, so the cross term vanishes; its variance is the unit second moment minus |prod m|^2. This proves the first bracket is the minimum among ALL norm-vector-only approximants on unrestricted tuples, attained by the separable product of conditional means. This is not a lower bound on squarefree aggregated b-energy, nor proof that m is smooth. Squarefree restriction can couple orientations at equal norms; independent fibres are used only for the unrestricted certificate.

For a two-label orbit r1,r2 of unit length, the normalized disk optimal squared RMS is 1-|m|^2=|r1-r2|^2/4. With unit calibration, the minimum squared RMS is 2(1-|m|), attained at m/|m| if m nonzero (arbitrary unit if m=0). The unit penalty is 2/(1+|m|) when the disk error is nonzero, hence lies in (1,2]. The disk midpoint is also the unconstrained minimax center; for unit minimax the same squared value 2(1-|m|) is achieved by normalized midpoint, or by a perpendicular unit when m=0. Proof: average squared error on the unit circle is 2-2 Re(m conjugate(s)); midpoint direction maximizes that inner product and equalizes the two errors. In conjugation-preserving observations m is real, generally not unit, so allowing nonunit calibration removes an artificial restriction on the smooth component. The conditional mean can be used in (3) only when its smooth admissibility is actually verified, or a smooth approximation s with the second term of (5) certified is available. No new angular character estimate is inferred.

## 4. Exact finite cross-check

Independent code below uses six abstract prime labels, with two norm-pairs and two singleton labels, unit Gaussian rational phases with denominator 10 and signed radial integer weights. It exhausts every ordered tuple (repetitions allowed) for k=1..5 and three calibration models: exact conditional mean, arbitrary disk calibration and identity. It tests (1), (2), (5), the squarefree inequality, and conditional-mean equality in exact integers after clearing common denominators. These are abstract algebraic checks, not a numerical cubic Gauss sum or native BRC computation. General claims follow from the proofs.

```javascript
function verify(){
 const D=10n, D2=D*D, ns=[7,7,13,13,19,31];
 const add=([a,b],[c,d])=>[a+c,b+d], sub=([a,b],[c,d])=>[a-c,b-d], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], conj=([a,b])=>[a,-b], scale=([a,b],c)=>[a*c,b*c], n2=([a,b])=>a*a+b*b;
 const rs=[[10n,0n],[6n,8n],[-6n,8n],[0n,-10n],[8n,-6n],[-10n,0n]];
 const ms=rs.map((r,i)=>i<4?scale(add(r,rs[i^1]),1n).map(x=>x/2n):r);
 const ss=[ms,[[8n,0n],[8n,0n],[0n,0n],[0n,0n],[6n,8n],[-8n,0n]],ns.map(()=>[10n,0n])];
 const w=(j,i)=>BigInt(((j+2)*ns[i])%11-5);
 let tuples=0, squarefree=0, groups=0,checks=0;
 const ok=(q,s)=>{checks++;if(!q)throw Error(s)};
 const fact=k=>{let f=1n;for(let j=2;j<=k;j++)f*=BigInt(j);return f;};
 for(const s of ss)for(let k=1;k<=5;k++){
  let M=1n,S=1n,C=[1n,0n],P=1n;
  for(let j=0;j<k;j++){
   let m=0n,ssum=0n,c=[0n,0n],pm=0n;
   for(let i=0;i<ns.length;i++){const a=w(j,i)**2n;m+=a*D2;ssum+=a*n2(s[i]);c=add(c,scale(mul(rs[i],conj(s[i])),a));pm+=a*n2(ms[i]);}
   M*=m;S*=ssum;C=mul(C,c);P*=pm;
  }
  const bound=M+S-2n*C[0];let all=0n, sf=0n, orient=0n, mismatch=0n;const agg=new Map();
  function rec(t,weight,R,V,U){
   if(t.length<k){for(let i=0;i<ns.length;i++)rec([...t,i],weight*w(t.length,i),mul(R,rs[i]),mul(V,s[i]),mul(U,ms[i]));return;}
   tuples++;const d=scale(sub(R,V),weight);all+=n2(d);orient+=n2(scale(sub(R,U),weight));mismatch+=n2(scale(sub(U,V),weight));
   if(new Set(t).size===k){squarefree++;sf+=n2(d);const key=t.slice().sort((a,b)=>a-b).join(",");agg.set(key,add(agg.get(key)||[0n,0n],d));}
  }
  rec([],1n,[1n,0n],[1n,0n],[1n,0n]);let a=0n;
  for(const v of agg.values()){groups++;a+=n2(v)}
  ok(all===bound,"factorized energy");ok(orient===M-P,"orientation floor");ok(all===orient+mismatch,"orthogonal decomposition");ok(sf<=all,"squarefree restriction");ok(a<=fact(k)*sf,"tuple aggregation");if(s===ms)ok(mismatch===0n,"conditional mean");
 }
 return {tuples,squarefree,groups,checks,failures:0};
}
console.log(JSON.stringify(verify()));
```

Actual first run: {"tuples":27990,"squarefree":3708,"groups":186,"checks":80,"failures":0}.

## 5. Preserved open frontier

To remove X^epsilon for arbitrary dense orientation residuals requires a new analytic bound or genuinely admissible angular expansion; neither is supplied here. A concrete next unit is to certify a smooth approximation of m together with its weighted residual energy and test the two exceptional configurations under a fixed finite angular-mode class. The new formula permits deciding in advance whether sparse or measured errors already satisfy (3) without a new analytic estimate. No claim of mathematical acceptance or formal Task completion.
