# 从参数的逐阶消失到两变量整除

本篇完成 [定理一](transfer.md) 在 $p=5$ 时的证明。问题在于按 $Y$ 降幂的首项系数可能在 $X$ 的整圆盘内有零点，不能直接把 [四维商](singular.md) 的结论当成整圆盘上的恒等式。以下先用系数衰减控制分母个数，再用 [水平条件 (13)](horizontal.md) 排除余下的参数分母。

## 1　两种意义下的降幂

令 $\mathbb L$ 为 $\mathbf Q_5(X)$ 关于系数 Gauss 赋值的完备化。多项式的赋值是各系数的最低赋值，有理函数的赋值是分子与分母赋值之差。其赋值环 $\mathcal O$ 的剩余域为 $\mathbf F_5(X)$。嵌入 $\mathbf Z_5\langle X\rangle\hookrightarrow\mathcal O$ 保持赋值，平移 $X\mapsto X+1$ 也保持赋值。

沿用 (2) 的 $F$，设
$$
 f^\circ=z^Y F=\sum_{n\ge0} f_n(X)Y^n.
$$
由 (6)，$f_n\in\mathbf Z_5\langle X\rangle$ 且 $\nu(f_n)\ge5n/8-5$。在 $\mathcal D^\circ Y^j$ 中，$Y^{j+5}$ 的系数为零，$Y^{j+4}$ 的系数为
$$
 q_j(X)=j+5/2+\delta X,\qquad
 \delta_{\rm A}=-3,\quad\delta_{\rm B}=-2.
 \tag{25}
$$
因此 $q_j$ 是 $\mathcal O$ 中的单位。逐项对 $Y^n$ 降幂，再乘 $f_n$ 求和，得到
$$
 f^\circ=\mathcal D^\circ h^\circ+R,\qquad
 h^\circ\in\mathcal O\langle Y\rangle,\qquad R\in\mathcal O[Y],\quad
 \deg_Y R<4 .
 \tag{26}
$$
这个等式目前只在 $\mathbb L$ 上使用。记第 $n$ 项对 $R$ 的贡献为 $R_n$，对 $h^\circ$ 的贡献为 $h_n^\circ$。在有限多项式除法中每个首项分母只用一次，故
$$
 R_n=\frac{f_n(X)P_n(X,Y)}{\prod_{0\le j\le n-4} q_j(X)},\qquad
 h_n^\circ=\frac{f_n(X)Q_n(X,Y)}{\prod_{0\le j\le n-4} q_j(X)}
 \tag{27}
$$
其中 $P_n,Q_n\in\mathbf Z_5[X,Y]$，$\deg_Y Q_n\le n-4$，$n<4$ 时 $Q_n=0$。此处取空积为一。

还可对 **每个单独的 (27)** 在 $X=0$ 形式展开，随后对固定的 $X^i$ 系数求和。写 $v_j=v_5(2j+5)$。因为 $q_j(0)\ne0$，将 (27) 展开到次数 $i$ 至多损失
$$
 \beta_n+i\max_{0\le j\le n-4}v_j
 \le n/4+O_i(\log(n+2))
$$
位，空集的最大值取零。这里利用 (20)，以及每个倒数的常数项损失 $v_j$ 位，求 $i$ 次项时额外分配的总次数为 $i$。故各固定次数的和收敛。记
$$
 h_{[i]}(Y)=\sum_n [X^i]h_n^\circ,\qquad
 R_{[i]}(Y)=\sum_n [X^i]R_n .
$$
有 $\deg R_{[i]}<4$，而 $h_{[i]}$ 的 $Y^k$ 系数赋值至少
$$
 \inf_{n\ge k+4}\{3n/8-O_i(\log(n+2))\}\ge k/3-O_i(1).
$$
所以 $h_{[i]}$ 满足 [四维商的衰减条件 (21)](singular.md)。逐项比较得到形式等式
$$
 f^\circ=\mathcal D^\circ\left(\sum_{i\ge0}X^i h_{[i]}(Y)\right)
                 +\sum_{i\ge0}X^i R_{[i]}(Y)
       \quad\text{于 }\mathbf Q_5\langle Y\rangle[[X]] .
 \tag{28}
$$
这里的平移 $Y\mapsto Y+1$ 在每个固定的 $X^i$ 层连续。(28) 没有对 $\mathbb L$ 定义一个在零点取 Taylor 级数的映射。

## 2　余项的全部形式系数消失

用 (24) 归纳证明 $R_{[i]}=0$。假设在 $i<k$ 时已经成立，令
$$
 u_k=X^{-k}\left[f^\circ-
        \mathcal D^\circ\left(\sum_{i<k}X^i h_{[i]}\right)\right].
$$
由 (28)，方括号可被 $X^k$ 整除，$u_k$ 仍是 $\mathbf Q_5$ 上的两变量限制幂级数。又 $f^\circ\in\mathscr K^\circ$，减去的是差分项，除以 $X^k$ 时各终止点 $x_m$ 均不为零。因此 $u_k\in\mathscr K^\circ\otimes\mathbf Q_5$。在 $X=0$ 取值即
$$
 u_k(0,Y)=D_0 h_{[k]}+R_{[k]}.
$$
它满足 (21)，因平移 $Y\mapsto Y+1$ 保留此条件。由 (24) 及 $\pi(D_0 h_{[k]})=0$，得到 $R_{[k]}=0$。从 $k=0$ 开始即可。

## 3　有限清分母

现在证明 (26) 中的 $R$ 在 $\mathbb L$ 内也为零。这里须控制两种收敛中的分母，单靠第 2 节的形式结论还不够。

对每个正整数 $k$ 定义有限集和多项式
$$
 I_k=\{j\ge0:v_j>0,\ 3kv_j\ge j\},\qquad
 T_k(X)=\prod_{j\in I_k}q_j(X).
