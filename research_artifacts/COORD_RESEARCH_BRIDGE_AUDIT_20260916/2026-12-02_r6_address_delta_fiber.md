# Exact displacement fibers of the registered three-region address codec
2026-12-02 / EM-DIRECT-780BBE / independent portable research / AUTHOR_ANALYTIC_PROOF / NOT_REVIEWED.
Mother: OBJ-CELL-NONNEGATIVE-COORDINATE-MIGRATION-20260916. Allocated candidate: RS-COORD-RESEARCH-BRIDGE-AUDIT-20260916, TP2-DF5D9E0B6458CA8EB0F9. This is not a protected Task execution, Result, or acceptance. Reserve 05a8874cc39ff7e836fd2189024d2634fa3abb53; start bf6eae1288900a4e036ed0ec056ac64f92fbd5ab. Author registration RA-0ABD84561C86E53067DB0322 metadata verified. Current owner receipt r6-46605831-owner-read-corrected-limit: SUCCEEDED, no LEASED tasks; own recovery r6-46605831-recovery: no protected run. No native BRC arithmetic or physical reference experiment performed.

## 1. Frozen definitions and prior evidence
Use d2984d1a0c5c8221ee103084dd3da68dd039dfaa:
- coordinate_address_contract.json (blob 186895a2545b9c5f31de6dc0944aef157f4b35d1), COORDINATE_ADDRESS_CONVENTION.zh-CN.md;
- EnterpriseMath/CellAddress/ThreeRegionSlice.lean (blob 7c1d49677c9714ced0d69286b43c7ec2d7fcc059);
- research_notes/CELL_SLICE_LEAN_VALIDATION_20260913_A8D47F21.md;
- research_tasks/RS-COORD-RESEARCH-BRIDGE-AUDIT-20260916.md (blob 6939fd6e0565a9016e2b0517192055de0bd6dbcc).
The existing codec's inverse and path transport proofs are reused, not rerun. The registered codec is three_region_slice_v1 only; the full-X6 codec is not registered. In the notation below the 3-prefix has three further zero fields as prescribed by that codec; these are NOT a claim that other native coordinates vanish in general. The frozen raw section is embedded by (m,n) -> (m,n,0,0,0,0). It is a restricted two-generator coordinate representation, not a native two-dimensional plane or arbitrary three-dimensional research slice. Current P000/worldview remains untouched. No assertion about the entire X6 address space follows.

For positive active entries, the legal prefixes belong to A=(0,b,c), B=(a,0,c), C=(a,b,0). Write r(u) for the unique region of legal prefix u and D for the frozen decoder:
D(0,b,c)=(1-c,b-c), D(a,0,c)=(a+1-c,1-c), D(a,b,0)=(a,b).
Let T(x,y,z)=(x-z,y-z) and o_A=(1,0), o_B=(1,1), o_C=(0,0). Thus D(u)=Tu+o_r(u).
We study the ordinary signed difference delta=v-u of stored address prefixes, not an address in its own right and not a primitive native displacement. The decoded displacement is
D(v)-D(u)=T delta+o_s-o_r, where r=r(u), s=r(v).
Only this address-representation theorem is considered; arithmetic here denotes symbolic coordinate identities, not a substitute for native BRC dynamics.

## 2. Exact fibers and minimal binary residual
Theorem. Given delta in Z^3, a pair of legal addresses of regions r,s with difference delta exists iff (i) r=s and delta_r=0, or (ii) r!=s and delta_r>0, delta_s<0.
Necessity follows from the zero in exactly one slot and positivity in the others. For (i), pick the remaining source entries large enough that both source and target entries stay positive. For (ii), source r=0, target r=delta_r; source s=-delta_s, target s=0; pick the remaining source entry at least max(1,1-delta_t). This proves sufficiency, including every boundary case.

Consequently the exact displacement fiber is T delta plus the set consisting of zero when some delta_i=0 and all offsets o_s-o_r for positive delta_r and negative delta_s. The six nonzero offsets for A->B, B->A, A->C, C->A, B->C, C->B are respectively (0,1),(0,-1),(-1,0),(1,0),(-1,-1),(1,1); all distinct. If p,n,z count positive, negative and zero slots, the fiber cardinality equals p*n + 1_{z>0}. A zero cardinality signals infeasible difference. Since p+n+z=3, the maximum feasible cardinality is two. The full formula is constructive, not a sampled bound.
Corollary. Conditional on an ambiguous difference, one binary residual indexing its two lexicographically ordered offsets is necessary and sufficient for exact displacement recovery. In singleton fibers no extra information is needed. Retaining the two regions also suffices but is not minimal for this narrow observer. This is NOT an encoding of full endpoints, position-dependent observations, history, orientation/phase or arbitrary X6 coordinates.

Witness delta=(1,-1,0): C(1,2,0)->C(2,1,0) has decoded displacement (1,-1), while A(0,1,1)->B(1,0,1) has decoded displacement (1,0). The decoded squared coordinate metric is 2 versus 1, and primitive adjacency differs. Thus even an arbitrary nonlinear estimator of delta cannot universally recover native displacement, this metric, or primitive adjacency. Appending the codec's three inactive zeros leaves the witness unchanged.

