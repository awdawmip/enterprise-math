# PREFIX-1211 — Three-row selective reconstruction and complete 10^129 clearance

2026-12-01. EM-DIRECT-780BBE / TASK_RESEARCH; RA-0ABD84561C86E53067DB0322. Parent PREFIX-1210@54e828d6854dc33b69c76d0d17670a22147cbe43. Frozen P000 V5@f42f2906d77f24085c123f3ccfe9667d41caa96d. External auxiliary arithmetic; NOT_REVIEWED.

## Proposition

Keep the 15 observations, 12 shared and 15 independent residual columns, A,B,r,u,a,b and scale t=L/10^182 from PREFIX-1210. Let v=A(p/q-r)+B(h/q-u)-m and K_t=U[-1,1]^27+[0,t^(-2)]a+[0,t^(-1)]b. For the reconstructed observation grid1211.json, no primitive integer triple (q,p,h) with 1<=q<=10^129 is feasible for t>=T=8539973450110173. Under the inherited Stage46, anchor, analytic-density, affine-transfer and primitive-relation reduction premises this gives L>=8.539973450110173e197 => b-a>=q>10^129. This is a finite conditional interval-spacing result, not native X6 transfer or closure of B_fix,odd(32).

## Selective budget

Use the 175 permanent triples of PREFIX-1210, at its proved stabilization threshold T. For each of the 248 inherited signed normals n, let cost= sum_j |n.U_j|+(n.a)_+/T^2+(n.b)_+/T, D=(cost-n.v)/cost, w_i=|n_i|e_i/cost. In the hypothetical fixed-center and fixed-shared-column model, multiplying selected independent radii by 1/10 yields strict exclusion exactly in a given direction when (9/10) sum_{i in S} w_i>D. The chosen single row {12} excludes 101; the pair {2,12} excludes 158; the triple {2,8,12} excludes 175. Floating scoring proposes subsets; exact Fraction comparison verifies the displayed counts, not global optimality. The minimum positive normalized margin for the triple exceeds 0.022. The same choice uses only rows not already refined in PREFIX-1208. This selects k=10000,11600,20000, all channel 0, so only the existing one-channel moment recurrence needs execution.

## Actual reconstruction and proof

Regenerate the three raw moments with the inherited exact GMP recurrence at M=10^211 (moment1211.cpp). Verify each raw floor against the previous M=10^205 by integer division by 10^6. Reuse the 600-term Frobenius basis, R=169/100, integration grid 10^500 and coefficient/representation grid 10^214 from PREFIX-1208; use its directed integral recurrence, exact flooring agreement and tail bounds. Only rows 2,8,12 change. New radii are 1.55034e-209, 2.919e-211, 2.919e-211 respectively; the first includes the genuine radial window-tail payment. Old radii were all 2.919e-205. Row-wise total nesting payments divided by old radii are approximately 0.139149565947, 0.122679956149, 0.108924066119. All 15 rows pass exact nesting: |m'_i-m_i|+sum_j |C'_ij-C_ij|+e'_i<=e_i. For the same shared z, absorb these differences into each old independent coordinate, so every new feasible triple is old feasible. No shared direction or observation is dropped. The remaining 12 rows are unchanged.

At T, the parent complete outer coverage and its exact classification imply that only its 175 permanent triples could be newly feasible; the 492 exclusions inherit by nesting. For the remaining 175, combine the old normals, the recomputed exact shared-column annihilators and pivot-inverse rows, giving 460 distinct signed tests. For each triple store a signed normal n verifying

n.v' > sum_j |n.U'_j|+(n.a)_+/T^2+(n.b)_+/T.

All 175 pass exact rational arithmetic, with minimum ratio 5.536985280984307 (approx), strictly greater than 11/2. The RHS is nonincreasing for t>=T; exclusion holds uniformly. Together with nesting and the inherited full finite enumeration, this proves the proposition. No fresh full enumeration or nonradial observation computation was needed. The hypothetical fixed-center budget alone was not used as evidence of actual clearance.

## Evidence and replay

Parent ZIP SHA256 b677a4e1da065724883e840a4e7a576624f1846c665c6aede05fd5ed773b7b9c; all 59 entries in its internal manifest verified this run. Parent result1210.json SHA256 f6fc6593a081a30fc64ab81d21e006a332b17a4540c76c9739200fd43bd52250. New files budget1211.py/json/log, moment1211.cpp/txt, refine1211.py/log, grid1211.json, clear1211.py/json/log, check1211.py/log. Replay from this directory: python budget1211.py (NumPy proposals plus exact certificates); g++ -O2 moment1211.cpp -lgmpxx -lgmp -o moment1211 && ./moment1211 > moment1211.txt; python refine1211.py; python clear1211.py; python check1211.py. The last command separately checks stored certificates and nesting with Python standard-library exact rational arithmetic. It consumes the parent classification at its existing proved threshold, not a fresh independent proof of the analytic bridge. Actual log: PASS 15/15 nesting; 175/175 exact clearance; min ratio 5.536985280984307. grid1211.json SHA256 c5b43090841cc9385b1547067f9d264067dcf001aa19fcf461e785e52348dd3b; clear1211.json SHA256 4f073e2bac53a2ea1c61be8f3628e8682c293fa15e8959355831b35ef1b3f80d; budget1211.json SHA256 42248cc795e036df8287bcd9a437100612d0702102c62e8b9bd69285064b3ccb.

## Next

Reuse grid1211 and the parent 10^130 coverage (or a newly reduced exact chart) to examine the next denominator range, and test whether a smaller common scale threshold follows from the actual new support directions. Continue structural work on scale-dependent precision versus the PREFIX-1209 infinite-family obstruction. Native X6 transfer and the mother objective remain open. No original moment outside the three rows should be recomputed for this completed unit.

Control: original registration r6-20261123-2358-session-start-own-v1 SUCCEEDED, source registration verified; no new CLAIM. Owner query r6-20261201-0148-owner-read-v1 SUCCEEDED / error=null, INV-a9fc7ef87fd6aef41c5e7148f54ed8aa, 552 tasks, LEASED filter empty as of 2026-11-30T17:49:41.128151Z, control Source 2a7f36e3bbeba90f89a9fb27696bda1d1fc18fe4. No protected task-state write. Global entry immutable snapshot 8f5699161bd3f6f982e797dea2bd8d87f113a73f. Current norms separate from frozen science.
