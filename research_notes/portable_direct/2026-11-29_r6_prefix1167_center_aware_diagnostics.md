# PREFIX-1167 — center-aware observation diagnostics and exact negative refinement

2026-11-29. Author research EM-DIRECT-780BBE / TASK_RESEARCH; original registration r6-20261123-2358-session-start-own-v1 SUCCEEDED, RA-0ABD84561C86E53067DB0322. Owner query r6-20261129-0553-owner-scan SUCCEEDED, INV-e45dd0837c9f9d6fc059ef436232e403, 547 tasks, LEASED empty at 2026-11-28T21:54:16.385372Z, Source 7b727688cddc98287ff2445665c14bd00d69c3ce, Source and event pages revalidated at completion. No new CLAIM, no shared-task change. Global entries matched immutable main 0121d0df83bf5e89c088385792a696c76283c017. P000 V5 frozen at f42f2906d77f24085c123f3ccfe9667d41caa96d, joint observer and Heartbeat companions preserved. Auxiliary spectral arithmetic only; no new native Heartbeat computation.

## Input and actual scope

PREFIX-1166 frozen paper 2878d19bfd504fc7c897789721b15acd3c7f00bb:research_notes/portable_direct/2026-11-29_r6_prefix1166_two_row_saturation.md and executed sources f228396b53dbba7b71b29425dbd20282b53aa4e9. Its local evidence archive SHA256 abf0a5b68a2206641c2c9cc7e12bfeee16342daff2af8d63e1dfabd6c29c01c2; all 21 manifest entries checked. Reuse grid1166.json, classify1166.json (eight exact triples), section1166.json and earlier helper fiber1154.py. Retain Stage46, endpoint/primitive reduction, radial/anchor and affine transfer assumptions. Fixed finite domain L>=10^154, q<=10^99; old 314 exclusions and eight zero-scale fibers. No new enumeration of already saturated domain.

## 1. Center-aware support-margin lemma (auxiliary model)

Let m+C[-1,1]^s+diag(e)[-1,1]^d be an affine observation enclosure with parameter image A*x+B*y. For oriented normal n, define margin M=n.(A*x+B*y-m)-sum_j|n.C_j|-sum_i |n_i|e_i - scale_support(n,L), where the last term is the inherited signed support K max(0,-n.A)/L^2+H max(0,n.B)/L. A strict positive margin is sufficient to exclude the relation. Refine independent row i by replacing m_i with m_i+delta and e_i with e_i-t, retaining other centers and generators. Assume 0<=t<=e_i and |delta|<=t. Then the new model is contained in the old, because every new interval coefficient contribution fits the old interval; the same signed scale intervals preserve inclusion. Exactly
M_new = M_old + |n_i| t - n_i delta.
Hence 0<=M_new-M_old<=2|n_i|t, with endpoints attainable for allowed shifts. In particular an improvement predicted by a fixed-center contraction is not a guaranteed improvement for the unknown actual center: worst-case margin improvement is zero. For several independent rows, sum the increments. If n.A=n.B=0, the margin is independent of the parameters and scale. A positive such margin in a hypothetical model excludes ALL parameter pairs, not specifically the proposed integer relation. If a true observation parameter exists in an actual enclosure, such a normal cannot separate its image. This diagnostic is a consistency test, not candidate-specific information. Even n.A or n.B nonzero is only a necessary condition for this candidate-specific interpretation, not a sufficient actual refinement guarantee.

## 2. Exact regression: detect parameter-blind false leads

Contract one independent radius by 1000 with center frozen (hypothetical model), for each row i in [3,5,6,8,9,2,0,1,4]. On all eight PREFIX-1166 candidate triples, the prior max-volume/LP proposal routine gives the following exact-check outcomes (ratio decimals illustrative):
row 2: 8 excluded, min ratio 2.58918;
row 3: 8 excluded, 654.94750;
row 5: 8 excluded, 355.33174;
row 6: 8 excluded, 116.52980;
row 8: 8 excluded, 139.06262;
row 9: 8 excluded, 289.77381;
row 0: 6 excluded, min excluded ratio 2.89992;
row 1: 8 excluded, min ratio 2.56613;
row 4: 0 excluded.
For all 48 certificates from rows 2,3,5,6,8,9, verify exactly n.A=n.B=0 and |n.m|>sum_j|n.U_j| in the hypothetical contracted model. Thus the spectacular ratios are parameter-blind inconsistency, not evidence that real moment refinement will remove the eight candidates. Point-row diagnostics yield nonzero parameter coefficients for the first excluded candidate (row 1, and row 0 where applicable); actual refinement remains to be computed. Keep other observers and all shared residual directions.

## 3. Two actual moment computations and exact negative result

