# 两个剩余矩阵决定新一层所需的扩域

这里从[奇数次分裂的起点提升](../odd_split/geometry.md)继续。$q$ 为奇素数，$q\mid N$，$q\ne\operatorname{char}K$，$K$ 含指定 $q$ 阶单位根 $\zeta$，$Q=|K|$。$F$ 在 $K$ 中首一、无重、完全分裂。曲线 $C:Y^q=F(X)$，约定 $\sigma$ 在点上把 $Y$ 乘以 $\zeta$，在函数上代入 $\zeta^{-1}Y$。$\lambda=1-\sigma$，$\Pi$ 是点上的 $Q$ 次 Frobenius，对函数则作用于常数域系数并固定 $X,Y$。记 $J$ 为几何零次除子类群。

## 1. 结论

记 $P_i=(x_i,0)$，$b_i=[P_i-\infty_0]$。任取链
$$
 d_{i,1}=b_i,\qquad \lambda d_{i,t+1}=d_{i,t}.
$$
令 $m_h=1+(q-1)h$，$K_h/K$ 次数为 $q^h$。已知第 $m_h$ 层以前及该层的所有选择在 $K_h$ 上有理。现问从该层**再除一次**能否仍在 $K_h$ 内完成。

用
$$
 \chi(a)=\log_\zeta\left(a^{(Q-1)/q}\right)\in\mathbb F_q
 \quad (a\in K^*)
