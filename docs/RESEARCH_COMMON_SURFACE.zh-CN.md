# Enterprise Math / 进取数论共享研究面

状态：`ACTIVE / REQUIRED PREFLIGHT`  
生效：2026-08-09

目的：让每条研究路线共享一份紧凑的可复用数学、canonical executable/formal 资产、负向边界、活跃接口警报与实时路由。本文件是路由器，不替代精确定理文档或证明。

- [研究进度图：证据、未完前沿与下一步](RESEARCH_PROGRESS_MAP.zh-CN.md) — 由 `tools/render_research_progress_map.py` 生成。

## 1. 强制预检

开展实质性的 L1/L2/L3 研究前：

1. 阅读本文件与 `research_common_surface.json`；
2. 阅读 `docs/RESEARCH_SCHEDULING_PROTOCOL.*`、`research_runtime_policy_v2.json` 与实时 Dispatch Board Issue #240；
3. 阅读 `docs/RESEARCH_OWNER_ISOLATION.*`；
4. 阅读 `docs/PROBLEM_STATUS.*` 及相关 canonical theorem/result 文档；
5. 阅读 Research Relay Issue #82 中最新且相关的条目；
6. 在另起平行 theorem/tool 前检查重叠 Python/tests 与 root-imported Lean modules；
7. 若工作触及底层接口，阅读 `docs/FOUNDATION_STEWARD_PROTOCOL.*` 与 Foundation Problem Set Issue #164 中相关 `FQ-*`。

采用选择性读取。当前 branch 中没有，不等于整个项目没有。

## 2. 状态纪律

必须区分：

- `CANONICAL_MAIN`：在声明 scope 内已证明并进入 `main`；
- `LEAN_CHECKED_MAIN`：canonical 且实际被 root warning-fatal Lean build 覆盖；
- `LEAN_CHECKED_WIP`：冻结 branch/owner statement 已通过其声明的 warnings-fatal Lean gate，但尚未进入 canonical `main`，也不能标为 `LEAN_CHECKED_MAIN`；
- `PROVED_WIP_RELAY`：branch 已证明并带 provenance，但尚未 canonical；
- `EXECUTABLE_CHECKED`：精确 executable/finite validation，不等于单独证明；
- `COUNTEREXAMPLE / NEGATIVE_BOUNDARY`：可复用失败/不可能性结果；
- `CONJECTURAL`：研究目标。

source/test module 进入 `main` 不会自动把其所有数学或物理解释升级成 theorem。Scheduler claim/lease 只协调工作，不认证真值。

## 3. Canonical 知识通道

- `docs/THEOREMS.*`：原始 core 紧凑 theorem catalogue；
- `docs/PROBLEM_STATUS.*`：编号问题权威 router；
- canonical `docs/Pxxx_*.{en,zh-CN}.md`：现代 theorem 的精确陈述与假设；
- `EnterpriseMath.lean` 及其 import 的 `EnterpriseMath/**.lean`：root Lean-checked 子集；
- `research_common_surface.json`：机器可读 theorem/tool/formalization router；
- Research Relay Issue #82：跨路线 WIP、负向边界与 canonical consumption 通知；
- Foundation Problem Set Issue #164：已验证但尚未解决的底层问题；
- `research_runtime_policy_v2.json` + Issue #240：仅用于 dispatch/lease/handoff。

## 4. 共享数学归属面

### A0 — primitive discrete state algebra

整数根/坍缩、basin/gap 坐标、quotient/remainder、scale lattice、signed state、typed descent、adjoint、commutation 与 fixed points。主要入口为 P001–P009 与 `docs/THEOREMS.*`。

Canonical 约定：

- `N = N_0 = {0,1,2,...}`；
- 正整数为 `N_{>0}`；
- 非平凡 primitive root/collapse 使用 `p >= 2`；
- 正指数代数使用 `p >= 1`，且 `R_1 = C_1 = id`。

### A1 — 确定性动力学与 functional kernels

History merge、fibers/kernel multiplicity、collision spectra、coalescence 与 stabilization。规范时间为：

