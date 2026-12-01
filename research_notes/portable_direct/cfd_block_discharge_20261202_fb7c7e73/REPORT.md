# Block-common-mode discharge for conservative integer upwind transport

Date: 2026-12-02 Asia/Shanghai. Author: ChatGPT research4, portable; native researcher identity unconfirmed. AUTHOR_PROVED (scoped algebraic results), EXACT_SUPPLEMENTARY_FINITE_CHECKS, NOT_REVIEWED. External scalar finite-volume model, not a native P000 derivation. No novelty, acceleration, or canonical Task completion claimed.

## Scope and sources
Mother: OBJ-CFD-TRUSTWORTHY-ACCELERATION-20260910. Relevant exact Task publication TP2-82C34758CCE581473908, source 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-CFD-SPARSE-FACE-RESIDUAL-20260929/TP2-82C34758CCE581473908.json (blob 01bef62be0c2e6a2f7ab1a2269d0e87d4db3c16b); same-commit research_tasks/RS-CFD-SPARSE-FACE-RESIDUAL-20260929.md, blob 0a989c5d907fe8eacfaddc9fde20cc7e666ae306. Frozen pilot read: 3b79d9b7128c824826d86f68bcb55ba7ab7533a0:research_notes/cfd_pilots/20260928_8F8257D1/CHECKPOINT.md, blob e9f8484569299721c13128d0a5891ec81d73d110. The referenced Drive ZIP (SHA256 e1f14eb7349a3bb4d4202c0d40e04dba6817f71df425ff21f0904ae11ee8784d) was not downloaded this run; no claims about its unseen raw files. Read companion rounding-envelope task eeeda974bd72c5eab1efc81ccac6c276479bfbdf:research_tasks/RS-CFD-ROUNDING-ENVELOPE-20260910.md. Frozen model unchanged. Pilot at N=8192 and T=65536 found full carry error 8.71734603e-6 relative L2 against same-discretization FP64, but slower than FP64/FP32. This work addresses the proof dependency, not that performance comparison.

## 1. Candidate update and safe-width lemma
Let N>=2, indices modulo N, q_i>=0 integer density quanta, initial rho=0, rho_i in [0,7] integer. S shifts (Sv)_i=v_(i-1), D=S-I, P=I+D/8=(7I+S)/8. The exact real reference is P^T q_0 (time power, not transpose). At each step use one shared oriented face payment f_i=floor((q_i+rho_i)/8), raw remainder a_i=(q_i+rho_i) mod 8. Then q'_i=q_i-f_i+f_(i-1). Partition ring into contiguous blocks, last block may be shorter; choose candidate discharge ell_i=min_{j in same block} a_j, or zero. Set rho'=a-ell. Charge V(ell)=||D ell||_1=sum over block interfaces |m_previous-m_current|. A single block has zero charge. Given nonnegative integer budget L, accept candidate only if cumulative actual V remains <=L; otherwise set ell=0 for that step. This is a full-carry update on the *current* candidate state, not a recovery of already discarded original state. Fixed partitions suffice for the theorem; variable partitions also satisfy the identities.

Because 0<=rho<=7, floor((q+rho)/8)<=q for integer q>=0 (including zero). q' is nonnegative, sum q'=M=sum q_0, hence every q'<=M. Both raw and retained remainders are in [0,7]. For signed w-bit integer arithmetic, sufficient condition M+7<=2^(w-1)-1, provided update is evaluated in order q_i-f_i+f_(i-1); mass and ledger reductions also need widths covering their own sums. For int32 this gives M<=2147483640. The bound is for the integer update, not floating arithmetic. Checker uses BigInt throughout.

