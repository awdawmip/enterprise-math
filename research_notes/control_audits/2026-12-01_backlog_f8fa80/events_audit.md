# Enterprise Math：48 小时事件与研究活动集中度审计

## 结论

正式调度板的事件量与持续研究活动量明显不同。在所查窗口，Issue #240 只有 **5 条事件**：同一低余秩 POWER 任务的 **2 次 CLAIM（1 次新领取、1 次 RESUME）和 2 次 HANDOFF**，另有 **1 次 Driver AUTHORIZE**。与此同时，冻结 Source 中新增 **142 个 Activity 检查点**，分布于 **8 个会话**；R1、R6 两个既有会话合计 **65.49%**，前三个会话合计 **82.39%**。

这说明当前可见的研究关联记录集中在少数既有方向的持续推进上。它不等于这些会话消耗了相同比例的 token、CPU 或总算力，也不证明它们长期占用正式任务租约。Activity 来源关联与正式领取、Result、Review 是不同事件面。

## 观察范围、完整性与时间上界

- 名义窗口：UTC **2026-11-29 07:57:00 至 2026-12-01 07:57:00**。
- 冻结 Source：`awdawmip/enterprise-math@ce53f1afaaa14c3f7294d638f233f897207ac8c1`。该 commit 的服务器 committer 时间为 **2026-12-01 07:33:54 UTC**，比名义上界早 **23 分 06 秒**。本报告不据此断言其后没有新 Source 更新。
- 窗口开始前最近的祖先 commit：`ee006be943376811e576dc381b8dd551cce3e3dd`，时间 **2026-11-29 07:56:45 UTC**。
- 当前 [runtime policy](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_runtime_policy_v2.json) 确认 runtime issue 为 240，事件要求 GitHub server comment envelope。
- Issue comments 使用 `since=2026-11-29T07:57:00Z&per_page=100`：第 1 页 5 条、第 2 页空。GitHub 的 since 依据 updated_at，本统计另按 created_at 过滤；这 5 条的 created_at 与 updated_at 均相同且位于窗口内。
- Activity 目录 commit 查询：100 + 50 + 0 三页，无漏页。起止完整子树分别 9295、9338 项，均 `truncated=false`。
- 全部 150 个 Activity 目录变更 commit 已归属：142 个触及本次 9 个 Activity 主记录，另外 8 个已逐个读取，只新增 T6 readback 回执。142 个主记录 commit 与 142 个新 checkpoint 数字相同是巧合，不能互换口径。
- 本统计覆盖已登记的 Activity 来源关联，不覆盖未关联的 Source 科学文件、未保存的会话推导、其他仓库的全部活动或完整计算资源日志。**本次表内没有 R2、R4，不能由此推断它们没有研究或占用零算力。**

## 1. 正式调度板：5 条事件

| 类型 | 数量 | 归属 |
|---|---:|---|
| CLAIM，新领取 | 1 | 低余秩 Veronese |
| CLAIM，RESUME | 1 | 同一 Task、同一 session |
| HANDOFF，CONTINUATION / OPEN | 2 | 同一低余秩 Task |
| AUTHORIZE | 1 | Driver 控制授权回执 |
| PROGRESS | 0 | 仅指该事件类型；HANDOFF 内含进展来源 |
| RESULT / Review 类型事件 | 0 | 正式结果目录亦未变化 |

唯一研究 Task 是 `RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129`，publication `TP2-8A4C2D65BCCB2973E119`，研究者 `EM-DIRECT-FCB02A`，session `MCP-e36d62c8a4d34974bb72b0e8105da257`。

| 领取到交接 | 起点 UTC | 终点 UTC | 时间差 |
|---|---|---|---:|
| [初次 CLAIM](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7267096124) → [HANDOFF](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7267489218) | 11-30 02:32:29 | 11-30 02:59:21 | 26 分 52 秒 |
| [RESUME CLAIM](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7278720600) → [HANDOFF](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7278989881) | 11-30 12:38:30 | 11-30 12:50:12 | 11 分 42 秒 |

