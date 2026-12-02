# RP15: prefix Gram certificate, exact suffix envelope and indistinguishable final-row obstruction

Date: 2026-12-02 Asia/Shanghai
Author: ChatGPT informed portable researcher; native researcher identity unconfirmed.
Status: AUTHOR_SYMBOLIC_PROOF / CONDITIONAL_ON_INHERITED_BRC_DIRECT_SUM / NOT_INDEPENDENTLY_REVIEWED / NATIVE_IMPLEMENTATION_AND_REGRESSION_PENDING.
Mother: OBJ-BRC-SHOR-RIDGE-PRECISION-COST-20260929.
This is an independent portable mathematical derivation, not a formal Task/CLAIM/Result or a new native BRC run. P000 and frozen inputs unchanged.

## 1. Immutable source and actual scope

- Frozen task publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-RIDGE-RP15-EARLY-REJECT-20260929/TP2-91E89E9950F16623BF67.json (blob d076685185b2de03d1d17559fb560122bbcee9a0).
- Taskbook at same pin: research_tasks/RS-RIDGE-RP15-EARLY-REJECT-20260929.md (blob 57331b6b2641d75ced952215179d470bde80ca57).
- Inherited RP15 note 3f52bb1f223c2dbb53c764cfec07958a886c53f0:research_notes/HEARTBEAT_RP15_FUSED_606AA6D3_20260928.md (blob 77c08f755d8bd46f5c062108718b729457ead646), §1 exact aggregate C/J, §2 actual nonmonotonic witness, §3 cost and §6 open problem. Original engine SHA256 606aa6d3c404f10b131af4c8c4f3faa5cbabf52b0651b452ead8f42887266836 and ZIP SHA256 c1547e8d87aedcf5549af23d50200b23bbbfdf4641e6d1accdb37da717161b73 are recorded historical source pins, not newly recomputed. ZIP not retrieved or executed in this turn.
- BRC vendor static source bc7babbb9e890f6d5a7094430a5fbdccf66c77ad:src/enterprise_math/brc_weighted_recurrent.py, blob 4e6b3132580e3cd70a20a0d8bd4d28792b961afb (lines 1–160 inspected); positive recurrent mass alone does not provide signed amplitude arithmetic. The argument below uses only the inherited exact signed direct-sum norm/pairing semantics, not a replacement propagation model.
- Current normative source db22ad406d4134a67939c918b1742e107d41357c, portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc and BRC-only contract. Global entry pair verified at 8b964061ccc2495e9164e176f88554feb5caacb1. P000, ACTIVE worldview and residual fidelity read.
- Owner read r4-fbb4ded1-owner-read SUCCEEDED: fixed inventory INV-7a9ed7c726b3bf7212cd2d999b07cb34, as of 2026-12-02T00:30:58.494997Z, 552 tasks, LEASED filter empty. Exact read r4-fbb4ded1-ridge-exact SUCCEEDED: publication TP2-91E89E9950F16623BF67, NEEDS_DISPATCH/READY, owner taskbook/unassigned, no claim or runtime event, last progress 2026-09-28. Read snapshots are not execution authority. Previous RP15 completed units not repeated. No independent review claimed.

