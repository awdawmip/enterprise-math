# RP15: interval slope certificate and exact bit-plane observer ledger

Progress-Event-ID: r6-849caa13-rp15-interval-slope-bitplane
Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322, informed PORTABLE derivation.
Mother: OBJ-BRC-SHOR-RIDGE-PRECISION-COST-20260929.
Status: AUTHOR_SYMBOLIC_PROOF / CONDITIONAL_ON_INHERITED_TYPED_BRC_OBSERVER / NOT_REVIEWED / NATIVE_REPLAY_PENDING.
P000 and ACTIVE worldview remain unchanged. No formal Task/CLAIM/Result, no classical reference calculation, no new native arithmetic run.

## 1. Fixed scientific sources and scope

Frozen task record: 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-RIDGE-RP15-EARLY-REJECT-20260929/TP2-91E89E9950F16623BF67.json; taskbook same commit research_tasks/RS-RIDGE-RP15-EARLY-REJECT-20260929.md blob 57331b6b2641d75ced952215179d470bde80ca57. Original publisher EM-DIRECT-C97134.
Original RP15 note: 3f52bb1f223c2dbb53c764cfec07958a886c53f0:research_notes/HEARTBEAT_RP15_FUSED_606AA6D3_20260928.md. Preserve its exact aggregate Q_W/J_W, common dyadic scaling, first acceptable K, nonmonotonicity witness, full signed fields and randomness. Engine SHA256 606aa6d3c404f10b131af4c8c4f3faa5cbabf52b0651b452ead8f42887266836; ZIP historical SHA256 c1547e8d87aedcf5549af23d50200b23bbbfdf4641e6d1accdb37da717161b73. Drive metadata read of file 1jnfc8MTaYTtxyPsL3WTzCN059TZxT3Dn confirms name and size 85191935, not ZIP bytes/hash/replay.
Latest previous same-mother frontier from ledger: 6cc34ffcfb6a7fb77203e00a363aecce8a2bc629:research_notes/portable_direct/RP15_PREFIX_GRAM_EARLY_REJECTION_20261202_fbb4ded1.md (blob 32f8057f8c42c729768c0d9016622c5ed3d06437). Preserve its prefix Gram bound, suffix Cauchy norm envelope, two-block slope defect and last-row indistinguishability obstruction. This turn adds coordinatewise interval information, not a repeat of its energy-only envelope.
BRC vendor bc7babbb9e890f6d5a7094430a5fbdccf66c77ad:src/enterprise_math/brc_weighted_recurrent.py lines 1-160 read; positive recurrent mass interface is not signed-amplitude arithmetic. No numerical substitution made. Current portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc and BRC-only constraints read. Global entries verified at 1dbd7295637ca827a8da3b00349cdd65bc24d303. Own recovery r6-849caa13-recovery-read returned own researcher session, one successful registration, no runs/uploads/pending mutations. Owner query r6-849caa13-active-owner-read SUCCEEDED, fixed INV-ee3727a40ddb35c10bc94bc542e9253b as of 2026-12-02T07:51:53.804474Z, 552 tasks, LEASED filter empty. Independent science does not claim formal task authority.
All new results below are symbolic observer identities. The diagonal-weight hypotheses in sections 2–4 must be verified in the actual frozen signed BRC norm before applying them; the general bilinear identity in section 5 requires only the inherited positive-definite real symmetric quadratic/pairing semantics. No physical residual attribution or native BRC execution is claimed.

## 2. Exact suffix interval relaxation; stronger than the prefix-only certificate

Use the inherited notation A=Q(x)>0, C=Q(y)>0, J=<x,y>, E=A-J^2/C=A gamma^2=min over real t of Q(x-t y). In the coordinatewise positive diagonal observer assume Q(z)=sum_i w_i z_i^2 with w_i>0 and the original towards-zero operation preserves each sign. Remove a sign only simultaneously from x_i and y_i for this quadratic observer; retain full signed input/output for any future operation. Write x_i>=0,y_i>=0. Then J>=0, so the minimizer for a nonzero candidate is t=J/C>=0.

For an exact visited prefix P, let a=Q(x_P), c=Q(y_P)>0, j=<x_P,y_P>, r=j/c, E_P=a-j^2/c. For each unvisited coordinate i assume a certified interval L_i<=y_i<=U_i with 0<=L_i<=U_i<=x_i (the contraction condition is convenient but the distance formula itself only requires nonnegative endpoints). Bounds may come from bit metadata, not a presumed value of the unscanned contribution. For t>=0 define

    H(t)=sum_{i in R} w_i [(x_i-U_i t)_+^2 + (L_i t-x_i)_+^2],
    F(t)=E_P+c(t-r)^2+H(t).

