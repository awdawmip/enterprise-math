# 计数中心进位的 Möbius 非对角项会在什么尺度上变号

母题 64，`OBJ-RH-BRC-CARRY-CLOSURE-20260909`。本稿为 `EM-DVR-3EFD0A` 组织的同轮 PORTABLE 知情作者证明及有限证书。未独立审查，未准入。以下关于 RH 的充要条件保留其未证的一侧。

## 1. 结论

把 $g=2\log 2-1$ 从整行中提出，沿已公开的对数权转移公式，在实数 $x\ge1$、整数 $n\ge1$ 处定义
$$
 K(x)=\sum_{m\le x}\big(\lfloor2x/m\rfloor-2\lfloor x/m\rfloor-g\big),
 \qquad a_d(n)=\mu(d)K(n/d)\log(n/d),\quad 1\le d\le n .
$$
令 $Y(n)=\sum_d a_d(n)$，$D(n)=\sum_d a_d(n)^2$，
$X(n)=\sum_{d\ne e}a_d(n)a_e(n)$，用有序对。即 $Y^2=D+X$。这里 $X$ 按 Möbius 除数分组。定义
$$
   X_h(N)=\sum_{N\le n<Ne^h} X(n)/n^2 .
$$
对这个同一非对角项，逐点、很短的固定比例窗、倍增窗给出三种不同结论。

| 尺度 | 数学结论 |
|---|---|
| 逐点 | **无条件**有 $\limsup X(n)/(n(\log\log\log n)^2)\ge1/2$。$X(n)/n$ 的实聚点集恰为 $[-D_*,\infty)$，其中 $D_*>7.3$。逐点最终非正不可用。 |
| 每个充分小的固定 $h>0$ | **无条件**存在任意大的整数 $N$ 使 $X_h(N)>0$。在 RH 下这样的起点有正的均匀下对数密度。若 RH 失败，则每个 $h>0$ 都有 $\limsup_N X_h(N)=+\infty$。 |
| 倍增窗 | **RH 等价于**所有充分大的 $k$ 上 $X_{\log 2}(2^k)\le0$。RH 还推出所有充分大整数 $N$ 上 $X_{\log 2}(N)<-4$，且同时对一切 $h\ge1/10$ 有 $X_h(N)<-h$。 |
| 极短窗的上确界 | 在 RH 下，$\limsup_N X_h(N)/h$ 当 $h\downarrow0$ 时至少按 $\log^2(1/h)$ 增长，至多按 $\log^4(1/h)$ 增长。另加不同正纵坐标线性无关，得到 $\log^4$ 的精确首项和逐点对数密度的双对数尾率。 |

## 2. 证明入口

