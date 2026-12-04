<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-RST-EXACT-QUADRATIC-REPAIR-20261204",
  "title": "真实有限二次残差的完整修正、余核与累计偏移证书",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "完整二次更新的条件代数已有作者证明；尚缺真实有限对象上的合法修正、受限逆与累计偏移联动认证。",
  "next_action": "从固定 R17 完整合数闭窗确定一个确有表示或认证需求的有限二次对象，固定原源与目标，给出合法可调参数和直接求值基线；如现有精确表示已足够，报告该结论及成本依据。",
  "dependencies": [],
  "source_refs": [
    "https://github.com/awdawmip/enterprise-math/blob/28502ea8ceaf35e83810d46b10d8e279a383a56d/research_notes/portable_direct/ai_residual_toolkit_20261203_7f8477/REPORT.md",
    "https://github.com/awdawmip/enterprise-math/blob/28502ea8ceaf35e83810d46b10d8e279a383a56d/research_notes/portable_direct/ai_residual_toolkit_20261203_7f8477/proofs.md",
    "https://github.com/awdawmip/enterprise-math/blob/e59dc377f8a387f2bb39d8cda0d208c8d74987da/research_notes/portable_direct/rh_composite_blocks_power_windows_two_box_20261203_e7559a/REPORT.md",
    "https://github.com/awdawmip/enterprise-math/blob/e59dc377f8a387f2bb39d8cda0d208c8d74987da/research_notes/portable_direct/rh_composite_blocks_power_windows_two_box_20261203_e7559a/SOURCE_MANIFEST.json",
    "https://github.com/awdawmip/enterprise-math/blob/e59dc377f8a387f2bb39d8cda0d208c8d74987da/definitions/ENTERPRISE_BRC_FINITE_RECURRENT_FOUNDATION_20260902.md",
    "https://github.com/awdawmip/enterprise-math/blob/76f3978dffc2cc46e390a122c6549fa7eb591ed6/research_objective_records/OBJ-GEOMETRY-BRC-RESIDUAL-ACCUMULATION-SYSTEMS/OG-7AE66316D7566C519AE0.json"
  ],
  "evidence_status": "SOURCE_BOUND_INTEGRATION_QUESTION_NOT_EXECUTED",
  "last_progress_ref": "28502ea8ceaf35e83810d46b10d8e279a383a56d:research_notes/portable_direct/ai_residual_toolkit_20261203_7f8477/REPORT.md",
  "last_progress_at": "2026-12-03",
  "hard_block": null,
  "tags": [
    "BRC",
    "RESIDUAL_TOOLKIT",
    "EXACT_FINITE_CERTIFICATE",
    "INTEGRATION"
  ],
  "claim_lease_minutes": 120,
  "created_by_role": "RESEARCHER",
  "task_authority": "PUBLISHED_REGISTERED",
  "publication_contract": "RESEARCH_TASK_PUBLICATION_V1",
  "publication_template": "RESEARCH_TASK_PUBLICATION_TEMPLATE_V1",
  "registry_key": "RS-RST-EXACT-QUADRATIC-REPAIR-20261204",
  "parent_objective_id": "OBJ-GEOMETRY-BRC-RESIDUAL-ACCUMULATION-SYSTEMS",
  "parent_objective_generation_id": "OG-7AE66316D7566C519AE0",
  "identity_policy": "AUTO_RESOLVE_OR_ALLOCATE",
  "final_response_identity_policy": "INHERIT_GLOBAL",
  "identity_lane": "RESIDUAL-TOOLS",
  "origin_kind": "DIRECT_USER_DIRECTION",
  "task_lineage": "INTEGRATION",
  "parent_task_id": null,
  "successor_gate": null
}
-->

# 真实有限二次残差的完整修正、余核与累计偏移证书

## 研究授权、范围与谱系

响应用户 2026-12-04 的直接指令“你来出任务集”，以 Researcher 身份登记具体有限工具整合工作。谱系为 INTEGRATION：输入来自已有 BRC 有限工具、真实有限源和上一轮作者方法报告；没有一个已完成的正式父 Task / Result 被用作同一路线后续阶段的必要结论。报告中的条件推导应按实际调用重新核验，输入研究材料的未审查状态继续保留。

本任务交付 typed finite kernel 与可回读证据，归入现有 geometry/BRC 目标的有限接口范围。R17 算术 Gram 是明确标型的真实数论 consumer；对它的成功不能直接充当原生几何传递的证明。既有 R1 稳定性、矩闭包、观察补全、NS 引擎和 RH 方法任务保持各自目标、依赖及归属。

方法由执行者按证据选择。用户要求的成果是减少残差研究的数学与复算摩擦；工具、表示和推导路线可调整。评价收益采用同输入、同目标、同保证的比较，计入源取得、预处理、位长、搜索、认证和重复调用成本。

## 固定输入

