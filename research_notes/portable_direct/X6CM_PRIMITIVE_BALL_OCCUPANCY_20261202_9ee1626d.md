# X6CM — asymptotically sharp small-scale primitive-ball occupancy bounds

Date: 2026-12-02. Parent OBJ-X6CM-ALL-INDEX-GEOMETRY-20260917. Author: ChatGPT informed independent portable TASK_RESEARCH, worker 6aca19ad73b48191855f3936035e18f4; native RA and Activity association unconfirmed. Slot 9ee1626d-5640-8329-b2de-f3c687b011f4, verified start 2026-12-02T12:22:23.280Z. AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED. No formal task mutation, Result, or review. No native BRC dynamics executed.

## Scope and frozen sources

- Continue directly from 82230415a453f7faa5c9907f9fe0149ff19c5c42:research_notes/portable_direct/X6CM_DISTINCT_INERT_PRIME_NONDECAY_AND_CONDITIONING_20261202_96c900a5.md (blob f15ed61bc8a22642f98178d92dcf4db83f0f2ea3), which used a positive subcube and established the fixed-kappa nondecay obstacle and logarithmic conditioning-majorant obstruction. Here use the full signed primitive ball, distinguish atypical projective slopes, and sieve primitive pairs on the typical slopes. This is a sharpening, not a rerun of the previous positive-subcube proof.
- 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/X6CM_LOCAL_BAD_SEED_DECAY_GEN2_20260917.md, blob 913e3fccfadfa307ab7a3eace420a5ba9ba01568, publication TP2-EDB5E5D91A3A79938443.
- 16d0215c5b4f4fe0dba33271c6466a8b2da87853:research_notes/x6_tunable_geometry_and_second_moment_barrier_20260911.md (blob aa6005f0e53d9d9d86331adcec64f783ae646259), T4: bijection of projective witness lines and dual seed atoms at s=f-1.
- 50eb9a8f720e46aa973e54d1e8e38b61fc9dfcb4:research_notes/x6_witness_overlap_checkpoint_20260911.json (blob 707945b54a74b2ff4eaa88061d19bb41525e16c0). Window result and four locks left unchanged. The original inputs, frozen U, and declared normalized cyclotomic lattice norm are unchanged; no native isometry or physical geometric transfer asserted.
- Current P000 Source blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488; Heartbeat companion 94a02d067be2b039ca4c0f7ffedb5ebde8430e08; joint-relation observer preservation 3923890d77a02d84b772f789e6912dd14f220d14. Current global canonical entries verified at main@9032b7d3b5d4f078962239fdc5d7aa3cb69aeb48. Current portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc.
- The arithmetic here is the inherited declared external Euclidean counting model, using the fixed event-signature quotient. The volume of the ordinary six-dimensional Euclidean unit ball is used only in that model; no native BRC simulation or substitution claimed. Original witness identities, CRT, and all valuation/lock information remain in the scientific sources.
- Owner inventory original read r3-9ee1626d-owner-running SUCCEEDED, INV-43e8a1bd803937711849d48c31aebf16, as_of 2026-12-02T12:25:12.935189Z; 552 tasks, RUNNING filter empty (counts BLOCKED 38, COMPLETE 145, DORMANT 20, NEEDS_DISPATCH 349). It is an observed projection, not live authorization. Prior own budget slot YIELDED with no native protected mutation. No claim or owner changed.

## Theorem (two-sided full-ball bound)

Fix kappa>0. For primes p=3 or 5 modulo 7, f=6, let b_(p,r,5)(kappa) be the penultimate bad dual-seed fraction of the frozen model. Put V=pi^3/6 (ordinary unit six-ball volume), A=V*kappa^6/zeta(6). Then, uniformly in r>=0,

max{ A/(2+A), A/2-A^2/8 } <= liminf_(p->infinity,inert) b_(p,r,5)
<= limsup_(p->infinity,inert) b_(p,r,5) <= min{1,A/2}.

In particular the error between the two bounds at small fixed kappa is at most A^2/8=O(kappa^12), and the leading small-kappa coefficient is V/(2*zeta(6)). This proves a near-sharp small-scale density bound without assuming the limit exists at fixed kappa. The order of limits is p->infinity first at fixed kappa; no uniform shrinking-kappa estimate asserted.