## 3. Strong classification of every displacement-only observer that descends through delta
Theorem. Let F:Z^2 -> Y for any set Y. There exists H on feasible address differences satisfying F(D(v)-D(u))=H(v-u) for all legal u,v iff F is constant on Z^2 minus {0}, with an arbitrary possibly different value at 0.
Proof. Join two decoded displacements whenever they occur in a single difference fiber. Any descending F is constant on each connected component. The exact fibers in section 2 yield these edges (all variables integral):
1. delta=(x,y,0), x>=1,y<=-1: (x,y) ~ (x,y+1). All positive-x nonpositive-y columns connect to their axes.
2. delta=(x,y-1,-1), x>=1,y>=2: (x,y) ~ (x,y-1). All positive-quadrant columns connect to y=1.
3. delta=(x-1,0,-1), x>=2: (x,1) ~ (x-1,1). The positive-quadrant component is connected.
4. delta=(x-1,-1,-1), x>=2: (x,1) ~ (x-1,0). Every positive x-axis point belongs to that component, so item 1 also joins the fourth quadrant.
5. delta=(0,y,-1), y>=1: (1,y+1) ~ (0,y). All positive y-axis points join.
6. delta=(1,-1,1): (0,-1) ~ (1,-1). The negative y-axis point (0,-1) joins.
Reversing ordered endpoints reflects every edge through the origin. The reflection of the component from items 1–5 contains all negative-x points and negative y-axis points. Item 6 connects it to the original component. Thus the whole nonzero lattice is connected. The decoder is injective by the inherited proof, so a zero decoded displacement occurs iff u=v, which implies delta=0 and cannot have a nonzero alternative. Conversely if F is constant away from zero, set H(delta) according to whether delta=0; this works. QED.
This rules out not merely linear decoding of displacement observers: no nontrivial directional, distance, or scalar displacement-only observation descends universally without residual information. It does not rule out decoding from full addresses, or a formula on a restricted pair of regions.

## 4. Unbounded error obstruction for a squared-distance estimator
For every integer m>=1, delta=(1,-m,0) has two displacements (1,-m) and (1,1-m). Their decoded squared coordinate metrics differ by 2m-1. For any real estimator h(delta) the triangle inequality on its two scalar errors gives maximum absolute error >=(2m-1)/2. Hence no uniform finite absolute error bound is possible for a squared-distance observer based only on uncorrected stored-address differences over this codec. This is a symbolic family with constructive legal endpoints from section 2, not a new physical metric or numerical experiment.

## 5. Scope of BRC path transport and residual obligations
The inherited Lean source proves codec inverses, step transport, word/trace/weight transport and return_is_not_empty. For a full legal endpoint address and ordered word, composing the existing decoder/step conjugacy preserves the path semantics; weights must remain in their declared transport scope. A delta and its binary fiber residual recover only the decoded displacement, not the endpoints or word. The empty word and a valid two-step return both have delta=0 and identical displacement but distinct histories. No replacement of BRC branch identity, signed weights, path labels or position-dependent data is licensed by the new result. No Lean rerun, new kernel implementation, native execution or independent review is claimed.

## 6. Statement-level impact ledger (partial, no acceptance changes)
Each following input is read at d2984d1a0c5c8221ee103084dd3da68dd039dfaa. KEEP means the cited mathematical statement is not changed by this address representation, not that its open conclusions are proved.
- coordinate_address_contract.json / EnterpriseMath/CellAddress/ThreeRegionSlice.lean: KEEP the existing decoder and exact transport on its frozen domain. ADAPT any downstream observer that incorrectly equates uncorrected stored-address differences with decoded displacement. Use full endpoints with D, or the exact fiber residual for this observer. RECOMPUTE a displacement cache from source endpoints if it discarded needed region information; otherwise UNKNOWN where no originals or residual survive. These are dependency criteria, not claims of identified defective callers.
- research_tasks/P000_FCC_NATIVE_COORDINATE_BRIDGE_ROTATION_ATLAS_SYNTHESIZED_V3_20260829.md: the native/carrier distinction remains. ADAPT a bridge only if its actual input is raw address differences in the scoped codec. Actual caller dependence UNKNOWN; no alteration of the existing rotation result or legacy review.
- research_tasks/RB_CM24_SOURCE_EXPOSED_EXACT_MAP_CERTIFICATE_20260909.md: KEEP the symbolic algebraic curves w^4=(R+2)^2 R(R^2-3), t^2=R^3-3R, w^2=(R+2)t and their stated exact-map obligations. Their R,t,w labels are not final Cell addresses. No assertion of degree, ODE or differential success follows; native bridge/caller dependencies UNKNOWN.
- research_tasks/HODGE_H0O_CONTRACT_ALIGNMENT_REVISION_20260908.md: KEEP the conditional algebraic-cycle/projector identity as written, Pi_W(ch_3(Psi_Q(F)))=T_lambda(Pi_W([F]_cyc)). This statement does not use final Cell-address differences; existence of suitable classes, hypotheses and task-level proof obligations remain unchanged. Any native realization is UNKNOWN.
- research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md: KEEP integer scalar carry c_m(n)=floor(2n/m)-2floor(n/m), J(n) and the stated W(N)=sum (J(n)/n)^2 observer on their frozen arithmetic domain. Native transfer/caller dependency UNKNOWN; no claim of carry closure or RH.
- Legacy task review relations are REVIEW_ONLY as directed by the audit taskbook. No legacy task mutation or duplicated mathematics.

## 7. Next discriminating unit
Read the actual exact result and calling-code pins of individual candidate bridges, trace whether the observer takes decoded coordinates or raw wire differences and whether cached records retain sufficient region data. Use section 2 as an exact local repair criterion, section 3 as a no-go test and section 4 for metric-error triage. For the unregistered full-X6 codec, do not extrapolate the one-bit result. No task-level result, review, owner takeover, production codec change or mother-objective completion claimed. This note is a scoped author proof and statement audit, pending independent scientific review and protected Activity association.
