# 定时研究：自主执行与断点恢复

[English](AUTONOMOUS_RESEARCH_OPERATIONS.en.md)

状态：ACTIVE。用途是执行编排，不新增任务准入、数学结论或角色权限。研究证据是主要交付；状态说明、支持请求和轮询本身不是研究进展。

## 每轮的轻量消费路径

[当前路线执行入口](RESEARCH_ROUTE_WORKER.md) 将真正调用模型的执行器接到 `research_priorities/current_strategy.json`、所选母题的最新作者前沿与母题内精确工作建议。实际消费路线正文，并列保留原 Task 义务与已接纳证据；不能把定位符当作已经读过的指导。原生后台保留较旧已审代码版本时，worker 可以直接读取当前 Source 入口。既有输入限制与 FREE Phase A 隔离继续适用。

沿已读的 GK 项目入口进入当前规则。定时科研按 [母问题等额份额](MOTHER_PROBLEM_EQUAL_SHARE.md) 读取当前小型 policy、allocation map 与共享 service ledger；每个真实运行先取得母问题时隙，再在该母问题内选择科学单元。先核对本 lane 未落定原请求，保全真正已开始的单元并合法交接；已保存前沿和永久 OPEN 目标不能自动续占。复用身份与验证过的科学输入。正式 Task 读取精确任务，经自身 prepare／有前任的 typed continuation → 真实获胜 CLAIM → open；选择和登记不等于领取。Sites 沿现有原生工具和实际宣告的 worker_transition.native；GitHub Chat 可用实际宣告的 worker_pull，但恢复建议不越过新轮份额。没有新工具时沿已有精确任务路线；不换 subject、借身份、全扫历史或虚构授权。

已有成果先保存 GitHub，并由原作者按既有 activity 规则更新原 Activity：`tools/research_activity.py checkpoint` 或同 schema 的 connector JSON／非强制 CAS 均可。此 Source 记账使用已有 GitHub 写权限，不要求 MCP session key；当前无 `activity_checkpoint` 服务操作，缺它或缺旧 session key 不阻止这条 Source 路径。保留原 RA／SID／Researcher-ID，引用已有科研文件的 commit、path、SHA256 和真实完整读回，不重复上传科研正文。它是活动记账，不是 CLAIM、执行授权或正式 semantic checkpoint；不能把仅有作者分支保存称为 activity 已回写。没有匹配当前研究的已发布 Task 时，明确报告缺的绑定，保留原研究，不把另一方向的推荐冒称已领取。以上按真实工作边界执行；定时科研只增加当前公平预算的小型读取，不要求每轮完整状态扫描。

## 职责

保持现有每项定时任务的真实频率、相位、启用状态和通知设置；不依旧文档中的角色数量推断实际任务池。科研预算覆盖 Researcher、实际数学审核/推导和定向公共数学吸收；纯协调与控制维护是公共开销。

| 责任 | 每轮必须完成的动作 |
| --- | --- |
| Researcher | 先核对未知副作用并保全正在执行的单元；每个真实定时运行取得母问题时隙，在预算内推进科学工作，保存可核验证据和未完前沿，合法释放后结束本轮。旧前沿不免除下一轮重新分配。 |
| Driver | 使用真实 Driver 权限消费 Result 和精确审阅集。实际数学审核、推导与文献判断先取得相应母问题时隙；纯发布、回执协调与分流记公共开销。保存真实审阅进展，不以角色差异取得额外科研份额。 |
| 控制维护 | 负责恢复编排、接口缺陷和任务运行状态。将阻断归到一个实际负责路径，修复或送达可执行接续包，并验证受影响路径到达下一真实状态。 |

两类 reference pass 不等于必须再找两位审阅者。已有足够的规范审阅时，不为修传输而追加第三份审阅。作者/贡献者不得借新身份独立审自己的结果；共享上下文必须如实披露。

## 先区分传输合同

本文件的 `conversation_id` 与无密钥 `recovery_status` 指 `EM_CHAT_CONTROL_V1` GitHub Issue 桥。直接连接 Sites MCP 的对话属于另一个 subject，不能把本节参数直接传给 `em_site_control`，也不能借桥中的旧身份恢复 Sites session。

Sites 用户先读 `em_sites_connection_status` 和 `em_status`。若当前 owner 已批准并启用了 private custody，可从 `private_session_profiles` 取得该 owner 的原登记 request ID，用 `em_private_session_control(operation=status, request_id=原start_request_id)` 恢复公开 ref；已有 ref 时直接传 `custody_ref`。新造的 status 请求名在未传 ref 时不能选中旧 profile。调用原生会话操作时使用 `operation=use`、`payload={tool, arguments}`，由宿主注入该 profile 的私密能力；不在 arguments 填 session_id、session_key 或内层 request_id。Sites 的 own recovery 对应 tool=`em_site_control`、arguments=`{operation: recovery_status, payload: {}}`。

