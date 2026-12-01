# PREFIX-1226 — exact quotient chart clearance through 10^138

2026-12-01. R6 continuation of PREFIX-1224/1225, external auxiliary model only. AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / COMPLETE_FINITE_LIST_EXCLUSION / NOT_REVIEWED. Historical activity RA-0ABD84561C86E53067DB0322 / EM-DIRECT-780BBE; current turn verifies registration metadata only, not possession of its private capability. No new claim or protected write. Frozen P000 V5@f42f2906d77f24085c123f3ccfe9667d41caa96d; all inherited Stage46, anchor, analytic density, affine transfer and primitive arithmetic reduction hypotheses retained.

## Theorem and proof

For the frozen refined grid1225 external model, with integers q>0,p,h and gcd(q,p,h)=1, put v=A(p/q-r)+B(h/q-u)-m, U=[C,diag(e)], and suppose v=Uz+alpha*a+beta*b, ||z||_infty<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1. For every t>=10^28 there is no feasible relation with 1<=q<=10^138. Under the inherited t=L/10^182 and b-a>=q, this gives L>=10^210 => b-a>=q>10^138. At t>=10^30, every feasible denominator is at least 2546798636899005500171651816092267468953608699768358564965189093647632903686656809994437986094484684678504024410575307062203046418455586082 (approximately 2.546798636899e138), by a complete necessary outer cover up to 10^139. This is a lower bound, not an exact feasible minimum.

For any signed n, feasibility implies x*p/q+y*h/q <= x*r+y*u+n.m+sum_j|n.U_j|+max(0,n.a)/t^2+max(0,n.b)/t, x=n.A,y=n.B. This follows by taking n.v and bounding the cube and two nonnegative parameters by their support functions. Every right-hand side is nonincreasing in t. Therefore any cut at T remains necessary for t>=T.

Reconstruct grid1225 from stored rational radial rows of grid1222, using published regrid1225.py (02ff6facc0017f5644ce38f1db0e733e6bfd36f4:research_notes/portable_direct/2026-12-01_r6_regrid1225.py). No new moments. All 15 row nesting checks pass. The frozen tail bound 2e-226 is inherited from the prior reconstruction; this turn does not reprove it. grid1225 SHA256 b8ede1f80f71e91547d23ca0b5b30ff0ffc1a794c42f1e78e93b704371733a4d. The 12 shared columns are retained. The published quotient1225.py (a5c8a9a95b9f994caa2bdb40758152afb348d761:research_notes/portable_direct/2026-12-01_r6_quotient1225.py) constructs a rational basis of the left kernel from the nonsingular first-12-row block, then primitive normals via pairwise column cross products. There are 91 nonzero distinct sign-normalized directions, all checked n.C=0. The 182 signed cuts are necessary only; no information-erasing claim of full-model equivalence is made.

At Q=10^138 and T=10^29 the quotient-only outer cover has 3 integer rows, 2 primitive, identical to the limit cover. Both primitive rows are strictly excluded by exact full-model dual certificates (LP merely proposed integer w). With I the exact inverse of pivot columns [1,0,14,15,16,4,3,2,20,21,22,5,24,25,26], use n=w^T I, w1 with components w4=99796830866,w12=377702473616 and w2 with w4=-165170949054,w10=443699932689,w12=-310380895746, all other entries zero. Exact separation thresholds for these two rows respectively 1 and 6151067843889525300174436810. Add both signs of both directions with FULL support payment including all shared and independent columns.

The final 186 signed necessary inequalities bound the ratio polygon P by exact rational clipping, initialized by two independent strips. Let V be the integer chart stored in the verifier. The checker constructs integer W=V^-1 and verifies VW=I. For k=V(q,p,h)^T each chart component lies between ceil(Q*min(0,min_P(c+x*p/q+y*h/q))) and floor(Q*max(0,max_P(c+x*p/q+y*h/q))) for the corresponding row (c,x,y) of V. Linear extrema occur at polygon vertices. These bounds use the closed interval 0<=q<=Q; using q>0 when filtering is valid. Enumerating the entire integer box and recovering W*k proves completeness for the necessary outer set. The primary run also used two exact elimination orders and checked every retained row against all inequalities. The replay instead directly visits every box point, checks all 186 signed inequalities using integer coefficients, and compares the complete primitive lists with the saved output. No dependence on LP or LLL optimality. No new observations, native transfer or unbounded claim.

