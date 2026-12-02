# POWER coupled frustum: exact hub-fiber projection, support counting and output-sensitive enumeration

Date 2026-12-02 UTC. Mother OBJ-POWER-RESEARCH-TRANSFER-20261124. Independent informed PORTABLE author: ChatGPT research4, native researcher identity unconfirmed. No formal CLAIM, Result, review, working-truth promotion, native X6 transfer, or solver code modification. Ordinary external integer arithmetic (P000 unchanged). AUTHOR_PROVED_CONDITIONAL / EXACT_FINITE_CHECKS / NOT_INDEPENDENTLY_REVIEWED / NATIVE_BENCHMARK_PENDING.

## Frozen inputs and provenance
- Enterprise Math 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129/TP2-A9A972EA6F62DDA7709E.json (blob 859c01320dcc88d237944999922fa599c6787c08) and research_tasks/RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129_R85_AUDIT.md (03c0f1d2ffb9f3503950ad3aef8f60a2b2f38d87).
- Prior durable portable frontier b208271defd5af6f6bdf5188151c0c0d39b63030:research_notes/portable_direct/POWER_ONHOUR_WHEEL_COVERAGE_COST_20261201_981e8679.md (559ac02159d07b3e87ba11291a42e533640ebaba). Preserve its exact determinant sign, CRT hub-count and budget-unwind counterexample; this is a different enumeration route. Prior author's official identity/Activity are their own, not ours.
- Frozen POWER 30e30ac81bad6472d4cbf463bbe8813327845d57:src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py (f5924da0c168b0e658500a91ee748566a49904e9), lines 1600–1990 read. R87: CRT branches, c0s, z_mins/maxs, basis and reduced facets, and final q1-only divisibility/linked-factor checks. No rerun or replacement of pinned R85/R87 benchmark. Existing taskbook scientific inputs remain frozen. Current portable permission docs/PORTABLE_RESEARCH_PROTOCOL.md blob 15c4b2a909baa5042adf95818751a99a4dca84bc; current allocation planner 9c7483f58a0c761fbf4296f824a199aa588482e8. Global P000 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc matches projection; ACTIVE worldview JSON 739bec415eb8e0772cce0b015232ef6eddead908. No new physics claim.
- Allocation real run 58823bea-8228-8322-b696-ee008d4fc193, worker 6aca1a0cb1208191aec55f332c71ea1c; previous own YIELDED and no active slot on ledger read. Reserve commit 774ebf8e164c98565670f567e9d25a42ab703238 and start d2692f902760e9b9203709c10dcec7dd1112c106, both exact readbacks. 75 available, 74 durable portable candidate groups, selected service score 1; deferred zero-waterline X6 legacy group retained. Native status BACKEND_IDENTITY_CHECK_UNAVAILABLE (operation_sent=false). Original authorized read-only bridge owner request #7141 SUCCEEDED (snapshot INV-0f36eb1fe0e6cd4f288d3acaa4a3d943 as of 2026-12-02T03:33:59.344744Z, LEASED filter empty, 552 total); exact task #7142 SUCCEEDED (observed 03:36:20.391068Z), publication TP2-A9A972EA6F62DDA7709E, NEEDS_DISPATCH, owner unassigned, claim null. No shared task-state mutations. These are read observations, not live write authority.

## 1. Exact projection of the unreduced frustum onto the hub

Let N=N1>0, M=w_q1>0, q(t)=a+Mt>0, t in an inclusive finite integer interval [T0,T1]. Here a=q1_comb. For pendant j let w_j=w_cols[j]>0, Q_j=qmids[j], c_j=c0s[j], l_j=c_j+z_mins[j], u_j=c_j+z_maxs[j], with l_j<=u_j. These are integer inputs at one fixed CRT branch. Empty pendant or hub intervals are dealt with directly. In the source, reduced coordinate vector y is mapped by the integer inverse U_inv to coefficient vector x, where x0=t. The two j-th reduced facets are exactly the pullbacks of the two inequalities

    l_j q(t) <= N x_j <= u_j q(t).

Indeed the first is N x_j-M l_j x0>=l_j a, the second is M u_j x0-N x_j>=-u_j a, matching the source's facets_m, facets_rhs. This argument concerns the unreduced hub/facet system, not an unproved claim that the actual reduced bounding box is tight.

For fixed t, the integer pendant coordinates have no remaining mutual inequalities in this declared system: each is in [ceil(l_j q/N), floor(u_j q/N)]. Thus its exact fiber cardinality is

    f_j(t) = floor(u_j q(t)/N) - floor((l_j q(t)-1)/N) >= 0.
    |fiber(t)| = product_j f_j(t).

In particular the projection is S={t: all f_j(t)>0}. This is a necessary and sufficient condition for the unreduced linear frustum, not for factoring. Computing S and validating q does not require constructing an LLL basis or iterating all pendant integer points. If a verified true solution is within the original allowed intervals and residue classes, it is retained by this projection: from the given exact linked-factor relation alpha_j p_j=beta_j p_1+gamma_j and N=p_1 q, N_j=p_j q_j,

    (gamma_j q_j-alpha_j N_j) q = -beta_j N q_j.

Write q_j=Q_j+w_j z_j, and assume gcd(w_j gamma_j,N)=1 as required for the pinned inverse. By the definition c_j=(Q_j gamma_j-alpha_j N_j)*(w_j gamma_j)^(-1) mod N, N divides q(c_j+z_j), so x_j=q(c_j+z_j)/N is an integer in the prescribed interval if z_j is retained. The hub coordinate t=(q-a)/M is integral. Every such true factorization therefore has a witness in the declared system. Conversely false candidates may survive; verify q|N, 1<q<N, p=N/q, integral p_j=(beta_j p+gamma_j)/alpha_j, p_j>1, p_j|N_j, q_j=N_j/p_j>1, all actual original factor bounds, orientations, congruences, and linked equations. Retain provenance of CRT branches. This last validation is sufficient for a true structured witness independent of lattice coordinates. If an implementation needs the full point count or individual point identity, S alone is not a sufficient quotient; retain f_j or the fiber interval endpoints and enumerate as required.

## 2. Exact support count for one pendant, without iterating hub positions

Write d=u-l>=0, Q_i=q(T0+i)=Q0+M i, H=T1-T0+1. If d Q_i<N, the closed real interval [l Q_i/N,u Q_i/N] has length <1, so f(i) is 0 or 1. If d Q_i>=N, it contains an integer, so support indicator is 1 (even if f>1). As Q_i is strictly increasing, the short-width portion is a prefix of length

    h = H                                if d=0,
    h = min(H,max(0,ceil((ceil(N/d)-Q0)/M))) otherwise.

This includes equality d Q=N on the long side and covers negative l, negative t, empty intervals, and arbitrary positive q. Define signed floor sum

    F(n,m,A,B)=sum_{i=0}^{n-1} floor((A i+B)/m).

The exact support count is

    C=F(h,N,u M,u Q0)-F(h,N,l M,l Q0-1)+(H-h).

Proof: on the short-width portion f equals the support indicator; on the remaining portion support is full. Apply the exact formula for f. No independence or random phase assumption.