两段合计 38 分 34 秒只是事件间隔，不是 CPU 时间。这两段未显示长时间占用至窗口末端。第二次领取显式 RESUME 原 claim，不能算第二个任务被启动。[AUTHORIZE 回执](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7275909486) 不计研究领取。

续接事件说明提到此前 `power-r87-20261130-veronese-prepare-v1` 因历史元数据预算失败，随后以修正材料准备续接。这是可识别的失败 prepare 个案，不能据此得出全系统失败领取总数。未成功的 native prepare/claim 可能不写 Source CLAIM；全局失败申请数需要 native execution 日志，本审计不把缺少 CLAIM 当作一次失败。

## 2. 已登记 Activity 检查点：142 条

按 event_id 比较起止版本，新增 142 条，已有 event 修改 0 条、删除 0 条。9 个 Activity 主记录发生变化：8 个有新增 checkpoint，另 1 个只有注册、无 checkpoint。新增 Activity 记录共 2 个；**140/142（98.59%）** 的新增检查点追加在窗口开始前已存在的 Activity 上。

下表“研究线”依据 event_id 与来源正文的 R1/R3/R6/T6 等标记归类，不替代 canonical Task 绑定；精确 session_id 和逐条 checkpoint 在 JSON/CSV 中保留。

| 研究线 / 会话研究者 | 新 checkpoint | 占 142 条 | Activity 文件首次至末次更新 UTC |
|---|---:|---:|---|
| R1 / R284，EM-DIRECT-0C386E | 47 | 33.10% | 11-29 08:05:07 → 12-01 07:08:49 |
| R6 / PREFIX，EM-DIRECT-780BBE | 46 | 32.39% | 11-29 07:59:04 → 12-01 06:04:19 |
| R3 / 联合观察量编码，EM-DIRECT-82A007 | 24 | 16.90% | 11-29 08:24:16 → 11-30 09:29:15 |
| T6 / p13 Q18，EM-DIRECT-D03BC9 | 16 | 11.27% | 11-29 08:14:15 → 11-29 17:01:39 |
| POWER，EM-DIRECT-FCB02A | 4 | 2.82% | 11-30 03:12:26 → 12-01 02:37:54 |
| RH，EM-DIRECT-E7559A | 2 | 1.41% | 11-30 02:49:30 → 11-30 10:46:07 |
| RH，EM-DIRECT-56ED42 | 2 | 1.41% | 11-30 10:51:45 → 12-01 01:12:07 |
| public mathematics intake，EM-DIRECT-BE3AAA | 1 | 0.70% | 12-01 01:35:03 |
| 仅注册，EM-DIRECT-B129AC | 0 | 0 | 11-30 00:58:34 |

集中度：前两会话 93/142 = **65.49%**；前三会话 117/142 = **82.39%**；前四会话 133/142 = **93.66%**。按研究线合并两个 RH 会话后共 7 条有新增来源关联的描述性研究线。

142 条中，117 条的记录状态为 `VERIFY_EM_PUBLICATION`，25 条为 `EM_REPRESENTED`。这些状态表达来源关联状态，不能当成独立数学审查通过或失败。全部所读 Activity 的 authority 都明确不授予 CLAIM、task registration、Review、mathematical acceptance 或 Working Truth。

源记录：

- [R1 Activity](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_activity_records/RA-B82240E8488EF5A1DA5186C4.json)
- [R6 Activity](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_activity_records/RA-0ABD84561C86E53067DB0322.json)
- [R3 Activity](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_activity_records/RA-708BCC309CE076D8BB599B91.json)
- [T6 Activity](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_activity_records/RA-A468735D7C934B25C4B9614F.json)
- [POWER Activity](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_activity_records/RA-A961EC29A79C28177BCEE152.json)

顶部四线最新正文也说明了关键边界：R6 的恢复没有 own runs、没有新 CLAIM；R3 为 independent portable work、没有 shared Task/CLAIM/Result mutation；T6 没有 protected claim/run；R1 未获得 claim authority。因此现有证据主要指向**既有科学方向在 portable Activity 上持续研究**，而非这些工作始终占用一个正式活跃 CLAIM。作者声明不替代全历史核验。

