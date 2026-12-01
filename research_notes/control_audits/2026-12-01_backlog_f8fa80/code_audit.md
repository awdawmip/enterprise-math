# Enterprise Math 调度实现只读审计（最终）

审查日期：2026-12-01。冻结源码：ce53f1afaaa14c3f7294d638f233f897207ac8c1。父代理刷新并负责 GLOBAL_KNOWLEDGE_V1 及 EM 控制入口；本审查不进行领取、实际 dispatch、角色注册或远端写入。范围为候选形成、随机与公平计费、长期未启动任务的机会，以及实现与声明的对应。所有运行仅针对本目录冻结代码的合成输入或隔离接线桩。

## 主要判断

1. 随机加权轮转确实已经实现；不是按 P0、P1、P2 顺次扫描。实现提交为 929e6e9bf0427f2ca96b9a756de277d12295829d（2026-11-11 08:21:21 UTC）。不能把算力集中直接解释成“随机功能根本没有部署”。
2. 系统均衡的是新研究单元的成功 CLAIM 次数，未对 token、模型时间、实际计算时间或会话持续长度计费。一个任务在已选会话中持续推进，不会因此自动让出资源。
3. 普通入口每次只返回一个目标。此处没有批量抽取、批内去重、首轮全覆盖、最长等待期限或周期性主动派发机制；外部调用方是否以批次驱动，需要父代理核实。因此“按权重随机”已实现，不等于“每轮若干任务同步推进”已完整实现。
4. 等待和未领取加成是有限偏置，不是服务保证。尤其，未领取 ×1.5 与 CLAIM 次数降权仅用于同一 parent-task 方向内部；独占一个方向的任务，两个因子不影响其整体中签概率。
5. 历史缺失可全局关闭本次抽签的优先级和方向余额修正；当前 publication 的历史才进入普通公平计费，不能把显示的 claim count=0 等同“这个任务历史上从未工作”。
6. 另有一个隔离复核成立的 Objective 门禁接线差异，以及普通 routing 不补检 dependency 的边界；两者要与 native 全栈状态交叉核实，不能只据列表 READY 判定最终执行授权。

## 1. 源码与 native 运行版本对应

父代理提供 native inventory 的 code_sha=377d036316e10ade56d6c555358cd394e73a6e90，data/source_sha=9c481e149efeca2ed03d97a90d1b4ef7d04da593，current_at_admission=true。本代理直接读取 code_sha 的对应文件，与冻结 ce53f1a 比较：

| 文件 | 对比结果 |
|---|---|
| tools/research_fair_selection.py | blob SHA、字节完全相同：42edfc233bb4f23d8149e9a6f601c47bc1610f01 |
| research_control_dispatch.py | blob SHA、字节完全相同：ed7f7d56cdeafb661eff0a71eb9013747c6e09c4 |
| tools/research_runtime_reducer.py | blob SHA、字节完全相同：20399eb24d4c16666d327270d9f4bd4445cb4c1b |
| tools/research_dispatch_core.py | blob SHA、字节完全相同：fa5083d108eaeb324a5190b27ebffc98e2785da3 |
| research_runtime_policy_v2.json | 整文件不同，但 selection_policy 语义完全相同。ce53f1a 额外包含 deferred LEAN_FORMALIZATION、review 与 progress_notes 字段。 |
| control_plane/research_parent_objective_dispatch_gate.py | 完全相同 |
| control_plane/research_control_bootstrap.py | ce53f1a 增加显式 publication_fault_isolation.install 调用；parent gate 的安装和末尾重绑方式相同 |

不能把 read/data/code SHA 不同本身叫作旧代码故障。load_policy(root) 读取运行数据根中的文件；仅比较 code commit 的 policy 不足以确定 native 实际采用哪一份非 selection 字段。原始比较存于 code_version_comparison.json。

## 2. 候选如何形成

