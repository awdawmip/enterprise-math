# 按科学母问题等额分配：归属名册与复核口径

## 当前结论

本轮建立 **78 个科学资源账户**：**75 个当前有候选研究单元，3 个暂待准备可执行单元**。另有 **7 个纯治理资源账户**，不增加科学份额。当前全部 349 个 NEEDS_DISPATCH Task 均有明确归属：323 个 RESEARCH、26 个 GOVERNANCE；未映射 0。这里的零遗漏指本次固定库存的直接母归属覆盖，不是证明所有历史父标签在数学上互不重叠。

这是一份资源分配名册。它不新建正式 Objective、Task、CLAIM、审查授权或数学权威；已有主问题即使永久 OPEN，也按有限研究单元轮转，不等待整道母问题解决后才让出资源。

固定 Source：`7a19cc17df741f4f41277b9b60484009dccc4dd3`。原生全表快照：`INV-3184faea89d7947d4f2a0f813b7c0007`，时间 `2026-12-01T11:20:18.156885+00:00`，共 552 项：349 NEEDS_DISPATCH、145 COMPLETE、38 BLOCKED、20 DORMANT。所有 349 份当前刊物均与该快照 publication_id 一致。

435 份定向 Source 文件按完整 Git 树逐一核验 blob；25 个 Objective operational head 与各自选中 generation、selection receipt 的关键字段及记录 SHA256 一致。该范围是来源与归属核查，不能替代每次执行前的原生身份、所有权、依赖、来源防火墙和审查独立性门禁。

## 一份预算究竟归给谁

1. 以任务明确的 `parent_objective_id` 为主要归属，选中的正式 Objective 与历史父标签分开标示。没有正式 head 的历史研究仍可拥有资源账户，不因此被排除，也不冒称获得了新的 Objective 权威。
2. 同一母问题增加子任务、刊物代次、观察器、分支、样本、会话或工作者，都不增加预算份数。新出现的父标签必须经过有来源的名册更新；程序不得默认一任务一份。
3. 科学问题的正文与冻结来源用于识别泛容器。OAI7 的35项来自七个明确论文家族、七个作者指定 identity_lane，每族 A–E 五项共享一个账户；不把七个不同数学问题压成笼统“公开数学”一个份额，也不拆成35份。
4. 明确的父 Objective 优先于 task lineage 的跨父引用。16条跨父 `parent_task_id` 关系保留为依赖/沿革证据，不凭同主题名称合并，也不由子任务数量增权。另有31个上游 Task 位于当前349候选之外；它们未被当作新增预算账户。
5. 服务具体科学母问题的 GOV 工作记在该母问题账上；纯 CI、控制面、迁移和来源修复账户不进入科学等额分母。所有已确定 Task 的 `status` 均为 MAPPED；RESEARCH/GOVERNANCE 仍由独立 `kind` 字段区分。
6. 自动化名称只是工作者入口。每个新研究单元按当前精确科学根/Task 归属记账；整点工作者本轮是 GEO6，不能永久写死成 T6；审核工作者本轮做 T6 精确复核，也不另得一份科学预算。
7. 每个科学账户权重都是1。已占用或消耗的资源按全局母账户汇总，同母多个工作者并行不能各领一份。达到本单元预算边界后保存真实前沿，下一母问题获得机会；母问题仍 OPEN 不阻止轮转。
8. 暂不可用账户保留同额权益及欠服务，具有明确依据、恢复条件和复查时间；不能因为某个工作者不会做、问题困难、名称陌生而排除。恢复后继续使用同一账户，不重置服务账。

本名册界定“谁与谁共享预算”。实际同额算力还须由调度端对同模型、同资源上限或实测资源账执行；任务数、笔记数与 CLAIM 次数本身均不是算力计量。

## 正式 Objective 与资源账户的关系

当前有27个 Objective ID 存在 generation 文件，25个具有 operational head。其中21个 OPEN：16个科学目标、5个治理目标；另外4个 CLOSED。不能用留存 generation 数、Task 数或文件数当作母问题预算数。

349候选中135项的父标签有正式 head，214项使用明确的历史父标签。资源名册完整保留后者。Borsuk diameter partition 与 Borsuk R6 upper-bound 两个 Objective ID 只有留存 generation、没有 operational head；涉及它们的历史父归属可以作资源来源，不是正式 OPEN 权威。portable R6 的 B_fix,odd(32) 也没有仅凭“R6”一词并入 Borsuk 维数6目标。

