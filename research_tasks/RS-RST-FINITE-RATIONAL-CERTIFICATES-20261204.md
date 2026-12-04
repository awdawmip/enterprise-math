<!-- ENTERPRISE_MATH_TASK_V1
{
  "task_id": "RS-RST-FINITE-RATIONAL-CERTIFICATES-20261204",
  "title": "完整有限源的有理证书、目标回读与盒核转换适配",
  "kind": "RESEARCH",
  "owner": "taskbook/unassigned",
  "base_state": "READY",
  "priority": "P2",
  "leverage": "MEDIUM",
  "frontier": "已有有限源精确证书和通用条件引理；尚缺可脱离候选搜索器运行的 typed finite adapter 及真实输入上的完整成本比较。",
  "next_action": "读取固定完整合数闭窗证书与生成定义，选择原有目标，明确候选证书类别和独立验证输出；盒核转换在有实际调用价值时作为同任务后端推进。",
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
  "registry_key": "RS-RST-FINITE-RATIONAL-CERTIFICATES-20261204",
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

# 完整有限源的有理证书、目标回读与盒核转换适配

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

## 有理证书与目标回读

### 目标

在当前原核完整有限源上，把候选优化接到能独立检查的严格目标界；检验目标相关 Schur、分块消元、有理对偶或其他证书是否带来更紧的合法界、更短的证书或更低的完整成本。至少取得一个真实实例结果，不能止于通用求解器包装。

### 实际输入

以 K0 `arithmetic/composite_blocks_certificate.json` 保存的完整源为基线，首个明确锚点为 `X=256,R=64,W=30` 的闭整数观察。报告给出能量约 `0.00997230448017312`、对角约 `0.35582862143885470`、非对角约 `−0.34585631695868158`，其依据为精确有理 `C=E−D`；这些小数只供定位，正式输入使用证书中的有理数。

源矩阵可由真实闭窗构造，例如 `K^disc_{mn}=Σ_{k=X}^{2X} Ω_k(m)Ω_k(n)/k²`，但必须与保存证书的源限制、重复计数、端点及权重逐项相符。不得用另造随机 PSD 矩阵替代。若改用连续窗中含对数的矩阵或完整原 `G`，需把非有理条目纳入严格区间并支付包围误差。

该基线有些目标已经精确计算。精确值没有可以凭新上界进一步“改善的精度”；此时应比较证书长度、可检查性、参数组合能力或完整成本。真实 ζ 谱包尚不可得，不得把 `spectral/TARGETED_GRAM_CERTIFICATE.md` 的二元示例当作实际零点数据。

### 必须成立的条件与可选思路

LP 候选 `y≥0` 的缺口 `r=c−Aᵀy` 必须完整支付；采用 `bᵀy+Σ max(r_jℓ_j,r_ju_j)` 时，盒界需覆盖整个原可行域。SOS/Gram 候选需同时认证系数匹配与半正定性；奇异面、零空间、目标 Schur 的可逆前提或伪逆兼容性须明确。方法可选有理重建、精确消元、秩分解、区间验证或对偶搜索，不要求使用某个优化器。

允许采用 W1 的完整更新与受限分支 生成的候选与障碍证书，但最终认证器只依赖完整输入和证书，不因“优化器说成功”而省略检查。任何维度压缩都保留目标读出以及被消元部分的贡献。

### 交付物

至少一份真实有限源导出的认证问题、候选与精确证书；能脱离搜索器独立运行的验证入口；同一目标下的旧界/新界或旧精确计算/新证书比较；对系数、原始源、边界和非对角项的回读；包含源取得、矩阵生成、搜索、有理化、证明核验、内存与位数的成本记录。

### 验收

完整有符号输入与原目标不变，正确处理正负系数及全部真实混合项。认证结果与直接有限求值一致或有明确严格包围；至少存在一项可检验的项目增量，如真实目标的合法界变强、证书更短、证明义务被明确关闭、或相同保证下成本降低。若主结果是精确的“没有改善”，用相同口径完整报告即可，不要求包装成正向突破。

### 依赖

R0 接口 E、K0 算术有限源及现有精确核实现。可以不等待 W3/W1 的完整更新与受限分支 而独立推进；这些任务仅提供可选候选或复用接口。基础输入包的绑定可共享，但不把共享准备误记为多份独立数学结果。

### 失败或负结果怎样构成成果

可接受的负结果包括：未经支付的近似对偶在真实实例上给出错误方向；候选 Gram 的负主子式或非零系数缺口；奇异面导致某类有理化不可行的证据；在固定证书类内的精确最优性/不可行证书；求证书成本吞噬全部界改善的可重放对照。找不到某种 SOS、某次 SDP 超时或数值失败，不能推出原目标不成立。

## 可选后端：有限两盒与帽权多项式

**归属：**本包作为有限有理证书任务的盒核后端，按实际需要采用；不新增独立任务编号。

### 目标

对 R17 已实现的“两连续盒＋其余有限帽权卷积”模块，构造可独立检查的表达转换适配器：固定 $J$、盒宽精度及格宽后，实际有限帽权生成多项式与现有卷积输出精确等价；两连续盒所需的分段前缀表达与原积分保持同一语义。对适用部分消去重复计算，同时把素数源、截断区间和数值包围费用完整留在原调用中。

这里的成果是原核可调用的转换与证书，不是对 HolonomicFunctions 或 ramanujantools 的功能介绍。二者可作为候选生成工具；独立验证只依赖明确的有理／多项式恒等式、初值与合法域，不以软件输出文本替代证明。

### 输入

1. 固定 R17 `sampling/two_box_hat.py`、`sampling/TWO_BOX_HAT_IMPLEMENTATION.md`、`sampling/two_box_hat_certificate.json` 及其完整依赖。manifest 中三者 SHA256 依次为 `cc57df0dfcc477c73b92f127e386447c71ab17e266ea6433fe2758e9f45c7633`、`95fde79931fafb15838cde23066c142915ed2e7973c0f9e602615d8672cc8501`、`f51a70cac880ea4144ac31a360cf910d810ea3558d4423ad7944624be8337ee4`。核定义按这些实现和证明取得；本稿仅已读报告及 manifest。
2. 求和区域、是否随参数移动、分段条件、系数域、全部分母、奇点、初值、归一化以及原生读出。若核参与 Gram 或真实有符号相关，附该完整调用表达。
3. 算术权的精确定义与依赖变量。普通素数权或互素指示函数须视为待证明适用性的对象，不能因有限前缀能拟合递推就声明属于 holonomic 类。
4. 同输入的直接求值与现有优化实现，用于等价性回放和完整成本比较。

### 原生调用与适配范围

原报告的对象是

$$r_j=1+\frac1{4j(j+1)},\quad h_j=\log r_j,\quad
U_J=\sum_{j=1}^J h_jV_j,\quad R_J=\prod_{j=1}^Jr_j,$$

$$\mathscr W_J(y;I)=\mathbb E[G(ye^{U_J})\mathbf1_I(ye^{U_J})],
\qquad I\subset[y,yR_J].$$

这里 $V_j$ 仅定义确定正平均；区间截断不除以其概率。前两个盒连续积分，其余 $J-2$ 个盒按现有、保持条件均值的正帽权格化。

有限多项式适配器从实现实际输出的单盒权重取

$$p_j(z)=\sum_k w_{j,k}z^k,\qquad P_J(z)=\prod_{j=3}^Jp_j(z).$$

以真实归一化为准处理整数分子与公共分母，输出 $[z^k]P_J$ 与原卷积系数完全一致的证书，并保留总质量、所需一阶矩和支持端点。固定 $J$ 时这是有限代数对象；随着 $J$ 变化的对数宽度、取整和分段行为并未因此成为统一 holonomic 序列。空乘积 $J=2$ 按原模块语义处理。

连续前缀适配器限于当前已有

$$\Phi_0(v)=\int_y^vG(z)\,dz/z,\qquad
\Phi_1(v)=\int_y^vG(z)\log(z/y)\,dz/z$$

及其实际截断调用。给出各源断点间的精确表达／导数恒等式、初值、连续拼接和查询边界，从而认证原有四项查询与转换后表达的等价。原 $G$ 的分段仿射系数及普通素数对数仍取自完整源；转换不得重新解释为素数序列的递推。

已有恒等式 $P_{j+1}=P_jp_{j+1}$ 或原四项查询本身不算新的性能成果。适配器需要实际完成独立证书导出、可验证的新表达接入，或者在同等保证下取得可复核的完整成本改善；若没有改善，如实给出可复用接口及负面成本结果。

### 可验收的精确接口

下列是适配器可接受的证书形状；实际只采用真实有限模块需要的形状，通用参数族研究不属于本任务范围。

**求和到递推。** 对确已证明属于可处理类的项 $f(n,k)$，输出移位算子

$$L=\sum_{j=0}^{r}p_j(n)S_n^j$$

与一个可精确核验的证书 $g(n,k)$，满足

$$L f(n,k)=g(n,k+1)-g(n,k).$$

系数的移位规则、证书类型及恒等式有效域须明确。令有限整数区间 $I(n)=[a(n),b(n)]\cap\mathbb Z$，$s(n)=\sum_{k\in I(n)}f(n,k)$。移动端点下的正确输出为

$$Ls(n)=g(n,b(n)+1)-g(n,a(n))+\sum_{j=0}^{r}p_j(n)E_j(n),$$

$$E_j(n)=\sum_{k\in I(n+j)\setminus I(n)}f(n+j,k)
       -\sum_{k\in I(n)\setminus I(n+j)}f(n+j,k).$$

该写法要求相关项在涉及区间并集上有定义；空区间、分段切换或奇点另按原表达精确处理。固定端点是 $E_j=0$ 的特例。本工作包只交付已声明有限支持上的证书，不从有限望远镜恒等式推出无穷和结论。

**递推到递推。** 若原表示为 $v_{n+1}=M(n)v_n$，候选新表示为 $u_{n+1}=N(n)u_n$，输出精确矩阵恒等式

$$M(n)T(n)=T(n+1)N(n),\qquad v_{n_0}=T(n_0)u_{n_0}.$$

与有效域上的可逆性或所需的单向映射条件相配，归纳得到 $v_n=T(n)u_n$。要宣称双向等价需有双向恢复依据；单向映射不能自动称为同构。目标观察也须一并变换，例如 $o_n^Tv_n=o_n^TT(n)u_n$，并保留规范化与符号。ramanujantools 的变换候选可接入这一检查接口。

两类接口可按真实有限核结构选择或组合。任务不要求为了使用软件而强行让同一对象经过两个工具，也不要求原问题的全部算术权都进入 holonomic 类。对于固定有限生成多项式，直接验证全多项式恒等式即可认证该有限支持；从其系数拟合出的递推没有额外的无限推广权。

### 对非 holonomic 权的精确处理

即使核自身可望远镜相消，额外权 $w(k)$ 也不会自动消失。有限加权恒等式为

$$\sum_{k=a}^{b}w(k)\bigl(g(k+1)-g(k)\bigr)
=w(b)g(b+1)-w(a)g(a)
-\sum_{k=a+1}^{b}\bigl(w(k)-w(k-1)\bigr)g(k).$$

因此可以把原求和精确变成边界与权差残项，但仍须评价后者的大小和成本。若 $w$ 也依赖 $n$，还须保留 $L$ 作用时产生的相应移位差，不能套用只作用于 $f$ 的表达。

这一接口允许在核层降低计算成本，同时让真正困难的算术相关保持原样。若转换后残项更复杂，也应如实给出成本，而非把“有递推”本身当作提速。

### 预期成果

- 一个原生核表达及其精确转换的证明包：算子／矩阵恒等式、证书、原生读出恢复、参数域、初始条件、奇点与分母处置、全部边界和权差残项。
- 一个与候选生成软件解耦的精确验证入口。至少能核对生成的恒等式及实际调用所需的初值／边界数据；大型符号系统的安装不是接受一份证书的必要条件。
- 一份接入当前两盒模块的可复算产物：有限帽权系数精确一致；前缀及连续查询由严格包围给出相同语义，真实源、混合项与符号完整保留。
- 清楚说明节省发生在哪里的成本分析，覆盖预处理、系数生成、整数位长、输入量、重复调用次数与独立验证。性能结论同时声明所比较的参数域和保证强度。

### 验收

证明目标是精确表达等价，而不是有限数据吻合。递推确定性须处理最高移位系数为零的位置：每个合法区间需要足够初值，跨奇点需要额外连接依据；给出这些义务为何覆盖全部声明参数的证明。参数化分母非零、分段边界及变换可逆性同样需要认证。

在项目保存的真实完整输入上，转换后结果须与直接定义保持同一精确对象。有限范围结论可以用穷尽检查覆盖该范围；任何参数化的转换恒等式须依靠其代数、归纳和条件证明。程序拟合出的递推在完成该证书之前只作为候选。

基准使用原报告实际保存的 $J=40,y=512$、目标宽度 $1/500$、$\Delta=1/8192$ 的四个原生区间，并接入原有低层边界核验。必须保留原实现的44位盒宽费用、96位指数坐标费用、帽权误差和前缀内部区间宽度；符号变换没有证明消除哪项，就不得删去该项。请求宽度小于固定盒宽费用时，沿用原模块明确失败语义，不能让候选生成或细化无限循环。

成本对比须包括完整源到2592、普通素数377个、实际前缀及外层标签构造；报告已记载的648个内部位置、21,120次整数系数更新与2,416位归一化整数是既有基线，不得作为新适配器的新增提速。新旧区间端点若因合法求值顺序不同而改变，应证明两者包围同一目标，并据实比较宽度，不能把数值端点字节相同设为数学等价的唯一条件。

若原算术权不满足适用类，应交付已完成的核转换和仍显式存在的残项，说明它能用于哪些计算；这可以是有效的有限工具成果。若某一输入完全不适用，则给出准确的失败条件或表达障碍，不以“软件没找到”推出数学上不存在转换。

### 依赖与边界

依赖原生两盒实现、完整输入、冻结前驱与精确系数运算。已核来源为工具报告 [E6] Euler2AI、[E7] ramanujantools 和 [E8] HolonomicFunctions。它们提供候选与成熟运算结构；任何新增恒等式的适用域由本任务自己的证书确定。适配器可以不用调用大型外部软件完成有限证书；成功不以某个品牌工具必须被运行作为条件。

---
