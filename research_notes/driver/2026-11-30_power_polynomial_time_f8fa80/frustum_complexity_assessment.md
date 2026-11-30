# POWER 结构化 frustum 与模 4 过滤到 bare-N 多项式分解的复杂性门槛

日期：2026-11-30。源审阅与必要推导；未领取研究任务，未运行既有因数分解案例，未改变任务控制状态。本文由协作审阅分支撰写、主会话核对并保存，是本轮非正式研究笔记，不是既有作者已发表的定理，也不自行登记 canonical Result。

固定 POWER 源：`30e30ac81bad6472d4cbf463bbe8813327845d57`（R87）。模 4 新证明固定于 Enterprise Math `46d88d7f75e30f60b9dbe99eaff8375f4f6c8135`。下文区分源代码事实、现成证明和本轮推导。

## 1. 结论及输入模型

现有材料包含真实的结构化恢复进展，但尚未建立经典 bare-N 半素数分解的 `poly(log N)` 算法。关键差距有两个：从单个 N 在多项式位成本内构造具有正确因子解释的结构化输入，以及对所有必要分支的总搜索量给出多项式界。前者未由测试生成器提供，后者不能由单个实例成功点数、固定轮模缩放或固定模 4 格指数推出。

令 `L = ceil(log2 N)`。完整复杂性目标是关于输入位长 L 的界，不是关于整数 N 的多项式界；`N^c = 2^(c log2 N) = 2^Theta(L)` 对任何固定 c>0 仍为指数时间。结构化问题还必须计入 k 个模数、α/β/γ、编码坐标和观测精度的总位长。

### 1.1 Frustum 输入不是单个 N

实际接口 `cascade_dual_ramified_mobius_frustum_ifp(moduli, alphas, betas, gammas, ...)` 接收

\[
N_i=p_iq_i,\qquad \alpha_jp_{j+1}=\beta_jp_1+\gamma_j,
\]

以及 cofactor 的位长区间。R87 从这组额外关系推出 hub ramification、pendant β pinning 和 cross-pendant α cascade。同余是在关系已知后确定的，因而可以无额外余类猜测地使用；这不等于能从裸 N 生成关系。

现有 `_generate_guarded_star_ifp_instance` 明确先生成已知 p_i、q_i，再计算 `gamma_j = alpha_j * p_j - beta_j * p_1`。这是合法的结构化算法试验生成方式，但不是 N→结构化问题的约化。其 α、β 来自固定池 `{1,13,17,19,23,29,31,37,41,43}`；k 固定时，单靠这些系数产生的 ramification/cascade 模数与位长 L 无关。

把 N 复制或乘已知常数只能立即得到某些平凡相关模数；这些关系不自动提供独立新信息。例如复制得到 α=β、γ=0 的恒等关系，而当前核心用到 γ 的模逆。尚不能据此生成有用的非平凡 γ。这里没有断言任何更精巧约化不可能，只是指出现有源中尚无这样的构造定理。

### 1.2 Cyclotomic 过滤还使用给定的 Z0 和观测盒

旧接口 `invert_zeta16_frobenius_cholesky_box(n, z0, s2_trunc, erased_s2_bits_per_coord)` 接收精确

\[
Z_0=uv,\quad S_1=u^2+v^2,\quad S_2=u^4+v^4,
\quad S_1^2=S_2+2Z_0^2,
\]

其中 S2 的高位盒也已给定。测试先选择 `p,q ≡ 1 (mod 16)`，分别求相应 cyclotomic 元素，构造 u、v，再计算 Z0、S2 及其截断。没有给出从任意裸 N 产生同样有用 Z0 与窄 S2 盒的多项式算法。

不能简单说“Z0 绝不可能已知”：把 N 当作环中整数，取 Z0=N 当然可算。但这并不给出未知 p²+q² 或 p⁴+q⁴ 的窄观测盒。必须同时证明生成的表示保留可解码的因子信息、覆盖真实因子分支，并说明其附加观测如何从 N 获得。宣称擦除了很多编码坐标位，不等于仅给 N 也能恢复这些信息。

