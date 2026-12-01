# 任务积压源侧审查：POWER 代表组、依赖与隔离

## 结论与范围

当前可确认的是：任务系统存在大量等待调度的条目，其中一部分已经有研究和交接，另一部分当前仍为 READY；它们不能统称为“发布后从未推进”。POWER 代表组也不是同一种情况：13 个精确 `RS-POWER-*` / `RTASK-POWER-*` task_id 中，12 个当前为 READY，低核维任务为 HANDOFF_READY。四份昨日刊物全是 P2/MEDIUM、无硬性依赖，均在当前列表等待领取；其中两个是旧 task_id 的第 3 代更新，两个才是新 task_id。

本审查只读，未领取、派发、修改状态、重做数学或远端写入。静态源冻结在 enterprise-math `ce53f1afaaa14c3f7294d638f233f897207ac8c1`；43 份定向源文件逐一匹配完整 Git 树的 blob SHA-1，未用本地文件缺失推断远端缺失。完整树包含 560 个 task_id 目录、685 份不可变刊物和 912 份 taskbook 文件；后两者不能当作当前待办数。

当前表使用父代理取得的 canonical read：`canonical_inventory_20261201T075951Z.json`，552 行，列表 observed_at 为 2026-12-01 07:59:51.977735 UTC。其 Source 是 `9c481e149efeca2ed03d97a90d1b4ef7d04da593`，receipt observed_at 为 08:01:11.365145 UTC，Issue 240 共 1781 条评论。读取声明完整事件页已重新验证、Issue 在读取结束时未变，但 Source 在期间前进，明确 `atomic_snapshot_proved=false`。因此静态源与 live 表是分别记录来源的联接，不是一个原子快照。13 个 POWER 当前 publication_id 全部与冻结源一致。

## 1. 全表口径：349 个待调度不等于 349 个从未开始

| 当前派发分类 | 数量 | 解释边界 |
|---|---:|---|
| NEEDS_DISPATCH | 349 | 列表认为需要后续调度；并非历史首次执行计数，也不是写入/执行授权 |
| COMPLETE | 145 | 包括 DONE 135、SUPERSEDED 10 |
| BLOCKED | 38 | 当前投影明确阻塞 |
| DORMANT | 20 | 当前投影休眠；不能加进待调度再声称均被卡住 |
| LEASED | 0 | 该快照没有现行任务租约；不表示没有人在别的持久会话或研究线工作 |

349 个 NEEDS_DISPATCH 内部是 **READY 232、HANDOFF_READY 105、FROZEN_RETURN 12**。后两类合计 117 行已经处在交接或返还前沿，不能称为从未推进。READY 本身也只能证明当前状态；首次 CLAIM、过去的旧刊物工作、已过期租约、被拒绝事件都需要历史事件另核。

38 个 BLOCKED 与 20 个 DORMANT 是 349 之外的分类，不能用它们解释 349 的全部成因。发布任务只登记问题和可消费前沿，不会自动制造研究会话、CLAIM 或算力。当前 POWER READY 行给出的后续操作是 `REGISTER_NEW_SESSION_AND_CLAIM_CURRENT_PUBLICATION`；低核维行要求携带前序 claim 与前沿的 typed continuation。

## 2. POWER 13 项的逐项核对

下表年龄按“首次不可变刊物 published_at → live observed_at”计算，不把某代刊物更新当作任务首次创建。所有 13 行的 dispatch_state 均为 NEEDS_DISPATCH，claim_id/researcher_id/lease_until 当前均为空。

