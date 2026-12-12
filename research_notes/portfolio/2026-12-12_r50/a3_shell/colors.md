# 多色计数、精确稳定子与稀密混合渐近式

## 计数的输入合同

沿用[占位轨道分解](../../../portable_direct/2026-12-02_r2_a3_occupancy_orbits_1242d904.md)和[单色速率](../../../portable_direct/2026-12-02_r2_a3_sharp_occupancy_rate_fd496de1.md)。本节在一个 $S_r$ 上记 $N=16r^2+2$，共有 $c$ 个命名色，计数 $\mathbf m=(m_1,\ldots,m_c)$ 非负且总和 $N$。允许空位时把空位计为其中一色。每点恰一种颜色，同色不可分辨，固定的指针或其他背景放在单独层。记 $M=\binom N{\mathbf m}$。多项式中长度 $\ell$ 的 $K$ 轨道数记作 $n_\ell(K)$。令

$$
F_K=[\mathbf z^{\mathbf m}]
\prod_\ell\left(\sum_i z_i^\ell\right)^{n_\ell(K)} .
$$

这是旧有的 $K$ 不变着色数。以下补入按**恰好稳定子**分解和改变代表的计数。按子群阶降序遍历 $G$ 的 30 个实际子群，置

$$
T_K=F_K-\sum_{K<L}T_L .
$$

和中遍历所有真上群，不能只用共轭类代表。每张不变着色都有唯一的实际稳定子，故 $T_K$ 正好数出稳定子为 $K$ 的着色。若 $Q_r$ 是固定背景的稳定子，则整层稳定子为 $K\cap Q_r$，将同一交群的 $T_K$ 相加即可。

在各壳允许着色的全直积上，枚举各壳交群的元组。以[图上的异或消元](representatives.md)算出每组的代表数 $b$，给相应的 $b$ 加上各壳相应计数的乘积。这样得到每个代表数对应的状态总数，包括没有可行代表的状态。若计数的是“状态与代表向量”有序对，另乘 $b$。对任意相关的允许状态集合，按真实的稳定子元组联合权重求和仍精确，单独各壳的边缘权重不足以给出该联合权重。上式是有限算法，不声称元组枚举对壳数为多项式复杂度。

## 单个见证的余数判据

记 $F_g=F_{\langle g\rangle}$。若 $g=e$，则 $F_g=M$。其他 $g$ 取 $d=\operatorname{ord}(g)\in\{2,3,4\}$。依前述单色证明，$R_g$ 有 $f$ 个不动点，其余全为 $d$ 轮换。$d=2,4$ 时 $f=2$。$d=3$ 时 $f=2\,\mathbf1_{3\mid r}$。以 $\mathbf j$ 记录不动点上的各色计数，则

$$
F_g=\sum_{\mathbf j}
\binom f{\mathbf j}
\binom{(N-f)/d}{(\mathbf m-\mathbf j)/d},
\qquad
0\le j_i\le m_i,\quad \sum_i j_i=f,\quad j_i\equiv m_i\pmod d.
$$

因此精确的可行条件为

$$
F_g>0\quad\Longleftrightarrow\quad
\sum_i (m_i\bmod d)\le f .
$$

取最小非负余数。必要性显然。反之，从这些余数到 $f$ 的差是 $d$ 的非负倍数，按各色剩余容量补足即可，各容量本身都是 $d$ 的倍数，和为 $N-\sum_i(m_i\bmod d)$。这包括零计数、单色和空位。特别地，二阶旋转面对至少四个奇数计数时完全不可行。

在[载体差约定](chain.md)下令 $D_r$ 为低路乘高路的逆。在高路像坐标上，见证 $h^w$ 通过恰要求颜色层对 $h^w D_r$ 不变。若固定背景不许该见证，相关计数直接置零。记两个计数为 $F_{r,0}$、$F_{r,1}$，两者同时满足的计数为 $J_r=F_{\langle h,D_r\rangle}$，任一见证被背景禁止时也将 $J_r$ 置零。全直积上的单次比较，允许通过的状态数按旧有容斥式为

