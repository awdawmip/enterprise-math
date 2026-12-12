# 两个截断去掉漂移，保留重零点

取任意固定非平凡零点 $\rho=\beta+i\gamma$，重数为 $m$。本页只使用该零点，不要求其右侧无零点，也不要求它与其他高度的零点统一分离。令 $s_0=\rho-a$。以下解析估计在 $s_0$ 的一个固定半径圆盘上成立，$a>0$ 充分小。取圆盘使 $\Re s$ 有正下界并避开 $0,1,1-a$。

## 1. 真实卷积

对 [原道路](README.md) 写
$$
H_a(x)=\sum_{k\le x}k^{-a} F_a(x/k)
=\lfloor x\rfloor-\sum_{k\le x}k^{-a}-c_a x\sum_{k\le x}k^{-1-a}.
\tag{5}
$$
等式由 $\sum_{k\mid n}k^{-a}R_a(n/k)=1$ 对每个正整数成立推出。这次有限重排保留完整道路，两个减项分别来自固定起点和连续背景。
令
$$
h_a=c_a/a-1/(1-a).
$$
对所有 $x\ge1$ 和 $0<a\le1/4$ 一致有
$$
H_a(x)=h_a x^{1-a}+O(a\log(2x)).
\tag{6}
$$
事实上 $c_a x\sum_{k>x} k^{-1-a}=c_a x^{1-a}/a+O(c_a x^{-a})$。再比较 $\sum_{k\le x}(k^{-a}-1)$ 与 $\int_0^x(t^{-a}-1)dt$，$[0,1]$ 的误差为 $a/(1-a)$，余段由单调性至多 $2(1-x^{-a})\le2a\log x$。这一步的因子 $a$ 使 $a$ 任意快地趋零时仍然可以取有限截断。

由式 (5) 在 $\Re s>1$ 的 Mellin 变换及[式 (4)](upper.md)，
$$
T_a(s)=\frac{\zeta(s)}s-
\zeta(s+a)\left(\frac1s+\frac{c_a}{s-1}\right).
$$
减去式 (6) 的首项后，积分在 $\Re s>0$ 正常收敛，故按唯一延拓，
$$
T_a(s)=\frac{h_a}{s+a-1}
+\int_1^\infty\left(H_a(x)-h_a x^{1-a}\right)x^{-s-1}dx.
$$
因此令 $A(Y,s)=Y^s\int_1^Y H_a(x)x^{-s-1}dx$，有
$$
A(Y,s)=Y^sT_a(s)+\frac{h_a Y^{1-a}}{1-s-a}+O_\rho(a\log(2Y)).
\tag{7}
$$
余项是解析函数，来自式 (6) 的 $x\ge Y$ 部分。

## 2. 同一截断的另一种表示

由有限卷积直接得
$$
A(Y,s)=\int_1^Y F_a(y)\left[(Y/y)^s
\sum_{k\le Y/y} k^{-s-a}\right]\frac{dy}{y}.
$$
令 $u=Y/y$。方括号内为
$$
\zeta(s+a)u^s+\frac{u^{1-a}}{1-s-a}+O_\rho(u^{-a}).
\tag{8}
$$
此式由一阶 Euler 求和直接得到，在所取圆盘上一致。具体地，令 $z=s+a$，则
$$
\sum_{k\le u}k^{-z}
=\zeta(z)+\frac{u^{1-z}}{1-z}-\{u\}u^{-z}
+z\int_u^\infty\{x\}x^{-z-1}\,dx.
$$
余下两项乘 $u^s$ 后的界是 $O_\rho(u^{-a})$，因此在稍小圆盘上任意固定阶导数有同一界。这里先合并幂次再估计导数，避免无意加入 $\log Y$。

考察 $Y\ge2$ 上的
$$
A(Y,s)-2^{1-a}A(Y/2,s).
$$
式 (7) 中显式的 $Y^{1-a}$ 项完全消去。式 (8) 中 $u^{1-a}$ 项在 $y\le Y/2$ 完全消去，其余部分 $1\le u\le2$ 有界。在 $s=s_0$ 处，所有带因子 $\zeta(s+a)$ 的项及其 $m-1$ 阶以内导数均为零。故对 $0\le j<m$，
$$
\left|\left.\partial_s^j(Y^s V_a(s))\right|_{s=s_0}\right|
\ll_\rho
a\log(2Y)+\int_1^Y |F_a(y)|\,\frac{dy}{y},
\quad
V_a(s)=(1-2^{1-a-s})\frac{\zeta(s)}s .
\tag{9}
$$
两个截断不可任意漏掉其一，单独一个截断中尚有未支付的 $Y^{1-a}$ 项。

## 3. 重数不会把 $a$ 变成 $a^m$

在 $s=\rho$ 展开。由于 $\beta<1$，$|2^{1-\rho}|>1$，因此
$$
V_a^{(m-1)}(s_0)=-a(1-2^{1-\rho})\frac{\zeta^{(m)}(\rho)}{\rho}+O_\rho(a^2),
$$
首系数非零。对式 (9) 的诸阶导数作线性组合
$$
(\partial_s-\log Y)^{m-1}[Y^sV_a(s)]
=Y^s V_a^{(m-1)}(s).
$$
系数绝对值之和为 $(1+\log Y)^{m-1}$。于是式 (9) 的右侧至少为常数乘 $aY^{\beta-a}/(1+\log Y)^{m-1}$。先限制 $a<\beta/2$，则显式 $a\log(2Y)$ 对全部充分大 $Y$ 均可吸收，得到
$$
\int_1^Y |F_a(y)|\,\frac{dy}{y}
\gg_\rho \frac{aY^{\beta-a}}{(1+\log Y)^{m-1}} .
$$
若 $a\log Y\le c_\rho$ 且 $c_\rho$ 充分小，直接取 $j=m-1$。此时 $V_a^{(i)}(s_0)=O_\rho(a^{m-i})$ 对 $i<m-1$ 成立，Leibniz 展开其余项除以 $Y^{s_0}$ 后至多 $O_\rho(a\sum_{r=1}^{m-1}(a\log Y)^r)$，故可省掉全部对数损失。

整个过程只用有限截断和显式减项的解析余量。它不需要将一个含极点的平移商当成全道路的无条件平方可积边界值。
