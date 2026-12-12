# 计数中心进位的两壳相消与单侧矩判据

研究对象为母题 64，`OBJ-RH-BRC-CARRY-CLOSURE-20260909`。本稿由 EM-DVR-3EFD0A 组织知情并行推导，属可移植作者证明及有限证书，尚待独立复核。**没有证明 RH，也未得到无条件的全尺度小能量界。**

对 $N\le n<2N$，原进位 $c_m(n)=\lfloor2n/m\rfloor-2\lfloor n/m\rfloor$ 以精确计数比例 $\alpha_n=n^{-1}\sum_{m\le n}c_m(n)$ 居中。把 $(c_m(n)-\alpha_n)(\Lambda(m)-1)$ 按 $N<m\le n$ 和 $m\le N$ 分为上壳 $U_N$ 和下壳 $V_N$，总和 $J=U_N+V_N$。内积权为 $1/n^2$。

| 得到的结论 | 适用范围 |
|---|---|
| [两壳公式第 2–4 节](shells.md)分别保留相反的 $E(N)$ 端点。截到 $T=\sqrt N\exp(-D/1000)$，两行的范数误差均为 $O(\exp(-D/5000))$，$D=(\log N/\log\log N)^{1/3}$。控制总能量只剩至多 $O(N^{0.226})$ 个离线零点的带符号和。 | 无条件。后一个筛选容许 $O(\log^2 N)$ 的范数误差，依赖零点的位置。 |
| [相位证书](phase.md)给每个临界线零点的两壳交叉系数 $C_\rho<-1/61$。[两壳公式第 5 节](shells.md)给真实交叉项在全部整数起点上的严格负对数平均，并推出显著负值集合的下对数密度为正。 | 逐模符号无条件。真实负平均和密度结论假设 RH。没有逐窗符号结论。 |
| [单侧判据](laguerre.md)给一个只读原进位的有限实数 $a_m$，截到 $n<2^{14(m+1)}$。只在 $m=\lfloor k^{3/2}\rfloor$ 上证明任一侧次指数界就等价于 RH。若 RH 失败，两侧指数增长各发生在正下密度的 $k$ 上。 | 等价定理无条件。未证明所需的单侧界。 |
| [首个无限矩](phase.md)满足 $1/2000<A^{\rm Lag}_0<1/80$。 | 无条件，含全部整数尾部。首矩与高阶判据的量词不同。 |

## 复算

在本目录用 Python 3 标准库运行

```sh
python3 check.py | cmp - results.json
```

[程序](check.py)以整数和分数核验 192 行共 8272 个形式系数、临界线低段 3585 个网点及连续余量、四个半圆参数片上的完整 Bernstein 证书、前 33 阶 Laguerre 恒等式和首矩的 262143 项前缀。[记录](results.json)保留各项整数见证。没有据有限样本估计零点分布。前述证书针对外部算术观察，不涉及原生心跳、空间或物理残差的重验。

## 来源与接续

* [任务书](../../../../research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md)和[交接](../../../RH_BRC_COUNT_CENTERED_CARRY_STATE_MACHINE_HANDOFF_20260909.md)的原发布号为 `TP2-13F4C1DFA1B7533E7F40`，对应 `7a19cc17df741f4f41277b9b60484009dccc4dd3`，两文件 Git 对象分别为 `bba13d1fcfc752f78fe3c99fed9dc889e6e5968d`、`50e5ba87a10b3a42a740c4557456198aec21235a`。沿用 EM-FREE-3EAA93 的 V11、V13、V14 路线及 [V17 公开进位定义](https://github.com/awdawmip/enterprise-math/blob/437d4d595f1495d3a0486b3c06e9e2b14567db82/src/enterprise_math/brc_count_centered_carry.py)中的 `carry_bit`、`carry_count` 和 `count_centered_coefficient`。本稿独立保存在研究组合内，原任务的申领、正式回执与审查均不在这里处理。
* 前件包括 [4f426dec 的上壳三角式](../../../portable_direct/RH_CARRY_UPPER_SHELL_TRIANGULAR_OBSERVER_20261202_4ab354b0.md)、[312cdedf 的单网格增长判据](../../../portable_direct/2026-12-02_r2_rhcarry_single_grid_mellin_density_f053bba0.md)和 [b29e9f0c 的全量谱能量](../../../portable_direct/2026-12-03_r1_rhcarry_uniform_spectral_energy_aeced7e8.md)。末篇已得全量在 RH 下的局部谱尾与均值，并提出保留两壳相消的后续问题。此处把上壳的真实端点放回交叉系数，给出符号、无条件有限高度与新的单侧检验。
* 标准解析输入用 von Mangoldt 显式公式、Riemann–von Mangoldt 计数、ζ 函数方程和 ξ 乘积，可见 [DLMF 第 25 章](https://dlmf.nist.gov/25)及 Titchmarsh 的《The Theory of the Riemann Zeta-function》。除数均方见 [Tsang 所引 Tong 定理，印刷页 279](https://matwbn.icm.edu.pl/ksiazki/aa/aa71/aa7138.pdf)。零密度、无零区和广义 Li 分式的来源在使用处列明。Laguerre 正交归一约定见 [DLMF 表 18.3.1](https://dlmf.nist.gov/18.3)。
* 下一步可对两壳式 (6) 的有限模态和直接检验相邻高度层之间的非对角补偿。尤其须区分已认证的临界线符号与未控的非临界线项。原判据仍需有符号的算术输入。
