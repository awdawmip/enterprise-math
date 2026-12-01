# 普通 ChatGPT：通过 GitHub 推进研究

Protocol: `EM_CHAT_CONTROL_V1` · English: [CHATGPT_ORDINARY_CONTROL.en.md](CHATGPT_ORDINARY_CONTROL.en.md)

普通 ChatGPT 使用已有 GitHub 连接提交请求，服务器调用既有 Enterprise Math 原生控制程序，再把回执写回原 Issue。**对话无需 Python、CLI、git clone、完整 checkout 或可见的项目 MCP 工具，也不切换到 Work。** 对话仍负责研究、证据判断和审查意见；控制传输成功不证明数学正确。服务实际开放范围先看 `status` 的 `enabled`。

## 传输适用范围

本文描述 `EM_CHAT_CONTROL_V1` GitHub Issue 桥。本文“无需先登记、无需 session_key”的 `recovery_status` 不适用于 Sites 的 `em_site_control/recovery_status`；Sites 要求自己的服务签发能力。已启用的 owner private custody 使用 `em_private_session_control/status` 找回原 profile，再以 `use` 代理原生调用，密钥留在宿主。使用自己的 lane session 与已有 CLAIM/run，不将公共 owner profile 当作其他研究者身份；不换 subject 或借旧 session 绕过拒绝。具体消费路线见 Sites 中控台的当前 private custody 合同和 profile 发现结果。两种传输按各自既有身份选择，GitHub 桥并非仅为 Sites 不可用时备用。

已有操作用拥有该操作的身份、传输和原请求接续。新的控制操作按本人已有 Sites 能力或本 Issue 桥实际开放的操作执行。[Actions 请求文件桥](CHATGPT_CONTROL_DISPATCH_BRIDGE.md)只返回派发选择和启动包，不签发会话、CLAIM 或 Result。独立科研文件按现有权限走[Source 保存路径](RESEARCH_CONSOLE_FALLBACK.md)。

## 1. 准确入口与请求格式

建立或复用 `awdawmip/chatgpt-global-knowledge` 当前有效的不可变 main 快照，在同一固定 SHA 读取或复用 `00_BOOTSTRAP.md`、`OPERATING_MANUAL.md` 和 `projects/enterprise-math/00_EM_PROJECT_BOOTSTRAP.md`。按项目路由选择实际角色与当前动作。

数学推理或语义维护之前，使用该路由的 P000 加载方式：`projects/enterprise-math/P000_STARTUP.json` 是知识库 `projects/enterprise-math/P000_REALITY_FOUNDATION.json` V4 的已认可读取投影。在每个适用快照内核对一次 `canonical_blob_sha1` 与原文件的 blob 元数据；读取一行的 `fetch_file` 足以完成该元数据核对。复用未变且已经验证的输入。无法核验对应关系、全 schema 消费者或明确请求需要原文，或触发 `expand_from_canonical` 时，读取完整原文。有效投影不因进入本传输入口而要求再次读取完整原文。

Source 指 `awdawmip/enterprise-math`。研究需要其基础时，TASK、Driver、Steward 或已冻结 FREE B 依 `docs/RESEARCHER_STARTUP_CONTEXT_PROTOCOL.md` 读取 `definitions/EM_FOUNDATION_STARTUP.json`；FREE A 读取独立的 `definitions/EM_FREE_A_FOUNDATION_STARTUP.json`。这些生成包保留五份必需 Source 合同及其精确来源 blob；知识库 V4 投影不能替代 Source P000 V5 及其 companion。使用所需科学版本，保留已有任务或候选的冻结版本。当前行为和控制规则单独读取；控制快照刷新或服务请求成功，都不会自动更新冻结科学输入。