- **本轮直接依据 R0**：[已发布报告包](https://github.com/awdawmip/enterprise-math/tree/28502ea8ceaf35e83810d46b10d8e279a383a56d/research_notes/portable_direct/ai_residual_toolkit_20261203_7f8477)，固定 commit `28502ea8ceaf35e83810d46b10d8e279a383a56d`。其中 `REPORT.md`、`proofs.md`、`verify_residual_interfaces.py`、`exact_examples.json` 分别提供接口说明、推导和有限回归例。昨日 toy 算例只可作回归，不满足任何任务的真实实例验收。
- **科学基线 S0**：`awdawmip/enterprise-math` 的 `e59dc377f8a387f2bb39d8cda0d208c8d74987da`。执行采用更新源时，应明确新旧版本及与本任务相关的数学变化，不把旧证书无条件套到新对象。
- **BRC 基础与实现 B0**：`definitions/ENTERPRISE_BRC_FINITE_RECURRENT_FOUNDATION_20260902.md`、`definitions/ENTERPRISE_BRC_RECURRENT_PORT_FOUNDATION_20260903.md`；实际实现 `src/enterprise_math/brc_weighted_recurrent.py`、`src/enterprise_math/brc_recurrent_ports.py`。本次直接读到了两份基础文件及端口实现；有限递推基础已给出正有理势和整数稳定/发散证书，端口实现使用 `finite_recurrent_mass_analysis`。
- **真实原核包 K0**：`research_notes/portable_direct/rh_composite_blocks_power_windows_two_box_20261203_e7559a/`，按 S0 固定。报告和 `SOURCE_MANIFEST.json` 已核对。可用实际输入包括：
  - `arithmetic/composite_blocks.py`、`arithmetic/certify_composite_blocks.py`、`arithmetic/composite_blocks_certificate.json`；该证书 SHA256 为 `f218cd4b2cfaaabc5ecc96c7f60ddb94e78740bf04ef30cf5b7c52deb3a9118e`。报告记录六个完整闭离散窗、1,485 个直接无序 Gram 对，最大有限例为 `X=256, R=64, W=30`。
  - `sampling/two_box_hat.py`、`sampling/certify_two_box_hat_integrals.py`、`sampling/two_box_hat_certificate.json`、`sampling/TWO_BOX_HAT_IMPLEMENTATION.md`。该证书 SHA256 为 `f51a70cac880ea4144ac31a360cf910d810ea3558d4423ad7944624be8337ee4`。实际高层输入 `J=40, y=512, Δ=1/8192`，四个未归一化原核积分及其误差、完整源成本已有保存。
  - `spectral/TARGETED_GRAM_CERTIFICATE.md` 只提供目标 Schur 接口和有限有理示例；报告明确没有取得实际离线 ζ 零点谱包。不得把该示例登记成真实零点输入。

上述证书的源索引、完整权重、端点、归一化和位数成本都是输入的一部分。复算程序依赖由 K0 的 `REPLAY_DEPENDENCIES.json`、`SOURCE_MANIFEST.json` 和已有 `previous/` 入口绑定。任务不要求重跑与目标无关的全部历史计算。

所有任务的交付应附：实际输入清单及版本/摘要；范围明确的数学结果；可独立回读的精确证书或严格区间；复算入口；与同一原任务基线的比较。方法未奏效、适用条件不成立和源材料不可得是三种不同状态：前两者可由具体证据形成负结果；最后一种只能如实记录为输入阻塞。

## 完整二次修正

### 目标

在真实有限二次对象上，把一次修正、累计旧修正和新的真实缺陷放在同一恒等式中，并判断是否存在能够持续保持的有效区域。目标是得到可执行的修正证书，或准确定位阻止改进的条件；不重复证明昨日标量 `v²` 的例子作为主要成果。

### 实际输入

采用 K0 完整离散源产生的真实 Gram/二次观察对象，以 `X=256,R=64,W=30` 及其证书中已保存的较小窗口为具体入口。二次未知量必须是合法的证书、表示或允许修正的参数，而非可以任意改变的原算术源系数。例如，可固定原 Gram 矩阵 `M`，考察一个以减少存储、位数或核验成本为目的的候选因子/重编码 `Q(V)=VVᵀ`；也可选原实现中已经使用且明确绑定目标的其他二次矩量。

该输入可能已经具有精确因子或直接精确求值。若如此，必须先说明候选修正究竟改善哪个实际成本或表达问题；没有额外价值时，“本实例不应使用非线性修正”可以成为负结果。实数、代数数、区间参数和原生有理参数应区分，不能默认有理 PSD 矩阵总有指定宽度的有理平方根。

### 必须成立的条件与可选思路

对于实际齐次二次映射 `Q`，交叉项 `B(v,w)=Q(v+w)−Q(v)−Q(w)` 应由真实公式给出。若采用固定基点 `v₀` 及固定右逆 `L`，需证明其所覆盖空间内 `B(v₀,Ls)=s`。残差约定 `e_j=t−Q(v_j)` 下，应保留

`e_{j+1}=−B(v_j−v₀,L e_j)−Q(L e_j)`。

要宣称无限推进或收敛，除单步下降外还需累计位移与所有输入条件的不变量。证明可用联合控制残差与位移、局部自映、再中心化或其他方法；不指定必须采用固定基点。更换到当前导数逆时，应明示这是不同算法，重新证明相应可逆性和误差界。

若右逆只在子空间成立，其余分量不得丢弃，应以 本任务的余核分支 的接口或等价独立证书保留。真实源符号、混合项及原观察回读全程保持。

### 交付物

实际二次映射、目标、候选与基点的来源说明；完整更新和累计偏移推导；在真实实例上的多轮轨迹及逐轮直接重算的残差；有效域/停止条件证书；精确源目标与新表示间的回读证明；若有优势，给出完整成本对照。

### 验收

至少一个真实项目对象具有不止初始一轮的、完整交叉项非零时的检验，且“用更新式算得的缺陷”与“从当前完整对象重新代回算得的缺陷”相等或被同一严格包围认证。收敛结论须同时覆盖累计位移；未达此条件的输出只作有限轮结果。昨日标量算例可保留作回归，但不能代替实际矩阵或二次观察。

### 依赖

R0 接口 C、K0 有限源与真实 Gram。满秩或另有完整逆证书的情形可独立推进；秩亏分支依赖 本任务的余核分支 或等价证据。W2 可使用已认证候选，但本任务不等待 W2 全部完成。

### 失败或负结果怎样构成成果

可交付：固定基点右逆的条件数或累计漂移导致有效域失守的精确证据；无法消除的余核分量；一个减少存储的候选在真实混合项上失败的反例；通过直接重算发现的历史更新遗漏及有依据的修正；相同保证下新修正比已有精确因子更贵的证据。仅优化器不收敛或跑到预算上限，不足以证明该数学路线不可能。

## 受限分支：余核与合法逆

### 目标

对 W1 实际遇到的有限受限修正问题，把“本来就不能由允许局部操作消去的部分”完整分离，输出可解部分、障碍坐标和受限逆的精确证书。重点是补齐该调用所需的充分且必要条件，而不重开已有 guarded moment、ordered path 或 Cogentic observation 母问题。相关既有任务的原对象和允许操作仍有效；有限矩核的一般反例只作回归。

### 实际输入

默认接 K0 的真实有限 Gram/二次证书压缩对象：固定源索引、原矩阵、允许参数空间及其真实线性化 `D`。当候选表示具有秩亏或对称规范自由度时，该对象天然提供非平凡余核/核，优先使用这些真实限制，不人为给一个可逆系统添加障碍。

允许改用 K0 两盒模块在实际物理窗口和真实网格上产生的有限差分、端点或矩保持修正，但需指明真实缺陷 `f`、允许修正空间、全部端点/归一化条件与目标读出。仅构造一串任意数字演示“总和为零就能前缀求和”不满足本任务。

### 必须成立的条件与可选思路

在声明的有限域或有理线性空间中，给出 `D:W→V`、约束 `C:V→K`，并认证 `im D=ker C`；如果只能证明包含关系，就应保留未覆盖余核，不能宣布障碍完备。给定补偿映射 `B:K→V` 时，所用 `CB` 的可逆性必须有精确依据。候选投影 `P=B(CB)⁻¹C` 应满足 `C(I−P)=0`，受限逆应满足 `DLg=g` 对所有声明 `g∈ker C` 成立。

核的规范选择、允许未来操作及观察者要求也是输入条件。存在多个允许逆时，可比较观察相关费用或位复杂度；无需证明一个不存在需求的全局“最优逆”。在模合数环使用时不能套用域上行消元并除去非单位，若超出本任务声明的域，应保留这一边界。

### 交付物

真实矩阵/映射与空间清单；秩、核、余核与约束完整性证书；分解 `f=(I−P)f+Pf`、障碍 `Cf` 和可解部分的回读；至少一个真实非零障碍及一个合法可解输入上的结果（若实际对象不存在非零障碍，则给出该事实和为何无需此接口）；逆的输入大小与输出增长说明；供 W1 或原采样流程直接调用的精确接口。

### 验收

从原源重构的实际缺陷能被分解后精确恢复。所列障碍与整个余核一致，边界和目标观察均能回读；存在唯一性要求时须说明采用的规范。用同一原生目标证明修正没有偷偷改变源集合、可访问端口或观察范围。任意一个已被声明清零的矩都可逐项核验，但全部已清零仍须由完整性证书推出可解。

### 依赖

R0 接口 D、K0 所选实际有限对象，以及适用的既有矩/路径/观察任务成果。与 W1 共享输入和命名，受限逆证明的完成不依赖 W1 成功收敛，避免循环。控制面不把本条单独发布成同质新任务；可作为 W1 交付中的受限分支或已有任务明确工作包。

### 失败或负结果怎样构成成果

返回一个在本次真实调用中未曾解决的余核见证；给出绑定原任务新实例的“旧检查均通过、仍不在 `im D`”反例；证明所选补偿空间维度不足；提供受限逆成本不可接受的参数下界。若已有成果已经给过同一见证，正确做法是引用并复用，不能重复验收为创新。若真实问题根本不需要障碍分离，精确可逆性及成本对比也可关闭本分支，而不是强行创造新状态。
