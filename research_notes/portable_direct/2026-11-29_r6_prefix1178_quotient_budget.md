# PREFIX-1178: shared-annihilator quotient and six-row paid-refinement budget

2026-11-29. Existing R6 portable-direct line EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322, TASK_RESEARCH provenance, no new authenticated CLAIM or formal Result. AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / CONDITIONAL_REFINEMENT_TARGET / NOT_REVIEWED. External auxiliary spectral observer; not native X6 geometry/dynamics. Frozen P000 V5 f42f2906d77f24085c123f3ccfe9667d41caa96d and companions preserved. Previous PREFIX-1177 3dd82d7ad5ed1f2621acd0c01ec4f837e810c5b8; inherited complete enumeration PREFIX-1171 73b24744080e0e2af11a32c4399fb3f7c2a26947. Stage46, radial representation, anchor, affine transfer and primitive relation reduction inherited, not independently re-proved.

## 1. Shared-annihilator quotient lemma

Use the actual frozen PREFIX-1175 observation model with 15 rows, 12 shared columns C, positive independent radii e, center m, A and B from fixture1141.json. Write v=A(p/q-r)+B(h/q-u)-m. At L0=10^158, a=-KA/L0^2, b=HB/L0, and t=L/L0>=1, admissible residuals are C z + diag(e) w + alpha a + beta b, with z,w in their unit boxes, 0<=alpha<=t^-2, 0<=beta<=t^-1.

Suppose C has column rank 12, and let P be an exact rational 3-by-15 matrix of rank 3 with ker P=im C. The quotient of the zero-scale independent error box is the three-dimensional zonotope Z=sum_j [-e_j,e_j] P_j, where P_j are columns of P. All e_j>0, so Z is full-dimensional. Every facet of Z is supported by a normal orthogonal to at least two independent P_j: the exposed face for n is a translate of the sum of generators perpendicular to n, so a facet of dimension two has at least two independent such generators. Conversely an independent pair gives a facet normal in three dimensions. Thus cross products of independent pairs, normalized up to sign and deduplicated, enumerate all facet normals. If h=P^T n, s_h=sum_j e_j |h_j|>0, then

    mu(v)=max_h |h.v|/s_h

is the exact least uniform independent-box fraction needed in the quotient, or equivalently in the relaxed original zero-scale model where shared coefficients are unconstrained. This is a necessary bound for the bounded-shared model, not its exact gauge in general. Proof: full-dimensional centrally symmetric zonotope equals the intersection of its facet halfspaces; scaling it scales every support by the same nonnegative factor. For fraction zero, the halfspaces force the projected vector to be zero. Retain the full underlying C and observation rows; the quotient is an auxiliary exclusion test only.

At t>=1, for oriented h, let g_h=h.v-max(0,h.a)-max(0,h.b). The support of the two signed residual intervals at any t>=1 is at most their support at t=1. Hence

    nu(v)=max(0,max_{oriented h} g_h/s_h)

is a lower bound on the independent-box fraction at every such scale. It need not be the exact finite-scale quotient gauge (new scale generators can create additional facets). All signs and zero support cases handled explicitly.

## 2. Paid refinement theorem (center and shared changes included)

Change observation center m to m+delta, shared matrix C to C+E, and radii e to e'. Suppose rows outside J are unchanged, and for i in J,

    |delta_i| + sum_k |E_ik| + e'_i <= lambda e_i,  0<=lambda<=1.

For any oriented h annihilating the OLD C, the new observation residual, relative to the old center, has h-support at most

    sum_{i not in J} |h_i| e_i + lambda sum_{i in J} |h_i| e_i
      + max(0,h.a)+max(0,h.b).

This follows directly by the triangle inequality for h.delta, h.E z, and the independent box, with |z_k|<=1. The new model nests in the old by the PREFIX-1168 rowwise theorem. Keep A,B,scale residual structure and target fixed. Put w_h=sum_{i in J} e_i|h_i|/s_h. If for some h with w_h>0,

    lambda < (g_h/s_h - 1 + w_h)/w_h,

then the candidate is strictly excluded for every t>=1. The maximum over both orientations of the enumerated normals, followed by the minimum over the surviving candidates, gives a uniform sufficient paid-refinement target. This is not a claim of a globally optimal J or global optimality under arbitrary support directions. The same formula with J=all rows gives nu. Center movement and changes in shared generators are paid in the same budget, not ignored or double-counted. Mere reduction of e' without the paid bound does not prove exclusion.

## 3. Actual exact calculations on the frozen list

PREFIX-1177 classified 7768 candidates: 7380 excluded at all L>=10^158, 385 permanent, 3 finite-only. The full remaining list of 388, including indices 1328,6530,1975, is used; it is inherited, not re-enumerated. The minimum q remains index 19. All three frozen model/input JSON digests match the preceding stage. The frozen zero1177.json digest is adec275219661073d0f8cf46065943ef3b7eded42aafc915ea8aadc29017adc1. The previous complete archive manifest was checked (all 15 entries PASS).