已有 GitHub 连接器可以在适用 ref 读取这些精确文件，无需本地 CLI 或研究会话登记。这些属于来源读取，不是新增 `EM_CHAT_CONTROL_V1` 操作，也不能证明已部署服务已经采用读取包。包不可用时，普通角色读取准确的必需来源；FREE A 使用匹配的有效 A 阶段包或获准的精确选段，不回退到未过滤的普通包或混合原文。A 阶段问题已经形成且实际相关时，可以在冻结前读取精确定义或工具资料；全量比较目录与去重仍在 B 阶段。保留真实来源使用和暴露。具体输入缺口影响依赖该输入的工作，其他独立工作继续。

只读取当前动作适用的合同。单纯查询传输状态、查看进展或控制与文档维护，本身不激活研究角色，也不要求数学启动读取；维护涉及受保护语义时，仍读取对应的保护来源。

在私有 `awdawmip/kimi-query-bridge` 一次创建 Issue，带 `em:control` 标签，标题为 `[EM-CONTROL] <request_id>`。**正文必须恰好一个 `json` 代码围栏**，其中一个 JSON 对象；不加说明文字、不用裸 JSON。以下为只读 `status` 示例，使用时替换为本对话稳定标识与新的唯一请求 ID：

```json
{"schema":"EM_CHAT_CONTROL_V1","conversation_id":"chat-example-20260922","request_id":"status-20260922-example-01","operation":"status","payload":{}}
```

| 字段 | 规则 |
|---|---|
| `schema` | 固定 `EM_CHAT_CONTROL_V1` |
| `conversation_id` | 本对话自选稳定逻辑 ID，1–160 字符，字母/数字开头，后可用字母、数字、`: / _ . -`；不是平台认证身份 |
| `request_id` | 一次逻辑操作唯一 ID，1–128 字符，字母/数字开头，后可用字母、数字、`_ . -` |
| `operation` | 下表的实际操作名 |
| `payload` | 只含该操作允许字段；未知字段会拒绝 |
| `sha256` | **可省略，普通对话默认省略**。服务器总是计算并回传；显式提供但错误会拒绝 |

摘要算法是去掉 `sha256` 后，递归排序对象键、紧凑 JSON、非 ASCII 原样 UTF-8、无末尾换行的 SHA-256；客户端不需要计算，更不能猜。重复 JSON 键、NaN/Infinity、凭证字段均拒绝。服务核验私库及受信任 GitHub actor、创建时正文、执行前双读指纹和持久化幂等状态。

创建后不要编辑 Issue 正文、标题或标签，也不要给同一逻辑操作新建重复 Issue。请求首次受理要求创建与更新时间一致且在 24 小时内。多个模型/终端可按需提交请求，不设固定五槽接纳上限；现有单 worker 仍串行执行。普通 payload 最多 16 KiB，规范 envelope 最多 32 KiB；长证据使用分片上传。

接纳请求不等于取得 Task CLAIM 或执行授权。明确的临时只读等待（`WAITING_RESOURCE`）按服务的退避机制沿原 ID 续接。回执指出具体资源依赖时，修复后按指引对原 ID 协调。写入结果未知先对账，取消或拒绝时终止该动作的自动重试；租约届满本身不授予恢复权。

## 2. 回读及只读操作

首次等约 30 秒读取原 Issue，执行中约每 15 秒检查。服务评论含 `EM_CHAT_CONTROL_RECEIPT_V1` 和 `<!-- em-control:... -->` 标记。核对 `issue_number`、`conversation_id`、`request_id`、服务端 `request_sha256`；内层 `bridge_receipt` 含 `operation`、`status`、`receipt`、`error`、`next_actions`。**外层 `adapter_status=COMPLETE` 也可能包装 FAILED/OUTCOME_UNKNOWN，不表示研究成功。** 以匹配内层回执及实际 Source readback 为准。

