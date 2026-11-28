# PREFIX-1168 -- actual two-point refinement and common signed separation

Date: 2026-11-29. Author: EM-DIRECT-780BBE / TASK_RESEARCH. Original session registration r6-20261123-2358-session-start-own-v1 SUCCEEDED, RA-0ABD84561C86E53067DB0322. Current owner query r6-20261129-0654-owner-scan SUCCEEDED, INV-43d08ccf0fa2f8d5edabe48cd034221f, 547 tasks, LEASED empty as of 2026-11-28T22:54:55.682927Z, Source 6b09fbb6fb25237e009681a92fe71aae76c93018 and complete event pages revalidated at completion. No formal CLAIM or shared-task mutation. Global canonical entries verified at 45fdd2b0b753210499ce19ada4a78438813e1c6e; frozen P000 V5 at f42f2906d77f24085c123f3ccfe9667d41caa96d and companions retained. Auxiliary spectral observer arithmetic; no new native Heartbeat computation.

## 1. Frozen frontier and scope

PREFIX-1167 paper at 298d8c37c0b36afff5bb3d32572c252771821e09:research_notes/portable_direct/2026-11-29_r6_prefix1167_center_aware_diagnostics.md. Its frozen local archive SHA256 85a6b467ba24233fa07f4694af9e478509a71c6ed207e5649fa51f7e53234a71, manifest checked. Use grid1167b.json, classify1166.json, fixture1141.json, root_joint_compact.py, verify_section.py, replay_9600_n300_gmp.py and exact frozen anchor packet. The old exhaustive finite domain L>=10^154, q<=10^99 had 322 primitive candidates, 314 previously excluded and eight exact zero-scale feasible fibers. Retain all Stage46, primitive reduction, radial representation, anchor and affine transfer hypotheses; no new claim about an unbounded final result.

## 2. Shared-column-aware enclosure nesting lemma

Let Z=m+C[-1,1]^s+diag(e)[-1,1]^d and Z'=m'+C'[-1,1]^s+diag(e')[-1,1]^d. Assume the same ordered shared coefficients and same observer units. If for every i,
abs(m'_i-m_i)+sum_j abs(C'_{ij}-C_{ij})+e'_i <= e_i,
then Z' is contained in Z with the SAME shared coefficient vector z. Proof: for each w' in the independent box and z in the shared box, put v_i=(m'_i-m_i)+sum_j(C'_{ij}-C_{ij})z_j+w'_i. The displayed inequality gives abs(v_i)<=e_i; hence every new image has the old representation with shared z unchanged. Adding identical signed scale segments preserves inclusion. This is a sufficient certificate rather than a necessary condition for arbitrary zonotope containment. For a fixed oriented normal n, an improved support margin also obeys the lower bound sum_i |n_i| (e_i-e'_i-abs(m'_i-m_i)-sum_j abs(C'_{ij}-C_{ij})); this follows by the triangle inequality for each shared column. This generalizes PREFIX-1167's center-aware lemma without discarding shared relations.

## 3. Actual point-observer refinement

The old final point rows were stored at grid 10^140 then scaled to G=10^170. The earlier attempt timed out during reconstruction. Extract the exact symbolic recurrence before computing the Frobenius basis and persist its coefficients in recurrence1168.json. This extraction ran to completion. Reuse those coefficients for four Frobenius branches through N=400; the exact tail contraction majorant is 485537/564480 < 1, from pbound=762203/26880 and qbound=25/32. The point stage then actually ran in 10.12 seconds wall time on this environment; that timing excludes symbolic extraction. Evaluate the six basis observer polynomials and first/second derivatives at t=sqrt(36/(1+r0)), using integer-square-root interval and outward Horner grid 10^300. Pay the inherited product-rule tail bounds, all 12 shared anchor columns, center interval and rounding. The two rows are F(t) and beta(t)F''(t)+(alpha(t)-u)F'(t), with alpha and beta exactly as in the inherited source. The final row radii are ceil(G*(center radius + sum of column radii))+13 plus the inherited affine-transfer payment. The transfer payments are 1 and 411 grid units; total radii:
row 0 old=15000000000000000000000000000000, new=135942404579072818913921;
row 1 old=15000000000000000000000000000000, new=380190212435462505199701443929.
Improvements about 110340846.5257 and 39.45394, respectively. The independent nesting verifier checks the full actual centers and shared columns: row 0 total nesting budget/old radius about 0.4268430011, row 1 about 0.3445790636, both exactly <=1. All other 13 rows are bytewise unchanged as integer arrays. No moment or anchor recomputation. Thus the prior 314 exclusions carry forward.

