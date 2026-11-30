<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129",
  "title": "共同尺度耦合可行域的完整覆盖与整数候选证书",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "R85 的 Möbius 区间收缩与轮模筛选已在实际路径降低候选；R86/R87 又加入 slab、cascade 和 dual-beta。尚缺计入全部剩余分支的总搜索量界，成功早停仍误填穷尽标记，实际带权格行列式的轮模增益归因需校正。",
  "next_action": "从已验证 R85 固定实例和 R87 当前路径出发，建立含轮模分支、格约化、搜索与验收的可检验总成本界；同时使找到解、穷尽无解、预算未决证书与真实覆盖范围一致。",
  "created_by_role": "RESEARCH_DRIVER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129",
  "parent_objective_id": "OBJ-POWER-RESEARCH-TRANSFER-20261124",
  "parent_objective_generation_id": "OG-F544DAB4BAD84437CB9D",
  "identity_policy": "AUTO_RESOLVE_OR_ALLOCATE",
  "final_response_identity_policy": "INHERIT_GLOBAL",
  "origin_kind": "DIRECT_USER_DIRECTION",
  "task_lineage": "NEW_DIRECTION",
  "parent_task_id": null,
  "successor_gate": null,
  "identity_lane": "POWER_TRANSFER",
  "source_refs": [
    "https://github.com/awdawmip/power/blob/d34345569a774b8a3662d82b2636e0833bbfb608/src/power/weapons/universal_zeta8_16sector_and_coupled_frustum_ifp.py",
    "https://github.com/awdawmip/power/blob/d34345569a774b8a3662d82b2636e0833bbfb608/docs/158_UNIVERSAL_16SECTOR_ZETA8_30B_COSET_SWAPPED_124B_XTR_T6_AND_COUPLED_FRUSTUM_IFP_MONOGRAPH.md",
    "https://github.com/awdawmip/chatgpt-global-knowledge/blob/1509dd09816f4041d4af1716846eab9e0c61f4ee/journal/power/2026-11-28/20261128T075036%2B0800-mathematical-intake-round72.md",
    "https://github.com/awdawmip/enterprise-math/blob/2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148/research_tasks/RS-POWER-CERTIFIED-RESIDUAL-LATTICE-20261124.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/159_CERTIFIED_SUPPORT_FRUSTUM_128B_IFP_HIGHER_KERNEL_VERONESE_ERROR_CERTIFIED_ZETA8_BRANCH_AND_PREFIX1145_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/161_BAREISS_FRUSTUM_IFP_10D_VERONESE_KANTOROVICH_ZETA8_GHOST_FIBER_R290_AND_R856_EC49GCG_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/kubert79_weierstrass_2lp_cubic_veronese_and_r873.py",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/dickson30_golden_torus_hybrid_ntt_bls_and_mobius_frustum.py",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round85_dickson30_golden_torus_hybrid_ntt_bls_and_mobius_frustum_study.json",
    "https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/dickson42_210_ntt_dag_2lp_slab_coset_frustum_and_r904.py",
    "https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py",
    "https://github.com/awdawmip/chatgpt-global-knowledge/blob/b916e82a401e019d0c3a8c3d891f07eebf57cc2a/journal/power/2026-11-30/20261130T105147%2B0800-round85-mathematical-assessment-2937bc2.md"
  ],
  "dependencies": [],
  "evidence_status": "INFORMED_ROUND85_AUDIT_WITH_R87_SOURCE_DELTA; AUTHOR_CHECKED_REPRODUCTIONS; OPEN_REMAINING_QUESTION; NO_FORMAL_RESULT_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 共同尺度耦合可行域的完整覆盖与整数候选证书

## 母问题与输入

保留原 Task 的共同尺度整数可行体、同余子集及合法整数坐标变换问题。对 POWER 结构化分解应用，输入包括 N_i=p_i q_i、多模数之间已知且精确的 alpha_j p_(j+1)=beta_j p_1+gamma_j、各因子区间和所用轮模同余；这些提示属于真实输入条件。