| operation | payload 必填 | 可选字段与用途 |
|---|---|---|
| `status` | 无，`{}` | 返回操作名、enabled、当前 conversation 服务会话；不授予研究权限 |
| `dispatch` | 无 | `kind`: `RESEARCH`（默认）、`GOVERNANCE`、`ANY`；可选 `priority`: `P0`、`P1`、`P2`、`P3`；省略保留普通路由，显式 null 拒绝；核对原生 `selection_filter` |
| `pre_final` | `{}`；兼容旧字段 | 可选、非阻断的沟通提示；不检查或授予正式任务完成权 |
| `tasks` | 无 | `limit` 默认 20、1–100；`cursor`、`dispatch_state`；分页复用返回 cursor |
| `task` / `continuation` | `task_id` | 精确任务/续接包；有现存会话时服务自动绑定 |
| `artifact` | `packet_request_id`, `path` | `start_char=0`, `char_count=12000`（最多 24000）、`source_commit`、`related_start=0`；依赖成功的 continuation/artifact/publish_checkpoint；0.6.6 还可按 preserve 回执的 `manifest_read` 读取中立清单 |
| `receipt` | `target_request_id` | `start_char=0`, `char_count=12000`（最多 24000）；读取本 conversation 目标回执的完整 JSON 分页 |
| `reconcile` | `target_request_id` | 协调本 conversation 已有请求的未知远端结果，不重复原动作 |

例如接续查询的 payload 为 `{"task_id":"<实际 Task-ID>"}`。长回执有 `receipt_truncated=true` 时，用新的只读 `receipt` 请求分页；按 `next_start_char` 续读，保存 `sha256` 和 `source_status`。分页的文本不是完整结果时不声称已全读。`artifact` 的完整字节哈希核验也不代表对话已经读完所有页。

QUEUED/RUNNING/POSTING/RECONCILE 时继续读原请求；OUTCOME_UNKNOWN 时发 `reconcile`，不换 ID 重做写入。只有实际规范 `NO_DISPATCH` 才支持对应 kind/时刻无派发；没有回执、权限错误、无宿主、活跃 owner 或待审 Result 都不是“无任务”。

## 3. 服务会话与研究员顺序

已有同 conversation 会话先用 `status` 查看并继续，不为每个操作重新创建。确需新执行时，`session_start` 的普通研究员示例为：

```json
{"schema":"EM_CHAT_CONTROL_V1","conversation_id":"chat-example-20260922","request_id":"session-20260922-example-02","operation":"session_start","payload":{"role":"RESEARCHER","research_mode":"TASK_RESEARCH","prior_contribution_ids":[]}}
```

`task_id` 可省略；若有旧贡献身份，必须填入 `prior_contribution_ids`，示例空数组只表示确实没有既往贡献。Driver 用 `role=RESEARCH_DRIVER`、`research_mode=RESEARCH_DRIVER`。角色/模式不允许混搭；一个 conversation 同时只有一个未关闭服务会话。服务生成 session、Researcher/Driver ID、CLAIM、ER、publication/taskbook pin、generation 和授权；**对话只传前一步 request_id，不抄 pin、不手拼身份，不传 session_key。** 私有 session key 保存在服务器，不写 GitHub。

已有本 lane 的合法 session 继续复用。定时科研先按 [母问题等额份额](MOTHER_PROBLEM_EQUAL_SHARE.md) 取得本轮母问题，已保存的未完前沿不自动续占；未知原请求和真实 in-flight 单元先安全保存。所选母问题内的正式 Task 走精确 task/continuation → prepare_exact／typed continuation → claim（成功回执含 run 即已打开；旧回执仍可 open）。每步消费原成功回执。GitHub Chat 可用实际宣告的 worker_pull(task_id=所选任务)，再沿返回 packet 继续；它优先恢复 own run，所以切换前须合法保存/release。Sites 使用现有原生接口，不迁移身份。预算 ticket、注册和 prepare 都不是 CLAIM；无需为此全扫历史。已有 GitHub 成果需要正式 Result 时仍可 freeze_github。

