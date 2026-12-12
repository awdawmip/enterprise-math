# 原始道路能量的解析部分、零点近距项及离散校正

知情作者推导，待独立审查。母题 `OBJ-RH-COMPOSITE-ROAD-20260905`，接续[逃逸尾任务](../../../../research_tasks/RH-ROAD-TAIL-20260909.md)及[现有审计的带符号校正](../../../RH_ROAD_AUDIT_20260909/RETURN.md)。与同轮[有限幂窗定理](../rh_horizon/README.md)共用同一算术输入。本稿区分无条件的有限视野、假设 RH 的谱分解、以及仍需零点间距信息的高阶展开。

## 1. 两个无条件结论

对 $a>0$ 保留 $R_a(n)=\prod_{p\mid n}(1-p^{-a})$、$c=1/\zeta(1+a)$ 及
$$
E_a(x)=\sum_{n\le x}R_a(n)-cx-\mathbf1_{x\ge1},\quad
B_{a,N}=E_a(N+1/2),\quad
Q_a(X)=\int_0^{X+1}E_a(x)^2\,\frac{dx}{x^2},\quad
D_a(X)=\sum_{N=1}^X\frac{B_{a,N}^2}{N^2}.
$$
$X$ 为正整数，$Q_a,D_a$ 表示无穷视野。

**有限视野的下界。** 令 $\lambda_1=1+\gamma/2-\log(4\pi)/2$，其中 $\gamma$ 为 Euler 常数。对所有充分小的 $a>0$，取 $X=\lceil a^{-2/a}\rceil$ 即有
$$
\boxed{\quad
Q_a(X)>\lambda_1a+3.2a^2,\qquad
D_a(X)>\lambda_1a+3.39a^2 .
\quad}
\tag{1}
$$
这里的常数无需零点单性，没有给出“充分小”的数值阈值。有限和虽很长，但视野已指定，不取决于未给出的零点位置。

**全阶离散校正。** 定义 $C(a)=\lim_{X\to\infty}(D_a(X)-Q_a(X))$。即使两能量可能无穷，该有限差的极限也存在。在 $[0,1/8]$ 上有全阶右端起始展开，系数与各阶余量见[单格证明](cells.md)。在 $a$ 很小时取约 $a^{-3/2}/\sqrt{\log(1/a)}$ 阶的 Taylor 多项式，误差至多
$$
O\left(\exp\left\{-c_0a^{-3/2}/\sqrt{\log(1/a)}\right\}\right),\qquad c_0>0.
$$
这条结论使用经典 Möbius 求和界。它估计两种完整观察的差，未给任一种观察本身的上界。

## 2. 原始谱的精确分离

**本节假设 RH。** 令 $\lambda$ 遍历正负两侧互异的非平凡零点高度，重数 $m_\lambda$，并记
$$
W_\lambda=(1/4+\lambda^2)^{-1},\qquad
d_m=m\binom{2m}m/4^m,\qquad
\ell=\sum_\lambda W_\lambda(m_\lambda-d_{m_\lambda}).
$$
定义正和
$$
S(a)=\sum_\lambda W_\lambda\sqrt{m_\lambda}
\min\left(1,\sum_{\mu\ne\lambda}
\frac{a^2m_\mu}{(\lambda-\mu)^2+a^2(m_\lambda+m_\mu)}\right).
\tag{2}
$$

**定理。** 对所有充分小 $a>0$，有实解析于零附近的 $A_Q,A_D$ 和同一个非负余项 $I$，
$$
Q_a=A_Q(a)+I(a),\qquad D_a=A_D(a)+I(a),\qquad
I(a)\asymp aS(a).
\tag{3}
$$
常数不依赖 $a$ 或最小间距。两个解析部分的展开为
$$
A_Q(a)=\ell a+q_2a^2+O(a^3),\quad
A_D(a)=\ell a+d_2a^2+O(a^3),\quad
q_2>3.26,\quad d_2>3.46 .
\tag{4}
$$
[留数与伽马权](analytic.md)给出 $A_Q,q_2$ 的公式和严格常数证书。[单格证明](cells.md)给出 $A_D=A_Q+C$ 及 $d_2-q_2$。[近距项证明](collisions.md)给出 (3) 和以下极限，允许取 $+\infty$，
$$
\boxed{\qquad
\lim_{a\downarrow0}\frac{I(a)}{a^3}
=\sum_{\lambda} W_\lambda d_{m_\lambda}
\sum_{\mu\ne\lambda}\frac{m_\mu}{(\lambda-\mu)^2}.
\qquad}
\tag{5}
$$