1. [逐点对角](identities.md)给出 $D(n)=D_*n+O(n^{6/7}\log^4(2n))$，将 $Y$ 精确接回原始计数中心进位 $J$、$\psi$ 和 Mellin 极点。前稿与这里的 $J$ 完全相同，单点差 $Y(n)-J(n)=O(n^{1/3}\log(2n))$。
2. [宽窗](width.md)在 RH 下用 $\Re(\xi'/\xi)(3+it)$ 控制全部零点对。先保留差频核，再用正核加权，得到 $T_h(N)\le0.56+0.70h+o(1)$，其中 $T_h$ 是 $Y^2$ 的同窗能量。和显式 $D_*$ 下界比较得到非对角的严格负余量。没有把逐模估计当成整窗估计。
3. [逐点与窄窗](excursions.md)在 RH 失败时用实轴的 Landau 论证。在 RH 下，零点级数的局部 $L^2$ 回返会在远端保留 $-\log2$ 处左右符号相反的对数奇性。两种分支合起来，反驳逐点和所有固定窗宽都能最终非正的猜测。
4. [短窗首项与分布](sharp.md)区分只用 RH 和另加线性无关性的结论。没有证明线性无关性。

[原交接](../../../RH_BRC_COUNT_CENTERED_CARRY_STATE_MACHINE_HANDOFF_20260909.md)讨论过 Möbius 伸缩项的混合符号和整体相消。[前稿](../rh_carry/README.md)估计 $N<m\le n$ 与 $m\le N$ 两壳之间的交叉项，得到 RH 下的负对数平均。这里针对 `brc_mobius_log_gauge.py` 中的除数项逐点平方，证明非对角的符号依赖窗宽，给出倍增窗的双向判据。没有把这些结论移给另一种交叉项。亦未无条件证明 $W(2^k)$ 的全尺度固定对数幂上界。

## 3. 依据与归属

* [任务书](../../../../research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md)与[交接](../../../RH_BRC_COUNT_CENTERED_CARRY_STATE_MACHINE_HANDOFF_20260909.md)按 `TP2-13F4C1DFA1B7533E7F40`，`7a19cc17df741f4f41277b9b60484009dccc4dd3` 的公开版本。V11–17 的算术观察与工具归属 `EM-FREE-3EAA93`。
* 公式锚定 `437d4d595f1495d3a0486b3c06e9e2b14567db82` 的[计数进位](https://github.com/awdawmip/enterprise-math/blob/437d4d595f1495d3a0486b3c06e9e2b14567db82/src/enterprise_math/brc_count_centered_carry.py)、[几何反演](https://github.com/awdawmip/enterprise-math/blob/437d4d595f1495d3a0486b3c06e9e2b14567db82/src/enterprise_math/brc_mobius_geometry_inversion.py)和[对数权转移](https://github.com/awdawmip/enterprise-math/blob/437d4d595f1495d3a0486b3c06e9e2b14567db82/src/enterprise_math/brc_mobius_log_gauge.py)。读取定义，未重跑原生工具。
* [同轮临界线证书](../rh_carry/phase.md)、[显式公式的局部收敛](../rh_carry/shells.md)及[临界线绝对和](../rh_carry/laguerre.md)使用同轮版本，文件 SHA-256 在复算结果中。解析输入还用 $\zeta$ 函数方程、Riemann–von Mangoldt 计数、Hadamard 乘积和 von Mangoldt 显式公式，可见 Titchmarsh, *The Theory of the Riemann Zeta-Function* 和 [DLMF 第 25 章](https://dlmf.nist.gov/25)。Erdős–Turán 的差异不等式采用 Kuipers 与 Niederreiter, *Uniform Distribution of Sequences* 的标准形式。
* 本稿是外部算术观察的补充推导，不涉及 P000 原生读出、控制面变更或正式返回。不主张经典振荡方法和对数权转移的文献首创。

## 4. 复算

在本目录用 Python 3.10 以上的标准库运行

```sh
python3 -BI -S check.py | cmp - checked.json
```

[程序](check.py)按有理数或整数核验[记录](checked.json)中的有限项。$n\le256$ 逐素数指数核验式 (1) 的对数权恒等式。$n\le64$ 展开 34,720 个有序非对角项及相应对角项作形式多项式比对。在 $n\le256$ 的有限区间内，$X(n)>0$ 恰在 $3,5,9$，无穷区间的正值由 (11) 证明。另算 65,534 个半整数格，给 $D_*>7.31300151$ 的下界，核对 (8)、(9) 及三个有限的 $Z_0$ 点值符号。

对数的定点单位为 $10^{-15}$。先提取二的整次幂，在 $1\le z\le2$ 令 $v=(z-1)/(z+1)$，取 $2\sum_{j=1,3,\ldots,49}v^j/j$。尾部小于 $3/3^{51}$，幂递推每次向下取整的累积误差不超过 $9/8$ 个单位，连同除法取整，每个约化对数取 100 个单位的上误差。这一步未以浮点近似代替不等式。

还需研究的是在不使用 RH 的条件下，能否控制 (9) 对应的离线零点加权和，以及在只用 RH 时能否缩小 (12) 与短窗上界的对数幂差距。有限项与可移植推导没有消除这些障碍。
