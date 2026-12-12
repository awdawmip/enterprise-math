# 正分支 Legendre 乘积、范数原函数与反射尾项的全幂公式

沿用 [JT2 的精确输入](../../../../research_tasks/EMW59A_JT2_UR_NORM_JET_GEN3_20260920.md)。令
$$
 p\equiv13,19\pmod{24}\ \text{为素数},\qquad
 t^2=1/2,\qquad a\ge1,\qquad N=p^a,\qquad n_a=(p^a-1)/3 .
$$
两位置都取在 $\mathcal O=\mathbf Z_p[t]/(2t^2-1)$ 中。这是未分歧二次扩张的整数环。Frobenius 将 $t$ 送到 $-t$，只在模 $p$ 时把这个映射写成取 $p$ 次幂。

以 $P_n$ 为普通 Legendre 多项式，令 $I_n(0)=0,\ I_n'=P_n^2$。取
$$
 \begin{aligned}
 B_a(T)&=\sum_{k=0}^{N-1}
     \frac{(1/3)_k(2/3)_k}{(k!)^2}\left(\frac{1-T}{2}\right)^k ,\\
 J_a&=I_{n_a}(t)/t,\qquad
 D_a=P'_{n_a}(t)/t,\\
 U_a&=\frac{3B_a(t)D_a}{p^a},\qquad
 V_a=\frac{(P_{2n_a}(t)+2P_{n_a}(t))D_a}{p^a},\qquad
 F_a=\frac{9P_{n_a}(t)D_a}{p^a}.
 \end{aligned}
 \tag{1}
$$
$(x)_k$ 为上升阶乘。$B_a$ 即源记号 $P_{p^a-1}(-1/3,T)$，下标 $a$ 在本稿标记层数。

## 定理一　原乘积的全部奇偶层

(1) 的 $J_a,U_a,V_a,F_a$ 全部整，并且
$$
 \boxed{\begin{aligned}
 J_a&\equiv(-1)^{a-1}J_1\pmod p,\\
 U_a\equiv V_a &\equiv
   \begin{cases}
     -1,&a\text{ 奇},\\
     2+2J_1/3,&a\text{ 偶}
   \end{cases}\pmod p,\\
 F_a&\equiv
   \begin{cases}
     3+2J_a,&a\text{ 奇},\\
     6-2J_a,&a\text{ 偶}
   \end{cases}\pmod p .
 \end{aligned}} \tag{2}
$$
因此原 UR 的右边 $-pt$ 在每个奇层都可换成 $-p^a t$，模数变为 $p^{a+1}$。偶层有另一个系数，例如 $p=13$ 时是 $2\bmod13$。对于 $Z=U,V,F$，还成立
$$
 \boxed{Z_{2j+1}\equiv Z_1\pmod{p^2}\quad(j\ge0),\qquad
 Z_{2j}\equiv Z_2\pmod{p^2}\quad(j\ge1).} \tag{3}
$$
这里第二位分别以各自的首个同奇偶层为准。每个偶层另有 $U_{2j}\equiv V_{2j}\bmod p^2$。式 (3) 不声称 $J_a$ 的第二位也如此保持。

[矩阵证明](matrix.md)先从正分支的对称平方得到精确交换矩阵，再利用相邻奇偶层的真实终止列，证明**整条含参分支**上的二次变换。这样可以在 $t,-t$ 上使用同一个矩阵，同时保留每步交换位置。[乘积证明](layers.md)将矩阵作用于一般整倍截断和四个实际端点，给出更高层的递进精度。

[原函数证明](primitive.md)逐项控制 $I_{n_a}$ 的新分母。对所有素数 $p\equiv1\bmod3$，它给出整张多项式的恒等式
$$
 I_{n_a}(T)\equiv I_{n_{a-1}}(T^p)
       +\big(I_{n_1}(T)-3T^p\big)P_{n_{a-1}}(T^p)^2
       \pmod{p\mathbf Z_{(p)}[T]}\qquad(a\ge2).
$$
其中 $T^p$ 的系数非零。此式也解释了只用导数归一化时缺失的项。

## 定理二　正分支反射尾项的全部层数

记
$$
 c_k=2^{-k}\frac{(1/6)_k(1/3)_k}{(k!)^2},\qquad
 g_M=\sum_{k<M}c_k,\qquad h_M=\sum_{k<M}(12k+1)c_k,
$$
$$
 W_M=\sum_{k<M}(6k+1)\frac{\binom{2k}{k}^2\binom{3k}{k}}{216^k},
 \qquad T_M=g_M h_M-W_M .