三项正式 OPEN 科学目标当前没有已审的候选单元，仍作为独立资源账户保留如下。它们不是 CLOSED，也未永久退出分配。

| 暂待准备的科学母目标 | 当前处理 | 恢复条件与复查 |
|---|---|---|
| [OBJ-FACTOR-BLIND-SQUARE-MULTIPLICATIVE-SHELL-BRIDGE](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_objective_heads/OBJ-FACTOR-BLIND-SQUARE-MULTIPLICATIVE-SHELL-BRIDGE.json) | 保留权益；完整349候选联接中没有成员，也未取得明确portable入口 | 在原scope下准备/验证一个合法有界单元；不重置服务账；复查 `2026-12-01T12:20:18.156885+00:00` |
| [OBJ-PUBLIC-MATH-ABSORPTION-20261007](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_objective_heads/OBJ-PUBLIC-MATH-ABSORPTION-20261007.json) | 保留权益；完整349候选联接中没有成员，也未取得明确portable入口 | 在原scope下准备/验证一个合法有界单元；不重置服务账；复查 `2026-12-01T12:20:18.156885+00:00` |
| [RS-NATIVE-FILAMENT-COUPLED-SELECTION-INDEPENDENT-AUDIT](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_objective_heads/RS-NATIVE-FILAMENT-COUPLED-SELECTION-INDEPENDENT-AUDIT.json) | 保留权益；完整349候选联接中没有成员，也未取得明确portable入口 | 在原scope下准备/验证一个合法有界单元；不重置服务账；复查 `2026-12-01T12:20:18.156885+00:00` |

## 当前 portable 与实际工作者归属

