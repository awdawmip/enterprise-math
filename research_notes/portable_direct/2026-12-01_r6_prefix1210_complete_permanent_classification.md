# PREFIX-1210 — Complete low-denominator permanent-fibre classification

2026-12-01, EM-DIRECT-780BBE / TASK_RESEARCH, RA-0ABD84561C86E53067DB0322. Parent PREFIX-1209@87231c9b5102d986bd35cffe33b6bedcadad63ad. P000 V5@f42f2906d77f24085c123f3ccfe9667d41caa96d remains frozen. External auxiliary arithmetic only; no native X6 transfer, Stage46 bridge or mother objective B_fix,odd(32) completion is claimed. NOT_REVIEWED.

## Proposition

Retain grid1208.json (SHA256 4191bf92bb1db653efaaaa843c34937c81f0a26a8bc0399ea01c0b6ef0608dff), the 15 observations and all 27 joint residual columns from PREFIX-1209. For q>0, gcd(q,p,h)=1 and q<=10^129, let
v=A(p/q-r)+B(h/q-u)-m,
K_t={Uz+alpha*a+beta*b: ||z||_inf<=1, 0<=alpha<=t^(-2), 0<=beta<=t^(-1)}, t=L/10^182.
K_inf=U[-1,1]^27.

The exact set of primitive triples in this range with v in K_inf has 175 elements, all strictly interior in the witness sense. Moreover the set of primitive triples with v in K_t is exactly the same 175 for every t>=8539973450110173. This is an exact statement about the auxiliary model, not about true double anomalies. The inherited qstar lower bound remains unchanged, since its witness is still feasible.

## Proof and actual execution

Reuse the parent's complete finite outer enumeration at T0=10^13: 795 integer tuples, 667 primitive. Rechecked only that case using the verified unimodular chart, exact vertex/edge tests and two elimination axes; the complete lists agree. Every triple feasible for t>=T0, including at infinity, belongs to that list by monotonicity. No original moment, radial integral or point observation was recomputed.

Choose pivot columns [1,0,14,15,16,4,3,2,20,21,22,5,24,25,26]. Let I be their exact rational inverse, H=IU. Set v0=Iv. H has an identity submatrix on the pivots. For proposed free-coordinate rationals z_F, define z_P=v0-H_F z_F. Thus Hz=v0, equivalent to Uz=v. For a dual row w, compute lhs=w.v0 and R=sum_j |w.H_j|. If |lhs|>R, v is outside K_inf. These tests preserve all rows and shared columns.

Floating linear programming is used only to propose free coordinates and dual rows: minimize s over z_F subject to |v0-H_F z_F|<=s and |z_F|<=s. Round free coordinates to denominator 10^12; reconstruct pivots exactly. If the infinity norm is strictly below one, keep the witness. Otherwise propose w from the pivot inequality dual multipliers, rounded after multiplication by 10^12, and verify |lhs|>R exactly. Every proposal accepted in this run passes the rational tests; no floating status is treated as proof.

At infinity the inherited outer list of 315 primitive triples was classified: 175 feasible and 140 excluded. Classify the remaining 352 triples of the T0 list, reusing the first classifications: all 352 excluded at infinity. Total 667/667: 175 strict primal witnesses and 492 strict dual certificates. Minimum primal slack 0.0005537688814405086 (approx), minimum dual separation ratio 1.00149154609675 (approx). Exact values are retained in result1210.json. The actual first 175 set includes the previous minimum qstar=138184930195555265715956331517197534214663579058626818542435942682081105743185711942904732689811205398987303662237393780763584254.

For an excluded triple orient w by sigma=sign(lhs). Let d=|lhs|-R>0, ca=max(0,sigma*w.Ia), cb=max(0,sigma*w.Ib). Every feasible triple obeys d<=ca/t^2+cb/t. Hence strict exclusion for d*t^2>ca+cb*t. This is monotone for positive t when expressed in inverse scale; use exact integer doubling and binary search to find the first integer T>=T0 satisfying the strict inequality. Check the preceding integer when T>T0. Among 492, 186 are already excluded at T0. The maximum sufficient threshold is exactly 8539973450110173, corresponding to L>=8.539973450110173e197. The candidate attaining it has denominator 909583701741370077105495983145956456301197754354631678297244131926646589446602768881584100040952557827342276406256977176229435705. All 175 strict primal witnesses remain feasible at any t>0 by setting alpha=beta=0. The 492 dual exclusions hold simultaneously at and above the threshold. Together with complete outer coverage this proves the proposition. No claim of optimal common threshold over all possible normals is made.

## Consequence and next action

Finite-scale suppression alone has exhausted its useful role in this denominator range: precisely 175 permanent fibres remain, not the 315 outer candidates or merely the previously sampled six. The next action is to optimize observation precision against all 175 with actual signed centre/column changes, reusing this exact finite list and not redoing original moments without a targeted budget. The infinite-family obstruction from PREFIX-1209 remains valid. Native transfer and unbounded strict separation remain open.

## Evidence and replay

Frozen parent ZIP PREFIX-1209-execution-evidence.zip (SHA256 9f60bd1ca316eeed897b489a6fd7374bd408e57b2976f414a6cbd9bde865044a), parent paper and advance1209.py, summary1209.json, diagnose1209.json, chart1209.json and their existing dependencies. New files classify1210.py, classify1210_all.py (SciPy proposal only), classify1210.json, classify1210_all.json, check1210.py (standard-library exact checker), check1210.log and result1210.json. Run the two classifiers in order only if regenerating proposals; for checking stored certificates run python check1210.py. Actual exact check: PASS exact dual and primal 667/667; 175 permanent; 492 excluded. The checker independently re-enumerates T0, verifies the rational pivot equations via invertibility, strict primal/dual tests, and all thresholds. Full local evidence bundle is supplied separately. Author proof and exact auxiliary computation, NOT_REVIEWED.

Control: own registration r6-20261123-2358-session-start-own-v1 recovered as SUCCEEDED, session MCP-f6d93209fc8e4c5bb2c3b44f69a47174, no runs/uploads. Owner query r6-20261201-0046-owner-read SUCCEEDED, INV-e9482bd8cd899006d8e50b248aa5ef5d, as_of 2026-11-30T16:47:53.250411Z, 552 tasks, LEASED filter empty, Source fa67408e81946e8cf0b629c6dd85593d24ab1911 and complete event pages revalidated. No new CLAIM or protected task-state mutation. Global entry immutable snapshot 58edbe7c78f12bd584711d84f4c669a0760828bc; current rules separate from frozen science.