`F_0=id`，`F_{t+1}=T_t o F_t`，因此对 `t>=1` 有 `F_t=T_{t-1} o ... o T_0`。

FQ-004 已 canonicalize 通用 functional 层。对确定性 `f:X->Y`，

`x ~_f y iff f(x)=f(y)`，且 `ker(f) subseteq ker(g o f)`。

State Pair 只是普通 `X x X`，不是新原语。

### A2 — observation 与 future-compatible quotient

Observation kernels、factorization、declared future signatures、predictive closure、operation-family compatibility、minimal repair 与 task-relative precision。P018/P023/P024 是主要 owner/consumer。

对声明的确定性未来语言 `W`，把所需输出打包为 `Sigma_W:X->S_W`；该语言下的 future-safe equality 是 `ker(Sigma_W)`。若当前 observation `O` 已包含在 signature 中，则

`精确相等 subseteq ker(Sigma_W) subseteq ker(O)`。

Difference/defect/critical-grid 或其他压缩坐标，只有在所需当前/未来输出能够通过它 factorize 后，才可替代状态信息。

#### P023 合法性敏感的部分操作商 — `CANONICAL_MAIN + EXECUTABLE_CHECKED / NOT LEAN-CHECKED`

FQ-006 把 declared-future 接口从全定义确定性操作扩展到有限确定性部分操作

`F_a : D_a -> X`。

只有当两个状态对每个声明生成元都具有相同的 **enabledness/定义域成员关系**，并且动作可执行时其目标落入同一 quotient class，quotient class 才可以把它们合并。迭代 signature

`q_(t+1)(x) = (q_t(x), (enabled_a(x), next_class_a(x))_a)`

会单调细化初始 observation，在有限 `X` 上稳定，并得到与整个部分操作族兼容的最粗细化。深度 `t` 的 partition 恰好等于所有长度不超过 `t` 的声明动作词之合法性敏感 observation signature 相等关系；由于所有前缀也都属于这些动作词，prefix legality 同时被保留。

若所有 `D_a=X`，该构造在 partition-label 重命名意义下精确退化为现有 P023 全操作族闭包。

Canonical 资产：

- `docs/P023_PARTIAL_OPERATION_QUOTIENT_SUPPLEMENT_08.en.md`
- `docs/P023_PARTIAL_OPERATION_QUOTIENT_SUPPLEMENT_08.zh-CN.md`
- `src/enterprise_math/partial_operation_quotient.py`
- `tests/test_partial_operation_quotient.py`

只有在显式区分且 absorbing 时，吸收态 `UNDEFINED` sink 才可作为**验证表示**。它不是新的 Enterprise Math world state；未区分的 sink 会错误合并 enabled 与 disabled behavior。Partial transition systems、automata/behavioral equivalence、sink totalization 与有限 partition refinement 均属于前人数学；这里不提出一般原创性主张。

#### A2 safe-operation algebra / 自然操作谱 — `EXECUTABLE_CHECKED + PROVED_WIP DOC / NOT LEAN-CHECKED`

已验证 source generation：PR #317 / head `166a72590a3acf55da9f9a7aa717afc71bb7023f`；current-main publication vehicle：PR #390。

对一个 quotient `q`，不限制 operation language 时全部安全 finitary operations 是经典的等价关系 polymorphisms `Pol(ker q)`。给定一个已声明的 ambient / natural operation family `A`，定义 surviving natural spectrum

`Spec_A(q) = A intersect Pol(ker q)`。

这个 spectrum 是**派生接口**，不是 quotient selector。仅凭 operation family 一般不能唯一选出一个 quotient。在已有 P023/FQ-004 架构中，declared future/context language 与 required observation 先确定 operational future-safe quotient；然后 `Spec_A(q)` 才说明哪些已声明 natural operations 能在该 quotient 上继续合法运行。

已验证的 P008 specialization 给出 exact executable evidence：受限 natural language 可能只保留 safe-translation capacity 这类较粗 invariant，而不足以重建整个 quotient；完整 concrete safe unary monoid 则可以重建非退化 quotient kernel。Successor/addition/multiplication 以及 linear/nonlinear polynomial-operation rigidity 结果继续保持 A2 文档中声明的 proof status；进入共享面不等于 Lean proof，也不自动升级全部 theorem prose。