## 4. Exact common direction, full finite clearance

Let U=[C,diag(e)]. The parameter coefficients are A=(-G*aj,-G*dj,0,...), B=(0,G*am,0,...), from frozen fixture1141. For (q,p,h) write x=p/q-r0, y=h/q-u, d=n.(Ax+By-m). Orient n by sign(d). With K,H>=0 and signed scale correction, the sufficient exact test is
abs(d) > sum_j abs(n.U_j) + K max(0,-sign(d)*n.A)/L^2 + H max(0,sign(d)*n.B)/L.
The support decreases with increasing L. Exact max-volume pivoting in the 15 by 27 matrix, with seven swaps, yields a SINGLE nonzero parameter-responsive normal (n.A !=0 or n.B !=0) for all eight candidates. Both signs are allowed. Independent verifier rederives this normal with exact Fraction arithmetic, verifies pivot identities, nesting and all eight strict signed support inequalities at L=10^154. No LP or floating-point decision enters the certificate. Ratios (decimals for display only), in increasing q order:
1070.3062117859017, 81.27587781224302, 1626.398684779026, 341.3821288076965, 2234.5044871768055, 1142.9683209860434, 702.999150915266, 1074.7147804830383.
The exact minimum is strictly greater than 81. Therefore all eight candidates are excluded for every L>=10^154. Combining with the already exhaustive inherited primitive candidate set and the nesting lemma, conditional on the inherited reduction and analytic certificates:
L>=10^154 implies b-a>=q>10^99.
This improves the old lower bound 7.7504414985278e98 by a factor greater than 1.29 at the same scale. No new complete search outside q<=10^99, no new cumulative window bound, no continuous endpoint extension. The mother goal B_fix,odd(32) and unbounded strict separation remain open.

## 5. Reproduction and evidence

In the extracted PREFIX-1167 archive directory, recursively extract its nested input archives (1166, 1165, 1163, 1162, 1161). Check the prior manifests. The following newly published scripts are byte-equal to actual local source, with Git blob readback:
- b7c25de14590ad760921d36d69ba287022298bac:research_notes/portable_direct/2026-11-29_r6_prefix1168_prepare.py, save as prepare1168.py; run it to generate derive1168.py (byte hash below), then run derive1168.py to regenerate recurrence1168.json.
- fd454d0827b771c96d39e8718caf53aa8606d023:research_notes/portable_direct/2026-11-29_r6_prefix1168_point.py, save as point1168.py and run it.
- 9889de9dcfcaf364708be33ad6a41349ebae03dc:research_notes/portable_direct/2026-11-29_r6_prefix1168_verify.py, save as verify1168.py and run it to regenerate exact certificate1168.json.
Actual executed materials and SHA256:
2b6a00fb4a0f188588a9f40b955731230c4833a714f98df8f1ed758d156ea552 prepare1168.py
8f9dcd3f14f0cec760bc55d7a39718c59aaf600d2ac27a3857021cd9ffc34bca derive1168.py
cd27dacff0697fa1a63a464270731312ae1250943a836829a1dc73478433a1d5 recurrence1168.json
05b1d65a4730458df1766e8041b337ed8cd1418536a98e20b657255948493ae0 point1168.py
6affe8080de3826560b968d379447bdca6df081c65ee2a239cd47e30b341d856 point1168.json
578c00e41a2cd6f8dce68bb842b3c34fbfeb2882d8bee96f0b3f288167c40af7 classify1168.py
7cb98b4bd916bd0967339e5d078bd24fd94693c91df55359c5863834cdedbf2e classify1168.json
93a16a2e13b4267a802357e2e5497c6059f3eb105134de981f65a3d04f6542ed verify1168.py
cfe59a24d89065962458084d1c46df371951c8f836d9e43ce3b37a719f0891ac certificate1168.json

Next: use new point rows and common signed direction in the BRC joint section, then construct a fresh observation-adapted integer basis for Q>10^99. Reuse cached recurrence, all prior moments and anchor. Do not redo the eight cleared fibers or prior finite enumeration. If further refinement is needed, distinguish point tail, anchor, transfer and independent rounding contributions before changing precision. The result is author-verified exact auxiliary evidence, not independently reviewed.

AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED.
