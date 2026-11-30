<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-FROBENIUS-CONGRUENCE-LIFT-20261130",
  "title": "模4平方和接口接续与高阶 Frobenius 同余提升",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "R85指数128模2基线保留。EM main@46d88d7新作者包已完成模4精确集12/32、最小仿射包络32/64、格指数2048/1024、显式列基与成员接口，128单位全核；剩余是复用该接口做同输入受控接入和收益评估，以及模8及以上C_m的精确结构与提升。",
  "next_action": "消费46d88d7的build_square_sum_filter及仿射/精确成员语义，接续块壳层枚举器的受控比较；按实际收益研究m>=3的精确C_m、提升纤维及表示成本，不重复模4首次分类或格基实现。",
  "created_by_role": "RESEARCH_DRIVER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-POWER-FROBENIUS-CONGRUENCE-LIFT-20261130",
  "parent_objective_id": "OBJ-POWER-RESEARCH-TRANSFER-20261124",
  "parent_objective_generation_id": "OG-F544DAB4BAD84437CB9D",
  "identity_policy": "AUTO_RESOLVE_OR_ALLOCATE",
  "final_response_identity_policy": "INHERIT_GLOBAL",
  "origin_kind": "DIRECT_USER_DIRECTION",
  "task_lineage": "CONTINUATION",
  "parent_task_id": "RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129",
  "successor_gate": {
    "new_information_gap": "模4精确集、最小仿射包络和接口现已由新作者包给出；尚缺与块壳层枚举器的同输入受控接入及实际成本收益，以及模8及以上C_m的结构、提升纤维和紧凑表示。",
    "why_parent_result_does_not_close_it": "母任务仍研究完整观测盒的跨嵌入覆盖、误差和安全删片。新模4代数包提供可复用组件，但尚未集成POWER，也未给高阶C_m或枚举时间收益；不假定母任务已完成或新包已独立接纳。",
    "discriminating_outcomes": "完成现有模4接口的正确接入并以相同输入/预算辨明代数候选量与总成本；或取得m>=3声明族的精确可行集、提升和新增压缩；也可证明需多余类/额外耦合，或某级提升没有新增收益并保存边界。",
    "kill_condition": "对声明的接入或高阶输入族，若已证明过滤是既有条件的平凡重述，或可复算总成本抵消所声明收益，则结束该具体收益主张并保存证据；已完成模4分类和基接口直接复用，不将未获更高阶收益扩张为母任务终止。",
    "alternative_route_or_free_exploration_considered": "可保留现有模2路径、使用新模4仿射格加精确叶筛，或按实际结构采用有限精确枚举、单位群/平方映射分析及其他等价表示。选择由证据决定，不预设高阶仍为单个仿射子格。",
    "why_new_stage_or_task_is_better_than_same_task_or_closure": "精确C_m及其仿射外包/叶筛是可单独证明、测量和复用的有限环接口；母任务另承担连续误差和全根片覆盖。独立接续允许并行消费已完成模4成果而不要求母任务闭合；若接口已由活跃工作接入，复用并协调该工作，不重复派发。"
  },
  "identity_lane": "POWER_TRANSFER",
  "source_refs": [
    "https://github.com/awdawmip/enterprise-math/blob/cebef190c1fad87ffb74b89f9d3a422c589e66e0/research_tasks/RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129_R79.md",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/168_SATURATED_MACAULAY_3D_VERONESE_FROBENIUS_SUBLATTICE_ZETA16_W_DEFLATED_FRUSTUM_CYCLOTOMIC_SUYAMA_BLS_AND_R284LI_R886_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/saturated_macaulay_veronese_frobenius_zeta16_and_cyclotomic_suyama.py",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round82_saturated_macaulay_veronese_frobenius_zeta16_and_cyclotomic_suyama_study.json",
    "https://github.com/awdawmip/chatgpt-global-knowledge/blob/b916e82a401e019d0c3a8c3d891f07eebf57cc2a/journal/power/2026-11-30/20261130T105147%2B0800-round85-mathematical-assessment-2937bc2.md",
    "https://github.com/awdawmip/enterprise-math/blob/cebef190c1fad87ffb74b89f9d3a422c589e66e0/research_tasks/RS-POWER-FROBENIUS-SECTION-SEPARATION-20261124.md",
    "https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/README.md",
    "https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/mod4/mod4_affine_hull_proof.md",
    "https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/mod4/mod4_square_sum_filter.py",
    "https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/mod4/mod4_hull_verification.json"
  ],
  "dependencies": [],
  "evidence_status": "ROUND85_EXACT_MOD2_BASELINE_RETAINED; EM_46D88D7_AUTHOR_MOD4_HULL_PROOF_AND_128_UNIT_CHECKS_SOURCE_READ; NO_NEW_INDEPENDENT_REVIEW; CONTROLLED_INTEGRATION_AND_HIGHER_LIFT_OPEN; NO_FORMAL_RESULT_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 模4平方和接口接续与高阶 Frobenius 同余提升