共享资产：

- `src/enterprise_math/safe_operation_algebra.py`
- `tests/test_safe_operation_algebra.py`
- `docs/A2_SAFE_OPERATION_ALGEBRA.en.md`
- `docs/A2_SAFE_OPERATION_ALGEBRA.zh-CN.md`
- `docs/A2_SAFE_OPERATION_ALGEBRA_SUPPLEMENT_01.en.md`
- `docs/A2_SAFE_OPERATION_ALGEBRA_SUPPLEMENT_01.zh-CN.md`

分层边界：

`declared future/context language -> future-safe quotient -> surviving natural operation spectrum`。

只有在另有 theorem 给出这种坐标时，scalar precision/scale 才可以概括其中一部分结构；它不能替代 quotient 与 declared future-operation structure。Partition-preserving transformation semigroups、`Pol(theta)`、congruences、quotient algebras、clones 与通用 partition refinement 均属于前人数学。

#### P018↔P023 有界 quotient-root action basis — `LEAN_CHECKED_MAIN`

PR #249 / `main@c9b39069917c32b8a02a1bbdf6297ca5e43c9438`。

对 `O_a(q)=R_r(floor(q/a))` 在精确状态 `0,...,N` 上，一个正 action set 分离全部精确状态，当且仅当它包含全部 `b<=N` 的正 `r`-power-free 整数；这些 actions 因而构成按包含关系唯一的最小 separating set。局域规律为

`O_a(q-1) != O_a(q) iff q=a*t^r`

其中 `t` 为正整数。

Canonical 资产：

- `EnterpriseMath/Quotient/RootAdjacentBoundary.lean`
- `EnterpriseMath/Quotient/PowerFreeActionBasis.lean`
- `src/enterprise_math/p018_p023_power_free_action_basis.py`
- `tests/test_p018_p023_power_free_action_basis.py`
- `docs/PRIOR_ART_P018_P023_POWER_FREE_ACTION_BASIS.en.md`
- `docs/PRIOR_ART_P018_P023_POWER_FREE_ACTION_BASIS.zh-CN.md`
- 独立 source/lineage sidecars。

边界：power-free arithmetic 与通用 distinguishing/Test-Cover/minimal-language machinery 属于前人数学；精确 packaging 的历史新颖性仍未验证。**future-safe state precision 与最小 future-action-language complexity 是不同资源。**

#### P018 centered-prime-radius 层 — `CANONICAL_MAIN + EXECUTABLE_CHECKED`

PR #270 / `main@b48019603c3c39332be97a5769e811f33d884296`。

资产：

- `src/enterprise_math/centered_prime_radius.py`
- `tests/test_centered_prime_radius.py`

这是已经建立的 P018 Stage-8 near-diagonal factor-proof slack 的 elementary centered-coordinate 重写。在其明确的 left-prime 与 size-range 假设下，相关最小正对称 prime radius 等于 `proof_slack+1`，shell state 可由平方差定位。它**不**声称每个中心都存在对称素数对，也不证明 Goldbach 类命题。

### A3 — structured relation-state algebra

核心对象为 `Z_ij=m_j*c_i-m_i*c_j`，并包含 partition quotient/kernel、relation scale/rank 与 refinement structure。

Canonical executable core：

- `src/enterprise_math/weighted_relation_field.py`
- `src/enterprise_math/relation_lattice.py`
- `src/enterprise_math/relation_scale.py`

这些是可复用 executable specifications。更广的历史 A3 theorem claim 保持其真实 WIP/canonical 状态。除非存在显式 reduction theorem，A3 不等同于普通 functional-kernel membership。

### A4 — admissible support / correspondence algebra

有限多值 relation、composition/converse、common-target structure、split-completeness、MAY/MUST support 与 witness/group spectra。

Canonical executable core：

- `src/enterprise_math/admissible_support.py`
- `src/enterprise_math/relational_spectrum.py`
- `src/enterprise_math/a3_a4_support_bridge.py`（首个 A3→A4 executable bridge slice）。

