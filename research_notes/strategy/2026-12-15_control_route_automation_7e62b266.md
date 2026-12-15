# 进取数论：研究中控的路线保持与自动推进方案

日期：2026 年 12 月 15 日（北京时间）  
Status: PROPOSED  
Scope: CONTROL_PLANE_MAINTENANCE / NO_NEW_MATHEMATICS  
工作性质：当前机制只读审查、现有纯函数验证、实际接口抽查和实施设计。

本方案承接[AI 前沿与研究优先级评估](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_notes/strategy/2026-12-15_ai_frontier_priorities_7e62b266.md)。它没有变更生效调度、任务归属、P000、数学接纳状态或自动化启用状态。

## 一、结论

建议用最小增量把三件事接起来：

**一处当前路线入口；已有母题路线档案中的真实前沿；母题内实际工作单元选择。**

长期研究路线应该持续影响“这一轮为何研究这个具体缺口”，同时允许研究者根据新证据改变方法。母题之间继续等份支持，路线主要决定母题内部做什么。执行时复用现有 Task、CLAIM、Result、Review 和接续体系，不建立另一套任务注册表。

本次发现，影响自动推进的主要问题已不只是研究方向表述：

1. 母题内部固定优先选正式 Task，可能压住更有价值的独立复核或可移植研究。
2. 接续包携带规则引用，但没有自动读取路线正文，也没有替模型做科研选择。
3. 新科研材料没有完整进入部分旧任务的接续前沿；实际 F7 样本仍停在 B31，而 R50 已有 B128 作者结果。
4. 中控服务和恢复监督器并不启动模型；本次可见的 ChatGPT 自动化没有进取数论任务，公平账本也没有 12 月 3 日之后的服务记录。
5. 当前控制文档与已审执行代码版本不同，服务明确提示 CODE_UPGRADE_AVAILABLE。文档已发布、代码已实现和实际执行器已消费必须分别确认。

因此实施顺序应是：**先修前沿消费和母题内选题，再接通一个真实执行器的完整运行，最后扩展并行与运行频率。**

## 二、本次核查依据与范围

### 源码快照

- Enterprise Math main：73e1a28bc0a26441d2f864e32a5063103e036a61。
- Global Knowledge main：7a0385e3968f60300cc09728a31bcd3d7ce394f8。
- MCP 仓库所审 main：c1880e7d70416ac121f397c3f03ccfcce27e8039；这不是已核实的线上 MCP 部署提交。
- 已按当前 GLOBAL_KNOWLEDGE 两个规范入口、EM AGENTS.md、项目路由、P000 投影与 Source 基础包进入控制维护范围。
- 所读当前规范、源码与所有权规则用于方案评估；没有激活 Driver、创建研究身份、领取 Task 或作数学审核裁决。

### 实际接口抽查

| 观察 | 结果 | 解释范围 |
|---|---|---|
| em_status | version 0.6.11；build em-research-method-20261101 | 证明服务可达及其声明能力，不证明研究 worker 正在运行 |
| 当前控制源 | 73e1a28bc0a26441d2f864e32a5063103e036a61 | 与本次 EM 源码快照一致 |
| 已审执行代码源 | 877ca2d95945fa1d3a64c37a1395dd2753c8f648；CODE_UPGRADE_AVAILABLE | 不应把 main 的实现自动写成已部署 |
| 服务未启用的能力 | agent_launch、remote_mathematical_compute | 当前 MCP 负责控制与资料路径，不自己启动科研模型 |
| 当前账户可见 ChatGPT 自动化 | 未发现进取数论任务 | 不等于已排除所有服务器或其他账户的执行器 |
| 原生任务库存 | 558 条：NEEDS_DISPATCH 357，COMPLETE 147，BLOCKED 33，DORMANT 20，AWAITING_REVIEW 1 | 包含研究与治理条目，是控制投影，不是数学成果计数 |