Möbius 映射为
\[
\Phi_j(q_1)=\frac{\alpha_jN_{j+1}q_1}{\beta_jN_1+\gamma_jq_1}.
\]
在 alpha_j、beta_j 为正且分母在声明区间为正等条件下，论证单调性、拉回/相交/推送及整数取整的保解性。共同尺度域及其外包关系、c=Ux 的列状态约定、原关系与整除终验继续保留；外部整数几何与原生 X6 类型分别说明。

## 冻结证据与可复用前沿

保留 Round72/79 起点及已有精确支撑区间、符号前缀剪枝和 Bareiss 约化认证。新增审查科学基线为 POWER 2937bc216e6ade1645d9581d783b8b1e51587604。R85 已在实际求解路径应用 Möbius 收缩：

- 固定 k=5、123位因子实例，多面体计数582降为1；
- 固定 k=6、127位实例，13601降为208，主区间收缩约1.89倍；
- r85-frust-k6-128-2 是一个包含六个256位模数、十二个128位因子的固定实例，六组乘积均核验正确。126个残余轮模分支中，执行67次LLL后成功早停，多面体计数69，主区间收缩约1.71倍；
- 两个扰动gamma的实例返回无解并穷尽。

这些已复算正面成果直接复用。2026-11-30 对新主干30e30ac81bad6472d4cbf463bbe8813327845d57的增量源码检查确认 R86/R87 已新增 slab-coset shear、cascade、dual-ramified-beta，作者已有 k=5/128位、k=4/124位实例报告；本任务不重新分派这些功能的首次实现。该增量仅为源码检查，未将新实验表述为本轮复算。

## 明确待修正的科学证书

R85 找到首个有效分解即返回，但 certified_polytope_exhausted=True；R86/R87 新成功路径仍继承该含义错误。成功早停能证明找到有效见证，不能因此证明余下分支穷尽或解唯一。末层区间计数可能在实际访问之前累加，必须区分可行点计数、已访问点和找到的见证。

准确保留现有无解路径的 exhausted_all 与预算状态。输出应表达：找到且验证见证；已完整穷尽声明范围而无解；预算或其他原因导致尚有未覆盖范围。若主张唯一性，需相应完整覆盖或独立证明。

## 总成本与增益归因

目标是对明确实例族或可检验条件得到含全部剩余轮模分支的非平凡结论：
\[
T(W)=C_{\rm branch}(W)+
\sum_{b\in\mathcal B_{\rm admissible}(W)}
(C_{\rm LLL}(b)+C_{\rm search}(b)+C_{\rm verify}(b)).
\]
分别计入残余分支数量、格约化、节点/候选访问、验收及整数位复杂度。需要说明扩大轮模何时降低总量，而不仅报告单分支的候选下降。

R85 实际带权三角格基满足
\[
|\det B|=N_1W_{q_1}^{\,k-1}\prod_j Z_j,\quad
W_{q_1}=W_{\rm ram}W_{\rm un},\quad
Z_j=\max(4,\lfloor(\operatorname{span}_j+1)/(2W_{\rm un})\rfloor+4).
\]
增大 W_un 时，W_q1 与 Z_j 的主尺度相抵，不能直接声称实际整数格行列式缩小13^(k-1)。规范化体积结论如适用，应声明坐标缩放和取整项。分别量化 Möbius 收缩、确定同余、轮模拆分及坐标权重的效果。

## 输出、验收与回退

交付适用条件、证明或完整有限证据、相符的证书与必要实现修正、固定可复算对照。与冻结基线比较使用相同输入及成本口径；保留每个真解的证明须涵盖裁剪、同余与所有被排除分支。

一个可独立验收的成果可以是条件总量上界、明确输入族的搜索保证、轮模收益判据、认证的小宽度族，或对具体候选界的严格反例及剩余适用范围。一般高效分解的全局定理不是这些成果的先决条件。

若某路线只能减少单分支而增加总量、坐标换单位被当作新增信息、剪枝缺少分母/单调性前提、或提前退出被当作穷尽，应修正相应主张并保留确切证据。方法由研究者按实际信息选择，已有正确局部成果继续保留。

## 接续与来源

同一 Task 发布新一代前沿；原始任务、历史出版和作者归属保留。研究者从上述未完成目标接续，不重做已经核验的示例以获得资格。科研证书语义与状态机领取、执行、结果审查分别记录；该出版不关闭父目标。来源与本轮审查见 source_refs。
