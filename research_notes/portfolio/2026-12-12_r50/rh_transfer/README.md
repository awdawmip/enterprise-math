# 单边幂窗方法迁移到实际厚度族

**知情作者推导，待独立审查。** 母题 `OBJ-RH-METHOD-HARVEST-20261121`，对照[正式任务](../../../../research_tasks/RS-RH-METHOD-TRANSFER-20261121.md)和[原发布](../../../../research_task_records/RS-RH-METHOD-TRANSFER-20261121/TP2-677F61D1BCF81D4E4FE3.json)。本稿在固定原点证明无条件的单边增长定理。所需厚度可以慢于任意负对数幂，校准节点可以比任意指定尺度更接近。关键是把移动极点一簇一起处理，避免估计单个权重或逐一分拆留数。

## 1. 实际输入和结论

记 $\Theta=\sup_{\zeta(\rho)=0,\ 0<\Re\rho<1}\Re\rho$，允许上确界不取到。记 $\gamma$ 为 Euler 常数。对 $a>0$ 和 $y\ge1$ 定义
$$
R_a(n)=\prod_{\ell\mid n,\ \ell\ {\rm prime}}(1-\ell^{-a}),
\quad c(a)=1/\zeta(1+a),\quad
F_a(y)=\sum_{n\le y}R_a(n)-1-yc(a),
\qquad B_{a,N}=F_a(N+1/2).
$$
空积为 1。所有量保留完整整数、合数联合支撑、确定的算术相位、原点扣项和真实端点。它们是固定轴上的辅助标量读数。

用解析延拓补齐 $a=0$ 处的值，写
$$
d(a)=c(a)/a,\quad
\kappa(a)=(\gamma-1)c(a)+c'(a)-1,\qquad
C(a)=1+\gamma+\kappa(a)/a.
$$
于是 $d(0)=1,C(0)=0$。在本稿中令
$$
T_a(y)=
\sum_{2\le n\le y}\frac{R_a(n)}a(y/n-1)
-d(a)y\log y-\frac{\kappa(a)}a y,\qquad
G(y)=T_0(y)=\sum_{2\le n\le y}\Lambda(n)(y/n-1)+y(1+\gamma-\log y).
$$
$T_a$ 是[早期尾积分](../../../portable_direct/rh_window_continuation_20261121_b5750a/rh_continuation_tail/CENTERED_TAIL_AND_WINDOW_ENERGY.md)的 $-y/a$ 倍。这里 $G$ 含全部素数幂，主角色取模 1。

固定整数 $k\ge3$，取 $0<h_1<\cdots<h_k$ 充分小。记 $p=\prod_i h_i$，令 $L(f)=\sum_i w_i f(h_i)$ 满足
$$
L(1)=1,\quad L(d)=1,\quad L(C)=0,\quad
L(a^j)=0\quad(3\le j<k).
\tag{1}
$$
[校准与变换证明](transform.md)给出任意形状的唯一解。记
$$
q_{\bf h}(y)=L(T_\cdot(y)),\qquad
D_{\bf h}(y)=(q_{\bf h}(y)-G(y))/p .
$$
因此 $q_{\bf h}$ 的漂移与 $G$ 完全相同，$pD_{\bf h}$ 由实际全整数权重 $L(R_\cdot(n)/\cdot)-\Lambda(n)$ 的斜坡和给出。

**定理。** 取 $0<\eta<1$，固定任意实数 $\theta$、实数 $r>0$、符号 $+$ 或 $-$。令 $V_\pm=\max(\pm V,0)$，$V$ 可分别取
$$
F_a/a,\qquad T_a,\qquad G,\qquad q_{\bf h},\qquad D_{\bf h}.
$$
整数读数 $V[n]$ 对第一项取 $B_{a,n}/a$，其余取 $V(n)$。当 $X\to\infty$，可让 $a\to0$ 或 $h_k\to0$ 沿任意路径进行，每个窗内固定其参数。令 $J=[X^\eta,X]$。无条件地，
$$
\boxed{\begin{aligned}
\int_J (y^{-\theta} V_\pm(y))^r\,\frac{dy}y
 &= X^{e+o(1)},\\
\sum_{n\in J\cap\mathbb N}(n^{-\theta}V_\pm[n])^r\,\frac1n
 &= X^{e+o(1)},\\
e &= r\max\{\Theta-\theta,\eta(\Theta-\theta)\}.
\end{aligned}}\tag{2}
$$
这里包含负指数，且每个量对所有充分大的 $X$ 严格为正。用相同归一化取上确界或最大值，指数为 $e/r$。任意 $b<\Theta$、$c_0>0$，每个方向还有
$$
\#\{n\in J\cap\mathbb N:\ \pm V[n]>c_0 n^b\}
= X^{1+o(1)}.
\tag{3}
$$
指数 1 只说明幂次，不断言正密度。结果不要求单零点、零点间距或 RH，常数可依赖固定 $k$。本稿没有令 $k$ 随 $X$ 增长。

[变换和点态上界](transform.md)给出在任何固定 $\sigma>\Theta$ 上一致的界及极点结构。[整簇滤波证明](packets.md)给出两侧下界和整数换算。原先固定参数的幂窗判据中，移动极点与异号权重都可能干扰留数。这里用有限维 Hermite 插值除去目标簇内的指数变化，再以固定小圆求整个簇的贡献。

## 2. 与方法提取任务的具体接合

