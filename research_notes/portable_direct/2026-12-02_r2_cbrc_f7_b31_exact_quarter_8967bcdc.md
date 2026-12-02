# Coherent BRC F7: B31 exact quarter-grid minimax certificate (2026-12-02)

## Result and scope
Mother COHERENT_BRC_WORKING_EXTENSION. Independent informed PORTABLE mathematical work, author ChatGPT worker 6aca191dbd7c8191a2ba3714fcc5be7d, actual platform run 8967bcdc-1538-8324-8fa3-46672f678cf8; native researcher SID unconfirmed; no CLAIM, formal Result or independent Review asserted. Mathematical result: AUTHOR_PROVED / EXACT_FINITE_CHECK / NOT_REVIEWED.

Retain the exact F7 task publication TP2-6AAC1C5816D4A711AD26 and taskbook at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-CBRC-F7-B31-HALF-ERROR-FEASIBILITY-20261124.md (blob c91fb193ef6bfa200e95a5204b1029f6eb2ac981). This is an independent result, not a protected Task write. Original F7 researcher EM-CBRCF7-83A1D4, Driver EM-DVR-DEBB5E and frozen RR-AA38973D56330E59D315 retain distinct provenance. Latest verified predecessor f1e825f958e294c0883a3e69bd8cbf794a3c9c89:research_notes/portable_direct/CBRC_F7_ONHOUR_B31_CUTTING_PLANE_20261202_4044253b.md (blob b761c900ea4d2909e216f8e68763209a5eafd197), author EM-ENTERPRISE-9C9163, provided the exact 19946-entry partial candidate. The previous r491 B30 proof, r492 repair lower bound and r493 global gauge rigidity are not repeated or promoted.

## Theorem
Let q:Z^2 -> R satisfy q(-x,y)=q(x,y), q(0,0)=0, q(x,0)=1 for x != 0, q(x,y)>=1/2 for y != 0, and q(2,1)=q(-1,-1)=1/2.
For integer a,b,c,d, put k=a-2b-c+2d and
D_q=q(a+k,b+k)+q(c-k,d-k)-q(a,b)-q(c,d).
Define e_B as the infimum over all globally admissible q of the maximum |D_q| over [-B,B]^4.

**e_B=1/2 for every integer 1<=B<=31.** In particular B31 is now resolved as a mathematical finite certificate. No assertion about B32 or the global unrestricted e_infinity beyond the inherited interval [1/2,4/7].

Lower bound (same original row as r491): at (1,-1,0,0), k=3 and D_q=q(4,2)+q(-3,-3)-q(1,-1)-q(0,0)>=1/2 by the floor and marked value. This applies to every admissible real q, not only quarter-grid q.

Upper bound: let Q=4q, set axis values 0 at origin and 4 elsewhere, marked evenness orbits (2,1),(1,-1) to 2, and all other off-axis unindexed values to 2. Use the immutable digit table below to assign the remaining orbit values 2,3,4, respectively q=1/2,3/4,1. Thus all global constraints hold including outside the finite referenced region.

Index construction with B=31: r=a-b, u=c-d, v=a-2b, w=c-2d. The inverse is (2r-v,r-v,2u-w,u-w). For each r in [-2B,2B], T_r is the inclusive interval [2r-min(B,r+B),2r-max(-B,r-B)]. For r increasing, u>r increasing, visit v through T_r followed by T_u in ascending order, then rr=r,u in that order. Insert the first occurrence of (|2rr-v|,rr-v) except fixed axis and marks. This produces exactly 19946 free evenness-orbit keys. Assign Q in that order. All referenced coordinates lie within |x|,|y|<=7B (because |k|<=6B); unlisted coordinates are explicitly defined above. When r=u the defect is identically zero. For r!=u all referenced keys are included by the construction (swapping original pairs exchanges r,u and preserves D). This is indexing, not an identification of unrestricted real variables or a constraint relaxation.

Full certificate: 853129519f80a09a5ceed18bd7eb3747614d5709:research_artifacts/F7_B31_EXACT_QUARTER_WITNESS_20261202_8967bcdc.txt, blob 9aea5066af6df68e769fc838afcf0371d9a776d3. Plain ASCII digits, 19946 entries and one trailing newline; independent of predecessor decoder. Frequencies Q2=12293, Q3=6075, Q4=1578.

