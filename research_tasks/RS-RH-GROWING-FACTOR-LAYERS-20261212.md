<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-RH-GROWING-FACTOR-LAYERS-20261212",
  "title": "Uniform arithmetic errors and the signed tail for a growing number of prime-factor layers",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "At R=floor(X^(2/3)) the fixed-j asymptotics and entire coefficient sum leave the simultaneous arithmetic error and signed remainder beyond J(X) uncontrolled at an explicit rate.",
  "next_action": "Use (2.4)–(2.8) to bound one true boundary contribution with its full j-dependence. Compare its partial sum to the coefficient tail at an explicit growing J(X).",
  "dependencies": [],
  "source_refs": [
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/REPORT.md",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/REPLAY_DEPENDENCIES.json",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/COMPLETE_FIXED_FACTOR_LAYERS.md",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/generating/COMPLETE_LAYER_GENERATING_FUNCTION.md",
    "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/critical/TRUE_LOCAL_INVERSION.md",
    "https://github.com/awdawmip/enterprise-math/blob/e9bc54b41c00bf6def246ab8fcdaa30d30e6338d/research_notes/portable_direct/rh_semiprime_entropy_fixed_factor_residual_spectrum_20261205_e7559a/FULL_SEMIPRIME_ENTROPY_AND_SIGNED_BLOCKS.md",
    "https://github.com/awdawmip/enterprise-math/blob/e9bc54b41c00bf6def246ab8fcdaa30d30e6338d/research_notes/portable_direct/rh_semiprime_entropy_fixed_factor_residual_spectrum_20261205_e7559a/joint/ALL_ORDER_CENTERING_AND_JOINT_RESIDUAL.md",
    "https://github.com/awdawmip/enterprise-math/blob/97615c4bf1bcb59e2fd971c5eac726e1f0537b0c/research_notes/portable_direct/rh_true_blocks_integer_energy_dickman_second_order_20261205_e7559a/arithmetic/ROUGH_ALMOST_PRIME_SIGNS_AND_POSITIVE_BLOCK.md",
    "https://github.com/awdawmip/enterprise-math/blob/b7c8be09238427d5cfd6abddf3b1a958038e2292/research_task_records/RS-RH-COMPOSITE-ROAD-ESCAPING-TAIL/TP2-C026B13F6E5D1516A91C.json"
  ],
  "evidence_status": "SOURCE_BACKED_OPEN_QUESTION",
  "last_progress_ref": "https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/REPORT.md",
  "last_progress_at": null,
  "hard_block": null,
  "tags": [
    "RH",
    "composite-road",
    "fixed-kernel",
    "growing-factor-layers"
  ],
  "claim_lease_minutes": 120,
  "created_by_role": "RESEARCHER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-RH-GROWING-FACTOR-LAYERS-20261212",
  "parent_objective_id": "OBJ-RH-COMPOSITE-ROAD-UNIFORM-ENERGY",
  "identity_policy": "AUTO_RESOLVE_OR_ALLOCATE",
  "final_response_identity_policy": "INHERIT_GLOBAL",
  "identity_lane": "RH-COMPOSITE-ROAD",
  "origin_kind": "DIRECT_USER_DIRECTION",
  "task_lineage": "CONTINUATION",
  "parent_task_id": "RS-RH-COMPOSITE-ROAD-ESCAPING-TAIL",
  "successor_gate": {
    "new_information_gap": "Determine an effective joint scale for the number of retained factor layers and the unretained signed mass in the original dyadic window.",
    "why_parent_result_does_not_close_it": "The parent concerns the escaping horizon of a road energy. The directed fixed-kernel work gives a limit for each fixed layer and a tail only for limiting coefficients. These limits do not control a simultaneous moving cutoff.",
    "discriminating_outcomes": [
      "A quantified all-window estimate for explicit divergent J(X) with both arithmetic and tail decay.",
      "A rigorous obstruction to a specified growth/rate pair or a precise failure of a proposed majorant, distinguished by logical scope."
    ],
    "kill_condition": "Retire an estimate that exchanges the fixed-j and moving-J limits without a summable error or assigns coefficient decay directly to the true high layers.",
    "alternative_route_or_free_exploration_considered": "The ungrouped all-order estimate for F and a direct signed-tail analysis remain available. Neither a finite coefficient table nor a bare diagonal subsequence gives the requested rate.",
    "why_new_stage_or_task_is_better_than_same_task_or_closure": "The factor-count cutoff has its own small-prime faces and multiplicity errors. It can be investigated without changing the earlier horizon problem or awaiting an energy theorem."
  }
}
-->

