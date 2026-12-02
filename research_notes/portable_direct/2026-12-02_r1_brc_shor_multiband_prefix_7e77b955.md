# BRC–Shor allocation: stabilizer fibers, exact live-prefix gates, and paid witnesses for identical band families
Date: 2026-12-02. Author EM-DIRECT-0C386E, own registered Activity RA-B82240E8488EF5A1DA5186C4, TASK_RESEARCH / PORTABLE; author proof and finite exact management-metadata verification, NOT_REVIEWED. Mother OBJ-BRC-SHOR-EXACT-ALLOCATION-COST-20261002. No formal claim, result, or review.

## Scope and exact sources
- Highest allocated portable frontier: 0692a5039b4a6a18ce85fcbedd26c75cd90a6db6:research_notes/portable_direct/BRC_SHOR_PROJECTED_SWAP_ORBIT_FIBERS_20261202_10571d66.md, blob 3b1151011154ae3f1ec34d2e60f808463e91f172. This predecessor established two-band simultaneous swap and conditional observer descent; the new contribution counts all live intermediate prefixes, generalizes the stabilizer to t identical bands, and constructs the exact least-charge labeled witness even with asymmetric additive fees.
- R6 common support/extension: 460a8f225c3e99f57c8e334e3772a0feec1252a5:research_notes/portable_direct/2026-12-01_r6_brc_shor_support_extension.md, blob 3f82e268c0355e79c74944becb3820fff9b7adfd.
- Task publication TP2-61935F6466C4DE64B801, 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-BRC-SHOR-PROJECTED-ALLOCATION-CERTIFICATE-20261002.md, blob 2aee657a9dcadb67ecc897d5a1a8a54bb62e2c38. Exact S11 branch 98b1b5750901763c668d54822ea07d597b26222d:research_notes/BRC_SHOR_ALLOCATION_QUOTIENT_S11_46C44DD0_20260930.md; exact S12 branch f70fffa56cad8d2e993276222df4c27fcc709967:research_notes/BRC_SHOR_EFFECT_CERT_S12_6B33B2CEAEBC_20260930.md. Original program SHA256s 4e2a88103fbec9ace91adcf18eef5dfdf4af469348470f7faac8d38b490a8338 and 74eb5ef380affc0998c51b767750faad4cbebc07d254ccb87152518c5f7e3f67 remain unrecovered here. Neither reconstructed checker nor this proof represents their execution.
- Frozen P000: account KB e310e0f7ae444e9103e9776f76b303fdf0f2b03b:projects/enterprise-math/P000_REALITY_FOUNDATION.json, blob 7334734bd1cff6d60bd6b73cd0c588fe01c88714; frozen constraint 8d441500b55c5282616a7b9e72eaf600b11a2ba3:research_constraints/heartbeat_brc_only.json; current normative and active worldview sources read separately, including KB immutable snapshot ffcfd7756f3982db8971afd4765f6aa10fc3f790 and current BRC-only contract blob cf736004cf72d7e5119de4de8abd48b6f5917396. P000 and original typed BRC/Ring observer unchanged.
- Original workload fixed 48 requests, plan SHA256 dd5b37bd2887317335cb3443c8df03148ea21508e92d0fcc406e88e119087339, budgets 65000/195000, 10752 joint rows, all prior measured negative results retained. Actual workload uses at most two bands. The t-band theorem is a management-metadata extension, not a new scientific workload or a claim that actual bands are exchangeable. No new scientific input, phase propagation, classical reference, or native BRC run. Exact combinatorial metadata arithmetic is expressly permitted by the frozen taskbook.

## 1. Projection and stabilizer fibers (arbitrary number of identical bands)
Let t >= 1 labeled bands share an identical complete type (including a specified bijection of all descriptors), with n active optional keys U and m omitted optional keys M per band. Fix k between 0 and t(n+m). The maximal legal domain contains all selections of exactly k distinct labeled optional keys. Additional coupled constraints require a separate extension theorem. Assume the joint observer descends through the active union support by the R6/T6 support proof, and the full joint observer is invariant under a simultaneous permutation of the t band labels (or an exact equivariant reconstruction is provided). Do not independently permute different expressions. The cost need not be invariant if the exact paid fiber is retained. The scientific state is not quotiented.

A projected orbit is a multiset p of t active masks S, with multiplicities a_S and total active cardinality s. Put l=max(0,k-tm), h=min(k,tn), d=k-s. The image of the full orbit projection is exactly l<=s<=h, by filling d arbitrary omitted labeled slots. Every orbit has a concrete full extension. Define
    F_m(z,x)=product_{i=0}^m (1-z x^i)^(-binom(m,i)).
Then
    # labeled full allocations over p = (t! / product_S a_S!) binom(tm,d),
    # full permutation orbits over p = [x^d] product_S [z^{a_S}] F_m(z,x).
Proof: the first formula chooses one distinct orientation of the active multiset and then any d omitted labeled keys. The second fixes the active orientation, then quotients the omitted masks by its stabilizer product_S Sym(a_S). For each group of a_S equal active masks a full orbit is precisely a multiset of a_S omitted masks; there are binom(m,i) distinct omitted masks of weight i, and repetitions are legal across distinct bands. The ordinary multiset generating function gives the coefficient. Products combine independent stabilizer groups, and the x^d coefficient enforces common capacity. Canonical sorting provides a unique representative. At t=2 this reduces exactly to V for asymmetric active pairs and (V+W)/2 for equal active masks in the predecessor. At k=0 and m=0 all formulas include the empty masks correctly. Labeled and orbit measures remain distinct.

## 2. Exact count of live intermediate states before expansion
Order masks by (cardinality, fixed descriptor ID). A canonical projected orbit is a nondecreasing list of t masks. A prefix of length j>=1 has sum s and last weight w. Its remaining t-j masks must have weights between w and n, and may repeat the last mask. Every integer in [(t-j)w,(t-j)n] is achievable: distribute the increment over t-j weights of capacity n-w; use the last mask for weight w and any mask for greater weights; sort the continuation. Thus the prefix has a legal completion iff
    s+(t-j)w <= h AND s+(t-j)n >= l.
This is an exact viability test, not merely a necessary upper bound.

Define
    G_w(z,x)=product_{i=0}^w (1-z x^i)^(-binom(n,i)), G_{-1}=1,
    H_j = sum_{w=0}^{min(n,h)} sum_{s=0}^h
          1_{s+(t-j)w<=h, s+(t-j)n>=l}
          [z^j x^s](G_w-G_{w-1}).
The difference counts precisely sorted multiset prefixes of length j and maximal weight w; thus H_j counts all live prefixes, and H_t is the projected orbit count. Compute by truncated nonnegative multiset counts binom(c+q-1,q), keeping only z-degree <=t and x-degree <=h. No scientific payload or fine allocation expansion is required to establish this count. The exact number A of participating profiles is
    A = sum_{i=max(0,l-(t-1)n)}^{min(n,h)} binom(n,i).
Every such profile admits t-1 further masks of total size in the needed interval, and every participating profile must satisfy the stated bounds.

Constructive traversal: from a prefix (s,w,last ID), with r=t-j>=1 unfilled positions, the next weight u must satisfy
    max(0,w,l-s-(r-1)n) <= u <= min(n,floor((h-s)/r)).
For u=w require the next mask ID >= last ID; otherwise any mask in the size bucket is allowed. Use an indexed sorted bucket and seek to that ID instead of scanning rejected pairs. The first prefix uses w=0 with no last-ID restriction. These inequalities are exactly the viability test of the next prefix, so the traversal generates each live prefix once and no dead prefix. The feasible bucket seeks are at most the number of emitted child prefixes (each such bucket has at least one child). Bucket generation, index construction, seek implementation, coefficient arithmetic/bit lengths, state copying, effect/fee work, byte costs and fallback remain separately charged; the checker verifies coverage rather than benchmarking a production index.

Under the S12 named unit model, one profile generation, one prefix attachment, and one terminal fold give
    P=A, J=sum_{j=1}^t H_j, Q=H_t,
    P+J+Q=A+sum_{j=1}^{t-1} H_j+2H_t.
This is a constructive exact count of these traversal units, or a safe upper bound if further proven effect deduplication reduces them. It is not a complete wall-clock or scientific cost bound; all additional operations must be paid and any extra per-orientation folds added to the gate. No late pre-read certificate after expanding a large pack is allowed.

For t=2 the first-mask count is
    B=H_1=sum_{i=max(0,l-n)}^{min(n,floor(h/2))} binom(n,i).
