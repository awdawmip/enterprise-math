# 退化素数 5 的参数提升

本篇将[同轮秩五的参数提升](../pi_residue/lifting.md)用于分母 $(-27)^n$ 的秩三问题。以下 $p=5$，$f^\circ=z^Y F$，$\mathcal D^\circ$ 如[二维商](singular.md)。我们分别跟踪系数 Gauss 赋值和参数零点的形式系数，最后使用[水平条件](horizontal.md)恢复整系数。

## 1. 两种降幂

令 $\mathbb L$ 为 $\mathbf Q_5(X)$ 关于 Gauss 赋值的完备化，赋值环 $\mathcal O$ 的剩余域为 $\mathbf F_5(X)$。$\mathbf Z_5\langle X\rangle$ 等距嵌入 $\mathcal O$。平移 $X\mapsto X+1$ 保持 Gauss 赋值，延拓到完备化。将 $f^\circ=\sum_n f_n(X)Y^n$ 看成 $\mathcal O\langle Y\rangle$ 的元素，[式 (27)](singular.md) 给出 $\nu(f_n)\ge5n/8-3$。

$\mathcal D^\circ Y^j$ 的 $Y^{j+3}$ 项相消，$Y^{j+2}$ 系数为
$$
 q_j(X)=j+3/2-2X ,
$$
它是 $\mathcal O$ 中的单位。按 $Y$ 降幂得
$$
 f^\circ=\mathcal D^\circ h^\circ+R,\qquad
 h^\circ\in\mathcal O\langle Y\rangle,\quad R\in\mathcal O[Y],\quad\deg_Y R<2 .
\tag{32}
$$
对输入 $f_n(X)Y^n$，商 $h_n^\circ$ 和余项 $R_n$ 均可写成
$$
 \frac{f_n(X)P_n(X,Y)}{\prod_{0\le j\le n-2}q_j(X)}
\tag{33}
$$
其中各自的 $P_n$ 都在 $\mathbf Z_5[X,Y]$ 内。商的 $Y$ 次数至多 $n-2$。这是因为逐次消去时每个首项分母至多用一次。

现在对每一个单独的 (33) 作 $X=0$ 的形式展开。写 $v_j=v_5(2j+3)$。固定 $k$，求 $X^k$ 系数至多损失
$$
 \beta_n+k\max_{j\le n-2}v_j\le n/4+O_k(\log(n+2))
$$
位，空集的最大值取零。每个倒数的常数项损失 $v_j$，额外分配的次数之和最多为 $k$。因此各固定次数的和
$h_{[k]}=\sum_n[X^k]h_n^\circ,\ R_{[k]}=\sum_n[X^k]R_n$
在 $\mathbf Q_5\langle Y\rangle$ 中收敛，且 $R_{[k]}$ 次数小于二。$h_{[k]}$ 的 $Y^l$ 系数只来自 $n\ge l+2$ 的项，赋值至少
$\inf_{n\ge l+2}\{3n/8-O_k(\log(n+2))\}\ge l/3-O_k(1)$。故 $h_{[k]}$ 满足[衰减条件 (29)](singular.md)。这给出
$$
 f^\circ=\mathcal D^\circ\!\left(\sum_{k\ge0}X^k h_{[k]}\right)
                      +\sum_{k\ge0} X^k R_{[k]}
 \quad\text{在 }\mathbf Q_5\langle Y\rangle[[X]]\text{ 中}.
\tag{34}
$$
每个参数次数上的 $Y$ 平移都连续。这里没有假定 $\mathbb L$ 的一般元素能在零点展开。

## 2. 先消去形式余项，再消去 Gauss 余项

假定 $R_{[j]}=0$ 已对 $j<k$ 成立，则
$$
 u_k=X^{-k}\left[f^\circ-\mathcal D^\circ
                   \left(\sum_{j<k}X^j h_{[j]}\right)\right]
$$
仍是两变量限制幂级数，因为 (34) 说明方括号被 $X^k$ 整除。$u_k$ 也在 $\mathscr K^\circ\otimes\mathbf Q_5$ 内，理由是差分项属于该核，所有终止点 $x_r$ 非零。由
$u_k(0,Y)=D_0 h_{[k]}+R_{[k]}$
满足 (29)，用[式 (31)](singular.md)及 $\pi(D_0 h_{[k]})=0$ 得 $R_{[k]}=0$。从 $k=0$ 起归纳，形式余项全为零。

