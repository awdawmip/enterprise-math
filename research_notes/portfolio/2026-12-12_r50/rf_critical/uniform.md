# 固定环长与块宽时，三种判停事件有共同的有限时域

**定理。** 固定 $4\mid n$，$s\mid n$，$s,n/s\ge2$。对[冻结题](../../../../research_tasks/RTASK-RF-NONLINEAR-SCALE-DEFECT-20260927.md)的全部有理输入和所有有理 $0<\lambda\le1$，存在可计算整数 $B(n,s)$。至迟到第 $B(n,s)$ 步，已出现块均值分离、整场合并或两场均为 $s$ 周期之一。若先前已分离，后续合并或取得周期不抹掉这一证据。

以下给出构造。先确定全历史匹配的多项式检验时域 $L$。再对一个实半代数集作有限的连通解析胞腔分解，记所用胞腔总数为 $M$，则可取
$$
B(n,s)=\max\{L,(2n+1)M\}.
$$
此为有效性结论，所需的计算可能极大。本包未执行一般理想计算或柱形代数分解。

## 一、只需排除有限个无理数

为了用实代数几何，先把有理输入的判别定理扩到一个足够大的半代数定义域。记 $c=\lambda\mu$，$\mu$ 为公共均值。当 $0<c<1$，令 $r=c/(1-c)$。对每个非平凡的 $(n/s)$ 次单位根 $\sigma$，取
$$
I=\{\xi:\ \xi^s=1,\ \xi\ne1\},\qquad J=\{\zeta:\ \zeta^s=\sigma\}.
$$
列出下列有限多条关于 $r$ 的方程，$\xi,\xi'\in I$、$\zeta,\zeta',\omega\in J$。
$$
\begin{aligned}
(\xi+\zeta-1-\omega)+r(\xi\zeta-\omega)&=0,\\
(\xi+\zeta-\xi'-\zeta')+r(\xi\zeta-\xi'\zeta')&=0
\qquad ((\xi,\zeta)\ne(\xi',\zeta')).
\end{aligned}
$$
它们正是[乘积序列引理](../rf_rigidity/spectra.md)中非临界值下乘积与单底数、两个不同乘积相等的条件。没有一条恒等。若一次项和常数项同时为零，和与积相同迫使相应无序对相同，第一式违反 $\xi,\zeta\ne1$，第二式违反 $I\cap J=\varnothing$ 和有序对不同。

将这些方程的所有**正实无理**根按 $r\mapsto r/(1+r)$ 映射到 $c$，所得集合记为 $E$。它有限，均为实代数数，可用分圆域运算与实根隔离给出定义。$E$ 不含任何有理数。此处只是保守地排除一批候选值，未证明排除点一定出现反例。

现在允许任意实输入和实步长，只要求 $c\notin E$。

- 若 $\mu=0$ 或 $\mu=1$，初态由均值确定。
- 若 $c$ 为有理数且非临界，[原证明](../rf_rigidity/local.md)只在[代数引理](../rf_rigidity/spectra.md)中需要 $c$ 的有理性。差分、收缩和回溯部分均对实输入和实步长成立。
- 若 $c$ 为无理数且不在 $E$，底数全非零，且同一 $\sigma$ 下所有乘积互异，也不等于单底数。直接用 Vandermonde 引理排除[局部证明式 (5)](../rf_rigidity/local.md)即可。
- 临界值 $c=1/2$ 下，[偶宽](../rf_rigidity/local.md)和[奇宽](critical.md)的证明都允许实输入与实步长。

因此在这个实范围内，始终匹配蕴含最终合并或最终都是 $s$ 周期。

## 二、全匹配集和事件集