A4 multivalued correspondence 不能被悄悄等同于一个确定性 functional kernel，也不能等同于一个部分确定性操作族。

#### R023 Branch-Recoalescence Collapse Boolean-support 语义核 — `CANONICAL_MAIN + LEAN_CHECKED_MAIN`

冻结 R023 来源：Draft PR #498、final owner head `0b72b9e549e1469567764fbe89f9f2baa8b55453`、semantic Lean candidate `6eea57de1d30d6c2fe983121f6e209286a5c9895`。R023I exact replay 以 WIP 形式于 `main@4cf6ddde1473bd289fd838522f263da2e9b027c8` 进入主线。历史 run `31484436882` 并未从 root import 本模块，因此不构成该模块的 compiler-coverage evidence。第一条真正 load-bearing 的 root-covered gate 是 PR #505 merge ref `f7a694a076d5a7366db4b594d11a860b62c28493`、Lean run `31504621268`、job `93822939775`：`lake build --wfail -KCI EnterpriseMath` 实际编译 `EnterpriseMath.Relation.BranchRecoalescence` 并以 `3027 jobs` 全部成功结束。proof-script-only repair 已作为 `main@2b3b6f1258c687890248c6c1f9198bf4a00fb834` 合并；theorem statement 与 assumption 均未改变。

共享 formal 资产：

- `EnterpriseMath/Relation/BranchRecoalescence.lean`

暴露的 theorem family 严格限于：

- `NO_RESURRECTION`：若精确 pointwise target 只能从 complete runtime encoding 恢复，则 target 必须 factor through 该 encoding；已删除的 point distinction 不能靠后续 branching 复活。
- `ONE_STEP_COARSEST`：`(q(x), successor-support(x))` 自身充分；任何能恢复这两部分的 classifier 都会 refine/factor onto 该 key；唯一性是 kernel/partition 在 relabeling 意义下的唯一，而不是 classifier codomain 的字面唯一。
- `SUPPORT_BRANCH_INVARIANT`：exact branch denotation、support-preserving split、relational direct image 与 literal exact-union recoalescence 对每个有限 word 都保持精确 reachable fine `Set X`，因此保持所有 set-valued final observation。
- `FORGETFUL_RECOALESCENCE_IFF`：forgetful replacement 的安全性恰好相对于 declared remaining language / observable support signature 判定。

同一共享面登记三个负向边界：

- `threeState_oneStep_exact` 与 `threeState_composition_spurious_q1` 给出冻结的一生成元/full-starting-fibre witness：naive existential quotient 在该起点一步精确，但重复 coarse composition 会引入伪 coarse state；“三状态最小”只保留为 R021 声明搜索类内的有界穷举结论，不升级为全局 Lean minimality theorem。
- `middleIncidence_exact_empty` 与 `middleIncidence_coarse_spurious` 表明忘记 middle witness identity/correlation 后，非空/coarse middle marginal 可产生伪复合。
- `sameCurrentCoarse_notSuffixSafe` 表明仅 current coarse equality 不推出 suffix safety。

分层边界：

`pointwise future-safe factorization baseline -> relational/result-support execution layer -> representation/resource choices`。

该 Boolean support carrier 不保持 multiplicity、provenance、probability/weights 或 signed/amplitude cancellation。R021 representation Pareto/branch-budget 与 R022 HashClash tooling 不进入本共享 theorem surface。

### A5 — intrinsic discrete geometry

P012 给出**连通无向简单图**上的普通 metric 基础。P022 仍为 `OPEN / ACTIVE RESEARCH`；canonical executable geometry 不代表整个 program 已解决。

Canonical P022 families：

- `src/enterprise_math/lattice_geometry.py` + `tests/test_lattice_geometry.py`：精确 `A_p`/root-lattice graph distance、quadratic separation、radial collapse、shell/ball counts 与 distance-carry probes；
- PR #262 / `main@fc81a15a0fc7a76d1d2b44e7d9a41b699863ef22`：
  - `src/enterprise_math/p022_geodesic_multiplicity.py`
  - `tests/test_p022_geodesic_multiplicity.py`
  - `src/enterprise_math/p022_hcp_geometry.py`
  - `tests/test_p022_hcp_geometry.py`