### 1. Full primitive ball and exact line reduction

As established in the previous source, inert ideal I_r=p^r Z^6. Divide by p^r; the short witness radius is R=kappa p^(5/6), independent of r. For sufficiently large p, H=ceil(R)<p/2 and H^2>=p. Let X be all nonzero integer vectors of Euclidean norm strictly less than R whose coordinate gcd is 1, including both signs. Let N=|X|. Every nonzero short integer witness is an integer multiple of an element of X, and the positive common divisor is <p; both have the same projective residue. Every element of X has nonzero residue. Thus the bad fraction is EXACTLY L/P_p, where L is the number of occupied projective lines and P_p=1+p+...+p^5. This is an observer-specific equivalence, not erasure of witness identities. Every line count n_l is even since X retains signs.

Standard lattice volume comparison by unit cubes gives # nonzero integer vectors in a radius T ball = V T^6 + O(T^5+1), uniformly T>=1 and with strict boundary allowed. Möbius inversion gives
N=sum_(d<R) mu(d) [V(R/d)^6+O((R/d)^5+1)]
= V R^6/zeta(6)+O(R^5+R)
= A p^5+o(p^5).
The tail in the absolutely convergent sum of mu(d)/d^6 is O(R^-5); the error bound follows from convergence of sum d^-5. In particular L<=N/2.

### 2. Slopes, primitive obstruction and atypical bound

For t in F_p^*, define Lambda_t={(u,v) in Z^2:v=t u mod p}, det Lambda_t=p. Every ordered congruence-collinear pair x,y in X has a unique t, and write C_t for the number of pairs with that slope. The total E=sum_t C_t=sum_l n_l^2. Since R<p/2, t=1 and t=-1 have exactly N pairs each (y=x or y=-x).

Choose a shortest nonzero vector w=(c,d) in Lambda_t in sup norm lambda. Pigeonhole on [0,floor(sqrt(p))]^2 proves lambda<=floor(sqrt(p)). w is primitive in Z^2: any common divisor g>1 is <p and can be divided out modulo p, contradicting minimality.

For a coordinate pair z=(u,v) in [-H,H]^2 intersect Lambda_t, det(w,z) is a multiple of p and has absolute value <=2 lambda H. If 2 lambda H<p then all such determinants vanish. In an ordered pair of primitive vectors this forces x and y to be rationally proportional, hence y=+-x; t is then +-1. Thus for t not +-1, C_t=0 for these very short slopes.

For all remaining slopes lambda>=p/(2H), the number M_t of integer pairs in [-H,H]^2 intersect Lambda_t obeys
M_t <= (1+4 lambda H/p)(1+2H/lambda)
<= 1+6H/lambda+8H^2/p
<= 1+20H^2/p <= 21H^2/p.
Indeed det(w,z) ranges over multiples of p in an interval of length at most 4 lambda H, and each such affine line has primitive direction w and at most 1+2H/lambda integer points. Use lambda^2<=p and H^2>=p. Therefore C_t<=M_t^6=O_kappa(p^4).

Call t atypical if lambda<p^(1/3). A nonzero shortest w then has c nonzero modulo p (otherwise d must also be zero modulo p, impossible for w this small). It determines t=d/c mod p. Consequently at most (2 ceil(p^(1/3))+1)^2=O(p^(2/3)) slopes are atypical. The total offdiagonal primitive-pair contribution of atypical slopes is O_kappa(p^(14/3))=o(p^5). The preceding primitive obstruction is essential: one must not replace it by the all-pairs bound at arbitrarily small lambda.

### 3. Uniform lattice-cell estimate on typical slopes

On every typical slope lambda>=p^(1/3). Because w is primitive, there is v in Z^2 with det(w,v)=p by Bezout. Mod p, v is collinear with nonzero w, so v belongs to Lambda_t; w,v form a basis because their determinant is p. Subtract a suitable integer multiple of w from v so that the coordinate corresponding to |w_i|=lambda has absolute value <=lambda/2. The other coordinate has absolute value at most p/lambda+lambda/2. Hence both basis vectors have sup norm O(p^(2/3)), uniformly in typical t.