Actual GMP recurrence inherited from moment1166.cpp; change both 11200 arguments to 10400 or 12000 and run. Raw floors at Hnew=10^165:
row 3 (10400,0):
575685677364943432700737919324500812738961964958900875024379932930680175835412891412378975173320716306201677402528180438883756374741354440893141070172501362607302
row 9 (12000,0):
499364140598644459369808083671986036570599068725805952349451508659668944079684359354444062319312552484633307815223654840898795641690164709950033266644886903360728
Both recover their old raw floors by integer division by 10^15. At G=10^170, use exact shift G*(mu_old-mu_new) and payment G*(1/(2Hold)-1/(2Hnew)), with mu=(2v+1)/(2H). Hold=10^150. Row 3 shift 32749863739269750000; radius 50003802340410253134 -> 3802340410303134, ratio about 13150.80. Then row 9 shift -14488690336072850000; radius 50000000000000001619 -> 51619, ratio about 9.68636e14. Both satisfy |shift|+new_e<=old_e, all other rows and all 12 shared columns unchanged. Both models therefore nest in their predecessors, with all other error budgets preserved.
In each actual refined model, solve each eight zero-scale fibers and exact-check all 15 equations and 27 generator bounds. All eight persist in both models. Minimum exact witness slack (rounded) after row 3 = 0.012517815021737454; after both rows = 0.006594048205. Minimum-denominator witness slack after both = 0.464770550967. These are witness slacks, not claimed optimums. No strict exclusion was obtained for these eight. Each witness is in the inherited frozen auxiliary section (unchanged parameter coordinates, PREFIX-1166 check). Old 314 exclusions persist by nesting. Thus for every L>=10^154 the intersection of the refined affine model with the inherited expanded section still has exactly the same eight candidates for q<=10^99. This is a scoped obstruction, not true anomaly existence. No new gap lower bound or window boundary is claimed. qstar remains the PREFIX-1166 integer 775044149852780047630048598648604588653037254304503830184402022880660435466636603914207867184322207 conditional on inherited premises.

## 4. Reproduction and evidence

Local delivered archive PREFIX-1167-execution-evidence.zip SHA256 85a6b467ba24233fa07f4694af9e478509a71c6ed207e5649fa51f7e53234a71, 20 SHA256 manifest entries passed and ZIP integrity passed. Contains the nested PREFIX-1166 input archive and all exact diagnostic, moment, fiber, grid, verification sources and outputs. Extract prior nested archives into same directory (PREFIX-1166, 1165, 1163, 1162, 1161). Run python diag1167.py; compile moment1167.cpp and moment1167b.cpp with g++ -O2 ... -lgmpxx -lgmp; run to matching .txt outputs; run python refine1167.py then refine1167b.py then verify1167.py. The LP only proposes exact witnesses/normals. Exact verifier output: parameter-blind diagnostic rows, 48 exact certificates: [2,3,5,6,8,9]; row 3 nested model, 8 exact zero-scale witnesses; row 9 nested model, 8 exact zero-scale witnesses. Actual source/outputs hashes:
3df87df1d844c9c2268a51f0a1d062d7151c8b1e660d983536b3b9635d99b42c diag1167.py
33af2325cf81bfec33c76cbc186693589c2852b1be7beec0df0d0324a15aa815 diag1167.json
8329c8701d56a5c23310ccbfcfa3ffcbb1297c9aad65db43e09510bde1f14c53 moment1167.cpp
31d018483ad7e41dbb6d1d34e1d9c0d0b46cc74cad13e916c3602b0d7ae2f17d moment1167b.cpp
5e6dd90efd8e09c9f36f2b531a142b1db787111553535f81961194d8c9e4a2e3 refine1167.py
ed5c594a91168295fa545b3134ad6f97db93d6b1814deb70d2a55b3debf4faa1 refine1167.json
07dfee8ae7e973c693d525949365367f7050ae969334089d56970483efec2985 refine1167b.py
630d435b0b08ea06068e3924e5ea4662f10f8992478bd5e71b4eff1bc067cb08 refine1167b.json
a7fb30e2d47ff16175771861b6a700da044fa70cf26b6bfb12ee6ca219aada1d grid1167b.json
e3a195c09e09f1909c1369127c762bcf96bc0efb022378de54ea9c683c2ddb9e verify1167.py
54bbc5cf8dbd839555d06d84f103397742b4c26f298d5d6a61ffac357af95958 verify1167.log

Next: real point-observer grid 10^170 refinement, not fixed-center contraction. point1167.py (adapted from frozen point1153.py; use S=10^170, same transfer enclosure) was attempted but timed out at 200 seconds before any emitted output; no point result or enclosure claimed. Reuse symbolic recurrence coefficients and rational basis rather than expensive repeat SymPy derivation where possible, and re-evaluate actual centers, shared columns, rounding and affine transfer payments together. Do not redo row 3/9 or the saturated integer enumeration. Continuous endpoint unchanged, B_fix,odd(32) open, no independent review.

AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / AFFINE_OUTER_MODEL_WITNESSES / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED.
