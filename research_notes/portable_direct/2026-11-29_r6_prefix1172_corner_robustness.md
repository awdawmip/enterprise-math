# PREFIX-1172 — robust joint-refinement obstruction by corner fibers

2026-11-29; EM-DIRECT-780BBE / TASK_RESEARCH (own original registration r6-20261123-2358-session-start-own-v1 SUCCEEDED; RA-0ABD84561C86E53067DB0322). Current owner read r6-20261129-1049-owner-scan SUCCEEDED, error=null, snapshot INV-2fef113c7efd2ffec13c72d3c39f4fba at 2026-11-29T02:50:59.558525Z, Source e2d9766577e96b59a933c93c7d4b4f474c0e87bc, 547 total, LEASED filter empty, next_cursor=null. No new claim or shared-task mutation. Global entries verified unchanged at 0e92350e84f1a014fbbbadfc92eaa959da0735c9; frozen P000 V5 at f42f2906d77f24085c123f3ccfe9667d41caa96d. This is auxiliary spectral-observer arithmetic, not a native spatial or Heartbeat computation. Preserve inherited Stage46, radial representation, anchor exit, affine transfer and primitive reduction premises; NOT_REVIEWED.

## 1. Question and frozen data

Use PREFIX-1171 paper 73b24744080e0e2af11a32c4399fb3f7c2a26947. All 19 entries of its top-level checksum manifest verified (including predecessor archive); no moment, point, anchor or enumeration recomputation. Frozen grid1171.json SHA256 cbd2846c92b7867662206fcbaf47ac5566c5e54568815ee13147eb7bbc47de1d; section1171.json SHA256 6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73; fixture1141.json SHA256 cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a. Replay compact1171.py PASS 12 original witnesses. Focus on the 12 primitive relations in the complete first enumeration L>=10^156, q<=10^102. All 15 observations and 12 shared generators retained. The objective is to determine whether any further nested refinement of selected rows can remove the candidate, without assuming that a refined observation center stays fixed.

## 2. Corner robustness theorem

Let Z=m+C[-1,1]^s+diag(e)[-1,1]^d, e>=0. Let J be a set of rows; D_J is the box supported on J with |d_i|<=e_i. Let W be the original independent residual box with the coordinates on J set to zero. For a fixed target t, suppose for each corner d^sigma of D_J there exist s^sigma in [-1,1]^s and w^sigma in W such that t=m+C s^sigma+w^sigma+d^sigma. This is equivalent to feasibility for every exact center replacement m+d, d in D_J, with C fixed and independent radii on J zero: necessity is evaluation at corners; sufficiency is the convex combination of witnesses.

Stronger conclusion: allow m'=m+delta and C'=C+E, with delta and E supported on J, and any nonnegative e'_i on J (elsewhere radii unchanged). If |delta_i|+sum_j |E_ij|<=e_i for i in J, then t belongs to m'+C'[-1,1]^s+W, even with all new independent radii on J equal to zero. Thus this covers *all* rowwise nested refinements, including simultaneous center and shared-generator changes. The nested condition including e'_i is sufficient but not necessary here.

Proof: define a^sigma=d^sigma-E s^sigma, supported on J. For every real linear functional n on J choose the box corner maximizing n.d. Then max_sigma n.a^sigma >= sum_i |n_i|(e_i-sum_j|E_ij|) >= n.delta. By separation of a point from a compact convex hull, delta is in conv{a^sigma}. Take convex weights lambda_sigma. Put s=sum lambda_sigma s^sigma and w=sum lambda_sigma w^sigma. Their box constraints are preserved. Averaging the original identities gives t=m+C s+w+sum lambda_sigma d^sigma=m+delta+(C+E)s+w. For rational inputs, convex membership admits rational weights by the existence of a basic feasible solution to rational linear equalities/inequalities (or a rational simplex representation); the resulting witness is rational. If t also changes by a vector h supported on J, apply the same theorem with delta-h in place of delta. No assertion about a simultaneous change outside J or arbitrary changed observation columns A,B follows. This extends PREFIX-1167 center-aware diagnosis and PREFIX-1168 nested-model inheritance in the opposite direction: a certified finite obstruction survives a whole class of possible refinements. It is an outer-model statement, not a claim that the underlying physical or arithmetic observer realizes a particular corner.

## 3. Exact endpoint and corner experiments

Write t=A(p/q-r)+B(h/q-u), v=t-m, U=[C,diag(e)]. For each row i and each of the 12 relations, fix independent coefficient z_(12+i) to -1 or +1, then test v=U z, |z|<=1. For multiple rows fix all sign choices. LP proposes a free-coordinate vector or a dual normal after exact pivot preconditioning; round proposed free coordinates to rationals and solve pivot equations exactly. Accept a feasible witness only if all 15 equations and 27 bounds hold exactly. Accept exclusion only if |n.(v-sum_{j in J} sigma_j U_(12+j))| > sum_{k not in 12+J} |n.U_k|. A separate standard-library verifier constructs the inverse from the original selected columns by Gauss-Jordan elimination, independently checks every proposed witness or separator without LP, and validates input hashes. All 600 tests classified: 381 feasible, 219 excluded, zero unresolved. All 219 endpoint exclusions have nonzero response (n.A,n.B)!=(0,0); this is still a test of possible centers, not a claim about their actual refined values.

