# 任务积压与研究投入集中：2026-12-01 实证核查

Audit-ID: EM-BACKLOG-AUDIT-F8FA80-20261201
Role: EM-DVR-F8FA80 / CONTROL_PLANE
Scope: 解释任务积压与研究投入集中的原因；只读诊断、证据保存与改进建议。
Evidence cutoff: 2026-12-01 15:57–16:07 Asia/Hong_Kong；各快照的精确边界见下文。
Scientific status: NO_NEW_MATH；本文不作数学成果接纳、Task 发布、领取、派发或调度配置变更。

## 结论

**主要问题是持续研究与新任务分配没有形成闭环：固定定时会话反复接续已有前沿，而公平机制主要在新的正式领取时才计费和抽签。已有研究可以持续消耗执行时隙，积压任务却很少获得新的领取机会。**

加权随机实现确实存在，且本轮核到的 native 运行代码包含相同的选择器。不能把问题笼统归因于“仍按优先级顺序选取”或“随机代码没有部署”。当前制度解决了候选选择的一部分，但没有证明用户提出的“每轮按权重抽取若干任务并行推进”已在执行端完整落实。

同时，库存、Activity、正式 CLAIM/Result 和自动研究会话使用不同的记录口径。真实研究在持续产出；任务板上的大量 READY 与没有 LEASED，不能推成研究者空闲。反过来，已有研究的连续检查点也不能算积压任务已经获得执行。

## 1. 数据边界与可复算证据

- 静态源码冻结：`ce53f1afaaa14c3f7294d638f233f897207ac8c1`，其提交时间为 2026-12-01 07:33:54 UTC。
- Activity 对比基线：`ee006be943376811e576dc381b8dd551cce3e3dd`，2026-11-29 07:56:45 UTC。
- 名义事件窗口：2026-11-29 07:57:00 至 2026-12-01 07:57:00 UTC，即香港时间 11 月 29 日 15:57 至 12 月 1 日 15:57。Activity 的实际物化上界是上述 ce53 提交，比窗口末端早 23 分 06 秒。
- 原生库存：原请求 `f8fa80-backlog-audit-20261201T0757-inventory-p01`；后续按同一固定快照 cursor 读取共六页，100+100+100+100+100+52，552 个唯一 Task-ID。
- 库存 as_of：2026-12-01 07:59:51.977735 UTC，即香港时间 15:59:51。
- 库存 data/source：`9c481e149efeca2ed03d97a90d1b4ef7d04da593`；native execution code：`377d036316e10ade56d6c555358cd394e73a6e90`。
- 库存 event digest：`d0564f3cfab8dddddc0a976ebc8fb0bb76e0805e84439316fbdff8a112cd5e57`，1781 条已收集控制评论。
- 该原生回执声明 source 在 admission 时为 current；读取过程中 main 前进，`source_unchanged_at_completion=false`、`atomic_snapshot_proved=false`。不把静态代码、动态库存和自动化结果说成同一原子快照。
- 自动化配置与最近结果由原生 Automations 只读获取。失败的最新 run 与上一份可读成功结果分别保存，没有混为一轮。

本目录的 `inventory.json` 保留全部 552 个任务的必要字段及原生回执元数据；`event_summary.json`、`events_audit.md` 给出事件和 Activity 统计；`automation_config.json`、`automation_summary.json`、`backlog_latest_result.json` 给出实际执行入口和最近运行；`code_audit.md` 与 `code_version_comparison.json` 给出源码及运行版本核对。

## 2. 当前积压是什么

| 原生派发状态 | 数量 | 解释 |
|---|---:|---|
| NEEDS_DISPATCH | 349 | 需要新领取、接续或后续处置的管理投影 |
| COMPLETE | 145 | 135 DONE 加 10 SUPERSEDED，并非 145 项均以数学成功结题 |
| BLOCKED | 38 | 当前明确阻塞 |
| DORMANT | 20 | 当前休眠 |
| LEASED | 0 | 此快照没有共享 Task 的有效租约；不代表没有研究在执行 |
| 总计 | 552 | 六页完整去重 |