## 2. 本轮推导一：显式 CRT 轮模分支的下界

这是对当前 `sieve_hub_star_wheel_residues` 的精确计数，不是对所有因数分解算法的下界。

固定 k。对每个选用素数 ℓ，假设所有 N_i、α_j、β_j 在模 ℓ 下均为单位（R87 选轮模素数时检查这些条件）。算法猜测 `r=p_1 mod ℓ`，其中 r≠0，传播

\[
p_{j+1}\equiv \alpha_j^{-1}(\beta_jr+\gamma_j)\pmod\ell.
\]

每个 pendant 最多排除一个非零 r。令

\[
d_\ell=\#\{-\gamma_j\beta_j^{-1}\ne0\pmod\ell:1\le j<k\}.
\]

则局部分支数恰为

\[
s_\ell=\ell-1-d_\ell,\qquad 0\le d_\ell\le k-1.
\]

原因是 N_i 为单位使 q_i=N_i/p_i 自动为单位，代码在该层没有除此之外的排除条件。各素数的允许类通过 CRT 做完整笛卡尔积，因此对平方自由轮模 W：

\[
B(W)=\prod_{\ell\mid W}s_\ell.
\]

若输入有真解，则每个 s_ℓ≥1；对于 ℓ>k，又有 s_ℓ≥ℓ−k。

**引理。** 对固定 k 和任意 ε>0，存在正数 c_{k,ε}，使所有可解的上述轮模输入满足

\[
B(W)\ge c_{k,\varepsilon}W^{1-\varepsilon}.
\]

**证明。** 选一个仅依赖 k、ε 的阈值 T，使所有素数 ℓ>T 满足 ℓ−k≥ℓ^(1−ε)。小于等于 T 的素数总乘积是固定常数；其允许类数至少为 1。于是大素数部分逐项相乘得到不等式，小素数部分吸收到正数 c 中。无需概率模型或素数分布估计。证毕。

**对当前实现的含义。** 一旦执行进入该轮筛函数，函数在返回前逐一创建全部 B(W) 个 CRT 分支。因此，若按相同方式扩展素数池，使 W≥2^(cL)，固定 k 下仅构建列表就要至少 2^Ω(L) 个分支操作。惰性生成可以节约存储，并允许某些输入早停；对需要完整展开或穷尽的操作，仍存在这个输出量下界。本引理不证明惰性搜索在每个输入上都要访问全部分支，也不排除新的符号压缩与安全批量排除算法。

反过来，固定 W 只带来固定密度因子；W=L^a 只能给关于位长的多项式缩放，不能仅靠这一除数把原本 2^(cL) 的搜索变成 poly(L)。如果 k 也增长，上述固定 k 引理不再足以作同一结论；此时必须把增加的相关模数构造、格维数及搜索成本全部计入。

R86 的 slab-coset 方法每 slab 仅做一次参考 LLL，确实降低昂贵的 LLL 次数。但代码仍先生成 `pre_branches`，再在每个 slab 中执行 `for q1_comb, q_rems in pre_branches`。消除每分支 LLL 不是消除分支本身。

## 3. 模 4 的真实增量与渐近范围

已保存的模 4 证明给出固定八维环 `Z[x]/(x^8+1)` 上：

- 精确平方和集合有 12 或 32 个模 4 类；
- 最小仿射外包有 32 或 64 个类；
- 对应整数格指数为 2048 或 1024；
- 与旧模 2 指数 128 相比，仿射层密度额外缩减 16 或 8 倍。

这是有证明、可复用的数学增量。但模数、维数固定，因此这些比值与 L 无关。格指数也不是实际节点数或时间的保证：边界、瘦长方向、平移位置、相关的其他约束都会影响几何交集。