| 任务与固定源 | 优先级/杠杆 | 当前刊物 | 首次登记至快照 | 当前状态 | 依赖与解释 |
|---|---|---|---|---|---|
| [认证残差格](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RS-POWER-CERTIFIED-RESIDUAL-LATTICE-20261124.md) | P2/HIGH | TP2-3255B42C5DCC00A62CC7，g1 | 6 天 20 小时 30 分 | READY | dependencies=[] |
| [耦合截锥覆盖](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129_R85_AUDIT.md) | P2/MEDIUM | TP2-A9A972EA6F62DDA7709E，g3 | 2 天 4 小时 53 分 | READY | dependencies=[]；当前 g3 仅约 21 小时 12 分 |
| [跨嵌入分支覆盖](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129_R85_AUDIT.md) | P2/MEDIUM | TP2-99D9A6F733BEE27F1484，g3 | 2 天 4 小时 53 分 | READY | dependencies=[]；当前 g3 仅约 21 小时 12 分 |
| [Frobenius 同余提升](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RS-POWER-FROBENIUS-CONGRUENCE-LIFT-20261130.md) | P2/MEDIUM | TP2-4DEAD138F2A79656F5B8，g1 | 21 小时 12 分 | READY | dependencies=[]；虽有 parent_task_id，正文明确母任务不构成硬性启动依赖 |
| [Frobenius 截面分离](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RS-POWER-FROBENIUS-SECTION-SEPARATION-20261124.md) | P2/MEDIUM | TP2-65B32E1AB172F45CF517，g1 | 6 天 20 小时 30 分 | READY | dependencies=[] |
| [增量未来安全商](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RS-POWER-INCREMENTAL-FUTURE-QUOTIENT-20261124.md) | P1/HIGH | TP2-DD8B3B7291FF9E6FD8C0，g1 | 6 天 20 小时 30 分 | READY | dependencies=[]；等待不限于 P2 |
| [低核维恢复](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129_R79.md) | P2/MEDIUM | TP2-8A4C2D65BCCB2973E119，g2 | 2 天 4 小时 53 分 | HANDOFF_READY | 有前序工作；不能重置为首次领取 |
| [求解器证据正确性](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RS-POWER-SOLVER-EVIDENCE-CORRECTNESS-20261130.md) | P2/MEDIUM | TP2-892901BE4F72BBC335B8，g1 | 21 小时 12 分 | READY | dependencies=[]；下一步要求先核当前主干和同项在途修复 |
| [任务精度编译](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RS-POWER-TASK-PRECISION-COMPILER-20261124.md) | P1/HIGH | TP2-D2EFEEFB3E6FCC346366，g1 | 6 天 20 小时 30 分 | READY | dependencies=[]；正文明确与增量商任务不互为前置 |
| [高丢失稀疏构造](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RTASK-POWER-HIGH-ERASURE-SPARSE-20260927.md) | P2/MEDIUM | TP2-89CBBF51A73C72E8AC03，g1 | 65 天 3 小时 47 分 | READY | taskbook 字符串依赖 INTAKE；与列表存在下述语义差异 |
| [保护核心权衡](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RTASK-POWER-PROTECTED-CORE-TRADEOFF-20260927.md) | P2/MEDIUM | TP2-646D0B27DC35523DB51E，g1 | 65 天 3 小时 47 分 | READY | 同上 |
| [抗丢失成果纳入](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RTASK-POWER-ROBUST-INTAKE-20260927.md) | P2/MEDIUM | TP2-28C83A92FAA12A5904B8，g1 | 65 天 3 小时 47 分 | READY | dependencies=[]；是三项的共同父基线 |
| [位置数间隙](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_tasks/RTASK-POWER-ROBUST-MARK-GAP-20260927.md) | P2/MEDIUM | TP2-9951048284501AB36F70，g1 | 65 天 3 小时 47 分 | READY | 字符串依赖 INTAKE；不能据 READY 推断其依赖已满足 |

四份 11 月 30 日刊物统一 published_at 为 `2026-11-30T10:48:11.296801+00:00`；cross/frustum 的首次刊物在 `2026-11-29T03:07:01.758399+00:00`。11 月 24 日四项首次刊物统一为 `2026-11-24T11:29:51.000606+00:00`；9 月 27 日四项为 `2026-09-27T04:13:20.155358+00:00`。21 小时的新刊物本身不足以证明长期饥饿；65 天的旧 READY 条目才是需要追溯服务机会的强候选。