这两个 owner profile 不能机械分配给研究 1–6 或其他并行 lane。已有合法 lane session、CLAIM/run、贡献历史和原始 request journal 保持不变；owner 托管身份没有该 lane 的身份连续性时，不接管其 run，不重签或借用能力。正式 checkpoint/Result 仍需当前 CLAIM/open；GitHub 成果和 client checkpoint 可先保全，但不冒称已完成 Native semantic checkpoint 或 Result。部署/身份状态中的 `research_authority_granted=false`、`execution_authorized=false` 本身不代表故障。

## 每轮入口

1. 复用仍有效的账户知识库读租约和未变文件，按当前控制 authority、P000 及实际角色读取必要入口。只展开下一动作所需材料。
2. 保持本逻辑 conversation 的稳定 ID；同一对话的上下文压缩不要求新建身份。先查服务 `status` 和公开操作合同；有 `recovery_status` 时先读取它。该入口仅列本 subject 的本地请求/会话指针，不证明当前 Source 所有权或对话存活，也不会自行提交请求。
3. 先核对未知副作用和未完事务；真实 own run 只收束已开始单元，保存并合法 release 后再分配。随后按共享账本取得本轮母问题，在其范围内消费精确 Task 或获准 portable 单元。上下文丢失不能凭记忆新发 CLAIM、重复发布或重新注册；已有保存前沿不能跳过分配。
4. 新对话使用自己的真实执行身份，通过当前 Task 的 Source continuation packet 接续。原逻辑 conversation 能恢复自己的服务 session，不代表任意新对话可以借用他人的私有能力。

## 真实对话与逻辑身份

一个稳定 `conversation_id` 只对应一个真实执行对话。同一对话的上下文压缩沿用原 ID；新建、复制、fork 或另一个定时任务产生的真实对话不能从历史正文继承其身份。能取得平台 thread/chat ID 时，可用该真实 ID 构成稳定逻辑标识；不能取得时，本对话生成并保全自己的唯一标识，不照抄模板里的示例或其他对话标识。定时提示词不得给多个真实对话预置同一个 execution conversation ID。

发现两个真实对话已经声称同一逻辑 ID 时，将旧 ID/session/request 仅作为有待核验的历史来源，不凭创建先后、任务标题或谁最后回复裁定归属；双方先停止依赖该共享标识的 role-bound 写入。各自保全真实平台 ID、已有贡献和未写成果，并依身份协议解析或分配属于本真实对话的独立逻辑标识和本地角色 ID；这一步不以先取得 CLAIM、旧 session 归属或 Source 接管批准为前提。正式接续执行仍须通过当前 Source 续接合同核验，不改绑、关闭、撤销或冒用归属未明的旧 session。身份纠偏不清除已有平台拒绝，也不是换 ID 重试被拒动作的依据；新标识本身不授予 CLAIM、接管权或独立审阅资格。

注册顺序是先 `RESOLVE_OR_ALLOCATE_ROLE_IDENTITY`，再在实际可用且允许的写路径登记自己的身份与研究活动。写路径不可用时，明确保全自己的本地角色 ID、真实对话来源、全部既往贡献和 `REGISTER_PENDING` / `SYNC_DEBT`；该本地 ID 不是服务签发的 researcher/session ID，不借用归属未明的旧 E267A2，也不臆造服务 ID、session key 或登记成功回执。未落定原请求仍先按原 request_id 协调；明确拒绝仍按其具体动作边界处理，语义检查点不是绕过拒绝的重试许可。

原生控制路径实际可用且该调用获准时，使用自己的 conversation_id 按公开合同请求 `session_start`，如实携带贡献历史，由服务签发真实身份；`task_id` 可选，身份登记不要求先有 CLAIM。正式接续依次取得当前有效的 `continuation_prepare`、新 CLAIM 和 open；每步均服从当前 Source、所有权和冻结边界。登记或 prepare 成功不等于执行授权。缺少原生写权限时，可继续的可移植研究范围见下节，不把待登记误写成已注册的 Research-Activity 或正式任务执行。

## 恢复决策