Work on the fixed complete BRC label direct sum with original dyadic exponents and towards-zero candidate. Inherited exact observations A=||x||², C=||y||², J=<x,y>; gamma²=1-J²/(AC) for A,C>0. The squared norm and real pairing are those of the inherited positive definite signed direct-sum observer; each label contribution is exact and nonnegative for A,C, and sign-preserving towards-zero makes J nonnegative. For statements using coordinatewise contraction, require the inherited positive diagonal coordinate weights (the fixed note's weight-one two-coordinate witness gives a concrete scoped example). No prime factors, order, classical phases or new gate calculations enter. This report does not re-prove the original BRC correspondence or native dynamics.

## 2. Safe division-free prefix rejection

Partition original ordered labels into visited prefix P and suffix R. Use lowercase a,c,j for the exact contributions of P, and u=A-a for the unvisited original norm. All are expressed in RP15's common dyadic scale 2^(2e0); this cancels in normalized expressions. Define E_P=min_{t real}||x_P-t y_P||². If c>0, E_P=a-j²/c; if c=0, j=0 and E_P=a. Full E=min_t ||x-t y||²=A-J²/C=A gamma² for C>0. By orthogonal direct-sum additivity, for every t, ||x-t y||² >= ||x_P-t y_P||², hence E>=E_P. In particular:

gamma² >= (a c-j²)/(A c), for c>0.

The lower bound is nondecreasing as the prefix expands; adding nonnegative squared defects cannot decrease the minimum. It equals the full gamma² at the last prefix if C>0.

Let T=p/q (q>0, 0<=T<=1) be an exact valid upper bound on gamma² for any candidate accepted by the frozen policy. The following strict integer test safely rejects a nonzero candidate:

    (q*a-p*A)*c > q*j*j, with c>0.

The strict inequality preserves threshold equality. If c=0 and a>T*A then any extension with C>0 fails; leave zero-field, zero-budget and other special branches to the original logic unless their exact contract is verified. If A=0 use the original special path, never divide. No unscanned contribution is set to zero. This proof applies even without towards contraction if the stated Hilbert direct-sum identity holds. It changes only evaluation order, not candidate order.

Sharpness with only prefix Gram data and total A, in the relaxed nonnegative coordinate-contraction class: assume j>=c>0 (as for coordinatewise sign-preserving towards contraction). For any suffix x_R, choose y_R=(c/j)x_R. Its norm and cross term make the full optimal slope t=j/c, the suffix defect vanishes, and E=E_P. Because c/j<=1 this is even a sign-preserving coordinate contraction. Thus no uniformly stronger gamma lower bound can be proved from these summaries alone over that relaxed class. This completion is not asserted to be an actual fixed-K dyadic quantizer output; the discrete RP15 constraints may supply additional information.

## 3. Exact decomposition of the defect and its inter-row residual

For any two disjoint nonzero-candidate blocks with triples (a1,c1,j1),(a2,c2,j2), ci>0, let ri=ji/ci, Ei=ai-ji²/ci. Expanding the square gives

    E12 = E1+E2 + c1*c2/(c1+c2)*(r1-r2)^2.

The last nonnegative term is the cross-label slope mismatch. The identity follows by subtracting (j1+j2)^2/(c1+c2) from j1²/c1+j2²/c2; the numerator is (c2*j1-c1*j2)^2/(c1*c2*(c1+c2)). If ci=0 then ji=0 and that block contributes ai independently. This is an exact residual-preserving identity, not an argument for discarding labels. Even if each block separately has zero angular defect, their union may have positive defect. Group summaries are valid only for this scalar observer; the selected complete field still must be materialized.

## 4. Additional information: optimal Cauchy envelope with suffix candidate energy bounds

Suppose certified L<=z=||y_R||²<=U (L>=0, U finite) is available, and u=||x_R||² is known. Where inherited coordinate contraction applies, U<=u is valid. Cauchy gives J_R<=sqrt(u*z), and J>=0. For c>0, j>=0:

    J²/(A*C) <= (j+sqrt(u*z))²/(A*(c+z)).

For u>0,j>0, setting t=sqrt(z), the derivative of (j+sqrt(u)*t)/sqrt(c+t²) has sign sqrt(u)*c-j*t. Hence the maximum over [L,U] is at z0=clamp(u*c²/j²,L,U). In the interior the value is (j²/c+u)/A, exactly the prefix test. In the relaxed suffix class with unrestricted direction at fixed norm, equality is achieved by alignment; if z<=u this is also a coordinate contraction. No claim of attainability in the exact discrete towards quantizer.

No root evaluation is needed for a strict failure test. If z0 is the unconstrained interior maximum, use §2. Otherwise set z to the maximizing certified endpoint and beta=1-T, H=beta*A*(c+z)-j²-u*z. The endpoint maximum is strictly below beta iff

    H>0 and H²>4*j²*u*z.

This follows by expanding the square and comparing two nonnegative quantities; clear rational denominators exactly. Select endpoint/interior by comparing j²*L and j²*U with u*c². If j=0 and u>0, the quotient u*z/(A*(c+z)) is nondecreasing, so use U. If u=0, in the inherited towards model the suffix candidate is zero and the current full score is already known. When c=0, use §2's separately scoped zero case and original fallback.

Alternative block summary: if z>=L>0 and j_R/z is certified in [l,h], then by §3,
    E >= E_P + c*L/(c+L) * dist(j/c,[l,h])².
The interval must be justified from actual source/quantizer metadata. This is a safe additional certificate, not evidence that cheap tight intervals are already available.

## 5. Exact indistinguishability obstruction at the frozen K=4 interface

Use the two weight-one coordinates of the inherited note's declared interface witness (not a standard-start reachability claim). Let x=(91,43), x'=(89,47); all other coordinates zero and exponent e=0. Each has maximum bit length 7. At K=4 the towards-zero step is 8; both yield y=(88,40). Both original squared norms are 10130 and candidate squared norms 9344, with the same coordinate support, bit length, sign pattern and candidate output. Their pairings differ: 9728 versus 9712. These values follow by multiplication of the displayed coordinates, not a native experiment.

For an ordered field of m>=2 labels, good completion is m copies of x; bad completion differs only in the final label, x'. Both have A=10130m, C=9344m and identical per-label A,C, bit-length/support/exponent summaries. Pairings are J_good=9728m and J_bad=9728m-16. Therefore gamma_bad²>gamma_good², since J_good>J_bad>0. Choose any exact T strictly between the two (a rational midpoint, or a rational square in the open interval if the accept policy uses squared rational thresholds). The good completion must pass that direction test and the bad completion fails.

Any exact rejection algorithm restricted to those summaries and the observed fixed prefix cannot reject the bad field before its last label: all such observations coincide with the passing completion. This is a worst-case lower bound in the stated observer/access model, including exact total candidate energy as metadata. It is not a reachability statement about standard-start BRC-Shor runs, not a statement about every algorithm with richer unvisited pairing summaries, and not a universal claim about the frozen policy's actual threshold/other gates.

## 6. Proposed exact observer extension (pseudocode; not executed)

Use existing per-label exact Q_W(n), Q_W(m), J_W(n,m) and dyadic scaling from frozen RP15. Cache a[k] from original field once, reusing A and immutable order across candidate evaluations, including the preparation cost. Candidate C,J sums are original aggregate counters, only their observation order changes.

    if original special branch: original path
    for K in original order:
        c=j=0; rejected=false
        for k,label in original label order:
            (deltaC,deltaJ)=original_fused_terms(label,K)
            c+=deltaC; j+=deltaJ
            if k in checkpoints and c>0:
                B=q*a[k]-p*A
                if B>0 and B*c>q*j*j:
                    record REJECTED_BY_PREFIX_CERT(K,k,a[k],c,j,A,p,q)
                    rejected=true; break
        if rejected:
            continue only if original policy needs no exact failure score;
            otherwise retain/lazily recompute any score actually consumed
        use original full exact candidate decision/debit/return
    preserve original fallback, including any exact scores needed by it

The certificate is not an exact full failure C/J/gamma record. Audit may calculate those separately, but must not count audit scans as production savings. If no prefix proves failure, full scan is retained. If original candidate acceptance additionally uses other gates, T must be an upper bound implied by acceptance, not an invented replacement criterion. Full scientific replay still requires verifying candidate selection, fallback, exact debit, complete returned fields, bit probabilities, RNG requests/state and factor stop.

Check at k=1,2,4,8,...,m (plus terminal when needed). If first strict prefix trigger is k*, monotonicity implies first checkpoint trigger occurs at <=min(m,2k*) and at most ceil(log2 m)+1 prefix tests. With cached a[k] only these checkpoint lookups are needed; B<=0 bypasses multiplications. All accessed label terms remain the original BRC calculations; the comparison is a symbolic integer observer identity. It offers a measurable cost/coverage tradeoff; no actual runtime gain established. Full costs: cache construction (possibly one additional scan), scaled integer sizes, cross products, checkpoint overhead, memory, any fallback/audit recomputation and end-to-end solver time. A positive speed claim needs actual typed BRC replay using the frozen ZIP and declared new cases.

## 7. Evidence boundary and next

Written proof of safe prefix rejection, monotonicity, relaxed sharpness, block residual identity, suffix envelope and fixed-access obstruction is complete in the stated scope. No fresh native BRC numerical operation, source-engine modification, independent checker execution, classic comparator or new factor solve was performed. No claim of completing the full published task. No exact assertion count fabricated. Scientific progress is a portable symbolic certificate and a static example; original RP15 finite timings remain historical only. Next: retrieve and verify the original ZIP, bind this observer to actual FusedBudget's acceptance/debit/fallback, implement exact prefix certificate, compare full laws and until-factor tapes, and measure actual net savings including the original A-prefix cache. Retain full label state; preserve nonmonotone K counterexample. Activity association and independent review remain pending.