Euclidean floor-sum recursion: for n>=0,m>0, write A=m a0+a, B=m b0+b with 0<=a,b<m, extracting a0 n(n-1)/2 + b0 n. If a n+b<m, the residual sum is zero. Otherwise a>0, n'=floor((a n+b)/m), b'=(a n+b) mod m. The residual equals F(n',a,m,b'). To see this, count by the positive integer levels j with m j<=a i+b. Extend j to n' (the extra term, if any, counts zero); the number for level j is n-ceil((m j-b)/a). Substituting j=n'-r gives floor((m r+b')/a), r=0,...,n'-1. Repeat with decreasing Euclidean denominator. The normalized denominator sequence is the ordinary Euclidean algorithm; hence O(log(2m)) arithmetic iterations, including signed initial normalization. When inputs have at most B bits (including the interval length and endpoint products up to a constant factor), intermediate magnitudes have O(B) bits, so O(B^3) bit operations suffice with schoolbook multiplication/division. Faster arithmetic can be substituted, no unit-cost assumption.

## 3. Joint support and a deterministic output-sensitive algorithm

Compute each pendant's exact support count C_j, choose a pendant j* with minimum s=min C_j. If s=0, the entire branch is proved empty in the unreduced system. Otherwise enumerate precisely its s positions using prefix counts above (rank/select or recursive bisection); test all other f_j at each emitted t. This computes S exactly. Using the rarest observer is a sound filter even when the individual predicates have strong correlations; C_j alone is not an exact joint count, and multiplying their densities is invalid absent additional assumptions.

Bisection proof: for interval length H, known count C; C=0 emits nothing, C=H emits entire interval; otherwise split at integer midpoint, obtain exact left count by floor sums and right count by subtraction. Each child count is exact and intervals are disjoint and cover parent. For a partially occupied (mixed) node both a supported and unsupported position exist. At depth d, mixed nodes are at most min(2^d,s,H-s). With r=min(s,H-s)>0, at most O(r(1+log(H/r))) mixed nodes occur, by splitting the sum at floor(log2 r). For s=0 or s=H there are no mixed nodes. Emission is O(s); it need not store all s positions. At most one new count per mixed split. Compute the exact per-branch support certificate using the chosen predicate and proof or recomputation for every zero interval. The emitted set is exactly the chosen support; testing all other predicates produces precisely the joint support. Keep the unprocessed subtree stack and unresolved branch IDs if paused. No claim of exhaustion until all retained candidates have been verified and all branches fully closed; witness found is a distinct state.

Let B_b be a uniform bit bound for branch input and arithmetic in the above sense, k the number of moduli. Let H_b, s_b, r_b be the branch lengths and counts, set D_b=1+r_b(1+log(H_b/r_b)) for r_b>0, otherwise D_b=1 (also H_b=0). A conservative schoolbook full-search bound over all explicit disjoint CRT branches is

    T <= C_pre + sum_b O((k+D_b) B_b^3 + k s_b B_b^2).

C_pre must include complete sieve and CRT branch generation, ramified constraints, contracted intervals, inverses and c_j/width generation (or allocate these to each branch separately). Each candidate's other support predicates and exact linked-factor validation take O(k) operations on O(B_b)-bit integers; if verifying other predicates costs more, pay their real cost. The new route uses zero LLL calls after constructing the unreduced data; this is a theoretical alternative, not a measured cost of the existing R87 solver. A hybrid can compute these counts before LLL, use zero-count pruning and compare certified direct-enumeration bounds against a separately certified reduced-box bound. Computing support counts also costs time and must be charged. No universal strict asymptotic improvement: s can equal H even for width <1 (e.g. l=N-1,u=N,0<q<N, x=q); q intervals and wheel branch counts can be exponential in input bit length. Narrow hinted pendant intervals may make s very small; they are real additional inputs, not generic semiprime knowledge.

## 4. Executed exact verification
Independent V8 BigInt verifier, no native POWER/Python solver run:
bdc805b47748e94a7fdc841633c8cfc8cbd1e6ee:research_notes/portable_direct/power_hub_fiber_floor_sum_20261202_58823bea/verify.js
blob acf3ee320a55843bce648a03602496aff13fa980. Full remote readback exact and rerun output identical.

Output:
- 31,920 signed floor-sum cases vs direct summation (m=1..19, signed coefficients and constants, n=0..12).
- 15,840 single-pendant support comparisons vs enumeration, 15,840 rank enumeration comparisons, 15,840 joint filter comparisons. N=2..23, M=1..6, Q0=1,3,5,7, l=-5,-3,-1,1,3,5, d=0,2,4,6,8, t0=-2, H=13. Includes negative coordinates, d=0, both width regimes and empty support. Individual fiber counts checked against explicit x enumeration.
- Six true-factor coordinate checks and three structured synthetic stars, two pendants each (alpha=beta=1, gamma=p_j-p_1, declared q_j intervals centered at true q_j with radius shown and wheel residue known). All synthetic prime values independently trial-divided. Synthetic arithmetic only; not the frozen large POWER experiments.
- N=10807, q hub [50,180], wheel 5, radius 10: H=26, both counts 1, joint 1, verified q=107.
- N=1022117, q hub [500,1500], wheel 7, radius 14: H=143, both counts 1, joint 1, verified q=1013.
- N=100160063, q hub [5000,15000], wheel 11, radius 22: H=909, both counts 1, joint 1, verified q=10009.
- One large equality constraint N=2^127-1, H=2^128, q=13+17t, l=u=3, support exactly 2, cross-checked by modular inverse/congruence rather than enumeration. This is an arithmetic counting example (not factoring).
- Totals: 187,298 floorSum calls and 349,844 Euclidean iterations across the complete test set; no assertion failure. Not wall-time speedup evidence.

## 5. Next when reallocated
Bind a branch prefilter/projection and exact coverage certificate to the actual frozen R85/R87 fixed benchmark data, checking actual orientation, interval constraints and invertibility; run per-branch support counts, compare direct projection versus LLL reduced traversal with complete bit cost and original factor validation. Address original false-exhaustion flag independently if native route retained. Keep complete proof scope and distinguish exact hub candidates, lattice points, verified factors and skipped candidates. No formal result/admission or independent review. Activity association pending. Native owner query and exact task read succeeded, prior own portable work safely yielded. No protected execution to release.
