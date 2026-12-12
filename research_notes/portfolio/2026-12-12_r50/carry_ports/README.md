# 计数中心进位的低商口检验与截断误差

母题 64，`OBJ-RH-BRC-CARRY-CLOSURE-20260909`。`EM-DVR-3EFD0A` 组织的同轮 PORTABLE 知情作者推导和有限复算，未独立审查，未准入。本文研究 $\Lambda$ 的外部算术观察。**没有证明 RH。**

## 1. 最少需要检验哪一部分

原观察为
$$
 c_m(n)=\lfloor2n/m\rfloor-2\lfloor n/m\rfloor,\qquad
 \alpha_n=\frac1n\sum_{m\le n}c_m(n),\qquad
 J(n)=\sum_{m\le n}(c_m(n)-\alpha_n)\Lambda(m).
$$
因为整行系数和为零，$J$ 中 $\Lambda$ 可以换成 $\Lambda-1$。局部截断后，保留整数背景会影响结论。设
$$
 \|f\|_N^2=\sum_{N\le n<2N}|f(n)|^2/n^2,\qquad
 \Theta=\sup\{\Re\rho: \rho\text{ 是 }\zeta\text{ 非平凡零点}\}.
$$

**第一条结果**给一个只用最前 $(\log n)/2$ 个商口的移动观察 $B(n)$。商口指 $j=\lfloor n/m\rfloor$。按[式 (1)](moving.md)，只用 $m>2n/\log n$ 处的普通素数、相应的整数背景和全行的计数中心，端点 $p\le n$ 每点更新。对每个给定 $m$，在 $n/m\le(7/90)\log m$ 内原权完整保留，过渡段用形状 $(7/5)\log m$、速率 6 的 Gamma 上尾，$n/m\ge(\log m)/2$ 时权为零。则
$$
 \limsup_{k\to\infty}\frac{\log(1+\|B\|_{2^k}^2)}{k\log2}=2\Theta-1 .
$$
这个特定的有限权保留原观察在每个高度最靠右的离线零点处的一阶奇性系数。[式 (9)](aliases.md)证明还可以逐块独立拟合并扣除任意固定的分片多项式，以及所列的若干幂与对数项。拟合后的剩余能量具有同一增长指数。于是只对剩余量证明倍增块固定对数幂上界也会推出 RH。反向 RH 给 $O(\log^6(2N))$ 的原移动观察能量上界。这里没有证明商口数的最优性。

若要完全去掉过渡段，[式 (25)](family.md)给出两种硬截点的平方平均检验。每个成员只取 $O(\log N)$ 个商口。可以用随 $n$ 移动的门槛 $n/m<\tau\log m$，也可让每个块共用 $y=\tau N/\log N$。在指定参数区间内先逐个算平方能量再积分，平均量的增长指数也为 $2\Theta-1$。

**第二条结果**适用于每块固定截点 $y$，且没有平滑过渡。定义
$$
 G_y(n)=\sum_{y<m\le n}(c_m(n)-\alpha_n)
       (1_{\{m\text{ 为素数}\}}\log m-1).
$$
[式 (11)](cutoff.md)证明，对 $2\le y\le N$ 一致有
$$
 \|J-G_y-C_2\sqrt n\|_N
 \ll y^\Theta N^{-1/2}\log^3(2N)+\exp(-c_1\sqrt{\log N}),
 \qquad C_2=0.054947941894\ldots .
$$
这里 $C_2$ 来自素数平方。证明将 $h/x$ 的频率窗反推为 $x$ 到 $x/(1-\delta x/h)$ 的耦合端点，然后对完整差分用显式公式。右端包含未知的 $\Theta$。但这已足以推出对**每个固定** $0<\theta<1$，即使在每个块上另选 $y_N\le N^\theta$ 及上述拟合系数，$G_{y_N}$ 的剩余能量仍有相同的 $2\Theta-1$ 增长指数。特别可用 $O(N^\epsilon)$ 个低商口，$\epsilon>0$ 任意固定。RH 下 $y\le N/\log^{6+\epsilon}N$ 时，校正平方项后还有 $o(1)$ 范数误差。

## 2. 两个容易漏掉的项

若直接保留 $y<p\le n$ 的普通素数，令
$$
 H_y(n)=\sum_{y<p\le n}(c_p(n)-g)\log p,\quad
 g=2\log 2-1,\quad c=1/2-g,\quad y=N^\theta,
 \quad 1/2<\theta<1 ,
$$
即使仍然保留 $N<p\le n$ 的全部外侧素数，也会缺少一段均值和一系列周期修正。

* [均值](drift.md)满足无条件的尖锐不等式
$$
    \limsup_{\substack{N\to\infty\\ N=2^k}}
          N^{1-2\theta}\|H_y\|_N^2\ \ge\ \frac{c^2}{2}.
$$
等号恰在没有 $\Re\rho\ge\theta$ 的零点时成立。特别地，原样要求 $\|H_y\|_N^2$ 在全部倍增块有固定对数幂上界不可能。这条结论针对明确写出的 $H_y$，不涉及另有截点校正的版本。
* [周期修正](waves.md)给出逐阶的精确门槛。对 $H_y+cy$，增长指数为 $\max(2\Theta-1,4\theta-3)$，即使扣掉任意允许的拟合项也一样。再减
$$
     \frac{y^2}{n}\left(\frac18-\frac12\min(\{n/y\},1-\{n/y\})\right)
