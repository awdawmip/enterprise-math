<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129",
  "title": "二维或三维线性核中的非线性一致性恢复",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "已有整消失与一维核恢复工具；在有效消失关系下，二维或三维核与单项式一致性、整数盒及同余的交集何时唯一或形成短完整表仍需指定结构族判据。",
  "next_action": "选择具有实际非线性交互的明确低次数关系族，在有证书的消失矩阵及二维/三维核上研究合法点集合、退化条件和可复用恢复表示。",
  "created_by_role": "RESEARCHER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129",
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
    "https://github.com/awdawmip/power/blob/d34345569a774b8a3662d82b2636e0833bbfb608/docs/157_EXACT_BAREISS_RATIONAL_LLL_GUARDED_1024B_PHI6_FROBENIUS_RSA_VERONESE_AB_AND_ACTIVE_SWEEP_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/d34345569a774b8a3662d82b2636e0833bbfb608/src/power/weapons/exact_rational_lll_guarded_1024_phi36_and_active_sweep.py",
    "https://github.com/awdawmip/enterprise-math/blob/2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148/docs/P023_PARTIAL_OPERATION_QUOTIENT_SUPPLEMENT_08.en.md",
    "https://github.com/awdawmip/chatgpt-global-knowledge/blob/1509dd09816f4041d4af1716846eab9e0c61f4ee/journal/power/2026-11-28/20261128T075036%2B0800-mathematical-intake-round72.md",
    "https://github.com/awdawmip/enterprise-math/blob/2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148/research_tasks/RS-POWER-CERTIFIED-RESIDUAL-LATTICE-20261124.md"
  ],
  "dependencies": [],
  "evidence_status": "INFORMED_SOURCE_REVIEW; OPEN_MATHEMATICAL_QUESTION; NO_NEW_MATHEMATICAL_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 二维或三维线性核中的非线性一致性恢复

## 母问题与输入

令有限单项式表 \(\mathcal M\) 包含常数与待恢复坐标，\(\nu_{\mathcal M}(z)=(z^\alpha)_{\alpha\in\mathcal M}\)。给定整数矩阵A、整数盒、明确的原输入关系和同余条件，研究
\[
\{z\in\mathbb Z^n: |z_j|\le X_j,\quad A\nu_{\mathcal M}(z)=0\},
\qquad \dim_{\mathbb Q}\ker A\in\{2,3\}.
\]
所用行的整消失前提必须有相应依据。目标是判定哪些具体非线性结构族具有唯一合法点、有限短候选表或持续多解分支，并解释其边界。

## 固定起点与可复用工具

POWER Round71 的实例级缩放L1界与模素数秩认证是已有起点。适用整除条件与
\[
\sum_{\alpha\in\mathcal M}|a_\alpha|X^\alpha<p_{\min}^{\mu}
\]
共同保证相应多项式在目标点整点消失；该前提与后续恢复分别处理。一维核恢复作为已有充分条件复用。

在常数归一化后，评价向量还满足
\[
w_{\alpha+\beta}w_0=w_\alpha w_\beta,\quad w_0=1.
\]
对于不完整单项式表，应证明采用的关系足以刻画所声明候选，或明确保守外包与最终验收。两变量二次表 \((1,x,y,x^2,xy,y^2)\) 可作为起步对象，研究者可据证据选择其他有实质信息差的族。

已有效的标准消元、商代数及线性代数工具直接复用。Power同实例比较中线性星形关系适用的低维解法保留原优势；本任务研究具有实际非线性交互的恢复对象。

## 分工与研究价值

RS-POWER-CERTIFIED-RESIDUAL-LATTICE-20261124 研究保根编码和归约认证；本任务从已证整消失矩阵出发，研究线性核与非线性评价像的交集。它可独立交付，不等待旧任务的新成果，也不重列旧任务已完成结论。

若研究删除混合单项式、关系或状态坐标，明确保留的读数及允许的后续乘法/消元范围，复用P023的观察与操作安全语义，证明本具体对象中的充分性。代数变量和评价坐标属于外部辅助表示。

## 目标与验收

成果应给出具体对象族、必要条件、唯一恢复或完整候选恢复判据、退化或多解机制，以及相符的证明/完整有限证据。区分线性核维数、非线性可行点数和重数；结果按原输入关系精确验收。

指定低次数、固定变量数、有限整数盒、特定核形状或局部非退化子域的实质结论可以独立交付。允许完整短候选表交给原问题验收。收益按实际少用的独立关系、表示规模、候选规模或总成本说明；标准工具本身不作为新颖性结论。

若候选唯一性主张被反例否定，保留满足全部前提的见证和仍可处理的范围。全域唯一性或全族低复杂度不作为所有有限/条件成果的前提。

## 来源与交接

科学起点为POWER d34345569a774b8a3662d82b2636e0833bbfb608 的第71轮材料，准确路径见 source_refs。现有材料的作者检查与独立审查状态分别保留。新证据用于比较并更新未完成前沿，避免重复证明已解决的实例或结构族。
