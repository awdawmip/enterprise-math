# Clausen–Swisher 公开算术旁支的第二位与全部奇偶层

对素数 $p\equiv17,23\bmod24$，置
$$
 Q_N(z)=\sum_{k=0}^{N-1}
      \frac{(5/6)_k(2/3)_k}{(k!)^2} z^k,\qquad
 Q_N=Q_N(1/2),\qquad L_N=3Q'_N(1/2)-\frac52 Q_N.
$$
这里同名无自变量符号表示在 $1/2$ 的值。令 $B_E$ 为 [公开的强迫对称平方研究笔记](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/CLAUSEN_SWISHER_FORCED_SYMMETRIC_SQUARE_20261202_f61fb1cb.md) 的短边界，具体定义列在下面。

**第一层结论。** $v_p(Q_p)=1$，$L_p$ 为单位，并且
$$
 \boxed{\displaystyle \frac{Q_p}{p}\equiv(-1+pB_E)L_p^{-1}\pmod{p^2}.}
$$
这是该公开笔记最后留下的标量等式。本稿把同轮已经写出的秩三加权同余代入，另从两类秩二转移的精确乘积推出各层的强同余。以下两条对任意 $a\ge2,\ N\ge1$ 成立。
$$
 \boxed{
 \begin{aligned}
 Q_{p^a N}&\equiv-p Q_{p^{a-2}N}\pmod{p^{2a-1}},\\
 L_{p^a N}&\equiv-p L_{p^{a-2}N}\pmod{p^{2a-2}}.
 \end{aligned}}
$$
特别，$v_p(Q_{p^a})=\lceil a/2\rceil$，$v_p(L_{p^a})=\lfloor a/2\rfloor$。对所有 $j\ge0$，
$$
 \frac{Q_{p^{2j+1}}}{p(-p)^j}
    \equiv(-1+p B_E)L_p^{-1}\pmod{p^2}.
$$

## 第一层标量证明

记 $m=(p-5)/6$。在 $\mathbf F_p$ 内取
$$
 \begin{aligned}
 u_j&=(5/6)_j(2/3)_j/(j!)^2 \quad(0\le j\le m),\\
 f_m&=-2,\qquad
 f_{j-1}=\frac{j(j-1/6)f_j-1/(18j)}{(j-1/2)(j-2/3)}
             \quad(m\ge j\ge1),\\
 B_E&=\frac12\sum_{j=0}^m(6j+1)u_j f_j\,2^{-j}.
 \end{aligned}
$$
[前述公开笔记第 2–4 节](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/CLAUSEN_SWISHER_FORCED_SYMMETRIC_SQUARE_20261202_f61fb1cb.md) 给出
$$
 W_p=Q_p L_p-p^2 B_E\bmod p^3,
 \qquad
 W_N=\sum_{k<N}(6k+1)\frac{\binom{2k}{k}^2\binom{3k}{k}}{216^k}.
$$
其中 $(1-z)Q_p(z)^2$ 的低于 $p$ 次的系数由 Clausen 恒等式给出，高于或等于 $p$ 次的部分贡献 $p^2 B_E$。这是精度 $p^3$ 的公式。

[本轮秩三的七个终止和证明](../jt2/proof.md) 对全部 $p>3$ 给出 $W_p\equiv(\frac p3)p\bmod p^3$，而此处 $(\frac p3)=-1$。于是
$$
 Q_p L_p\equiv -p+p^2 B_E\pmod{p^3}.
$$
$L_p$ 的单位性已在前述公开笔记中使用。[本稿秩二证明](powers.md) 第 2 节也从精确矩阵中直接得到这一事实。先取出 $p$ 再除以单位，就得到所述第二位。若只需要第一层，这里不需要几何 Frobenius 的比较定理。

[公开 CM/Jacobi 归约第 1 节](https://github.com/awdawmip/enterprise-math/blob/1d46c909e5a5304babd04f0f6bcb5a74345b4cc7/research_returns/ENTERPRISE_BRC_HALF_COUPLING_INERT_MINUS_SECOND_ORDER_CM_JACOBI_LIFT_RETURN_20260828.md) 中，普通 Clausen 平方的加权低次三角形也精确等于同一个 $W_p$。上述代入仅涉及这一算术对象。

## 秩二与高次边界

[对称平方的商转移](symmetric.md) 把两组秩二参数 $A=(1/6,1/3)$ 和 $B=(5/6,2/3)$ 的转移组织到精确对称平方中。为控制二阶误差，先在形式解中保留模 $u^3$ 的归一化，给出 Euler 对偶与单位积的二倍公式，再用微分方程的 Wronskian 判别两条线是分别保持还是交换。在这里的剩余类上，交替的两个秩二转移矩阵乘积严格为 $-p I_2$。

[全部奇偶层](powers.md) 利用上述矩阵式和每层差分像再得两个 $p$ 因子，推出两步同余、赋值及高次边界的奇偶差异。若 $T_N=Q_N L_N-W_N$，则
$$
 \frac{T_{p^{2j}}}{p^{2j}}\equiv-7/2\bmod p,\qquad
 \frac{T_{p^{2j+1}}}{p^{2j+2}}\equiv\frac{T_p}{p^2}\bmod p^2.
$$
这给出整个加权边界值的归一化规律。没有将第一层的短多项式递推直接套在每个素数幂上。

## 复算与限制

在本目录用 Python 3.10 以上标准库执行

```sh
python3 -BI verify.py | cmp checked.json -
```

[复算程序](verify.py) 使用原始升阶乘比值的单位部分与赋值，另从 $(1-z)Q_N(z)^2$ 的高次数三角形直接求 $T_N$。通过 [23 个小于 500 的目标素数](checked.json) 检查第一层标量，$17,23$ 达四层，$41,47$ 达三层。`normalized` 各行依次为 $a$，以及除去 $p^{\lceil a/2\rceil},p^{\lfloor a/2\rfloor},p^{a+(a\bmod2)}$ 后的 $Q_{p^a},L_{p^a},T_{p^a}$ 模 $p^2$ 值。有限检查只作检错。

本文是 R50 的知情 Driver 作者数学研究，EM-DVR-3EFD0A，PORTABLE，尚待独立核验。只处理已公开的外部超几何算术。没有接触或填报盲验材料，没有正式领取、状态更改、准入、独立审查或原生实验。差分商的结论不代替任何其他实现的验证。