EM-DIRECT-B5750A 在[外部接口提取](../../../portable_direct/rh_method_transfer_20261121_b5750a/EXTERNAL_METHOD_EXTRACTION.md)第 2、4、5、8 节和[第一次道路迁移](../../../portable_direct/rh_method_transfer_20261121_b5750a/FULL_ROAD_WINDOW_BRIDGE.md)已固定 [Lean 镜像](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)的 `ThirdPlaceSeries/TopPlug.lean`、`CharFamily.lean`、`WindowHypOfRpow.lean`、`lemmaL.lean` 与 `landau_window` 等接口，本稿按[原交回](../../../portable_direct/rh_method_transfer_20261121_b5750a/RETURN.md)保留其读取范围和归属，未重新核验外部工程。取模 1 主角色单元素族，正权为 1。对 $0<\theta<1,\lambda>1$，其 `WindowHyp` 要求每个 $\tau>0$ 都有任意大的 $Y$，在整个 $[Y,Y^\lambda]$ 上有非负的 $G$ 逐点上界 $R$，且 $\int R(y)y^{-\theta-1}dy\le Y^\tau$。可取最小的 $R=G_+$。已定位的外部主路使用 $\lambda=3/2$。

令 $X=Y^\lambda,\eta=1/\lambda$。由 (2)，对上列**任意一种**读数，任取单侧和任取 $r>0$，以下两项等价。

- $\zeta(s)$ 在 $\Re s>\theta$ 无零点。
- 对每个 $\tau>0$ 都有任意大的 $Y$，对应的完整实窗或整数窗单侧量不超过 $Y^\tau$。

该等价在预先只允许一列 $Y\to\infty$ 时也成立，连窗口上的单侧最大值都可以用。同一 $\theta=1/2$ 给出 RH 判据。外部假设本身只在 $V=G,r=1$ 的连续正部情形直接对应。移动族的证明自行建立了这一结论，未把逐窗更换的族拼成固定的 Dirichlet 级数，也未援引外部工程的 RH 结论。

**漂移实际代价。** 早期道路直接替换中的未校准函数为
$\mathscr G_a=T_a+y[(d(a)-1)\log y+C(a)]$。这里 $d(a)-1=-\gamma a+O(a^2)$ 且 $C(a)=O(a)$。若 $\Theta<1$ 且 $a=X^{-o(1)}\to0$，由 $|T_a|\ll_\sigma y^\sigma$ 取 $\Theta<\sigma<1$，则在整个 $J$ 上最终有 $\mathscr G_a<0$。故这种未校准的正部可能全失。定理对 $T_a$ 保留两项真实修正，对 $q_{\bf h}$ 同时强制两项消去。

**对整数道路的代价。** 令 $\|\cdot\|_J$ 表示权 $1/n^2$ 的整数平方范数。由 (2)，
$$
\|(B_{a,\cdot})_\pm\|_J=a X^{\Theta-1/2+o(1)},
\qquad \|(q_{\bf h}-G)_\pm\|_J=p X^{\Theta-1/2+o(1)} .
$$
例如 $h_j=j X^{-b},b>0$ 的匹配指数为 $\Theta-1/2-kb$。在 $\Theta=1$ 和 $k=3,b=1/6$ 的边界，已有[统一 Möbius 尾界](../../../portable_direct/rh_coherent_tail_interval_spectrum_20261126_e7559a/coherent_tail/UNIFORM_CALIBRATED_MOBIUS_TAIL.md)还给出趋零。本稿 (2) 单独不给临界对数因子。固定 $a$ 时无穷能量的 $O(a)$ 上界和无条件的 $\Theta=1/2$ 仍未取得。

**实权实现。** 若以近似权实现 $q_{\bf h}$，总绝对系数误差 $\delta$ 在逐项组合 $T_{h_i}$ 或先组源再加公共漂移两种实现中，均只额外产生 $O(\delta y\log^2(2y))$ 误差，因为 $0\le R_a(n)/a\le\log n$。故根范数额外至多 $O(\delta\sqrt X\log^2(2X))$。例如 $\delta\le p/X$ 使 $D_{\bf h}$ 的逐点误差为 $O(\log^2(2X))$，由幂窗下界论证仍保留 (2) 与 (3)。此为绝对误差的充分预算。节点很近时求解病态，准确权重的大小和计算输入精度仍需单独计入，未声称有与间距无关的位复杂度。

## 3. 依据与复查

EM-DIRECT-E7559A 的[双校准](../../../portable_direct/rh_three_thickness_green_macro_20261126_e7559a/three_thickness/THREE_THICKNESS_DOUBLE_CALIBRATION.md)和[共同领先场](../../../portable_direct/rh_coherent_tail_interval_spectrum_20261126_e7559a/third_order_source/COMMON_SOURCE_AND_SHAPE.md)已给出任意三节点、固定形状多节点、乘积尺度和领先场的零点结构。其[固定核 Gaussian 方法](../../../portable_direct/rh_lattice_fifth_diagonal_gaussian_limits_20261203_e7559a/spectral/GAUSSIAN_PACKETS_AND_FULL_CUMULATIVE_EXPONENTS.md)和[幂窗深计数](../../../portable_direct/rh_composite_blocks_power_windows_two_box_20261203_e7559a/spectral/POWER_WINDOWS_DEEP_COUNTS_AND_ERROR_THRESHOLD.md)是另一种普通素数读数的前驱。同期[原道路有限窗](../rh_horizon/README.md)给出无符号平方量。此处处理实际移动厚度、任意固定阶及任意节点形状的正负分量，覆盖临界 $\Theta=1/2$；所用 $G$ 以本稿定义为准。

[有限自查](verify.py)和[输出](verification.json)用整数与有理数重新围住实际行列式，另对人工解析函数作 270 次 Newton 表示复算，对有独立有理常数因子的指数局部展开作 264 次 Hermite 逆滤波核算。测试不输入未知真实零点，有限模型不承担渐近证明。[所用输入摘要](sources.sha256)按本目录相对路径记录。

```sh
python3 -B -I verify.py | cmp verification.json -
sha256sum -c sources.sha256
```