- PR #288 / `main@aec7f625e48eb8f93ba701ba57686a9e225efd17`：
  - `src/enterprise_math/p022_barlow_stacking.py`
  - `tests/test_p022_barlow_stacking.py`；
- PR #292 / `main@04a3baa2f47981a752e4fbaa50c9166a06690d36`：
  - `src/enterprise_math/p022_barlow_precision.py`
  - `tests/test_p022_barlow_precision.py`；
- PR #296 / 当前 L4：
  - `src/enterprise_math/p022_barlow_growth.py`
  - `tests/test_p022_barlow_growth.py`。

PR #262 给出 `A_p` 与 simple-cubic geometry 的精确有限/组合 geodesic-multiplicity observable，以及整数坐标 ABAB HCP contact graph：degree 12、精确 graph distance/shells，并以独立算法交叉检查 shortest-path counts。通用非负 witness-count/correspondence algebra 属于 A4/A2；P022 拥有 geometry specialization。这里没有偷偷引入浮点 Euclidean sphere-center 模型。

PR #288 把 close-packed executable 层推广到 periodic Barlow stacking：periodic contact graph、精确 graph distance/geodesic multiplicity、FCC/HCP reconstruction，以及针对声明的 root-to-target-layer distance/geodesic-count query 的**累计 interface-sign-count**压缩。

PR #292 加入对应的 task-relative precision 边界。对一个选定 target layer，`(abs(k), delta_k)` 可精确恢复两类 effective interface-sign counts，从而恢复声明的 root-to-layer distance/geodesic-count language 所需的 vertical witness polynomial；同一 imbalance 也可由该 polynomial 的一阶矩恢复。这不是 whole-history sufficiency：完整 prefix-imbalance trajectory 严格更丰富，并可重建 literal stacking word。

PR #296 在上述精确 precision normal form 上加入 periodic-growth 层。对长度为 `L`、period drift 为 `D` 的周期 sign pattern，executable layer 从 prefix imbalance 给出精确 shell-total geodesic formulas，并由

`(lambda - 2)^(2L) = 2^(L+|D|)`

给出精确正增长常数，同时构造按 period blocks 得到的 universal eventual C-finite annihilator/recurrence class。该 annihilator 可能不是 minimal。因而，相同 period length 与相同 absolute drift 会强制相同的 class-level growth equation 和 universal recurrence space，但**不**强制相同有限 shell-total sequence 或 phase：有限周期 cancellation 仍可不同。Coordination-observable 与 observation-history theory 仍在本次 promotion 之外。

**Canonical A5 graph-distance API — FQ-20260809-005：**稳定的 `geometry.graph_distance` 是 P012 theorem-facing 的最短步数 API，要求 adjacency 闭合、对称且无自环；`directed_graph_distance` 保留字面 outgoing-adjacency 最短游走语义，不附加 ordinary-metric symmetry 主张。二者在 P012-valid 输入上一致；非连通无向简单图保留分量内有限 metric，跨分量有限距离查询显式拒绝。Research PR #431 已由 Issue #164 comment 5242447403 通过 Steward 验证，并经 PR #436 / main@3a40fe680e7aad4bc458540483c3c753e15f2cc4 完成源码 canonicalization。

### P021 — causal-boundary specialization

Canonical executable core：

- `src/enterprise_math/causal_boundary.py`
- `tests/test_causal_boundary.py`

它复用 P018 observation/refinement machinery，并拥有有限图 + 整数 expansion causal-boundary 特化。更广的 causal focusing、witness/direction composition 与物理解释继续开放。

## 5. 共享 E001 application 工具与边界

### 有限 material-impulse world

Canonical executable family：

- `src/enterprise_math/material_impulse_accounting.py`
- `src/enterprise_math/material_impulse_world_1d.py`
- `src/enterprise_math/material_impulse_tick_order.py`
- `src/enterprise_math/material_impulse_wall_world_1d.py`
- 对应四个 regression 文件。