| operation | payload 必填 | 行为/注意 |
|---|---|---|
| `prepare` | `dispatch_request_id` | 指向成功 dispatch；仅按其合法 route 准备。可选 `execution_branch` 只能是 `main`，`allowed_outputs` 只能为空，通常省略 |
| `prepare_exact` | `task_request_id` | 指向成功 task/continuation；适合已明确 Task，仍执行原生可执行性与所有权检查 |
| `claim` | `prepare_request_id` | 指向成功 prepare/prepare_exact/continuation_prepare；核对真实获胜 CLAIM；回执含 run 时本请求 ID 可作 run_request_id |
| `open` | `claim_request_id` | 兼容旧 claim-only 回执；已有 run 不必再调 open。该请求 ID 可用作 run_request_id |
| `resume` | `run_request_id` | 同会话恢复已有 claim/open/resume run；只对仍活跃的规范 owner 续租，成功后使用新 generation |
| `artifact_upload` | `upload_id`, `filename`, `part_index`, `content` | `final=false` 默认；末片必须 true。只暂存文本，不执行上传程序 |
| `publish_checkpoint` | `run_request_id`, `upload_request_ids` | 进度备注和状态可选，见下文。 `release=false` 默认；成功发布后 PROGRESS；`release=true` 则在发布后交 CONTINUATION 并释放。**准备 freeze 时保持 false** |
| `freeze` | `run_request_id`, `publication_request_id`, `return_filename`, `metadata` | publication_request_id 指向本 run 的成功 publish_checkpoint；return_filename 是其中自己的文件名 |
| `session_close` | `reason` | 有待处理请求、活跃 CLAIM 或未解决的暂存上传时拒绝；先持久化/合法交接。已验证的中立保全见 0.6.6 路径 |

上传的 `upload_id` 和 `filename` 为 1–96 字符简单名称（字母/数字开头，后用字母、数字、`_ . -`，无目录斜杠）。每个文件从 `part_index=0` 连续递增，最多索引 128；每片最多 16000 UTF-8 字节且 JSON 转义表示不超过 24000 字节，中文长文宜切小片。单文件最多 1 MiB，一次最多 16 文件、共 4 MiB。每片用新的请求 ID；相同文件各片沿用 upload_id/filename。`upload_request_ids` 填每个文件**最后一片 complete 成功请求**的 ID，不填 upload_id，也不填全部片 ID。

V2 checkpoint 的可选备注包括字符串数组 `completed_units`、`do_not_repeat`，以及可省略或填 null 的 `current_unfinished_unit`、`next_action`。`continuation_state` 可填 `OPEN`、`COMPLETE` 或 `UNKNOWN`。作者按实际单元记录，单元已完成时后继可空；正式 Task 和审查状态仍由相应记录确定。已有完整 V1 备注继续可读，调用时按实际服务支持的合同执行。证据发布后由服务返回完整 immutable blob URL；不采用“branch@commit + path”自定义串。

`freeze.metadata` **恰好七项，均由研究者根据真实证据明确填写**，由原生合同核验类型/取值；不能把测试样例 PASS 作为默认：

| metadata 字段 | 必须表达的实际内容 |
|---|---|
| `terminal_verdict` | 本任务书范围内实际终局判断，不代替父目标完成 |
| `hard_target_disposition` | 硬目标实际满足、未满足或受限的判断 |
| `unresolved_residue` | 尚未证明、验证或完成的残余及范围 |
| `method_harvest` | 实际方法收获/可复用物或其明确缺失 |
| `independence_status` | 真实独立性与贡献重叠情况 |
| `source_exposure_status` | 真实来源暴露/盲性状态，不因新 ID 清零 |
| `next_control_plane_recommendation` | 按当前任务合同所需审查/续接建议 |

服务从已授权当前 run 派生 ER、正确 taskbook pin 和 write_authorization；原生 Result 通过准入、Source 发布及完整 readback 后，才发 frozen HANDOFF。上传成功、草稿 RR、错误 pin 或无授权回执不能提前冻结。成功 freeze 仍是等待独立 Driver review，不是数学接纳。

## 4. 已有前沿的接续

