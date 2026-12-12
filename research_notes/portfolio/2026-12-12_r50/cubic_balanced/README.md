# 三次大筛的平衡端点和任意残差的平方能量

母题 `MP-OAI023-CUBIC-GAUSS`，关联[校正平方](../../../../research_tasks/RS-OAI7-023-B-20261007-6F2A81.md)。承接[非平衡区间稿](https://github.com/awdawmip/enterprise-math/blob/c7f2f43f4d12b92d6c48f944d7a22ca348bb6eb2/research_notes/portfolio/2026-12-12_r50/cubic_dense/README.md)。知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者推导，尚未独立审查、未准入。以下采用经典复数和 Eisenstein 整数，保留 `EXTERNAL_SOURCE_RESEARCH_NOT_ADMITTED` 的证据边界。

**本轮结论。** 在下面列明的外稿输入下，三次大筛的两侧平方自由版本可去掉任意小幂损失，覆盖 $A=B$。将外变量扩大到完整主生成元时，还要保留立方倍数项。这给出任意复残差在平方根端点的实际能量上界，无需附加幂误差。平衡端点的最佳渐近常数、单素元支撑能否再省一个对数，未由本稿给出。

## 1. 两个算子界

$\mathcal O=\mathbb Z[\omega]$，$\omega=e^{2\pi i/3}$，$\lambda=\sqrt{-3}=1+2\omega$，$Nz=|z|^2$。除明确标出的全格频率外，对与 3 互素的理想按模 3 同余于 1 的唯一主生成元计。$\mu$ 为理想 Möbius 函数。对主素元 $\pi$，$\chi_\pi(u)$ 为模 $\pi$ 同余于 $u^{(N\pi-1)/3}$ 的三次单位根，非互素时取零，分母乘法延拓。以 $a,b$ 为主生成元，有 $\chi_a(b)=\chi_b(a)$。详见[冻结外稿算术规范](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L1-L64)。

令 $A,B\ge1$ 任意，$R=(AB)^{2/3}$，$(c_b)$ 为支撑在 $Nb\le B$ 的平方自由主生成元上的任意复系数，$D=\sum_b|c_b|^2$。则

$$
 \boxed{\displaystyle
 \sum_{Na\le A}\mu^2(a)\left|\sum_b c_b\chi_a(b)\right|^2
                 \ll (A+B+R)D .}                                         \tag{1}
$$

$$
 \boxed{\displaystyle
 \sum_{Na\le A}\left|\sum_b c_b\chi_b(a)\right|^2
                 \ll (A+R+A^{1/3}B)D .}                                   \tag{2}
$$

两个隐常数都是绝对常数。对 (2) 取对偶也可交换内外变量和相应的平方自由条件。两式在 $A,B$ 都充分大时各自给出最佳量级，甚至两侧只取固定二进层也能达到相应量级。[上下界证明](consequences.md)还处理端点和短层。

## 2. 回到色散问题

沿用[单素元与多素元残差定义](../cubic/README.md)。$G(b)$ 为归一化三次 Gauss 和，$|G(b)|=\mu^2(b)$。$\Delta_b$ 支撑于 $Nb\asymp B$，可任意，$u\in\mathbb R$ 可任意，$W_A(a)=W(a/\sqrt A)$ 为固定非负光滑环带权。设 $B\ll A\ll B^2$，$\mathcal Q=A^{2/3}B^{5/3}$。由式 (2) 及共轭立刻有

$$
 \boxed{\displaystyle
 \sum_a W_A(a)
       \left|\sum_b \Delta_b (Nb)^{iu}G(b)\overline{\chi_b(a)}\right|^2
      \ll_W\frac{\mathcal Q}{B}
                         \sum_b\mu^2(b)|\Delta_b|^2 .}                     \tag{3}
$$

式 (3) 可先合并所有残差再取平方和。额外限制平方自由输出时同样成立。若只取单素元，$\mu^2$ 当然恒为 1。这里不要求方向、频率或大小的正则性，系数极小时也无加性误差。相应的校正模型比较见[推论](consequences.md)。式 (3) 与[大值子空间](../cubic_prime/obstruction.md)相容，后者排除的是某个例外导子矩在任意有界系数上的固定幂节省。

## 3. 证明的关键和依赖

1. [前缀上确界与两次限制](bootstrap.md)取长边前缀 $A\ge C B$，$C$ 可为任意大的常数。若 (1) 失败，则这类前缀的归一化算子范数平方可任意大。取接近上确界的尺度，再取该矩阵的真最大特征向量。把支持限制在 $e\mid b$ 上，由算子范数先得质量 $\ll (Ne)^{-2/3}$。单用这个界恰好不能闭合。
2. [一次 Poisson 估计](poisson.md)对受限向量再算一次，保留每个公共因子的实际质量。早先引入的 $C$ 在回到前缀上确界时会增加费用。核算保留两种方向中较小的一种，并将该费用显式写为截断的幂次。
3. 代回后，质量上界增加一个 $(Ne)^{-1/6}$ 的节省，另有随上确界变大的倒数误差。将新质量界插回未限制向量的同一估计，得到 $1\ll S^{-1/2}+C^{-1/6}$，其中 $S$ 是归一化上确界。这与 $C,S$ 可同时趋于无穷矛盾。
4. [输出扩张与量级](consequences.md)由 (1) 及小三次类、大混合导子的分离得到 (2)。小导子用普通大筛，混合区间用[前一份混合导子估计](https://github.com/awdawmip/enterprise-math/blob/b70ea47f0df3e1903e3fcf12a5b6e05384dce326/research_notes/portfolio/2026-12-12_r50/cubic_prime/mixed.md)，全程可以保留原始输入平方和。

解析输入取自 [openai/math 冻结版 adc7f12](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections)。具体为 [Heath-Brown 三次大筛、普通大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L158-L196)、[外变量扩张](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L234-L257)及[非对角 Poisson 等式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L167-L213)。量级下界另用[同版 Type I 比较](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L498-L512)。[文件 blob 表](../cubic_prime/README.md)供复核。最初保证上确界有限的三次大筛仍带任意小幂，本文消去这一损失的关键步骤是对真极值向量的除数质量二次估计。本文未改外稿或主张文献优先权。

## 4. 有限核对

[程序](check.py)校验同轮[环运算程序](https://github.com/awdawmip/enterprise-math/blob/b70ea47f0df3e1903e3fcf12a5b6e05384dce326/research_notes/portfolio/2026-12-12_r50/cubic_prime/check.py)的 SHA-256，使用整数和有理数核对以下环节，见[结果](results.json)。

- 对 (14) 的四个长度区域取闭包顶点，检查各个相对指数。最大混合半径为 $256/74997<1/200$，普通大筛的最小正指数余量为 $1/300000$。常数比例造成的 $o(1)$ 可在严格间隙内吸收。
- 对 102,960 组二进指数样本检查 (13)、(15) 的因子及两种前缀方向，22,990 组 $P>Z$，79,970 组 $Z\ge P$。另检查两次除数质量求和的 169,781 个指数格点及相邻斜率。
- 在真实小素元符号上构造长边前缀、短边双列的子矩阵，选非对角非零且二阶特征多项式判别式为完全平方的例子。40 个矩阵可直接在 Eisenstein 整数中取最大特征向量，检查 96 次非平凡单素元列限制、4,818 个投影条目以及 (7) 的特征恒等式和 Cauchy 方向。这里的双列例只用于核对该有限恒等式，未拿来估计完整上确界。

以上均为作者有限核对，收敛、常数一致性和任意长度结论由前述解析证明给出。在本目录使用 Python 3.10 以上标准库复算。

```sh
python3 -BI -S check.py | cmp results.json -
```