对包含很多完整模 4 周期块的大坐标立方盒，固定余类过滤的保留量仍与盒体积同阶；它本身不改变随 L 的指数。对于特殊几何盒，仍可能因相交位置而带来更强的实际剪枝，不能用全空间密度直接推断特定盒内的候选量。

## 4. 本轮推导二：单独提高 2 的幂，局部平方和像具有统一正密度

这是本轮从标准 Hensel 引理推出的有界结论，限定于全部**局部单位对**。它没有声称与全局整数环中的真正因子对相等。

### 4.1 精确定义

令

\[
\mathcal O=\mathbb Z_2[\zeta_{16}],\quad K=\mathbb Q_2(\zeta_{16}),
\]

这是秩 8 的完整离散赋值环；以 v(2)=1 归一化。可从 `(1+π)^8+1` 对 2 的 Eisenstein 性得到该局部结构。

固定任意 Z∈O×。为避免与既有文档以“4”标模数混淆，本文以 m 标指数，定义

\[
\mathcal C_m(Z)=\{U^2+V^2\bmod2^m\mathcal O:
 U,V\in(\mathcal O/2^m\mathcal O)^\times,\ UV=Z\bmod2^m\mathcal O\}.
\]

因此既有模 4 集合对应本文 m=2。因 U 为单位，也可写为 U²+(Z/U)² 的像。

### 4.2 命题

对每个 Z∈O×，存在 s0∈O，使每个 m≥11 都满足

\[
s_0+2^{11}\mathcal O\pmod {2^m\mathcal O}
\subseteq\mathcal C_m(Z).
\]

因此

\[
|\mathcal C_m(Z)|\ge2^{8(m-11)},\qquad
\frac{|\mathcal C_m(Z)|}{|\mathcal O/2^m\mathcal O|}\ge2^{-88}.
\]

统一常数 2^-88 并不追求最优；它与 m、Z 的系数高度及输入 N 无关。

### 4.3 完整证明

从 a=1、3 中选择一个满足

\[
v(a^4-Z^2)\le4.
\]

这样的 a 必存在：否则 `1−Z²`、`81−Z²` 都具有大于 4 的赋值，其差 80 也应具有大于 4 的赋值，而 v(80)=4，矛盾。

令 s0=a²+(Z/a)²。任取 δ∈2^11O，并记 t=s0+δ。考虑

\[
f_t(X)=X^4-tX^2+Z^2\in\mathcal O[X].
\]

有

\[
f_t(a)=-\delta a^2,\qquad
f'_t(a)=\frac2a(a^4-Z^2-\delta a^2).
\]

由于 a 为单位、v(δ)≥11，而 v(a⁴−Z²)≤4，后一式括号内的低赋值项不发生抵消，所以

