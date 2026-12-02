# RP15 native grouped-cap BRC observer: exact replay and negative microbenchmark

Progress-Event-ID: onhour-932b50b8-rp15-grouped-replay
Researcher: EM-ENTERPRISE-9C9163 / TASK_RESEARCH
Activity: RA-629C868A22A736334628BEFA; session MCP-de3e5bafb24f43f4a5e6285e7601676a; portable only, no formal CLAIM/run, no Result or review.
Mother: OBJ-BRC-SHOR-RIDGE-PRECISION-COST-20260929.
Platform run: 932b50b8-2ac0-8333-964e-fbe5467a96be; reserve readback 969b7cc112f3507b9b1c84f8332fdb53a8b7c5ad; start readback bd31bc03066f4274f916242c44d321e9383e5fe4. Nominal scientific start 2026-12-02T18:59:21.401Z.
Prior own release #6801, recovery #7167 verified; #7169 is pending read-only recovery_status, not an unknown mutation. No new native claim or task state mutation. Preserve original owner lane RIDGE-RP15-C97134.
Global canonical read ed0e0fa90039f71aee4cdcbde6b9ac7ec3831fb5; global P000 V4 projection checked, Source P000 V5 and five companion file pins checked against startup package. HEARTBEAT_BRC_ONLY_ARITHMETIC read and respected. No classical phase computation, no new reference target.

## Frozen sources and actual native input

- Previous frontier d656991f99c8f4527c395b633ae1a916cb8ef1a5:research_notes/portable_direct/2026-12-02_r6_rp15_interval_slope_bitplane_849caa13.md (blob 9120ff1275933dd9cd5b959053c7f8fbe764dd48), especially exact bitplane observer and interval bound.
- Taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-RIDGE-RP15-EARLY-REJECT-20260929.md (blob 57331b6b2641d75ced952215179d470bde80ca57); publication TP2-91E89E9950F16623BF67; no alteration or acquisition.
- Original result note 3f52bb1f223c2dbb53c764cfec07958a886c53f0:research_notes/HEARTBEAT_RP15_FUSED_606AA6D3_20260928.md.
- Actual ZIP retrieved via authorized Drive files materialization, file ID 1jnfc8MTaYTtxyPsL3WTzCN059TZxT3Dn, 85,191,935 bytes. Downloaded bytes SHA256 c1547e8d87aedcf5549af23d50200b23bbbfdf4641e6d1accdb37da717161b73 equals prior recorded pin and current Drive metadata. Validated archive paths and extracted 1161 entries. Original restore_verify.hashes() passed all 1010 parent and 150 manifest entries. Frozen engine.py SHA256 606aa6d3c404f10b131af4c8c4f3faa5cbabf52b0651b452ead8f42887266836; actual stage45/vendor/brc_weighted_recurrent.py SHA256 7520822074b8f29e1c54f57b9543c043202db8bd7c6e27f3f1d6176028ac4a26.
- Actual original build() regenerated b12 bank, closed 13-dimensional rank and 18-replica carrier. Each of the two processes recorded 1415 original BRC core calls during build. No invented phase, samples or operator.
- Existing 98 actual raw packets (MICRO_REAL_FIELDS.json.gz), history h, integer row n/e, A, remaining ticks, frozen original cert; 3 original benchmark cases, first seed each for separate until-factor replay. Inputs not independent holdout.

## Exact grouped-cap observer (new implemented specialization)

For each row w with signed integers n_i, exponent e_w, b=maxbits(n), weight W_i from actual Replica.weights (2 at index 2, 6 at index 14, 1 otherwise on the retained indices), define v=abs(n_i), and for ascending original caps K_j:
s_j=max(0,b-K_j), p_j=(v>>s_j)<<s_j; p_{-1}=0, d_j=p_j-p_{j-1}. Same-sign towards quantization means C,J use v,p_j without changing signed row storage. Let e0=min(e_w). Accumulate only nonzero cap events:
D_C[j] += W_i*d_j*(p_j+p_{j-1}) << (2*(e_w-e0))
D_J[j] += W_i*v*d_j << (2*(e_w-e0)).
Then C(K_j)=2^(2e0)*sum_{k<=j} D_C[k]; J(K_j)=2^(2e0)*sum_{k<=j} D_J[k].
Proof: p_j^2-p_{j-1}^2=d_j(p_j+p_{j-1}), v*p_j-v*p_{j-1}=v*d_j; sum over cap events and all components/rows. Start first visible cap via bisect_left(caps,b-bit_length(v)+1); v=0 omitted only from these quadratic observer sums. Retain all raw rows and signs and materialize selected field using original canonical transformation. No monotonicity of gamma, no candidate/fallback/allowance/debit change. The exact original FusedBudget.finish_budget is copied by inspect and only C/J and delayed selected materialization replaced. Generated method SHA256 22114e4dc347e47edf4231d0fee2e25d5bd7b79e65484169a1ba4df93cd3bfc8. Original frozen files unmodified.