写 $x=(u,v,\lambda)\in\mathbb R^{2n+1}$，多项式映射 $A x=(F_\lambda u,F_\lambda v,\lambda)$，$D(x)=Q_su-Q_sv$。在 $\mathbb Q[x]$ 中，令 $I_k$ 由 $D(A^j x)$ 的所有坐标、$0\le j\le k$ 生成。按 Hilbert 基定理，存在 $L$ 使 $I_{L+1}=I_L$，可以用 Gröbner 基逐步检验得到。此时回拉 $f\mapsto f\circ A$ 保持 $I_L$，所以所有更晚的坐标也在 $I_L$ 内。

令 $\mathcal S$ 由以下条件给出。

- $u,v\in[0,1]^n$，$0<\lambda\le1$。
- $D(A^j x)=0$ 对 $0\le j\le L$ 都成立。
- $c=\lambda\sum_i u_i/n\notin E$。

这是实半代数集。由第二条等价于全历史匹配、平均守恒与区间不变性，$A\mathcal S\subseteq\mathcal S$。再定义代数集
$$
\mathcal Z=\{u=v\}\ \cup\
\{S^s u=u,\ S^s v=v\},
\qquad (Su)_i=u_{i-1}.
$$
它在全空间都满足 $A\mathcal Z\subseteq\mathcal Z$。由第一节，
$\mathcal S\subseteq\bigcup_{t\ge0} A^{-t}\mathcal Z$。

## 三、从逐点有限变成统一有限

用实代数几何的解析胞腔分解定理，将 $\mathcal S$ 分为 $M$ 个连通的实解析半代数流形 $C_i$，允许零维。这里可用有效的柱形代数分解。所需形式是对有限多个实代数系数多项式同时按符号分胞，截面由实根给出，层间取开带。细分使非恒零的纤维多项式次数与其不同根的重数模式固定，在截面上重数 $a$ 的根是第 $a-1$ 阶导数的单根，故由隐函数定理局部解析。恒零纤维不增加截面。由基底逐维构造得到连通解析胞腔。

每个 $C_i$ 由闭子集 $C_i\cap A^{-t}\mathcal Z$ 可数覆盖。连通实解析流形局部紧，按 Baire 类别定理，其中至少一个集合具有相对内点。定义该集合的多项式在 $C_i$ 上实解析，故由解析恒等原理在整个 $C_i$ 上为零。于是对某个 $t_i$，$A^{t_i} C_i\subseteq\mathcal Z$。取实 Zariski 闭包 $X_i=\overline{C_i}^{\,Z}$ 后仍有 $A^{t_i} X_i\subseteq\mathcal Z$。$X_i$ 不可约，因为两个多项式的积若在连通解析流形 $C_i$ 上恒零，其中至少一个必在上面恒零。

## 四、用维数把步数写出来

由于 $A\mathcal S\subseteq\mathcal S$ 且 $A$ 为多项式，$A X_i\subseteq\bigcup_{j=1}^M X_j$。不可约集的连续像仍不可约，因此对每个 $i$ 可选一个 $j$，使 $A X_i\subseteq X_j$。沿这个有向图，从任一 $i$ 走 $\tau$ 步后进入长 $\ell$ 的环，$\tau+\ell\le M$。

记进入环时的集合为 $X$，$A^\ell X\subseteq X$。考虑下降链
$$
Y_k=\overline{A^{k\ell}X}^{\,Z}.
$$
各项都不可约，且 $Y_{k+1}=\overline{A^\ell Y_k}^{\,Z}$。若某两相邻项相同，以后便稳定。若为真包含则维数严格下降，起始维数至多 $2n+1$。故 $Y_{2n+1}$ 已稳定。第三节说明 $X$ 的像迟早进入 $\mathcal Z$，又 $\mathcal Z$ 代数闭且正向不变，故稳定项包含于 $\mathcal Z$。初始胞腔至迟在
$$
\tau+\ell(2n+1)\le M(2n+1)
$$
步后进入该事件集。若初态读数在前 $L$ 步还未分离，则在题设有理域内必属于 $\mathcal S$，已证所需结论。
