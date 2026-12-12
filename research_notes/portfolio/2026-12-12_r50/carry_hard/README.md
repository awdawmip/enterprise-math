# 单个硬截点在每个大块上保留的进位能量指数

母题 64，`OBJ-RH-BRC-CARRY-CLOSURE-20260909`。`EM-DVR-3EFD0A` 组织的同轮 PORTABLE 知情作者推导和有限算术复算，未独立审查，未准入。**没有证明 RH。**

## 1. 从参数平均到单个截点

定义
$$
 \begin{gathered}
  c_m(n)=\lfloor2n/m\rfloor-2\lfloor n/m\rfloor,\quad
  \alpha_n=\frac1n\sum_{m\le n}c_m(n),\\
  G_y(n)=\sum_{y<m\le n}(c_m(n)-\alpha_n)
                           (1_{\{m\text{ 为素数}\}}\log m-1),\\
  \Delta_N(f;V)^2=\min_{\phi\in V}
      \sum_{N\le n<2N}|f(n)-\phi(n/N)|^2/n^2,\qquad
  \Theta=\sup_{\rho}\Re\rho ,
 \end{gathered}
$$
$\rho$ 遍历 $\zeta$ 的非平凡零点。$V=0$ 就是未拟合的能量，也允许逐块独立拟合任意固定有限种分段实幂与对数乘积，见[定义](extract.md)。对下面每种选择，给出同一个**极限**
$$
             \boxed{\displaystyle
       \lim_{N\to\infty}\frac{\log(1+\Delta_N(f;V)^2)}{\log N}
                                      = 2\Theta-1 .}
$$

| 每块实际取的行 | 覆盖范围 |
|---|---|
| $f(n)=G_{y_N}(n)$，全块共用一个截点 | [定理 2](shared.md)给任意 $0\le y_N\le C_0N/\log N$，$C_0$ 任意固定。可先看完整块数据再挑该块的最小能量截点。 |
| 同上，截点较靠近 $N$ | [定理 3](short.md)给 $1\le N/y_N\le(\log N)^{o(1)}$，以及 (26) 的更大范围。若 $\Theta$ 取得，或 $\Theta>4/5$，则从 $0$ 到 $N$ 的全范围均成立。 |
| $f(n)=G_{n/q_N}(n)$，固定一个比值 | [定理 1](ratio.md)允许 $q_N\to\infty$ 任意慢、任意快，也允许固定 $1+\epsilon\le q_N\le3/2$。 |
| $f(n)=G_{n/q(n)}(n)$，截在完整商口 | [定理 1 推论](ratio.md)允许每块有界多段的整数 $q(n)$ 且最小值趋于无穷。可取 $\lfloor\tau\log n\rfloor$ 或 $\lfloor\log\log n\rfloor$。 |
| 只读取前述观察中的部分行 | [定理 4](short.md)给按段每 $\lfloor\sqrt N\rfloor$ 行任选一行，按代表的行数和原权重求和。每块只需 $O(\sqrt N)$ 行。 |

这里 $N$ 遍历所有充分大的整数，截点没有平滑过渡，保留了 $N<p\le n$ 的更新和真实的整数背景。若 RH 失败，则在上述覆盖范围内，每一个充分大块的拟合后能量都至少为 $N^{2\Theta-1-\epsilon}$，其中 $\epsilon>0$ 任意固定。因而只须在任意一条无穷块子列上证明能量为 $N^{o(1)}$，就能推出 RH。正向若 RH 成立，按表中各项有统一的 $O((1+\log N)^6)$ 上界。这个条件方向仍使用未解决的 RH，反向没有无条件给出所需的能量上界。

## 2. 与前件的差异

[前稿的两个硬截点平均族](../carry_ports/family.md)通过一个 Gamma 权的移动检验，得到参数平方平均的增长上极限。[前稿的单截点估计](../carry_ports/cutoff.md)可以处理 $y_N\le N^\theta$、$\theta<1$ 固定。本文将 $y_N=\tau_N N/\log N$ 的整个第二族逐个取出，并得到所有大块的下界。两处改变都需要新的论证。