| 已核验状态 | 下一动作 |
| --- | --- |
| QUEUED/RUNNING/POSTING | 回读原请求，不重复提交。 |
| OUTCOME_UNKNOWN/RECONCILE | 对原 request_id 协调并核对实际 Source 效果；不换 ID 重发原写操作。 |
| ADMITTED_NOT_SUBMITTED | 使用原请求的 receipt 恢复既有 admission；不新建同一逻辑操作。 |
| 自己 CLAIM 成功、尚未 open | 用原 claim_request_id 请求 open；先核当前原生授权。 |
| 自己已有 open/resume | 沿原请求核验当前授权，必要时 resume 以完成已开始单元的保存和交接；不重复领取，也不以活跃 run 无限扩展科学工作。安全结束后新轮仍重新分配。 |
| 文件已上传、未发布 | 使用已完成末片的 request_id；核对文件与目标，再发布已有证据。 |
| 已发布 checkpoint | 消费确切 Source 字节、已完成/不重做单元和下一动作；未知回执先 reconcile。 |
| 已合法释放或租约过期 | 新授权 session 从规范 continuation 准备并赢得新 CLAIM，再 open；保留原任务和最高有效前沿。 |
| FROZEN/待审阅 | 复用已有结果，按数学需要审阅或接续真实未完前沿；不重复已完成单元，也不以待审为继续研究的门槛。 |
| 已关闭或被 fence | 本地旧回执不是写权限；按当前 canonical continuation 处理原 run。被 fence 本身不要求新身份；复用仍有效的本人 session，只有会话确已关闭才走已有新登记路径。 |
| 校验在 admission 前明确拒绝、未产生 native effect | 读取返回的 operation_contract，修正字段后一次新请求；保留原失败记录。 |

普通 Chat 与标准 MCP 的开放能力以当前 `status` 为准。普通接口未提供某项能力时，不编造参数。已规范释放/租约过期的 RESUME 是无需联系旧研究员的自动接续路径。提前接管 live claim 仍需 Source 接受的真实失活证据与 predecessor CAS；仅凭 600 秒没有服务请求或 UI spinner 不能证明旧对话停止。

当前 owner 在本轮公平预算界限、平台截止或真实交接前先持久化成果和恢复包；适合交接时使用规范 publish_checkpoint(release=true)，真实未完前沿可保持 OPEN。准备真正 freeze 时按 Result 路径完成；不能为结束时隙伪造 Result。正常执行不为轮询而续租；未持久化内容一律标为 UNKNOWN。

## 工具失败时的读写分离

先判断需要的是读取现状、保存证据还是取得/使用执行权限，不把“某个工具不可见”写成永久任务限制。实际提供原生 `em_status` 时，直接使用这个只读入口；没有该工具时，先通过已有 GitHub 连接读取当前 Source、已存在的原请求和回执。读取这些现存材料不需要先创建新的 Issue，也不产生当前 session/claim 授权。普通 `status/recovery_status` 若走 Issue 请求，传输仍包含创建 Issue 的写动作；仅在当前允许该传输且没有相关明确拒绝时使用。

| 实际失败边界 | 可继续的动作 |
| --- | --- |
| 工具未提供、工具名/参数不支持 | 按当前公开合同选择实际可用且已授权的入口；只读诊断可直接读 Source/原回执，不编造工具、参数或凭证。 |
| 服务在 admission 前返回明确 schema/字段拒绝，确认没有副作用 | 修正返回合同指出的字段，再提交一次；不把 schema 校验拒绝解释成平台安全拒绝。 |
| 超时、断连或返回不完整，是否已经写入不明 | 保留原 request_id，先读原回执与实际 Source；有原生未落定请求时才 reconcile，不换 ID 重发同一逻辑写入。 |
| 平台/宿主明确拒绝动作或要求尚未取得的批准 | 保存拒绝的动作、理由及来源；不换工具、通道、身份或措辞重放被拒动作。没有直接错误输出时，只记“原对话报告拒绝”，不宣称已独立核实。 |
| 已验证需要某项计算/验证能力，而当前未提供 | 冻结输入、可移植代码/证据和预期检查，记录尚未执行的检查；按现有授权继续其他不依赖该能力的研究单元，不把未运行检查写成 PASS。 |

明确拒绝只阻止其覆盖的动作，不自动证明全部研究或全部持久化都不可用。用户已明确授权的同一科研问题内，使用本对话自己的本地角色身份继续可移植证明、文献核验、反例或证书构造，不以先取得原生 session/CLAIM/run 为推理前提；写路径不可用时如实保留 `REGISTER_PENDING` / `SYNC_DEBT`，不得宣称研究活动已登记。这些新增原文是 `UNREVIEWED / NOT_ADMITTED` 的待登记科研材料，不等于 role-bound 正式任务执行、canonical checkpoint、Result、审阅通过或已进入正式前沿。正式写入、接续和准入仍须各自当前有效权限及真实回执；不能假造 CLAIM、恢复已失效授权或代替独立审阅。若明确拒绝覆盖研究动作本身，则遵守该具体边界；仅缺少工具、旧身份归属未明或一次特定写入被拒，不能扩大成停止全部数学。