$$
U=P_0+P_1-J^*,\qquad P_w=\prod_r F_{r,w},\qquad J^*=\prod_r J_r .
$$

故 $U>0$ 恰当且仅当有一个 $w$ 在每壳均满足上述余数判据或恒等条件，并符合所有固定背景。对一般联合支持，$P_0=P_1=0$ 仍排除其中每一状态。反过来，乘积非零不能保证给定联合支持包含合格着色。见[交项的全半径最优界](overlap.md)。

## 稀密混合下的相对首项

固定 $c$，在 $r\to\infty$ 的序列上把色号分为 $I$、$B$。$i\in I$ 的计数各自趋于无穷，无须比例远离零。$b\in B$ 的计数一致有界，允许为零。$I$ 非空。记

$$
m_0=\sum_{b\in B}m_b,\quad A=N-m_0,\quad
p_i=m_i/A\quad(i\in I),\qquad
\mathcal H(p)=-\sum_{i\in I}p_i\log p_i.
$$

对每个可行的 $\mathbf j$ 令 $u_b=(m_b-j_b)/d$、$u_0=\sum_{b\in B}u_b$。该项除以 $M$ 等于

$$
\binom f{\mathbf j}
\frac{N^{u_0-m_0}}{d^{u_0}}
\left(\prod_{b\in B}\frac{m_b!}{u_b!}\right)
d^{(|I|-1)/2}
\exp\left[-(1-1/d)A\mathcal H(p)\right]
\left(\prod_{i\in I}p_i^{j_i/d}\right)
\left(1+O_{c,\max_{b\in B}m_b}\left(\frac1N+\sum_{i\in I}\frac1{m_i}\right)\right).
$$

$B$ 为空时取有界参数零。对所有可行 $\mathbf j$ 的首项求和仍有同样的相对误差，因为各项非负，余项界一致。无可行项时精确为零。$I$ 仅一色时熵为零，式子保留有界少数色的多项式阶。$B$ 为空且各色有固定正比例时得到多项分布的首项常数和 $O(1/N)$ 相对误差。单色占位的既有结果对应两个颜色含空位。

**证明。** 记 $n=(N-f)/d$，$f'=\sum_{i\in I}j_i$，$a=(A-f')/d$，$a_i=(m_i-j_i)/d$，$(x)_{\underline k}$ 表示下降阶乘。去掉 $\binom f{\mathbf j}$ 后，多项式系数之比精确分为

$$
\frac{(n)_{\underline{u_0}}}{(N)_{\underline{m_0}}}
\prod_{b\in B}\frac{m_b!}{u_b!}
\ \cdot\
\frac{\binom a{(a_i)_{i\in I}}}{\binom A{(m_i)_{i\in I}}} .
$$

第一因子中的下降阶乘比为 $N^{u_0-m_0}d^{-u_0}(1+O(1/N))$。第二因子用 Stirling 公式，平方根部分为 $d^{(|I|-1)/2}$ 乘 $1+O(\sum_I1/m_i)$，阶乘的相对余项也在同一量级。指数来自 $a\log a-\sum_i a_i\log a_i-A\mathcal H(p)$。对 $x\log x$ 作有界位移展开，二阶导数为 $1/x$，故

$$
a\log a-\sum_{i\in I} a_i\log a_i
=\frac{A}{d}\mathcal H(p)+\frac1d\sum_{i\in I} j_i\log p_i+
O\left(\sum_{i\in I}1/m_i\right).
$$

这里 $-\log d$ 项因 $\sum_i a_i=a$ 抵消，位移中的常数也因 $\sum_{i\in I}j_i=f'$ 抵消。合并得到结论。证毕。

对壳数固定的全直积，把各壳首项代入 $P_w$ 时可保留不增长的壳为精确值。若有任一非单色壳的 $N$ 趋于无穷，由[交项界](overlap.md)可将 $P_0+P_1$ 作为相对首项，不必预先指定哪一个见证占优。若壳数增长，交项界仍成立，其他各壳的近似误差须另控，例如使所有实际近似项的相对误差上界之和趋于零。无限多个乘积因子不能自动继承单项的相对余项。
