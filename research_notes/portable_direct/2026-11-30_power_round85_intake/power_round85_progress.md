# POWER Round85：固定提交进展审核

审阅日期：2026-11-30。审阅对象固定为 [2937bc216e6ade1645d9581d783b8b1e51587604](https://github.com/awdawmip/power/commit/2937bc216e6ade1645d9581d783b8b1e51587604)，即 Round85 / doc171；该提交时间为 2026-11-29 17:38:57 UTC（北京时间 2026-11-30 01:38:57）。本报告不自动代表此后仓库的最新状态。

本次以已提交的原始 JSON、实际 solver 和实验脚本为依据，做静态审核及一个小型 CF 原函数复算；没有重跑耗时因数分解。结论区分有限实例、额外结构输入、预算和算法收益，不把控制面状态当作科学结果。

## 1. 结论

POWER 在 R81–85 有实际的数学与实现进展：联合 frustum 约束已经进入真实搜索，随后又加入仿射子格、ramified 同余、各向异性尺度和 Möbius 区间收缩。第一任务不能继续按 R79 的“cuts 仍在求解器之外”判断。

裸 N 的已提交成功记录达到 192 位，但 R85 的这个成功实例在 R84 已经成功，且 R85 的成功路径没有执行 D30 轨迹或 NTT/BLS packet。R85 新增的 196 位固定实例探测没有在相应预算内成功。另一方面，R85 的“256 位成功”属于带精确因子关系的六模数联合实例，不能与 256 位裸 N 混同。

当前值得保留的具体未完点是：成功见证、穷尽证书与候选计数尚未完全分清。另发现新的 CF 分母错位；旧常数 32 shortcut 已从最新实验所用指标函数中移除，不应继续把旧问题作为当前缺陷。

## 2. 裸 N：实际位宽、样本和成功路径

以下使用 R85 原始 JSON 的 actual_n_bits，而非标题推断位宽。

| 模数实际位宽 | R85 成功数 / 记录数 | 解释 |
|---|---:|---|
| 180 | 1 / 3 | 三个固定实例，各自运行至对应预算 |
| 184 | 0 / 1 | heavy 实例预算内未解出 |
| 192 | 1 / 3 | 一个成功、两个预算内未解出 |
| 196 | 0 / 1 | 本轮该固定实例探测未解出 |
| 256 | 0 / 5 | fast 阴性对照均未解出 |

这些记录混合 standard / heavy、完整 pipeline / 直接 solver；不宜把它们合并成统一成功率，也不能由预算内失败断言不存在算法。

### 2.1 192 位成功属旧实例复现

固定 seed 为 r84-bench-192-0：

| 轮次 | 结果 | 时间 | 路径 |
|---|---|---:|---|
| R84 | 成功 | 27.1012 秒 | S4_CXV_K97:BATCH_SW_2ADIC_SPLIT |
| R85 | 成功 | 30.038121 秒 | CXVI_K97:BATCH_SW_2ADIC_SPLIT |

R85 成功记录中，D30、D12、D10、D6 trajectories 均为 0，packets 为 0；stage1_curves_evaluated 为 12。所以这是有效的 192 位因数分解见证，但不能用作 D30 或新卷积实现扩大裸 N 边界的证据。

同轮也存在反向变化：r84-unit-180-0 在 R84 standard 成功（324.43079 秒），在 R85 standard 失败（266.45304 秒）。曲线组合和预算已变化，现有数据不足以把它定性为纯数学退步；也不足以宣称每轮单调增强。

### 2.2 输入确实是裸 N

R85 实验脚本先生成已知素因子的样本，然后仅向 pipeline 传入 n 和 budget_tier，或直接调用以 n、budget_tier 为参数的 solver。已知 p、q 用于生成、指标计算和返回结果核验，未作为裸 N 求解输入传入。

因此成功等式可以承认。关于“困难度”与泛化性能，则仍需服从有限样本、特定生成分布和预算的限制；CF 指标的错误见第 6 节。

### 2.3 R80–85 的有限实例演进

- R80 在既有 14 例上的总成功数与 R79 同为 6；新 192 位探测为 0 / 2。
- R81 救回了一个既有 184 位实例 r80-bench-184-0，另有固定样本上的进展；新 192 位探测仍为 0 / 2。
- R82 有新 184 位成功记录，也有 172、176 位成功。
- R83 有新的 178、184 位成功记录，所列 192 位实例未成功。
- R84 有新的 186、192 位成功记录。
- R85 的独立新增重点是 D30 结构、计算加速及 frustum 收缩，未新增更高位的裸 N 成功记录。

这是一条有限实例证据链，不是对所有同位宽整数的覆盖定理。

## 3. R85 的数学与算法新增

### 3.1 D30 的结构收益

Dickson 复合恒等式为

\[
D_{30}(x,a)=D_5(D_6(x,a),a^6).
\]

当 a 为 ±1 时，a 的六次方为 1，而 D5 是奇多项式，所以 D6 的相等 / 相反碰撞被保留。额外因子 5 的群结构提供了进一步捕获的途径；这是可明确辨认的代数新增。

原始有限谱实验中，在基准 B2 之外的 9,107 个测试素数上：

| 参数 / 组合 | 捕获数 |
|---|---:|
| D6，a=-1 | 1,357 |
| D12，a=-1 | 1,842 |
| D12，a=-2 | 1,918 |
| D30，a=-1 | 2,639 |
| D30，a=+1 | 2,655 |
| D30，a=0 | 2,300 |
| D30，a=±1 并集 | 4,129 |
| D30，a=-1,0,+1 并集 | 5,051 |

这是有限谱覆盖，不是对某个扩大后的 B2 区间全覆盖。部分 JSON / 文档百分数以基准区内的 1,977 个素数为分母，不能读成相对 D6 的增长率。例如 2,639 / 1,357 约为 1.945。

“golden rescue 3 / 3”是三个构造的 96 位、带特定群阶条件的实例；D10 和 D30 都是 3 / 3。它不能直接代表一般裸 N 的成功率，也不是 D30 独占的收益。

### 3.2 计算加速与归因

已提交的对照中，一个 2,880 次多项式乘法案例从约 190.51 毫秒降至 63.41 毫秒，约 3.0 倍；一个 packet 案例从约 3,065.92 毫秒降至 2,053.43 毫秒，约 1.49 倍，均报告等值核验无差异。

这些局部计算收益可以独立承认。实际整条因数分解的收益仍受曲线生成、stage1、轨迹组合和预算影响，不能以没有使用这些模块的 192 位成功来归因。

文档中的 Dickman 概率估算涉及模型和独立性假设；本报告不把它当作已证的精确算法成功概率。

## 4. 第一任务：从联合约束到 Möbius 收缩的实际进展

相关任务为 RS-POWER-COUPLED-FRUSTUM-COVERAGE-20261129。其历史问题需要按新代码更新。

| 轮次 | 真实 solver 中已接入的内容 | 数学 / 算法意义 |
|---|---|---|
| R81 | projective-cone 的 2k 线性面、后缀界、pivot 区间与 mod-W 分支 | 联合可行域真正参与 DFS |
| R82 | q1 = r + Wt 进入建格 | 在仿射子格中压缩搜索，不只是事后筛选 |
| R83 | ramified 同余与各向异性列尺度 | 利用更多联合结构收紧候选区域 |
| R85 | Möbius 反拉 / 前推区间收缩 | 从因子关系直接得到更紧的坐标区间 |

### 4.1 R85 的关系和条件

输入含有精确关系

\[
\alpha_jp_{j+1}=\beta_jp_1+\gamma_j,\qquad N_i=p_iq_i,
\]

因此

\[
q_{j+1}
=\frac{\alpha_jN_{j+1}q_1}{\beta_jN_1+\gamma_jq_1}.
\]

在生成实验使用的正 alpha、beta 和有效分母条件下，该分式线性映射单调，可以反拉、前推区间。实现对反函数端点分母做检查；不能把这一结论无条件扩大到任意符号的输入系数。

随后求解器实际执行精确格变换和带联合约束的枚举。找到候选后，它检查派生因子为整数并整除各个模数，所以成功见证不只是单独第一个模数的猜测。

### 4.2 固定实例计数

| 结构实例 | R83 solver 计数 | R85 solver 计数 | R85 成功 |
|---|---:|---:|---|
| k=5，q 为 123 位 | 582 | 1 | 是 |
| k=6，q 为 127 位 | 13,601 | 208 | 是 |
| k=6，q 为 128 位 | — | 69 | 是 |

这些是三个固定关联家族，每种配置各一例；不是多次独立试验的成功率。计数采用源码的当前语义，限制见下一节。

其中 k=6、q=128 位的一组，是**六个关联的、每个恰为 256 位的模数构成的一个实例**。生成器显式限制每个乘积处在 256 位区间。alpha、beta、gamma 作为额外输入提供精确因子关系；因此它属于带结构 IFP，不能称为一般 256 位裸 N 被解出。

此外原始 JSON 报告两个构造的不可满足案例获得穷尽状态。这是有限反例测试，不构成对所有输入的无预算穷尽保证。

## 5. 第一任务当前未完点：计数和停止状态

R85 代码中有以下可直接定位的行为：

1. 到达一个 pivot 区间时，先把整个区间长度加入 tot_poly_pts。
2. 随后逐点检查；找到因子即提前返回。
3. 成功返回的 certified_polytope_exhausted 仍被设为 True。

因此“69”是当前控制流累计的 pivot 区间点数，**不是已证明的整个联合可行集基数，也未必是实际检查了 69 个候选**。有效因子见证仍然成立，但不能同时把它解释为所有候选都已穷尽。

默认预算还包括每分支 50,000 个 slice node、总计 400 个 LLL branch。实现对识别到的预算截断会降低穷尽状态；本次没有对所有预算边界路径作新的全面测试。

第一任务可以承认已经完成的联合几何压缩和接入；接续工作应收窄为：

- 准确区分 found_witness、exhausted 和 budget_exhausted。
- 分开记录实际候选检查数、累计区间点数与完整可行集基数。
- 在明确的正性、分母、格变换和枚举条件下给出完备性陈述。
- 若继续主攻数学，再研究有假设的联合候选数上界；不以尚无一般多项式复杂度结论否定已有进展。

## 6. CF 指标：旧 shortcut 已修，但新函数仍有分子 / 分母错位

R85 实验所调用的 exact_continued_fraction_anti_farey_bits 已使用完整 CF 循环，旧“恒为 32”的 shortcut 不再是这一指标的当前实现。

不过新函数的初值

\[
(k_{-1},k_0)=(0,1),\qquad
(l_{-1},l_0)=(1,0)
\]

使 k_cur 实际递推收敛分数的**分子**，l_cur 才是分母。实现却用 k_cur 判断非平凡分母并计算位数。

原函数的小型精确复算：

\[
p=131071,\qquad q=65537.
\]

两者都是 17 位素数。原函数报告 2 位，来自收敛分数 2/1；它实际接纳了分母为 1 的项。在保持相同残差阈值 lo >> 8、仅纠正分母判断的情况下，最小符合条件的真正分母为 21845，位数为 15。

完整收敛序列为：

| 分子 | 分母 | 残差绝对值 | 分母位数 |
|---:|---:|---:|---:|
| 1 | 1 | 65,534 | 1 |
| 2 | 1 | 3 | 1 |
| 43,689 | 21,845 | 2 | 15 |
| 43,691 | 21,846 | 1 | 15 |
| 131,071 | 65,537 | 0 | 17 |

最后的精确分数按原有严格上界被排除。此外，docstring 写的是 lo // 4，实际代码使用 lo >> 8（即 lo // 256）。

附带的 [cf_denominator_repro.py](cf_denominator_repro.py) 原样保留被审函数，独立列出收敛分数并核对真实分母。结果见 [cf_denominator_repro_result.json](cf_denominator_repro_result.json)。这是小型复算案例，不主张它是按数值大小排序的最小反例。

该错误影响“非平凡收敛分母”指标的解释，不能据此使用当前字段作正确分母证书；它不否定因数分解成功时的精确乘积核验。

## 7. 固定来源

所有链接固定到同一审阅提交。

- [R85 原始 JSON](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round85_dickson30_golden_torus_hybrid_ntt_bls_and_mobius_frustum_study.json)
- [R84 原始 JSON](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round84_three_point_homotopy_dickson12_steiner_and_genus_span_study.json)
- [doc171 / R85](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/171_SINGLY_EVEN_DICKSON30_GOLDEN_TORUS_UNIVERSAL_SW_LIFT_HYBRID_NTT_BLS_MOBIUS_FRUSTUM_128B_AND_R892_EC49GDS_MONOGRAPH.md)
- [doc170 / R84](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/170_THREE_POINT_COINCIDENT_CAYLEY_HOMOTOPY_DUALITY_COMMUTING_DICKSON12_BITORUS_UNIFIED_SW_ALL8_STEINER_2OF3_DIAMOND_LITERAL_GENUS_F2_SPAN_AND_R892_EC49GDQ_MONOGRAPH.md)
- [R85 solver：D30 与 Möbius frustum](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/dickson30_golden_torus_hybrid_ntt_bls_and_mobius_frustum.py)
- [R85 实验脚本与输入传递](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/scripts/study_round85_dickson30_golden_torus_hybrid_ntt_bls_and_mobius_frustum.py)
- [R81 原始 JSON](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round81_macaulay_stickelberger_veronese_lipschitz_zeta16_and_r880_study.json)
- [R82 原始 JSON](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round82_saturated_macaulay_veronese_frobenius_zeta16_and_cyclotomic_suyama_study.json)
- [R83 原始 JSON](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round83_dickson6_kummer_all8_kronecker_bls_and_ramified_frustum_study.json)
- [R80 原始 JSON](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/round80_bicyclic12_arakelov_regulator_quartic_veronese_and_r879_study.json)
- [当前 CF 函数与 R81 projective-cone 实现](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/macaulay_stickelberger_veronese_lipschitz_zeta16_and_r880.py)
- [关联模数生成器：强制每个模数实际为 256 位](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py)

关键源码 blob：R85 solver 为 678e5df77d98dead2db70112a117b23cd21ae6d2；CF 所在源码为 31b8976f281978ef5db8293a8699f62713a30360。R85 原始 JSON blob 为 8540e17dea2ceaa40cf37b873474c2206e6da6f7。

