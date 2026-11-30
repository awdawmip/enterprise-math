# POWER 研究任务发布：四项正式发布及低余秩接续保留

Date: 2026-11-30 (Asia/Hong_Kong)

Driver-ID: `EM-DVR-F8FA80` / CONTROL_PLANE

User direction: “发布任务直到赚台机。” Interpreted in the active conversation as “发布任务到状态机”, continuing the completed POWER mathematical assessment.

## Publication scope

本事务包含四份正式任务书及四条不可变 V2 发布记录，统一关联开放母目标 `OBJ-POWER-RESEARCH-TRANSFER-20261124` / `OG-F544DAB4BAD84437CB9D`。两项修订已有任务，两项新增；均保持 `P2 / MEDIUM`。它们按同一 Git 树提交到 main 后构成正式发布。本说明不单独产生发布或领取效力。

| 方向 | 任务书 | 代次 | 发布记录 |
|---|---|---:|---|
| 耦合 frustum 总成本与覆盖证书 | [RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129](../../../research_tasks/RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129_R85_AUDIT.md) | 3 | [`TP2-A9A972EA6F62DDA7709E`](../../../research_task_records/RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129/TP2-A9A972EA6F62DDA7709E.json) |
| 跨嵌入完整分支覆盖 | [RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129](../../../research_tasks/RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129_R85_AUDIT.md) | 3 | [`TP2-99D9A6F733BEE27F1484`](../../../research_task_records/RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129/TP2-99D9A6F733BEE27F1484.json) |
| 模 4 接入与模 8 以上提升 | [RS-POWER-FROBENIUS-CONGRUENCE-LIFT-20261130](../../../research_tasks/RS-POWER-FROBENIUS-CONGRUENCE-LIFT-20261130.md) | 1 | [`TP2-4DEAD138F2A79656F5B8`](../../../research_task_records/RS-POWER-FROBENIUS-CONGRUENCE-LIFT-20261130/TP2-4DEAD138F2A79656F5B8.json) |
| 求解器结果及实验归因正确性 | [RS-POWER-SOLVER-EVIDENCE-CORRECTNESS-20261130](../../../research_tasks/RS-POWER-SOLVER-EVIDENCE-CORRECTNESS-20261130.md) | 1 | [`TP2-892901BE4F72BBC335B8`](../../../research_task_records/RS-POWER-SOLVER-EVIDENCE-CORRECTNESS-20261130/TP2-892901BE4F72BBC335B8.json) |

### 保留的低余秩接续

`RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129` 保留第二代 `TP2-8A4C2D65BCCB2973E119`。发布前原生读取为 `HANDOFF_READY / NEEDS_DISPATCH`，无活跃 CLAIM；正式交接保存前任 `EM-DIRECT-FCB02A`、历史 claim `MCP-dd76be37e3296103deb58993` 及 checkpoint `79aae2f81aafc231ec43b366c1cc578e3c34c8ac`。

当前原生归约把执行意向与第二代绑定。改发第三代会拒绝该 CLAIM 并忽略其 HANDOFF，故此次以 [科学补充](low_corank_continuation_addendum.md) 接入最新结果，保留原代次和交接。该补充不是新的任务、领取或状态事件。

## Mathematical frontier

- **低余秩**：复用已保存的完整二次单项式输入余秩 `r <= 3` 分类、有限商证书及直线参数化；后续按实际输入余秩接入 POWER。一般固定 Macaulay 次数未闭合仍需准确表达未决状态。
- **跨嵌入**：复用模 2/模 4 代数过滤与局部反演，推进完整观测域中真分支的保留证明，覆盖大盒、边界、舍入和预算未覆盖区域。
- **Frobenius**：模 4 精确集、最小仿射包络和格基接口已由新作者包给出；本任务消费这些成果，研究同输入受控接入和模 8 以上提升的实际收益。
- **Frustum**：计入全部轮模分支、格约化、搜索与验收成本，区分找到解、完整穷尽和预算未决。结构化输入的结论保留其原输入范围。
- **证据正确性**：修复失败路径与数学反驳的混用、原路径回退和实际方法计数，并核对声明模型、源码与结果归因。

数学输入固定为 POWER R85 `2937bc216e6ade1645d9581d783b8b1e51587604` 的已保存审查、R87 `30e30ac81bad6472d4cbf463bbe8813327845d57` 的源码增量，以及 EM `46d88d7f75e30f60b9dbe99eaff8375f4f6c8135` 下已有 R87 作者包。作者证明与执行结果的证据强度保留；本事务不增加独立审稿或数学接受结论。

## Authorization and verification

实际 Driver 激活请求 `power-pub-driver-activate-20261130-01` 已成功，authority 为 [DA-711C584CD2C192F32CDF](../../../research_driver_authority_records/EM-DVR-F8FA80/DA-711C584CD2C192F32CDF.json)。发布通过已授权 GitHub 连接器传输，采用完整任务代次及有关目录、父目标、全部相关隔离/消解登记的定向验证，并调用未修改的原生 preparation、record creation、audit 和 current-head 选择函数。原生目标范围 audit 无错误；该范围不被表述为全仓 audit。

三项旧任务的原始 gateway 请求均已 `SUCCEEDED`，固定 Source 为 `46d88d7`，事件集合摘要和状态见 [publication_preflight.json](publication_preflight.json)。原生读取证实 cross/frustum 为 `READY / NEEDS_DISPATCH`，低余秩为 `HANDOFF_READY / NEEDS_DISPATCH`。新任务没有旧执行、结果或 owner。后续调度和领取以正式控制面实际回执为准。

目标记录和任务书必须在同一原子提交中落地，并经 main 的非强制期望 SHA 更新发布。该证据文件保存发布前验证；远端提交可达性及逐文件回读在执行本事务的对话回执和账户进展事件中报告。
