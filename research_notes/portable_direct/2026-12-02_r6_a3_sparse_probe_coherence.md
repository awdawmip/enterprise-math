# A3 shell coherence: minimal sparse witnesses and exact quotient-passing population

Date: 2026-12-02 Asia/Shanghai. Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322, own historical registration and current recovery metadata verified. Independent portable research, not canonical Task execution, formal Result or independent review. Mother OBJ-A3-RECURSIVE-SHELL-ALIGNMENT-AND-BULK-OBSERVATION. Budget reserve 1d2ab85f79bae4eedbb5da69d8f0861faf4c721f and start f9d84cb76bdea0286dbd4d30121dadb10e7beed7 both exact immutable readbacks.

## Frozen sources, prior result and status

- Task TP2-D2D715EB36415B0CA0C5 at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/A3_SHELL_PARTIAL_MOVE_SCALE_COHERENCE_REVISION_V2_20260828.md (blob d4eb9373ac8304f9310205e55918e88ff0ab5af3).
- Parent Driver rejection and preserved H1-H3, same commit:driver_reviews/A3_RECURSIVE_SHELL_ALIGNMENT_TOMOGRAPHY_DRIVER_PREMERGE_REVIEW_20260828.md (8f816eef2abf1857397d95dce5bd1f75e021b831); parent return at same commit:research_returns/A3_RECURSIVE_SHELL_ALIGNMENT_TOMOGRAPHY_RETURN_20260828.md (adf8bbe5eaa67f9335bee3f25abe2bef4fd6c5fe).
- Prior Result RR-9FF7F84F01C577774649 at 9c482061b4fc64b3ef936d90a9e21590d52f16f8:research_result_records/RS-A3-SHELL-PARTIAL-MOVE-SCALE-COHERENCE-REVISION/RR-9FF7F84F01C577774649.json (eb82ac58be5ceaecae07240edb5b4258c72fa3d6); scientific proof at its owner_head 945c81cc1f8dc4ac828cb5f2b330e1cd2b6966f1:research_artifacts/A3_SHELL_PARTIAL_MOVE_SCALE_COHERENCE_7A41D2_20260917/result.md (1a13d1504e1d96491db29675613e47b0d01df0b3); return at same owner_head:research_returns/A3_SHELL_PARTIAL_MOVE_SCALE_COHERENCE_REVISION_7A41D2_20260917.md (11187bafb2de0ede3efd0de5d3eea01711aba7e3). The source blobs match the manifest.
- Exact current task r6-0ccac589-exact-task SUCCEEDED, HANDOFF_READY, NEEDS_DISPATCH, actor and claim null, review REQUEST_REVISION DR-6611672696529B69BDA5. Review document itself not located by two attempted paths; no independent review or satisfaction of that review asserted. Prior result already proves the shell profile K=L U^{-1}, raw naturality and universal global-H criterion for a rigidly labeled state. These are reused, not claimed new. New scope: sparse (one freely chosen labeled probe per selected shell), exact witness number and exact counting of states passing the common-H quotient test, rather than the original rigid full-state criterion.
- P000 V5, ACTIVE worldview, joint observer and residual preservation, portable protocol remain controlling. The A3 carrier is the task's finite algebraic auxiliary readout, not a new native space or native X6 transfer. We use exact existing sign-twisted S4 permutations and retain full support, branch and common-H correlation; no native BRC computation or approximation claim.

## 1. Sparse-state comparison and minimal witnesses

Use the frozen carrier Lambda={x in Z^4: sum x_i=0}, S_k={x in Lambda:max|x_i|=k} for integer k>=1, G=S4, R_g=sgn(g)P_g. H={e,h}, h=(12), acts simultaneously by the same h on every shell. Let I be a finite set of positive shell indices. Upper and lower paths on shell k are R_{A_k}, R_{B_k}, where A_k,B_k in G. Their relative operator is D_k=B_k A_k^{-1}; the original prefix model is A_k=g_+ for k>q and e otherwise, B_k=g_- for k>=q and e otherwise, q=n-d+1. Origin is fixed. All inputs and shell labels remain retained.