## 3. 低核维已有工作；成果不等于当前刊物字段中的 owner

低核维当前 live 明确保留前序 claim `MCP-34b8d860692046373493f907`、Issue comment `7278720600`，要求 `PREPARE_TYPED_CONTINUATION_WITH_EXACT_PREDECESSOR_AND_FRONTIER`。下一步前沿已指向 POWER `d49facb51533f2f3ad83e9a5b9644c04caf25149` 与保存的 EM 证明，说明实际工作已更新，不能因不可变刊物仍写 `taskbook/unassigned` 而认定无人推进。

完整 `research_execution_records` 树（truncated=false，644 entries）中，13 个 POWER task_id 只有低核维拥有两份执行绑定：

- [ER-0D3ADFAB85A182834EE1](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_execution_records/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129/ER-0D3ADFAB85A182834EE1.json)：11 月 30 日 02:28:59 准备。
- [ER-59A7734C3A9DB39CFC44](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_execution_records/RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129/ER-59A7734C3A9DB39CFC44.json)：11 月 30 日 12:28:00 准备，续接前序。

两文件本身都是 CLAIM_INTENT；accepted CLAIM 仍须以事件归约为准，不能把准备文件当成领取成功。完整 `research_result_records` 树（truncated=false，387 entries）没有上述任一 POWER task_id 的目录。这证明其尚无该目录中的不可变 Result 记录，**不证明没有数学成果**。模 4 与低核维作者包已被 [出版概览与保留低核维交接说明](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_notes/driver_publications/2026-11-30_power_f8fa80/README.md) 和新任务前沿消费。无 Task Result、当前 HANDOFF、外部研究笔记、已完成子结论是不同层次。

## 4. 真阻塞与隔离：不能直接数登记行

13 个 POWER task_id 在当前 publication / integrity / semantic 三份隔离注册表均无匹配条目。四项新任务的等待不能归因于这些隔离。

整个注册表与 live 联接后，边界很清楚：

| 源注册表 | 注册行数 | 同 task_id 当前 live 分类 | 可复核代表 |
|---|---:|---|---|
| [publication_quarantines](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_task_publication_quarantines.json) | 5 | 5 BLOCKED | P000-L1-NATIVE-CARRIER-CONTACT-BRIDGE 当前无 operational publication，须解决刊物分叉 |
| [integrity_quarantines](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_task_integrity_quarantines.json) | 15 | 5 BLOCKED、9 NEEDS_DISPATCH、1 COMPLETE | NOLLM-EISENSTEIN-ROTATION-ATLAS、SHOR-FAST-ROUGH-INTERVAL-GCD、SIMPLE-LOOP-R4-MACRO-DEPTH-CLASSIFICATION 当前要求修复/重发；另两项 BLOCKED 的实际理由是等待有权来源审查 |
| [semantic_integrity_quarantines](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_task_semantic_integrity_quarantines.json) | 1 | 1 BLOCKED | NATIVE-FILAMENT-COUPLED-SELECTION-EXTERNAL-NOVELTY-INDEPENDENT-REEXECUTION 须有权审查并保语义发布替代代次 |

例如同处 integrity 注册表的 N-COUPLED-ASYMMETRIC-SINGULARIZATION-PRIMITIVE 当前已 DONE/COMPLETE，P000-6D-ROTATION-PRIOR-ART-DUPLICATION-AUDIT 当前为 HANDOFF_READY。登记条目保留了历史 fault isolation 信息，不能把 15 行都算成当前 15 个执行阻塞，更不能再加 34 行 historical record-audit quarantine。具体当前原因必须取 live 行并和精确刊物、代码门禁相对照。

## 5. 三个 9 月子任务存在依赖投影差异

三个 taskbook 各写：

```json
"dependencies": ["RTASK-POWER-ROBUST-INTAKE-20260927"]
```

正文也明确说父任务尚无 Result、子任务须待其依赖满足。它们的刊物 JSON 却没有 dependencies 字段，所以只读 `research_task_records` 会漏掉依赖。当前父 INTAKE 自身为 READY，没有 POWER Result 目录；三个子任务仍显示 READY/NEEDS_DISPATCH。

