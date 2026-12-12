# 将同一见证的乘数重叠化为区间约数

本章只用冻结旗标的格指数、整除包含和最小公倍数交律。记号见[模型](model.md)。

## 一、整数的基准分布

令 $v\ge1$ 为实数。对每个素数 $\ell\le v$ 独立取非负整数 $A_\ell$，满足
$$
\Pr(A_\ell\ge j)=\ell^{-j},\qquad j\ge0 .
$$
设 $T_v=\prod_{\ell\le v}\ell^{A_\ell}$。记 $\Delta(v)$ 为存在整数 $b\in(v/2,v]$ 使 $b\mid T_v$ 的概率。这是自然数中有这一区间约数的密度，因为对任意有限组可选 $b$，同时整除的密度为它们最小公倍数的倒数，可用有限容斥。

用 Kevin Ford 的 [The distribution of integers with a divisor in a given interval](https://arxiv.org/abs/math/0401223v5)，*Annals of Mathematics* 168 (2008), 367–433，第 372 页推论 2 的第一式。$H(x,y,cy)$ 计数 $n\le x$ 中具有约数 $y<b\le cy$ 的整数。其假设为 $c>1$ 和 $1/(c-1)\le y\le x/c$，结论为
$$
\frac{H(x,y,cy)}x\asymp_c
\frac1{(\log Y)^\delta(\log\log Y)^{3/2}},
\qquad Y=\min(y,x/y)+3 .
$$
对任意固定 $v\ge2$，令 $c=2,y=v/2$，取 $x\ge\max(v,v^2/4)$ 即满足此范围，且 $Y=y+3$。让 $x\to\infty$ 时左端按上述有限容斥收敛到 $\Delta(v)$，两侧比较常数只依赖 $c$。右端与 $F(v)$ 在 $v\ge2$ 上一致可比。另在 $1\le v<2$ 时区间含 1，$\Delta(v)=1$。故有绝对常数使
$$
\Delta(v)\asymp F(v)\qquad(v\ge1).
\tag{1}
$$
只用这个量级比较，未假设 $\Delta(v)/F(v)$ 有极限，也不需把整数计数界 $x$ 与格点半径绑定。

## 二、在短球内重建同一分布

取正整数 $d$，理想 $J$ 指数 $D$，要求 $D$ 与 $d$ 及所有 $\ell\le v$ 互素，$1\le v\le k^H$。令
$$
\Lambda=M(d)\cap J,\qquad \Lambda_t=M(dt)\cap J .
$$
下文 $t$ 的素因子均 $\le v$，故 $\Lambda_t\subseteq\Lambda$ 的相对指数为 $t$，且包含 $dtJ$。不用 $d,t$ 互素。取半径 $R$ 满足
$$
R/(dD^{1/6})\ge \exp(c L^3),\qquad c>0\ \text{固定}.
\tag{2}
$$
从 $\Lambda$ 的非零开球点中均匀取 $z$，定义
$$
a_\ell(z)=\max\{j\ge0:z\in\Lambda_{\ell^j}\},\qquad
T_v(z)=\prod_{\ell\le v}\ell^{a_\ell(z)} .
$$
最大值有限，因为 $z$ 若属于所有 $\Lambda_{\ell^j}$ 会在 $P_\ell$ 上有无穷赋值。由交律，$t\mid T_v(z)$ 恰好表示 $z\in\Lambda_t$。

**引理。** 对任意固定 $A>0$，在式 (2) 的范围内，$T_v(z)$ 与 $T_v$ 两分布的全变差距离为 $O_{H,c,A}(k^{-A})$，对实际种子表一致。因而
$$
\frac{\#\{0\ne z\in\Lambda\cap B_R:\ \exists b\in(v/2,v],\ z\in M(db)\}}
{\#((\Lambda\cap B_R)\setminus\{0\})}
=\Delta(v)+O_{H,c,A}(k^{-A}).
\tag{3}
$$

**证明。** 对任意固定 $C$ 及 $t\le e^{CL^2}$，由[格点式 (3)](model.md)，
$$
\Pr(t\mid T_v(z))=\frac{1+O(e^{-cL^3/2})}{t}.
\tag{4}
$$
分子可用 $h\ll dtD^{1/6}$，去掉原点的误差由式 (2) 吸收。整数模型中的对应概率严格为 $1/t$。

先控制整数模型的尾部。取 $s=1/(2HL)$，每个 $\ell\le v$ 都有 $\ell^s\le e^{1/2}$。于是
$$
\log\mathbb E T_v^s
=\sum_{\ell\le v}\log\frac{1-1/\ell}{1-\ell^{s-1}}
\ll s\sum_{\ell\le v}\frac{\log\ell}{\ell}\ll_H1 .
$$
这里对足够大 $k$ 用了 $s<1/2$，小素数分母一致离零。故存在常数 $C_0=C_0(A,H)$ 使 $\Pr(T_v>e^{C_0 L^2})\ll k^{-A-2}$。

对每个 $t\le e^{C_0L^2}$ 且所有素因子 $\le v$，事件 $T_v(z)=t$ 要求 $t\mid T_v(z)$，并排除所有 $\ell t\mid T_v(z)$。用 Bonferroni 相邻两阶 $j=\lceil L\rceil,j+1$ 作容斥上下界。涉及的模数至多 $t v^{j+1}\le e^{C L^2}$，其中 $C$ 固定。式 (4) 代入后，每个截断和相对整数模型的绝对差至多
$$
\ll \frac{e^{-cL^3/2}}t\prod_{\ell\le v}(1+1/\ell).
$$
整数模型中两截断和之差不超过
$$
\frac1{t(j+1)!}\left(\sum_{\ell\le v}\ell^{-1}\right)^{j+1}.
$$
括号内为 $O_H(1+\log L)$，故两项均为 $O_{A,H,c}(k^{-A-2}/t)$。在全部上述 $t$ 上的倒数和至多 $\prod_{\ell\le v}(1-1/\ell)^{-1}\ll_H 1+L$。相加并用总质量为 1 控制实际分布的尾部，得全变差结论。由最小公倍数交律得式 (3)。

引理仅比较**同一个** $z$ 的乘数通过模式。各格的局部种子与 $z$ 的原始方向仍被保留。没有把不同乘数或不同整数向量的通过事件设为独立，也不用让开球跨越全部 $1,\ldots,B$ 的最小公倍数。

## 三、后续使用的几何和

将整数 $1\le b\le B$ 分入 $(v/2,v]$，其中 $v=B/2^j\ge1$。每组采用上端半径 $(Xuv)^{1/6}$。有
$$
\sum_j v F(v)\ll B F(B).
\tag{5}
$$
因为 $v\ge\sqrt B$ 时 $F(v)\asymp F(B)$，余组的 $v$ 总和至多 $2\sqrt B$。反过来，只用首组及其下端半径也能保留 $BF(B)$ 量级。窗口在 $B\to\infty$ 时比单纯放大半径所得的 $B$ 少掉一个趋零的因子，这正是同一见证可能同时出现在多个乘数中的效果。
