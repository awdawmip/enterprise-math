# PREFIX-1183 — certified regridding and complete exclusion to 3e104

2026-11-29. Continuation of PREFIX-1182 (0413109cf6222c24ac1ba377ac27e2ade63f099e). Recorded R6 provenance RA-0ABD84561C86E53067DB0322 / EM-DIRECT-780BBE; no new authenticated CLAIM. AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / COMPLETE_FINITE_LIST_EXCLUSION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED. P000 V5 frozen f42f2906d77f24085c123f3ccfe9667d41caa96d. External auxiliary spectral observer, not native geometry. Preserve all inherited Stage46, radial representation, anchor, affine transfer and primitive relation hypotheses.

## 1. Regrid lemma and actual construction

Use the stored 13 certified radial row vectors f_i from grid1180_tight.json (SHA256 e46e915ca474f48e6dbb68c74acf16438a9b33df48ffda48e1ae2fbe8f3d04f0). Keep the 600-order Frobenius expansion, R=36/25, J=10^175 coefficient-rounding grid and 12 shared anchor parameters. No new radial integration coefficients or anchor computation. Compute all 13 raw moment floors at M=10^175 with GMP integer recurrence, and check each divided by 10^6 and floored equals the previously certified 10^169 floor. The raw floor v_i gives midpoint (2v_i+1)/(2M), independent radius 1/(2M).

Let c,W,d be the frozen anchor center, weighted shared matrix and rounding radii. Exact check max_i(|c_i|+sum_l |W_il|+d_i)<1. Reconstruct real observation center f_i.c-(2v_i+1)/(2M) and twelve shared coefficients f_i.W and f_i*d (six each). For moment channel j and k, pay
E_i = w^k * (1 if j=0 else 6^(j+1)/(j+1)) + 1/(2M) + T R^(1+1_{j>0}) + 2405/J,
where w=24/25, T is the Frobenius geometric tail bound recomputed from the frozen recurrence and T R^3<10^-268 checked exactly. This uses the inherited coefficient same-cell certifications. No new proof of the inherited anchor or analytic representation is asserted.

At final grid G=10^178 floor the center and each of twelve shared coefficients; independent radius ceil(G E_i)+13 covers all thirteen individual floor errors since each shared coordinate lies in [-1,1]. This is the regrid lemma: no independent approximation payment may be silently discarded, and the same shared variable vector is retained. Rows 0 and 1 are exactly rescaled by G/10^170=10^8. For every updated row verify
|m'_i-s m_i|+sum_l |C'_il-s C_il|+e'_i <= s e_i, s=10^8.
Then the new physical observer image is contained in the old image by using the same shared variable and absorbing the rowwise difference in the old independent error box. Hence all inherited necessary-condition exclusions remain valid.

Results: old radial radii 19*10^-170. New row 2 radius 2405519*10^-178, all other 12 radial rows 2405514*10^-178. Exact improvement ratios lie between 789.85033 and 789.85199. Maximum actual nesting payment fraction is approximately 0.489670799 (row 5); this is not the old-center sufficient budget of PREFIX-1182. Actual centers are used rather than the overly conservative sufficient budget. All 15 rows nested. Grid1183 SHA256 c687b505e1ce31d24e0bb4dcfe56effc84e9526be3a934d056acc40cbe4d1044.

## 2. Complete twelve-relation exclusion, single exact support direction

Use frozen complete search1181_3.json (SHA256 a5928de5396c650f64c5fb89b4e5f881d93f8f101bc695107d9ed553aa727c9f). PREFIX-1181 certified 15 integer points, 12 primitive triples, for L>=10^160 and 1<=q<=3*10^104. The updated model is nested in that model. No new full integer search is needed at this Q.

With G=10^178, v=A(p/q-r)+B(h/q-u)-m, U=[C,diag(e)], a=-KA/L0^2, b=HB/L0, L0=10^160. For t=L/L0>=1 the signed model is v=Uz+alpha a+beta b with |z|<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1. At t=1 center the two signed intervals: v_c=v-(a+b)/2 and S=[U,a/2,b/2]. Any feasible v_c has |n.v_c|<=sum_j |n.S_j| for every n. All larger t models are subsets of the t=1 model, so a strict separating certificate at t=1 suffices uniformly.

