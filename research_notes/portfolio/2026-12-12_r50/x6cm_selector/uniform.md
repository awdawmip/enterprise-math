# 给定小素数后，整个窗口的条件均值仍然同阶

沿用[全整数频率定理](../x6cm_global/README.md)的记号。令 $k\ge2$，$X=2^k$，$L=\log k$，$H\ge1$ 为整数，$y=k^{20H+100}$，$1\le B\le k^H$，$k^{-H}\le u\le k^H$，$W=uB$。$\mathcal F_y$ 表示已知所有 $p\le y$ 的种子，并始终保留四个原锁定。对单个有限问题，条件均值只需读取其中有限项。

**引理。** 对每种小素数好种子选择一致有
$$
\mathbb E[C_k(B,u)\mid\mathcal F_y]\asymp_H X\min(1,W F(B)).
\tag{1}
$$
原证明的[小活动部分](../x6cm_global/small.md)和[大活动部分](../x6cm_global/large.md)已经分别给出确定性界和一致条件上界。[下界](../x6cm_global/lower.md)先给定 $\ell\le X^{1/5}$。充分大 $k$ 时 $y<X^{1/5}$，再对中间的素数选择求平均即得同一下界。还需给出对全部小素数选择一致的零剩余上界，替换[原先的无条件期望](../x6cm_global/split.md)。

按原来的分层，只须处理
$$
N=dD n,\quad d\le\exp(L^{5/2}),\quad n>\exp(L^3).
$$
其中 $d$ 含全部 $\le y$ 的素数幂，$D$ 为剩余度一的大素数之积，$n$ 为剩余度大于一的大素数之积，$Dn$ 平方自由。若有见证 $z$，则 $z\in M(d)\cap J_D$，$0<\|z\|<R_*=(XW)^{1/6}$。按其在 $n$ 上的**实际**零剩余集合 $S\ne\varnothing$ 分类。令
$$
m=\prod_{p\in S}p,\qquad Q_S=\prod_{p\in S}p^{f_p},\qquad
J=J_D\prod_{p\in S}P_p .
$$
故 $[\mathcal O:J]=D Q_S$，$Q_S\ge m^2$。剩余非零的其余块通过概率至多 $a^{\omega(n)}m/n$，其中 $a=128/123$。

若 $Q_S\le\sqrt n$，则由[格点估计](../x6cm_global/model.md)知 $M(d)\cap J$ 内的点数至多常数乘 $R_*^6/(d DQ_S)$。因为
$$
\frac{R_*^6}{d^6 D Q_S}\ge\frac{W\sqrt n}{2d^5}\longrightarrow\infty
$$
在本范围一致成立。乘以通过概率，贡献 $\ll W a^{\omega(n)} m/Q_S\le W a^{\omega(n)}/m$。

若 $Q_S>\sqrt n$，直接用理想 $J$ 的非零点数上界 $O(R_*^6/(D Q_S))$。此时
$$
\frac{d m}{Q_S}\le\frac{d}{Q_S^{1/4}\sqrt m}\le\frac1{\sqrt m}.
$$
第一步由 $m^2\le Q_S$，第二步由 $Q_S^{1/4}> n^{1/8}>d$。这给出 $O(W a^{\omega(n)}/\sqrt m)$。

相加时有
$$
\sum_{1<m\mid n}\frac1{\sqrt m}
=\prod_{p\mid n}(1+p^{-1/2})-1\ll k/\sqrt y,
$$
因为 $\omega(n)\le k+1$。再用 $a^{\omega(n)}\le\tau(N)$ 及 $\sum_{N<2X}\tau(N)\ll Xk$，得到条件期望贡献 $\ll X W k^2/\sqrt y$，可被式 (1) 的上界吸收。这里没有把小素数处的实际约束替成平均通过率。小素数部分通过格 $M(d)$ 保留，只有 $Q_S$ 大时才用理想点上界放宽它。

原证明的过大 $d$ 和大素数平方因子两种稀疏项是确定性计数，照旧适用。最后计数至多 $X$，得到式 (1)。