For any completion y in the box, Q(x-t y)>=F(t), because the least squared error over the interval [t L_i,t U_i] is its squared distance from x_i. For fixed t>0, equality in every suffix coordinate is realized by clipping x_i/t to [L_i,U_i]; at t=0 all candidate values give the same squared error. Thus

    min_{box completions} E = min_{t>=0} F(t) >= E_P.

Every completion is nonzero since c>0; both minima exist because the prefix term is coercive and the finite box is compact. This is the sharp lower bound given exactly the independent interval information, prefix Gram data, x_i and weights, even though the actual fixed-K dyadic quantizer is a smaller set. A strict min F(t)>A T for a certified squared threshold T safely rejects every compatible nonzero candidate. Equality is not rejection. For an empty suffix the result reduces to the previous prefix Gram identity. When c=0 do not assume the original special case: retain the original path unless separately verified. If an accepted candidate needs other gates, T is an upper bound implied by acceptance, not a replacement gate.

Each summand is convex and continuously differentiable. Breakpoints are x_i/U_i when U_i>0 and x_i/L_i when L_i>0. A zero upper endpoint contributes the constant w_i x_i^2; a zero lower endpoint gives no finite right breakpoint. On each interval between sorted breakpoints, F(t)=D t^2-2 B t+G with D>=c>0, so the minimum on that interval is at the projection of B/D onto it. Maintaining the three coefficients at each breakpoint gives an exact O(n log n) comparison sweep plus O(n) arithmetic updates for n suffix coordinates, with exact rational endpoint comparisons, no square root or pi. This is a *conditional mathematical algorithm*, not an executed BRC computation. Its preprocessing and bit costs must be counted; rescanning the whole suffix for every candidate would defeat the desired early reject.

## 3. Cheap slope-tangent certificate and pair-conflict obstruction

Since H is convex, for any rational anchor t0>=0, H(t)>=H(t0)+H'(t0)(t-t0). Hence

    min_{t>=0} F(t)
    >= E_P + H(t0)+H'(t0)(r-t0) - H'(t0)^2/(4c),