349 项 NEEDS_DISPATCH 又包括：

- 232 READY；
- 105 HANDOFF_READY；
- 12 FROZEN_RETURN。

其中 115 项明确投影了前一次 claim ID。232 READY 没有投影前 claim，但这不足以证明它们跨出版物、迁移前身份和全部历史从未研究。本文不杜撰“从发布以来从未推进”的全生命周期总数。

232 READY 中 P0/P1/P2/P3 分别为 4/23/203/2；P2 占 87.5%。这是候选积压结构，不是实际可执行全集：依赖、parent objective、角色和最终 prepare/authorize 仍有不同层的判定。

### POWER 代表样本

精确检查了 13 项 RS-/RTASK-POWER 任务及其当前出版物：12 READY，1 HANDOFF_READY，全部投影 NEEDS_DISPATCH。

- 9 月 27 日的四项 RTASK-POWER 任务距当前约 65 天，仍显示 READY。ROBUST-INTAKE 是入口，另三项 taskbook 有对它的字符串依赖。
- 11 月 24 日四项 POWER_TRANSFER 任务距当前约 6 天 20 小时，仍显示 READY；其中 INCREMENTAL-FUTURE-QUOTIENT 与 TASK-PRECISION-COMPILER 已是 P1，不能统一归咎于“P2 优先级低”。
- 11 月 30 日最新发布/修订的四项任务均 READY。两项首次在 11 月 29 日发布，现行第三代出版物在 11 月 30 日；另外两项才是 11 月 30 日的新 Task-ID。现行出版物只有约 21 小时，不能仅据这四项称它们已经长期等待。
- LOW-CORANK 是 HANDOFF_READY，有已接受的初始 CLAIM 和 RESUME 记录，也有实际数学与实现交付，不能称其从未推进。

进一步复用完整覆盖 11 月 20 日以后事件的原始第 18 页，并合并本窗口评论后，11 月 24 日四项、11 月 29 日 cross/frustum 两项和 11 月 30 日新建两项，共八个精确 Task-ID，自各自首次刊行以来均没有匹配的 Source CLAIM。详见 `power_eight_lifecycle_check.json`。这是“尚未正式领取”的具体历史证据，不能扩张为相关主题没有数学成果，也不推广为整个 READY 池的全生命周期结论。

详见 `backlog_audit.md` 和 `power_source_live_join.json`。任务文件中的 owner=unassigned 不是运行时 owner，也不是从未工作证明。

## 3. 研究集中与新领取稀少同时发生

在上述冻结的 Activity 主记录树中，完整起止差分得到 142 条新增检查点，原有 event ID 没有修改或删除：

| 描述性研究线 | 新增 Activity 检查点 | 占 142 条的比例 |
|---|---:|---:|
| R1 / R284 算术前沿 | 47 | 33.10% |
| R6 / PREFIX 联合模型 | 46 | 32.39% |
| R3 / 联合观察编码 | 24 | 16.90% |
| T6 / Q18 精确秩前沿 | 16 | 11.27% |
| POWER | 4 | 2.82% |
| RH 两个会话 | 4 | 2.82% |
| 公开数学吸收 | 1 | 0.70% |
| 合计 | 142 | 100% |

前两条占 65.49%，前四条占 93.66%。140 条来自窗口开始前已存在的 Activity。

**这是已登记 Activity 检查点的分布，不能直接叫“93.66% 的算力”。** 不同线的登记频率不同；R2、R4 的最新自动化结果也显示持续研究，却没有进入这份新增 Activity 主记录统计。未登记、未关联、尚未出版的研究及 CPU/GPU/token 用量不在本次数据中。不能将表格当作全项目科研产量、价值或资源账单。

同一名义 48 小时窗口中，Issue #240 完整分页只得到 5 条新评论：

- 2 次 CLAIM，全部属于同一 LOW-CORANK 任务、同一研究会话；
- 2 次 HANDOFF；
- 1 次 Driver AUTHORIZE。

两次 CLAIM 中一次是初始领取，一次是同任务的 RESUME。两段 CLAIM→HANDOFF 的墙钟跨度分别为 26 分 52 秒、11 分 42 秒；并不能说这个任务占满了 48 小时。正式 Result 和 Review 目录在起止 pin 的树 SHA 相同。

原始领取：
[初始 CLAIM](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7267096124)；
[初次 HANDOFF](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7267489218)；
[RESUME CLAIM](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7278720600)；
[再次 HANDOFF](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-7278989881)。

这证明在观察窗口内，正式任务的新领取覆盖极低，而既有独立研究继续推进。不能把少量 CLAIM 误读为少量科研，也不能把大量科研检查点误读为积压消化。

## 4. 主要原因：公平机制没有覆盖持续投入

### 4.1 当前公平账本按成功领取计数

选择器的 P0/P1/P2/P3 基准权重是 40/30/20/10。源码重放 AVAILABLE 和成功 CLAIM 事件，形成优先级及方向的服务余额。不统计模型 token、计算时间、对话持续轮数或每个研究单元的实际成本。

因此，某研究线开始后连续推进数十轮，不会仅因消耗了这些轮次而在这个账本里自动增加数十次服务成本。公平的是新领取机会的某种分配，不是整个项目的持续投入。

本轮直接对比 deployed code `377d036` 与 current frozen code `ce53f1a`：选择器、顶层 router、reducer、dispatch core 均为相同 Git blob 和相同字节；policy 的 selection_policy 整块也相同。随机实现最迟在 11 月 11 日提交 `929e6e9b` 已存在。

