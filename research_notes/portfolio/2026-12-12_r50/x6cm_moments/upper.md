# 同向元组的上界

对[消去格的式 (5)](rays.md)求和。以下省略公因子 $Xu/d$，只须证明剩余和为 $O_{r,H}(\Psi_r(B,d))$。

## 一、低于六阶

固定所有 $g_i$，置 $G=\prod_i g_i^6$，$L=\operatorname{lcm}_i b_i$。以几何平均放大最小值，用[式 (3)](rays.md)，再放宽 $g_i\mid b_i$，所需的和至多
$$
\prod_i g_i^{-6/r}\sum_{b_i\le B}
\frac{(L,G)}{L}\prod_i b_i^{1/r}.
\tag{1}
$$

将 $[r]=\{1,\ldots,r\}$ 的每个非空子集 $S$ 配一个正整数 $c_S$。对每个素数 $\ell$ 的每一层 $1\le j\le v_\ell(L)$，将这个 $\ell$ 因子分给 $S=\{i:v_\ell(b_i)\ge j\}$。这样
$$
L=\prod_S c_S,\qquad b_i=\prod_{S\ni i}c_S,\qquad
(L,G)\le\prod_S(c_S,G).
$$
给定各 $c_S$ 即可恢复 $b_i$，故可以放宽到所有满足大小条件的 $c_S$。

先固定 $|S|\ge2$ 的因子，令 $M_i=B/\prod_{S\ni i,\,|S|\ge2}c_S$。求单元子集因子时用
$$
\sum_{c\le M_i} c^{1/r-1}(c,G)
\le\sum_{a\mid G}a\sum_{n\le M_i/a}(an)^{1/r-1}
\ll_r M_i^{1/r}\tau(G).
$$
其中 $\tau$ 为约数个数。乘完所有 $M_i^{1/r}$，式 (1) 分子中共享因子的幂正好消去，只余 $B$。每个共享因子再用 $\sum_{c\le B}(c,G)/c\le L_B\tau(G)$。共有 $2^r-r-1$ 个共享因子。故上界为
$$
\ll_r B L_B^{2^r-r-1}\prod_{i=1}^r
g_i^{-6/r}\tau(g_i^6)^{2^r-1}.
$$
用 $\tau(a b)\le\tau(a)\tau(b)$，以及对固定 $r$ 的 $\tau(g^6)^{2^r-1}\ll_{r,\varepsilon}g^\varepsilon$。后者可在充分大的素数幂处逐项与 $\ell^{j\varepsilon}$ 比较，有限个小素数的最大比值有限。$r<6$ 时对所有 $g_i$ 的和收敛。

## 二、六阶及以上的局部权重

换写 $b_i=g_i h_i$。固定 $h_i\le B$，标量范围为 $g_i\le M_i=B/h_i$。对 $\ell\mid\prod_i h_i$ 记
$$
e_i=v_\ell(h_i),\qquad t_i=\min\{v_\ell(g_i),\lceil e_i/5\rceil\}.
$$
这里对每个素数分别使用 $e_i,t_i$。令 $A=\max_i(e_i-5t_i)_+$，由[式 (4)](rays.md)有 $v_\ell(J)\ge A$，截断不改变正部。另有一个须保留的首阶改进。若只有一个 $e_i>0$，且 $1\le e_i\le5$，$t_i=1$，$e_i>a_\ell(d)$，则未截断的 $v_\ell(g_i)=1$ 时将 $A$ 改为 $1$。为保留这一信息，在这个情形将 $t_i=1$ 拆为两项，实际赋值为 1 的一项用改进后的 $A=1$，实际赋值至少为 2 的一项用 $t_i=2,A=0$。这样每项仍保留 $v_\ell(g_i)\ge t_i$ 及 $v_\ell(J)\ge A$。以下使用拆分后的数值。