可复用于 retained-detail impulse accounting、momentum drift、tick-order comparison 与 wall-world tests。它不是通用 mechanics/material theorem；尤其 `OUTWARD` momentum 不自动等于物理 `REBOUND`。

### 精确 measured-polyline refinement

PR #264 canonical 资产：

- `src/enterprise_math/material_measurement_area_refinement.py`
- `src/enterprise_math/material_measurement_refinement_variation.py`
- `tests/test_material_measurement_area_refinement.py`
- `tests/test_material_measurement_refinement_variation.py`

这些工具精确量化向已声明整数 stress-strain polyline 加入**新真实测量点**时发生的变化；它们不插值缺失样本，也不恢复未知连续 constitutive curve。

### Residual result-conservation slice

PR #274 / `main@12500185f4c222ae49816e7b844e36a82e3ac8fe` 已 canonicalize：

- `src/enterprise_math/material_alias_stability.py` + `tests/test_material_alias_stability.py`：有限永久 response/anisotropy alias horizon；horizon 前 visibility 可非单调；
- `src/enterprise_math/material_boundary_shell_growth.py` + `tests/test_material_boundary_shell_growth.py`：固定深度 `K` 时，`R_{n,K}(d)=d^n-(d-K)^n` 的精确离散次数为 `n-1`，而完整 coarse box 为 `n` 次；
- `src/enterprise_math/material_phase_saturation.py` + `tests/test_material_phase_saturation.py`：endpoint-clearance sum `C>=2d-1` 后 interaction phases 饱和为 `2(d-1)`，新增 displacement 只增加 transmission phases；
- `src/enterprise_math/material_layered_kinematics.py` + `tests/test_material_layered_kinematics.py`：**COMPARATOR-NEGATIVE**——即使 undeformed rational product 交换，两层 staged finite projection 的顺序结果也最多可差一个 returned-budget quantum。

这些都是有限整数/application result，不是 probability law、hidden continuum、laminate constitutive law 或通用 material physics。

## 6. 高价值负向边界

所有路线必须知道：

- 精确状态相等、当前观测相等与声明 future-safe 相等不同，除非假设证明它们重合；
- 压缩坐标在没有 factorization/sufficiency 时不是动力学完备状态；
- future-safe state precision != 最小 future-action-language complexity；
- surviving natural operation spectrum 由 quotient 与 declared ambient operation family 共同派生，不能反过来唯一选择 quotient；
- scalar precision/scale 不能替代 future-safe quotient 与 declared future-operation structure；
- 对声明的部分 action language，disabledness/定义域成员关系本身就是未来行为，不能被悄悄解释成 identity；
- absorbing `UNDEFINED` sink 只有在显式区分且 absorbing 时才是等价验证表示；它不是新的 ontic state；
- coarse equality/support/cardinality 不保证后续 composition 或 witness identity；
- A3 signed relation data 在 quotient 时可能 cancellation；
- geometry-only collision/contact fact 可能不足以确定唯一 response；
- 对一种 future language 安全的 quotient，对更丰富语言可能失效；
- 普通 metric claim 必须满足 P012 graph hypotheses；
- 相同 periodic Barlow `(L,|D|)` growth/recurrence class 不决定有限 shell-total sequence 或 phase；
- finite measured-polyline refinement 不会揭示未测量 continuum；
- engineering code 进入 `main` 不会自动成为通用物理定律；
- Git ancestry/同名文件不证明新数学或 semantic absorption；
- function kernels、Galois connections、semigroups、partial transition systems、automata distinguishability、equivalence polymorphisms/clones、Test Cover、power-free arithmetic、numerical semigroups、partition refinement 等均属于 prior art。

## 7. Root Lean import index

`EnterpriseMath.lean` 是 canonical root build。机器索引必须与下列 imports 精确一致：

