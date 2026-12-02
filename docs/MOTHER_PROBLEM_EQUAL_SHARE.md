# 母问题等额科研份额与定时轮转

状态：ACTIVE / CONTROL-PLANE / NO_NEW_MATHEMATICS。

本规则落实用户对各母问题同等科研投入、永久开放目标也须轮转的指令。它决定现有定时科研工作的预算分配，不建立第二套 Task 注册表，不授予身份、CLAIM、review 或数学接纳权。历史证明与任务的科学输入保留原冻结版本；新的运行读取当前行为规则。

## 每轮实际入口

当前机器规则在根目录 `research_resource_allocation_policy.json`，母问题及工作单元映射在 `research_controls/mother_problem_allocation_map.json`，唯一共享预算账本在 `research_controls/mother_problem_service_ledger.json`，普通对话计划生成器为 `tools/research_equal_share.js`，Python CLI 为辅助入口。通过现有 GitHub 连接读取和 CAS 更新，不等待 native 后端加入新操作，也不新增 scheduler、Actions 或后台 agent。

科研 Researcher、实际做数学审核/推导的 Driver、定向公共数学吸收都使用同一母问题预算。纯任务分流、状态修复、回执协调是公共开销；控制角色不能以此长期执行不计费的数学研究。继续使用每个定时任务的真实角色与原身份，不为分配份额改角色、借 session 或关闭其他 owner。暂停任务保持暂停。

每次实际自动化运行取得一个时隙。`worker_id` 标识真实自动化，`run_id` 标识本次真实平台运行，不能是研究会话 ID、旧运行 ID 或临时编造的时钟字符串。平台上下文未给出时，可读取该自动化的 `automations.peek`，核对 `run_details.last_run.id / scheduled_for / chat_ref / recorded_status` 属于当前轮；无法确认时保存未服务原因，不虚构幂等键。

## 计划、CAS 与幂等

读取完整 map、ledger 及所需可执行 inventory 投影。inventory 保留观测时间和 Source pin，仅用于候选选择；实际执行仍须精确 Task 的当前权限和依赖检查。无需为了开始科学工作重扫整个历史。普通 code-mode 可直接运行无 IO/import/Node 依赖的当前 Source JavaScript：

```js
const core = new Function(script_text + '; return ResearchEqualShare;')();
const plan = core.plan({
  operation, allocation_map, ledger, ledger_raw,
  ledger_blob_sha, inventory, request
});
```

`script_text` 是已完整读取的当前 `tools/research_equal_share.js`；`ledger_raw` 是账本完整原文，`ledger_blob_sha` 来自同次 GitHub 读取的真实 blob SHA。每个新运行的 `selection_seed` 随机产生一次并保留；同 run 的冲突/未知结果重试不能改 seed。worker 不得在缺账本时自行初始化新预算 epoch。具有 Python 的执行环境也可使用同契约 CLI：

```sh
python tools/research_equal_share.py \
  --operation reserve \
  --allocation-map allocation_map.json \
  --ledger service_ledger.json \
  --ledger-blob-sha GITHUB_RETURNED_LEDGER_BLOB_SHA \
  --inventory inventory.json \
  --request reserve_request.json
```

后续 operation 为 `start`、`finish`，失败或中断按脚本合同使用 `cancel`、`interrupt`；`status` 用于检查。请求均使用同一真实 `worker_id / run_id` 和实际 `now`，并按脚本 schema 提供该步所需的真实授权或保存证据。脚本返回 `expected_blob_sha`、`ledger_after_text`、`commit_required`、母问题、reservation 及精确 Task（允许的 portable 模式可为空）。它只生成预算计划，不发布 Task、发 CLAIM 或启动研究 agent。

完整已测试字段见 [计划器接口](EQUAL_SHARE_PLANNER_INTERFACE.md)。reserve 还需真实 `run_identity_ref`、`worker_role`、固定 `selection_seed` 及已核验的 `pending_mutation_resolved` / `prior_execution_safely_released`。所用 Source 角色可单列 `source_role`；它与预算职责不能混称。plan 中 reservation 的稳定键就是 `run_id`，不是新服务签发的 CLAIM 或 session。

当 `commit_required=true`，用现有 `github.update_file` 提交账本单文件，`sha` 必须等于计划的 `expected_blob_sha`，`content` 必须是计划完整 `ledger_after_text`；不得 force 或覆盖他人的并发分配。写入后核对返回 blob 和实际 ledger 中本轮 reservation。竞争失败就重新读取当前完整 ledger，沿同一 run_id 重算；未知写结果先核对原目标与 reservation，再决定是否仍需提交。`commit_required=false` 时核对已存在的同轮记录，不重复计费或新建份额。

每个真实运行仅一个时隙。先按完整共享名单算每个开放、可分配母问题的已服务加在途份额，再选当前有实际可执行单元的最低水位；同档沿同一 seed 随机。优先用较低水位的合法研究、独立复算或审核入口。若较低水位暂无本轮可做入口，计划明确列出 `deferred_lower_service_groups` 并继续分配可执行的最低档，不能退回习惯题或按本角色私有名单另算。暂缓项不会被记为已服务、不会丢份额或从共享分母消失，一能执行就按原低水位优先；母问题未完成或子任务多都不增加份额。