# Uniform arithmetic errors and the signed tail for a growing number of prime-factor layers

## Question

For \(R=\lfloor X^{2/3}\rfloor\), how many complete composite layers can be retained with a quantitative error valid in the whole window? This continues the tail-control question on a different cutoff. A bound here does not by itself control the parent horizon in \(N\).

## Common observer and scope

Use the fixed-axis auxiliary scalar observation in Heartbeat X6 under P000. Keep its original arithmetic data and domain. No native reconstruction or RH premise is needed. The scientific input is the directed work recorded in research_activity_records/RA-D2F111EA1C0D4B1DBEFBC1B4.json at checkpoint r22-complete-layers-critical-cutoff-20261208. The frozen report is [the December 8 report](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/REPORT.md), especially §§1 and 9. Its SHA-256 is 577b5c68cd30a06b6b3a92ddd30f010aade466358e6c88d5c9dc5e37e373b068. The publication's parent identifies the related open research question. The checkpoint supplies the formulas and their stated author evidence. No completion or review of an earlier task is presumed.

Let \(X=2^k, L=\log X, s=\log 2, z=L/60, W=\prod_{p\le z}p\). Fix \(R,W\) across \(x=Xt\), \(1/2\le t\le2\). In (1.1)–(1.4), retain the ordinary prime group \(P\), the exact inner coprimality in \(L_R\) and the kernel \(\Omega_x(n)\) with its true endpoints and reciprocal weights. Thus
\[
 A_j(x)=\sum_{\substack{(n,W)=1\\\nu(n)=j}} L_R(n)\Omega_x(n),\qquad F=P+\sum_{j\ge2} A_j .
\]
Here \(\nu\) counts prime factors with multiplicity. The integer background in \(G\) is complete. State any transfer to \(G\) separately with its costs. The full signed off-diagonal estimate and the negative-node power saving remain open.

## Output and decision

Use \(c_j=c_j(2/3)\) from (2.1)–(2.2). Give explicit functions \(J(X)\to\infty\) and \(\eta(X)\to0\) and prove, for all sufficiently large dyadic \(X\),
\[
 \sup_{1/2\le t\le2}\left\{
 \sum_{2\le j\le J(X)}
 \left|\frac{A_j(Xt)}{Xt}-2s\,c_j\right|
 +\left|\frac{\sum_{j>J(X)}A_j(Xt)}{Xt}\right|
 \right\}\le \eta(X).
\]
A useful test is \(J=\lfloor 2\log L/\log\log L\rfloor\) and \(\eta=L^{-1+o(1)}\). This pair is conjectural. A different quantified pair can settle the main question. A total-mass subtraction is valid with a proved rate for the same \(R,W\) and observer. Exhibit the arithmetic errors, the analytic coefficient tail and the residual signed tail separately.

Control the dependence on \(j\), including counting conventions for repeated primes, the low-prime faces, the divisor cutoff and its floor, the local coprimality errors and any prime-sum replacements. If using a second term, display the wheel contribution and check the complete coefficient sum before inferring stronger decay.

Return a derivation with all quantifiers, error dependence and reusable checks for any computation. A proved violation of a named rate is a scoped negative result. Failure of an upper-bound method alone leaves the rate open. A partial return must locate the missing inequality and preserve the strongest established range. The critical-cutoff sibling can proceed independently.

## Research value

An effective common layer range would connect the coefficient sum to the actual signed composite observation and locate the first error limiting a longer truncation.