- `EnterpriseMath/Arithmetic/CollapseCommutation.lean`
- `EnterpriseMath/Arithmetic/CollapseGap.lean`
- `EnterpriseMath/Arithmetic/IntegerRoot.lean`
- `EnterpriseMath/Arithmetic/RootMultiplicativity.lean`
- `EnterpriseMath/CellAddress/Contract.lean`
- `EnterpriseMath/Dynamics/HistoryMerge.lean`
- `EnterpriseMath/Order/ReductiveCompositionStabilization.lean`
- `EnterpriseMath/Order/WellFoundedStabilization.lean`
- `EnterpriseMath/Precision/Carry.lean`
- `EnterpriseMath/Precision/CompositionSafeCollapse.lean`
- `EnterpriseMath/Precision/PowerBRCTrichotomy.lean`
- `EnterpriseMath/Precision/QuotientBasin.lean`
- `EnterpriseMath/Precision/QuotientCoalescence.lean`
- `EnterpriseMath/PrimeFusion.lean`
- `EnterpriseMath/Quotient/OperationCongruence.lean`
- `EnterpriseMath/Quotient/PowerFreeActionBasis.lean`
- `EnterpriseMath/Quotient/RootAdjacentBoundary.lean`
- `EnterpriseMath/Quotient/RootFutureClosure.lean`
- `EnterpriseMath/Relation/BranchRecoalescence.lean`
- `EnterpriseMath/Scale/Compatibility.lean`
- `EnterpriseMath/State/CriticalGrid.lean`

只有实际被这些模块覆盖的 statement 才能标记 `LEAN_CHECKED_MAIN`。

## 8. Repository operational tools

每个 `tools/*.py` 必须恰有一个 machine/human 归属面：Common Surface、Toolbox 或 Runtime。以下 repository tools 归 Common Surface：

- `tools/apply_coordinate_address_contract.py`
- `tools/audit_branch_lifecycle.py`
- `tools/build_em_foundation_startup.py`
- `tools/check_bilingual_pairs.py`
- `tools/check_coordinate_regressions.py`
- `tools/check_exact_arithmetic_policy.py`
- `tools/check_references.py`
- `tools/check_research_common_surface.py`
- `tools/research_fair_selection.py` — canonical 调度的只读加权机会计账，不授予执行权限。
- `tools/heartbeat_world_library.py`
- `tools/research_identity.py`
- `tools/research_taskbook.py`
- `tools/validate_cell_address.py`

Toolbox 工具登记在 `enterprise_toolbox_registry.json` 与 `docs/ENTERPRISE_TOOLBOX_REGISTRY.md`；Runtime 工具登记在 `research_runtime_state_machine.json` 与 `docs/RESEARCH_RUNTIME_STATE_MACHINE.md`。依照 `control_plane/current_control_authority.json`，实时调度入口是 `research_control_dispatch.py`；`tools/research_dispatch.py` 负责 fresh task selection，`tools/research_runtime_reducer.py` 归约已认证事件。后两者保持 Runtime 归属，不在 Common Surface 工具索引重复登记。

`tools/check_research_common_surface.py` 只做机械检查：registered path 存在性、root-Lean imports 精确一致、repository-tool membership 精确一致、active-FQ 集合一致、active-alert 有效性。它不证明数学，也不判断语义复用价值。

从仓库根目录运行该检查时，使用既有规范运行时 bootstrap，与生产引用完整性路径及回归测试保持一致：

```sh
python -c 'from control_plane import research_control_bootstrap as b; b.install(); from tools import check_research_common_surface as c; raise SystemExit(c.main())'
```

这只选择既有故障隔离后的可操作视图，不接受历史隔离记录，也不修改检查器代码。

`tests/` 支持 regression/counterexample；`experiments/` 支持 bounded pressure tests。二者都不会自动把 claim 升成 `PROVED`。

## 9. 传播与 canonical-promotion contract

可复用结果出现时：

1. Relay 时记录 source、最弱假设、relation class、owner，并给出 `INFORM`、`CONSUME`、`TEST` 或 `HARD_DEPENDENCY`；
2. 除非存在完整 `HARD_BLOCK`，研究保持并行；
3. canonical L4 promotion 时更新 `docs/RESEARCH_COMMON_SURFACE.*` 与 `research_common_surface.json`，或明确说明 shared-surface delta 为 `N/A`；
4. 登记可复用 executable-family paths；
5. `EnterpriseMath.lean` root import 与 `tools/*.py` membership 变化必须在同一 PR 同步 machine/human exact indexes；
6. 只做一次 current-main final combination gate；验证期间 `main` 的无关推进不生成新 replay generation。