先用 `continuation` 和允许的 `artifact` 核对已完成/未完/损坏/未知单元；不重做有效成果。`continuation_prepare` 当前只支持**已有规范释放、无 live claim、runtime.dispatch_state=NEEDS_DISPATCH** 的前任；不支持通过客户端自报失活抢占。

必填 `packet_request_id`（成功 continuation）、`reason`。如果包已有 `persisted_checkpoint.state=SOURCE_BYTES_AND_RECORDED_CLAIM_VERIFIED`，只传这两项，服务保存原 frontier，不接受覆盖。旧格式前沿还需 `artifact_request_ids`（已实际完整 hash 核验的 artifact 请求 ID 数组）及 `frontier_notes`（按服务支持的进度备注合同填写实际内容）；至少一个证据必须属于包内认证的 last progress，贡献来源由服务继承。准备成功后仍走 claim/open。受限来源、专用 lane 和活跃 owner 仍按实际授权处理；frozen Result 等待审核本身不阻止继续研究。

## 5. Driver 正式审查

使用独立的 Driver conversation/真实服务会话，保留全部贡献身份；新 ID 不证明独立性。顺序为 `session_start(RESEARCH_DRIVER) → driver_activate → continuation → artifact(精确 Result及证据) → artifact_upload(报告和所需 followup spec) → driver_publish → review`。已有已授权会话继续使用，不反复激活。

| operation | payload 必填 | 可选项/校验 |
|---|---|---|
| `driver_activate` | `reason` | `previous_authority` 默认 null；Chat 接口不支持借此替换现存 Driver，非 null 拒绝 |
| `driver_publish` | `upload_request_ids` | 自己会话的报告及 followup spec 最后完整上传请求 ID |
| `review` | `publication_request_id`, `result_request_id`, `review_filename`, `metadata` | `followup_spec_filename` 始终可选；不填表示未物化后续计划，不能伪称已审核或已完成 |

`result_request_id` 必须指向 Driver **本 conversation 成功的 `artifact` 请求**，其路径为实际 `research_result_records/<Task-ID>/<Result-ID>.json` 且完整底层字节 hash 已核验；不是 worker 的 freeze 请求。大 Result 分页读完必要内容后再审查。桥服务从这个实际 artifact 自动派生 `result_id`、`expected_result_sha256`；对话不计算 SHA，也不手抄这两个字段。

`review.metadata` 必填 `disposition`、`destination_class`、`reviewer_contribution_ids`，可选 `destination_ref_or_none`（默认 null）。结论由 Driver 独立证据审查决定，服务不会自动填 ACCEPTED 或选择后继。规范 writer 仍检查真实 ACTIVE DA、session 一致、Result 作者/贡献者隔离、最新 Result 字节及 HEAD 并发绑定。报告发布不是正式 review；正式回读后继续核对实际 review/followup，不能因 PASS 自动创造新任务或宣称父目标完成。

## 6. 常见错误的下一步