对正整数 $k$，令
$$
 I_k=\{j\ge0:v_j>0,\ 3kv_j\ge j\},\qquad
 T_k(X)=\prod_{j\in I_k} q_j(X).
$$
有 $|I_k|\le3k/4+O(\log(k+2))$。事实上，若 $v_j=r\ge1$ 且 $j\in I_k$，则 $5^r\le6kr+3$，故 $r=O(\log(k+2))$。该层至多有 $3kr(5^{-r}-5^{-r-1})+2$ 个指标，从模 $5^r$ 的一个剩余类中去掉下一层即可。再用 $\sum_{r\ge1} r(5^{-r}-5^{-r-1})=1/4$。

考虑 $T_k R_n$，与 (33) 的分母先约去公共因子。余下每个分母指标都有 $k v_j\le n/3$。故在 $X=0$ 展开的 $0,\ldots,k$ 次系数赋值至少
$$
 5n/8-3-\beta_n-n/3\ge n/24-O(\log(n+2)).
\tag{35}
$$
这个下界与 $k$ 无关。

若 (32) 的 $R$ 非零，令 $e=\nu(R)$。取 $n_0$ 充分大，使 $n\ge n_0$ 时 $\nu(R_n)\ge e+1$ 且 (35) 的下界也至少为 $e+1$。那么有限和 $S=\sum_{n<n_0} R_n$ 的 Gauss 赋值恰为 $e$。对充分大的 $k$，$T_k S$ 中所有 $v_j>0$ 的分母都已消去。剩余分母在 $X=0$ 有单位常数。通分后，$5^{-e}T_k S$ 的分子整，故其 Taylor 系数均整，模五展开等于
$$
 (-2)^{|I_k|} X^{|I_k|}\,\overline{5^{-e}S}
 \quad\text{在零处的展开}.
$$
这里 $\overline{5^{-e}S}\in\mathbf F_5(X)[Y]$ 为固定的非零元素，零点或极点阶有限，因此有非零系数出现在 $|I_k|+O(1)\le k$ 次。然而 $\sum_n T_kR_n$ 的全部形式系数为零，(35) 又说明其尾部的前 $k+1$ 项均为零模 $5^{e+1}$。矛盾，故 $R=0$。

## 3. 参数分母的消去

令 $h=z^{-Y}h^\circ\in\mathcal O\langle Y\rangle$，则 $F=\mathcal D h$。由[水平式 (22)、(24)](horizontal.md)，
$$
 z A P_0\, q(X,Y+1)-B P_0(X,Y+1)\,q(X,Y)=0,
 \qquad q=P_0 h+\rho h(X+1,Y)+U .
$$
该算子对 $\mathcal O\langle Y\rangle$ 也单射。否则除去 $q$ 的共同 5 幂后约化，记所余非零多项式的 $Y$ 次数为 $j$。$Y^{j+6}$ 项相消，但 $Y^{j+5}$ 系数等于
$$
 (j-3+3/2-2X)\,[Y^j]\bar q ,
$$
在 $\mathbf F_5(X)$ 中非零。这里 $P_0$ 首一且次数三，$-3$ 来自其平移。故
$$
 P_0 h+\rho h(X+1,Y)=-U\in\mathscr A .
$$
左侧算子记为 $\mathcal S$。模五后，因 $\deg_Y\rho\le1$，若 $\bar h$ 非零，其最高次系数就是 $\overline{\mathcal S h}$ 的最高次系数，故在 $\mathbf F_5[X]$ 中。减去该项在 $\mathcal S$ 下的像并逐次降幂，得 $\bar h\in\mathbf F_5[X,Y]$。取整多项式 $h_0$ 提升 $\bar h$，则 $(h-h_0)/5$ 的 $\mathcal S$ 像仍在 $\mathscr A$ 中，因为 $\mathscr A\cap5\mathcal O\langle Y\rangle=5\mathscr A$。重复即得 $h\in\mathscr A$。以 $L=h/C$ 完成[精确式 (18)](exact.md) 在 $p=5$ 的证明。