在已有授权的 Source/知识库/文件产物中保全材料时，标明作者与贡献来源、不可变前沿、未落定请求、未执行检查和 `UNREVIEWED / NOT_ADMITTED` 等真实状态。中立成果保全不授 session、claim、Research-Activity、review 或数学准入，也不代做另一个对话被拒的登记。远端写入同样不允许时，交付可复用完整产物与明确待写位置，不能把准备好的正文报成已写回。

同一拒绝签名没有状态变化时，不逐轮重放等价写入或发送相同阻塞通知。新的用户授权、平台批准/可用性变化或实质不同且更安全的允许动作出现后，再核对适用边界；新授权仍不覆盖平台禁止。保留原定时任务与最小恢复包，由下一轮从最高已核验前沿接续，不要求用户补发“继续”，不另建重复 scheduler。

## 可发现的接续包

在现有授权 Source checkpoint、Result/review 或控制维护 handoff 中记录：母目标、Task/publication、输入/权威 pin、最高不可变前沿、已完成和不重做项、实际存在的未完项和已知下一动作、逻辑 conversation_id、真实 session/claim/run、未落定 request_id 及原回执 Issue、支持问题及负责路径。不保存私有 key，也不建立第二套任务注册表。

新轮次先核对未落定原请求和安全保存所需记录，再取得本轮母问题份额；获分配时复用该母问题最高有效前沿。每轮一个名义 600 秒科研时隙，约 480 秒进入保存；达到界限后不新开科学单元，合法交接并完成预算记账。父目标永久 OPEN、尚有下一动作或本人熟悉该题都不能免除下一轮轮转。不要求用户再发“继续”，不自行暂停定时任务；平台强制结束保留原请求并由后轮恢复，不承诺永久存活的模型进程。

## 控制维护的验收

每个故障签名只建一条可追踪处置，记录实际失败边界、原请求、负责路径、具体下一动作和验证条件。已修复接口必须验证受影响业务到达下一真实状态；修改提示词或关闭支持 issue 不等于完成恢复。若一个任务暂不可执行，按当前授权继续其他可执行研究，并保留该任务前沿和恢复条件。环境欠项不能改写成数学结论或永久的任务准入门禁。

一般状态未变化时不重复通知；有研究成果、实质修复、失败或确需用户动作时再报告。保留原有定时频率和用户通知设定。

相关入口：[普通 Chat 控制](CHATGPT_ORDINARY_CONTROL.zh-CN.md)、[Driver 操作合同](DRIVER_FLOW_OPERATIONS.md)、[跨对话续接](CONTINUE_RESEARCH.zh-CN.md)、[可移植研究交付](PORTABLE_RESEARCH_PROTOCOL.md)。

## 旧暂存阻挡继任身份时（0.6.6 能力发现后）

以实际 `status` 和 `operation_contracts` 为准；此节不证明服务已部署。不要循环“新身份被拒 → close 被未发布上传拒绝”，也不要改绑/删除旧证据。仍绑定旧服务 session 的同一实际逻辑 conversation，先协调原未落定请求；没有当前活跃 CLAIM/run 等阻挡时，按公开合同请求 `session_preserve_staging`。控制维护只编排此恢复，不借旧 conversation_id/能力操作研究身份。

中立 archive 无损保全完整/未完整暂存及原请求来源，不是任务 checkpoint、Result、review、当前任务输入或数学进展；原暂存行不改绑。回读原请求成功回执与 `manifest_read` 指向的不可变清单后，独立通过自己的 `session_close`，再在同一实际逻辑 conversation `session_start` 新服务身份并保留贡献历史。保全不自动关闭/撤销权限；UNKNOWN 只 reconcile 原请求。真正新对话使用自己的 conversation_id，不复制旧标识。

恢复后优先消费 Source 的已验证 checkpoint。D24 这类 native frontier 的 `continuation_prepare` 仅用新成功 packet 的 `packet_request_id` 和 `reason`，不重写 frontier。P11 这类初始 publication 输入 seed 则读取精确 seed pin、保留 `completed_units=[]`，既有父成果放来源/不重做项；没有 seed 不用重复父 Result 阅读替代修复。两路均不提前 CLAIM/open、不重算已完成研究。

验收必须分别记录：中立保全完成、own close/新身份与贡献继承、真实任务 continuation_prepare 成功、后续合法执行恢复。单凭 archive、文档发布或支持单关闭，不得宣称科研恢复或成果验收。


