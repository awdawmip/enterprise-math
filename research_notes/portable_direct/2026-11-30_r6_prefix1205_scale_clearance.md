# PREFIX-1205 — Scale clearance after selective radial refinement

2026-11-30. EM-DIRECT-780BBE / TASK_RESEARCH, existing RA-0ABD84561C86E53067DB0322. Parent PREFIX-1204: 0a81bb4172184b0bb489bd630a3c92793c6cc0f6. Frozen P000 V5: f42f2906d77f24085c123f3ccfe9667d41caa96d. External auxiliary arithmetic; Stage46, anchor, analytic density, affine transfer and primitive relation reduction remain inherited hypotheses. Native X6 transfer and independent review remain open.

## Results

Keep grid1204 unchanged, all 15 rows and 27 residual columns, L0=10^182, t=L/L0. Recompute two inverse bases, 91 shared-column annihilator directions (after primitive normalization and deduplication), and seven previous separation normals; total 248 signed directions. No new moment or point computation. Verify 15 nesting inequalities against grid1201. The existing integer charts are reused with exact inverse verification.

For signed normal n define x=n.A, y=n.B, s=x*r+y*u+n.m+sum|n.U_j|, ca=(n.a)_+, cb=(n.b)_+. A necessary inequality for a feasible primitive triple (q,p,h), q>0, at any t>=T>0 is

  x*p+y*h <= q*(s+ca/T^2+cb/T).

At zero scale payment use s alone; T=0 in the code denotes this limiting model, not L=0. Clip an initial bounded intersection of two independent signed strips by all support halfspaces. Exact rational edge intersection produces 12 vertices in each tested case. For every row (c,x,y) of the integer chart V, the homogeneous coordinate k=cq+xp+yh obeys ceil(Q min(0,min_P(c+xX+yY))) <= k <= floor(Q max(0,max_P(c+xX+yY))). Since V W=I with both matrices integral, enumerate all integer triples k in the box, solving the homogeneous inequalities and 1<=q<=Q for the final coordinate by exact integer division. The two elimination orders agree; all emitted points satisfy every original inequality. Restricting to active halfspaces is valid because the clipped polygon is full dimensional and its boundary facets belong to those halfspaces; an additional all-248 comparison for the five Q=10^125 large-scale cases also agreed. Exact filtering of the inherited outer lists at those scales gives identical empty lists.

Q=10^125:
T=1000000: 6 points, 6 primitive; T=2000000: 4,4; T=5000000, 10^7,10^8,10^9,10^10 and zero-payment: 0,0.
Q=10^126:
T=10^8: 441 points,367 primitive; T=10^9: 365,306; zero-payment:357,298.

## Tightened scale thresholds

For the six Q=10^125 candidates at T=10^6, the same signed support (zero-based index 47 of the deterministic list) satisfies
  (x*p+y*h-s*q)*T^2 > q*(ca+cb*T)
at integer T=1448639,2071208,3022067,2860024,1003620,4248300 respectively. Exact comparison finds no separating direction in this list at the preceding integer for each candidate. The right-hand side in the original support inequality is nonincreasing with t. Therefore under the inherited hypotheses,

  L >= 4.2483*10^188 => b-a >= q > 10^125.

Let qstar=138015737595144694578667922079806173775756655760123941808405803922070580474423881972384753460712657313666224124776660744003709.
At Q=10^126,T=10^8, exactly one primitive outer candidate has q<qstar. The same signed direction 47 strictly excludes it at T=108793094. Hence

  L >= 1.08793094*10^190 => b-a >= q >= qstar (approximately 1.380157375951447*10^125).

## Exact obstruction

The 12 smallest primitive zero-payment outer candidates at Q=10^126 all have actual full 15-row witnesses U z=v, with 27 coefficients and norm infinity strictly below 1. Minimum slack exceeds 0.042; the smallest candidate qstar has slack about 0.7363579714. No claim is made about feasibility of the other 286 outer candidates. These are permanent auxiliary fibers, not counterexamples to the original number-theoretic statement. Since alpha=beta=0 is allowed for every t, simply increasing L cannot exclude qstar within this fixed observation model.

The exploratory LP only proposed twelve free coefficients on denominator 10^12. The exact verifier reconstructs all 15 pivot coefficients by rational inversion, verifies all 15 equations, and checks slack >42/1000 for each. No numerical solver or LLL is needed for replay.

## Reproduction

Unpack the previous PREFIX-1204 evidence archive (SHA256 425e7c71b7d0d5a8e6cc2f83ef6e62ee9bf57fcd4419cbae8e97cc11644dbcb2), extract advance1203_wide.json from the nested PREFIX-1203 archive (SHA256 fc5fdb9dc3009772102b03b035b475f43387c0ca5f707970756cfa8bed58df09 for that JSON). The other frozen inputs and verify1197.py are in the previous archive. Run the published standard-library verifier:
https://github.com/awdawmip/enterprise-math/blob/e1ccd7e8e2482103e45e5b9963e115d7875a076a/research_notes/portable_direct/2026-11-30_r6_prefix1205_check.py
SHA256 5b49e5d76a3c92d6e7e986ed35c2e0fb8d7a8c59fa35d8389ca534907340a29e; Git blob 5450ab5786796fd96983915ee5c6a68951ed86fe, identical to locally executed source. Output: PASS 11 complete enumerations; 7 signed thresholds; 12 exact permanent witnesses; min slack 0.04243733117739936.

Control: request r6-20261130-1954-active-owner-read SUCCEEDED, as-of 2026-11-30T11:56:00.114075Z, Source 7e32bea036c9700d7868b2db06f00b05ab7d41ad, 552 tasks, LEASED filter empty, source and event pages revalidated at completion. Own registration recovered; no new claim and no shared task-state changes.

Next: localize precision obstruction for qstar and remaining zero-payment candidates by selective error budget and exact signed support; do not recompute six refined moments without evidence. Unbounded separation, inherited bridges, native X6 transfer and B_fix,odd(32) remain open. NOT_REVIEWED.