- [route_control，662–734](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_control_dispatch.py#L662-L734)：先处理显式 assigned 请求；普通路径读取 effective_states，然后应用调用方指定的 priority、kind。默认 kind=RESEARCH，GOVERNANCE 不参与该普通池。
- [merged_definitions / registered_definition](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_dispatch_core.py#L123-L163)：从 current_records 的现行不可变任务出版物构造定义。claimable DRAFT/BACKLOG 可以转为 READY；不是遍历所有旧 taskbook 文档。
- [reduce_task，694–709](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_runtime_reducer.py#L694-L709)：DONE/SUPERSEDED→COMPLETE；完整 HARD_BLOCK→BLOCKED；有效 owner→LEASED；READY/HANDOFF_READY→NEEDS_DISPATCH；其他→DORMANT。FROZEN_RETURN 当前也投影 NEEDS_DISPATCH，并标记未 review。
- [bootstrap，213–264](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/control_plane/research_control_bootstrap.py#L213-L264)：出版物分叉、完整性、语义及 Result/Review 权限隔离；受隔离任务不能因公平排名绕过控制阻塞。
- [lane_states，36–87](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_lane_dispatch.py#L36-L87)：ACTIVE cohort 的每个 lane 分别投影；已有冻结 Result 的 lane 变为 AWAITING_COHORT_REFERENCE，任务全局为 COHORT_ACTIVE，不以全局任务再次领取。当前主路由将 lane 合入同一个公平候选池，而不是调用字典序的 select_lane 来决定最终任务。
- [route_from_candidates，343–378](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_control_dispatch.py#L343-L378)：已确认 stale 且可通过 successor 机制接手的 owner 与 fresh NEEDS_DISPATCH 一起抽签。当前权重模式下，stale 不永久排在所有新任务之前。fresh 缺 publication_id 被跳过。
- [select_state，765–807](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_runtime_reducer.py#L765-L807)：再次筛 kind、NEEDS_DISPATCH 与 deferred_new_unit_roles；若存在 OPEN_RESEARCH_FRONTIER / OWNED_RESEARCH_CONTINUATION，则 EXISTING_RESULT_DECISION、PRIOR_WORK_SCOPE_DECISION 被放入仅在主池空时才抽取的后备池。不是所有 NEEDS_DISPATCH 都在同一轮获得非零概率。
- 有效 owner 的 exact session 活跃则保护，不抢占；未知活跃性不作为 stale 候选，且只有没有 fresh 时才返回 VERIFY_SESSION_LIVENESS。[dispatch_decision](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_runtime.py#L196-L243)。

### Dependency 的层级边界

registered_definition 保留 taskbook dependencies，但普通 route_control / select_state 不调用 research_dependency_release，也不自行逐项解析依赖。typed release 检查出现在 assigned_research_route。

所以，若任务原本 READY，仅在 taskbook 写 dependencies，普通 routing 本身不会自动把它降为 BLOCKED。另一代理报告的三项 POWER 子任务字符串依赖正属于需要交叉核对的对象。此结论只到普通候选/路由层，未核 lower execution_prepare / runtime authorize，不据此断言最终能获得合法执行权限。科学依赖的硬性边界不能只由列表状态推断。

## 3. 当前随机公式及等待保障的真实范围

[policy](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_runtime_policy_v2.json#L11-L47) 启用 P0/P1/P2/P3=40/30/20/10，random_rotation=true。[_draw / _rotate](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_fair_selection.py#L131-L214) 用种子和 SHA-256 生成指数竞赛分数 -log(U)/weight。未传种子时使用 secrets.token_hex(16)，可回放种子作为输出。重试必须复用原请求种子；新研究单元必须真正开始新抽签。

抽取分三层：

1. 优先级层：base_weight × clip(1 + priority_credit, 0.25, 4)。
2. 方向层：direction_credit 的同样修正 × [1 + (max_age - 1)/3]。
3. 该方向中的任务层：age × (当前计费历史未 CLAIM ? 1.5 : 1) / [1 + min(CLAIM次数,3)]。

其中 age = 1 + min(3, 连续可执行等待天数/7)，最大4。满21天未CLAIM的“方向内任务权重”为6，此前助手的数值有代码依据；但它不是整个调度中的最终概率。

### 单任务方向是重要例外

[directions，114–125](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_fair_selection.py#L114-L125) 只沿显式 parent_task_id 链分组，不使用 parent_objective_id，不从名称或研究主题推断方向。无 parent_task_id 的任务一般独占一组。

若一个组只有一个候选，第三层必然选它，未领取×1.5、次数÷4都不能改变其入选概率。跨方向等待因子最多×2，不是×4或×6；此外可能有方向余额修正。

本地合成复核：保持方向、优先级余额及年龄不变，仅把 B 的 count 从0改100，128个相同种子下，两独立单任务方向的选中结果完全不变。此为因子作用范围的纯函数检查，不是生产负载统计。

### 历史缺失的影响

候选中只要任意一个有 scheduling_history_degraded，_rotate 的 unproved 就为真：所有候选的优先级余额和方向余额修正都停用，回到基本优先级权重与年龄因素。该缺历史任务的 waiting_days 直接取0。不是只屏蔽这一任务的余额。

合成复核中，已知历史时 P0/P2 的有效权重10/80，加入一个 degraded 标志后变40/20。详见 pure_selection_probes.json。生产中到底有多少 degraded 候选需取完整内部投影，压缩 inventory 没有这些字段，不能猜测。

### 等待不等于期限

等待从最后一次 AVAILABLE=true 边界算起，不是文档最初创建日起。新出版、从 BLOCKED 重开、租约到期等边界会改变等待起点；未知历史不凭空补债。等待奖金21天封顶，CLAIM次数惩罚3次封顶；没有“超过X天必须开始”的保障。

固定有限池、持续新随机种子、候选一直可执行时，每项有正机会，不等于有限轮次内必然获服务。若不断新增候选、优先级范围被过滤、反复转入后备池或永不经过新单元边界，仅靠这个抽签机制不能保证覆盖。

## 4. 公平余额按什么收费

[select，217–302](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_fair_selection.py#L217-L302) 重放同一认证快照内的 AVAILABLE 与成功 CLAIM：

- 按当时可用优先级比例加信用，实际 winner 减1。
- 同一优先级下的显式方向平均加信用，winner方向减1。
- 同一 target+claim_id 只计一次；失败领取、重复事件、owner续租不形成新机会。
- 不按模型消耗、CPU/GPU时间、实际对话轮数或数学计算量计费；没有资源预抢占。

因此“成功领取机会相对均衡”与“算力均衡”是两个口径。一个 CLAIM 下连续处理很久和一次很短的研究单元，公平账都可能只记1。外部显式指派、已持有任务继续推进也不等于每轮都从全局池重新抽样。

### 当前 publication 的历史，不是任务全生命周期总账

[普通 CLAIM 的出版物匹配](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_dispatch.py#L86-L161) 和 [inline envelope](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_dispatch_core.py#L301-L309) 要求当前 publication。旧代 CLAIM 保留为历史资料，但不会直接成为当前 ordinary reducer 接受的成功服务事件；初始 AVAILABLE 时钟来自 current publication_published_at。[trace 初始化](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_runtime_reducer.py#L387-L404)。

所以同task重发TP2后，当前公平投影可重新显示0次并获得“未领取”加成，也可能重置等待起点。频繁重新出版是否造成实际偏斜，需要对同task各代及迁移前ID核对。不能用 current count=0 证明从未推进。

## 5. 一个已复现的代码接线差异

### Parent Objective 门禁只绑 facade，普通全表仍可能走 core

- [handoff_scope_runtime.install](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/control_plane/research_handoff_scope_runtime.py#L35-L65) 同时重绑 public research_dispatch.reduce_definition 和 core.reduce_definition。
- [parent_objective_dispatch_gate.install](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/control_plane/research_parent_objective_dispatch_gate.py#L128-L149) 随后只重绑 public reduce_definition。
- [bootstrap 尾部](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/control_plane/research_control_bootstrap.py#L257-L264) 只将 core.merged_definitions 重绑为 public 版本，没有重绑 core.reduce_definition。
- [effective_states](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_dispatch_core.py#L842-L856) 定义在 core，其全局 reduce_definition 仍是前一层 handoff wrapper。
- 普通 [route_control](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_control_dispatch.py#L690-L715) 调用 effective_states；显式 assigned 路径直接调用 public reduce_definition。

隔离桩使用冻结源码中的真实 install 函数和提取的 effective_states 函数，唯一替代的是无副作用的数据读取器。相同 CLOSED parent：
- public reduce_definition → PARENT_OBJECTIVE_CLOSED；
- core-defined effective_states → NEEDS_DISPATCH。

这是源内接线偏差的复现，不是完整生产测试。native377d的 parent/core相同，bootstrap差异也没有修这一重绑。父代理应检查实际已有 PARKED/CLOSED parent 的任务是否在普通inventory仍为NEEDS_DISPATCH，并区分目标状态、route和最终authorize。它可能令本应退场的任务仍占候选，但没有实测不能把它直接归因于本轮集中现象。

## 6. 声明与当前实现的文档不一致

[contract 旧 invariant](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_dispatch_contract.json#L153-L153) 仍称 pending review 的 Result 不可普通研究调度；[现行 core overlay](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/tools/research_dispatch_core.py#L618-L648) 与 [现行policy](https://github.com/awdawmip/enterprise-math/blob/ce53f1afaaa14c3f7294d638f233f897207ac8c1/research_runtime_policy_v2.json#L52-L73) 明确允许科学继续，review不是强制前置，再由select_state将部分既有工作放到后备池。

这应当被报告为规则文本未完全同步，而不是擅自恢复旧 review 门禁。父代理掌握用户历史指令，决定哪部分声明应修正。contract的 selection_rule 也仍用“fewer service opportunities and older waiting tasks”的顺序叙述；当前rotation=true时实际是概率偏置而非确定排序。

## 7. 父代理应与全表/调用方交叉核实的问题

1. 未启动分母是否只包含已发布、current、实际可执行的 RESEARCH；GOVERNANCE、BLOCKED、DORMANT、COMPLETE、Result后备池分别多少。
2. 对每项“从未推进”，是否查过同task旧publication、迁移前ID、Result目录、#240原始认证CLAIM与PROGRESS；不是只看当前fair计数。
3. 当前候选中，parent_task_id缺失与单任务方向的比例；同一Objective大量不同root任务是否被当作不同方向。
4. 实际候选中 scheduling_history_degraded 的数目与原因；是否导致本轮全池关闭credit修正。
5. 实际工作每次新研究单元是否调用canonical router；调用种子/请求receipt是否正确区分新单元与重试；是否有人直接长期续作、定向指派或只筛P0/P1。
6. 是否有外部批次驱动器负责“每轮若干任务”，以及批内去重、资源预算和完成后再抽取；本审查入口只返回单项建议。
7. 父Objective已PARKED/CLOSED的任务是否因接线偏差仍进入普通候选；声明依赖任务是否只显示READY却在执行授权下层被拦截。
8. 用成功CLAIM的份额与实际计算/会话消耗的份额分别衡量集中度。没有资源账就不把CLAIM比例称作算力比例。

本地证据：source/ 为冻结源文件；deployed/ 为native code版本有差异的源文件；code_version_comparison.json 为逐文件blob比较；pure_selection_probes.py/json 为纯函数及隔离接线复核。没有执行修复。

