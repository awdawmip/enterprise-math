<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-RH-CRITICAL-JOINT-ENERGY-20261212",
  "title": "Joint energy of the optimized critical triprime profile and other complete layers",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "At the optimized square-root cutoff the prime–triprime X/log X term vanishes. The triprime profile still has positive X/log²X energy. Which other genuine layers cancel or retain that profile?",
  "next_action": "At xi_star, derive the signed projection of the complete five-factor layer or another explicit nontrivial group onto log(t) minus its chi-mean, including the arithmetic error.",
  "dependencies": [],
  "source_refs": [
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/REPORT.md",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/REPLAY_DEPENDENCIES.json",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/shifted/SHIFTED_CRITICAL_CUTOFF_AND_RESIDUAL_VARIANCE.md",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/critical/CRITICAL_HALF_COMPLETE_TRIPRIMES.md",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/critical/TRUE_LOCAL_INVERSION.md",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/COMPLETE_FIXED_FACTOR_LAYERS.md",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/generating/COMPLETE_LAYER_GENERATING_FUNCTION.md",
    "https://github.com/awdawmip/enterprise-math/blob/97615c4bf1bcb59e2fd971c5eac726e1f0537b0c/research_notes/portable_direct/rh_true_blocks_integer_energy_dickman_second_order_20261205_e7559a/sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md",
    "https://github.com/awdawmip/enterprise-math/blob/97615c4bf1bcb59e2fd971c5eac726e1f0537b0c/research_notes/portable_direct/rh_true_blocks_integer_energy_dickman_second_order_20261205_e7559a/arithmetic/ROUGH_ALMOST_PRIME_SIGNS_AND_POSITIVE_BLOCK.md",
    "https://github.com/awdawmip/enterprise-math/blob/b7c8be09238427d5cfd6abddf3b1a958038e2292/research_task_records/RS-RH-COMPOSITE-ROAD-ANCHORED-COHERENCE/TP2-18F1587AE8A5F365AE29.json"
  ],
  "evidence_status": "SOURCE_BACKED_OPEN_QUESTION",
  "last_progress_ref": "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/REPORT.md",
  "last_progress_at": null,
  "hard_block": null,
  "tags": [
    "RH",
    "composite-road",
    "fixed-kernel",
    "critical-joint-energy"
  ],
  "claim_lease_minutes": 120,
  "created_by_role": "RESEARCHER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-RH-CRITICAL-JOINT-ENERGY-20261212",
  "parent_objective_id": "OBJ-RH-COMPOSITE-ROAD-UNIFORM-ENERGY",
  "identity_policy": "AUTO_RESOLVE_OR_ALLOCATE",
  "final_response_identity_policy": "INHERIT_GLOBAL",
  "identity_lane": "RH-COMPOSITE-ROAD",
  "origin_kind": "DIRECT_USER_DIRECTION",
  "task_lineage": "CONTINUATION",
  "parent_task_id": "RS-RH-COMPOSITE-ROAD-ANCHORED-COHERENCE",
  "successor_gate": {
    "new_information_gap": "Resolve a genuine inter-layer contribution at the scale of the nonconstant critical triprime profile.",
    "why_parent_result_does_not_close_it": "The parent preserves anchored correlation, while the directed calculation resolves a single triprime norm and only the leading prime cross term. Neither yields a signed pairing with another complete factor layer.",
    "discriminating_outcomes": [
      "A rigorously quantified reduction or cancellation of the centered triprime energy for an explicit group.",
      "A positive residual coefficient or larger-order obstruction for that group, with all excluded layers identified."
    ],
    "kill_condition": "Discard a claimed cancellation based on a vanishing first mixed coefficient alone, a fitted surrogate, or the tautological definition of a group as the negative of the known profile.",
    "alternative_route_or_free_exploration_considered": "Joint arithmetic analysis and direct signed correlations are both admissible. Further scalar tuning alone cannot remove the window variance in (7.4)–(7.5).",
    "why_new_stage_or_task_is_better_than_same_task_or_closure": "A genuine layer pairing has a distinct arithmetic scale and can be determined without an infinite-frequency construction or a growing-layer uniformity theorem."
  }
}
-->