$$
有
$$
 |I_k|\le3k/4+O(\log(k+2)).
 \tag{29}
$$
确实，若 $j\in I_k,\ v_j=r$，则 $5^r\le2j+5\le6kr+5$，故 $r=O(\log(k+2))$。在 $0\le j\le3kr$ 中满足 $v_j=r$ 的个数至多
$$
 3kr(5^{-r}-5^{-r-1})+2 ,
$$
因为 $2j+5\equiv0\bmod 5^r$ 是一个剩余类，去掉下一级即可。对 $r\ge1$ 求和，用 $\sum r(5^{-r}-5^{-r-1})=1/4$ 即得 (29)。同时
$$
 T_k(X)\bmod5=\bar\delta^{|I_k|}X^{|I_k|}.
$$

考虑 $T_k R_n$。消去公共因子后，剩余分母中每个 $q_j$ 都满足 $kv_j\le n/3$。所以其零点形式展开的前 $k+1$ 项，即次数 $0,\ldots,k$，系数赋值统一至少
$$
 5n/8-5-\beta_n-n/3\ge n/24-O(\log(n+2)).
 \tag{30}
$$
未约去的分子因子全是整多项式，不增加损失。这个估计与 $k$ 无关。

若 $R\ne0$，令 $e=\nu(R)$。选 $n_0$ 大到使 (30) 对 $n\ge n_0$ 至少为 $e+1$，并且 $\nu(R_n)\ge e+1$。令 $S=\sum_{n<n_0}R_n$，则 $\nu(S)=e$。在 $k$ 充分大时，有限和 $T_k S$ 中所有满足 $v_j>0$ 的分母因子均已消去。剩余的 $q_j$ 在 $X=0$ 有单位常数项。

此时 $5^{-e}T_k S$ 的 Taylor 系数都整，而且其模五展开正是
$$
 \bar\delta^{|I_k|} X^{|I_k|}\overline{5^{-e}S}\quad
         \text{在 }X=0\text{ 的展开}.
 \tag{31}
$$
为见这一点，可把有限和通分到同一个由单位常数项因子组成的分母。该分母的 Gauss 赋值为零，故分子也整，可逐项展开及约化。这里 $\overline{5^{-e}S}$ 是 $\mathbf F_5(X)[Y]$ 中一个固定非零元，它在零处只有有限阶零或极点。由 (29)，(31) 的某个非零系数的次数为 $|I_k|+O(1)\le k$。

但第 2 节说 $\sum_n T_k R_n$ 的每一个形式系数为零，且 (30) 已保证在前 $k+1$ 项中尾和被 $5^{e+1}$ 整除。因此 (31) 的前 $k+1$ 项必全为零，矛盾。这证明 (26) 中 $R=0$。

## 4　水平条件恢复整圆盘

令 $h=z^{-Y}h^\circ\in\mathcal O\langle Y\rangle$。已经得到 $F=\mathcal D h$。为证明 $h$ 属于 $\mathscr A$，在 $\mathbb L$ 上使用 [水平差分 (10)、(13)](horizontal.md)，清分母后有
$$
 \begin{aligned}
 A(X,Y)P(X,Y) q(X,Y+1)-B(X,Y)P(X,Y+1)q(X,Y)&=0,\\
 q&=P h+\rho h(X+1,Y)+U .
 \end{aligned}
$$
右边定义中 $U\in\mathscr A$。平移 $X\mapsto X+1$ 对 $\mathbb L$ 有意义，且保持 $\mathcal O$。

上面第一行对 $q\in\mathcal O\langle Y\rangle$ 仍是单射。若 $q\ne0$，除去公因子 $5^{\nu(q)}$ 并约化，令 $j$ 为所余多项式的 $Y$ 次数。因 $z\equiv1$，$Y^{j+8}$ 系数消失，但 $Y^{j+7}$ 系数为
$$
 \gamma\,(j-3+5/2+\delta X)\,[Y^j]\bar q,\qquad
 \gamma_{\rm A}=2,\quad\gamma_{\rm B}=1 .
$$
此处 $\bar q$ 表示除去公共因子后的约化，$\gamma$ 是 $P$ 的 $Y^3$ 系数。式中 $-3$ 来自 $P(X,Y+1)$ 的平移。由 (25)，这在 $\mathbf F_5(X)$ 中非零，矛盾。因此
$$
 P h+\rho h(X+1,Y)=-U.
 \tag{32}
$$

设 $S h=P h+\rho h(X+1,Y)$。如果 $S h\in\mathscr A$，则 $\bar h\in\mathbf F_5[X,Y]$。确实，$\bar h$ 已在 $\mathbf F_5(X)[Y]$ 中，$P$ 关于 $Y$ 首项系数 $\gamma$ 是常数单位，而 $\rho$ 关于 $Y$ 至多一次。故 $\bar h$ 的最高次系数由 $S h$ 约化的最高次系数除以 $\gamma$ 得到，属于 $\mathbf F_5[X]$。减去这一项在 $S$ 下的像，再降一次即可得到全部系数。

取整多项式 $h_0$ 提升 $\bar h$，则 $(h-h_0)/5\in\mathcal O\langle Y\rangle$，其 $S$ 像仍在 $\mathscr A$，因为 $\mathscr A\cap 5\mathcal O\langle Y\rangle=5\mathscr A$。从 (32) 开始反复提升，得 $h\in\mathscr A$。于是 $L=h/C\in\mathscr A$，完成 (3)。

这个论证使用 $F$ 的水平条件来清除参数分母。它没有证明 $p=5$ 时任意公共核元素都在 $\mathcal D\mathscr A$ 中。