by minimizing the quadratic lower bound on the full real line (safe even if its minimizer is negative). A stronger bound uses the constrained minimizer max(0,r-H'(t0)/(2c)). At t0=r, the easy certificate becomes

    E >= E_P + max(0, H(r)-H'(r)^2/(4c)).

Proof: combine the tangent bound with the independently known E>=E_P. This provides an alternative to sorting all breakpoints, useful only if H,H' are available from a certified suffix metadata packet. H(r) and H'(r) are computed from exact interval endpoints; no full suffix score is claimed. The inequality is exact for a suffix whose active quadratic coefficient is zero (constant H) and need not otherwise be sharp.

A two-coordinate certificate can be evaluated without constructing the whole suffix curve. Let coordinates i,k satisfy U_i>0,L_k>0 and x_i/U_i > x_k/L_k. Their zero-error slope intervals are disjoint. For any t>=0,

    H(t) >= w_i (x_i-U_i t)_+^2 + w_k (L_k t-x_k)_+^2
         >= w_i w_k (x_i L_k - x_k U_i)^2 / (w_i U_i^2 + w_k L_k^2).

The last equality is the exact minimum of those two hinges: on the interval [x_k/L_k,x_i/U_i] both hinges are active; the unconstrained minimizer (w_i U_i x_i+w_k L_k x_k)/(w_i U_i^2+w_k L_k^2) is a weighted average of its endpoints. Outside, moving toward that interval cannot increase the two-hinge sum. Add this bound to E_P for an immediate safe rejection. The strict gap condition ensures a positive defect without assuming actual unseen pairings or treating unvisited labels as zero. Any coordinate with U_i=0 has its exact constant defect w_i x_i^2 and may be separately included without double counting.

More generally, sum pair bounds for pairwise disjoint coordinate sets; overlapping pairs cannot simply be added. This is a lower bound on the residual lost by separate slope choices, consistent with the previous note's exact two-block slope identity. No claim that a particular native RP15 field has the required separation is made without the frozen input.

## 4. Nonmonotone precision range certificates

For each row, the RP15 towards-zero quantizer with s_w(K)=max(0,L_w-K), L_w=maxbit(n_w), gives sign-preserving component magnitude
    y_i(K)=2^{e_w+s_w(K)} floor(|n_i|/2^{s_w(K)}).
For integer K>=1, dyadic nesting implies y_i(K) is nondecreasing: floor(n/2^s)2^s <= floor(n/2^{s-1})2^{s-1} <= n. This is a statement about magnitudes, NOT about gamma(K). For every K in an ordered interval [K_lo,K_hi], the exact endpoints give a common box y_i(K_lo)<=y_i(K)<=y_i(K_hi). Coarser certified endpoints are also safe. Apply section 2 to the entire field (no prefix), adding a tiny detail for c=0: the same distance argument gives the infimum over t>=0 of H(t); every actual nonzero candidate satisfies it even if some relaxed completions are zero. The finite piecewise-quadratic sweep still works, including the last unbounded interval (constant if quadratic coefficient zero; no negative affine unbounded tail since H>=0). If the infimum strictly exceeds A times a threshold which bounds acceptance for every K in that interval, every one of those candidates fails. Original ascending candidate order may consume the common failure certificate; no accepted candidate is skipped. Preserve exact failure-score bookkeeping if the original policy consumes it; in that case use section 5 or the original exact computation. Do not invent a monotone acceptance property. This is a proven range exclusion condition, not a claim that a useful interval exists in the actual native data.

## 5. Lossless bit-plane event ledger for all exact C/J scores

In the inherited direct sum, let Q_W be the row quadratic and B_W its exact symmetric real bilinear pairing (J_W for compatible signed vectors), so Q_W(u+v)=Q_W(u)+2B_W(u,v)+Q_W(v). This identity is needed, not the positive recurrent mass API. For each original signed row n_w and fixed exponent e_w, define L_w=maxbit(n_w), signed bit vector b_{w,k} containing its component bit at L_w-k with the original component sign, 1<=k<=L_w, and

    z_{w,k}=2^{e_w+L_w-k} b_{w,k},
    y_w(K)=sum_{k<=min(K,L_w)} z_{w,k}.

The second identity is exactly the towards-zero quantizer, component by component (including negative components and leading zero planes). No gate, branch, phase, label, or original exponent changes. With original x_w=2^{e_w} n_w, define for each k

    dJ_k=sum_w B_W(x_w,z_{w,k}),
    dC_k=sum_w [2 B_W(y_w(k-1),z_{w,k})+Q_W(z_{w,k})],

with nonexistent bitplanes interpreted as zero and y_w(0)=0. Then exactly
    J(K)=sum_{k<=K} dJ_k,     C(K)=sum_{k<=K} dC_k.
Proof by bilinearity and telescoping quadratic differences. Global dyadic scaling 2^(2e0) from RP15 applies identically to every term. No monotonicity of gamma assumed. For a positive diagonal row observer there is a still simpler component version: for a signed component with nonzero bit magnitude b at k and existing magnitude p, its weighted increments are w_i x_i b and w_i(2 p b+b^2), with x_i interpreted as original magnitude only in this observer. This gives a sparse event representation over the set bits without needing a fresh normalized Row per candidate.

In the general bilinear case, aggregate by nonzero row-plane events; signs and any cross-coordinate terms stay in the certified pairing. If the original J_W implementation only supports pairs of the original row and its full towards quantization, do not call it on a new carrier without a verified extension; the bilinear identity is the mathematical implementation obligation. A candidate's full exact C,J,gamma and any exact comparison/fallback score can be recovered from the ledger even for candidates discarded by a range certificate. The selected field still comes from the original quantizer; the event ledger is not a complete state or a replacement for the field. Zero fields, debit, fallback, budget and random request semantics stay original.

Cost: for an inspected precision range of K_max, let E be number of nonzero row-plane events in the range and m the number of labels. Exact observer work is O(E) row-pair/quadratic evaluations plus O(K_max) accumulator accesses, versus a full m*K_max visits if all candidates are scanned. In diagonal scalar form there are at most the total number of set bits in that range. This is only an operation count with distinct operation costs, NOT a bit-complexity or runtime speedup. Building event lists may require reading all input bits, computing exact shifts/weights and storing O(K_max) wide counters; if early acceptance occurs, precomputing beyond it may lose. Event construction and pairing cost, bit lengths, memory, first-passing K, candidate metadata, full replay, and total solver time all must be measured. Adaptive batches restricted to a small candidate interval are a possible implementation choice. The actual original engine and its full frozen ZIP have not been executed this turn.

## 6. What is and is not verified

Complete written derivations for the sharp suffix box bound, tangent lower certificate, disjoint slope interval obstruction, nonmonotone candidate range exclusion, and exact bit-plane observer ledger under the declared hypotheses. Author algebraic check by expansion and convexity; no native numerical execution, finite test counts, classical comparison, formal proof tool, or independent review asserted. No new numerical field generated outside BRC. The original frozen engine's admissible Q_W/J_W domain and actual diagonal-weight structure must be verified against the source ZIP before any applied claim. Metadata read confirms ZIP identity/size only. The earlier prefix proof and historical timings retained, not rerun.

Next when allocated: retrieve/hash/extract original ZIP and inspect actual FusedBudget Q_W/J_W interface, epsilon threshold/debit/fallback, and bit access representation. Test first a small typed-BRC batch with interval metadata and event scores compared to original exact aggregate. Then run predeclared full laws, until-factor tapes, full cost including cache creation. A failed or slower result is informative and must be preserved. No change to P000, other owners, original task state, or schedule.
