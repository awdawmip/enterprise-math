# R43 · Shor 原刊、旧交件与普通出版修复

正式源提交 `e875252b9c8db3f0f831ba8b045f60fba6542fe1` 从唯一父 `e5503870e94c617b14172413cc8314485b982a29` 恢复同任务 G2 `TP2-7F12D7F58A97DB52A876`。实际发布者为 `RESEARCH_DRIVER / EM-DVR-E37119`，该代有效 P2/MEDIUM。原数学交件继续归属一代作者；当前可执行的控制工作是办理兼容接收及审查。直接从 GitHub 的固定提交读取四个事务文件及一代原刊、原书，并用本轮 1,782 项 Issue 240 快照重放当前原生归约。[正式事务](https://github.com/awdawmip/enterprise-math/commit/e875252b9c8db3f0f831ba8b045f60fba6542fe1) · [逐文件与归约回执](postflight.json)

开局 Source `e5503870e94c617b14172413cc8314485b982a29` 的 `RS-SHOR-FAST-ROUGH-INTERVAL-GCD` 仅有一代原刊 `TP2-C193F8CB279ADF29D4ED`。其数学正文与科研分支现存。当前隔离为 `INVALID_CURRENT_TASK_PUBLICATION`、运营刊号为空，唯一记录的原因是旧 YAML 封套。原刊发布者 `EM-SHOR-A952ED`，有效优先级 P2 / MEDIUM；G1 的原始 P1 / HIGH 请求和历史元数据保存在不可变原件。[原刊](https://github.com/awdawmip/enterprise-math/blob/e5503870e94c617b14172413cc8314485b982a29/research_task_records/RS-SHOR-FAST-ROUGH-INTERVAL-GCD/TP2-C193F8CB279ADF29D4ED.json) · [开局隔离](https://github.com/awdawmip/enterprise-math/blob/e5503870e94c617b14172413cc8314485b982a29/research_task_integrity_quarantines.json)

## 已交数学与登记缺项

原研究者 `EM-SHOR-47F805` 的 `RR-9E2E2263B072F6819121` 和 `ER-B55AFFE878F086432061` 绑定一代。PR 795 仍为未合并的 draft；其结果提交 `a9f36797cefd2527eaaf9ce6a481e8ae2f280d02` 的直接父 `edf3b750d7af87be0d8f4459d53972cd80c02317` 已含原 Return 和脚本。两个提交的两份文件逐字相同。原 manifest 绑定 Git blob，两份 SHA-256 本次独立补算于证据报告。原研究者的 claim 5449273923、handoff 5449392528 均可由 GitHub 服务端复取。[冻结分支](https://github.com/awdawmip/enterprise-math/pull/795) · [实际交接](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-5449392528) · [精确摘要与复跑](branch.json)

作者的结果是 `UNRESOLVED_EXACT_FRONTIER`。在合法 $B^2$-rough、$d\le B^6$ 范围内，处理素数与完全平方后余下相异粗半素数；已给出 FAST 与该类分解的指数归约和 $d\le B^5$ 的已有算法覆盖。$B^5<d\le B^6$ 中，作者隔离的充分原语是将最小因子定位到 $B^{2+o(1)}$ 宽度，目标确定性代价 $B^{1+o(1)}$。原检查器本轮在隔离目录通过 21,477 个合法实例及 1,280 个投影检验。旧 RR 使用自己的字段名，八项原生严格审计问题涉及刊号绑定、return 路径、terminal verdict、method harvest、独立性、来源暴露及两项输出摘要。科学字节与原披露留在 G1。新刊用于办理兼容接收；粗定位器作为作者提议的条件后继有待有权审查处置。[原 RR](https://github.com/awdawmip/enterprise-math/blob/a9f36797cefd2527eaaf9ce6a481e8ae2f280d02/research_result_records/RS-SHOR-FAST-ROUGH-INTERVAL-GCD/RR-9E2E2263B072F6819121.json) · [审计与脚本](check_branch.py)

## 普通二代刊事务

主管出版接口为 `tools/research_task_records.py prepare/publish`。原书 blob `9e7e4aaa14f96cfb67f4729c1018e5db122b0f0c`、原刊 blob `c756e8d01156f0c83f19c8360ea5a05e7c713124`、开局运营/历史隔离 blob 分别为 `4d90a31618cff7dce7081ee78e554ed6187d4ac1` 和 `49cde54211c33c616e01e4afb641464b87ce6b02`。正式四文件事务把同一原刊从“当前故障”移至“已被直接继任的历史故障”，增加一份新封套任务书和一个普通不可变 G2 记录。原任务书的完整数学正文、原 source_refs、依赖、母题、身份谱系与有效 P2/MEDIUM 均通过比较。现行刊的首项控制工作为处置上述 G1 遗留结果，二代硬阻断包含缺项、必要性、责任和解除条件。[出版规范](https://github.com/awdawmip/enterprise-math/blob/e5503870e94c617b14172413cc8314485b982a29/docs/RESEARCH_TASK_PUBLICATION_PROTOCOL.md) · [正式二代刊](https://github.com/awdawmip/enterprise-math/blob/e875252b9c8db3f0f831ba8b045f60fba6542fe1/research_task_records/RS-SHOR-FAST-ROUGH-INTERVAL-GCD/TP2-7F12D7F58A97DB52A876.json)

另一路旧修复 PR 782 曾另造 generation=1、`supersedes=null` 的 `TP2-96F0D773A5F18A29CF90`，沿用旧研究 next action。该 PR 关闭且未合并。结案评论 5482075793 指向已合并 PR 1009，由后者保留当前唯一故障旧刊、等待有权普通复刊。现行修复从真实主干一代直接继任；研究 PR 795 仍为原作者的交件来源。[旧修复](https://github.com/awdawmip/enterprise-math/pull/782#issuecomment-5482075793) · [已合并隔离规则](https://github.com/awdawmip/enterprise-math/pull/1009)

私有夹具通过两项 Source 全源审计、目标旧代历史故障验证及原生动态归约。实测 state/dispatch 均为 BLOCKED，赢 claim 为空，路由 `RESOLVE_EXACT_RECORDED_CONTROL_BLOCK`，执行授权 false，G1 UNBLOCK 不能操作 G2。正式 writer 使用原岗位、当前 UTC 与实际父提交。远端运营隔离、历史隔离、G2 刊和 G2 书的 blob 依次为 `92588195134f8213cba95b8ba5159fa274c4d287`、`f0bedc8c9cf92662b6106b7fff2f9f8c12c30984`、`993d387700e0b89e0aac43fa512ddede46a65529`、`09fae158ffb373398c758babaca19ef80416bc5b`。1,782 条完整历史评论中，该任务只有一代的认领与交件；G2 的赢 claim 为空。[只读复验程序](postflight.py) · [回执](postflight.json)

## Simple Loop 的跨代接收

R42 有权发布的 `TP2-3D41F5A7FFA7CA948144` 仍是 Simple Loop 现行代。检查本轮源上的 688 个出版记录，其中标明 GOVERNANCE 的 46 个记录涉及 44 项任务。按原任务、结果、旧刊和术语比对，命中原书、R42 新书及对应两次出版。最接近的 `GV-RESEARCH-SOURCE-INTAKE-AND-DEDUP-20261003` 只授权第三同余、D25 和 BRC 三个来源单元；`RS-GOV-ORPHAN-CONTROL-RECOVERY-20261003` 指定 X6、Q24 和 N-coupled 的四个对象；`RS-GOV-CONTROL-SURFACE` 指向分支退役的第二次独立审查。历史接收合同仍是五个具名目标，普通分支接收仍要求当前代处于 FROZEN_RETURN / AWAITING_REVIEW。现阶段可复验 G1 的源摘要、交件和严格审计，跨代登记仍需治理者正式指定 G1 范围、与现行二代的隔离效果及适格处置者。[三单元任务书](https://github.com/awdawmip/enterprise-math/blob/e5503870e94c617b14172413cc8314485b982a29/research_tasks/GV_RESEARCH_SOURCE_INTAKE_AND_DEDUP_20261003.md) · [四对象任务书](https://github.com/awdawmip/enterprise-math/blob/e5503870e94c617b14172413cc8314485b982a29/research_tasks/GOV_ORPHAN_CONTROL_RECOVERY_20261003.md) · [历史接收入口](https://github.com/awdawmip/enterprise-math/blob/e5503870e94c617b14172413cc8314485b982a29/control_plane/research_historical_result_intake.py#L317-L338)

## 独立复算

在获准访问该私库的环境将 Source 固定检出到上述正式提交。第一条命令从 GitHub 读取原研究分支与 owner head，重跑冻结检查器。第二组命令抓取 Issue 240 的完整原始评论并按固定上界截取，最后核验六个远端文件、主干父关系及动态状态。后续新增评论会改变快照摘要；该快照包含截至评论 7336413263 的 1,782 条完整记录。后续若有历史行被编辑，重取的摘要会反映该差异。

```bash
python -B check_branch.py --source-repo /path/to/source
gh api --paginate --slurp 'repos/awdawmip/enterprise-math/issues/240/comments?per_page=100' | jq 'add | map(select(.id <= 7336413263)) | sort_by(.id)' > /tmp/shor-r43-comment-input.json
python -B postflight.py --source-repo /path/to/source --ledger /tmp/shor-r43-comment-input.json --commit e875252b9c8db3f0f831ba8b045f60fba6542fe1 --expected-parent e5503870e94c617b14172413cc8314485b982a29
```
