<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-SOLVER-EVIDENCE-CORRECTNESS-20261130",
  "title": "POWER 求解器覆盖调度、成果归因与来源模型对应修复",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "R85 审阅确认裸 N 组合路线耗尽后跳过未执行旧路线、阶段归因和实验分母混用，以及 POWER 的 R892 声明映射与实际验算模型不对应；R87 新增路线仍沿用 cix_monotonic_refuted。截锥完整性和 Macaulay 次数问题由既有科学任务承接。",
  "next_action": "先核当前主干及同项在途修复，复用固定反例，修复预算耗尽与数学排除的调度语义、真实获胜阶段归因和 POWER 来源模型对应，完成必要的定向回归。",
  "created_by_role": "RESEARCH_DRIVER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-POWER-SOLVER-EVIDENCE-CORRECTNESS-20261130",
  "parent_objective_id": "OBJ-POWER-RESEARCH-TRANSFER-20261124",
  "parent_objective_generation_id": "OG-F544DAB4BAD84437CB9D",
  "identity_policy": "AUTO_RESOLVE_OR_ALLOCATE",
  "final_response_identity_policy": "INHERIT_GLOBAL",
  "origin_kind": "DIRECT_USER_DIRECTION",
  "task_lineage": "MAINTENANCE",
  "parent_task_id": null,
  "successor_gate": null,
  "identity_lane": "POWER_TRANSFER",
  "source_refs": [
    "https://github.com/awdawmip/chatgpt-global-knowledge/blob/b916e82a401e019d0c3a8c3d891f07eebf57cc2a/journal/power/2026-11-30/20261130T105147%2B0800-round85-mathematical-assessment-2937bc2.md",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/unified_pipeline_and_state_reuse.py",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/dickson30_golden_torus_hybrid_ntt_bls_and_mobius_frustum.py",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round84_three_point_homotopy_dickson12_steiner_and_genus_span_study.json",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round85_dickson30_golden_torus_hybrid_ntt_bls_and_mobius_frustum_study.json",
    "https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/unified_pipeline_and_state_reuse.py",
    "https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/dickson42_210_ntt_dag_2lp_slab_coset_frustum_and_r904.py",
    "https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py"
  ],
  "dependencies": [],
  "evidence_status": "INFORMED_ROUND85_AUDIT_AND_ROUND87_SOURCE_CHECK; OPEN_TOOL_AND_EVIDENCE_REPAIR; NO_FORMAL_RESULT_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# POWER 求解器覆盖调度、成果归因与来源模型对应修复

## 目标、版本与分工

修复会影响研究结论的求解器调度和证据对应问题，使每一项输出能够回到实际输入、参数、执行阶段、声明模型和证明范围。固定审阅基线为 POWER R85 `2937bc216e6ade1645d9581d783b8b1e51587604`；增量核查至 R87 `30e30ac81bad6472d4cbf463bbe8813327845d57`，中间 R86 为 `23e57d921603b84e8425d1f12ab5f19645d9ba99`。实施前核对现行主干、同项修复及实际 owner，复用已完成内容，保留这些固定证据的原始范围。

本任务负责研究工具及其结果说明的正确性维护。共同尺度可行域的覆盖、唯一性和截锥枚举证书由 [RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129](RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129_R85_AUDIT.md) 承接；Macaulay 截断次数、闭合及低维核恢复由 [RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129](RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129_R85_AUDIT.md) 承接。本任务消费、关联这些任务的真实结果，独立推进其余修复。

## 一、预算耗尽与旧路线调度

R85 pipeline 在 CXVI 耗尽后设置 `cix_monotonic_refuted=True`，从而跳过 CXV、CXIV 等旧路线。原始记录中，`r84-unit-180-0` 在 R84 standard 成功、R85 standard 失败；同名档位的具体资源配置不同，须按实际参数解释回退。在已复算的固定素数窗口，虽然 Dickson 复合恒等式支持相应的 D6 碰撞集合包含于 D30，D12(-1) 仍有 381 个捕获素数未被 D30(-1) 捕获，不能将局部包含关系扩大到整个旧组合。

