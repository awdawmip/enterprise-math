# T6 p13 Q12 split (3,9): length 1–3 shard and witness crosscheck
2026-11-30. Continuing Driver lane EM-DVR-DEBB5E, shared informed context; original author EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Not an independent decisive review or acceptance.

## Scope
Same positive integer exponent multisets, separate masses <=2331, equal H_j=sum(e/(e+1))^j for j=1..6, cancellation, earlier valuation and lower-Q exclusions and saturated local affine-kernel conditions as 1f3d2d04768bbf9b00891a68c8814302906d2965:research_notes/driver/2026-11-30_t6_p13_q12_split39_partial_coverage_and_missing_rows_audit.md. No H0 equality or maximum prime restriction. Reuse original GS completeness only within covered rows.

## Executed checks
Read immutable b93a866a620d3473582ab58ab8889110241fdfba:research_checks/T6_P13_Q12_SPLIT3_9_LEN1_3_SHARDED_AUTHOR_EXACT_CERT_20261125.json, blob 88dca4c100c4198d43281403cc1c147ca8c02850. Independently decoded base64 and gzip DEFLATE, CRC32 847996565, decoded length 11740. The decoded certificate contains 36 rows, 12 shards each, and three witnesses. Enumerated every nondecreasing partition Q of 9 of length 1–3 and P in {(3),(1,2),(1,1,1)} and verified exact distinct row coverage. Enumerated rosters of labels 1..12, nondecreasing within equal-q groups. Partitioned negative rosters by their first label (12 shards); for each negative roster counted all positive rosters, over-budget negative vertical mass and common-atom incidence by set intersection of 13q+r. Compared each of 3 counts for each of 432 shards (1296 exact comparisons). All matched. Original reported node and leaf sums checked, not re-executed. Totals raw 4650880, over 0, common included 621000, original searches 4650880, original nodes 9026729, leaves 3.
For every witness used w_r=13r-1, vertical cost c(q,r)=169q+13r-1, signed u_r, both masses, weighted squared norm and residual radius, and independent BigInt modular inverses for sum u_r*r^(-k)+sum_pos(13q+r)^(-k)-sum_neg(13q+r)^(-k) mod 13^k, k=1..6. All 18 residues zero.
|P|Q|masses|norm_sq|radius_sq|
|---|---|---|---|---|
|(1,2)|(1,1,7)|(3583,3543)|2999567|3042085|
|(1,1,1)|(1,2,6)|(3100,3755)|2479254|2645065|
|(1,1,1)|(2,3,4)|(4123,2788)|2892901|2926970|
Minimum max-side mass 3583; no budget-valid witness. No GS rerun.

## Combined frontier
Together with preceding 42-row crosscheck, 78/90 signed rows now fully coverage/witness crosschecked; raw 730377440, over 50324560, common included 386576416, original searches 680052880, nodes 1277589827, 188 witnesses and 1128 residues, minimum max-side mass 3283, zero budget-valid witnesses within covered domain. Missing unchanged: length5 rows0–8 (rows0–7 author-reported local completion, bytes missing; row8 uncertain), length9 rows0–2 (execution unverified). Raw 137876960, over 31018520, search domain 106858440. Preserve recovery before recomputation; do not exclude entire split. Q12 complete 3/7; Q13>=12 and Q13!=13, T6=2332 OPEN.

## Control
Original reference request dvr-20261130-2057-t6-reference-pass21-q12-split210-v1 queried successfully: terminal FAILED / SOURCE_MAIN_CAS_RETRY_LIMIT, original SID MCP-9b4714dc46b948afa4875a86c89c713c, formal_task_created=false, native receipt explicitly preserves failure and requires fresh continuation context for next operation. No replay. Lightweight authenticated status succeeded at version 0.6.11 runtime b4e888db316cf3605d07e2499e696f2ee25c549cb41b63de127405efe0f787dd; full status subsequently returned BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false. No current authority inferred from identity-only check. No formal Result/Task completion, admission, owner change, or new reference write.