$$
$T_M$ 为加权 Clausen 平方中总下标至少 $M$ 的整条尾项。由[精确交换推出的乘积递推](tail.md)，
$$
 \boxed{
 \frac{T_{p^a}}{p^{a+1}}\equiv \frac{T_p}{p^2}\pmod {p^2},\qquad
 \frac{g_{p^a}h_{p^a}}{p^a}\equiv1+pR_p\pmod{p^2}
 }\tag{4}
$$
对全部 $a\ge1$ 成立。这里 $R_p$ 是[原始反射量](../jt2/ports.md)，与层数无关。在 $p=13,1171$ 两个首位消失的例子，$T_p/p^3$ 分别为 $8,488\bmod p$，故在每一层 $v_p(T_{p^a})=a+2$。若 $R_p\ne0$ 则每一层的赋值恰为 $a+1$。

## 归属与范围

本次是 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE` 的 R50 知情作者研究，EM-DVR-3EFD0A，PORTABLE，尚待独立核验。首层范数等式沿用[既有 Sun 奇偶消元](../../../../research_returns/EMW59A_JT2_UR_SUN_PARITY_DEFECT_RETURN_EF9380_20260910.md)与[本轮 JT2 首层证明](../jt2/ports.md)。保留该处的 CM0、SIMPLE、真正的 $P_n$、原始两位置及 $x^p$ 项。本文没有重审 QTF3，也没有接触盲验材料、领取、正式集成、准入或状态操作。新增加的是从首层向任意素数幂的结果。没有把首层的整个消元过程假设成在高层依然有效。

矩阵法采用同轮 [Clausen 负分支的形式解及 Wronskian 方法](../clausen/symmetric.md)。本篇两个上参保持原位，乘积符号、权及 Frobenius 位置均按正分支重新计算。秩三输入来自 [JT2 精确余差定理](../jt2_exact/README.md)，其本身有较长依赖链。结论按作者稿的证据层级理解。

## 复算

在本目录用 Python 3.10 以上标准库执行

```sh
python3 -BI verify.py | cmp verification.json -
```

[程序](verify.py)的[输出](verification.json)有三组。

1. `matrices` 对五个素数的各五个参数取值分别计算三种基数的权转移至模 $p^4$。程序在 $Y=0,1,2,3$ 按单位短积和原始项比求值，再作三次插值，按 $\mathcal D_{e'}Y,\mathcal D_{e'}1$ 除去高项，最后换到目标权基。该精度内次数至多三，因为这里 $p\ge13$，[整块对数估计](../pi_power/block.md)中 $\ell=3$ 的逆幂和含一个 $p$，变长求和的分母至多为 4，$\ell\ge4$ 的系数界均至少为 4。$\ell=1,2$ 项的赋值至少为 2、3 且次数至多为 2、3。取指数及乘内和仍保持该次数界。输出为共用的行矩阵。
2. `polynomials` 对八个 $(p,a)$ 组合从 Rodrigues 系数直接平方、逐项积分、核对整张多项式，包括 $p=7,31$ 的非目标分支。保存的散列是按次数递增、从常数项至 $2n_a+1$、逐个模 $p$ 剩余取一个字节后的 SHA-256。程序保留到模 $p^{a+1}$ 后再除以单项式的次数，其 $p$ 赋值最多为 $a-1$，所以可另与[式 (30)](primitive.md)的值比较到第二位。
3. `layers` 包含 21 行，$p=13$ 到四层，$p=19$ 到三层。按 Rodrigues 相邻项比独立求两种 Legendre 值和导数，按原始系数求 $B_a,g_N,h_N,W_N$，单位与赋值分开保存。两坐标按 $1,t$ 排列。$U,V,F,J$ 和 `tail` 即 $T_{p^a}/p^{a+1}$ 均取模 $p^2$，两项乘积分别除以 $p^a$ 后取模 $p^3$，检查 $B_a$ 的乘积在相邻层的共轭交换。例如 $p=13$ 时奇层 $U_a\equiv51+39t$，$V_a\equiv90\bmod169$，所以奇层两个源量在第二位确有差别。$p=19$ 时 $J_1\equiv126$，$J_3\equiv221\bmod361$，不能把 (3) 直接移用到 $J$。

程序中 $p=13,1171$ 的首层逐项计算支持两项具体赋值。其他有限样本只供检错，整条含参矩阵、一般层数和任意素数的结论依赖上列证明。