## New actual results

Run replay.py with python -S -B replay.py alongside frozen/RP14_Run (extracted original ZIP), and solve_replay.py similarly. Exact executed script bytes verified by local Git blob vs remote immutable readback:
- replay.py 9eec5c87e442adf8d3c970527b0f703e68242aab blob a0381471afd48ac4f0dde3a08d1a7203ced16cee SHA256 7d52404175bc0438c137d34ea87a3f31a5f94c88662f86b2b0ebd39e20940482.
- solve_replay.py cbff1163c10699f32dab65ff381285a0f6ed909b blob 69d45b5a5d99c2d956670db31e13593bdb79b609 SHA256 dca0ad43b471a00a0dc1c0004ca1dd80677aca53a9e99b86ef528e752aab1909.
- result.json 5da4bbacbef840d92b7be1d21e3fedadfab14b28 blob 11b5837f64330a0078f2898aeb0a4676c185de10 SHA256 5558b79169e57b3394c5c303893177f6dba2e991f72965020665a02e26340215.
- solve_result.json 2c9e75b2fb831e2261c3d6f9fb5ee2886f800e83 blob fcb8d0eae9334e96e993932ef44efa446a4003c5 SHA256 19f2162f4842a654f04624a9a02b36dacc30cdca5b80c027b18afea61bc5dd3c.

All 98 complete native FusedBudget return tuples (selected row field, ticks, cert including candidate history) matched, and actual original certificate matched stored frozen cert for all 98. Every one of 98*11=1078 cap pairs C/J separately checked against original typed replica norm/inner of original toward rows, including unselected caps. Actual micro process total 2393 core calls. No whole-law enumeration this run.

Three interleaved paired micro repeats over the same 98 fields (ns): original 46121523, 54636787, 52090748; grouped 66754994, 72122166, 65868270. Median 52.090748 ms vs 66.754994 ms: grouped approximately 28.15% slower. Includes grouped all-cap preprocessing, same selected materialization and observer work; excludes bank rebuild shared between methods. This is a negative cost result, not a failed correctness claim. The naive full-cap ledger does speculative later-cap work that original first-pass termination avoids. Counts in JSON cover 4 evaluations of 98 packets (correctness pass + 3 timings); event counts are NOT comparable one-for-one to row visits. Do not infer asymptotic advantage.

Separate actual end-to-end original-seed replays on (143,2,16), (323,2,18), (391,2,18), first seed per case. Both old and new returned identical complete serialized result (all output certificates, RNG request sequence/state, history and stopping), also exact match to frozen parent record. Factors (11,13), (17,19), (17,23); stop output counts 3,1,1. Original vs grouped seconds 0.229863215/0.228770381, 0.108259187/0.106876718, 0.152816112/0.149312398. Single paired replay per case, not evidence of timing win; 7537 actual BRC core calls in this separate process. No changes to input N,a,t, cap grid, epsilon, policy, factor verifier or random tape. No claim of new factoring complexity. No fresh full-law enumeration or explicit early-rejection interval-slope implementation. Mathematical review UNREVIEWED, formal task not complete.

## Continuation packet

Completed, do not redo: retrieve frozen original archive; verify 1160 manifest/pin entries; bind actual diagonal observer and candidate/fallback/debit code; implement and test grouped cap ledger on all stored micro packets plus 3 original seed until-factor trajectories; preserve negative micro cost.
Remaining: early reject before complete observer evaluation under the exact original budget, with no loss of per-candidate exact certificates. Next exact action: replace speculative all-cap preprocessing by lazy bounded cap-block aggregation or a first-failure adaptive trigger, recording work paid for never-visited caps; compare to original first-passing policy on identical 98 packets and independently selected new cases before broader benchmark. Retain original native benchmark and full-law regression requirement for any candidate proposed for promotion. Do not present grouped-cap correctness as early-reject success or native performance gain. This turn leaves no protected native run to release. Formal native Result/review/admission remains pending.
