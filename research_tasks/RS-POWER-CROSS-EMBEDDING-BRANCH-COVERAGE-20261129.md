<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-POWER-CROSS-EMBEDDING-BRANCH-COVERAGE-20261129",
  "title": "部分S2观测下跨嵌入真实分支的保留条件",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "Round72已实现Galois残量评分和有限锚点排序；给定完整系数误差盒时的跨嵌入候选覆盖、安全删除及碰撞退化尚需明确可验条件。",
  "next_action": "固定实际可用观测、前向壳层模型、单位及相位范围，在一个有信息增量的对象族建立覆盖真实分支的认证候选集合与删除条件。",
  "created_by_role": "RESEARCHER",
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
    "https://github.com/awdawmip/enterprise-math/blob/2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148/research_tasks/RS-POWER-TASK-PRECISION-COMPILER-20261124.md"
  ],
  "dependencies": [],
  "evidence_status": "INFORMED_SOURCE_REVIEW; OPEN_MATHEMATICAL_QUESTION; NO_NEW_MATHEMATICAL_ACCEPTANCE",
  "claim_lease_minutes": 120
}
-->

# 部分S2观测下跨嵌入真实分支的保留条件

## 母问题与输入

在外部辅助域 \(K=\mathbb Q(\zeta_8)\)、\(\mathcal O=\mathbb Z[\zeta_8]\) 中，研究两个嵌入的局部候选何时可拼为同一全局因子对象，以及在带误差筛选时如何保留全部真实分支。

给定精确Z0、分歧因子处理规范、部分S2的系数误差盒
\[
\mathcal B=\prod_{\ell=0}^{3}[\widehat s_\ell-\delta_\ell,\widehat s_\ell+\delta_\ell],
\]
以及声明可用的相位、大小、平方根分支和单位规范。单位范围包括实际允许的 \(\zeta_8^m\) 作用及额外单位。前向模型明确为所用版本的壳层模型；解析表示可用
\[
\psi_j(S_2)=w_jF(\zeta_j),\quad
F(\zeta)=4\sinh(\zeta/2)\sinh(\zeta/4),\quad
w_j^2=\psi_j(Z_0).
\]
实现的取整/定点误差与观测误差分别建立再合并。嵌入后的集合保留来自同一系数盒的关系；若外包应证明其方向。所有筛选证据只依赖声明可用输入，已知p、q用于离线构造/核验时单独记账。

## 已有起点与独立增量

POWER Round69已有独立符号分支现象，Round72已实现Galois非标量残量评分、幅值信息排序和有限锚点截取。本任务从这些已有事实出发，建立误差盒上的覆盖与安全删除条件，不重复四分支现象或以经验排名代替覆盖结论。

与RS-POWER-TASK-PRECISION-COMPILER-20261124的区别：已有任务针对任务描述和资源约束下的近似状态编译与升级，本任务的交付是特定代数域、前向壳层模型和全局候选纤维的认证反演/拼接命题。它不依赖旧任务的新算法；既有owner和结果保留。

## 目标与可验收输出

令 \(\mathcal T(Z_0,\mathcal B)\) 为声明范围内满足原前向模型及全局代数约束的真实候选集合。构造可复核的保留集 \(\mathcal R\)，在明确条件下证明
\[
\mathcal T(Z_0,\mathcal B)\subseteq\mathcal R.
\]
删除任一候选分支须有覆盖整个误差域的排除依据。可研究Galois乘积残量与其扰动界、区间/代数包络、交换不变量或其他合适表示；方法由实际对象选择。

有用首项成果可以是在一个明确非退化子域证明安全剪枝、较紧认证包络、最少联合信息或一个真实遗漏反例。候选数由证据决定，可保留两个、四个或更多候选/候选盒。充分但保守的范围应说明尚可收紧之处；仅返回原始全空间没有新增数学信息。

误差区间重叠或分支近碰撞时，输出较大的覆盖集及未分离关系。处理 \(F(\zeta)=\zeta^2/2+O(\zeta^4)\) 的局部退化，可选择交换不变量或保守包络，并按实际结论说明误差阶。有限输入族、声明相位/单位范围或条件性分离定理可独立验收，不要求首次解决所有单位与碰撞。

## 证据与成本

提交命题、全部适用条件、证明和可复算见证，区分精确覆盖与数值辅助检查。比较算法收益时计入误差认证、单位/分支搜索、失败保留与最终因子验证；壳层观测的获取成本与恢复成本分别保存。

## 来源与交接

科学起点固定为POWER d34345569a774b8a3662d82b2636e0833bbfb608 的Round69/72材料，路径见source_refs。复嵌入是外部代数表示，不是原生X6坐标。后续新版本先比较已完成范围，保留作者贡献及实际审查状态，推进尚未解决的具体接口。