任务库存观察时间为 2026-12-15 09:51:08 北京时间。原请求为 em-route-control-20261215-7e62b266-tasks，已返回 SUCCEEDED；只读取现状，没有发起执行。

### 已运行的本地检查

- 现有公平预算回归 13 项通过；每项比较 Python 与无 IO JavaScript 的完整计划输出。
- 同母题模式优先级合成探针：P3 formal 与标记 P0／strategy_preferred 的 portable 同时存在，实际仍选 formal。
- 现有 liveness 纯函数四场景符合预期：有下一步执行；重复无进展且有替代路线时换法；下一步未选时重新判断；用户明确停止时允许结束。
- 这些检查验证的是所读本地纯函数；新路线机制尚未实现，也未完成真实无人值守科研的端到端验收。

## 三、现有中控已经能做什么

### 1. 公平预算与实际执行权限已有分工

[公平预算实现](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/tools/research_equal_share.js)按 served_slots + inflight_slots 寻找有合法候选的最低水位母题，以稳定 seed 处理平局。reserve、start、finish、interrupt、cancel 和同一 run 的重试语义已经存在。

预算只是分配研究时隙，不发放 Task、CLAIM 或数学接纳权限。具体执行继续使用现行原生授权。已开始工作即使没有成功结果，也如实计入服务；未开始的取消不伪造科研消耗。各子题不因数量增加而获得额外母题份额。[资源规则](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_resource_allocation_policy.json)

原 native 的 [research_control_dispatch.py](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_control_dispatch.py) 仍承担全局路由和恢复。因此外层已经选出母题后，应沿精确 Task／continuation 路径继续，不能再调用全局选择并默默换到另一母题。

### 2. 接续、保存、作者来源和增量审核都有现成结构

现有 continuation 机制保留已完成单元、不重做项、未完前沿、输入 pin 和作者来源。新会话可以按真实权限接续，不能抢占活跃 owner。Line dossier 已有目标、关闭条件、具体命题、未决义务、下一动作、输入版本与增量审核位置。[接续协议](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/docs/RESEARCH_CONTINUATION_PROTOCOL.md)、[路线档案模板](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/templates/RESEARCH_LINE_DOSSIER.md)

父目标已有 OPEN、PARKED、CLOSED 的正式代际记录和当前 head。Task 完成、保存完成和父目标完成不是同一个状态。结果接受但任务未完、任务完成但组合研究继续，也都有既有路径。[Objective contract](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_objective_contract.json)、[Followup contract](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_driver_followup_contract.json)

### 3. 研究方法的自由度已经写进现行规则

[research_method.json](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_priorities/research_method.json) 明确：

- 思考顺序由模型选择。
- 方法可以跳过、重排和替换。
- 多项方法只是可选指导。
- 总成本核算针对算法改进主张，不是所有研究的前置门槛。
- 路线不能注入干净 FREE Phase A。
- 不增加任务注册表或新的 runtime gate。

这些特点应当保留。自动推进要规定目标、证据标准和真实执行边界，不能重新制造固定数学思考流程。

## 四、四个决定性的缺口

### 缺口一：母题内的格式顺序覆盖了科研价值判断

当前 chooseTask() 只消费 P0–P3 优先级、等待时间和成功领取次数。reserve 选择母题之后，依次检查：

- 有正式 Task，先选正式 Task；
- 否则有 Review，选 Review；
- 否则选 Portable。

这不是“谁最能解决当前问题”的比较。即使 dossier 写明 F7 现在应独立复核，只要仍有普通 formal 子题，也可能一直轮不到复核。

**最小改造：保持母题选择不变，在选定母题内部统一比较实际合法工作单元。** Formal／Review／Portable 是不同的权限与产物路径，不应永久代表科研价值高低。

### 缺口二：传递引用不等于实际读入路线

[current_normative_context()](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/control_plane/research_normative_context.py) 是纯投影：不 fetch 正文、不评估研究内容、不授予权限。startup 与 continuation 都附加它，但消费方还要读取或复用正确版本。