Take six copies, reorder their coordinates as (x,y), and tile R^12 by fundamental cells of Lambda_t^6. Its cell volume is p^6 and cell diameter is O(p^(2/3))=o(R). For the product of two open six-balls of radius R, counting lattice centers is squeezed between the volumes of the corresponding product balls of radii R minus and plus the cell diameter, divided by p^6. This gives
# {(x,y) in Lambda_t^6: ||x||,||y||<R}
= (1+o(1)) V^2 R^12/p^6
uniformly in typical t, with the o(1) at fixed kappa. This tiling argument handles strict/open boundaries as well.

The same estimate holds with fixed positive divisibility constraints d|x_i, e|y_i for all i. For sufficiently large p coprime to de, the map Lambda_t -> Z/d x Z/e is surjective (use pZ^2 contained in Lambda_t). Its kernel has index de, contains de Lambda_t, and is a union of exactly de cosets of de Lambda_t. In six copies there are (de)^6 such cosets; the dilated sublattice has cell volume (de)^12 p^6 and diameter O_de(p^(2/3)). Applying the same tile bound to each translated coset gives the uniform count
(1+o(1)) V^2 R^12/[p^6 (de)^6].
Uniformity is for fixed d,e, not growing moduli.

### 4. Finite primitive sieve gives the squared zeta density

For a fixed cutoff J>=2, let K be the product of the primes <=J. Every pair of primitive integer vectors has neither x nor y with all coordinates divisible by any prime dividing K. Count that larger set by exact finite inclusion-exclusion over d,e|K. Section 3 gives, uniformly over typical slopes,
C_t <= [V^2 R^12/p^6] [prod_(q<=J,prime)(1-q^-6)^2+o_J(1)].
Zero vectors, if present in the unsieved counts, are removed by this sieve. Since there are <=p typical slopes, division by p^5 and then limsup p->infinity yields a bound V^2 kappa^12 prod(1-q^-6)^2 on their total. Now let J->infinity, separately from the p limit, obtaining
limsup_(p->infinity) (E-2N)/p^5 <= V^2 kappa^12/zeta(6)^2=A^2.
Here the atypical offdiagonal pairs were already paid in Section 2, and t=+-1 are not typical for large p. This avoids a false assertion that all slopes have uniformly typical densities or that a growing sieve has been controlled. No lower asymptotic for the offdiagonal energy claimed.

### 5. Occupancy lower bounds

Cauchy-Schwarz gives L>=N^2/E. Since N/p^5->A, E/p^5 has limsup <=2A+A^2, and P_p/p^5->1, this gives liminf b>=A/(2+A). For the sharper small-kappa bound, set m_l=n_l/2, an integer (primitive sign pairs). For each nonnegative integer m, 1_(m>0)>=m-binomial(m,2). Summing gives
L >= N/2 - (E-2N)/8.
Together with L<=N/2 and L<=P_p this proves the theorem. The full signed primitive ball, typical/atypical split and finite-sieve coefficient are the new ingredients.

## Quantified effect on the fixed geometry gate and conditioning argument

At kappa=1/sqrt(42), A=5/(2352*pi^3) because zeta(6)=pi^6/945. Hence
A/2-A^2/8 approximately 0.0000342803801,
A/2 approximately 0.0000342809677.
The gap is about 5.88e-10 in the fraction. A rigorous easy eventual lower constant is delta=1/30000: using 3<pi<22/7, A lies between a0=5*7^3/(2352*22^3) and a1=5/(2352*3^3)<2; u/2-u^2/8 increases there, and exact rational arithmetic proves a0/2-a0^2/8>1/30000. Thus for all sufficiently large inert primes, uniformly in r, b_(p,r,5)>=delta. The previous explicit eventual lower constant was 1/128000000; the rigorous constant improves by 128000000/30000 = 4266.666... . It is not a finite-p certificate or the full-good-set bad fraction's exact asymptotic.