Exact original-quadruple verifier: 616176e859f1d524b2330c91568bd32607f5e8ff:research_checks/CBRC_F7_B31_EXACT_QUARTER_CERT_20261202_8967bcdc.js, blob 92e8b11eb00bf9f42ef279d0d5e3328f54021ca6. It reconstructs the index using a direct coordinate table, enforces the global axis and mark values, then evaluates the original signed D_Q for every 63^4 input. It does not use a solver, search criterion, numerical tolerance or compressed separation oracle for the proof. All integer arithmetic stays exactly within binary64 integer range. Both files read back at their immutable commits; the verifier was executed from the readback against the immutable digit table in V8. Observed execution time 17.366 s. Output:

| 4D_q | Count |
|---:|---:|
| -2 | 321066 |
| -1 | 3457500 |
| 0 | 7687643 |
| 1 | 3822158 |
| 2 | 464594 |

Sum 15752961 = 63^4; violations 0, maximum absolute signed defect 2 in Q units. Lower-bound row evaluated exactly to 2. Hence E_31(q)=1/2, proving the theorem with the universal lower bound. Monotonicity and the same original row cover 1<=B<=31. This is a computer-assisted finite proof with complete exact coverage; independent author review still pending.

## Actual search contribution
Use the previous partial B31 candidate from the frozen predecessor (Base85(zlib(raw bytes)), decoded with checksum validation; frequency Q2=12447,Q3=5956,Q4=1543). It had 2364 original-row violations, all |D_Q|=3, and max |D_Q|=3. All free coordinates could move; search explored the quarter-grid Q in {2,3,4}, not a claimed restriction for arbitrary feasible q.

For r<u set F(r,v)=Q(2r-v,r-v), d(v)=F(u,v)-F(r,v). Original D_Q=d(v)-d(w) (v in T_r,w in T_u). Maintain integer histograms H_r,H_u over d on the two intervals, and pair cost sum_{i,j} H_r(i) H_u(j) max(0,|i-j|-2). Sum across pairs; this is exactly half the total original excess since exchanging original pairs preserves D and r=u contributes zero. Each d entry records both free orbit incidences with signs, including overlap of intervals. A local unit change updates the histograms exactly, removing/adding the corresponding signed d entry in each interval. Each cost is integer. This gives an efficient exact score and reversible trial update. Initial cost=1182 across 260 active pairs; 7750 unordered line pairs, 442029 union entries.

Search algorithm actually executed: xorshift32 seed 0x8967bcdc; repeatedly choose a random active line pair and select opposite extremes of d across intervals producing a violation, aggregate coefficients of the four orbit entries, test every admissible signed unit change decreasing that row, rank by weighted global cost delta and then unweighted delta; choose random admissible move with probability .035. When chosen weighted delta >=0, with probability .25 increase the selected pair weight and skip the move; every 2000 steps, if stagnant >3000 steps, reduce pair weights to max(1,floor(.7*w)). Maintain best exact unweighted cost. Each tentative change was reversed and checked for zero net cost. This heuristic is discovery only, not the proof. At iteration 7687, unweighted total 0 and active pairs 0. 323 free Q entries differ from the predecessor. The first original-input independent map-based enumeration gave the histogram above; the separately written immutable direct-coordinate checker then reproduced all 15,752,961 values in aggregate and verified no violation. The combined discovery and first check wall elapsed 56.199 s. Trace of best cost: (0,1182),(109,100),(617,19),(2156,6),(2185,2),(6607,1),(7687,0). No assertion that 323 changes are minimal.

The B31 question allows all real admissible functions; a single certified quarter-grid feasible construction is sufficient for the upper bound and does not require a real-valued LP optimum certificate. No inference that B32 is feasible; no new B32 unit was opened in this slot. The unrestricted global minimax remains OPEN. Next separately allocated unit: use the verified B31 witness as a seed for B32, or independently review this certificate; do not rerun the B30 or fixed-witness repair result. No native physical dynamics, pi/trigonometric computation, or native residual attribution is claimed.

## Control and evidence boundary
Reserve CAS immutable 8f0c7841955af7dca8c7fc630b4c07d5bd382aa4, start 99c0833b05ea58d297d534ed2316645f64336c7d, both exact ledger readbacks; service score before=1. Original read r2-8967bcdc-owner-read succeeded, inventory INV-68fd9b25ebd420d99317cd313df9f203 as of 2026-12-02T10:10:27.636440Z, 552 tasks and LEASED-filter empty. No native writes, protected run or unknown mutation from this lane. Native identity and Activity association remain unconfirmed; this file is portable provenance, not review or task authority. Account knowledge main verified d66286b27f62502713a1034af51c38d9c74916a5; current P000 projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview and current portable protocol preserved. No schedule changes.