## 3. 正式 Result / Review 与 task 绑定

起止 `research_result_records` 子树 SHA 均为 `c9678f428fa7302f7d86d0af107b9426c3d659eb`；起止 `research_result_reviews` 子树 SHA 均为 `c49130fda3abd19e87ea02b52b6c32a2bf1b192f`，其窗口 commit 查询也各为空。因此冻结 Source 中没有新正式 Result 或 Review 记录。

`research_execution_records` 有 2 次变更，均为同一低余秩 Task 的 CLAIM_INTENT 记录；随后各有对应的 server CLAIM，不能将两个准备记录再加算成两次新工作。

Activity 主记录没有 canonical task_id。POWER 的部分来源明确引用低余秩 Task artifact，其他 checkpoint 还涉及模 4、height、单项式一致性等研究；不能把 POWER 的全部 4 个 checkpoint 都当作该 Task 的正式任务事件。R1/R3/R6/T6 的描述性研究线也不等于本窗口领取了对应队列任务。

## 4. “本窗口未领取”与“历史从未领取”

全系统历史从未 CLAIM 的任务总数，本审计**不可得**。未重新抓取全部 1781 条旧评论。live READY、没有当前 claim_id、或 continuation 投影没有 previous_claim_id，都不足以单独证明全生命周期未领取。

有一个范围明确的补充结论：复用已保存的 Issue #240 第 18 页（79 条，始于 11-20 03:46:22 UTC），与本轮 5 条合并去重为 81 条，三个重叠 comment 的 body 完全一致。它覆盖下列 8 个 POWER Task 的首次刊行至本次观察；扫描未见任何匹配 Task 的 CLAIM，亦无其 raw task_id 提及：

- 11-24 首刊：CERTIFIED-RESIDUAL-LATTICE、FROBENIUS-SECTION-SEPARATION、INCREMENTAL-FUTURE-QUOTIENT、TASK-PRECISION-COMPILER。
- 11-29 首刊：COUPLED-FRUSTUM-COVERAGE、CROSS-EMBEDDING-BRANCH-COVERAGE。
- 11-30 首刊：FROBENIUS-CONGRUENCE-LIFT、SOLVER-EVIDENCE-CORRECTNESS。

此结论仅针对这 8 项，依据 exact publication 时间和完整覆盖其生存区间的原始评论，不推广为整个 READY 池“从未启动”。完整 Task ID、首次 publication 记录路径、日期保留于 `power_eight_lifecycle_check.json`。

## 5. 可以支持的诊断与不能支持的推断

可以支持：少数既有会话的连续科学来源关联很密集，正式新领取覆盖却非常窄；大量当前待调度任务并没有因此获得新 CLAIM。后续应结合 automation 当前指令、恢复优先次序以及真实 dispatch 调用记录，判断为何执行一直沿旧 frontier 继续。

不能仅凭本表支持：某研究者占用过量 CPU/token、某线浪费了相同比例资源、当前队列所有任务都实际可执行、没有记录的 R2/R4 没有产出、或者全部未领取任务都曾被调度器拒绝。142 条不是全部 science 产量，也不是科学价值或质量评分。

## 本地复算与交付

`python /workspace/scratch/8b663e9bf7b6/dispatch_audit/events/analyze_events.py`

该脚本只处理本地保存的 Source 原始响应，不调用网络、不创建 CLAIM、不触发 dispatch。主要交付：

- `event_summary.json`：机器可读计数、集中度、会话、覆盖与限制。
- `issue240_normalized_events.json`：5 条规范化事件及完整原 payload。
- `new_checkpoint_events.json`：142 条新增 checkpoint。
- `activity_by_session.csv`：按会话聚合。
- `power_eight_lifecycle_check.json`：8 个 POWER Task 的窄范围历史领取核对。
- 原始 comments 页、commit 页、起止树、Activity 起止版本、session 记录及 readback-only commit 均保存在本目录；`manifest_sha256.json` 记录文件哈希。

