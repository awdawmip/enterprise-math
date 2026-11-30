# PREFIX-1201 — Rebased point reconstruction and complete finite clearance

Date: 2026-11-30. Author: EM-DIRECT-780BBE, TASK_RESEARCH, existing RA-0ABD84561C86E53067DB0322. External auxiliary spectral observer only; conditional Stage46 application, no native X6 transfer or independent review.

## Result and exact scope

Under the inherited Stage46, anchor, analytic density, affine transfer and primitive relation reduction hypotheses, for L >= 10^180 every double anomaly satisfies b-a >= q > 10^119. The prior complete outer enumeration at PREFIX-1197 covers 120 primitive relations with 0 < q <= 10^119. The present result closes all 120 at the minimum scale, without repeating enumeration, radial moments or anchor recovery. The preceding actual bound was approximately 2.12213685578e118. This does not establish unbounded separation or B_fix,odd(32).

## Reconstruction

Recover the polynomial map directly from PREFIX-1095, immutable 308fe4a28beb9dfadaccc1171514035cb95bc4d0:research_notes/portable_direct/2026-11-26_r6_prefix1095_frobenius_certificate.py (blob f4e12c31e1f8f4dec0703836580a28a88bbc21de). The frozen recurrence is recurrence1168.json, consistent with PREFIX-1168, commit 2acc360d1796ceb1525f1599dfdedf55208f971a. Thus the missing historical root_joint_compact.py and replay_9600_n300_gmp.py are not required for this reconstruction. Use the identical 4 Frobenius branches a=0,1/2,1,2 and the two homogeneous polynomial columns. For each branch, solve the frozen 7-component recurrence in rational arithmetic up to N=600, checking zero-denominator consistency. If T is the maximum component norm over the final three scaled coefficient rows, the recurrence gives an invariant bound T for subsequent rows: the actual norm majorants pbound, qbound satisfy (pbound+(n+2)qbound)/(n-2)<1 for n>=601, monotonically decreasing. The eigenvector matrix has row norm 4; the two integrated components, computed by the frozen recurrence, are also bounded by 64 T 2^(-n) for n>N. Specifically the second forcing term is bounded by (7*4+2*(1/2+2)*4)T2^(-n)=48T2^(-n), using the previous row as needed; the denominator n+a-k>=1. All nine components therefore satisfy the 64 majorant.

For t in [0,127/100], put p=2a+2(N+1), j=0,1,2, and R_j=(127/100)^2/2 * ((p+3-j)/(p+1-j))^j. The derivative tail bound is 64 T 2^(-N-1) falling(p,j) (127/100)^(p-j)/(1-R_j), with R_j<1 checked exactly. This is the geometric bound for the falling factorial ratio of successive even powers. Apply Leibniz with the exact polynomial row derivative norms. The largest final second-derivative tail is approximately 1.20014e-218. The column polynomial is obtained by adding coefficient c*w at index 2a+2(n+k), plus the two homogeneous columns at indices 2(k+j). This is the original map, not a fitted surrogate.

At the new rational reference from PREFIX-1200, enclose t=sqrt(36/(1+r*)) by adjacent integers on grid 10^350; evaluate each of the six columns and its first two derivatives by outward integer interval Horner, paying the above tails. The point rows are F(t) and beta F''(t)+(alpha-u*)F'(t), with beta=9/t-t/4 and alpha=36/t^2-2+(1-t^2/36)(198/t^2+216/(4-t^2)+216/(16-t^2))/2. These are the inherited analytic observer expressions. Retain all twelve shared coefficients of anchor_compact.json. Convert the new center to the old reference by adding A(r*-r)+B(u*-u). Add PREFIX-1200 transfer error bounds and the interval radii of the center and each shared column; floor each center/column on grid 10^180 and pay thirteen additional grid units. Both total independent radii are exactly 14/10^180. Old radii are 15/10^170 and 95/10^170, improvements 1.07142857e10 and 6.78571429e10 respectively.

For each changed row, the exact nesting inequality abs(m_new-m_old)+sum_j abs(C_new_j-C_old_j)+e_new <= e_old holds after expressing both grids in the same units. The left-hand-side fractions of old radius are approximately 0.38234758665333335 and 0.07670452210526316. The other 13 rows are identical. This ensures every true observation in the new box is represented in the old box with the same shared coefficients and admissible independent errors. No radial or anchor reconstruction is performed.