MCP 的 [canonical_runner](https://github.com/awdawmip/em-research-mcp/blob/c1880e7d70416ac121f397c3f03ccfcce27e8039/src/canonical_runner.py) 只是委派给该函数；[worker_pull](https://github.com/awdawmip/em-research-mcp/blob/c1880e7d70416ac121f397c3f03ccfcce27e8039/src/research_worker_pull.py) 和 [worker_transition](https://github.com/awdawmip/em-research-mcp/blob/c1880e7d70416ac121f397c3f03ccfcce27e8039/src/worker_transition.py) 负责原请求恢复、prepare、claim、open 等工具接续，没有启动科研模型，也没有加载 research_method 正文进行科学选题。

**最小改造：在实际执行器入口读取适用路线正文或来源明确的小摘要，并在既有 checkpoint 中保留本轮采用的版本。** 不必每一步重新读取，也不需要额外的读取证书体系。

### 缺口三：科学前沿与旧任务的 next_action 脱节

本次实际读取 F7 的接续包：

- Task：RS-CBRC-F7-B31-HALF-ERROR-FEASIBILITY-20261124。
- publication：TP2-6AAC1C5816D4A711AD26。
- runtime.frontier 仍是 B≤30 的基线与 B31 的待决问题。
- next_action 仍要求组装 B31 可行性模型。
- persisted_checkpoint 为 NOT_FOUND，durable_frontier 为空。
- current_normative_context 有 research_method.json 定位符，没有本次新路线正文。
- 3 条历史 source_refs 未解析；其中一条被报为不在 immutable manifest 中。

观察时间：2026-12-15 09:54:17 北京时间。原请求 em-route-control-20261215-7e62b266-f7-packet 已返回 SUCCEEDED。

但是，R50 的[作者成果](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_notes/portfolio/2026-12-12_r50/cbrc_real/README.md)已经提出 B≤127 的半误差可行性与 B128 的严格失效。进一步用 GitHub 按原 commit 读取被报未解析的[历史笔记](https://github.com/awdawmip/enterprise-math/blob/900dc3caaea4373ec81e7f58d4856210d662c1be/research_notes/driver/2026-11-22_f7_r493_bounded_gauge_rigidity_and_single_sample_uniqueness.md)，文件确实存在，blob 为 4b8c1d4131b90192da35aecaa9af3638f9820aea。

这说明至少有两条连接要补：

1. 历史定位符的按原提交读取，不能把“当前 reader 未解析”写成“历史文件不存在”。
2. 最新作者前沿要进入计划上下文，与旧任务的已接纳前沿分层呈现。

正确下一步是核对 R50 是否覆盖 B31 原任务的确切定义、自由度和量词。如果覆盖，复核并沿既有权限更新任务状态；如果不覆盖，保存真实差异并继续缺口。**不能自动接受 R50，也不应无视它从头研究 B31。**

### 缺口四：控制系统在线，不等于科研模型在运行

[份额账本](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_controls/mother_problem_service_ledger.json)当前 revision 为 677，有 226 个 run：224 个 YIELDED、2 个 CANCELLED，active_run_by_worker 为空，最近记录为北京时间 2026-12-03 07:39:31。

R50 更新到 12 月 12 日，但母题映射明确标记 service_credit=false。不能据材料更新补造预算服务，也不能据旧账本断言全部科研停止。

[Cloudflare Supervisor](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/infrastructure/cloudflare-supervisor/README.md)明确不调用 LLM；其恢复工作流只读取 owner 范围、验证交接材料并标记可恢复。当前可见 ChatGPT 自动化没有研究任务。服务的 Source sync 则只是文档同步。

**自动推进需要一个真实启用、能够调用模型和工具的执行器。** 该事实必须用真实运行证据确认。

## 五、如何让路线长期保持

### 1. 一处当前入口，避免两张独立排名表

已有 [heartbeat_world.json](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_priorities/heartbeat_world.json) 是 ACTIVE_USER_DIRECTIVE，原生规律排在其 preferred_workstreams 首位，同时明确不覆盖母题等份分配。

上轮报告应与它协调为：

- 原生心跳世界是项目研究基础和核心长期目标；
- 残差保真、未来操作下充分状态及其代价，是跨母题共同研究方法；
- F7、素数融合、Gaussian 等是近期优先收束候选；
- RH 有效化和半素数完整成本，是相关母题的当前关键缺口；
- 各母题份额仍由既有分配规则决定。

建议在现有 research_priorities 入口中保留一个简短的当前路线引用。完整评估稿保留作依据，不作为每轮全部注入的提示词。

### 2. 每条母题沿用现有 dossier

每条线只需有一份能回答实际接续问题的现状：

| 内容 | 用途 |
|---|---|
| 当前母目标和边界 | 说明为什么研究、什么算这一局部问题完成 |
| 已接纳前沿与新增作者前沿 | 避免未经审核提升，也避免忽略新研究 |
| 当前最重要缺口 | 让下一工作真正改变研究状态 |
| 可以执行的下一动作 | 允许依证据重新选择，不机械复读历史 next_action |
| 已完成／不重做项 | 防止上下文丢失导致重复 |
| 关键依赖与重新判断条件 | 外部定理更新、反例、性能失效时局部重开 |

这些不是每轮新表单。沿用现有档案的对应位置，只有语义发生变化时更新。某项确实未知就保留未知；不为了字段完整发明下一步。

### 3. 由研究问题决定方法

路线的约束应集中在目标与证据上。例如 RF 的目标可以是“给出可使用的观察时域界或证明它必须很大”，研究者可以选择消元、反例、解析方法或新的表示。

不要要求所有母题每轮都先读文献、再推导、再 Lean、再列替代路线。可验证的反例和负结论也可能是最有价值的结果。

### 4. 在有实质变化时重新选择

这些事件应触发重新判断：

- 当前义务完成。
- 反例击中候选的真实假设。
- 外部定理或关键版本发生实质变化。
- 同一行动持续没有新增信息。
- 成本优势在独立输入上消失。
- 下次再次获得该母题时隙。

它们触发的是重新判断，而不是自动否定、自动建新 Stage 或自动停题。没有新信息缺口时，允许关闭局部路线，返回现有组合研究。

## 六、母题内部选择器怎样改

推荐保留两层选择。

**外层：谁获得本轮时隙。** 使用现有最低水位、等权、共享账本、稳定 seed 和同 run 幂等，不加入战略权重。

**内层：该母题本轮做什么。** 读取当前 dossier、候选实际权限与最新证据，比较正式研究、复核、独立复算、可移植推导或外部定理连接。

不建议先设计复杂科研价值评分。可先支持一个来源清楚的母题内选择建议，由实际 Driver／researcher 作科学判断；纯函数验证成员归属、候选仍然有效和执行路径，不把文字评分当数学真理。

推荐的最小语义包括 selected work、strategy version、frontier reference 和简短选择原因。应复用既有 selection、execution 和 checkpoint 字段的扩展位；正式字段名待实现时按实际 schema 确定，不能把本报告示例当已存在 MCP 参数。

同母题合法回退继续使用 executionEvidence()：最初选择受 gate 限制时可在同母题转其他合法工作；不能换全局 dispatcher 偷换母题。正式 Review 仍使用真实审阅权限；researcher 可以独立复算并保留未接纳材料，但不冒称完成 Driver 审阅。

Driver 的数学审阅也先获相应母题份额，然后在该母题过滤审阅队列。发现元数据更新的轻量协调可记公共开销；判断证明是否正确或适用的数学工作应计入对应母题。

## 七、如何自动推进

### 1. 中控与执行器各司其职

| 组件 | 实际职责 |
|---|---|
| 当前路线与 dossier | 提供目标、前沿、当前缺口、依赖和变更理由 |
| 现有控制服务 | 处理任务、所有权、恢复、输入 pin、预算与结果记录 |
| 真实执行器 | 调用模型、使用工具、推导、计算、复核并保存 |
| 监督与触发 | 唤醒执行器、发现失败和安排恢复，不代替研究 |
| 已授权 Driver | 作组合研究与正式审核决定，维护可复用结果的真实层级 |

已有源代码中的 worker_pull 不是真正的模型执行器；它只是工具链的接续助手。

### 2. 一个执行器池服务全部母题

不必为每个母题建一套定时器。一个或多个实际 worker 共用公平账本，每次真实运行取得母题，然后执行该母题内工作。并发规模沿现有模型、预算和运行资源配置，不用增加任务数量来争份额。

如果现有服务器／Codex 研究执行环境确实具备模型调用、工具和持久保存，可将统一入口接到它。快速试运行也可使用一条明确启用的 ChatGPT 定时研究入口。本次只做方案研究，没有恢复已暂停或删除的历史任务。

推荐先让一个 worker 完成真实闭环，再恢复或扩展 worker 池。无需先把每条母题都创建为独立计划任务。

### 3. 实际控制循环

启动时先协调原运行的未知副作用，保全真正已开始的单元。随后新轮按当前份额规则选择母题，读取其当前路线和真实前沿，选择并实际推进一个有信息价值的工作单元。

时隙内，有可以继续的动作就继续，不在普通保存、发布或状态报告处要求用户再发“继续”。达到现行预算／平台边界时，保存实际成果与未完部分，合法释放并记账。下一真实运行重新参与公平分配；再次轮到该母题时从最高有效保存点继续。

这是执行控制循环，不是数学思考顺序。具体方法和何时更换方法由研究者按实际证据决定。

### 4. 自动推进如何避开空转

- 发现失败、反例或不可实现边界，保存科学信息并调整受影响构造。
- 缺一种验证环境，只把依赖该环境的检查保留待执行；继续可独立进行的工作。
- 有待审结果时，使用现有增量审阅和结果层级；不让普通未完工作无意义等待。
- 不按文件数、轮数或 PASS 数奖励；看实际解决的缺口、排除的路线、复用收益与总成本。
- 无实质变化时不逐轮通知用户；有成果、真实故障、方向变化或必需决策时报告。
- 已关闭局部问题可以没有后继 Stage；父目标尚开也不让单一母题永久占据后续时隙。
- 当前明确暂停仍有效；已完成或被新指令取代的旧暂停不因摘要恢复而复活。

## 八、八条现有路线如何进入中控

以下使用当前母题 ID，不新增资源账户。候选是科学规划，不是已领取任务。

| 路线 | 现有 mother_problem_id | 当前最值得计划的工作 |
|---|---|---|
| 残差保真 | OBJ-RESIDUAL-FAITHFUL-DISCRETE-RELATIONS | 具体观察时域界、位长代价、稳定性或不可压缩性结论 |
| 原生 X6 | OBJ-P000-ENTERPRISE-6D-ROTATION-TOMOGRAPHY | 原生更新—合法性—观察接口 |
| F7 | COHERENT_BRC_WORKING_EXTENSION | 先核对 R50 与原 B31 任务范围，再独立核验 128 阈值和全局间隙 |
| 素数融合 | OBJ-PRIME-FUSION-MACHINE-CHECKED-THEOREM-PACKAGE | 干净构建、独立验证、最小依赖与可读主定理 |
| Gaussian | MP-OAI028-GAUSSIAN-PRIME-WALKS | 全局覆盖独立复算，之后研究临界端点 |
| Carry／RH | OBJ-RH-BRC-CARRY-CLOSURE-20260909 | 外部 RH 精确对接、有效常数与适用范围 |
| Weil 样本 | EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY | 有限高度、精度、输入误差与总成本 |
| 半素数 | OBJ-SEMIPRIME-SQUARE-SHELL-FACTORIZATION | 可识别适用域、分布覆盖、预处理与失败回退后的净收益 |

这些映射引用[当前 mother map](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_controls/mother_problem_allocation_map.json)。映射中的 Task 数不等于本时刻可执行数量，执行仍使用当前原生精确验证。

尤其注意：R50 作者证据不能自动覆盖旧 Task 的冻结条件。若硬目标改变，应通过真实授权的任务修订／新 publication 明确处理。

## 九、最小实施范围

| 改动批次 | 精确接入位置 | 验收重点 |
|---|---|---|
| 1. 前沿与路线整理 | research_priorities/research_method.json；heartbeat_world.json 的既有入口；对应 line dossier | 一处当前路线，已接纳与作者前沿分层，F7 不再无视 R50 |
| 2. 母题内选择 | tools/research_equal_share.js；tools/research_equal_share.py；实际 Driver queue 消费端 | formal 不再天然压住关键复核；母题预算不变 |
| 3. 上下文消费 | research_normative_context.py；researcher_startup_packet.py；research_continuation.py；实际执行器入口 | 新启动与恢复都实际消费当前适用路线，冻结科学 pin 不变 |
| 4. 历史来源与接续 | 现有 artifact/reference reader 与 Task frontier 对接 | 原 commit:path 可读；未解析不误报为不存在；正确关联新旧前沿 |
| 5. 一轮真实自动运行 | 已选实际 worker／触发器，复用现有原生操作 | 唤醒、取时隙、真实研究、保存、finish、再次恢复 |
| 6. 扩大运行 | 同一个 worker 池与账本 | 新并发不破坏公平、所有权和非重复计费 |

第一阶段可以采用当前 Source 的 JS 规划器加精确 Task／continuation 路径，不必等待后端增加预算 API。如果修改 canonical packet producer 或服务 reader，则需要单独部署与真实回读；CODE_UPGRADE_AVAILABLE 不能靠修改文档消除。

这里不建议同时重构 Task schema、CLAIM 系统、Result／Review 状态机、身份服务和预算账本；它们已经提供本方案所需的主要结构。

## 十、验收情境

下表是新增设计的验收目标，并非本次已全部执行。

| 情境 | 正确表现 |
|---|---|
| 高战略优先级母题已多获服务，另一母题低水位 | 仍先给低水位合法母题 |
| 某母题有普通 formal，也有关键复核 | 实际选择器能够选复核，依原权限执行 |
| 子题数增加 | 不增加母题份额 |
| 已有活跃 owner 执行时路线更新 | 保护真实在途单元和冻结输入，在合法边界应用变化 |
| FREE Phase A | 不加载当前策略、结果菜单或成功路线 |
| 局部 PASS，无新信息缺口 | 允许关闭局部路线，不生成无价值 Stage N+1 |
| 反例或负定理 | 如实保存、计费，并调整受影响构造 |
| 外部定理撤回或修正 | 只重开实际依赖，不自动否定无关结果 |
| 旧暂停已被当前恢复指令替代 | 不复活旧暂停；其他仍有效暂停保留 |
| 预算结束且父目标 OPEN | 保存、合法交接，下轮重新分配 |
| 部分环境缺失 | 可行的独立工作继续，未跑检查保留待验证 |
| Source 已更新而 worker 仍用旧入口 | 验收未完成；必须观察真实消费 |
| 同一 run 写结果未知后重试 | 使用原 ID 和回执协调，不重新抽签或双计 |
| F7 B31 旧任务遇到 R50 B128 作者成果 | 先核对语义覆盖，再审阅／修订／补缺口，不自动接纳也不从零重做 |
| 旧 commit:path 在 packet 未解析但 GitHub 可读 | 按精确历史版本解析，不删除来源或伪造新前沿 |
| 新执行器恢复 | 继承实际前沿与作者贡献，不因新身份声称独立审阅 |

端到端验收至少要实际看到：同一真实运行取得份额、执行具体科学动作、保存不可变证据、正确结束预算；下一运行公平轮转，之后能恢复先前母题。单元测试、文件发布、服务在线均不能替代这一项。

## 十一、推荐的启动提示增量

仅作为实现时的英文草案，未写入任何生效 worker。应引用当前入口，不复制完整策略或固定步骤：

> Within the currently allocated mother-problem budget, use the applicable current strategy and the highest preserved scientific frontier to choose useful work. Distinguish accepted results from newer author evidence. Reassess an old next action when relevant evidence has changed. Choose mathematical methods autonomously and preserve valuable counterexamples and negative results. Use the existing task, ownership, source-firewall, persistence and budget boundaries. Continue useful work within the current run, preserve the actual unfinished frontier at handoff, and let the next real run obtain its own fair allocation.

实际入口还应保留当前身份、工具和环境配置；这段文字不授任何执行、审阅或部署权限。

## 十二、第一项实施应选什么

建议以 **F7 的旧 B31 接续与 R50 新作者成果对接**作为首个端到端样本。它同时检查：

- 新前沿能否被实际发现。
- 原任务与新结果的语义能否准确比较。
- 母题内选择能否转向必要的复核。
- 未接纳结果是否保持正确层级。
- 旧来源能否按精确提交读取。
- 新 worker 能否保存并恢复真正推进后的前沿。

这个样本成功后，再扩到 RF、原生 X6、素数融合等路线。这样可以直接验证中控是否让研究向前移动，而非只让状态文件更完整。

---

## 主要源码依据

- [当前控制 authority](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/control_plane/current_control_authority.json)
- [自主执行与断点恢复](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/docs/AUTONOMOUS_RESEARCH_OPERATIONS.zh-CN.md)
- [Driver operating contract](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/docs/RESEARCH_DRIVER_OPERATING_CONTRACT.md)
- [研究方法偏好](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_priorities/research_method.json)
- [心跳世界优先级](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_priorities/heartbeat_world.json)
- [公平预算 JavaScript](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/tools/research_equal_share.js)
- [公平预算 Python](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/tools/research_equal_share.py)
- [公平预算接口](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/docs/EQUAL_SHARE_PLANNER_INTERFACE.md)
- [公平预算回归](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/tests/test_research_equal_share.py)
- [Native dispatch](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/research_control_dispatch.py)
- [Driver queue](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/tools/research_driver_queue.py)
- [当前规则投影](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/control_plane/research_normative_context.py)
- [Startup packet](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/control_plane/researcher_startup_packet.py)
- [Continuation packet](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/control_plane/research_continuation.py)
- [已有 liveness primitive](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/tools/active_turn_liveness.py)
- [路线档案模板](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/templates/RESEARCH_LINE_DOSSIER.md)
- [持续路线组织](https://github.com/awdawmip/enterprise-math/blob/73e1a28bc0a26441d2f864e32a5063103e036a61/docs/CODEX_RESEARCH_ORCHESTRATION.en.md)
- [MCP canonical runner](https://github.com/awdawmip/em-research-mcp/blob/c1880e7d70416ac121f397c3f03ccfcce27e8039/src/canonical_runner.py)
- [MCP worker pull](https://github.com/awdawmip/em-research-mcp/blob/c1880e7d70416ac121f397c3f03ccfcce27e8039/src/research_worker_pull.py)
- [MCP worker transition](https://github.com/awdawmip/em-research-mcp/blob/c1880e7d70416ac121f397c3f03ccfcce27e8039/src/worker_transition.py)

### 本次完成与未完成

已完成：真实入口与代码审查；母题映射与账本核查；实际服务状态、任务库存与 F7 接续抽查；历史引用存在性验证；现有公平预算和 liveness 纯函数检查；具体实施范围及验收设计。

尚未完成、亦未声称完成：生效策略修改、选择器功能实现、服务升级、研究任务正式审阅／关闭、自动化创建或启用，以及无人值守科研的端到端运行。该范围与本轮“研究如何实现”的请求一致。