| Q | T (0 denotes limiting model only) | inclusive chart box | all | primitive |
|---|---|---|---:|---:|
| 10^138 | 10^28 | [0,1] x [-2,0] x [0,0] | 0 | 0 |
| 10^139 | 10^30 | [0,9] x [-21,0] x [-4,1] | 80 | 70 |
| 10^139 | limit | [0,9] x [-21,0] x [-4,1] | 77 | 67 |

The first row proves the theorem. The second gives the stated denominator bound; the third is not a permanent-feasibility classification. All 70 finite candidates need exact full-model primal/dual checks. At Q=10^138,T=10^27, an exploratory zero-count assertion failed, so no smaller threshold is claimed.

## Exact replay and evidence

Parent archive PREFIX-1223-execution-evidence.zip SHA256 90821821d57762cc28566af4e49e3509ebff8395467570248fd971a88c8f32bb; 278/278 internal hashes passed. Place the two published 1225 scripts under quotient1225.py and regrid1225.py in the extracted parent directory. Regrid and run 2026-12-01_r6_prefix1226_verify.py (d74d55b9c767a33dff1460287127486224bcdb4f, blob 2c51890b2d59bc430bc90195cc9966073d4a882a, SHA256 6e80873b6ad84433aa164a951a24ee9b5dd4ae92edb9d1066fb1748599555c87). Remote verifier byte-identical to local executed source. Exact replay log SHA256 e0fdffea11b7333330b0ea2e79a431ef694ae5f42c27ee757b8eb860f229d967. Actual output:

    signed directions 248
    PASS 138 10000000000000000000000000000 [(0, 1), (-2, 0), (0, 0)] 0 0 None
    PASS 139 1000000000000000000000000000000 [(0, 9), (-21, 0), (-4, 1)] 80 70 2546798636899005500171651816092267468953608699768358564965189093647632903686656809994437986094484684678504024410575307062203046418455586082
    PASS 139 0 [(0, 9), (-21, 0), (-4, 1)] 77 67 2546798636899005500171651816092267468953608699768358564965189093647632903686656809994437986094484684678504024410575307062203046418455586082

The first printed count 248 is an inherited import diagnostic, not the final support count (asserted 186). Local output hashes: cover1226.json 5ede53809398e7b37491e9ced3181bc2907c527bb607ded6afee36bad5acb7fe; class1226.json 88abdf9b6193cd350bffb00713439c37321773b9d47372eb618a289990b11420; extend1226.json 3fc4dd6a89280192f86e189dce3563438016f7145896f6c0f5f0bf6ca6fc96f2. The replay regenerates the exact cover without requiring those files; if extend1226.json is present it also checks the stored rows.

## Pending earlier preservation and next

PREFIX-1224 local proof, cover, classification, checker and log recovered from conversation attachments; parent cover source edc6ab8eb584995fb9728280bbb0a581554e70b3 is published. PREFIX-1225 three source programs are present on main; original complete paper and original classification output were not available in the current local attachment set. This round reconstructs the refined grid and proves a stronger bound at a different scale. Do not represent the earlier missing output as recovered or all prior activity checkpoints as appended. Next: classify 70 current finite outer candidates, including 67 limiting outer candidates, using all shared residual coordinates. If true permanent fibres remain, select precision by exact joint error sensitivities rather than scale alone. Unbounded strict separation, native X6 transfer, inherited analytic bridges and mother objective B_fix,odd(32) remain open.

Control inventory original r6-20261201-1650-owner-read SUCCEEDED/error=null; snapshot INV-4018a00b1c0c68ac0a17962e4c668d08 as_of 2026-12-01T08:51:37.583265Z, total 552, LEASED filter empty; complete event pages revalidated, Source 3e445f2f46b7c008978eff33dac52337bee5c515. Metadata-only recovery, no protected activity mutation. Global canonical entry verified at main 4ab8d5af7ad43457897224ce3d90c75e1395deed.
