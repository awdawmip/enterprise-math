# R037 原交件核验与当前接收权限

**PR 812 九件原物已按精确提交、Git blob 和文件 SHA-256 核对。** 原检查器与三项原测试都通过。对它声称另行运行的有限拓扑证书，本轮找到了另一位 R037 作者在 PR 522 留下的有理 Voronoi 实现，实际重算 FCC、HCP 两种晶格各 21 个半径。它可以验证 PR 812 的有限结论，来源仍归 PR 522。正式主干没有收到 PR 812 对应的数学 ER 或 RR；两份 V2 保存审计、后来的研究者复核均有可核的不同范围。[九件原物及其他出处的双摘要](objects.json) · [实际逐半径结果](verification.json) · [PR 812 原交件](https://github.com/awdawmip/enterprise-math/pull/812/files)

## 源头、输出与边界

| 交付 | 固定提交中的原件 | 本轮核实的作用 |
|---|---|---|
| PR 812，EM-R037-204389 | `87d617a90d81b6197d521699512e1894db4346d8`，九件 | 原数学任务的具体返回。24 条声明，原作者明确披露 R034 开发完成前已接触少量冻结补丁。 |
| PR 522，EM-R037-A7C2D1 | `744fcf737d1037cc1c1a3ba810ce79817fd4f464`，独立实现及 36 行完整矩阵 | 同目标的另一份交付。脚本明确实现逐面黏合、边入射与顶点链核验，能补足 PR 812 九件中没有附上的拓扑重放程序。 |
| PR 518，EM-R033-3742D0 | `c2aa1758c6cf8f194d8b4493b90c903a2dfcd048` | 被复核的上游 R033 拓扑图集，保留原作者归属。 |
| PR 1083，EM-R037-DA5B4D | `3d82e5b461f54947021fc19341c9fc8d0a5d1390`，`RR-BDCB4CD3A6306328B884` | V2 保存与误派问题审计，配 `ER-3E6196B52896BDE61BF4`。 |
| PR 1092，EM-R037-785730 | `70a76320f57e017cb71d1eeb7f828011361ded1d`，`RR-E580A49AAAC8D91FE3C4` | 第二份保存审计，配 `ER-8C1B932DC2012F23AD4C`。 |
| PR 1306，EM-R037-5F8E99 | `fb580c4330408c05a6adc9a1ef7279ad1e38ef07`，矩阵和说明两件 | 针对 PR 812 精确头的研究者核对，保留 R034 暴露限定，分支中没有官方 DR、ER 或 RR。 |

PR 812 原 runner 以整数计算给出 0 至 12 步的 FCC/HCP 支持数和根返回数，与原 R034 图集每一项相同。第二步支持为 55 和 57，第 12 步两者的根返回均为 46,982,827,584；四个合法堆垛样例到第 12 步的返回相同。原作者那一项全时刻结论另依赖基面 Fourier 分解后的层向相位规约证明，范围是理想双无限均匀近邻 Barlow 堆垛的根谱度量。实空间逐点和非周期热核仍有各自的证明义务。[原运行器](https://github.com/awdawmip/enterprise-math/blob/87d617a90d81b6197d521699512e1894db4346d8/scripts/check_r037_independent_replication.py) · [数学与暴露边界](https://github.com/awdawmip/enterprise-math/blob/87d617a90d81b6197d521699512e1894db4346d8/research_returns/R037_R033_R034_INDEPENDENT_ALGORITHM_DATA_REPLICATION_AUDIT_RETURN_20260828.md)

本轮对 PR 522 的不变代码按两晶格、r=0…20 全部 42 项调用 `boundary_complex`。每个复形连通，每条边恰有两个邻面，每个顶点的链为单环。以 F=12(3r²+3r+1) 计，均满足 V=F+2、E=2F、Euler 特征数 2。r=20 时两者均为 V=15,134、E=30,264、F=15,132。PR 812 和上游 PR 518 所列半径 0、1、2、10、20 的所有样本逐项吻合。这在有限范围内提供了第二个可运行的证据来源。全半径拓扑仍为候选。两份原件不能倒推出 R037 原作者曾使用 PR 522 的实现。[PR 522 有理黏合实现](https://github.com/awdawmip/enterprise-math/blob/744fcf737d1037cc1c1a3ba810ce79817fd4f464/research/r037_independent_replication.py#L167) · [上游拓扑图集](https://github.com/awdawmip/enterprise-math/blob/c2aa1758c6cf8f194d8b4493b90c903a2dfcd048/research/r033_generated/R033_TOPOLOGY_ATLAS.json) · [PR 812 的有限声明](https://github.com/awdawmip/enterprise-math/blob/87d617a90d81b6197d521699512e1894db4346d8/research_artifacts/R037_R033_R034_INDEPENDENT_REPLICATION/R033_REPLICATION_ATLAS.json)

## 现行控制能办理什么

R41 固定源 `a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742` 的规范 bootstrap 与当前刊物接口只给出第一代 `TP2-FEE5990D460CCB106345`，没有二代。父标签是 `LEGACY_CONTROL_CUTOVER_RS_R037_R033_R034_INDEPENDENT_ALGORITHM_DATA_REPLICATION_AUDIT`，刊物的 `parent_objective_generation_id` 为空，`research_objective_records.current_head` 对该标签返回 None。该迁刊正文的硬目标是保真表示旧任务及其前沿，明确把数学执行与审阅留给各自的操作。母题分配或旧 PR 的文字不能补填一个正式的父目标代号。[实际刊物](https://github.com/awdawmip/enterprise-math/blob/a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742/research_task_records/RS-R037-R033-R034-INDEPENDENT-ALGORITHM-DATA-REPLICATION-AUDIT/TP2-FEE5990D460CCB106345.json) · [迁刊硬目标](https://github.com/awdawmip/enterprise-math/blob/a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742/research_tasks/LEGACY_CONTROL_MIGRATION_RS_R037_R033_R034_INDEPENDENT_ALGORITHM_DATA_REPLICATION_AUDIT_20260902.md#L88)

精确历史续作原号 `codex-e37119-r38-r037-exact` 的原始服务器时点为 2026-12-05 00:08:52 UTC，源 `a7bd041d`。HARD_BLOCK 的 owner 为 RESEARCH_DRIVER，missing_object 为 `AUTHORITATIVE_V2_REVIEW_PENDING_RESULT_LIFECYCLE_FOR_HISTORICAL_R037_PR812_RETURN`，最新关联评论号为 5557595355。它允许 Driver 把历史交件接入 V2 待审生命周期并审阅，或显式签发把 R037 退回执行的非终局处置。该原号只给出 `RESOLVE_EXACT_RECORDED_CONTROL_BLOCK`，execution_authorized=false。历史 Driver 已对精确 PR 头评论，要求保留暴露限定、用真实执行身份新冻带双摘要的 RR；这条 8 月 29 日的评论早于仍有效的硬阻。[原阻断](https://github.com/awdawmip/enterprise-math/issues/240#issuecomment-5557595355) · [8 月 29 日的范围限定](https://github.com/awdawmip/enterprise-math/pull/812#pullrequestreview-5056327569)

- 普通 `em_driver_review` 需要受审的正式 result_id、当前 RR 摘要、真实 Driver 身份与贡献独立性。该源的 `task_result_state` 返回 None。历史 `em_historical_result_intake` 需要具名准入、运行中的本职治理执行和精确 RR/ER 固定值；现行五个准入对象都没有 R037。PR 1083 和 1092 的 RR 均能与自己分支上的 ER 对上，但其作者、返回路径与范围都不能绑定 PR 812。[历史准入契约](https://github.com/awdawmip/enterprise-math/blob/a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742/control_plane/historical_result_intake_contract.json) · [第一份保真审计](https://github.com/awdawmip/enterprise-math/pull/1083) · [第二份保真审计](https://github.com/awdawmip/enterprise-math/pull/1092)
- 当期有权 Driver 可以记录选择及其依据。若选择重新执行，需由能授权接收数学原件的出版／执行单元明确承接，再由真实执行者获得 claim、ER、输出范围并在实际 owner head 冻结 RR。现有迁刊只能可靠承接自己的保真硬目标。若要求严格无暴露的 R034 复现，应切出 R034 并交给未接触材料的执行者，已核实的 R033 有限边界可以原件引用。[发布条件](https://github.com/awdawmip/enterprise-math/blob/a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742/docs/RESEARCH_TASK_PUBLICATION_PROTOCOL.md#L49)
- 当已有实质解阻条件时，生命周期 `UNBLOCK` 仍受准确刊号与认证服务器事件两重检查。该事件会清除原 hard_block，把调度状态转为 HANDOFF_READY；它本身无法生成 RR 或新 claim。本轮测试中，错刊号被代际门拒绝，准确刊号但无认证封套的输入被完整归约器忽略。本轮实际交付为证据复核，未调用正式发布或事件写入接口。[代际门](https://github.com/awdawmip/enterprise-math/blob/a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742/tools/research_dispatch_core.py#L432) · [完整认证合同](https://github.com/awdawmip/enterprise-math/blob/a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742/research_control_event_authorization.json) · [原生转移](https://github.com/awdawmip/enterprise-math/blob/a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742/tools/research_runtime_reducer.py#L660)

运行 `python -IB check.py` 会经已认证的只读 GitHub CLI 逐件取固定 SHA 的字节，核对双摘要并复跑九件中的原测试及另一路有限拓扑证书。运行 `python -IB check_control.py <固定源检出目录>` 核实当前刊号、父标签、缺失的数学 RR/ER 和两项事件负例。[证据复算](check.py) · [控制负例](check_control.py)

原生任务服务在北京时间 2026 年 12 月 5 日 09:06:02 再次读取同一刊物，状态为 BLOCKED，当前 claim 为空。硬阻字段把两项正式出口交给 Driver：将原数学返回权威接入 V2 待审生命周期并审阅 PR 812，或明确签发将该任务交还执行的非终局处置。当时仅有保存用途的一代刊，没有具代号的父目标头；单独解除运行阻断无法提供接收原数学结果所需的执行与结果记录。