源码：
[公平计量](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_fair_selection.py#L217-L302)；
[当前权重](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_runtime_policy_v2.json#L11-L47)。

### 4.2 定时执行优先恢复原有前沿

当前有五条启用的 research1/2/3/4/6 小时研究会话，加一条整点研究任务；另有两条每小时驾驶员会话。它们都使用 existing_chat。

research1–6 的当前提示要求选择独立科学单元、接续最新已验证前沿。整点研究提示更明确：先恢复本会话前沿；只有没有自身可恢复前沿，或已经合法交接且路由允许时，才 fresh dispatch；每一实质单元完成后保存，再继续下一单元。

这些要求保护研究连续性，但没有同时约定持续线的服务预算、重新进入全局竞争的固定边界或冷任务专用执行时隙。开放母目标通常总能产生下一问题。“还有自己的前沿”因而可以长期为继续同一线提供理由。

最近完成结果显示研究1仍在 R284ND、研究2在 X6 R384、研究3在 R934、研究4在 EC49、研究6在 PREFIX1225、整点任务在 T6/Q18。它们有实际科学增量。问题是这些增量大多继续沿固定会话发生，未转化为其他积压任务的首次领取。

### 4.3 候选选择与真实研究者消费之间缺少已验证的交付闭环

积压分流驾驶员的目标是协调真实领取，并核对随后研究。但其最新可读成功结果是香港时间 12 月 1 日 14:30 调度的一轮：

- 累计历史资格核验候选 24；
- 新增实际 CLAIM = 0；
- 新增实际 RUN = 0；
- 保存到 checkpoint revision 621；
- 明确记载“正式积压消化仍未改善”，并以当前研究者仍有前沿、尚未确认合法转换边界为原因。

下一轮 15:30 调度的 run 被平台记为 failed；其具体原因未暴露。不能拿前一轮的 transient identity 错误当作这一失败的已证原因。

运行结果表明，当前分流工作主要停留在核查、保留选中对象、协调和等待边界；尚未证明它能稳定把积压候选送到一个实际会话并完成首次领取。任务机服务自身也明确 `agent_launch` 和 `remote_mathematical_compute` 不启用；发布任务、生成选择或保存说明不会自行启动模型研究。

这不是对研究者空闲或不合作的判断。真正缺少的是：适当单元结束时，谁负责消费哪个正式候选、如何收到、如何确认、未消费时如何有界恢复的实际证据。

### 4.4 等待加权不提供首次服务期限

普通入口一次只返回一个任务，已核模块中没有批量抽取、批内去重、首轮覆盖或最长等待保证。

等待项 age = 1 + min(3, 等待天数/7)，最高4；当前出版物未领取加成×1.5，显示权重最高可到6。但这是“同一方向内部任务”的第三层权重。抽签先选优先级，再选 parent_task 方向，再选方向内任务。单独占一个方向的任务，第三层没有竞争，未领取加成与次数降权不会改变该任务的整体中签概率；跨方向的年龄因子最高×2。

候选中任一历史降级标志还会关闭本轮所有优先级和方向余额修正。当前出版物计数也不能代表同一任务全部历史。上述机制能改善部分随机机会，但没有等待上界；新抽签稀少时，单独提高老任务显示权重解决不了持续投入分配问题。

详见 `code_audit.md`。生产候选中的 singleton/degraded 占比本轮未取得，不对这些边界的实际贡献做量化归因。

## 5. 已确认的衔接阻力与次要因素

### 5.1 接续回执的新旧前任不一致

[Issue #3070](https://github.com/awdawmip/enterprise-math/issues/3070) 及其 12 月 1 日凌晨复现记录表明：X6/T6 的某些 nested continuation 字段仍指旧 claim，另外的最新状态及顶层 typed transition 已指正确新前任。

这是确切的一致性缺陷。其范围应限定为相应投影；已有评论明确顶层 typed continuation 曾给出正确参数，且没有实际 prepare 失败证据。不能将其当所有任务都无法开始的总门禁。

### 5.2 主题名反复代替正式 Task-ID

[Issue #3071](https://github.com/awdawmip/enterprise-math/issues/3071) 的原始回执核对确认：研究2多次请求字面 `task_id=X6`，返回没有出版目录；保留的正式候选实际是 `RS-X6-NATIVE-ROTATION-DYNAMICS`。多次协调记录后仍出现相同查询。

这说明至少在该实例，主题查询与正式候选消费没有接起来，问题记录也没有形成可靠的执行端纠正。静态 X6 独立研究与 native rotation 有不同科学范围，不能强行并为一个任务；应让适格研究者消费真实 selection/Task-ID，或诚实维持独立研究的记录。

### 5.3 运行容量减少及短暂故障

research5 当前停用，最后运行及状态更新在 11 月 23 日；每小时控制面巡检也停用。两个发现/重访周期任务同样停用。减少执行或维护机会可能加重积压，但本次未取得停用原因，不能推成主因。

本轮状态读取显示：控制面 active_jobs=0，没有命中数量配额，generation capacity READY；库存请求最终成功。此前确有 SOURCE_LOCK_BUSY、身份检查不可用等 transient 记录，且最新分流 run failed，但没有证据说明当前数百积压全由后台持续拥塞造成。`canonical_execution_max_parallelism=1` 是原生控制操作的串行界限，不是全部研究会话只有一个算力槽。

### 5.4 列表和最终资格判定还存在边界不一致

源码隔离检查复现了 parent-objective wrapper 接线差异：同一合成 CLOSED parent 任务，public reducer 返回 PARENT_OBJECTIVE_CLOSED，core-defined 全表投影仍返回 NEEDS_DISPATCH。普通路由未补做显式 assigned 入口的 dependency release 检查，9 月 POWER 三子任务虽有字符串依赖仍显示 READY。

这些发现影响“看起来可派发”与“真正可领取”的一致性。纯函数/接线桩没有覆盖 native 完整授权链，本轮不将其当作大量任务从未启动的已证直接原因，也不据此宣称最终可越过授权。

## 6. 应优先纠正的机制与验收

以下是诊断后的改进建议，没有在本轮改动运行配置或替他人领取任务。

1. **让实际研究会话在有界科学单元结束后参与重新分配。** 继续保护正在完成的证明、实验、owner 和未决请求；同时明确“继续同一单元”和“选择下一单元”的区别，避免开放母目标永久绕过公平分配。
2. **为长期未启动任务保留真实执行机会。** 使用用户要求的按权重范围抽取多个任务、批内去重及可用研究会话消费；选中数量应与实际可执行会话匹配。不能只生产候选列表。
3. **贯通原选择→研究者收到→资格判断→prepare→实际 CLAIM/RUN→首个科学增量。** 保留原请求、真实身份和旧贡献；每步给出实际回执和失败原因。已有原选择应被消费或按明确理由释放，不反复抽签直到得到偏爱的任务。
4. **把持续投入纳入公平核算。** 使用可取得的有效研究轮次、实际运行用量或有界服务单元；同时记录方向总投入和现行出版物以外的同任务历史，避免长期续接和重发出版物把成本隐藏。
5. **将“冷任务覆盖”设为单独验收指标。** 至少观察首次成功领取的不同 Task-ID 数、随后真正产出首个结果的数量、候选最大等待和方向服务份额。检查点数量、协调报告数及 selected=true 均不能替代这些指标。
6. **按已知缺陷修复实际接线。** 对 #3070 的前任字段一致性、#3071 的正式 Task-ID 消费和负查询持久化做针对性回归；区别源码修复、部署、实际消费。隔离桩发现的 parent/依赖判定也应进入现有维护路径，以完整原生回执验证。

合理的首个验收应是：此前一直等待的若干不同任务，真实取得各自的首次 CLAIM/RUN，并形成可复算的科学增量；同时既有研究前沿完整保留。再次报告“已启用随机抽取”不足以证明这项问题解决。

## 7. 未知与结论强度

- 已证：当前库存与分页完整性、窗口内 CLAIM 极少、已登记 Activity 集中、部署选择器与静态实现对应、当前自动化恢复倾向、分流最新成功轮新增领取为0、具体投影/标识衔接问题。
- 机制推断：固定续接优先且不按持续投入计费，是积压长期得不到服务的主要解释；该判断由代码、当前提示和真实事件共同支持。
- 未量化：逐任务 CPU/GPU/token 或完整运行时间占比；全部历史从未研究的任务总数；完整候选池的 degraded/singleton 组成；每个具体任务未被消费的逐一原因；平台失败 run 的根因。
- 未证明：所有 READY 都通过最终执行授权；全部衔接问题导致实际 prepare 失败；某数学方向不值得继续；新的最大等待保证已经部署。

## 8. 复核文件

- `inventory.json` — 全部 552 项原生投影必要字段、数据 pin、事件摘要及非原子读取说明。
- `event_summary.json` / `events_audit.md` — 事件完整窗口、Activity 完整树差分及口径。
- `power_eight_lifecycle_check.json` — 八个具体 POWER 任务从首次刊行以来没有 Source CLAIM 的事件覆盖核对。
- `automation_config.json` / `automation_summary.json` / `backlog_latest_result.json` — 现行项目自动化和最近运行证据。
- `service_diagnostic_summary.json` — 当时的控制容量、执行 code pin 与未启用的 worker launch。
- `code_audit.md` / `code_version_comparison.json` / `pure_selection_probes.json` / `pure_selection_probes.py` — 源码证据、隔离实验和边界。
- `backlog_audit.md` / `power_source_live_join.json` — POWER 代表样本与当前刊物、依赖及状态。
- `existing_control_issues_3070_3071.json` — 当时可读的问题及评论，保留事实修正和限定。

本文保存诊断与后续验收点，不改变任务、会话、调度、审核或数学接受状态。

