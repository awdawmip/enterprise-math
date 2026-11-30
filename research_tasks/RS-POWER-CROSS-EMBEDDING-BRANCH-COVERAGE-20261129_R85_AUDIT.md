<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129",
  "title": "部分S2观测下跨嵌入真实分支的保留条件",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "R81/R82已有局部管和模2指数128子格；新增作者成果已给出模4精确集、最小仿射包络及格基接口。尚需把这些代数约束与实际枚举结合，证明完整观测域的真分支包含，处理大盒、舍入和边界误差。",
  "next_action": "复用已验证的代数子格与局部管，在明确非退化输入族上给出可计算的外向误差包络或精确区间枚举，证明允许真分支全部保留并记录预算未覆盖区域。",
  "created_by_role": "RESEARCH_DRIVER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129",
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
    "https://github.com/awdawmip/power/blob/d34345569a774b8a3662d82b2636e0833bbfb608/docs/155_CENTENNIAL_5RING_PARTIAL_S2_QUINTET_ZETA8_DEEP_SHELL_AFFINE_ENVELOPE_AND_ARC_JOIN_MONOGRAPH.md",
    "https://github.com/awdawmip/chatgpt-global-knowledge/blob/1509dd09816f4041d4af1716846eab9e0c61f4ee/journal/power/2026-11-28/20261128T075036%2B0800-mathematical-intake-round72.md",
    "https://github.com/awdawmip/enterprise-math/blob/2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148/research_tasks/RS-POWER-TASK-PRECISION-COMPILER-20261124.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/159_CERTIFIED_SUPPORT_FRUSTUM_128B_IFP_HIGHER_KERNEL_VERONESE_ERROR_CERTIFIED_ZETA8_BRANCH_AND_PREFIX1145_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/docs/161_BAREISS_FRUSTUM_IFP_10D_VERONESE_KANTOROVICH_ZETA8_GHOST_FIBER_R290_AND_R856_EC49GCG_MONOGRAPH.md",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py",
    "https://github.com/awdawmip/power/blob/d7f56a620a22e80c87abba8eacc90ec524e5d6fd/src/power/weapons/kubert79_weierstrass_2lp_cubic_veronese_and_r873.py",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/macaulay_stickelberger_veronese_lipschitz_zeta16_and_r880.py",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/saturated_macaulay_veronese_frobenius_zeta16_and_cyclotomic_suyama.py",
    "https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round82_saturated_macaulay_veronese_frobenius_zeta16_and_cyclotomic_suyama_study.json",
    "https://github.com/awdawmip/chatgpt-global-knowledge/blob/b916e82a401e019d0c3a8c3d891f07eebf57cc2a/journal/power/2026-11-30/20261130T105147%2B0800-round85-mathematical-assessment-2937bc2.md",
    "https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/README.md",
    "https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/mod4/mod4_affine_hull_proof.md",
    "https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/mod4/mod4_square_sum_filter.py"
  ],
  "dependencies": [],
  "evidence_status": "INFORMED_ROUND85_AUDIT_WITH_R87_SOURCE_DELTA; AUTHOR_CHECKED_REPRODUCTIONS; OPEN_REMAINING_QUESTION; NO_FORMAL_RESULT_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 部分 S2 观测下跨嵌入真实分支的保留条件

## 母问题与固定输入

保留本 Task 的原问题：给定精确公共量 Z0、代数壳层前向关系、实际可用的部分 S2 观测、完整系数误差盒、单位/相位范围及全局符号或因子交换的等价关系，构造覆盖全部允许真实原像的候选集合。研究可在 Q(zeta8) 双嵌入或 Q(zeta16) 四复嵌入中选取明确对象族；代数嵌入属于外部辅助表示，保留其与原生 X6 的类型区分。

科学历史起点保留 source_refs 中的 Round72 和 Round79。新增审查基线固定 POWER 2937bc216e6ade1645d9581d783b8b1e51587604；审查记录及最小复算说明见 source_refs 的 2026-11-30 审查。控制面更新不替换科学输入。实施前比较当前主干的相关函数，复用已解决的部分。