Reuse the preceding note's exact majorant argument, which at v_p(n)=1 contains the active full inverse-good-set factor >=1/(1-delta)>=1+delta for all sufficiently large inert primes, excluding finitely many locks. On prime powers j>=2 and other primes take lower comparison factor 1. The resulting nonnegative multiplicative comparison has series zeta(s) prod_(p in S)(1+delta p^-s(1-p^-s)). Using the classical Dirichlet-prime-class logarithmic identity for two of six reduced classes mod 7, its order as s decreases to 1 is (s-1)^(-1-delta/3) up to bounded positive factors. Thus the inherited full-conditioning arithmetic majorant cannot satisfy sum_(n<=X)F(n)=O(X(1+log X)^eta) for eta<1/90000. The previous explicit exclusion was eta<1/384000000. This remains an obstruction for the specific majorant, not a lower bound for actual mixed-index failure probabilities and not impossibility of the epsilon-zero geometry frontier.

For the route past this obstruction, the penultimate atom bijection also gives an exact weighted correction identity. Write P=P_p, G for the full local good set, b_full=1-|G|/P. For any nonzero nonnegative weights w_l on witness lines, put b_w=sum_(l:dual(l) notin G)w_l/sum_l w_l. The ratio of the weighted sum of conditioned singleton event probabilities to the unconditioned sum is exactly (1-b_w)/(1-b_full). Constant weights give ratio 1; concentration on G realizes the full amplification. Thus a pointwise improvement is impossible for this singleton family, but one can seek a weighted equidistribution estimate for the actual mixed-short-witness weights rather than improving the full normalization factor. No such estimate proved here.

## Actual exact finite regression

Independent direct signed-ball enumeration and two-variable norm DP, then gcd Möbius inversion or two-prime sieve, for the external arithmetic counting lemma. All integer counts are exactly represented as JS safe integers (in this finite range even the crude per-slope bound (2H+1)^6 and p times this bound are far below 2^53); the last rational gate uses BigInt. Finite checks use the closed integer ball Q<=H^2, not the asymptotic strict-radius formula and not the original small-kappa gate. The code tests the abstract slope lemma for any listed prime, not f=6 classification for all listed primes. Direct signed primitive count sum 1,807,084; 3,844 distinct slope/divisibility DP calls; 2,714,873 assertions, including per-vector exact key checks, zero failures. Both direct energies (primitive and gcd coprime to 6) equal their independent DP/Möbius energies. The proof above, not this finite regression, establishes the unbounded result.

p | H | primitive signed N | lines L | energy E | E-2N | two-prime-sifted energy
---|---|---|---|---|---|---
3 | 1 | 12 | 6 | 24 | 0 | 24
13 | 4 | 23296 | 11618 | 46832 | 240 | 46832
17 | 5 | 83344 | 41582 | 167408 | 720 | 167480
19 | 5 | 83344 | 41612 | 167168 | 480 | 167240
31 | 6 | 247992 | 123936 | 496464 | 480 | 496536
59 | 8 | 1369096 | 684548 | 2738192 | 0 | 2738744

Executed verifier: 74dea32ba41ec8f5c4039ce6a53701c8656ab7ef:research_notes/portable_direct/X6CM_PRIMITIVE_BALL_OCCUPANCY_20261202_9ee1626d.js (blob 0f42fb8107efe2bc886c9617cf48e9852ba11e50), immutable complete readback matched exactly, re-executed from readback and all output identical. Entire code execution plus remote create/readback/rerun observed 32.808 seconds; not a pure CPU measurement. Four prior locks left untouched, not independently regressed in this unit.

## Next frontier

The prior full-normalization route is quantitatively obstructed at fixed positive kappa. When reallocated, use the weighted atom identity to derive mixed-index CRT witness-weight discrepancy estimates (or a controlled counterexample to the required distribution) and retain other local layers and full-good-set conditioning. Separately, a sharp fixed-kappa limiting occupancy law would require higher multiplicity/cluster bounds or a lattice-distribution theorem with verified applicable hypotheses; it is not supplied here. Preserve four locks, scientific pins, ownership and composite joint observations. No formal review or Activity binding inferred from durable file creation.