对给定各素数的分项，$g_i$ 必为 $H_i=\prod_\ell \ell^{t_i}$ 的倍数。放宽成只检验这些整除条件。以几何平均放大 $\min_i h_i/g_i^5$，用
$$
\sum_{\substack{g_i\le M_i\\ H_i\mid g_i}} g_i^{-5/r}
\ll_r M_i^{1-5/r}/H_i
$$
可知对 $g_i$ 求和后，剩余项为
$$
\ll_r B^{r-5}\prod_i h_i^{-(1-6/r)}
\prod_{\ell\mid\prod h_i}\ell^{-A-\sum_i t_i}.
\tag{2}
$$
权重的局部指数 $n=A+\sum_i t_i\ge1$。给定 $n$，每个 $t_i\le n$，$e_i\le A+5t_i\le 5n$，故局部项数至多 $O_r((1+n)^{2r})$。特别地 $n\ge2$ 的局部权重总和为 $O_r(\ell^{-2})$，在所有素数上可乘出绝对常数。

当 $r\ge7$，每个出现的素数另有 $\ell^{-(1-6/r)}$ 或更小的权重。对所有 $h_i$ 和各分项直接放大为收敛的 Euler 乘积，得到 $O_r(B^{r-5})$。

## 三、六阶的尺度限制

现在 $r=6$。式 (2) 还可乘上
$$
\left(\min_i h_i/\max_i h_i\right)^{1/10}.
\tag{3}
$$
为此按 $2^{-j_i-1}M_i<g_i\le2^{-j_i}M_i$ 分箱，$j_i\ge0$。每箱的倍数个数至多 $2^{-j_i}M_i/H_i$。只用几何平均时，式 (2) 的该箱上界已含额外的 $O(2^{-\sum_i j_i/6})$。令 $z_i=h_i/g_i^5$，有
$$
\frac{\min z_i}{(\prod z_i)^{1/6}}
\le(\min z_i/\max z_i)^{1/6}
\ll\frac{\min h_i}{\max h_i}\,2^{5\max j_i/6}.
$$
这是因为 $z_i\asymp h_i^6 B^{-5}2^{5j_i}$。左侧也不超过 1，故可用右侧的 $1/10$ 次幂。对 $j_i$ 求和仍然收敛，得式 (3)。

局部指数 $n=1$ 只有下列两类。

- $A=1$ 且全部 $t_i=0$。非空集合 $S$ 内的 $e_i=1$，其余为 0，故有 $2^6-1$ 种选择。
- $A=0$ 且恰有一个 $t_i=1$。只能是该位置 $1\le e_i\le a_\ell(d)$，其余为 0。故有 $6a_\ell(d)$ 种选择。前节特意拆分赋值，保证了此处确实能用实际包含关系。

把第一类中 $|S|=1$ 的素数暂时移开。余项在所有 $\ell\le B$ 上的总权重至多
$$
\prod_{\ell\le B}\left(1+\frac{57+6a_\ell(d)}{\ell}+O(\ell^{-2})\right)
\ll L_B^{57} P_d(B)^6,
$$
由 Mertens 估计及 $0\le a_\ell(d)\le5$ 得到。

固定以上余项，每个 $h_i$ 现为固定的 $h_i^0$ 乘一个单元因子 $c_i$，来自暂时移开的素数，权重 $1/c_i$。放宽成任意 $c_i\le B/h_i^0$。按 $2^{s_i}\le h_i^0 c_i<2^{s_i+1}$ 分组，每组倒数和 $\ll1$。式 (3) 使六个单元因子的总权重至多
$$
\ll \sum_{0\le s_i\le\log_2 B}
2^{-(\max s_i-\min s_i)/10}
\ll L_B .
$$
最后一步固定最小值，对跨度乘以至多六次的多项式再求和。由式 (2) 得六阶上界 $O(B L_B^{58}P_d(B)^6)$。如果从头到尾只用几何平均，则这六个自由尺度会多给五个对数因子。
