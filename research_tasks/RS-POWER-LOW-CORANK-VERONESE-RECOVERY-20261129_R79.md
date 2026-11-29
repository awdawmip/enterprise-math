<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129",
  "title": "二维或三维线性核中的非线性一致性恢复",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "Round73–75 已实现二变量二次低维核恢复及三变量10D例，Round79 扩展到三次10D。当前已精确复现：三对各有不同线因子的二次式可全部 pairwise resultant=0 而共同零集仅三点，原函数却判正维并返回空表；需要行表示无关的完整恢复与退化证书。",
  "next_action": "以已复现的三二次式有限零集为起点，研究换基不变的低维核交恢复，在声明对象族内给出全部合法点或真实正维分量的可核验表示，覆盖退化投影和漏解情形。",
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
    "https://github.com/awdawmip/enterprise-math/blob/2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148/research_tasks/RS-POWER-CERTIFIED-RESIDUAL-LATTICE-20261124.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/159_CERTIFIED_SUPPORT_FRUSTUM_128B_IFP_HIGHER_KERNEL_VERONESE_ERROR_CERTIFIED_ZETA8_BRANCH_AND_PREFIX1145_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/161_BAREISS_FRUSTUM_IFP_10D_VERONESE_KANTOROVICH_ZETA8_GHOST_FIBER_R290_AND_R856_EC49GCG_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/165_RANK1_UNTWISTED_KUBERT7_KUBERT9_BMONT_OKEYA_SAKURAI_BATCH_WEIERSTRASS_2LP_CUBIC_VERONESE_ZETA16_AND_R873_MONOGRAPH.md"
  ],
  "dependencies": [],
  "evidence_status": "INFORMED_SOURCE_REVIEW_ROUND79; OPEN_REMAINING_MATHEMATICAL_QUESTION; NO_FORMAL_RESULT_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 二维或三维线性核中的非线性一致性恢复

## 母问题与输入

给定已获整消失证书的有理/整数矩阵 \(A\)，研究线性核 \(K=\ker A\) 与单项式一致性簇、实际整数盒和给定同余的交集。二变量二次起点为
\[
v(x,y)=(1,x,y,x^2,xy,y^2),\qquad Av(x,y)=0.
\]
输入须保存消失关系的来源、有效界与原始验收关系。本题研究消失后的非线性恢复，区别于既有保根格编码和归约精度任务；外部代数坐标与原生 X6 保持各自类型。

## 已有成果与明确缺口

Round73–75 已给出二维核的 Hankel 约束、二维/三维核交的基本恢复，以及正维公共因子的处理尝试，并扩展到三变量二次10D；Round79 又研究二变量三次10D及降次 syzygy。本代复用这些成果，不再把基础低维核恢复列为未完成首创。

固定 POWER d7f56a620a22e80c87abba8eacc90ec524e5d6fd 的
intersect_2v_veronese_certified_kernel 将所有独立输入行两两 resultant 均为零判作共同线退化。取
\[
q_1=x(x+y),\quad
q_2=x(x+2y-2),\quad
q_3=(x+y)(x+2y-2).
\]
三行秩为3，\(\dim K=3\)，全体多项式 gcd 为1；每对分别共享不同直线，所以消去 \(x\) 的三个 resultant 全为0。共同零集恰为
\[
\{(0,0),(0,1),(-2,2)\}.
\]
本次已用 SymPy 精确代数和原源码 AST 函数复现：整数盒 \(|x|,|y|\le3\) 内原函数返回空 roots，并标记 DKER3_REDUCIBLE_COMMON_LINE_DEGENERACY。改用等价 unimodular 行基 \(q_2\leftarrow q_2+q_3\) 后，一对 resultant 为 \(-2y^2(y-1)(y-2)\)。原联合零集和核不变，说明当前退化判别依赖行表示。

## 目标与验收

针对明确次数、核维数或结构族，给出不依赖等价行表示的合法点完整表、有限代数表示或真实正维分量证书。恢复需要保持全部联合消失关系；对退化消元、重根、无穷远分量与盒/同余限制按实际涉及范围说明。

可使用公共 gcd、饱和、基变换、Groebner/结式或其他方法，由研究者选择。关键验收是输出与原联合问题的双向对应和实际候选成本。已知三点反例应纳入所声明对象族的验证；它本身不是待重做的新发现。可以先在有实际收益的条件族闭合，再研究更高次/更高维扩展，无需先取得所有多项式系统的统一求解定理。

已有整消失证书与合法性检验继续适用。对尚未满足消失条件的向量保留其原证据强度，不能将“短向量”自动当作精确等式。

## 来源与交接

第一代来源、Task身份、父目标与作者归属保留。本次来源审阅、复现脚本及结果保存于 research_notes/portable_direct/2026-11-29_power_round79_taskset_refresh.md 与相邻证据目录。本代发布是开放研究前沿修订，不产生任务执行领取或正式结果验收。