因此 $S(a)=o(1)$，而 $Q_a-\ell a=O(a^2)$ 等价于 $S(a)=O(a)$。要让 $q_2$ 本身就是全能量的二阶系数，充要条件是 $S(a)=o(a)$。要有 $Q_a-A_Q(a)=O(a^3)$，充要条件恰为 (5) 右侧有限，此时三阶剩余系数正是该和。三项结论对离散能量同样成立。未假设或证明实际零点有这些小间距性质。尤其不能把解析部分的高阶导数自动当成总能量的导数。

## 3. 推出无条件有限下界

若 RH 成立，$\sum_\lambda W_\lambda m_\lambda=2\lambda_1$ 且 $d_m\le m/2$，故 $\ell\ge\lambda_1$。由 (3)、(4) 和 $I\ge0$ 已有无穷视野的严格余量。再用[半移界](../../../portable_direct/RH_COMPOSITE_ROAD_HALF_SHIFT_ALL_PASS_TAIL_20261202_ac655333.md)或[半移精确式](../../../portable_direct/2026-12-02_r6_rh_half_shift_raw_exact_beta_energy_76da98b6.md)，在 RH 下
$$
\int_1^\infty E_a(x)^2 x^{-2+a}dx\ll a .
$$
于是截到题设 $X$ 时连续尾为 $O(a X^{-a})=O(a^3)$，离散尾通过 $N$ 格上的无权积分 $B_{a,N}^2+c^2/12$ 至多为连续尾的四倍。故有 (1)。

若 RH 不成立，则 $\Theta=\sup_\rho\Re\rho>1/2$，由[有限幂窗定理](../rh_horizon/README.md)，上述两个有限量除以 $a^2$ 后均为 $X^{2\Theta-1+o(1)}$，超过任意固定的 $1/a$ 幂。这给出另一种情形下的 (1)。两种情形的上界完全不同，证明没有断言哪种情形成立。

## 4. 来路与复算

[原交接](../../../../research_handoffs/COMPOSITE_ROAD_RH_20260909/START_HERE.md)归属 EM-FREE-C4A91D，沿用该交接与[同轮前篇](../rh_horizon/README.md)核对的八份来源、原始首格和联合合数保留范围。前述[审计](../../../RH_ROAD_AUDIT_20260909/RETURN.md)已给出斜率以及 RH 下的二阶离散校正。[次临界倾斜](../../../portable_direct/2026-12-02_onhour_rh_composite_road_all_subcritical_tilts_a2dc0fc1.md)和[互异零点碰撞](../../../portable_direct/2026-12-02_r1_rh_road_zero_collision_modulus_266dc278.md)在 $1<\theta<2$ 的完成商上得到乘积增量控制，后一篇提出原始能量误差及逆间距矩问题。这里处理 $\theta=0$ 的原始临界线，因子给出径向亏损，多个亏损同时出现时必须计入式 (2) 中的截断。没有使用平移平均消去固定起点的任何交叉相位。

在本目录用 Python 3 标准库重算[证书](verify.py)与[结果](verification.json)。

```sh
python3 -B -I verify.py | cmp verification.json -
```

有理区间部分直接支持 (4) 的数值下界，未使用零点列表。其余为有限回归，包括 128 个重数积分系数、400 个伽马有理因子、3125 个辅助 Bernoulli 质量、22440 个变宽核比较和 1440 个带符号单格导数恒等式。均为普通算术辅助检查，未重建原生心跳或改动研究状态。