$$
后，指数降为 $\max(2\Theta-1,6\theta-5)$。第一个周期项在平方能量中的常数为 $7/4608$。一般地修正 $r$ 项后，只要 $\theta\le 1-1/(2r+4)$ 就恢复完整的 $2\Theta-1$ 指数。这些修正只使用 $n,y$。

## 3. 与已有研究的关系

[任务书](../../../../research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md)与[交接](../../../RH_BRC_COUNT_CENTERED_CARRY_STATE_MACHINE_HANDOFF_20260909.md)按 `TP2-13F4C1DFA1B7533E7F40`、`7a19cc17df741f4f41277b9b60484009dccc4dd3` 的公开锚点。保留 `EM-FREE-3EAA93` 的 V11–17 归属。沿用 `437d4d595f1495d3a0486b3c06e9e2b14567db82` 中的[计数中心](https://github.com/awdawmip/enterprise-math/blob/437d4d595f1495d3a0486b3c06e9e2b14567db82/src/enterprise_math/brc_count_centered_carry.py)、[素数截点分解](https://github.com/awdawmip/enterprise-math/blob/437d4d595f1495d3a0486b3c06e9e2b14567db82/src/enterprise_math/brc_prime_cutoff_factorization.py)和[普通大素数的逐点进位与端点约定](https://github.com/awdawmip/enterprise-math/blob/437d4d595f1495d3a0486b3c06e9e2b14567db82/src/enterprise_math/brc_large_prime_hard_core.py)。读过这些定义，未重跑原生工具。

[三角式](../../../portable_direct/RH_CARRY_UPPER_SHELL_TRIANGULAR_OBSERVER_20261202_4ab354b0.md)与[单网格研究](../../../portable_direct/2026-12-02_r2_rhcarry_single_grid_mellin_density_f053bba0.md)已说明单独取上壳就有 RH 强度。本文将全行的观察改成一个随 $m$ 移动的权，量化其奇性系数，并处理每块一组自由趋势和全量截断误差。[同轮除数非对角研究](../carry_gram/README.md)提供 $Y$ 与 $J$ 的比较及显式公式。标准解析输入沿用其中及[两壳公式](../rh_carry/shells.md)的 von Mangoldt 显式公式、素数定理、单位窗计数与平滑窗估计，零密度出处见[分片拟合第 3 节](aliases.md)。Gamma 分布的积分归一化可见 [DLMF 第 8 章](https://dlmf.nist.gov/8)。这里只给作者研究，不主张一般谱方法的首创性。没有改变 P000 边界或任何原生验收状态。

## 4. 复算

在本目录用 Python 3.10 以上标准库运行

```sh
python3 -BI -S check.py | cmp - checked.json
```

[程序](check.py)以有理区间核验形状、截断与旋转常数，计算 $n=64,128,256$ 三个完整的 $B(n)$，逐一比对 9,025 组耦合截点的整数和与积分差，并递推前八个周期原函数的均值、连续性、平方范数及门槛。[记录](checked.json)同时保留两份直接前件的内容摘要。有限复算不验证无穷尺度的估计。

* 对数按二次幂约化。对 $1\le z\le2$，写 $v=(z-1)/(z+1)$，取 $2\sum_{j=1,3,\ldots,91}v^j/j$，尾小于 $3/3^{93}$。定点分母 $10^{38}$，幂逐步下取整，误差不超过 $9/8$ 个单位，连同各项取整总上误差不超过 160 个单位。
* 在三行算例内 $4<q<16$，置 $z=6n/m$。用
$$
 \int_0^z t^{q-1}e^{-t}dt=z^q e^{-z}S(q,z),\qquad
 S(q,z)=\sum_{j\ge0}\frac{z^j}{(q)_{j+1}} .
$$
这里 $(q)_j$ 为上升阶乘。可用 $e^{z-t}$ 展开后逐项作 Beta 积分。取该式在 $z$ 与 128 的比，分母积分占 $\Gamma(q)$ 的比例在 $[1-2^{-48},1]$ 内，因为形状 $q$、速率 1 的 Gamma 上尾在 128 处至多 $2^q e^{-64}$。指数也可用 $e^x=1+xS(1,x)$。所用 $S$ 均有 $z\le128$，第 512 项以后的尾部小于第 512 项，全部逐次上下取整。
* $C_2$ 用 $\sqrt2(\eta(1/2)-1)+b$，$\eta$ 为交错 zeta 函数。[前稿的 Euler 变换](../rh_carry/phase.md)在实数 $1/2$ 取前 80 层，尾部至多 $2^{-80}$，定点平方根误差按各层二项权求和。

下一步可把式 (25) 的截点族缩到单个预定参数，检验在恰好常数倍 $\log m$ 处停止的硬截断能否保留 (8) 的奇性。硬截点误差式 (11) 与移动权回代的适用范围不同，前者的上界不能直接替代后者的 Mellin 延拓。