**开放数学问题可以持续独立研究。** 正式 Task 卡在归属、冻结、审核或控制面，只影响那条正式工作流。以已获准的科学材料另做推导、复跑以前的研究步骤或证书、重做对照实验、检查边界条件，都可以作为有实质产出的 PORTABLE 单元；固定输入、记录作者和执行证据，说明是复算还是新发现。保持原成果、归属和独立审核，不借用正式任务权限，不触碰另行保留给原线的任务。冻结专供审核的 publication 不当作普通领取候选；没有禁止正常的、可接续的冻结成果。

只有本轮所有水位都没有合法候选时返回 `NO_SLOT_FOR_ROLE_FIND_AUTHORIZED_FRONTIER`。用必要的精确来源补候选或继续协调，按同一 run/seed 在尚未 reserve 时重算；不能据一个 worker 看不到工作判定数学不能做。共享 map 的 `available_for_budget=false` 仍须有事实依据、`availability_reason`、证据及 `recheck_after`；临时候选缺失本身不改分母。

## 接入现有科学执行

在分配前先处理本 lane 的未知写副作用。真实尚在运行的 own CLAIM/run 保持保护：只完成已开始单元的可保存边界，使用原身份和当前授权保存并依法 release，不能因计时或“没有新请求”抢占。旧 run 的恢复保存如有额外消耗如实记录为该母问题的恢复工作。单纯已有 next_action、保存前沿或父目标 OPEN 不构成在途执行，更不赋予新轮份额。

成功 CAS 的验证使用连接器返回的 commit/content SHA 读取该不可变版本，并与计划字节核对；其他 worker 随后合法追加到最新 main，不会使已成功操作失效。reserve 后若真实 CLAIM 已成功而 start 的账本 CAS 冲突，只重算同 run 的 start 并复用原授权回执，不能重发 CLAIM；最终无法开始时，先依法保全并释放真实 run，再办理预算取消。未知副作用不能仅靠预算状态推断。

获分配后，正式工作沿现有精确 `task / continuation → prepare_exact / continuation_prepare → claim / open` 路径。本 transport 实际宣告 `worker_pull` 时，可先传选中 `task_id` 取得 packet，再按返回 packet 继续；若存在旧 own run，它会先恢复旧 run，不能借指定新 task 绕过保护。`worker_transition.native` 的下一步建议是传输路由，不能取代下一轮的预算选择。新数学选题、共享写入和源隔离仍受其原有真实规则约束。

允许的 portable 科学单元也先取得母问题份额。`start` 记录真实作者、源许可、问题及最高不可变前沿；不把 portable 保存冒称正式 Task/CLAIM/Result。Driver 的真实数学审核沿现有 session/ACTIVE DA、Result 和 review 路线；不存在研究 run 时不得为预算伪造 CLAIM/release。各模式 `finish` 使用各自实际证据：有 live 正式 run 时须已完成合法 release/terminal，portable 须保存科学材料并如实处理原 Activity，数学审核须保存其真实审阅进展。预算状态不改变 Task、Goal、owner、审查结论或已注册贡献。

FREE A 的来源隔离仍有效。不得为分配而让盲态研究者读取科学议程、完整 roster 或成果目录；只有具备实际可用且不泄露受限来源的分配路径时才消费该类时隙。暂停的发现/重访任务不因本规则自动启用；它们恢复时先按真实模式应用这一边界。

## 600 秒预算与安全结束

所有计入科研池的调用使用同一名义 600 秒时隙。`start` 在开始本轮科学输入阅读/推导时落账；约 480 秒进入保存阶段，达到界限后不开始新科学单元。长证明允许留下真实部分结果、失败分支或精确未决点。没有成果时不凑定理；没有必要工作时不空等填时长。

科学材料按原协议保存、读回。正式 run 适合交接时调用 `publish_checkpoint(release=true)`，保留真实 `continuation_state=OPEN` 即可；准备真正 freeze 时按现有 Result 路径处理，不能为轮转伪造 Result。portable 保存无需虚构 native run。finish 结束的是这次预算时隙，不是母问题、Task 或数学审查。平台中断、保存失败和未知副作用保留原请求及证据，按账本合同记录真实中断；不凭 timeout 抹去 in-flight 或宣称安全释放。

本次运行结束后不因“尚有下一动作”继续同母问题新单元。下一次触发重新选择母问题，并在获分配时复用该母问题最高有效前沿，或按本轮目的复算一个已保存步骤；永久 OPEN 不妨碍轮转。科学之外的必要恢复开销与实际超时如实记录，不能用 nominal quota 或 checkpoint 数量冒充精确 CPU/token 计量。模型、推理强度或实际资源未被平台公开时标为未知，不承诺已经做到不可观测的物理算力相等。

## 上线与验收

Source 发布脚本、map、ledger、policy 和这些现行入口的修改后，逐项更新真实已有自动化的 prompt，并读回；保持 title、schedule、相位、enabled、通知与身份。未更新或未执行新版的 worker 不能算已接入。旧后端的默认 weighted dispatch 仍可能返回自己的排序；新 prompt 使用已分配母问题内的精确路线，不能回落到跨母问题旧偏好。

实际验收至少观察同整点两 worker 的并发 CAS、同 run 重试不双计、一个永久 OPEN 母问题完成时隙后下一真实运行重新分配、正式 run release 后能选择另一个母问题、portable 同样落账，以及 Driver 数学审核和公共吸收的归属。对比分配、start、科学证据、finish 和原回执，不能以文档已发布、脚本单测或 prompt 已改代替实际 worker 消费成功。无需 Python 才能分配；若本轮确实没有任何代码执行能力，保全已有材料并记录本轮未消费，让有能力 worker 继续承接，不能永久封锁母问题，也不能手算篡改预算或静默回旧题。