## 已完成内容与新的精确缺口

Round73–79 已有前向 S2 筛选、Kantorovich–Landen 局部反演、平方根片分层及四嵌入有限成功样例。R81 的 Lipschitz 管在噪声盘避开分支原点等明确条件下提供有用局部外包；R82 将奇范数 u、v 和 Z0=uv 的必要同余约束编译为指数128的仿射整数子格。该模2结论已经完成全部128个单位输入的精确核验，直接复用。

完整性缺口有具体实现位置：R81 仅枚举基数不超过16384的盒，更大盒被跳过；R82 的 Cholesky/DFS 搜索使用浮点矩阵、半径和固定1e-11余量。Bareiss 证书认证的是格基/约化，不自动认证这些浮点候选边界。固定余量尚未证明对全部声明位宽、条件数及边界情形充分。无需先断言浮点实现必漏某一例；需要补足或准确限制其覆盖主张。

R82 的98 bits/coord保存样例恢复4/4，28个 ghost sheets 中仅排除15个。恢复真实因子、排除假分支数量、全部允许原像覆盖分别报告。

## 并发新增的可复用模4成果

2026-11-30写边界回读在 Enterprise Math 46d88d7f75e30f60b9dbe99eaff8375f4f6c8135 发现新的作者研究包。该包已给出模4精确集合大小12/32、最小仿射包络大小32/64、对应整数格指数2048/1024和显式列基/精确成员接口，并保存128个单位类的执行核验。按原作者检查状态消费这些材料；本轮没有重新独立审查。将其作为可用代数接口，研究接入后的整体覆盖与实际成本。包络枚举与精确成员叶节点判断各自保留，数值搜索误差仍需本任务的证明。原模2科学基线和已复算证据保留。

## 目标与输出

令 T(Z0,B) 为声明观测盒和允许域内满足原前向关系的全部真实候选，给出可复核的保留集合 R 及条件，证明 T(Z0,B) 包含于 R。候选等价类的定义、保留一个代表还是保留全部表示均须明确。

可采用精确有理/区间边界、外向舍入及计算误差包络、经证明的自适应精度，或其他适合对象的方法。涉及浮点时，包络应覆盖实际位宽、矩阵条件、舍入、半径构造和DFS剪枝的影响；明确哪些条件可由输入检查。超过预算或尚未认证的分支保留为未覆盖，不作为已排除。

对局部管，明确噪声盘与分支原点的关系，并纳入残差与相位/单位边界。对碰撞邻域可输出更大的覆盖集。混符号片不属于全局代数域的事实本身，不提供统一1/4距离或其他固定正分离量。

新任务 RS-POWER-FROBENIUS-CONGRUENCE-LIFT-20261130 单独研究高阶精确同余可行集；其输出可被本题消费，但本题可以直接从已证模2约束推进，不等待它完成。代数过滤与解析/数值枚举的保证分别成立、再组合。

## 验收与可用的部分成果

交付明确对象族、前向关系、全部假设、真分支包含证明、可计算证书与对应复算入口。检查足以区分普通点、允许域边界、临近碰撞和大盒的具体风险；验证强度匹配所声明范围，不要求全仓重测。

有用成果可以是一个非退化族的认证剪枝、可计算精度阈值、严格外包的明显收紧、一个满足全部前提的真实遗漏反例，或明确的最少保留分支结论。只返回原始全空间而没有新增信息，不构成目标增量。总成本计入认证、单位/分支搜索、失败保留和最终验收；观测获取成本单列。

## 接续状态

这是同一 Task 的新一代前沿修订，保留早期出版、作者与科学范围。任务书可供其他执行者直接接续；实际领取由当前 canonical dispatch/CLAIM 决定。此代不宣称已有结果通过独立正式验收，未改变父目标的开放状态。
