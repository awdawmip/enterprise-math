# 模型、参数和计数工具

## 冻结对象

取 $\zeta=\exp(2\pi i/7)$，$\mathcal O=\mathbb Z[\zeta]$。在 $1,\zeta,\ldots,\zeta^5$ 的整数坐标上用原六维欧氏长度 $\|z\|^2=Q(z)$。$U$ 是额外的乘 $\zeta$ 作用。沿用[全指数旗标](../../../x6_all_index_flags_and_minimum_future_information_20260910.md)，每个有理素数 $p$ 固定一个上方素理想 $P_p$，设 $f_p=\operatorname{ord}_7(p)$，例外为 $f_7=1$。

若 $v_p(N)=r f_p+s$，先要求 $z\in P_p^r$。当 $0<s<f_p$，在 $P_p^r/P_p^{r+1}$ 取剩余向量 $w$，还要求同一非零对偶射影种子 $\ell_{p,r}$ 消去
$$
K_s(w)=\operatorname{span}(w,Uw,\ldots,U^{s-1}w).
$$
对固定整数 $z$ 要逐素数、逐层在相应商中计算。所有要求合在一起给出 $M(N)$。种子表确定后，所有正整数共用这一张表。在每个块中独立均匀抽取实际好集合 $G_{p,r}$ 的一条种子直线，它需要同时通过**该块全部中间层**的最短长度门槛
$$
\lambda_1\big(M(p^{r f_p+j})\big)\ge p^{(r f_p+j)/6}/\sqrt{42}
\quad(1\le j<f_p).
$$
取[原正概率柱集](../../../x6_frozen_seed_density_one_extension_20260910.md)上已经固定的四项。坐标是项目对应块的对偶基系数。

| $(p,r)$ | 系数 |
| --- | --- |
| $(2,0)$ | $(1,1,1)$ |
| $(3,0)$ | $(1,2,2,2,1,0)$ |
| $(13,0)$ | $(1,2)$ |
| $(2,1)$ | $(0,1,0)$ |

由[可调门槛 T1](../../../x6_tunable_geometry_and_second_moment_barrier_20260911.md)取原参数 $1/2$，好集合密度至少 $123/128$。记 $a=128/123$。本包所有概率都指上述固定正门槛的选择测度。任意额外有限个好种子锁定也可通过条件化正概率柱集保留。全局证明对小素数选择一致的地方会明确写出。没有按 $N$、$k$ 或参数重新选择种子。

用到三条旧性质。

1. $[\mathcal O:M(N)]=N$，$M(u)\cap M(v)=M(\operatorname{lcm}(u,v))$，特别地整除给出反向包含。任一指数 $b$ 的加性子格含 $b\mathcal O$。
2. [理想界](../../../x6_cyclotomic_shape_control_and_index_gate_20260910.md)给出绝对域范数 $\operatorname{Nm}(z)=[\mathcal O:(z)]\le (7Q(z)/6)^3$，非零理想 $J$ 的 $\lambda_1(J)\ge\sqrt{6/7}\,[\mathcal O:J]^{1/6}$，$\lambda_6(J)\ll[\mathcal O:J]^{1/6}$。因此开球内非零理想点数至多 $C R^6/[\mathcal O:J]$，半径 $R$ 任意。确实，$R\le\lambda_1$ 时为零，否则用半径 $\lambda_1/2$ 的不交球。
3. 非零 $w$ 的 $K_s(w)$ 维数为 $s$。全对偶种子均匀时的通过概率为 $(p^{f_p-s}-1)/(p^{f_p}-1)<p^{-s}$。在好集合上至多 $a p^{-s}$。零剩余恰要求 $z\in P_p^{r+1}$，通过概率为 1。[混合短向量推导](../../../x6_seed_geometry_and_mixed_prime_tradeoff_20260910.md)同时保留这两种情况。

## 参数