Hence the prior conservative 2A+2H gate becomes A+B+2H, saving A-B exactly. Only first masks that can have a canonical partner are attached. In the previous synthetic 12-key-per-band examples, k=4, n=8, the gate falls 2880 to 2754 (1342 named-unit margin to 4096); n=9 falls 4606 to 4396, still above 4096. Actual S12 raw7157 pack remains untested; no rescue inferred without its exact descriptor and charge map.

## 3. Saturation theorem at fixed added-key budget
Fix n,m,k with n+m>0 and consider t>=max(1,k). For k>=1, l and h are now independent of t: l=0 if m>0 and k if m=0; h=k if n>0 and 0 if n=0. An orbit contains at most k nonempty masks. Removing the empty masks yields a multiset of nonempty masks of weight in [l,h], and padding it to t recovers the orbit. Thus H_t is independent of t; explicitly it is the sum of coefficients for s=l..h in product_{i=1}^n (1-x^i)^(-binom(n,i)). When k=0 the unique orbit is all empty.

For k>=1, for a prefix with r=t-j>=k, w>=1 implies s+r w>=1+k>h, hence only the all-empty prefix is viable (which has s=0 and r n>=l by the same cases). For 0<=r<k the viable nonempty prefix multiset has s+r w<=h and hence at most s<=k-r nonempty masks if w>=1, so padding to j=t-r>=k-r is always possible. The second viability inequality is also independent of t. All-empty prefixes satisfy the same fixed-r conditions. Consequently H_{t-r} is independent of t for fixed r<k, while earlier H_j=1. A is also stable because each mask of size <=h is completable at t>=k. The named stage gate is exactly linear in t with slope one (for k=0, A=1,H_j=1, gate=t+2). The raw labeled allocation count is binom(t(n+m),k), a degree-k polynomial in t for fixed k. Thus the terminal observer-quotient count saturates while the explicit labeled count grows, with an exactly linear prefix traversal count. For fixed k>1 this is a genuine asymptotic management enumeration improvement under the assumed full exchange/descent contract; it does not account for the cost of reading t bands, creating/validating descriptors, or the actual BRC/Ring evaluator. The original two-band scope cannot be expanded without a separate authorization and type proof.

## 4. Exact minimum paid witness even when additive costs break exchange symmetry
Let each labeled active/omitted key have an arbitrary nonnegative fee f(j,key) for band j; let c0 be fixed. For a projected multiset p, list its b<=k nonempty active masks S_1,...,S_b with artificial occurrence indices (duplicate masks allowed). The rest are empty. Let F_{j,i}=sum_{a in S_i} f(j,a), and let M_d be the sum of the d cheapest omitted labeled keys across all t bands, sorted by (fee,band,key). Then
    min_{a in full labeled fiber(p)} c(a)
       = c0 + min_{injective phi:{1,...,b}-> {1,...,t}} sum_i F_{phi(i),i} + M_d.
Proof: any full labeled extension uniquely determines an active orientation up to duplicate occurrence labels and d omitted labeled keys. Active and omitted key families are disjoint; by the maximal-domain assumption there is no other per-band cap or coupling. The two minimizations are independent and attained. Conversely choose an optimal injection, assign empties to the rest, select the d cheapest omitted keys, and form the union. This is one legal allocation with its exact observed orbit and actual paid cost. Duplicate occurrence labels add redundant representations but cannot change the minimum. This supplies a common witness, not independently optimized incompatible candidate coordinates.

Subset DP over the b occurrences yields the injection exactly. D_0(empty)=0; all other states infinity. Process labeled bands one at a time:
    D_j(X)=min(D_{j-1}(X), min_{i in X}(D_{j-1}(X without i)+F_{j,i})).
Induction on j proves the recurrence, including the case of skipping a band. Backpointers recover the injection. With F available, O(t b 2^b) arithmetic/comparison operations and O(2^b) rolling cost states; store O(b 2^b) witness entries in the explicit-witness variant, or separate backpointers. F can be prepared in O(t k) fee additions per orbit using the listed active keys, omitted k-smallest preparation is a separately charged per-family cost, and arbitrary rational fee bit lengths are not assumed constant. With k<=4, b<=4 and this assignment stage is linear in t in arithmetic operation count. It is not licensed for nonlinear charges, band caps or vector costs without joint feasibility proof. The observer must remain invariant even if fee is not. If it is equivariant with orientation-relevant target, one must retain or optimize the exact oriented observer rather than use this formula as an invariant scalar.