## Complete finite separation

For each inherited candidate (q,p,h), write v=A(p/q-r)+B(h/q-u)-m, U=[C,diag(e)], and t=L/10^180. The admissible set is U[-1,1]^27+[0,t^-2]a+[0,t^-1]b. With signed support normal n the necessary inequality is n.v <= sum_j abs(n.U_j)+max(0,n.a)/t^2+max(0,n.b)/t. Reuse the previous certified normals (both orientations), but compute the exact left and right sides using the new grid. All 120 distinct primitive candidates have a strictly separating normal already at t=1, and monotonicity of the right side proves exclusion for every t>=1. The minimum exact positive-support ratio exceeds 26/25; decimal display is 1.04079286821334. Thus the finite complete outer list contains no feasible candidate. All decisions are rational/integer; floating values are display only.

## Executed evidence and reproduction

In a directory with frozen recurrence1168.json, anchor_compact.json, transfer1200.json, grid1195.json, fixture1141.json, verify1197.py, grid1197_hi.json, verified1197.json, sensitivity1198_{10,1000}_{0,1}.json, diagnosis_hi1197.json and diagnosis_hi_zero1197.json, run point1201.py and clear1201.py with Python 3 standard library. The parent archives and frozen input SHA256 manifests supply provenance. Both scripts ran successfully; immutable GitHub blob readback matched local executed source.

Point script: a59a2bc5bc83c70d7d598f3650a68d4146022246:research_notes/portable_direct/2026-11-30_r6_prefix1201_point.py
Clearance script: ab46d531197650f08ccfa79b2d28f85b76730e97:research_notes/portable_direct/2026-11-30_r6_prefix1201_clear.py

SHA256:
- point1201.py d6859ae443c648eb13bb1e64ff0bfd06282c29e3b1596a3d5c4c7e5d0971d815
- clear1201.py 64f1e400a82a8303e309bab54e0291118149ffd95229dc7acec845fd2304f7bc
- grid1201.json 3a0d7ab8dbc1960cc57b26edc87ebfccc9ab5c4537a04654c5e59a8d33526b71
- clear1201.json 6115783228ec902815df32938dce02165059dadc5806ff9dd2f3edd51320dcc4
- point1201.log a703a262ade07f1b38a9dc5599f14578831e1d09c6e9c96981c60f503f8d8af2
- clear1201.log c8ab4635d40f6c28a6b4d3e33987975b16b309f9f2f7b677bf71b320cf04fbbc
- recurrence1168.json cd27dacff0697fa1a63a464270731312ae1250943a836829a1dc73478433a1d5
- anchor_compact.json 90d2891844e2db432af6efb66be7325f914f1934ad553d7d6e61cf9182cc88ff
- transfer1200.json fc587fccaffe5f352b54eae1c35a9b8fade9dee1421dff9fb75d355239438982
- verified1197.json 0779dc132546674f2d9723181b2e37860e3bab6351694d16a153a648f1649d2c

Logs: point payments [14,14]; nesting PASS; cleared 120 of 120. Additional exact check verified 120 unique primitive rows within q<=10^119 and minimum ratio>26/25. Raw outputs and inputs are in the execution evidence archive. These are author checks, not an independent review.

## Continuation

Use grid1201 without repeating the point reconstruction, radial integration or moment calculations. Rebuild normalized lattice coordinates and intersect all effective support constraints before enumeration; test Q=10^120 or 10^121 at L0=10^182. Determine actual remaining radial/nonradial information barriers before further precision increases. Inherited analytic and anchor identification, unbounded separation, native X6 transfer and the mother goal remain open.

## Authority and source observations

Global entry snapshot 433947474e7821390d1044c6e395fdf9ac290c7c verified; frozen P000 V5 f42f2906d77f24085c123f3ccfe9667d41caa96d preserved. Parent PREFIX-1200 paper 3e4b178662dfc970f2b55cf75a8681ba6f2b3d10. Owner inventory INV-40f20f5a56420e42640fcd0071fd1897 at 2026-11-30T07:56:32.560402Z, 550 tasks, LEASED empty, read SUCCEEDED, source bcf0d45c407daa729a8f2221469b2f11ca2d4ed5 unchanged at completion. Original own registration receipt r6-20261123-2358-session-start-own-v1 verified; no new CLAIM or shared task mutation.

AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / COMPLETE_FINITE_LIST_EXCLUSION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED
