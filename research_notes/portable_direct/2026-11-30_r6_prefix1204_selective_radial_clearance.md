# PREFIX-1204: actual six-row radial refinement and seven-candidate clearance

2026-11-30. EM-DIRECT-780BBE / TASK_RESEARCH, existing RA-0ABD84561C86E53067DB0322; direct portable continuation, no new CLAIM. Parent PREFIX-1203 at a4cfeddc4c01e05a3f2a3cb8656a0416e8bbb580; frozen Source P000 V5 at f42f2906d77f24085c123f3ccfe9667d41caa96d. External auxiliary arithmetic, conditional on inherited Stage46, anchor, analytic density, affine transfer and primitive relation reduction. No native X6 transfer or independent review claimed.

## Actual reconstruction
Keep grid1201, all 15 observation rows, 12 shared anchor columns and scale payments. Refine precisely the zero-based rows S={2,8,9,10,11,12}, all channel 0, with moment exponents 10000,11600,12000,14400,16000,20000. The other nine rows are unchanged after integer rescaling. Keep R=169/100, N=600, the frozen Frobenius recurrence and anchor. Raise moment floor grid M from 10^199 to 10^205 and integral coefficient grid J and representation grid G from 10^202 to 10^208. GMP recurrence produces the six exact moment floors; each new floor divided by 10^6 recovers its old floor exactly. Recompute only the selected six rows using the inherited directed integral interval recurrence (internal grid 10^500), with both endpoints flooring to the same J-grid value for each coefficient product. The Frobenius coefficient tail times R^3 is approximately 1.77948518794e-226 and the exact rational tail is used in each bound. The inherited four-branch tail argument is unchanged. For channel 0, the independent error is bounded by (1-R/36)^k + 1/(2M) + tails*R + 2405/J, followed by 13 integer rounding units (center plus twelve columns). All six new radii are 2919/10^208 = 2.919e-205, compared to 2919/10^202 before. The point observations, other radial observations, and shared anchor are not recalculated.

For s=10^6, exact nesting holds on all 15 rows:
abs(m'_i-s*m_i)+sum_j abs(C'_ij-s*C_ij)+e'_i <= s*e_i.
The six payment fractions (approximate) are 0.1041061922, 0.1418196321, 0.1299866612, 0.0180071329, 0.1937723285, 0.0217975673. Nine unmodified rows have exact equality. Row 11 exceeds the previous sufficient same-center budget 0.148, so the budget alone cannot justify clearance.

## Signed clearance with exact inherited coverage
Set L0=10^182, t=L/L0, T=10^6, Q=10^124. The PREFIX-1203 complete outer list contains exactly seven primitive relations. Nesting above proves that every new-model candidate with t>=T, 0<q<=Q occurs in that list. No repeated enumeration is required. For each of the seven inherited normals from radial1203_at1m.json, choose its sign, compute v=A(p/q-r)+B(h/q-u)-m' in the new grid, U'=[C',diag(e')], a=-A*K/L0^2 and b=B*H/L0. Exact rational arithmetic verifies
n.v > sum_j abs(n.U'_j) + (n.a)_+/T^2 + (n.b)_+/T.
The seven lhs/rhs ratios (approximate) are 421.0022281, 436.0593558, 202.9844798, 230.0010567, 41.6235183, 62.1273917, 37.6658201. Each is strictly greater than 37. The right side is nonincreasing for t>=T; hence all seven are excluded for every such t. Under the inherited analytic and primitive relation hypotheses:
**L>=10^188 implies b-a>=q>10^124.**
This is a new finite conditional bound, not a global separation theorem. In particular actual signed transfer succeeds even though the stronger same-center sufficient budget is not met in row 11.

## Reproduction
Parent evidence SHA256 d935467a571b1755ced282a2678b949ee2f40fa4cb3e96394039665eeec47190 (Drive: https://drive.google.com/file/d/1peuVufFSc2A3MHcrDVx36z-VTzcl9Zgc/view). Restore nested archives to a common directory; keep the PREFIX-1203 version of advance1203.json. New files: moment1204.cpp (compile g++ -O3 with -lgmpxx -lgmp), moment1204.txt, refine1204.py, grid1204.json, clear1204.py, clear1204.json, logs. Execute moment1204, refine1204.py, clear1204.py. Actual author execution passed all six same-grid reconstruction checks, 15 nesting checks and seven signed clearances. SHA256:
- grid1204.json bbbcd1ee61379b42e06dd554d888c1ee2b7a9a0c99876939e47b5f1581242695
- moment1204.cpp 04492312e14d1badc8fa744dc64c2e83d5bfbb6c2e41c6e50c19fb6aac5a438f
- moment1204.txt d382d3134f737ea0e238496b808a3271998c5ffe8d0af6d622814146de92c44d
- refine1204.py a34b0289e230f47d82f43ed066df9e28462d35f558d22485140e34404145e830
- clear1204.py a0851db7877d76f7000895f37f520b484ecc6f0da437b55a39e1101f26c5297e
- clear1204.json 0aa89e0e5cbd09067a7cd054fedc104c4f0e852a44693b4d6fc93f1128c8b764
- inherited advance1203.json 2ddb2affbc8387d6d3c06bcf9d1df3c725721ab1c1980fc56fc325ecbaebf195
- inherited radial1203_at1m.json a7f103a80f643b5a17612a90a5788e07a8b4be0f2372ebf63228e452843ba539

Next: use grid1204 and the signed normals to shrink the complete outer list at Q=10^125; first diagnose remaining finite-scale vs permanent auxiliary fibers, avoiding redoing the seven exclusions. Unbounded separation, inherited bridges, native X6 transfer and B_fix,odd(32) remain open. NOT_REVIEWED.