## 5. Actual exact finite evidence
Checker 9c5e8d2a139fe9f9d07cd5cd55f7892de02e956b:research_notes/portable_direct/2026-12-02_r1_brc_shor_multiband_prefix_7e77b955_check.js, Git blob 4035373fbd25228a9e7e96f702da2eb3798ba793. Executed in V8 with exact BigInt combinatorial counts and bounded safe integer fees. Independent brute force enumerates all labeled k-subsets and canonicalizes full and projected masks, compares exact orbit/labeled fiber cardinalities, minimum paid cost, real labeled witness (cardinality/projection/full orbit/fee), all live prefix sets, and stage counts. The direct traversal checker uses simple bucket scans for finite coverage; no optimized runtime is claimed. Complete domain t=1..4, n,m=0..3, k=0..min(4,t(n+m)). Also computes exact synthetic gate tables, including t=32 without full allocation expansion. Immutable checker readback executed again; its result is identical to author execution. Outputs:
```json
{
  "domains": 282,
  "allocations": 50672,
  "fullOrbits": 6604,
  "fibers": 1805,
  "checks": 18366,
  "prefixes": 2861,
  "witnesses": 1805,
  "bucketSeeks": 1878,
  "table": [
    {
      "n": 4,
      "A": 16,
      "B": 11,
      "H": 87,
      "old": 206,
      "new": 201
    },
    {
      "n": 5,
      "A": 31,
      "B": 16,
      "H": 201,
      "old": 464,
      "new": 449
    },
    {
      "n": 6,
      "A": 57,
      "B": 22,
      "H": 408,
      "old": 930,
      "new": 895
    },
    {
      "n": 7,
      "A": 99,
      "B": 29,
      "H": 750,
      "old": 1698,
      "new": 1628
    },
    {
      "n": 8,
      "A": 163,
      "B": 37,
      "H": 1277,
      "old": 2880,
      "new": 2754
    },
    {
      "n": 9,
      "A": 256,
      "B": 46,
      "H": 2047,
      "old": 4606,
      "new": 4396
    },
    {
      "n": 10,
      "A": 386,
      "B": 56,
      "H": 3126,
      "old": 7024,
      "new": 6694
    }
  ],
  "saturation": [
    {
      "t": 4,
      "H": 202,
      "prefixGate": 481,
      "labeled": "194580"
    },
    {
      "t": 8,
      "H": 202,
      "prefixGate": 485,
      "labeled": "3321960"
    },
    {
      "t": 16,
      "H": 202,
      "prefixGate": 493,
      "labeled": "54870480"
    },
    {
      "t": 32,
      "H": 202,
      "prefixGate": 509,
      "labeled": "891881376"
    }
  ]
}
```
No actual scientific-state arithmetic was executed. The actual two-band 48-request workload, original code/hashes, original T6 descends_through/fiber_constancy_witness execution, and complete cost benchmark remain to be recovered/executed. This proof uses their typed support/fiber law at management level, not a replacement scientific evaluator. No historical S11/S12 negative result is altered. General t-band result is a specialization of standard multiset/stabilizer and assignment DP, not claimed as a historically new general method.

## 6. Status and next question
Own recovery r1-7e77b955-recovery returned no own pending run or upload; original owner inventory r1-owner-7e77b955-e224-8320-b9aa-0a4ccb8eb987 SUCCEEDED, INV-1d4e70f82d5191aeb1891ff199794d3b, observed 2026-12-02 13:08:40Z, total 552, LEASED filter empty. The receipt is as-of, not fresh write authority. Independent portable research only. No native BRC runtime or classical state propagation; formal review NOT_REVIEWED; mother OPEN. Next time assigned, recover original S11/S12 bytes via their fixed SHA256 and exact real pre-read descriptor/fee dependency DAG. Calculate actual B (and A,H) before expansion, verify T6 observer descent, re-establish common labeled witness, pay all metadata/fee costs, and test whether any actual S12 large pack can cross the 4096 gate. If exact fee/observer conditions fail, retain labels and the previous safe fallback. Do not infer speedup from synthetic cases or from H alone.