R87 新增 CXVIII、CXVII 后继续沿用相同跳过语义；180 位仍进入原 CXVI 路径。修复应明确区分：给定预算内未成功、未执行、已证明排除。根据实际预算和有依据的覆盖关系选择接续、保留旧配置或明确记录未执行状态，不要求在原预算外无条件追加计算。仅有预算耗尽不能支持旧路线被数学排除的结论。

## 二、方法归因、样本性质与实际成本

复用固定原始 JSON、脚本和源码，修正以下对应关系，并检查 R86/R87 新路线是否继续使用相同表述：

- `r84-bench-192-0` 在 R84/R85 均由 `K97:BATCH_SW_2ADIC_SPLIT` 成功；R85 的 D30/D12/D10/D6 轨道及 packet 计数全为零。保留真实成功实例，将收益归于实际阶段。
- R85 八个 180–196 位主样本实际为 2/8；黄金环面 3/3 是按新方法成功、旧方法失败选取的 38×58 位机制见证。两类结果各自保留用途和分母。
- 256 位 fast 对照未调用 CXVI，不能作为 CXVI 的 256 位能力测试；后续版本按实际入口条件记录。
- 0.4583 来自 Dickman 数值积分、有效窗口系数及独立性假设，是配置模型估计。声明其假设与计算方式，不写成已证真实成功概率或最优性。
- D30 的复合恒等式、有限窗口捕获增量、曲线表示转换和卷积改善可以复用。D30 阶段二属于已有 ECM 方法；比较公开方法、项目新集成和本次具体增量。乘积多项式次数不变与差分链点加成本增长分别核算。

## 三、POWER 中 R892 声明模型与验算模型对应

固定 R85 的声明是四个 K4 星形报告：`S0=(0,1,2)` 保留标签，`S1=(0,3,4)`、`S2=(1,3,5)`、`S3=(2,4,5)` 分别排序。其 audit 对 d0(1)、d0(3) 使用 C6 加弦模型，对 d0(2) 使用另一四维映射，却将结果合并报告为 `(2,1,0)`。

上述声明的 K4 映射具有直接单射证明：S0 确定 x0、x1、x2；令

\[
a=\sum S1-x_0=x_3+x_4,\quad
b=\sum S2-x_1=x_3+x_5,\quad
c=\sum S3-x_2=x_4+x_5,
\]

则 `x3=(a+b-c)/2`，其余两坐标同理恢复。因此不能用另一个映射的零距离碰撞宣称该声明模型发生碰撞。按固定审阅记录的同一零锚扰动域，M=1、2、3 的有限复算端点数分别为 12、73、304，距离为 `(2,1,1)`；最小复现与输入定义见 source_refs 的固定审阅记录。

修复 POWER 的声明、实现、有限枚举域和引用对应，保持真实的标签/排序信息及扰动规则。若采用其他模型，则给出其独立定义与结果，明确与来源命题的关系。本条仅审查 POWER 的模型映射和证据；原 Enterprise Math R892 命题尚未在此任务中复核，不据此宣称其被反驳。

## 最小交付与验收

交付必要代码及说明修正、一份聚焦上述问题的对照记录和相应定向回归证据。记录准确输入、版本、配置、预算、实际执行/获胜阶段、来源模型及声明范围，复用现有固定样本和有效证明。先验证已知反例与被修改行为；验证扩展由具体剩余风险和声明范围决定。

验收应确认：预算耗尽不再伪装为其他路线的证明性排除；180 位回退样本的实际差异得到解释且修复符合预算政策；192 位实例、机制见证、fast 对照和概率模型各自正确归因；R892 声明的模型与被验证对象完全一致，固定复现得到可解释结论。已有正确成功实例、数学恒等式和性能增量保持其实际成立范围。

R87 已实现 slab/cascade 方法和通用 r 变量、4D/15D wrapper；不重复分派这些功能的实现。其提前返回后将 `certified_polytope_exhausted=True`、固定 Macaulay 次数和闭合语义等问题，分别交上述已有任务处理并关联实际结果。维护修复、外部源审查、数学审核接纳和任务控制状态分别报告。
