# 从原始两位量反算 W216 与 JT2

这是母题 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE` 的同一知情作者组内部交叉核算，使用单独编写的[复算程序](verify.py)。对象限于[一次截断证明](../jt2/proof.md)与[原接口](../jt2/ports.md)。全称命题的证明和来源归属见原稿。本文不作独立 Review、盲验、正式集成或素数幂推广的核验。

## 1. 归一化核查

由
$$
(1/2)_j/j!=4^{-j}\binom{2j}{j},\qquad
(1/3)_j(2/3)_j/(j!)^2=27^{-j}\binom{2j}{j}\binom{3j}{j}
$$
知额外 $2^{-j}$ 给出 $216^{-j}$。一次截断证明 (3) 中两个相邻比值以 $v_H(n)$ 为分母，符号分别来自 $2n+1-2H$ 与 $2H-2n-1$。代入后消去
$9(2n+1-2H)(n-2H)(n-2H+1)$ 分母，两边对两个变量分别至多四次。程序用 $H=6,\ldots,10$ 与 $n=0,\ldots,4$ 的完整无奇点网格逐点作有理数检验，故核实了多项式恒等式。端点 $H\ge2$ 时 $(-2H+2)_H$ 非零，$v_{H-1}(H)=0$。$H=1$ 单算，避免给 $g_1(2)$ 赋值。

在 $N=(2r+1)p$ 的伸缩中，完全抽走奇双阶乘的 $p$ 倍数后，令 $k=2r+1$，剩余指数为 $2+(3k+1)/2-3(k+1)/2=1$。反射的 $kh$ 对单位（此段 $h=(p-1)/2$）给 $(-1)^{kh}$，最后半段的逆平方和取每对 $\pm u$ 的一个代表。故伸缩式中的 $U^{2r+1}$ 模 $p^2$ 确为 $1-2p t x_r$。分块因子则是 $1+p a_0 q$，解出 (15) 时其逆给负号。按相邻项比值重建七行，以有理高斯消元求得两个六阶子式的分子最大公因数 $2^{16}$，分母均无 $p\ge13$ 的素因子。$5,7,11$ 由原截断直接处理。

## 2. 保留反射、截止点与两个位置

还原[原始反射量](../../../../research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_PLUS_REFLECTED_DERIVATIVE_PRODUCT_BRIDGE_RETURN_20260827.md)、[终止参数两位公式](../../../../research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_PLUS_TERMINATING_JACOBI_JET_CERTIFICATE_RETURN_20260828.md)及[范数消元](../../../../research_returns/EMW59A_JT2_UR_SUN_PARITY_DEFECT_RETURN_EF9380_20260910.md)的记号。对 $p\equiv13,19\bmod24$，令 $m=(p-1)/6,n=2m$。此处 $h$ 恢复为实际加权和，$G=g/p$。程序在模 $p^3$ 下先算 $g,h$，再作整除。

1. 对 $B_i=2^{-i}(1/6)_i(1/3)_i/(i!)^2$，低、中、高三段的赋值依次为 $0,1,2$，分界在 $m,2m$。Clausen 平方和 $(1+6z\partial_z)$ 在 $z=1/2$ 给出总下标小于 $p$ 的全部贡献 $W_p$。余下的两种次序合并，模 $p^3$ 只留 $i\le m,\ p-j,\ 1\le j\le i$，合权为 $2(1+6(i-j))\bmod p$。
2. 去掉 $p$ 倍数后，$(1/6)_{p-1}/p\equiv1/(6(m+1))$，$(1/3)_{p-1}/p\equiv1/(3(2m+1))$，因完整非零剩余类积为 $-1$，所缺末项分别为 $-(m+1),-(2m+1)$。故 $B_{p-1}/p^2\equiv1/10$。逐项反向化简，程序用**直接乘积**
$$
B_{p-j}/p^2\equiv
\frac{36^{j-1}((j-1)!)^2}{\prod_{i=1}^j(6i-1)(3i-1)}
=C_j\pmod p
$$
核对原反射量及 $gh-W_p\equiv +p^2 R_p\bmod p^3$。
3. 对 $\Phi,\Psi$ 均保留截止点 $p-1$，取 $F(u)=\Phi(m+pu,1/2)$ 或 $\Psi(m+pu,1/2)$。模 $p^3$ 时只需二次，故以
$$
F(-1/6)\equiv F(0)-\frac{F(1)-F(-1)}{12}
+\frac{F(1)+F(-1)-2F(0)}{72}
$$
从三个整参数恢复真实值。$x=m-p/6=-1/6$ 产生原始系数。此算法保留二阶参数导数及其端点，不依赖截掉 $k>2m$ 的计算。
4. 在 $t^2=1/2$ 的双元环中用 Legendre 三项递推求 $P_n,P_{2n}$，由 $P_n'=2n(P_{n-1}-tP_n)$ 取导数。另算 $\sum_{j<p}(1/3)_j(2/3)_j((1-t)/2)^j/(j!)^2$，核对 BL、除以 $p$ 后的 $G$ 及端点乘积，始终保留常数与 $t$ 两个系数。最后用 $P_n(T)={}_2F_1(-m,m+1/2;1;1-T^2)$ 的平方，按 $J_i=\int_0^1(1-v^2/2)^i\,dv$ 求 $I_n(t)/t$。分部积分给 $(2i+1)J_i=2^{-i}+2iJ_{i-1}$，全部所需分母小于 $p$。这条路径与直接对 $T$ 的幂系数求积不同。

## 3. 确定性输出

[结果](verification.json)包括 $5\le p\le1800$ 的全部 276 个素数的原式核验计数，$p\ge13$ 时另核对 819 组二变量值，及 38 个 $13\bmod24$ 和 35 个 $19\bmod24$ 素数的逐行结果。每行依次为 $p,G\bmod p^2,h\bmod p^2,R_p\bmod p,I_n(t)/t\bmod p$。$R_p$ 在该样本中仅 $p=13,1171$ 为零，$p=19,373$ 分别为 $12,196$。每行均有 $(Gh-1)/p\equiv R_p\bmod p$。摘要是按 $p$ 递增的 Python 整数元组列表 `repr` 的 ASCII 字节的 SHA-256。

```sh
python3 -B -I verify.py | cmp verification.json -
```

有限验算用于发现接口、常数或边界错误。它不以样本数量代替[两位任务](../../../../research_tasks/RS-ENTERPRISE-BRC-HALF-COUPLING-INERT-PLUS-D24-SECOND-DIGIT-LIFT_610cb297.md)中的全称论证。
