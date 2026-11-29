# 研究流程减负：实现与线上效果

更新至：2026-11-29（香港时间）。角色：`CONTROL_PLANE_MAINTENANCE`。

## 2026-11-29 11:06 HKT 状态复核：补丁已部署；常规 CI 已减负；完整读取仍有排队

本轮为控制维护现状复核。GitHub 当前核查 Source 为 `4b9af0333188c7793ecad07d35003a15bfdbd755`，MCP main 为 `b5bd80b76460362187d599461089c388c6dcd981`；11:01 HKT 轻量线上状态可达，runtime 为 `b4e888db316cf3605d07e2499e696f2ee25c549cb41b63de127405efe0f787dd`。

### 已关闭的旧待办

11 月 24 日记录中的本批待部署项已经完成。11 月 25 日 11:38 HKT 实际部署 app `dca87f2240b7085740c917725b9c38eda3d1f059`，reviewed EM code 切换为 `377d036316e10ade56d6c555358cd394e73a6e90`，164 个代码 blob 仅 follow-up 一项变化。同次验证 2→1 已由完整 checkout 和实际主机上的 22 项原生检查验证。生产回执已确认 `root_recursive_truncated=true`，旧的“生产是否进入截断回退”未知也已关闭。

11 月 27 日又实际安装了锁忙原 ID 重试（`df3547f20c85ed93298b3673e07d95389e77dc40`）、固定树 HTTP 连接复用（`44bac1ac8c68fdffa7fa6b2dfad591b1d0634163`）和数据树块跨重启缓存（`9661c0d522d35c7f4aa8c49ea0bba78b8994e344`）。runtime 字段来自继承安装清单的 archive hash，不能用 b4e888 字段未变推断这些增量未安装。最新已记录的 transport blob 为 `ebc06736a2586475dc2507a5da937ad8b9be5609`，与当前 MCP main 一致。