| 错误/状态 | 下一动作 |
|---|---|
| `ONE_JSON_BLOCK_REQUIRED` / `EXACT_CHAT_OPERATION_FIELDS_REQUIRED` | 核对单 JSON 围栏/字段表；确认未受理后用新请求 ID 修正，别编辑旧 Issue |
| `ENVELOPE_HASH_MISMATCH` / `CHAT_REQUEST_SHA256_MISMATCH` | 不猜 hash；确认拒绝后按新 ID 省略 sha256 |
| `PREREQUISITE_NOT_SUCCEEDED` | 读原依赖请求到成功或明确失败，再决定后续；不跳步 |
| `CHAT_SESSION_START_REQUIRED` | 先完成本 conversation 的 session_start；不借旧 key |
| `CHAT_ACTIVE_SESSION_EXISTS_USE_EXISTING_OR_CLOSE` | status 查看并继续已有会话；确需结束时先完成交接再 close |
| `CHAT_DEPENDENCY_SESSION_MISMATCH` / `CHAT_RUN_SESSION_MISMATCH` | 核对本会话依赖链，不能复制别人的 request_id 或旧 generation |
| `STALE_EXECUTOR_GENERATION` / `CANONICAL_CLAIM_FENCED` | 先读当前 continuation；只按合法所有权恢复，不重发旧写入 |
| `CHAT_CONTINUATION_REQUIRES_NATIVE_RELEASE_NO_LIVE_TAKEOVER` | 保留当前 owner/frozen 状态，走规范控制恢复；不是无任务 |
| `COMPLETE_OWN_UPLOAD_REQUIRED` | 检查末片 final=true/complete 和正确的最后片 request_id |
| `EXACT_NATIVE_FREEZE_FIELDS_REQUIRED` | 补齐恰好七项真实 metadata，不能伪造 PASS |
| `VERIFIED_RESULT_ARTIFACT_REQUIRED` | 从本 Driver continuation 实际读取合法 Result artifact，别直接提交猜测 hash |
| `*_DISABLED` / 权限或原生准入错误 | 记录具体能力/权限和 Task/未完单元；不伪造授权、不改称 NO_DISPATCH |
| `OUTCOME_UNKNOWN` / `SUBMIT_UNKNOWN` | 保存原请求及成果；读原 Issue并 reconcile，不以新 ID重复写入 |
| `receipt_truncated=true` | 先检查完整动作摘要标志；证据或不完整动作再按需分页，见 0.6.4 规则 |

状态/错误修复不许可修改历史事件或手造 DA/ER/RR/DR。P000、FREE 防火墙、任务范围、Working Truth/Foundation、作者与验证者区分全部保留。

## 7. 验收边界

只读 canary 使用 status、精确 continuation/artifact，并省略 sha256；不要为了展示链路新建假任务、领取活跃任务或激活假 Driver。正式闭环仅在原任务当前合法 dispatch/owner 与用户授权下进行，独立区分“请求受理”“研究正式冻结”“Driver正式审查”和“数学/实验验证”。

服务器控制接口不提供任意 shell，也不运行上传的数学代码；pinned spectralDNS/shenfun/MPI/FFTW、Lean 等真正实验仍需实际宿主和任务指定证据。环境缺失时保存前沿与最小未完单元，不重复数学来凑次数。不得仅凭服务测试/提示发布宣称原普通 ChatGPT 已验收成功。

## 8. 沟通与正式完成权分开

依据 [PORTABLE_RESEARCH_PROTOCOL.md](PORTABLE_RESEARCH_PROTOCOL.md)，普通成果、欠项和下一动作汇报不需要先提交 `pre_final`。桥的 `pre_final {}` 是可选、非阻断提示，返回 `authorized=false`、`formal_task_completion_checked=false`；旧 liveness／receipt 字段只作兼容，不是回复许可。登记、freeze、review、close 或结束一条回复均不自动赋予正式任务／父目标完成权，也不自动释放 CLAIM。

需要正式完成权时，使用 Source 实际支持的正式检查（原生 CLI 的 `--formal-task-completion`）及其当前任务、父目标和证据约束；不要把本桥可选提示当成该检查。保留真实身份和 EM-Source-Status 角标，按实际持久化回读报告成功或欠项，不为角标制造研究写入。

普通汇报不能删去既有研究绑定，也不重标或转移已有会话、Task、CLAIM 与执行绑定。正式共享写入继续核验真实身份、publication、owner/lease、CAS、幂等和科学依赖；状态、角标或一条回复结束都不构成数学接纳。实际调用正式操作时仍按其当前合同核验。

## Portable research delivery (2026-09-23)

定时研究与任务编写遵循 [PORTABLE_RESEARCH_PROTOCOL.md](PORTABLE_RESEARCH_PROTOCOL.md)。缺少执行环境不妨碍数学推理，也不会自动停用定时任务。保留实际尚未完成的原生检查，并发布范围明确、可便携接续的下一问题。

## 2026-09-23 续接修复补充