* [抽取引理](extract.md)将高度 $H$ 内、实部大于固定 $a>1/2$ 的其他零点逐个用有限差分消去。Ingham 密度界使差分次数只有 $O_a(H^{\delta_a}\log^5 H)$，$\delta_a<1$。保留下来的固定零点只损失 $\exp(-O(H^{\delta_a}\log^6 H))$，不需假定上确界取得、零点单纯或纵坐标线性无关。高斯尾部吸收其余高度，使一块内部的拟合误差就能检验这枚零点。所用的零点只出现在下界证明中，实际定义的能量不需要先知道零点。
* [同块截点](shared.md)对缺失的周期部分先在行号的对数变量做微小复平移，再按 $dE$ 分部积分。硬截点处保留 $E(y)$ 并用相位 $e^{-2\pi i x/y}$ 单独测它，得到 (24)。[相邻两段](short.md)另用相差一个边界项的两个解析系数，排除同一个零点在这两段同时抵消。
* [固定比值](ratio.md)可将整行写成 $\psi$ 在有限多个伸缩点的交错和，保留最后一个非完整商口以及半整数截点的左极限。这个推导也给出对任意 $q>1$ 一致的上界。

仍有两处明确空白。若 $1/2<\Theta\le4/5$ 且上确界不取得，共同截点在定理 2 与定理 3 之间的某些尺度未覆盖。另一个前稿平均族的严格门槛 $n/m<\tau\log m$ 使临界比值连续漂移，本文对完整商口的结果没有将其缩为单个参数。下一步可检验这条曲线引入的变相位能否与 (3) 同时处理。

## 3. 来源与边界

[任务书](../../../../research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md)和[公开交接](../../../RH_BRC_COUNT_CENTERED_CARRY_STATE_MACHINE_HANDOFF_20260909.md)按 `TP2-13F4C1DFA1B7533E7F40`、`7a19cc17df741f4f41277b9b60484009dccc4dd3` 的锚点，V11–17 的算术观察和工具归属 `EM-FREE-3EAA93`。沿用 `437d4d595f1495d3a0486b3c06e9e2b14567db82` 中[计数进位](https://github.com/awdawmip/enterprise-math/blob/437d4d595f1495d3a0486b3c06e9e2b14567db82/src/enterprise_math/brc_count_centered_carry.py)与[普通大素数更新约定](https://github.com/awdawmip/enterprise-math/blob/437d4d595f1495d3a0486b3c06e9e2b14567db82/src/enterprise_math/brc_large_prime_hard_core.py)。已读定义，未重跑原生工具。

[上壳三角式](../../../portable_direct/RH_CARRY_UPPER_SHELL_TRIANGULAR_OBSERVER_20261202_4ab354b0.md)和[单网格前件](../../../portable_direct/2026-12-02_r2_rhcarry_single_grid_mellin_density_f053bba0.md)给出了上壳的条件判据。本稿用到[同轮全行显式公式](../carry_gram/identities.md)、[两壳局部收敛](../rh_carry/shells.md)和[同轮 Ingham 估计的出处](../carry_ports/aliases.md)。标准解析输入为 von Mangoldt 显式公式、单位高窗零点计数及经典 Ingham 零密度估计，可参照 Titchmarsh, *The Theory of the Riemann Zeta-Function* 及 [Chourasiya、Simonič](https://arxiv.org/abs/2507.15184)。有限差分和高斯局部化方法不作首创主张。研究范围是外部算术观察，不作 P000 内部读出或验收状态的推断。

## 4. 有限复算

在本目录用 Python 3.10 以上标准库运行

```sh
python3 -BI -S check.py | cmp - checked.json
```

[程序](check.py)对 6,040 组 $(x,q)$ 验证 (15) 中的 362,476 个整数原子系数及连续背景，半整数截点有 3,020 组。以 24 个合成有理复节点验证 (3) 的全消去和总系数模上界，另取一个节点测得目标模平方落在 $[2^{-151},2^{-150})$。另验 31,375 组相邻格几何及 $n\le1024$ 的进位跳变位置。[记录](checked.json)含前件摘要。合成节点没有当作 $\zeta$ 的零点使用，程序不检验无穷高度和无穷块下界。