源码交叉核说明这不是“已经被依赖门禁阻塞”的证据：[research_dependency_release.py](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/control_plane/research_dependency_release.py) 要求 typed task_id/required_artifact 义务与 canonically applied UNBLOCK；而 [research_control_dispatch.py](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_control_dispatch.py) 的普通 route_control → route_from_candidates 在有效状态之后进入候选选择，没有同样的 dependency_release 调用；显式 assigned_research_route 才调用它。因而这些字符串依赖的任务至少可能进入普通抽签候选。更低层 execution prepare/authorize 没有在本次源侧审查终验，不能进一步声称它们最终能够合法执行。

准确结论是：任务正文、任务列表与不同派发路径对依赖的处理尚未形成一致的可见语义。这会使“READY 可领取”“有依赖应等待”“为什么从未开始”的解释混在一起。需要修复的是精确依赖表达和统一资格判定；本次未修改任何字段或解除依赖。

## 6. 优先级与旧报表的解释边界

[运行政策](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_runtime_policy_v2.json) 配置 P0/P1/P2/P3 权重 40/30/20/10，方法为 SEEDED_WEIGHTED_WAITING_ROTATION_V1；等待刻度 7 天、最大等待 bonus 3、unclaimed bonus 1.5。[派发契约](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_dispatch_contract.json) 说明公平服务量依据 reducer 接纳的成功 CLAIM 与可用性变化，不以 Activity 笔记数量计服务，也不抢占现有 owner。这不是“P0/P1 清空前 P2 永远不能执行”的严格优先级队列。

因此 P2 本身不足以解释积压；11 月 24 日两个 P1/HIGH 任务仍为 READY 是直接对照。这个源侧审查没有取得逐候选 service/availability 的完整历史，不能声称已经证明 POWER lane 长期被少分了特定比例。实际候选池、旧会话延续和各轮抽签记录应由派发路径审查与事件统计补足。

另一个易误读入口是当前 Source 下 [control_plane/chatgpt_dispatch_receipt.json](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/control_plane/chatgpt_dispatch_receipt.json)：文件名像最新回执，内容却是 **2026-09-22 01:22:13 UTC** 生成，Source 为 `a8234fccf1b968567feb12b8351c3d1a1faaaa8d`，Issue 当时仅 949 条评论；相邻历史回执目录最后也停在 9 月 22 日。不能用它作 12 月 1 日的状态、公平性或已派发证明。

## 7. 可对用户说的话与仍需历史证明的内容

有充分证据说明：大量等待是真实的，且有些任务已经等了两个多月；等待并不只发生在低优先级任务。任务被发布不等于有执行者从一般候选池领取，已有工作又可能停在交接而非完成。因此应分别看首次启动覆盖、已有前沿续接、来源隔离修复与科学产物纳入，不能用一个总待办数字或“正在研究”概括。

不应仅凭本报告宣称全部 232 个 READY 都从未有 accepted CLAIM，也不应把 38 个 BLOCKED、20 个 DORMANT当作其余 349 的解释。四项新刊物只有约 21 小时，不单独作为长期积压的证明。9 月旧 POWER 任务可确定当前仍 READY、无执行绑定/Result 源目录；从首次发布以来的全部 accepted CLAIM 断言仍须完整事件时窗证明。父代理的事件审查正在为 11 月任务补充这个更强结论，本报告的源/live 表本身不冒充历史重放。

## 复现

在共享目录运行：

```bash
python /workspace/scratch/8b663e9bf7b6/dispatch_audit/backlog/analyze_backlog.py
```

输入为已保存的完整树、43 份固定源文件与既有 canonical live JSON。输出 `analysis_summary.json`，包含年龄、精确 publication_id 联接、源文件 hash、依赖字段、执行/Result 目录覆盖、隔离注册表与 live 分类联接。该命令无网络访问与远端写入，不产生执行授权，也不做全仓审计。