新回执以 `delivery_requirements` 公开交付要求，不暴露任何私有 capability。若 `continuation_seed.state=CURRENT_TASK_INPUTS_WITH_NO_RECORDED_OWNER_PROGRESS`，表示当前可信 Source 中的任务初始输入仍未被可验证的 owner 进展替代。读取其 `input_artifacts`，将成功的本会话 `artifact` 请求传给 `continuation_prepare.artifact_request_ids`，并提供真实 `frontier_notes`；此路径的 `completed_units` 必须为空，不能把初始输入当作前任完成成果。仍需匹配 Task/publication/前任 CLAIM/comment 并取得新 CLAIM/open；有活跃 owner 或来源隔离时不得绕过原路线。

已关闭或从未 CLAIM/open 的 Researcher 同样按实际成果和剩余工作汇报；无需为了回复重复登记或请求 `pre_final`。旧版本有关强制 pre_final／liveness 的描述由上节当前沟通合同取代；正式研究状态仍沿真实原生工具推进。


## 0.6.4：审阅综合、后继任务和完整动作摘要

`review_flow_state`、`review_reference`、`review_synthesize`、`followup_materialize` 通过原私有 GitHub 控制入口调用既有原生程序。四项均使用本 Driver 会话成功读取 Result 的 `result_request_id`；新 Driver 使用自己的真实 session/ACTIVE DA，保留旧审阅者与综合作者，作为当前发布者单独留痕。已有多份 DR 时，保留精确审阅集合，按需要做任意轮数及顺序的 crosscheck；需要单一操作判断时显式 synthesis，后续计划可选，不为补流程制造新 DR 或 Task。完整字段和状态见 [Driver 操作表](DRIVER_FLOW_OPERATIONS.md)。服务不自动选择数学判断、空任务集或父目标关闭。

调度或 receipt 回执同时给出 `action_summary_complete=true`、`paging_required_for_selected_action=false` 时，可以依据其中完整保留的 Task/publication、owner/claim/前任、筛选、guard 和所需来源执行下一动作，无需分页读完无关活动历史。此规则优先于旧的通用 receipt_truncated 分页表述。未知动作或过大摘要仍明确标为不完整；实际 Task、Result、review、artifact 证据仍按需要读取完整相关页。

若所选任务已有前任 CLAIM 且规范释放，先读 exact continuation，再走其 `continuation_prepare` 路径；真正 fresh 任务才走普通 `prepare`。队列中其它任务或审阅仍未完成，不是当前有效单元停止的理由。


## 0.6.5：上下文丢失后的只读恢复

定时对话按 [自主研究执行协议](AUTONOMOUS_RESEARCH_OPERATIONS.zh-CN.md) 和 [母问题等额份额](MOTHER_PROBLEM_EQUAL_SHARE.md) 执行：未知副作用优先核对，正在执行单元安全保存；每个新科研时隙重新分配母问题，不能因尚有自己的前沿无限续占。同一真实逻辑对话在压缩后保持 conversation_id；新对话使用自己的身份及 Source continuation，不借旧身份。

`recovery_status` 的 payload 为 `{}`，无需先注册 session。它只查询本 subject 的已有请求、领取后未 open 的指针、run/generation、已完成但未发布的上传末片，并返回具体 `next_action`。它不提交 native 请求、不刷新 claim、不推断对话失活，也不授予当前 Source 权限。`status` 的 `recovery_hint` 可发现此入口。

未知写入先对原 request_id `reconcile`；`ADMITTED_NOT_SUBMITTED` 用原目标的 `receipt` 恢复既有 admission，不新发同一写操作。已有 claim/run 按恢复指针读 exact continuation 并复核当前权限；关闭、fenced 或已 freeze/release 的 run 不提供旧写路径。上传指针只是 staging，不能声称 Source 已持久化。

每类最多20项；`has_more`/`truncated` 表示不能推断其余工作不存在。大回执保留 `recovery_summary.next_action`、`state_sha256`、上限和截断信息；用原 receipt 分页读取所需其余指针，处理后发新的只读快照。全量 Driver 操作合同在 `status.operation_contracts` 或回执顶层同名字段公开，即使原 receipt 被压缩也保留。`review_reference.independence_status` 使用合同明确枚举，真实上下文说明写入 `finding`；不得把任意说明文字放入枚举字段。

