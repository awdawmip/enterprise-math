# 全整数一阶矩和平均乘数重数

[混合族](moments.md)已给出 $\gg Xu B$ 的一阶下界，对期望及几乎每张永久表都成立。以下证明同阶上界。只讨论[本包范围](README.md) $k^{-H}\le u\le1$，$1\le B\le k^H$。

沿用[全整数分层](../x6cm_global/split.md)，令
$$
L=\log k,\qquad y=k^{20H+100},\qquad R_b^6=Xub .
$$
若某个 $p>y$ 有 $p^2\mid N$，或 $N$ 的 $y$ 光滑部分 $d>e^{L^{5/2}}$，这样的起点数为 $O(X/y)+O_J(X k^{-J})$，其中 $J$ 可任取固定正数。每个起点至多贡献 $B$。其余起点写成 $N=dD n$，$D$ 是所有剩余度一的大素数之积，$n$ 是所有其他大素数之积，$Dn$ 平方自由。只要某个乘数有实际见证在某个 $p\mid n$ 上给出零剩余，该起点的全部贡献可用 $B$ 乘[零剩余起点上界](../x6cm_global/split.md)估计。这里先用见证属于 $M(N)$ 且半径至多 $(XuB)^{1/6}$。故这些乘数的期望总数 $\ll X u B^2 k^2/y$，超过 $Xk^{-H-2}$ 的概率 $\ll k^{3H+4}/y$。

## 一、大活动部分

只计 $n>e^{L^3}$ 且在 $n$ 上剩余全非零的见证所对应的乘数。给定所有 $p\le y$ 的种子。固定 $d,D$，令 $T=X/(dD)$。用[大活动部分式 (2) 至 (6)](../x6cm_global/large.md)，把组上端 $v$ 换成单个 $b$，把“组内至少一个乘数可用”换为 $A_b=\{z\in M(db)\}$，在 $M(d)\cap J_D$ 的非零半径 $R_b$ 开球中平均。由于 $R_b/(dD^{1/6})\ge T^{1/8}$ 且 $b\le k^H$，相对指数为 $b$ 的格给出 $\Pr_z(A_b)\ll1/b$。故原来的筛选权重偏差 $S(z)$ 仍满足
$$
\mathbb E_z\,1_{A_b}\exp(S(z))
\ll 1/b+k^2/\sqrt y \ll 1/b .
$$
这里用 $\mathbb E_z S^2\ll1/y$ 和 $\exp(S)\ll k^2$，没有引入独立假设。

因开球点数 $\ll Xub/(dD)$，$1/b$ 恰消去半径中的 $b$。对单个 $b$，固定 $d,D$ 的条件期望贡献至多
$$
\ll\frac{Xu}{dD(\log T)^{1/6}(\log y)^{5/6}} .
$$
照[大活动部分式 (8)](../x6cm_global/large.md)求和，得到 $\ll Xu$。再对 $b\le B$ 求和即得 $\ll XuB$。

## 二、小活动部分

设 $n\le e^{L^3}$，令 $m=dn\le M=e^{2L^3}$，$N=mD$。给定 $b$ 及实际见证 $z$，有
$$
z\in M(mb)\cap J_D,\quad Q(z)^3<Xub,\quad
(z)=J_D\mathfrak c,\quad h=[\mathcal O:\mathfrak c]\le M'=e^{3L^3}.
$$
最后一项用 $h\ll mub$。给定 $b,m,\mathfrak c,z$ 可唯一恢复 $D$。格 $M(mb)\cap\mathfrak c$ 的指数至少为 $\operatorname{lcm}(mb,h)$，含 $mbh\mathcal O$，故其非零短点数
$$
\ll Xub\,\frac{(mb,h)}{mbh}
\le Xu\,\frac{(m,h)(b,h)}{mh}.
\tag{1}
$$

如[原小活动部分](../x6cm_global/small.md)，对每个 $e^{4L^3}<p<X^{1/5000}$ 且 $p\equiv1\bmod7$，在六个上方素理想中指定一个未选素理想 $Q_p\ne P_p$。给定分解的 $z$ 不能属于任何这样的 $Q_p$。此处将中心矩阶数从 100 提到 160。至多 160 个素数的积 $v\le X^{160/5000}$，且
$$
v mbh/R_b\le X^{160/5000-1/6+o(1)}\ll X^{-1/10}.
$$
$p>mb,h$，故各指定素理想的同时命中格指数相对增大 $v$ 倍，核格含 $vmbh\mathcal O$。同一格点界给联合命中比例 $(1+O(X^{-1/10}))/v$。设 $\mu=\sum 1/p\asymp L$，$\xi_p=1_{\{z\in Q_p\}}$。按重复下标展开，和独立 Bernoulli 模型的差 $\ll X^{-1/10}(1+\mu)^{160}$。独立项须每个下标至少出现两次，至多 80 个不同下标，故中心矩 $\ll(1+\mu)^{80}$。全未中比例 $\ll L^{-80}$。这项估计对所有表一致。

式 (1) 乘筛后比例求和。对 $m$ 有 $\sum_{m\le M}(m,h)/m\le(1+\log M)\tau(h)$，范数 $h$ 的理想数至多 $\tau_6(h)$，且 $\tau(h)\tau_6(h)\le\tau_{12}(h)$。这里可先对全部乘数求和，
$$
\sum_{b\le B}(b,h)\le\sum_{a\mid h}a\lfloor B/a\rfloor\le B\tau(h).
$$
因而 $\tau_{12}(h)\tau(h)\le\tau_{24}(h)$，最终上界为
$$
\ll X uB\,L^{-80}(1+\log M)(1+\log M')^{24}
\ll X uB L^{-5}.
$$
这些有序约数函数的不等式可由非负整数矩阵的行、列和计数得到，见[原小活动部分第三节](../x6cm_global/small.md)。

## 三、同一张表与条件重数

大活动部分的每个起点在给定小素数后贡献介于 $0,B$。两个起点不共享大活动素数时条件独立，故总和条件方差 $\ll B^2 X^2/y$。偏差超过 $Xk^{-H-2}$ 的概率 $\ll k^{4H+4}/y$。连同零剩余的 Markov 界，用[同前的网格及可数交](moments.md)得到[定理二式 (4)](README.md)。这里对网格插值只用原始总计数的单调性。

在所有整数中有 $T_N>0$ 的起点数由[全整数频率定理](../x6cm_global/README.md)给出。其同阶下界全部来自 $\mathcal A_k$，上界当然也适用于该族。将两个总体各自的 $\sum T_N$ 除以其中 $T_N>0$ 的起点数，就得到式 (5) 及混合族上的二阶下界损失。只对一阶矩和出现事件作了全整数结论。