| 入口 | 资源账户 | 来源及边界 |
|---|---|---|
| R1 / R284NH | `MP-R1-R284-INTEGER-NONZERO` | [固定来源](https://github.com/awdawmip/enterprise-math/blob/3c2f9c65f81125b421cbf4a2980b2ff129cc2f0b/research_notes/portable_direct/R284NH_INWARD_POLES_AND_QUARTIC_WITNESS_20261201.md)；仅当前科学单元归属，不授CLAIM、不永久锁定工作者 |
| R2 / X6 R388 | `MP-R2-X6-K6` | [固定来源](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_notes/portable_direct/2026-12-01_r2_x6_r388_prefix30_closed_recursive_width2_frontier.md)；仅当前科学单元归属，不授CLAIM、不永久锁定工作者 |
| R3 / R937 | `MP-R3-X6-FIXED-MAP-BITS` | [固定来源](https://github.com/awdawmip/enterprise-math/blob/e3956347a66f818f33f05fa9ca9d8c56ed9f2b4b/research_notes/portable_direct/R937_COVERAGE_GUIDED_SUPPORT_DISCOVERY_CLOSES_T11_SIX_DIRTY_DOMAIN.md)；仅当前科学单元归属，不授CLAIM、不永久锁定工作者 |
| R4 / EC49 | `MP-R4-BRC-M14-RESIDUAL-FIDELITY` | [固定来源](https://github.com/awdawmip/enterprise-math/blob/78f572769b8d05fcc798340c1a564fb91e00557d/research_notes/portable_direct/EC49_SHARED_EXPOSURE_PACKET_REPRESENTATIVES.md)；仅当前科学单元归属，不授CLAIM、不永久锁定工作者 |
| R6 / PREFIX1228 | `MP-R6-BFIXODD32` | [固定来源](https://github.com/awdawmip/enterprise-math/blob/e65f2a009364bb218c9375f3b1807f9d7f3a4541/research_notes/portable_direct/2026-12-01_r6_prefix1228_radial_clearance.md)；仅当前科学单元归属，不授CLAIM、不永久锁定工作者 |
| 审核工作者当前 T6 Q24 | `EM-T6-SHAPE-MOMENT-EXACT-THRESHOLD` | [固定来源](https://github.com/awdawmip/enterprise-math/blob/50b8420e03b8c281fe1238dde3182c6bee6ee0e2/research_notes/driver/2026-12-01_t6_p13_q24_complete_two_stage_crosscheck.md)；仅当前科学单元归属，不授CLAIM、不永久锁定工作者 |
| 公开数学工作者当前 BRC 宏成本 | `OBJ-GEOMETRY-BRC-RESIDUAL-ACCUMULATION-SYSTEMS` | [固定来源](https://github.com/awdawmip/enterprise-math/blob/4121841b9707f507b08c8ba28c6affd59e6718f8/research_notes/public_math_intake_20261201/OPENAI_DEC01_FIRST_FREE_EXACT_MACRO_COST_AND_DYNAMIC_TRANSPORT.md)；仅当前科学单元归属，不授CLAIM、不永久锁定工作者 |
| 整点工作者当前 GEO6 | `OBJ-EXTERNAL-GEOMETRY-STRUCTURAL-TRANSFER-20260830` | [固定来源](https://github.com/awdawmip/enterprise-math/blob/ad1f379061e82a96c21eef337b8145348c1e5f36/research_notes/portable_direct/GEO6_ONHOUR_EFFECTIVE_REVIEW_AUTHORITY_20261201.md)；仅当前科学单元归属，不授CLAIM、不永久锁定工作者 |
| POWER low-corank 直接研究 | `OBJ-POWER-RESEARCH-TRANSFER-20261124` | [固定来源](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129/TP2-8A4C2D65BCCB2973E119.json)；仅当前科学单元归属，不授CLAIM、不永久锁定工作者 |

R1 与 R2 没有被合并：当前精确来源分别是冻结 C(q,d) 的无界整数根排除和 X6 的 1≤K6≤2。未得到它们等价为同一母题的来源证明。R4 的 EC49 是保留原 M14 前沿的外部割网络路线，计入原R4账户；该资源归属不宣称外部定理已实现原生BRC对应。R3的32色分支、R6的有限分母覆盖也不各自另领一份。

## 完整科学资源账户名册

下列78项均保留同等资源权益。75项“可用”只表示存在本轮候选或明确portable单元；具体行动仍需通过原生门禁。每个账户内的 Task 数量仅供审计，不是权重。

| 科学资源账户（固定来源） | 来源层 | 科研 / GOV Task数 | 可用性 |
|---|---|---:|---|
| [BRC-BASELINE-RESIDUAL-LAWS](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-BRC-BASELINE-RESIDUAL-20261002/TP2-20E37C57649A74D4E563.json) | 明示历史父目标 | 4 / 0 | 可用 |
| [COHERENT_BRC_WORKING_EXTENSION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-CBRC-F7-B31-HALF-ERROR-FEASIBILITY-20261124/TP2-6AAC1C5816D4A711AD26.json) — Coherent-BRC working extension — existing program control | 正式OPEN | 2 / 1 | 可用 |
| [EM-1162-DISCRETE-ROTATION-SPECTRUM](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-1162-UNEQUAL-SUBDIVISION-BETA2-FINITE-STATE-CLOSURE/TP2-8A1223C0653D2A94772D.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [EM-FREE-7D3C9A-ISSUE1255-VIETE-X6-ROTATION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-EM7D3C9A-1255-GLOBAL-JET-COMPOSITION/TP2-7D3C9A6C2E1409F1255C.json) | 明示历史父目标 | 4 / 0 | 可用 |
| [EM-FREE-F6D046-RAMANUJAN-GEOMETRY](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-EMF6D046-R106-TWO-ADIC-HERMITIAN-UNITARY/TP2-402BA15B13CB1466DCBD.json) | 明示历史父目标 | 3 / 0 | 可用 |
| [EM-FREE-W59A-ISSUE1159-WALLIS-SINE-ROTATION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-EMW59A-1159-HIGH-ORDER-PRECISION-RG/TP2-B5244FF8EFBA84FACCE4.json) | 明示历史父目标 | 5 / 0 | 可用 |
| [EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/GV-EMW59A-JT2-PERSISTENT-LINE-DRIVER/TP2-80471D3D94AE75EFD0AC.json) | 明示历史父目标 | 1 / 1 | 可用 |
| [EM-ISSUE-1159-INTERNAL-PHASE-COMPLETION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/W59A-NATIVE-NORMALIZATION-CLOSURE-20260909/TP2-93D3E62DA555016FCCAB.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [EM-NS-BRC-JITTER-REGULARITY-PROGRAM-20260917](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-NS-BRC-CAUSAL-SYMMETRIC-FEEDBACK-20260917/TP2-8C2E04B5D6F90123BC45.json) | 明示历史父目标 | 4 / 1 | 可用 |
| [EM-OBJ-1160-GREGORY-MACHIN-DISCRETE-WINDING](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-R1160A-GREGORY-MACHIN-RATIONAL-ATOM-GENERATOR/TP2-5921B8980D65DE72B6E5.json) | 明示历史父目标 | 3 / 0 | 可用 |
| [EM-PI-POWER-SPECTRAL-SELECTOR](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-1195-RANK-SPINE-PADIC-BRIDGE/TP2-5805E8EDC14073894F86.json) | 明示历史父目标 | 2 / 0 | 可用 |
| [EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-RH-WEIL-L5-SCHUR-CERT/TP2-836A025740E28C349B4D.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [EM-T6-SHAPE-MOMENT-EXACT-THRESHOLD](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/GOV-T6-SHAPE-MOMENT-PERSISTENT-LINE-DRIVER/TP2-1A41A7E378A6A875DC0B.json) — T6 exact finite shape-moment threshold on the full integer/exponent carrier | 正式OPEN | 1 / 1 | 可用 |
| [ENTERPRISE_BOTTOM_LAYER_LOGIC_BLIND_VALIDATION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/GV-PCF-PRIME-COORD-FACTOR-PERSISTENT-LINE-DRIVER/TP2-D5F8B97303D440E64FAB.json) — Enterprise Bottom Layer Logic Blind Validation | 正式OPEN | 9 / 2 | 可用 |
| [HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-HODGE-H0M-WEIL-SIXFOLD-SEMIREGULARITY-OBSTRUCTION-CANCELLATION/TP2-4D8C1A7E2B609F35C614.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY_MECHANISM](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-DRIVER-HODGE-H0O-REVISION-REVIEW-ROUTING/TP2-04F4D42633681DBE6C69.json) — Hodge special open-frontier algebraicity mechanism | 正式OPEN | 3 / 2 | 可用 |
| [LEGACY_CONTROL_CUTOVER_RS_A3_A4_GENERATED_SUPPORT](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-A3-A4-GENERATED-SUPPORT/TP2-A60A8F985112CCF96B3B.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [LEGACY_CONTROL_CUTOVER_RS_P021_FOCUSING_DIRECTION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-P021-FOCUSING-DIRECTION/TP2-B1E5DDBA1F327733882C.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [MP-OAI003-QUASI-RIEMANN](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-OAI7-003-A-20261007-6F2A81/TP2-0CB17104C1E8768229DA.json) — Quasi-Riemann：保相位算术、Mellin 零点界与可迁移后果 | 明示历史父＋论文家族 | 5 / 0 | 可用 |
| [MP-OAI023-CUBIC-GAUSS](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-OAI7-023-A-20261007-6F2A81/TP2-015DC762EF197B716138.json) — 立方 Gauss 和的一阶矩、色散与次主项 | 明示历史父＋论文家族 | 5 / 0 | 可用 |
| [MP-OAI028-GAUSSIAN-PRIME-WALKS](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-OAI7-028-A-20261007-6F2A81/TP2-F062BB4BD4A4B8501766.json) — Gaussian 素数有界步长路径、周期筛与全局连通 | 明示历史父＋论文家族 | 5 / 0 | 可用 |
| [MP-OAI090-TRIANGULAR-UNIVERSAL-OPTIMALITY](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-OAI7-090-A-20261007-6F2A81/TP2-79BD2127769C593E5315.json) — 三角晶格普适最优性的有限证书与全尺度接口 | 明示历史父＋论文家族 | 5 / 0 | 可用 |
| [MP-OAI116-NONCOMMUTATIVE-HITTING](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-OAI7-116-A-20261007-6F2A81/TP2-2F98D558CBBC7F200E7D.json) — 非交换公式的有理矩阵命中与有序操作保真 | 明示历史父＋论文家族 | 5 / 0 | 可用 |
| [MP-OAI142-PRIME-FIELD-FACTORIZATION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-OAI7-142-A-20261007-6F2A81/TP2-09F4B82473C4DD17CDA3.json) — 素数域确定性多项式分解的辅助素数与完整位成本 | 明示历史父＋论文家族 | 5 / 0 | 可用 |
| [MP-OAI155-APERIODIC-TRANSLATIONAL-TILING](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-OAI7-155-A-20261007-6F2A81/TP2-6C1FD92043498EAF6C78.json) — 三维平移铺砌的非周期构造与有限编码接口 | 明示历史父＋论文家族 | 5 / 0 | 可用 |
| [MP-R1-R284-INTEGER-NONZERO](https://github.com/awdawmip/enterprise-math/blob/3c2f9c65f81125b421cbf4a2980b2ff129cc2f0b/research_notes/portable_direct/R284NH_INWARD_POLES_AND_QUARTIC_WITNESS_20261201.md) — R1：冻结 R284 联合残差 C(q,d) 的无界整数根排除 | 冻结portable母题 | 0 / 0 | 可用 |
| [MP-R2-X6-K6](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_notes/portable_direct/2026-12-01_r2_x6_r388_prefix30_closed_recursive_width2_frontier.md) — R2：固定 X6 观察器的 K6 最优值，现界 1≤K6≤2 | 冻结portable母题 | 0 / 0 | 可用 |
| [MP-R3-X6-FIXED-MAP-BITS](https://github.com/awdawmip/enterprise-math/blob/e3956347a66f818f33f05fa9ca9d8c56ed9f2b4b/research_notes/portable_direct/R937_COVERAGE_GUIDED_SUPPORT_DISCOVERY_CLOSES_T11_SIX_DIRTY_DOMAIN.md) — R3：固定映射 X6 联合编码的 17/18 位边界 | 冻结portable母题 | 0 / 0 | 可用 |
| [MP-R4-BRC-M14-RESIDUAL-FIDELITY](https://github.com/awdawmip/enterprise-math/blob/78f572769b8d05fcc798340c1a564fb91e00557d/research_notes/portable_direct/EC49_SHARED_EXPOSURE_PACKET_REPRESENTATIVES.md) — R4：原生 M14 前沿与其残差保真研究路线 | 冻结portable母题 | 0 / 0 | 可用 |
| [MP-R6-BFIXODD32](https://github.com/awdawmip/enterprise-math/blob/e65f2a009364bb218c9375f3b1807f9d7f3a4541/research_notes/portable_direct/2026-12-01_r6_prefix1228_radial_clearance.md) — R6：B_fix,odd(32) 与冻结解析/仿射桥的严格分离 | 冻结portable母题 | 0 / 0 | 可用 |
| [NATIVE_TRISECTOR_FOUNDATION_GENERATIVITY](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-NATIVE-TRISECTOR-INVARIANT-READOUT-FOUNDATION-DERIVATION-INTEGRATION-AUDIT/TP2-40E602603558313A7D41.json) | 明示历史父目标 | 1 / 1 | 可用 |
| [OBJ-A3-RECURSIVE-SHELL-ALIGNMENT-AND-BULK-OBSERVATION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-A3-SHELL-PARTIAL-MOVE-SCALE-COHERENCE-REVISION/TP2-D2D715EB36415B0CA0C5.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [OBJ-BRC-SHOR-EXACT-ALLOCATION-COST-20261002](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-BRC-SHOR-PROJECTED-ALLOCATION-CERTIFICATE-20261002/TP2-61935F6466C4DE64B801.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [OBJ-BRC-SHOR-RIDGE-PRECISION-COST-20260929](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-RIDGE-RP15-EARLY-REJECT-20260929/TP2-91E89E9950F16623BF67.json) | 明示历史父目标 | 2 / 0 | 可用 |
| [OBJ-BRC-UINT64-RESIDUAL-SORTING](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-BRC-SORT-SCALING-ROBUSTNESS-20261111/TP2-EA4165D1BAD15EE8DDC3.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [OBJ-CELL-NONNEGATIVE-COORDINATE-MIGRATION-20260916](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/GV-COORD-PERSISTENT-LINE-DRIVER-20260917/TP2-4B594F8938377A790762.json) | 明示历史父目标 | 7 / 1 | 可用 |
| [OBJ-CFD-TRUSTWORTHY-ACCELERATION-20260910](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/GV-CFD-PERSISTENT-LINE-DRIVER-20260917/TP2-3D7BC36EF2437E865718.json) | 明示历史父目标 | 13 / 1 | 可用 |
| [OBJ-DISCRETE-EMPIRICAL-COMPATIBILITY-20261026](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-DISC-COMPAT-20261026-00/TP2-20EC0ABD05545665A8D3.json) | 明示历史父目标 | 15 / 0 | 可用 |
| [OBJ-EARLY-BOTTLENECK-REVISIT-20260930](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-R004-PADIC-TARGET-DEFECT-RESIDUAL-PROFILE-20260930/TP2-2F73D1BB1AAA29EF4FCD.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [OBJ-EXTERNAL-GEOMETRY-BORSUK-R6-UPPER-BOUND-PRESSURE-20260902](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/GV-GEO8-BORSUK-R6-PERSISTENT-LINE-DRIVER/TP2-554B1F91AAE6D2399881.json) | 明示历史父目标 | 1 / 1 | 可用 |
| [OBJ-EXTERNAL-GEOMETRY-STRUCTURAL-TRANSFER-20260830](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-GEO6-OBJECTIVE-SEMANTIC-SELECTOR-SYNTHESIS/TP2-AA14FBBC7B234E6DCD4A.json) — External Geometry Structural Transfer — Native 6D Contact, Direction, Distance, Duality and Cover | 正式OPEN | 1 / 0 | 可用 |
| [OBJ-FACTOR-BLIND-SQUARE-MULTIPLICATIVE-SHELL-BRIDGE](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_objective_heads/OBJ-FACTOR-BLIND-SQUARE-MULTIPLICATIVE-SHELL-BRIDGE.json) — Factor-blind square-shell to multiplicative-shell localization and fully paid search bridge | 正式OPEN | 0 / 0 | 暂待单元，权益保留 |
| [OBJ-GEOMETRY-BRC-RESIDUAL-ACCUMULATION-SYSTEMS](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/GV-GBRC-LINE-DRIVER-20260917/TP2-82249061C7765A4DDD9B.json) — Geometry–BRC Residual Accumulation Systems | 正式OPEN | 79 / 1 | 可用 |
| [OBJ-INVENTORY-RATIONALIZATION-20261123](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-C77-RATIONAL-POSITIVE-RATIO-20261123/TP2-7352AE047A4BE2383892.json) | 明示历史父目标 | 5 / 0 | 可用 |
| [OBJ-MULTIPLICATIVE-ADJACENCY-NUMBER-AXIS](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-MULTIPLICATIVE-ADJACENCY-NUMBER-AXIS/TP2-180399AE7989F096D40D.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [OBJ-N-COUPLED-ASYMMETRIC-SINGULARIZATION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-N-COUPLED-PUBLIC-EFFECTIVE-RESOURCE-COVERAGE-OR-ESCAPE-CLASSIFICATION/TP2-C6F364B0E01C124DB7E9.json) — N-Coupled Asymmetric Singularization | 正式OPEN | 2 / 0 | 可用 |
| [OBJ-NOLLM-STRICT-HEX-PRIME-PI-20260916](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/HXPI-20260916-01/TP2-8567245828F9BE60CCA8.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [OBJ-P000-ENTERPRISE-6D-ROTATION-TOMOGRAPHY](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-P000-6D-ROTATION-PRIOR-ART-DUPLICATION-AUDIT/TP2-2F8C6A1D9E7043B5C812.json) | 明示历史父目标 | 11 / 2 | 可用 |
| [OBJ-P000-SIX-AXIS-ARITHMETIC-TROPICAL-INTEGRATION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-P11-CORE98-EXISTING-MAGMA-MIXED-BIT/TP2-6BF7197457B000A68E78.json) — P000 six-axis arithmetic and tropical integration | 正式OPEN | 2 / 0 | 可用 |
| [OBJ-POWER-RESEARCH-TRANSFER-20261124](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-POWER-CERTIFIED-RESIDUAL-LATTICE-20261124/TP2-3255B42C5DCC00A62CC7.json) — POWER 算术关系与残差保真的研究迁移 | 正式OPEN | 7 / 0 | 可用 |
| [OBJ-POWER-ROBUST-SPARSE-PERIOD-IDENTIFICATION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RTASK-POWER-HIGH-ERASURE-SPARSE-20260927/TP2-89CBBF51A73C72E8AC03.json) | 明示历史父目标 | 4 / 0 | 可用 |
| [OBJ-PRIME-FUSION-MACHINE-CHECKED-THEOREM-PACKAGE](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-DRIVER-PRIME-FUSION-F2-REVISION-REVIEW-INTEGRATION/TP2-8A353708D7CBCCD388B8.json) | 明示历史父目标 | 1 / 1 | 可用 |
| [OBJ-PUBLIC-MATH-ABSORPTION-20261007](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_objective_heads/OBJ-PUBLIC-MATH-ABSORPTION-20261007.json) — 首轮公开数学成果的有限证书与类型化吸收 | 正式OPEN | 0 / 0 | 暂待单元，权益保留 |
| [OBJ-R043-G0-STATIONARY-FUTURE-SUFFICIENCY-CLOSURE](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-R043C6-ROOTED-SUCCESSOR-EXTERNAL-PRIOR-ART-DUPLICATION-AUDIT/TP2-F92C19B4A40963360BA6.json) | 明示历史父目标 | 2 / 0 | 可用 |
| [OBJ-R5-F8-FULL-256-FIXED-NOISE-20261124](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-R5-F8-FULL-256-COST-8335-20261124/TP2-40045B934392C598FA78.json) — R5 高噪声八错：全256标签的精确临界预算 | 正式OPEN | 1 / 0 | 可用 |
| [OBJ-RESIDUAL-FAITHFUL-DISCRETE-RELATIONS](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RTASK-RF-FINITE-BUDGET-STABILITY-20260927/TP2-ACD65BE361CA5F7874E6.json) | 明示历史父目标 | 4 / 0 | 可用 |
| [OBJ-RH-APPLICATIONS-WEIGHTED-20261122](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122/TP2-DB171770183E82051548.json) | 明示历史父目标 | 6 / 0 | 可用 |
| [OBJ-RH-BRC-CARRY-CLOSURE-20260909](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RH-BRC-CARRY-CLOSURE-20260909/TP2-13F4C1DFA1B7533E7F40.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [OBJ-RH-COMPOSITE-ROAD-20260905](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RH-ROAD-AUDIT-20260909/TP2-95E13123DE19F70DA2DB.json) | 明示历史父目标 | 3 / 0 | 可用 |
| [OBJ-RH-COMPOSITE-ROAD-UNIFORM-ENERGY](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-RH-COMPOSITE-ROAD-ANCHORED-COHERENCE/TP2-18F1587AE8A5F365AE29.json) | 明示历史父目标 | 3 / 0 | 可用 |
| [OBJ-RH-METHOD-HARVEST-20261121](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-RH-METHOD-TRANSFER-20261121/TP2-677F61D1BCF81D4E4FE3.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [OBJ-RIESEL-R4-FIFTEEN-OBSERVER-20261125](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-RIESEL-R4-FIFTEEN-OBSERVER-20261125/TP2-0AB0894B59F512ED281E.json) — 残差嵌合 Riesel：固定 R₄ 的十五预算观察谱 | 正式OPEN | 1 / 0 | 可用 |
| [OBJ-ROUTE-A-PERFECT-PRIME-TABLE-CRITICAL-COFACTOR-ALL-M](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-PARITY-M7-ORIGINAL-TRACE-COMPACT-7-8-EXACT-CERTIFICATE/TP2-6498B953D91A8DE6B8CC.json) — Route A perfect prime-loaded critical cofactor all-m closure | 正式OPEN | 9 / 0 | 可用 |
| [OBJ-SEMIPRIME-SQUARE-SHELL-FACTORIZATION](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-BRC-LOCAL-PREFIX-NET-VALUE-20261101/TP2-A2DB6A0428DC8F6E2EE0.json) — Semiprime square-shell midpoint and multiplier factorization boundary | 正式OPEN | 4 / 0 | 可用 |
| [OBJ-X6-CRAIG-PATH-REFINEMENT](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-X6-CIRCULATION-PAIR-INDEPENDENCE/TP2-60C84C5B95B8161982D1.json) | 明示历史父目标 | 3 / 0 | 可用 |
| [OBJ-X6-FACTOR-LAYER-20260906](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/X6-FAC-AUDIT-20260909/TP2-A791A4490CC57388583C.json) | 明示历史父目标 | 3 / 0 | 可用 |
| [OBJ-X6CM-ALL-INDEX-GEOMETRY-20260917](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/X6CM-DRIVER-ALL-INDEX-GEOMETRY-20260917/TP2-930E06C4296126B07D97.json) | 明示历史父目标 | 2 / 1 | 可用 |
| [P022_OBSERVATION_HISTORY_IDENTIFIABILITY](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-P022-COMPOSITE-FRANEL-EQUAL-DEPTH-ESCAPE/TP2-E4537008BB8B0CCFF88F.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [PO-HBW-WEIGHTED-REPAIR-20260927](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-HBW-FIRST-HIT-PRECISION-GAP-20260927/TP2-3CEE2F75878373DF70CD.json) | 明示历史父目标 | 4 / 0 | 可用 |
| [PO-QFT-LOW-PRECISION-ORDER-THEORY-20260927](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-QFT-DIRECT-BOUNDED-READOUT-20261002/TP2-29D636ABF5A4CD1CC4A7.json) | 明示历史父目标 | 3 / 0 | 可用 |
| [PO-QFT-NATIVE-APPROX-SAMPLING-20260927](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-QFT-MASS-WEIGHTED-APPROX-CERT-20260927/TP2-96E6EEEAE62D04B03180.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [PO-SLOWSTRUCT-COHERENT-COMPRESSION-6F6B1C93](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-SLOWSTRUCT-RETURN-DEFECT-AUDIT-20260930/TP2-F010A0E21830942C176B.json) | 明示历史父目标 | 2 / 0 | 可用 |
| [PO-X6-SPATIAL-FOUNDATION-CONSISTENCY-20260905](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-X6-LEGACY-PLANE-RECONCILIATION/TP2-B4A441B23DA3159232C2.json) | 明示历史父目标 | 1 / 0 | 可用 |
| [PO-X6-UPPER-STRUCTURE-20260906](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-R11-ONE-TICK-DELAY-ATLAS-LOCAL-REPAIR-20260930/TP2-D90E968EA0178B9BD0DE.json) | 明示历史父目标 | 20 / 0 | 可用 |
| [POINCARE-BRC-RECOGNITION-20260909](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/P3R-ALMOST-NORMAL-CERTIFICATE/TP2-67A0D169F01CFF865430.json) | 明示历史父目标 | 5 / 0 | 可用 |
| [PROGRESSIVE_PLANE_PRIME_SEMIPRIME_COORDINATE_DISCOVERY](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-PFSS-JUSTIFIED-NONDEGENERATE-NULL-MECHANISM/TP2-CED1A3712793223C0ABE.json) | 明示历史父目标 | 3 / 0 | 可用 |
| [RS-NATIVE-FILAMENT-COUPLED-SELECTION-INDEPENDENT-AUDIT](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_objective_heads/RS-NATIVE-FILAMENT-COUPLED-SELECTION-INDEPENDENT-AUDIT.json) — Native Filament coupled-selection independent-audit lineage and post-audit source-comparison boundary | 正式OPEN | 0 / 0 | 暂待单元，权益保留 |
| [RSA_COLLISION_COLLAPSE_PRACTICE_20260827](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-RSA-EXPONENT-COLLISION-EXTERNAL-PRIOR-ART-DUPLICATION-AUDIT/TP2-0798C0D5D6CFA605184A.json) | 明示历史父目标 | 1 / 0 | 可用 |

## 纯治理账户

以下7项不增加科学预算份数。并非禁止必要控制工作；它们从单独受限的系统维护预算或对应科学单元的实际成本中处理，不能以治理 Task 数放大某母题份额。

| 账户（固定来源） | 当前GOV Task数 |
|---|---:|
| [LEGACY_CONTROL_CUTOVER_RS_GOV_CONTROL_SURFACE](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-GOV-CONTROL-SURFACE/TP2-E9E7290365CD6096181A.json) | 1 |
| [LEGACY_CONTROL_CUTOVER_RS_GOV_FOUNDATION_BACKFLOW](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-GOV-FOUNDATION-BACKFLOW/TP2-2C438651496A928ADCB7.json) | 1 |
| [OBJ-BRC-SHOR-SLICE-UNFINISHED-BRANCHES-20261004](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-BRC-SHOR-EVIDENCE-PROVENANCE-REPAIR-20261004/TP2-D471289CD4EBEF06960B.json) | 1 |
| [OBJ-DIAGONAL-GAUGE-REFOUNDATION-TYPED-CORRECTION-EVIDENCE-CLOSURE](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_objective_heads/OBJ-DIAGONAL-GAUGE-REFOUNDATION-TYPED-CORRECTION-EVIDENCE-CLOSURE.json) | 0 |
| [OBJ-DRIVER-PERFECT-NCOUPLED-CONTINUITY-20260909](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-DRIVER-NCOUPLED-COVERAGE-CLOSURE-ROUTING/TP2-6B2D8F41A9C5073E25D6.json) | 2 |
| [OBJ-GITHUB-ACTIONS-CI-BLOCKER-REPAIR-20261003](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/RS-GOV-EM-CI-DEPENDENCY-REPAIR-20261003/TP2-7957915FC68030C26FCD.json) | 3 |
| [OBJ-ORPHAN-RESEARCH-CONTINUITY-20261003](https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_task_records/GV-RESEARCH-SOURCE-INTAKE-AND-DEDUP-20261003/TP2-B7212DEF828573EC121D.json) | 1 |

## 接入与审计

运行时文件使用 `ENTERPRISE_MATH_MOTHER_PROBLEM_ALLOCATION_MAP_V1`。关键字段是 `groups[].mother_problem_id / group_kind / status / available_for_budget`，以及按精确 Task ID 索引的 `task_assignments[].mother_problem_id / status / kind / publication_id / source_ref`。portable绑定另列，不能伪造正式Task。

相对 source_ref 均针对本报告开头的固定 Source commit。Task、刊物和source_ref必须匹配；之后出现新刊物或新母标签应明确复核，不能静默沿用不匹配来源。运行时不携带435项源文件清单、长scope或完整诊断；这些只在本地审计材料中保留。

本轮没有领取任务、代人发CLAIM、解除隔离、关闭母问题或改变研究所有权。资源名册与调度策略的发布由本轮有权主执行者另行办理。