# Joint energy of the optimized critical triprime profile and other complete layers

## Question

Which actual complete layers offset the optimized triprime contribution? This is a continuation of the signed-correlation question for the fixed arithmetic kernel. Keep the parent rational-frequency kernel and this layer pairing distinct.

## Common observer and scope

Use the fixed-axis auxiliary scalar observation in Heartbeat X6 under P000. Keep its original arithmetic data and domain. No native reconstruction or RH premise is needed. The scientific input is the directed work recorded in research_activity_records/RA-D2F111EA1C0D4B1DBEFBC1B4.json at checkpoint r22-complete-layers-critical-cutoff-20261208. The frozen report is [the December 8 report](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/REPORT.md), especially §§1 and 9. Its SHA-256 is 577b5c68cd30a06b6b3a92ddd30f010aade466358e6c88d5c9dc5e37e373b068. The publication's parent identifies the related open research question. The checkpoint supplies the formulas and their stated author evidence. No completion or review of an earlier task is presumed.

Let \(X=2^k, L=\log X, s=\log 2, z=L/60, W=\prod_{p\le z}p\). Fix \(R,W\) across \(x=Xt\), \(1/2\le t\le2\). In (1.1)–(1.4), retain the ordinary prime group \(P\), the exact inner coprimality in \(L_R\) and the kernel \(\Omega_x(n)\) with its true endpoints and reciprocal weights. Thus
\[
 A_j(x)=\sum_{\substack{(n,W)=1\\\nu(n)=j}} L_R(n)\Omega_x(n),\qquad F=P+\sum_{j\ge2} A_j .
\]
Here \(\nu\) counts prime factors with multiplicity. The integer background in \(G\) is complete. State any transfer to \(G\) separately with its costs. The full signed off-diagonal estimate and the negative-node power saving remain open.

## Critical scale

Set \(c_S=\gamma_E+\sum_p\log p/[p(p-1)]\), \(\xi_*=-c_S-19/24+7s/4\) and \(R=\lfloor e^{\xi_*}\sqrt X\rfloor\). Write \(A_3=A_{3,\xi_*}\) and use this same cutoff for every group. For the exact \(\chi\) of §1 put \(M_i=\int\chi(t)(\log t)^i\,dt\), \(h(t)=\log t-M_1/M_0\). The shifted proof (1.3)–(1.7) gives
\[
 A_3(Xt)/(Xt)=\zeta(2)s h(t)/L+o(1/L),\qquad
 L^2 E_\chi(A_3)/X\to M_*=\zeta(2)^2s^2\int\chi h^2>0.
\]
Only the \(X/L\) coefficient of the doubled prime–triprime term has been removed. Its lower-order contribution cannot simply be set to zero.

## Output and decision

Choose a nonempty explicit group \(B\) of other complete layers, defined by actual arithmetic membership. The first test is \(B=A_5\), since the odd linear coefficient vanishes at \(1/2\). Other groups are admissible. State the omitted part \(F-A_3-B\) and avoid defining \(B\) by prescribing its cancellation.

Determine the leading terms or decisive bounds for
\[
 \frac{L^2}{X}\,2\langle A_3,B\rangle_\chi,\qquad
 \frac{L^2}{X} E_\chi(A_3+B).
\]
Resolve the comparison with \(M_*\) or prove a larger-order obstruction. Keep the projection on \(h\) and its orthogonal remainder, or control both through an equivalent signed estimate. If a larger term is subtracted for analysis, restore its norm and mixed terms. Charge the true small factors, repeated powers, cutoff shells and the transfer from the continuous pairing to the closed integer sum using the actual masses at this cutoff.

Return a proof, the range and error of each estimate, and reproducible inputs for any computation. A quantitative noncancellation result for a specified group is useful. A partial return should identify the particular missing projection or norm bound. Neither a single-layer lower bound nor cancellation within a selected group decides the full energy. No growing-layer theorem is a prerequisite.

## Research value

Identifying the true cross term and the orthogonal error tests whether scalar optimization leaves a cancellable component and isolates which other layers are still needed.