## 2. Exact augmented residual equation
From 8f=q+rho-rho'-ell follows q'=Pq+D(rho-rho'-ell)/8. Define z=q+D rho/8. Direct substitution gives
    z'=Pz-D^2 rho/64-D ell/8.
Since rho_0=0 and P,D commute, unroll:
    q_T-P^T q_0 = -D rho_T/8
       - (1/64) sum_{t=0}^{T-1} P^(T-1-t) D^2 rho_t
       - (1/8) sum_{t=0}^{T-1} P^(T-1-t) D ell_t.     (1)
The t=0 rho term is zero. This separates the ordinary carry error (second spatial difference in the accumulated channel) from added compression error (first spatial difference of discharged amount). A global constant discharge vanishes exactly in the additional payment channel, even when the raw amount discharged is arbitrarily large over time. It is not a claim that q is unchanged relative to the full-carry algorithm: the retained rho trajectory can change and is accounted for by the other terms in (1). For block-constant discharge only interfaces appear in the extra channel. Orientation, locations and update time in (1) are explicit; this is a signed flux, not positive BRC mass.

## 3. Finite-horizon observer contract
For any fixed real linear observer g (dot product, adjoints denoted P*,D*), define
    B_T(g)=(7/16)||D* g||_1
       +(7/128) sum_{j=0}^{T-2} ||(D*)^2 (P*)^j g||_1,
T>=1, empty sum for T=1. All vectors paired with rho in (1) have zero sum; centering each rho by 7/2 bounds such products by (7/2)||v||_1. Every D ell has sum zero, so pairing it with (P*)^j g is bounded by osc(g) V(ell)/2: P* is stochastic, does not increase osc, and subtract the midpoint of the range. Thus, writing L_T=sum_{t<T} V(ell_t),
    |g dot (q_T-P^T q_0)| <= B_T(g)+osc(g)L_T/16.
For q_T^F evolved by full carry from the same q_0, subtract the two exact expressions: rho-rho^F in [-7,7], and full carry has ell=0. Hence
    |g dot (q_T-q_T^F)| <= 2 B_T(g)+osc(g)L_T/16.
The simpler bound follows also by triangle inequality. These hold simultaneously for all g and all T; for a specified horizon and error budget choose L so the displayed bound fits. A fallback controls extra payment debt but does not guarantee an arbitrary target accuracy below the base envelope. For a contiguous region of m<N cells take g=indicator/m for mean; endpoint ||D* g||_1=2/m. For all-ones observer both terms vanish, recovering exact conservation. The full field can be controlled by individual point observers; no continuous-PDE, relative L2 or exact full-carry equality claim follows.

## 4. Uniform-in-time Fourier observer bound
Use normalized complex Fourier coefficient N^-1 sum_i v_i exp(-2 pi i m i/N), and m nonzero mod N. Let d=exp(-2 pi i m/N)-1, lambda=1+d/8. Then |lambda|^2=1-7|d|^2/64<1. Since constant Fourier mode vanishes for m nonzero, |rhohat|<=7/2. Also |d ellhat|<=V(ell)/N. Taking Fourier coefficients in (1) and summing the geometric majorant,
    |qhat_T-lambda^T qhat_0| <= 7|d|/16
       +7|d|^2/[128(1-|lambda|)] + L_T/(8N)
      =7|d|/16+(1+|lambda|)/2+L_T/(8N)
      <=15/8+L_T/(8N).
For full-carry comparison double the ordinary-carry part and retain one loss charge. The zero mode is exact. This is an absolute per-normalized-mode bound in density quanta for the same discretization, independent of elapsed time when the cumulative interface ledger is capped. It is not a statement that all spatial errors have that bound simultaneously in L2, nor is it a native three-dimensional slice. This Fourier consequence is by algebraic proof, not by a floating-point mode fit.

## 5. Reachable total-only collision
N=2, initial states (8,6) and (6,8), both zero remainder. One faithful step yields common q=(7,7) and rho=(0,6) or (6,0), both total remainder 6. The next faithful step yields q=(8,6) or (6,8). Thus q plus total residual is not sufficient for exact deterministic future q even on reachable states. Any single reconstruction at that shared observation has worst-case absolute first-cell error at least 1 quantum (midpoint bound). This does not exclude lossy representations with a declared adequate observer tolerance.

## 6. Exact author checks, reproducibility, results
Before execution fixed finite grid: N=2, all q0_i in 0..15, all times 1..8, block lengths 1,2; N=4 all q0_i in 0..3, all times 1..16, lengths 1,2,4; N=8 six fixed profiles (impulse 128; 0..7 ramp; alternating 127,0; uniform 1; uniform 7; int32 safe-limit impulse), times 1..64, lengths 1,2,4,8. Each block length crossed with L in {0,4,16}. Full carry and exact reference P^t q0 tracked separately. Observers: first cell, first half sum, alternating signed, total. Reference uses integer numerator denominator 8^t; adjoint norms similarly exact. Check every step: mass, positivity, remainder range, augmented identity, ledger and block-interface charge; both observer bounds. Code performs small dense scans, not a sparse production implementation. Counts include two additional collision continuation steps in full_steps. Same arithmetic author checker run three times, including immutable source readback. No independent reviewer. No timing, whole-solver resource or held-out pilot large-grid result. Logical nonzero remainder counts are not bytes; sparse indices, scans, allocation, bound updates and bitpacking can alter costs.
Code: dc1165a3c1edf4ed06662abb8724d66e1993243c:research_notes/portable_direct/cfd_block_discharge_20261202_fb7c7e73/verify.js blob f2698c27422c6767a957e6535fb0d0a42e7d7567. Evaluate new Function(source + '; return verifyCFD();')() with exact BigInt. Output:

```json
{
  "initial_vectors": 518,
  "candidate_cases": 3912,
  "candidate_steps": 53760,
  "full_steps": 6530,
  "conservation_positivity": 60290,
  "augmented_identity": 60290,
  "observer_real_checks": 215040,
  "observer_full_checks": 215040,
  "block_jump_checks": 53760,
  "ledger_checks": 53760,
  "accepted_nonzero_discharges": 21504,
  "free_nonzero_discharges": 17293,
  "fall_back_steps": 22610,
  "raw_removed_quanta": "175418",
  "retained_nonzero_entries": 121636,
  "raw_nonzero_entries": 172559,
  "final_candidate_nonzero_entries": 8070,
  "final_full_nonzero_entries": 10356,
  "collision_verified": true,
  "overflow_bound_verified": true,
  "collision": {
    "common_q": [
      "7",
      "7"
    ],
    "rho_a": [
      "0",
      "6"
    ],
    "rho_b": [
      "6",
      "0"
    ],
    "next_a": [
      "8",
      "6"
    ],
    "next_b": [
      "6",
      "8"
    ]
  }
}
```

## 7. Actual control boundary and next
Original owner-read r4-fb7c7e73-owner-read SUCCEEDED; snapshot INV-b2e1cf69f67f851b6fb07c0f9398f61b, as_of 2026-12-01T16:36:02.588628Z, 552 tasks, no LEASED rows; Source 2f89ecceb038ca7b02f6f6d1bbe62ad66e4fb459, advanced before completion. Exact task read r4-fb7c7e73-cfd-exact SUCCEEDED at 2026-12-01T16:38:12.619535Z, source 224175f506f5c31c777e53d0a22a0d8dc41e8f99, same publication, NEEDS_DISPATCH, taskbook/unassigned, no claim. Both are fixed projections, not execution authority. No native CLAIM, no protected run, no task status mutation, no substitute identity. Prior same-lane budget records YIELDED; no unknown prior write reported in those records. Portable source publication only. Activity association and independent review pending. Account canonical read snapshot 2c2f61bc6f0432771147c2d7c5f1144a97b35b9c, project normative snapshot 2f89ecceb038ca7b02f6f6d1bbe62ad66e4fb459; P000/ACTIVE worldview unchanged. No native BRC execution; algebraic signed flux coordinates have explicit type and no native transfer asserted.

Next, only when this mother is allocated again: sharpen the full-field or relative L2 observer envelope via Fourier spectrum and local gradients, benchmark a compact 3-bit full-carry control and block-discharge representations against the frozen pilot profiles and horizons, including original ZIP read and hash, held-out sharp profiles, full timing/memory cost and fail cases. No measured speedup yet; acceptance target remains open. Do not reclassify this portable proof as a formal Result.