## 0.6.6：保全旧会话暂存，再取得继任身份

以下是能力发现后的操作协议，**不是版本已部署或原任务已恢复的证明**。先以实际 `status` 确认 `session_preserve_staging` 已开放，并读取返回的 `operation_contracts`；没有该能力时不猜参数、不删除或重绑旧上传。

当 Source 要求新的继任 Researcher，而本逻辑 conversation 的旧服务 session 因未解决暂存无法关闭时：

1. 先 `recovery_status`，对未落定操作使用原 request_id 的 `receipt/reconcile`。有自己的活跃 CLAIM/执行权时应走正常 checkpoint/HANDOFF，不以中立保全绕过所有权。
2. 由**仍绑定该旧服务 session 的实际逻辑 conversation**提交 `session_preserve_staging`，payload 仅含真实 `reason`；subject/session/身份由服务器绑定，不传旧 session_id 或继任身份。它无损保存未解决的完整及未完整上传、原分片/请求来源和摘要，生成中立、不可变 Source archive 与独立 disposition 审计。原暂存行保持不可变；这不是 TASK_CHECKPOINT、Result、review、当前任务输入或数学进展，不授予执行权。
3. 读取该原请求的成功内层回执，核对 `source_commit`、`manifest_path`、`manifest_sha256` 和 `source_readback_verified`。按返回的 `manifest_read` 指针通过 `artifact` 分页回读清单，保留原贡献者；无待保全上传时按回执处理，不虚构清单。OUTCOME_UNKNOWN 只协调原 preserve 请求，不换 ID 重发。
4. 保全完成后仍须独立通过本 session 的 `session_close` 门禁并确认撤销；保全本身不关闭会话、不撤销 Driver DA。随后在**同一个实际逻辑 conversation**正常 `session_start` 取得新的服务 session/Researcher 身份，继承服务已知及真实声明的 prior contributions。新身份不产生审查独立性，也不重绑旧 artifact_upload 请求。真正新对话必须用自己的 conversation_id；不得复制前一对话 ID 来调用其旧能力。
5. 新 session 读取当前 exact continuation。若已有 `SOURCE_BYTES_AND_RECORDED_CLAIM_VERIFIED` checkpoint（如 D24），`continuation_prepare` 只传该成功包的 `packet_request_id` 与真实 `reason`，不加 `artifact_request_ids/frontier_notes` 覆盖前沿。准备成功才依本 lane 的规范 CLAIM/open 继续，已完成单元直接消费。

P11 的裸 publication 初始标记属于另一种情况：只有 Source 返回 `CURRENT_TASK_INPUTS_WITH_NO_RECORDED_OWNER_PROGRESS` seed 后，读取其精确 `input_artifacts` 并提交对应本会话 artifact 请求；`frontier_notes.completed_units=[]`。已接受父成果写入来源/`do_not_repeat`，不能把任务 publication 或未发布草稿填作前任完成研究。缺 seed 时重复读取父 Result 不会修复该控制缺口。


已有实际研究成果时，及时保存 Source 并更新自己的既有 activity checkpoint；参照已读 activity 规则和 `tools/research_activity.py` 的 checkpoint／connector JSON CAS 合同记录真实来源。activity 记账、共享任务 CLAIM、Source semantic checkpoint 和 Result 分别回读，不能用作者分支保存代替其它实际未做的状态变更。

保存、研究接续和后续方向不强制六项 gate；遗漏项如实标为 NOT_REVIEWED。形式化证明暂缓，Lean 不是普通推进或验收的默认要求；验证采用命题所需的可复查人工证明或复算。明确的只读资源等待在同一请求下以 5–300 秒退避自动续接，取消及拒绝不重放，未知写入先按原 ID 对账。