$$
定义 $N$ 阶矩阵
$$
 M_{ji}=
 \begin{cases}
 \chi(x_j-x_i),& j\ne i,\\
 -\chi(F'(x_i)),&j=i.
 \end{cases}
 \tag{1}
$$
$q$ 奇给 $\chi(-1)=0$，故 $M$ 对称，行和、列和全为零。用横线表示模去常向量，$e_i$ 为标准列向量，$M^q$ 表示**矩阵乘方**。

**定理。** 在 $H=\mathbf1^\perp/\langle\mathbf1\rangle$ 与 $J[\lambda]$ 的下述识别下，对所有链均有
$$
 (\Pi^{q^h}-1)d_{i,m_h+1}=
 \begin{cases}
 \overline{M e_i},&h=0,\\[2mm]
 (-1)^{h-1}\overline{(M^q-M)e_i},&h\ge1.
 \end{cases}
 \tag{2}
$$

右端为零当且仅当新层仍在 $K_h$ 上有理。若非零，**对每一种选择**，从第 $m_h+1$ 到第 $m_{h+1}$ 层的最小定义域次数都恰为 $q^{h+1}$。这给出某些输入上原提升域次数的必要性。结论针对这条类提升路线。提前分裂、换曲线或不同算法的成本不由它下界。

## 2. 首层核与任一有理类的下一步

把 $\alpha\in\mathbf1^\perp\subseteq\mathbb F_q^N$ 提为整数向量 $(a_i)$，选取总和恰为零。映射
$$
 \alpha\longmapsto\left[\sum_i a_iP_i\right]
$$
落入 $J[\lambda]$。改变提法只加入 $q(P_i-P_j)$ 的整数线性组合，均为主除子。常向量也给零，因为 $\operatorname{div}Y=\sum_i P_i-(N/q)\sum_j\infty_j$，而 $qP_1$ 与 $\sum_j\infty_j$ 等价。反之，若 $\sum a_i P_i$ 为主，其定义函数 $u$ 满足 $\sigma u/u$ 为常数且为 $q$ 次单位根，故 $u=Y^s g(X)$。所有 $a_i$ 模 $q$ 相同。这证明核恰为常向量。满射见[前文几何第 2 节](../odd_split/geometry.md)对不变除子的直接处理，故 $H\simeq J[\lambda]$。

更具体地，若 $\lambda D=\operatorname{div}f$，选 $\gamma^q=\operatorname{Norm} f$，则 $[D]$ 在 $H$ 的坐标为
$$
 \ell_j=v_{P_j}(D)-\log_\zeta(f(P_j)/\gamma).
 \tag{3}
$$
确实写 $f/\gamma=v/(\sigma v)$，从 $D$ 减去 $\operatorname{div}v$ 得到不变除子。有限分支点的系数模 $q$ 恰为 (3)，其它轨道可用拉回主除子换到 $qP_1$ 的整数倍。$\gamma$ 的选择只改全体坐标同一个常量。

对任一 $K$ 上有理类 $b=[D]$，取有理除子 $D$。定义
$$
 R(b)=(\Pi-1)u,\qquad \lambda u=b .
$$
它在 $J[\lambda]$ 中，且与前像选择无关，因为 $\Pi$ 在首层核上恒等。它是加性映射。设 $j\in K(X)^*$ 满足 $\operatorname{div} j=X_* D$，写 $a_l=v_{P_l}(D)$。则

$$
 R(b)=\overline{\left(\chi\left((j/F^{a_l})(x_l)\right)\right)_{l=1}^N}.
 \tag{4}
$$

证明在代数闭域上取 $U$ 表示 $u$，使 $D-\lambda U=\operatorname{div}v$。则 $\operatorname{Norm}v=cj$，$c$ 是非零常数。令 $s_l$ 为 $v/Y^{a_l}$ 在 $P_l$ 的值。有 $s_l^q=c(j/F^{a_l})(x_l)$，因为 $P_l$ 全分歧且 $\operatorname{Norm}Y=F$。另一方面 $\lambda(\Pi U-U)=\operatorname{div}(v/\Pi v)$，$\Pi U-U$ 的各分支系数为零，$v/\Pi v$ 的值为 $s_l^{1-Q}$。按 (3)，各坐标对应的单位根之比为 $(s_l/s_j)^{Q-1}$，恰与 (4) 给出的比值一致。$\operatorname{Norm}v$ 中的未知常数已消掉。

取 $D=P_i-\infty_0$ 得 $j=X-x_i$，故 $R(b_i)=\overline{M e_i}$。限制 $R$ 到 $J[\lambda]$ 得线性算子 $B$，用前述总和为零的整数提法见 $B$ 正是 $M$ 在 $H$ 上的作用。顺带可见，任意有理类的 $\lambda$ 除法在 $K$ 内可行，当且仅当 (4) 中所有剩余特征值一致。若不同，则所有前像都需恰为 $q$ 次的常数扩域，因为 $\Pi^q u-u=qR(b)=0$。有理类的有理代表及主函数下降仍见[前文](../odd_split/geometry.md)。

## 3. 为什么第二个矩阵对所有后继层相同

令 $A_h=\Pi^{q^h}-1$。说一个算子降 $s$ 层，是指它把 $J[\lambda^a]$ 送到 $J[\lambda^{a-s}]$，也把 $d_{i,a}$ 送到 $J[\lambda^{a-s}]$，其中非正下标的核约定为零。$A_0$ 降一层。由前文的圆分整环关系
$$
 q=u\lambda^{q-1},\qquad
 u=\prod_{a=1}^{q-1}(1+\sigma+\cdots+\sigma^{a-1})
$$
知乘 $q$ 在各扭点核上降 $q-1$ 层。在首层核上 $u$ 作用为 $(q-1)!=-1\pmod q$。

从 $A_{h+1}=(1+A_h)^q-1$ 可归纳 $A_h$ 降 $m_h$ 层。具体地，$qA_h$ 降 $m_h+q-1$ 层，$2\le j<q$ 的中间项至少降 $jm_h+q-1$ 层，末项降 $qm_h$ 层。在 $d_{i,m_{h+1}+1}$ 上，全部中间项为零，首项变为
$$
 q A_h d_{i,m_{h+1}+1}
 =u A_h d_{i,m_h+1}=-A_h d_{i,m_h+1}.
$$
仅当 $h=0$ 时末项也需保留。令 $w_i=R(b_i)$。由 $\lambda A_0^a d_{i,a+2}=A_0^a d_{i,a+1}$ 及 $B$ 的定义，归纳得 $A_0^a d_{i,a+1}=B^{a-1}w_i$（$a\ge1$）。故
$$
 A_1d_{i,q+1}=(B^{q-1}-1)w_i.
$$
此后每一级只变号，即得 (2)。

所有至多 $m_{h+1}$ 层的类都被 $\Pi^{q^{h+1}}$ 固定。若 (2) 非零，则从 $m_h+1$ 起，任何更高的同链类也不能被 $\Pi^{q^h}$ 固定，否则取适当次 $\lambda$ 会固定该新层。最小定义次数既整除 $q^{h+1}$ 又不整除 $q^h$，只能为 $q^{h+1}$。若 (2) 为零，结论只保证刚越过界的那个新层，不能由此断定直到 $m_{h+1}$ 都能留在 $K_h$。

## 4. 不给根表也可以测试矩阵列

以下取 $F$ 在 $\mathbb F_p$ 完全分裂，$p>N$。因两个矩阵的列和为零，在 $H$ 中为零就是整列常值。若有的列常值、有的列非常值，对应的根子集可直接给真因子。这里说明如何仅用系数计算这两个子集。

在 $A=K[X]/F$ 和 $A\otimes_K A$ 中运算，将 $\mathbb F_q$ 值表示成 $q$ 个互斥的 $0,1$ 指示元。以 $(x_j,x_i)$ 为两个坐标，$(X-Y)^{p-1}$ 指示非对角。令
$$
 U=(X-Y)^{(Q-1)/q}
  +(1-(X-Y)^{p-1})F'(X)^{-(Q-1)/q}.
$$
在整体商上 $F'$ 是单位。对 $U=\zeta^a$ 测零即得 $M$ 的各个值掩码，所有幂次按二进制计算。

* 标量逐项相加用掩码卷积，乘积取同一位置的交，标签下标在 $\mathbb F_q$ 内相加。
* 矩阵相乘时，对每个 $c\in\mathbb F_q$ 数中间下标 $l$ 使两个对应值之积为 $c$ 的次数。对掩码 $A_a,B_b$ 且 $ab=c$，其计数矩阵的多项式系数为 $A_a G B_b$，其中 $G_{rs}=\operatorname{Tr}_{A/K}(X^{r+s})$。因为在未知根坐标中评价系数矩阵 $C$ 给 $V C V^\top$，$V_{ij}=x_i^j$，而 $V^\top V=G$，故乘积已精确完成普通计数。对 $ab=c$ 求和即可。
* 计数在 $0,\ldots,N$，不同整数在特征 $p$ 下不同。将每种计数逐个作等值测试，再按 $c$ 乘该计数模 $q$ 的值归入相应掩码，最后逐项相加。这一步补上了特征变换，不能直接把特征 $p$ 下的矩阵幂读成 $M^q$。
* 对每列用迹统计每种标签的出现数，测试是否有一项达到 $N$。对应指示元与 $F$ 的 gcd 或其补集即给所求根子集的首一多项式。

所有表尺寸、循环数都为 $N,q$ 的多项式，幂次位长为 $O(\log Q)$。这个办法没有输入根序、在 $\mathbb F_q$ 上分解出的特征多项式或矩阵对角化结果。

[代码](obstruction.py)在 $K=\mathbb F_{13},q=3,\zeta=3$ 上用两份九次多项式系数执行这一步，再用第一份的真实提升结果对照全部 18 列。[结果](obstruction.json)中，第一份 $F=\prod_{j=0}^8(X-j)$ 的两个零列子集都为空。第二份 $\widetilde F=F(X)(X-10)/(X-8)$ 的首个子集仍为空，后一个子集恰只有 $X=10$，直接得到因子 $X+3$。这里仅比较两个零列判据，没有排除其它更便宜的分裂方法。第一份的所有起点在第 2、3 层都必需三次域，第 4、5 层都必需九次域。[实际除法后逐类取 Frobenius 的对照](descent.json)还给出了逐个非零障碍的分支标签和零次线性空间检查。