Zero-based row | Feasible endpoints / 24 | Both endpoints feasible / 12
0 | 24 | 12
1 | 24 | 12
2 | 0 | 0
3 | 0 | 0
4 | 0 | 0
5 | 0 | 0
6 | 0 | 0
7 | 14 | 2
8 | 0 | 0
9 | 9 | 0
10 | 8 | 0
11 | 7 | 0
12 | 12 | 1
13 | 24 | 12
14 | 19 | 7

For each of {0,1}, {0,13}, {1,13}, all 48 corners feasible. For {0,1,13}, all 96 corners feasible, 8 per candidate. Minimum slack over unfixed generator coefficients among these 96 fixed witnesses is approximately 0.017462487947; fixed signs intentionally have zero slack. Compact replay retains the 96 free vectors with 24 distinct values in a lossless compressed literal and reconstructs all coefficients using the original basis. It also verifies the exact frozen fixture hash. Actual execution PASS 96. This is a proof of all-corner feasibility, not evidence that a proposed exact refinement actually occurs.

## 4. Consequence and next research

For all 12 candidates, every rowwise nested joint refinement supported on J={0,1,13} (including both point rows) leaves a zero-scale feasible witness, even if the three independent radii are removed completely and shared generators change within the old row budgets. By old-model containment and inherited complete enumeration, these 12 and no additional primitive relation remain feasible within q<=10^102, L>=10^156 for any such nested updated model with fixed target map and unchanged signed scale intervals. It is not enough to refine the two point rows again, even jointly with row 13. The earlier q_star bound 392269693447284031420448826670649691440437649526448075294020958165367730390141254375099290440585568039 is unchanged. No new physical anomaly existence, cumulative-window update, unbounded separation or B_fix,odd(32) proof. The larger 7768-candidate enumeration remains unclassified.

The next cost-effective unit is to inspect actual centers and certified analytic/quantization errors for the remaining rows; in particular rows 5=(11200,1), 6=(11200,2), 8=(11600,0) have no feasible extreme centers for any of the 12. Endpoint failure identifies possible leverage, not guaranteed elimination for actual centers. Use actual nested replacements and/or new independent observations or a certified tightening of shared residual relations. Do not repeat point-only nested refinement or larger scale scans on the frozen saturated range without new information. Changes to the target map or non-nested model have to be certified separately.

## 5. Reproduction and evidence

Execute diagnostic1172.py, corners1172.py, verify1172.py from recursively extracted predecessor archive, then compact1172.py (standard library only). The latter needs only the three frozen JSON inputs and includes its exact free-coordinate certificate. Source files published and blob readback equal to actually executed copies:
- diagnostic1172.py: 2b3fabb7da4e4df293e439656ce631682a31c06d, blob 4ecf95a52e34e9597885bc2ac06a55f2f90d59ba, SHA256 af84dbc3f88faa8dfea263fe5f8817dbd29c9fca28beff7c60fb14c3be341a7d.
- corners1172.py: 9a78570c7657b6fcb5a97d58a95f512f98454941, blob 147c263a6217a0445bffcc605ec61687a16321cb, SHA256 1bef0007fafa3360be6b5d1b50d15dcaca6522c93ea975b4ecbbf52f29180ee0.
- verify1172.py: a7a7c11c94bfa3dccc8909292b5c0b0b0cfa0f0d, blob 22ff2b8d2490bad67a9dbac18f3a8cb9debd83c2, SHA256 81f6cb624c8b42927b75a53da4fb6db8ae237ef82ecb61d6eeaab3b92101b3be.
- compact1172.py: 2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148, blob c66006c187b63eb45d8874bff49bcc37b47260fa, SHA256 1ba85574fabeefac70f3eb8219b789f4e9c92cb3d8ad25b73cd414e931b3b8c7.
Data SHA256: diagnostic1172.json 16ef3c3c14a2d5bdf5fb842357c981e0ea30f1c498494e051cf36129c2faa441; corners1172.json 7f07069bdffb24b8605f9948e841c1788d2c6c1e18813b1f0af7c2dac1bae874; summary1172.json 07dd82cf0e56f2d914450226879465db2cfc03c6f20cf462bc0f4a0710972b86. Full execution evidence includes code, inputs, complete certificates, logs and frozen predecessor. Author analytic proof / exact rational auxiliary computation / finite affine outer-model obstruction / NOT_REVIEWED. No formal task Result or independent Review claimed.