`tools/check_research_common_surface.py` 强制其中可机械判定的部分；语义 scope 仍由 steward/reviewer 判断。

## 10. Foundation stewardship

FQ-001 至 FQ-006 已 canonicalized。FQ-007 在本次传播通过门槛并进入源仓库 `main` 后，按下述否定答案与精确模型类分离边界关闭。这两个机器路由中登记的 active-question 列表随后为空；这不关闭其他 Foundation 问题、研究或治理任务。

FQ-006 在不改变 FQ-004 actual-state / observation / future-safe 分层的前提下，为 P023 增加合法性敏感的部分确定性未来语言；它也不把 A4 multivalued correspondence 压缩成 partial function model。

FQ-007 保留研究 owner `research/r004-causal-identifiability-v1` 及已关闭的 `RS-R004-CAUSAL-IDENTIFIABILITY` / `TP2-4E4385E37C8AD66B83A0` 作为来源，不重新派发研究。T01–T03/C01 原始成果已在 `b7f0260be9a5e665e63daf3b43fec4bd0947088b` 入库；[R004 补充文档](R004_CAUSAL_IDENTIFIABILITY_NO_GO_01.zh-CN.md) 保持其自身证据与证明状态。本次传播消费既有 Steward [核验](https://github.com/awdawmip/enterprise-math/issues/164#issuecomment-5242406428)、[精化](https://github.com/awdawmip/enterprise-math/issues/164#issuecomment-5242646586)及[关闭建议](https://github.com/awdawmip/enterprise-math/issues/164#issuecomment-5242954869)，是 Driver 对该裁定的集成，不是新的 Steward 裁定，也不重放过期 PR #444 的登记表。

对每个固定有限时域，已核验的 relation/support 与 total-rational-kernel 构造（包括确定性 visible-history-adaptive policy）在明确的隐藏扩展假设下具有匹配的事前 counterfactual-master completion。对这些 completion 封闭保证不可辨识；仅增加有限分支、随机性或干预语法不能认证在线生成。该结论不声称存在一个跨所有时域的固定有限 latent carrier，也不否定一切因果 primitive。

给定完整且已声明的有限时域签名 `Sigma_H`、独立规定的可接受模型类 `A`、模型载体中的预采样子类 `P` 以及目标 `m in A`，模型类层面的精确可辨识条件为 `[m]_(ker Sigma_H) intersect A intersect P = empty`，等价于 `q_H(m) notin q_H(A intersect P)`，其中 `q_H` 是 `Sigma_H` 诱导的商映射。latent-extension nonclosure 是逃出既有 completion 障碍的必要条件，但本身不充分：同一纤维内仍可能保留其他可接受的预采样代表。

完整语言分离表达的是 `forall p in A intersect P exists e in the declared experiment language`，不能自动换成 `exists e in that language forall p in A intersect P`。一次返回整个签名的有限实验组必须由操作语言明确允许。kernel/fiber 命题属于既有数学；后续 certificate、rank 与 capacity 结果保持各自的维护或晋升状态。

没有额外独立选择原则时，Foundation 不选择唯一最弱物理公理。本次不采纳 Bell locality、measurement independence、容量界、common-cause 限制或 factorization law。未来应用须声明自身的 admissibility law，并在对应模型中证明纤维排除；这不重新开启已经完成的一般有限操作语法搜索。历史 R004 PR #302 继续仅作为 evidence/provenance。

A2 safe-operation packet 被 steward 分类为 direct-maintenance candidate 而不是新 FQ：future/context language 与 observation 在逻辑上先于 operational future-safe quotient，`Spec_A(q)` 则是派生的 surviving-operation spectrum。其 P008 rigidity theorem prose 在单独升级前继续保持自身声明的 proof status。

Steward 直接修机械漂移，但不替研究员选择尚未解决的研究答案。FQ 回报必须先经 steward 验证，才能 canonicalize。