\[
v(f_t(a))\ge11,\qquad v(f'_t(a))\le5,
\]

特别地 `v(f_t(a)) > 2 v(f'_t(a))`。严格形式的 Hensel 引理给出 O 中的根 U，且 U 与单位 a 同余于最大理想，故 U 也是单位。取 V=Z/U∈O×。将 f_t(U)=0 除以 U² 即得

\[
UV=Z,\qquad U^2+V^2=t.
\]

这证明了整个局部陪集 s0+2^11O 都落在精确局部像中。模 2^m 后，该陪集有 2^{8(m−11)} 个类，因为 O 是秩 8 的自由 Z2 模。证毕。

所用标准 Hensel 形式可核对 Andrew V. Sutherland，MIT 18.785 Fall 2021，Lecture 9，Lemma 9.16：`|f(a)| < |f'(a)|²` 于完整 DVR 保证 Newton 提升到根。原文：<https://math.mit.edu/classes/18.785/2021fa/LectureNotes9.pdf>。

### 4.4 对仿射外包和枚举表示的推论

任何包含全部 C_m(Z) 的模 2^m 仿射子群，其差群都包含 `2^11O / 2^mO`。将其拉回整数系数坐标 Z^8，所得差格 Λ_m 包含 2^11Z^8，因而

\[
[\mathbb Z^8:\Lambda_m]\le2^{88}.
\]

对 m<11，同一指数上界由总余类数 2^{8m} 直接得到。因此，固定该八维环、仅使用乘积与平方和的这一个局部同余族时，仿射外包指数不能随着提升级数无限增长。

若输出形式是列举所有精确余类，则 m≥11 时输出本身至少有 2^{8(m−11)} 项；m=Θ(L) 时不是多项式大小。紧凑成员判定或代数表示仍可能很有效，不能把显式列表的输出下界解释成成员判定下界。

**边界必须保留：** Hensel 构造的是 2-adic U、V，不是全局环 `Z[ζ16]` 中的真实因子。该命题不提供特定观测盒内保留量下界，不排除局部同余与几何、范数、嵌入、全局整性条件相交后显著缩小，也不是一般因数分解不可能定理。高阶提升的有限模数分类、紧凑接口和与几何结合的收益仍值得研究；不能仅以“提升 m 很大”主张渐近指数过滤。

## 5. 总成本、位长和精度该如何记账

完整的 frustum 成本至少应拆为

\[
T=T_{\rm construct}+T_{\rm wheel}
+\sum_{s=1}^{S}\left(T_{\rm LLL,s}
+\sum_{b\in\mathcal B_s}(T_{\rm setup,sb}+T_{\rm DFS,sb}+T_{\rm verify,sb})\right).
\]

R87 按分支做 LLL 时，应将 LLL 也放入分支求和。必须计入轮模生成、所有被检查或安全排除的分支、DFS 内节点、枢轴切片长度、候选整除验证及无解/未决处理。首个成功点、成功前的 LLL 次数或 lattice determinant 不等于该总成本。

所有因子验证用整数算术可以保持明确的位成本。格维数 k、输入系数位长和约化中间整数位长必须有关于 L 的界。LLL 已有的多项式位成本性质也不能替后续整数点枚举背书：多项式求得一组好基，不意味着在一个可能含指数多个假候选的区域内找到因子只需多项式时间。

Frustum 的线性分式区间主要使用精确整数取整；其严格适用区间要求相关分母符号得到保证。旧 cyclotomic Cholesky 路线则使用固定 104/112 位 Decimal、转 float 的半径与 Cholesky，以及固定 `1e-11` 等膨胀量。它们没有提供对任意 L 的统一舍入/分支覆盖复杂性定理。升级需要可验证的外向误差界或精确区间、近碰撞的完整回退，并证明需要的精度与运算位长为 poly(L)。固定次数代数场使这种证明值得尝试，但现有有限样本并不自动完成它。

当前 frustum 默认预算如 `max_slice_nodes_budget=50000`、`max_lll_branches=2400` 只是停止规则；预算未决不能作为多项式恢复保证。成功返回还仍把 `certified_polytope_exhausted` 设为 true，不能据此读成全部分支穷尽、解唯一或总成本已封闭。

## 6. 哪些新定理会实质改变复杂性阶

### A. 从裸 N 构造有用结构的多项式约化

给出无需未知因子的算法，在 poly(L) 位操作内产生 poly(L) 个结构化实例，其总表示长为 poly(L)，至少一个实例包含可解码的真因子，全部输入承诺可验证或有完整覆盖证明。Frustum 需要有用的额外仿射关系；cyclotomic 路线需要有用 Z0、观测盒、嵌入/单位/符号分支及因子解码。取得这项定理会把目前的辅助信息方法与 bare-N 真正连接。

### B. 全部必要分支的多项式搜索定理

在该约化产生的输入族上，证明轮模与几何联合搜索的总节点、分支建立、精度及验证成本均为 poly(L)，且必保留至少一条可解码真分支。可以通过 poly 大小分支集合、可验证的批量排除或不显式列举分支的算法完成；仅证明“每一支多项式”不够。

### C. 无分支、大模数的有效因子定位

一个具体充分条件是：从 N 可在 poly(L) 内得到真因子 q 的区间 `[A,B]` 和精确剩余 `q≡r (mod M)`，且 `(B−A)/M≤poly(L)`，并保证区间含 q。此时枚举该同余类的 poly 个候选并整除即可分解，甚至不必使用 LLL。若只是结构化输入自带这些信息，则结论只属于该承诺族；若能从任意 N 构造它们，才改变一般 bare-N 复杂性。

### D. 有用但不足以单独改变一般复杂性阶的结果

固定模 4/8/16 的更强同余；固定 k 与固定 α/β 池下的 ramified/cascade 增益；固定数量 slabs；每 slab 复用 LLL；正确证书状态；特定输入族的总成本界和有限回退，都可以是实质成果。它们不能单独推出任意 bare-N 的 poly(L)。更高阶模提升还受到第 4 节所证局部像正密度的限制，若要改变阶，必须引入额外全局信息或新的联合搜索论证。

对用户可以直接说：现有方向有值得继续的数学内容，但尚未把“有额外精确结构时能恢复”变成“只拿到 N 就能多项式分解”。真正值得追的不是再报一个更大的固定轮模或少几个样本点，而是 N→有用结构的无因子构造，以及包含全部分支和位运算的总成本定理。本文没有证明这两件事不可能。

## 7. 精确源引用

1. R87 理论与固定样本说明（§3）：<https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/docs/173_CASCADE_DUAL_RAMIFIED_FRUSTUM_K5_128B_K4_124B_4D_15D_VERONESE_MONIC_NTT_BLS_2LP_AND_BLOCK_SHELL_MONOGRAPH.md>
2. R87 算法、预算、α/β/cascade、分支循环：<https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/cascade_frustum_k4_124b_4d_veronese_monic_ntt_2lp_and_dickson210.py>，`cascade_dual_ramified_mobius_frustum_ifp`。
3. 精确 CRT 分支生成器：<https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/wheel2310_star_33d_1024b_psim_v4_deg1_zeta8_and_5d_ray.py>，`sieve_hub_star_wheel_residues`。
4. 先知道因子再计算 γ 的结构化试验生成器：<https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/bareiss_frustum_10d_veronese_kantorovich_zeta8_and_r856.py>，`_generate_guarded_star_ifp_instance`。
5. R86 slab 复用和剩余分支循环：<https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/dickson42_210_ntt_dag_2lp_slab_coset_frustum_and_r904.py>，`slab_coset_shear_mobius_frustum_ifp`。
6. Z0、S2 输入、测试构造与固定精度：<https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/saturated_macaulay_veronese_frobenius_zeta16_and_cyclotomic_suyama.py>，`build_zeta16_frobenius_index128_sublattice`、`certify_zeta16_frobenius_cholesky_sheets`、`invert_zeta16_frobenius_cholesky_box`、`audit_zeta16_frobenius_cholesky_vs_r81_cartesian`。
7. 精确 LLL：<https://github.com/awdawmip/power/blob/30e30ac81bad6472d4cbf463bbe8813327845d57/src/power/weapons/exact_rational_lll_guarded_1024_phi36_and_active_sweep.py>，`exact_bareiss_rational_lll_polish`。
8. 已有模 4 证明（§1、§5、§6）及尚未接入 POWER 的范围声明：<https://github.com/awdawmip/enterprise-math/blob/46d88d7f75e30f60b9dbe99eaff8375f4f6c8135/research_notes/portable_direct/2026-11-30_power_round87_math/mod4/mod4_affine_hull_proof.md>。
9. 标准严格 Hensel 引理（本轮第 4 节推导的外部数学基础）：<https://math.mit.edu/classes/18.785/2021fa/LectureNotes9.pdf>，Lemma 9.16。

R87 相关文件树完整读取，`truncated=false`。旧本地源文件有下载时多出的终端空行，本轮仅在删除该单个终端字节后 Git blob 与 R87 固定树完全相等时，建立 R87 下的精确副本；原审阅文件未改写。未重新执行已有数学实验。
