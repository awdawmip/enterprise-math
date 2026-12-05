# R42 · Simple Loop 现行出版修复与 G1 接收路由

正式 Source 主干提交 `7a8f6328d42e2a0fca7d5ec5e7846bdc457e6338` 将原来因任务书封套无法解析而没有运营刊号的 Simple Loop 恢复到同一任务的第二代 `TP2-3D41F5A7FFA7CA948144`。现行动作为核验一代已经交出的成果并取得该代获准的接收处置。当前刊 BLOCKED，路由 `RESOLVE_EXACT_RECORDED_CONTROL_BLOCK`，执行授权为 false。第二代沿用有效的 P2 / MEDIUM、原任务 ID、原母题及原数学正文。G1 提交者保有原成果署名。[正式事务](https://github.com/awdawmip/enterprise-math/commit/7a8f6328d42e2a0fca7d5ec5e7846bdc457e6338) · [正式二代刊](https://github.com/awdawmip/enterprise-math/blob/7a8f6328d42e2a0fca7d5ec5e7846bdc457e6338/research_task_records/RS-SIMPLE-LOOP-R4-MACRO-DEPTH-CLASSIFICATION/TP2-3D41F5A7FFA7CA948144.json)

## 一代原件与同方向判定

扫描研究仓库 5,019 个远端 heads 时，标题搜寻之外找到了同一 `RS-SIMPLE-LOOP-R4-MACRO-DEPTH-CLASSIFICATION` 的两条命名分支。旧任务书分支 `94b655850f2097901eef949d98b603b9bbf0e99e` 留存初刊，与 PR 791 相符。成果分支 `65ba37837c4f3e82383a7b85af71e08ac7ea43d8` 含研究者 `EM-SLR4-CCE75F` 的 `RR-43098A66BEAEFCBC0F4B` 和 `ER-910BCC93ABCE0C7A8C9B`，两者都绑定原刊 `TP2-9AB05574C3CA5534CB39` 及原 claim。Return、atlas 与原检查器的 Git blob 和 SHA-256 均逐项匹配清单，在 RR 的 owner head `382532ab311552b4082c99e19399a9c988793ce3` 及成果分支原字节相同。RR 自报 `NONBLIND_DISCLOSED` 和 `SHARED_AMBIENT_CONTEXT_DISCLOSED`。[原成果](https://github.com/awdawmip/enterprise-math/blob/65ba37837c4f3e82383a7b85af71e08ac7ea43d8/research_result_records/RS-SIMPLE-LOOP-R4-MACRO-DEPTH-CLASSIFICATION/RR-43098A66BEAEFCBC0F4B.json) · [初刊 PR](https://github.com/awdawmip/enterprise-math/pull/791) · [复验清单](branch.json)

原检查器复跑通过。冻结返回给出锁定 R=4 时恰有 11 runs 的恒等式；首个 rank-four locus 在 H=8，72 个实例分 3 个对称类。每类的首个严格改进深度均为 5，深度 1 至 4 没有改进，深度 5 均有 274 个改进端点。全称深度九猜想已被作者的有限反例否定。原认领两条服务器记录为 5449258194 与 5449265499，交件记录 5449496603 的服务器时刻为 2026-08-28 07:03:19 UTC，原文要求 Driver 先审该 RR，再判断有无必要另立后继。单独以 H=9、10 或一般深度界提出的新题需另有范围和授权。[原交接](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-5449496603) · [检查器与输出摘要](branch.json)

Shor 候选同样已在 PR 795 留有原成果 `RR-9E2E2263B072F6819121` 与 `ER-B55AFFE878F086432061`。本轮只处理 Simple Loop。R037 仍沿用 R41 原件和既有路由。[Shor 原 PR](https://github.com/awdawmip/enterprise-math/pull/795)

## 身份、写入边界与回读

普通刊的规范入口是 `tools/research_task_records.py prepare/publish`。实际发布者为 `RESEARCH_DRIVER / EM-DVR-E37119`，其原 SID 的本次 Source DA 校验由执行者在开局源上取得。发布者身份和权限、历史科研作者、GitHub 服务器发布主体分别核验。主干中现行历史接收合同仅列五个确切目标，Simple Loop G1 尚无对应条目。该事务解决当前刊格式及路由；原代 RR/ER、作者、镜像出处和接收义务继续由 G1 管理。研究执行、审查、父目标完成和新后继都须取得各自的原生依据。[现行出版规范](https://github.com/awdawmip/enterprise-math/blob/7a8f6328d42e2a0fca7d5ec5e7846bdc457e6338/docs/RESEARCH_TASK_PUBLICATION_PROTOCOL.md) · [当前历史接收合同](https://github.com/awdawmip/enterprise-math/blob/7a8f6328d42e2a0fca7d5ec5e7846bdc457e6338/control_plane/historical_result_intake_contract.json)

事务以唯一父 `ba15dd3e4fddac4b91d603d1bd9c65b5c713bfe2` 为 CAS，修改四个路径。原 G1 记录 blob `4f1d2bc0b64f7bf84e4b0fcd9169182f7573e5eb` 与旧书 blob `9ebad646d0d40543378255db78b53da99f590a1c` 在前后两次提交字节相同。运营隔离登记从 `d85eeabf7ae6cf4d6dcc99a25f92268edd897122` 变为 `4d90a31618cff7dce7081ee78e554ed6187d4ac1`，历史隔离从 `a1fc40213474f53587f6fa93aebe1c1aa7a7376c` 变为 `49cde54211c33c616e01e4afb641464b87ce6b02`。旧代缺封套的确切审计故障被移到 `DIRECTLY_SUPERSEDED_SAME_TASK` 历史行。新增任务书为 `93afd3931aefb642d5eb211d6016f703ff2ba76c`，正式 G2 刊记录为 `d368e7b6ec70c3a4493ae82624a7dc7f8eb51d51`。后台静态声明 `claimable=true` 表示任务类型支持认领；动态归约器检查硬阻断，当前没有可分配执行。[正式事务](https://github.com/awdawmip/enterprise-math/commit/7a8f6328d42e2a0fca7d5ec5e7846bdc457e6338)


## 可重复的只读检查

在控制仓库检出固定提交后运行。第一条重取原件、双摘要并运行原作者检查器。第二组从 GitHub 重新生成携服务器身份的三项原样交接。第三条核正式四文件、旧两文件和冻结账本的原生投影。1782 条账本是已冻结的历史快照；实时非原子诊断的时点和权限以该次独立观测回执为准。

```bash
python -B check_branch.py
for id in 5449258194 5449265499 5449496603; do
  gh api "repos/awdawmip/enterprise-math/issues/comments/$id"
done | jq -s . > /tmp/simple-loop-g1-comments.json
python -B postflight.py --source-repo /path/to/source-at-7a8f6328 --ledger /path/to/issue240-comments.json
```

[正式提交逐个文件与完整账本复验](postflight.json) · [读取程序](postflight.py)