取 $X=2^k$，正整数 $k\to\infty$，$L=\log k$。除 $\log_2$ 外均为自然对数。取任意固定整数 $H\ge1$，对
$$
1\le B\le k^H,\quad B\in\mathbb Z,\qquad k^{-H}\le u\le k^H
$$
研究二进区间内的坏起点个数
$$
C_k(B,u)=
\#\{X\le N<2X:\text{存在整数 }1\le b\le B,\,
\lambda_1(M(bN))<(Xub)^{1/6}\}.
\tag{1}
$$
便于证明起见，将常数和几何损失都收在 $u$ 内。令
$$
\delta=1-\frac{1+\log\log 2}{\log 2},\qquad
F(v)=\frac1{(1+\log v)^\delta(1+\log(1+\log v))^{3/2}},\quad v\ge1.
\tag{2}
$$
目标是 $C_k(B,u)\asymp_H X\min(1,uB F(B))$。$F(B)\gg_H L^{-2}$，且 $v\in[\sqrt B,B]$ 时 $F(v)\asymp F(B)$。这些弱界会用于吸收误差。固定 $H$ 时以下隐常数允许依赖 $H$。

## 格点与同余

若满秩格 $\Lambda$ 含六个长度 $\le h$ 的线性无关向量，则覆盖半径至多 $3h$，由对应子格的平行六面体舍入即得。对任一平移类，在半径 $R\gg h$ 的开球内有
$$
\#((v+\Lambda)\cap B_R)
=\frac{V_6R^6}{\det\Lambda}\big(1+O(h/R)\big),\qquad V_6=\pi^3/6.
\tag{3}
$$
平移格的 Voronoi 胞腔镶嵌将体积夹在半径 $R\pm3h$ 的球之间，界对开闭边界都适用。若去掉原点，可另计至多 1 的误差。

当 $[\mathcal O:J]=D$ 且 $(D,d)=1$，取 $\Lambda=M(d)\cap J$。指数为 $dD$，且含 $dJ$。故式 (3) 可用 $h\ll d D^{1/6}$。若再按与 $dD$ 互素的整数 $v$ 分成模 $v\mathcal O$ 的各类，则 $\Lambda\to\mathcal O/v\mathcal O$ 满，核为 $v\Lambda$，可用 $h\ll v d D^{1/6}$。同一估计在互素素理想的商上通过合并剩余类成立。

## 素数估计

使用固定模数 7 的等差素数定理及 Mertens 估计。对由模七的若干可逆类组成的素数集 $\mathcal S$，记类数除以 6 为 $\sigma$。允许有限个例外。用到的形式是
$$
\sum_{\substack{p\le Z\\p\in\mathcal S}}\frac1p
=\sigma\log\log Z+O(1),\qquad
\prod_{\substack{y<p\le Z\\p\in\mathcal S}}(1-1/p)^{-1}
\asymp(\log Z/\log y)^\sigma,\quad Z\ge y\ge2.
\tag{4}
$$
第一式也可由 Dirichlet 的非主角色 $L(1,\chi)\ne0$ 直接推出。在 $s=1+1/\log Z$ 处展开 Euler 乘积，取对数并用角色正交，得 $\sum_{p\in\mathcal S}p^{-s}=\sigma\log\log Z+O(1)$。由 Chebyshev 界，$p\le Z$ 处换成 $1/p$ 所付 $\sum_{p\le Z}(\log p)/(p\log Z)=O(1)$。尾部 $\sum_{p>Z}p^{-s}\ll\int_Z^\infty t^{-s}\,dt/\log t=O(1)$。第二式再用 $\sum_p p^{-2}<\infty$。

一个常用上界适用于非负乘法函数 $h(1)=1$ 且 $h(p^i)\le2$（$i\ge1$）。有
$$
\sum_{n\le T} h(n)\ll\frac{T}{\log T}
\prod_{p\le T}\left(1+\sum_{i\ge1}\frac{h(p^i)}{p^i}\right),\qquad T\ge2.
\tag{5}
$$
把左边乘 $\log T$，分成 $\log n$ 与 $\log(T/n)$ 两项。第一项按 $n=v p^i,\ p\nmid v$ 展开 $\log n$ 为各精确素幂的 $i\log p$ 之和。Chebyshev 界给 $\sum_{p^i\le t} i\log p\ll t$，因为 $i\ge2$ 的和至多为 $O(\sqrt t\log^2(2t))$。故第一项 $\ll T\sum_{v\le T}h(v)/v$。第二项由 $\log(T/n)\le T/n$ 有相同上界。对非负和用 Euler 乘积放大便得式 (5)。这些是经典估计，未作原创主张。