Max-volume pivot search produced [5,0,3,15,16,4,1,19,20,28,22,23,2,25,26] (zero-based). Compute the exact inverse of these 15 columns. The SAME inverse row index 11 gives strict separation for every one of the 12 candidates; check real parameter response n.A !=0 or n.B !=0. Ratios |n.v_c|/sum|n.S_j| by original candidate index 0..11 are approximately:
253.1126253, 265.4728812, 289.2531204, 175.8374927, 593.6726267, 650.6991795, 453.7493039, 788.5635984, 260.16674996, 62.39964380, 18.14965631, 788.88351545.
Exact minimum >18. All 12 excluded, zero unresolved. The single support direction is a compact common exclusion witness, not a replacement for the full observation matrix. No float optimization enters the fixed proof. The new conditional spacing result, inheriting Stage46 and the primitive reduction, is L>=10^160 => b-a>=q>3*10^104. Previous certified lower bound was approximately 1.038916868e104.

## 3. Execution, reproducibility and recovery

Frozen bundle: PREFIX-1182-execution-evidence.zip, SHA256 5295dc98984643794d2ce22974bce09a2bcd40a88d5efc7b62b9bc310a961749 (prior recorded digest). Current local checks of PREFIX1182, PREFIX1181 and PREFIX1180 manifests passed. Reproduction in extracted bundle directory: g++ -O3 moment1183.cpp -lgmpxx -lgmp -o moment1183; ./moment1183 > moment1183.txt; python refine1183.py; python verify1183.py. The optional classify1183.py uses inherited maxvol proposal; the fixed standard-library verifier recomputes all 13 rows with the larger rational tail bound 10^-268, exact nesting, inverse and all 12 strict inequalities, and compares against grid1183.json. Actual PASS: regrid and nesting (2405514,2405519), 12 strict exclusions, min ratio 18.149656310372716. Data and executed sources:
- moment1183.cpp: d1a363c61ea9fe69e1902b676b093100ec6f3e84:research_notes/portable_direct/2026-11-29_r6_prefix1183_moment.cpp, SHA256 61a08a6d4b0d052a5c4beedac37430bc40cf09cb37d0b45e71149fcd52c26b49.
- moment1183.txt: 768d3080e41acaa3b2176eefeecd80ddacf71d14:research_notes/portable_direct/2026-11-29_r6_prefix1183_moment175.txt, SHA256 3bdb8bdd4d738e8d5b8367d04ebff726a9990c77452762fb78be34c8fb6da115.
- refine1183.py: 450785331684b1a50353264f77b847f997c98f9e:research_notes/portable_direct/2026-11-29_r6_prefix1183_refine.py, SHA256 783db541c0e5c37cf1612a6732058f6c57225db9b8b1b7eebc662910d2479e06.
- verify1183.py: 6efd50b9b23ac2c3a31cc9ce8308b3713db85ef1:research_notes/portable_direct/2026-11-29_r6_prefix1183_verify.py, SHA256 d9dda2095f69ebaff50b2e534620148249d8bae39b03dac9be14fbb0e10c8028.
All four Git blobs were read back and matched executed local blobs.

Next: reconstruct the tighter parameter section and exact dual-coordinate bounds at larger Q, starting Q=10^105 and L0=10^162; choose coordinates to keep complete enumeration practical. Do not repeat the 13 raw moments or the completed twelve-fiber proof. The 2405/J coefficient-rounding term dominates the current independent radial error; if needed, raise J while reusing exact raw moments and perform fresh same-cell verification. Unbounded separation, B_fix,odd(32), inherited anchor confirmation, historical verifier reconciliation and independent review remain open.

Owner read r6-20261129-2153-owner-read-v1 SUCCEEDED/error=null; source c12c6412a726f5fc7af4940be212c785680bf55c, as_of 2026-11-29T13:54:54.849207+00:00, 550 tasks, LEASED empty; source/event pages revalidated at completion. No shared Task mutation.