For a finite labeled collection of markers (labels unique and not permuted), define
E_i={u in H: R_u R_{A_{k_i}} x_i=R_{B_{k_i}}x_i}.
The compared outputs belong to the same global H-orbit iff intersection_i E_i is nonempty. This follows directly by checking the same group element on every label. It applies to any fixed additional labeled background markers too, intersecting their admissible masks E_0; no assumption of independent positions is needed for this criterion.

Because |H|=2, a failure has a witness of at most two labels: an empty E_i gives one label; otherwise an empty full intersection requires the two opposite singleton masks {e} and {h}. Conversely either obstruction rules out a global witness. The bound is sharp: at two shells k=1,2 with D_1=h,D_2=e, choose upper images b_k=(k,0,-k,0). Neither b_k is h-fixed; the two masks are {h} and {e}, while each label separately passes. This can occur in the actual n=d=2 prefix pair g_-=g_+=h. Thus shellwise quotient tests can each pass while global quotient fails; a one-marker-only test is intrinsically insufficient. This is a decision certificate for the specified comparison, not an erasure of the raw radial state, paths, or future operation language.

## 2. Sparse universal classification

For independent one-labeled-probe choices x_k in S_k at each k in I (distinct shell labels), global orbit equality for *every* choice holds iff D_k equals one common u in H at all k in I. If fixed background markers are required, add u in E_0. Empty I means only the fixed-background test, with empty products interpreted as one. A shell is free only if its probe ranges over all S_k; constrained pointer positions are instead fixed markers, not silently free.

Proof for nonempty I: use the inherited a_k=(k,-k,0,0). Its stabilizer in G is exactly H, and H fixes a_k pointwise. Indeed the even permutations fixing a_k reduce to e (swapping the two zeros is odd), and the odd permutation mapping a_k to -a_k is h (adding the zero swap is even). For each k choose x_k=A_k^{-1}a_k, with arbitrary other probes; the universal hypothesis forces D_k in H because R_{D_k}a_k must equal a_k. Now simultaneously choose x_k=A_k^{-1}b_k with b_k=(k,0,-k,0). Since h does not fix b_k, E_k is the singleton {D_k}. Their common intersection (and E_0 if present) is nonempty only if all D_k coincide with one admissible u. Conversely that u works on every probe. This proves the criterion with sparse probes, without requiring distinct colors for all points of B_n. In the unrestricted prefix case with I={1,...,n}, it recovers the prior universal classification at this strictly smaller test population.

## 3. Exact counting theorem for finite sparse population

Write F_k(g)=#{x in S_k:R_g x=x}. It depends only on cycle type:
- e: 16 k^2+2 (inherited exact shell count).
- transposition: 2, because the two untouched coordinates must be zero and the swapped pair is (t,-t), |t|=k.
- double transposition: 2, because two pairs are constant and opposite.
- 3-cycle: 2 if 3 divides k, otherwise 0, because the triple has common value t and the remaining entry -3t.
- 4-cycle: 2, because alternating signed values have the form (t,-t,t,-t) along its cycle.

The number of probes whose masks contain both e and h equals J_k(D)=2 * 1_{D in H}. Indeed both conditions require R_D y=y and R_h y=y for upper image y=R_A x. The h-fixed shell consists exactly of {a_k,-a_k}; each has stabilizer H. The change of variables x -> y is a shell bijection.

For independent probe choices on I, the population size T=prod_{k in I}(16 k^2+2). The exact number passing the global-H quotient is
N = prod_{k in I} F_k(D_k) + prod_{k in I} F_k(h D_k) - prod_{k in I} J_k(D_k).
Proof: for witness e the count is the first product, for witness h the second; their intersection is the third. This is inclusion-exclusion, so the same global witness is used throughout. With fixed background masks E_0, keep only allowed first/second products and subtract the intersection only if both witnesses are in E_0. The formula does not assume shellwise witness independence; only probe choices are independent. It counts labeled sparse states, not unlabeled subsets, arbitrary colorings, or an empirical distribution of physical states.