## 对象与可用输入

设 \(u,v\in\mathbb Z[\zeta_{16}]\)均为奇范数，给定精确 \(Z_0=uv\)，并在应用实例中给定 \(S_2=u^4+v^4\) 的系数截断观察与误差盒。研究 \(S_1=u^2+v^2\) 的精确同余过滤及成本。定义
\[
R_m=(\mathbb Z/2^m\mathbb Z)[t]/(t^8+1),\qquad
\mathcal C_m(Z_0)=\{a^2+(Z_0a^{-1})^2:a\in R_m^\times\}.
\]
这里下标 \(m\) 是二进指数；新作者材料中的 \(C_4(z)\) 对应本题模4的 \(\mathcal C_2\)。奇范数保证相关单位和逆元存在。等价表示应保存原乘积关系及双向对应。

## 已完成基础：直接复用模4分类和接口

R85审查固定于POWER `2937bc216e6ade1645d9581d783b8b1e51587604`。模2全部128个单位已核：单位平方像8元，每个单位 \(Z_0\) 对应恰2个平方和余类，给出指数128仿射子格。这一历史基线保留。

新增科学前沿固定于Enterprise Math `46d88d7f75e30f60b9dbe99eaff8375f4f6c8135`，目录 `research_notes/portable_direct/2026-11-30_power_round87_math/mod4/`。该包署名 `EM-DIRECT-FCB02A`、Activity `RA-A961EC29A79C28177BCEE152`；以下为作者证明与执行记录，尚无本轮独立审核、POWER集成或运行时间收益认定。

写 \(z=Z_0\bmod2=1+\sum_{i=1}^7z_i\varepsilon^i\)、\(\varepsilon=t-1\)。新包复用先前完整模4数据与12/32计数证明，现已给出最小仿射加法包络的闭式证明：

| 乘积位 | 精确模4集合大小 | 最小仿射包络大小 | 整数逆像格指数 |
|---|---:|---:|---:|
| \(z_1=0\) | 12 | 32 | 2048 |
| \(z_1=1\) | 32 | 64 | 1024 |

证明包括显式同余、构造性独立差方向、八维整数列基，以及从 \((t-1)^i\) 到POWER \(t^i\) 坐标的幺模变换。`build_square_sum_filter(Z_coefficients)` 已返回偏移、列基、精确余类集及 `affine_contains` / `exact_contains`，可选列HNF。两种成员判断分别表示安全外包和精确叶筛；外包严格大于精确集。

`mod4_hull_verification.json`记录128个单位类、2,816个精确余类对照、6,144个仿射余类、128个格/HNF等价与行列式及构造性秩见证，均通过作者检查。模4首次实现、12/32分类、最小包络及列基已是现成成果，不再列作待完成。

## 剩余问题与可独立交付结果

一条接续是将现有模4接口接到声明的块壳层枚举器：使用安全仿射外包生成候选，再用精确模4集合叶筛。以相同输入、观察误差、分支等价和计算预算比较模2基线与模4路径，分别报告候选数量、基转换/成员检查代价、搜索总成本及最终恢复。已知格密度缩减不直接充作运行时间加速。可先交付一个明确输入族的正确接入和成本结论。

另一条接续是 \(m\ge3\) 时的 \(\mathcal C_m(Z_0)\) 精确结构、降模/提升纤维及紧凑表示。模4只依赖乘积模2的性质按其已证范围使用；高阶依赖哪些乘积位需另行确定。可交付一个有收益的高阶或结构族、完整有限分类、闭式提升、多个余类或额外耦合状态的必要性，或具体提升没有新增收益的结论。

## 验收与边界

消费上述已完成证明、固定数据和接口；接入前核对列/行约定、偏移与两类成员语义，复用匹配的128类证据。新增验证聚焦实际修改的接口或高阶结论，保存精确输入和可复算输出。声明精确可行集须核对可实现性；仅给安全外包时，明确其范围、真实解包含及实际过滤收益。

涉及跨嵌入几何枚举时，覆盖、预算截断和数值误差仍由对应步骤证明。Bareiss子格约化证书不能替代Cholesky剪枝的误差包络。接入结果、作者数学证据与独立科学审核分别记录。

## 与母任务及已有 Frobenius 任务的关系

本题是 `RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129` 的 CONTINUATION，提供可独立消费的精确同余接口；母任务继续承担完整观察盒、连续误差与根片保留。无硬性完成依赖，也不假定母任务已闭合。若同一接口已有活跃接入工作，复用其前沿和产物。

`RS-POWER-FROBENIUS-SECTION-SEPARATION-20261124`研究 \((X+c)^N\bmod(X^R-1,N)\) 的循环系数在隐藏 \(p/q\) 两截面上的分离。本题研究已知 \(Z_0\) 的 \(2^m\) 平方和可行集，输入、成功事件和输出均不同，保留各自任务与贡献。

R85审查及新作者包、先前模4数据和计数证明的来源链均由source_refs及新包README保留。后续按实际解决的命题与接入范围交付。