Invert the first 12 rows of C exactly. For each of the last three rows express its dependency on the first 12 rows; subtract it from the corresponding row coordinate to obtain P, with a nonsingular diagonal final 3-by-3 block. All 36 annihilation equations checked. The 105 pairs of projected row generators yield 91 distinct nonzero normals up to sign. All rational support and candidate tests use Fraction. Reported decimals are displays only. For all 388: zero-scale quotient gauge min 0.16345807003005378, max 0.7215473856961754; finite-scale lower bound min 0.16345807003005378, max 0.7215463973722878. The minimum q has finite-scale lower bound 0.6113203888530492. Exact assertions: every nu>4/25, first candidate nu>3/5. Fixed-center uniform shrink fractions 1/2,1/4,1/10 would exclude at least 53,279,388 at every t>=1 (respectively 53,280,388 in zero-scale quotient). These are hypothetical refinements, not observed precision changes.

A floating greedy ordering proposes J, then exact rational margins certify it. Fixed-center zero independent radii on the chosen rows only (others unchanged) yield the following certified exclusion counts using these normals:

    J                           count    minimum normalized margin
    7                              9    -0.6207108077754704
    7,11                         105    -0.3516482016132203
    7,11,12                      229    -0.18515543688404543
    7,11,12,4                    328    -0.05856327214276966
    7,11,12,4,10                 380    -0.012913061915226618
    7,11,12,4,10,8               388     0.11364472677682246

For J={4,7,8,10,11,12}, the minimum of the sufficient paid fraction thresholds is approximately 0.11871733039443336 (limiting index 2849); exact assertion >1187/10000. The first candidate's threshold is >599/1000 (approx 0.5993472384946739). Therefore if each selected row achieves paid fraction <=1187/10000, all 388 will be strictly excluded for every L>=10^158. No need to refine the other nine rows for this sufficient test. Current integer radii for rows 4,7,8,10,11,12 are 52419,56649,51619,51219,51219,51219 in units 10^-170. The target is total paid budget (center shift, shared movement, independent radius), not raw quantization precision. No claim that this target is attainable on actual analytic data.

Under the inherited analytic conditions, successful actual certified paid refinement of these six rows would yield b-a>=q>10^103 at L>=10^158. This is conditional on a future refinement; the actual current certified bound remains q>=1275549563817551044331895307719038836870373823964056729542495497653822585451960818866927753127129470048 at L>=10^158. No new moment or anchor computed. The unbounded separation and B_fix,odd(32) remain open. An exploratory search for smaller row subsets did not finish; no minimality assertion.

## 4. Reproduction

Two executed files, whose remote Git blobs match the actual local code:
- research_notes/portable_direct/2026-11-29_r6_prefix1178_quotient.py @ 6b487ef86ef1fa31acff8ade359b131ac9900058, blob d0e70984a58367058fb19dd9b7e04f5ff597d296, SHA256 0ba1945c23c26b507f226477dc2406fdced1a10285768d6e0dd8ab756364597b.
- research_notes/portable_direct/2026-11-29_r6_prefix1178_choose.py @ 67341a532dbda1195ded4183c805a18f850eecc0, blob 51fca562a0f75500af138d62d0f9e0748e5553a9, SHA256 e9ec2a019bdd7d8ea79efbaaec6abd5f7324ae19f65fda335d2319176eef4e44.

Save under local names quotient1178.py and choose1178.py beside grid1175.json, section1171.json, fixture1141.json, zero1177.json from PREFIX-1177 evidence archive. Run python choose1178.py (NumPy used only for greedy proposal and displays; exact final assertions and support inequalities). Actual terminal: "Exact six-row paid budget 1187/10000; first candidate 599/1000; PASS". Outputs quotient1178.json, choose1178.json, result1178.log. Previous 7768 classification is an inherited premise; no independent review claimed. The proof and exact calculation are self-contained conditional on those frozen inputs.

## 5. Control and next science

Original owner read r6-20261129-1648-owner-read-v1 SUCCEEDED, error=null; source 0bf20610e821d95542d4bd6f6aa17a52975d0efb, as_of 2026-11-29T08:48:58.496308+00:00; 550 tasks, empty LEASED filter, complete event pages revalidated; no execution authority from the read. Existing portable Activity record read; no new CLAIM, no shared-task mutation, no adoption of another session. Continue actual analytic refinement of rows 4,7,8,10,11,12, using their paid thresholds to choose observations and compare actual center shifts before committing costly work. It is possible to use first-candidate threshold to advance the lower bound earlier. If paid refinement fails, the actual new center may still give exclusion by direct support tests; this sufficient budget is not a necessary condition for all refinement methods. Reassess 388 candidates only under a genuinely changed model. Preserve previous certificates and historical threshold-script hash discrepancy; independent review and anchor confirmation pending.
