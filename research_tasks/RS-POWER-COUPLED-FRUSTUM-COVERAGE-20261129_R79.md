<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129",
  "title": "共同尺度耦合可行域的完整覆盖与整数候选证书",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "Round73–75 已有 c=Ux 的精确支撑区间与有限盒穷尽时的条件完整性；当前缺口是保留联合关系的更紧可核验覆盖、截断/早停语义与复杂度。Round79 pairwise cuts 3339→647 仍是独立审计，尚未接入返回因子的实际枚举。",
  "next_action": "复用现有支撑函数和符号前缀剪枝，在明确输入族上构造更紧的联合覆盖或候选成本结论，给出可核验的不漏候选证书，并区分发现见证、穷尽和预算截断。",
  "created_by_role": "RESEARCHER",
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
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/kubert79_weierstrass_2lp_cubic_veronese_and_r873.py"
  ],
  "dependencies": [],
  "evidence_status": "INFORMED_SOURCE_REVIEW_ROUND79; OPEN_REMAINING_MATHEMATICAL_QUESTION; NO_FORMAL_RESULT_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 共同尺度耦合可行域的完整覆盖与整数候选证书

## 母问题与输入

研究
\[
P=\{(q,y_1,\ldots,y_{k-1}):L\le q\le H,\ |Ny_j-c_jq|\le Zq\},
\]
其中 \(N>0,\ 0<L\le H,\ Z\ge0\)，同余来源和 \(U\in GL_k(\mathbb Z)\) 明确给定，坐标约定为列状态 \(c=Ux\)。目标是完整覆盖声明的整数/同余子集，并刻画有效宽度、候选量或访问成本。若 \(P\) 是原问题外包络，保留最后的原关系及整除验收。本题使用外部辅助整数几何，按项目定义保留原生 X6、联合状态及残差的类型。

## 已有成果与本代前沿

第一代出版基于 Round72；本代纳入固定 POWER Round79 d7f56a620a22e80c87abba8eacc90ec524e5d6fd 下的 Round73–75 和 Round79 成果。Round73 已给出输入相关支撑区间，完整穷尽有限整数盒可证明不漏解。Round74–75 已有 zonotope/符号前缀支撑剪枝和精确 Bareiss 认证。这些是可复用起点。

现有代码每分支设置访问上限，超上限返回 incomplete；找到因子时可以早返。其 complete=True 需要按“搜索找到见证”与“全候选列表已穷尽”分别解释。Round79 的 pairwise cuts 在保存的实例中把非主轴候选从3339减到647，但源码先调用旧求解器取得分解，再独立统计剪枝；该计数尚不能直接代表返回因子路径的加速或所有输入的覆盖证明。

## 数学目标与验收

在明确对象族内，建立更紧的联合可行域、同余纤维覆盖、候选数或有效搜索复杂度结论；已有外包盒不再作为待首创目标。可以利用线性组合的支撑界、分区、联合差分约束、精确投影或其他合适方法，由研究者据证据选择。

交付明确输入、可复算证书及其不漏候选证明。给定有限预算时，准确报告已找到见证、已穷尽范围与尚未覆盖范围。若实现新的剪枝，验证真实搜索路径中的覆盖和实际成本；仅做独立计数的实验保留其原范围。局部族、条件结果、可认证的小宽度族及明确遗漏见证均可形成阶段成果；无需以全输入统一常数或多项式界为前提。

可继续使用
\[
\operatorname{vol}(P)=\left(\frac{2Z}{N}\right)^{k-1}\frac{H^k-L^k}{k},
\]
并区分体积、整数点数、同余候选量和算法访问量。

## 来源、边界与交接

保留第一代来源和不可变任务书。本题区别于既有 RS-POWER-CERTIFIED-RESIDUAL-LATTICE-20261124：后者研究保根编码与格归约精度，本题在合法变换之后研究共同尺度整数体的覆盖和成本。已有任务所有权及范围保留。

本代是同一 Task 的前沿修订，方法自主；发布本身不形成执行领取或数学验收。最新来源审阅与精确证据见 ../research_notes/portable_direct/2026-11-29_power_round79_taskset_refresh.md。