A support transition D_j=g outside H, with every other D_k=e, yields
N/T = F_j(g)/|S_j| + (F_j(hg)/|S_j|) prod_{k in I\{j}} (2/|S_k|).
Here J_j=0 and both F_j terms <=2. Thus quotient-passing fraction <= (2/|S_j|)(1+prod_{k!=j}2/|S_k|) <= 4/(16j^2+2), uniform in all other shells. In particular a pure moving-boundary transition outside H is not merely a rare exceptional counterexample: almost every sparse probe at large transition radius detects a defect. This is a population count in the declared model only.

## 4. Two exact examples and synchronization loss

Frozen n=2,d=2,g_-=g_+=(23), so D_1=(23),D_2=e. The hD_1 product is a 3-cycle, with no S_1 fixed points. Thus 2*66=132 of 18*66=1188 choices pass; exactly 1/9 pass, 8/9 fail. This holds also with the fixed compatible S_2 pointer as background, because upper/lower agree there at a_2 and both residual elements fix it. The original marker p=(1,-1,0,0) maps to (-1,0,1,0) on the lower route and remains p on the upper route; it is not H-equivalent.

For n=2,d=2,g_-=g_+=h, D_1=h,D_2=e: each shell individually passes its quotient test for every probe. The global passing count is 2*66+18*2-2*2=164, of 1188; failing count 1024. Thus 256/297 fail solely because the residual witnesses cannot synchronize. The exact one/two-label obstruction explains this loss even when shellwise double cosets are all identity.

## 5. Verification and preserved next question

Actual V8 checker at 10f54efc02e296ba45ea6c65d140b293e3393039:research_notes/portable_direct/2026-12-02_r6_a3_sparse_probe_coherence_check.js (blob 8eefce2ea570fa8981e8eb4eb23cb3fcc470e12b; exact text readback) returned PASS:
- 192 fixed-set cases (24 permutations, shells 1..8), 78,720 direct point checks.
- All 5,760 prefix pairs for 1<=d<=n<=4, all 24^2 aligner pairs.
- All 13,824 three-shell profiles (24^3); 271,152 direct upper/lower point comparisons used to construct cached residual masks. BigInt histogram intersection counts are independent of the analytic product formula. Universal criterion and both exact examples checked.
- Frozen population mask histogram [1056,132,0,0]; synchronization [1024,128,32,4], masks 0,1,2,3 respectively.
The proof covers arbitrary finite I and all positive radii, not just finite checks. Independent Driver review, formal acceptance, native X6 bridge and full arbitrary coloring/population count remain open. A3 orientation-sensitive observations retain raw labels and orientation; the present quotient is only an orbit comparison, not permission to discard those data.

Next when this mother is allocated: extend exact mask counting to multi-label occupancies with exclusion/indistinguishable colors and scale-varying stabilizers, determine minimal common-witness certificate size in those larger H, and use the actual outstanding Driver review to choose the next revision obligation. Do not repeat the fixed H radial operator proof or this count. No protected Task/Activity mutation, no new CLAIM, no state promotion.

Control evidence: r6-0ccac589-recovery-own returned own session registration only, no runs/uploads, no pending writes; r6-0ccac589-owner SUCCEEDED with LEASED empty, 552 tasks, event bytes revalidated; its as-of inventory 19:55:45Z and current Source changed during read by the observed own budget reserve. Exact task read SUCCEEDED on same publication, no live owner, source changed during read by observed own budget start. The reserve uses full Source map's 349-candidate fixed inventory (INV-3184faea89d7947d4f2a0f813b7c0007) and global 75 available mother accounts, 31 minimum at reserve, not a fresh full per-task inventory. Current exact task verified separately; this is portable only. No borrowed private profile, no new registration, no claim.