依据：[11/25 部署](https://github.com/awdawmip/em-research-mcp/blob/b5bd80b76460362187d599461089c388c6dcd981/docs/evidence/research-flow-optimization-20261124/READ_PATH_DEPLOYMENT_20261125.md)；[锁等待续行](https://github.com/awdawmip/em-research-mcp/blob/b5bd80b76460362187d599461089c388c6dcd981/docs/evidence/research-flow-optimization-20261124/FOLLOWED_READ_LOCK_RETRY_DEPLOYMENT_20261127.md)；[连接复用](https://github.com/awdawmip/em-research-mcp/blob/b5bd80b76460362187d599461089c388c6dcd981/docs/evidence/research-flow-optimization-20261124/SOURCE_TREE_CONNECTION_REUSE_DEPLOYMENT_20261127.md)；[跨重启缓存](https://github.com/awdawmip/em-research-mcp/blob/b5bd80b76460362187d599461089c388c6dcd981/docs/evidence/research-flow-optimization-20261124/DURABLE_DATA_TREE_CHUNKS_DEPLOYMENT_20261127.md)。

### GitHub 流程负担

固定 EM main 中 quality、reference-integrity、bilingual-sync、lean、control-plane-surface、researcher-startup-context-validation、control-plane-pr-focused-validation 及 supervisor 部署均只声明 workflow_dispatch。上述主要检查不由普通研究 notes/docs push 或 PR 自动触发。dispatch bridge 只盯精确的调度请求文件；canary push 只盯自身 YAML。

11 月 29 日 11:02—11:04 HKT 读取：两仓库按 `created>=2026-11-23T00:00:00Z` 过滤均无新增 Actions；EM 最新 20 条实际运行都在 11 月 22 日，11 success、9 cancelled，最新 [44975464654](https://github.com/awdawmip/enterprise-math/actions/runs/44975464654) 于 02:18:50 UTC 成功结束。MCP 当前 main 无 workflows 目录，Actions 历史 total_count=0。这里确认的是主要源码触发和观察窗口，不把手动触发写成平台 disabled。状态过滤 API 的 queued/in_progress 总数与空明细不一致，未据此宣布所有历史队列已清空。

配置依据：[quality](https://github.com/awdawmip/enterprise-math/blob/4b9af0333188c7793ecad07d35003a15bfdbd755/.github/workflows/quality.yml)、[reference-integrity](https://github.com/awdawmip/enterprise-math/blob/4b9af0333188c7793ecad07d35003a15bfdbd755/.github/workflows/reference-integrity.yml)、[bilingual-sync](https://github.com/awdawmip/enterprise-math/blob/4b9af0333188c7793ecad07d35003a15bfdbd755/.github/workflows/bilingual-sync.yml)、[Lean](https://github.com/awdawmip/enterprise-math/blob/4b9af0333188c7793ecad07d35003a15bfdbd755/.github/workflows/lean.yml)。

### 速记本轻读取现场抽查

同一旧入口 `X6.R90.near-directions.sharp-port.20261123.routing.v1` 返回 native_revision_slot / unique，当前候选已前进到 `X6.R90.near-directions.sharp-port.20261127.routing.v28`，current=true、revises=v27。旧入口和当前条目的工具往返分别为 1.025、1.028 秒。当前条目有 37 条固定来源。

沿当前来源 #1 读取 `40334090ce5d25e6d7d44aed05e57ce22357f6bd:research_notes/portable_direct/2026-11-27_x6_negative_x_adjacent_swap/README.md#L1-L39`，去除网关行号后与同 commit 的 GitHub 39 行原文完全一致；文件 blob `9b9bb813f81bfde4a4f8095550d1650ed874a301`。这是该入口更新和来源接续的当前抽查。其他命题的覆盖与数学等价仍按各自原文判断。

### 当前完整任务查询的实际卡点

本轮只发起一个 C78 只读请求：`state-20261129-0303-f52de59801bc-c78-v1`。它于 11:02:35 HKT 创建；截至 **11:06:44 HKT**，已过 **249 秒**，仍为 **QUEUED**。最新一次实际尝试记录 `EVENT_READ_CONTROL_BUSY / SOURCE_LOCK_BUSY`，automatic_resume=true，retry_attempt=23，retry_after_seconds=1；没有进入材料准备和 native 阶段，也没有终态 Source/code 回执。

最后进度是 11:03:06.727 HKT，计时 28.687912 秒，其中 NON_RUNNING_WAIT 为 24.876410 秒；这个数字是上次进度快照，不是当前总等待。调度源码的“一秒”是 next_due 入队资格；到期 Future 仍排在单线程 native executor 后面。排队不更新 read_progress，普通 result 也只返回持久快照。当前具体占锁者、队列前项及调度线程现场健康未知，因此不把快照静止认定为重试失效或正常推进。

依据：[当前执行器](https://github.com/awdawmip/em-research-mcp/blob/b5bd80b76460362187d599461089c388c6dcd981/src/control_jobs.py#L59-L70)、[入队和资源重试](https://github.com/awdawmip/em-research-mcp/blob/b5bd80b76460362187d599461089c388c6dcd981/src/control_jobs.py#L386-L478)。后续直接消费这个原 request ID；不要因等待另发同项查询或重放未知写入。

### 最近已完成的整段耗时

本轮还重新消费了原回执 `em-control-9661c0d5-postdeploy-c78-read1`：11 月 27 日 17:19:55 HKT 已 SUCCEEDED / COMPLETE，总 observer 417.222785 秒。其中 GitHub 主限流相关非运行等待 323.700640 秒，树元数据 42.413806 秒，native 30.782248 秒，事件页复核 11.437091 秒；data tree GET=71、chunk reuse=0。Source `1b6e6da3876d9cb56890c84f78d28fbd3dcd781e`，code `377d036316e10ade56d6c555358cd394e73a6e90`，事件 1776 条、hash `6ada23d68be393fd1081bf691be36863861f4e7975248a10025cc94307fe764a`。这是当时冷读及限流条件，不是当前平均延迟。

目前判断：常规托管 CI 已明显减负，速记本轻读取可用；完整任务状态读取仍受共享锁/串行队列、冷树请求和 native 初始化成本影响。下一项有意义的维护是核明等待中的队列前项与锁生命周期，评估减少完整只读查询对共享执行通道的占用，再依实际热缓存回执核量收益。此次仅核查、保存状态，没有改运行代码、CI 设置、调度、身份或 CLAIM。

---
## 2026-11-24 21:48 追查记录（历史；部署状态以上方更新为准）

本轮独立 C78 只读请求 `trace-flow-20261124-1329-f52de59801bc-c78-v1` 成功，总 observer 时间 **86.381814 秒**：材料准备 **44.023203 秒**、旧 `NATIVE_RUNNER` 复合阶段 **40.511458 秒**、其他 **1.847154 秒**，没有 `REVALIDATING`。Source 为 `7abe4ae0b36be17894c8bb74f7d0710ec5c8c50b`，执行代码仍为 `b9520e62e47016fc45e702b1cbfa17af8a38774f`；1,776 条事件 hash 为 `6ada23d68be393fd1081bf691be36863861f4e7975248a10025cc94307fe764a`。这与前次 113.94 秒的输入不同，不构成严格同输入提速对照。

**计时纠正：此前把约 39 秒描述为“原生状态计算”不准确。** 实际旧 `NATIVE_RUNNER` 一直到最终 COMPLETE 才离开，包含子进程后验证、临时树清理、末尾 GitHub head/Issue 请求和入库。普通轮询也不会推进最后一次进度快照；保留的旧 restart_reason 不表示本轮重新执行事件页复核。

已完成三项窄改：

- **未变子树复用。** 如果递归根被截断，保留最近一次成功遍历中已验证的不可变 subtree chunks；每次仍获取当前固定根并完整展开、执行原预算。真实根比较中，前后两段分别有 65/69 和 57/69 子目录未变。按真实变化模式做的合成 fallback 回放，GET 为冷读 72→72、4 子树变化 72→7、12 子树变化 72→15、同树再读 72→2，完整 index 一致。生产 truncated 标志尚未观测到，不能把这些次数换算成实际秒数。
- **同次安装的验证复用。** follow-up install 第二行直接使用第一行已经验证的 rows，完整验证次数 2→1；公开读取入口仍各自验证。主干只改一行，保留主干此前移除缓存包装的变化。
- **纠正阶段边界。** 沿现有进度回执拆开树元数据、缓存验证、文件创建、调用准备、子进程、后校验、清理和末尾网络。当前数据树的 truncated/GET/reuse 摘要随原回执保留。没有新监控服务、schema 或每文件进度；单轮增加 14 次既有阶段写入，本地单样本合计约 6.43 ms，不作为生产承诺。

### 已发布与验证

- MCP main：[`a8c76c5f6f90f0c42189afc83f81833f344b91f6`](https://github.com/awdawmip/em-research-mcp/commit/a8c76c5f6f90f0c42189afc83f81833f344b91f6)，两个实现文件、两个测试、报告、限定验证数据和 b952 窄补丁共七个文件，逐文件完整远端读回一致。
- EM main 的一行变更：[`29ea031683df1bfae2fbe9824625370444238698`](https://github.com/awdawmip/enterprise-math/commit/29ea031683df1bfae2fbe9824625370444238698)，新 blob `1c11b06909614bb92ce1577a140460011af59ac7` 已完整读回一致。
- MCP 合并验证 **32 项标准库 unittest 通过**，含本批 16 项以及此前材料预算、guard、Activity 依赖的 16 项。EM b952 与当前 main subject 各做基线/候选限定差分，每个变体 11 项通过，输出及漂移异常一致。EM fixture 使用真实 validators，但 dispatcher/packet facade 是替身；当前-main 变体支持依赖仍来自 b952。这些结果不是完整 bootstrap、真实 C78 native 回放、完整 pytest 或数学证明。

### 当前未完项与直接续接

本会话没有后端主机执行入口，**本批未执行主机部署，线上节省秒数未验收**。最近实际 status 为 app `8e61d334f02fe2d0b38d8aeb02fe362b44ead472`、runtime `89a8b5b81124723e449342788ac938f7e6700840b1fa76801a23992f9059dcd3`。EM main 更新不会自动更换实际 b952 reviewed package；部署应在真实谱系上应用窄改并发布相应新 pin。不能整份覆盖主干。

**单一续接入口：[本批调查、实现与 Codex 部署说明](https://github.com/awdawmip/em-research-mcp/blob/a8c76c5f6f90f0c42189afc83f81833f344b91f6/docs/evidence/research-flow-optimization-20261124/READ_PATH_FOLLOWUP.md)。** 部署后沿原 C78 读取流程观察拆开的阶段与树摘要，再决定下一项有实际收益的优化。此前速记本接续验收保持完成，不重开。更宽的 adapter 重复验证和 HTTP 连接复用暂有线索，未证明可安全合并或是主要耗时，不扩大本批。

本轮没有新 CI、周期任务、生产笔记、身份、CLAIM 或数学准入要求。此记录保存控制维护进展，不作研究身份或科学结果接纳。

---
## 19:17 独立复核（历史记录；后续进展见上）

本轮实际读取新 runtime、消费原部署验收回执，并通过当前 gateway 走通旧笔记、当前候选、固定来源。没有重新提交长任务查询、生产笔记、身份或 CLAIM。

- 线上 app 已于 **17:23:55 HKT** 切换为 `8e61d334f02fe2d0b38d8aeb02fe362b44ead472`，本轮轻量 status 读到 runtime `89a8b5b81124723e449342788ac938f7e6700840b1fa76801a23992f9059dcd3`，与部署记录一致。
- Nollm 已将窄补丁回移到 `945ec6f83f1983a08cc56c8232ad317079176ada`；EM reviewed code 仍是 `b9520e62e47016fc45e702b1cbfa17af8a38774f`。
- 旧 X6 `routing.v1` 经 gateway 返回 `native_revision_slot / unique`，实际候选为 `routing.v9`、坐标 `[0,2,-1]`；候选 `current=true`。旧 v1 的全部原有字段、1,345 字符正文与四条来源和之前快照一致。当前 v9 的 4,823 字符正文与四条来源也保持一致。
- 顺着候选的来源 #3，回读 `59e7d1e4...:research_notes/portable_direct/2026-11-23_r2_x6_r130_class_iv_port10_D_ray.md#L1-L20`，与 GitHub 固定提交逐行一致。三次工具往返为 1.002、1.164、1.432 秒；这是单次现场观察，不作严格速度归因。

**先前“尚未部署”与“gateway 新字段待验证”两项已关闭。** 作用范围仍是原生修订位置；没有据此宣布全局语义定理去重或改变证明接纳状态。

### 最近一次完整任务验收的真实耗时

原请求 `flow-optimization-postdeploy-20261124-c78-task-v1` 为 `SUCCEEDED`、error=null。本轮只消费这个原回执。它于 17:24–17:26 HKT 执行，Source 为 `f3e2a822d4578da4430b7928ff250cf7f78217eb`。

| Observer 墙钟阶段 | 先前验收 | 新部署验收 |
|---|---:|---:|
| 材料准备 | 41.4189 秒 | 50.0043 秒 |
| 原生 runner | 38.6776 秒 | 38.6749 秒 |
| 事件页复核 | 未出现 | 22.7609 秒 |
| 其余阶段合计 | 1.6832 秒 | 2.5016 秒 |
| 总计 | 81.7797 秒 | 113.9417 秒 |

本次增加 32.1620 秒，约 39.3%；新增复核占差额约 70.8%，材料准备增加约 8.5854 秒，native 基本未变。即便仅作算术扣除复核阶段，余下仍为 91.1808 秒，不能据此声称整体已经加速。

两次任务书 blob、reviewed code、1,774 条事件及事件 hash 相同；Source 前进 50 个提交，190 个路径变化。因此这不是严格同输入 A/B，不能把材料准备增时因果归给本批改动，也不能把离线样例降幅当作线上收益。

### 事件复核的触发边界

实际部署源码 `EventCollection._ensure_issue` 比较旧 spool 的 `id/comments/updated_at`；本次旧缓存 1,773 条与当前 1,774 条不同，触发新 generation。following 读取复用 `current_read_collector`，同一缓存世代在 guard 未变化时不应为同一差异反复重建。进程重启、collector 重建、Issue 再变化或特定 freshness 错误会重新触发检查。`restart_reason` 会留在 admission 中，后续回执仍显示旧理由不等于重新支付该阶段耗时。本轮没有另起长查询证明后续缓存命中耗时。

下一步应定位仍占约 50 秒的材料准备和约 39 秒的原生状态计算内部成本；事件复核按实际复用行为观察，不直接删除一致性检查。速记本接续已产生可用收益；正式任务读取的主要等待仍需优化。没有新增 CI、周期巡检、登记入口或科学准入步骤。

依据：[部署完成记录](https://github.com/awdawmip/em-research-mcp/blob/46ecd63f0aefb1e893458d6d2d57980e9784865c/docs/evidence/research-flow-optimization-20261124/DEPLOYMENT_COMPLETION.md)；[实际 EventCollection](https://github.com/awdawmip/em-research-mcp/blob/8e61d334f02fe2d0b38d8aeb02fe362b44ead472/src/control_event_collection.py)；[实际共享 collector 调用](https://github.com/awdawmip/em-research-mcp/blob/8e61d334f02fe2d0b38d8aeb02fe362b44ead472/src/control_jobs.py)。

---

## 16:50 交付时记录（历史保留，以以上更新为当前状态）

日期：2026-11-24（香港时间）。角色：`CONTROL_PLANE_MAINTENANCE`。本记录保存工程进展，不是数学结果、研究任务发布或执行授权。

用户要求继续规划和优化，重点保持数学研究推进、自由记录、准确引用和低负担接续。本次从上轮线上实测的 Source materialization 与 native runner 重复工作入手，并补齐旧速记本的原生修订定位。

## 已完成

MCP 已发布至 main：[3571a2d7d65aa1c78134ce43bc5d56f41e126d86](https://github.com/awdawmip/em-research-mcp/commit/3571a2d7d65aa1c78134ce43bc5d56f41e126d86)。两个实现文件、两个针对性测试及五份交付文件均逐文件远端读回，正文与 Git blob 一致。

- 保留现有验证器已经返回的执行代码子树，避免后续请求重复校验历史非代码资料；当前 data tree、代码 pin 与 policy 校验保留。
- 材料缓存大小在本次调用内按替换差值更新，避免每个文件重复求整份容量总和；原淘汰和边界行为保留。
- native guard 在本次 scope 内按目录前缀检查缺失输入，省去每个目录遍历整树；按需补入、字节校验和真实枚举保留。

Nollm 已发布至 main：[ac587624411fe9c1270317cc89f816efd1ccb535](https://github.com/awdawmip/Nollm/commit/ac587624411fe9c1270317cc89f816efd1ccb535)。两源文件和一个测试逐文件远端读回一致。历史笔记可以返回 `continuation`，作用范围限定为已有 `native_revision_slot`：利用现有物理 binding 与明确的 `revises` 证据给出当前候选，保留原 ID、正文、来源和 current 状态。缺证优先标为 incomplete；独立谱系、reuse/support 与语义定理去重不在本字段范围。

## 实际验证及限制

合并后的 MCP 16 个标准 unittest 通过，其中既有 Activity 集成测试含四个依赖场景。guard 原版/候选的 29,348 组预检及 560 组真实 glob/rglob 对比无差异，完整 2,451 条规模化缺失请求一致。组合部署补丁通过 git apply 检查及四个应用后文件的完整字节比较。

Nollm 部署版本与当前主干各通过七项真实临时 field 流程，当前主干另外两项既有安装流程通过；已核验实际 6e1b 后端 show 与工具注册的开放字典透传，SDK fixture 保留 continuation。Gateway 新字段的实际线上读回留待部署后确认。

合成 20,000 条目、5,600 文件的真实 materializer 本地交替测试，冷装载中位数 2.851→2.295 秒，暖缓存且 Source 前进 1.436→1.044 秒；输出字节、文件集与请求数量一致。164 次目录预检中位数 0.21587→0.00349 秒，scope 建立 0.19756→0.20075 秒。这些是局部离线结果，不能换算成线上延迟。

完整 pytest 未运行：环境缺少 pytest，没有安装依赖或伪造替身。没有新增 CI 工作流、周期任务、研究登记要求、生产笔记、身份或 CLAIM。

## 实际部署基线与下一步

上轮部署已验收，记录仍有效：[POST_DEPLOY_CHECK](https://github.com/awdawmip/enterprise-math/blob/f4f69a9488cdf6d649f2a862548720653e1b6e6b/research_notes/portable_direct/20261124_research_flow_burden_reduction/POST_DEPLOY_CHECK.md)。最近核实的后端 app 为 6e1b2fd7...，runtime 为 e294ccd...，Nollm pin 为 ddf7dc00...。C78 只读任务查询成功，observer 共 81.7797 秒，其中装载 41.4189 秒、native 38.6776 秒。该回执没有提供初始路径数；不能套用另一任务的 5,600 条观测。

本批新代码已经发布，**尚未部署到后端主机**。当前会话没有该主机部署工具。已将所有实现、窄补丁、源版本和受影响流程验收集中在一个持久入口：

[Codex 部署提示词](https://github.com/awdawmip/em-research-mcp/blob/3571a2d7d65aa1c78134ce43bc5d56f41e126d86/docs/evidence/research-flow-optimization-20261124/CODEX_UPDATE_PROMPT.md)

优先把小改应用到实际后端和当前 Nollm 安装，不将整个新主干覆盖到不同的部署谱系。部署后沿旧 X6 v1 读取实际后续候选并回读来源；对原 C78 任务进行只读查询，比较实际阶段与输入差异。若仍慢，根据实际成本选择下一处优化，不新增预计算、索引、周期审查或研究准入流程。

对于不同角度的证明，现有修订定位能减少误读旧版本，但不能自动判断数学等价。后续研究应在实际命题与固定原文上区分同条件重做、条件推广、反例、替代证明和独立复核；不以另建登记表代替这种判断。

完整依据：[实现与验证报告](https://github.com/awdawmip/em-research-mcp/blob/3571a2d7d65aa1c78134ce43bc5d56f41e126d86/docs/evidence/research-flow-optimization-20261124/REPORT.md)；[原始验证数据](https://github.com/awdawmip/em-research-mcp/blob/3571a2d7d65aa1c78134ce43bc5d56f41e126d86/docs/evidence/research-flow-optimization-20261124/validation.json)。
