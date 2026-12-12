# 原始能量中单个零点高度的解析贡献

本页假设 RH，符号同[定理页](README.md)。取 $s=1/2+it$，
$$
Z_a(s)=\frac{\zeta(s)}{\zeta(s+a)},\quad
H_a(s)=\frac{(s+a)(s+a-1)}{s(s-1)}
\pi^{-a/2}\frac{\Gamma((s+a)/2)}{\Gamma(s/2)},\quad
W(t)=\frac1{1/4+t^2},\quad U_a(t)=W(t)|H_a(s)|^2 .
$$
于是 $Z_a=H_a\,\xi(s)/\xi(s+a)$。沿用[已有道路审计](../../../RH_ROAD_AUDIT_20260909/RETURN.md)在 RH 下的 Mellin 等式与 $\xi$ 配对乘积，
$$
Q_a=\int_{\mathbb R}|1-Z_a(s)|^2 W(t)\frac{dt}{2\pi},\qquad
P_a(t)=|\xi(s)/\xi(s+a)|^2=\prod_\lambda (1-e_\lambda(t)),
$$
其中
$$
g_m(z)=1-\left(\frac{z^2}{1+z^2}\right)^m,\qquad
e_\lambda(t)=g_{m_\lambda}((t-\lambda)/a).
$$
实轴上 $0\le e_\lambda\le1$。用经典单位区间零点数 $O(\log(2+|t|))$，这些亏损在每个 $t$ 可和。无需零点单性。

## 1. 原始交叉项

令 $\gamma_1$ 按 $\zeta(1+z)=1/z+\gamma-\gamma_1 z+O(z^2)$ 约定。将包含 $Z_a$ 的一次项改写成竖线积分，
$$
\int_\mathbb R Z_a(s) W(t)\frac{dt}{2\pi}
=\frac1{2\pi i}\int_{(1/2)}\frac{Z_a(s)}{s(1-s)}\,ds
=c\left(\gamma-1-\frac{\zeta'}{\zeta}(1+a)\right)=:J_c(a).
$$
向右闭合方向为顺时针。$s=1$ 是二阶极点，其留数的相反数为 $Z_a(s)/s$ 的 Laurent 常数。RH 确保无其他右方极点。$\Re s\ge1/2$ 的完成商模至多一，在有界宽度带 $H_a(s)\ll_a(2+|t|)^{a/2}$ 对大 $|t|$ 成立，$\Re s\ge2$ 时 $Z_a$ 有界，闭合弧消失。$s=1$ 的中心项和 $0<x<1$ 的首格均已计入原始能量。

写 $\langle f\rangle=\int_{\mathbb R} f(t)\,dt/(2\pi)$，则
$$
\begin{aligned}
J(a)&=\langle U_a\rangle,\qquad J_\lambda(a)=\langle e_\lambda U_a\rangle,\\
A_Q(a)&=1-2J_c(a)+J(a)-\sum_\lambda J_\lambda(a),\\
I(a)&=\left\langle \left(P_a-1+\sum_\lambda e_\lambda\right)U_a\right\rangle,\qquad
Q_a=A_Q(a)+I(a).
\end{aligned}
\tag{6}
$$
正余项的估计见[近距项证明](collisions.md)。以下证明 $A_Q$ 解析并求其前两阶。

## 2. 与高度无关的两项

$J_c$ 在零点附近解析，取其可去值 $J_c(0)=1$。直接展开有
$$
J_c(a)=1-(1+\gamma)a+(2\gamma^2+3\gamma_1+\gamma)a^2+O(a^3).
$$
对解析延拓，将 $U_a$ 的模方替换成 $H_a(1/2+it)H_a(1/2-it)$。固定 $\delta=1/8$，对 $|\Im t|\le\delta$、足够小的复 $|a|$，有 $U_a(t)\ll(2+|\Re t|)^{-7/4}$，由伽马函数比的带上一致 Stirling 公式和紧集有界性可得。因此 $J$ 解析，可逐阶求导。

在实线上用伽马递推可写成
$$
U_a(t)=
\frac{\pi^{-a}}4\left|\frac{\Gamma(1/4+a/2+it/2)}{\Gamma(5/4+it/2)}\right|^2
\big(1+a^2(2t^2-1/2+a^2)W(t)^2\big).
$$
单取前因子积分得
$$
J_0(a)=\frac{\pi^{-a}\Gamma(1/2+a)\Gamma(1-a)}
 {2\Gamma(1-a/2)^2\Gamma(3/2)}.
$$
具体地设 $u=1/4+a/2$、$v=1-a/2$，则该伽马比是 $e^{-ux}(1-e^{-x})^{v-1}\mathbf1_{x>0}/\Gamma(v)$ 在频率 $t/2$ 的 Fourier 变换。Plancherel 得 $\pi^{-a}B(2u,2v-1)/(2\Gamma(v)^2)$，再展开 beta 函数。括号内修正的二次系数为 $\langle 2W^2-W^3\rangle=4-6=-2$。设 $d=\gamma+\log(4\pi)$，得到
$$
J(a)=1-da+\left(\frac{d^2}2+\frac{7\pi^2}{24}-2\right)a^2+O(a^3).
$$

## 3. 所有单高度项的正常收敛

在 (6) 的 $J_\lambda$ 积分中把 $t$ 移至 $\mathbb R+i\delta$，初始 $0<a<\delta$。沿途仅越过 $t=\lambda+ia$，从而
$$
J_\lambda(a)=
\int_{\mathbb R+i\delta}g_m((t-\lambda)/a)U_a(t)\frac{dt}{2\pi}
+ia\,\operatorname{Res}_{z=i}\big(g_m(z)U_a(\lambda+az)\big),
\qquad m=m_\lambda .
\tag{7}
$$
右侧各项能解析延拓到小复圆盘。为证明对所有高度一致，记 $H_\lambda=2+|\lambda|$。单位段零点数给 $m\le C\log H_\lambda$。先选足够大固定 $R>2$，使 $(1-R^{-2})^{-m}\le H_\lambda^{1/8}$，再限制 $|a|R<\delta/2$。移后直线上有
$$
|g_m((t-\lambda)/a)|\ll mH_\lambda^{1/8}|a|^2/(1+|\Re t-\lambda|^2),
$$
由几何级数差 $1-r^m=(1-r)\sum_{j<m}r^j$ 即得。与前述 $U_a$ 界卷积后，积分至多 $O(m H_\lambda^{-13/8}|a|^2)$。留数可在上半圆 $|z|\le R,\Im z\ge0$ 的边界积分。实径上 $|g_m|\le1$，半圆上 $|g_m|\le1+H_\lambda^{1/8}$，故留数项连同 $a$ 至多 $O_R(|a|H_\lambda^{-13/8})$。两界可和，原点的可去值按上述界填入。这也证明 (6) 的单项确可逐一求和。估计没有使用零点间距。

## 4. 前两阶的留数

记
$$
h(t)=\Re\psi_\Gamma(1/4+it/2)-\log\pi,\qquad
\psi_\Gamma=\Gamma'/\Gamma .
$$
有 $U_0=W,\ \partial_a U_a|_0=hW$，因 $1/s+1/(s-1)$ 在直线上实部为零。又
$$
i\operatorname{Res}_{z=i}g_m(z)
=\int_{\mathbb R}g_m(v)\frac{dv}{2\pi}
=d_m.
$$
最后等号可对积分分部，得 $mB(m+1/2,1/2)/\pi$。$z g_m(z)$ 在 $i$ 处的留数为实数 $m/2$，因为两个极点留数相同且其和为无穷处 $1/z$ 的系数 $m$。故 (7) 留数项中由 $W'(\lambda)$ 引入的二阶项实部为零。移后直线积分始于二阶，其系数为
$$
m\int_{\mathbb R+i\delta}\frac{W(t)}{(t-\lambda)^2}\frac{dt}{2\pi}
=\frac{m}{(i/2-\lambda)^2}
$$
（向上闭合）。由于原积分为实，取实部得到
$$
J_\lambda(a)=a d_m W_\lambda
+a^2\left[d_m h(\lambda)W_\lambda+
m(W_\lambda-W_\lambda^2/2)\right]+O_\lambda(a^3).
$$
上节的正常收敛保证总余量 $O(a^3)$。由 $\sum m_\lambda W_\lambda=2+\gamma-\log(4\pi)$ 得 $A_Q'(0)=\ell$ 且
$$
\begin{aligned}
q_2&=A_*- \sum_\lambda\left[d_{m_\lambda} h(\lambda)W_\lambda+
m_\lambda(W_\lambda-W_\lambda^2/2)\right],\\
A_*&=d^2/2+7\pi^2/24-2-4\gamma^2-6\gamma_1-2\gamma .
\end{aligned}
\tag{8}
$$

## 5. 可检验的严格下界

记 $T=\sum m_\lambda W_\lambda$。下面的有理证书给 $T<1/20$，故 $|\lambda|>4$。对 $z=1/4+i\lambda/2$，由
$$
\psi_\Gamma(1+z)=-\gamma+\sum_{n\ge1}\frac{z}{n(n+z)}
$$
分在 $n\le\lfloor |z|\rfloor$ 和其后，分别以 $1/n,|z|/n^2$ 控制。利用 $\Re(1/z)>0$ 与 $\log\pi>1$ 得 $h(\lambda)\le\log|\lambda|+2$。为估计加权对数，取 $r\ge8$，由 $\xi$ 的配对乘积和正实轴 $\zeta'/\zeta<0$，
$$
\sum_\lambda\frac{m_\lambda}{r^2+\lambda^2}
=\frac1r\frac{\xi'}{\xi}(1/2+r)
\le \frac3{r^2}+\frac1{2r}\log\frac{3r}{4\pi}.
$$
这里 $\psi_\Gamma(v)\le\log v$ 可由 Gamma 分布的 Jensen 不等式得到。乘 $dr/r$ 积分，左侧每高度的权为 $\log(1+\lambda^2/64)/(2\lambda^2)$。因此
$$
\sum m_\lambda W_\lambda\log|\lambda|
\le T\log 8 + \frac3{128}+\frac{1+\log(6/\pi)}{16}.
$$
使用 $d_m\le m$，式 (8) 得
$$
q_2>A_*-\frac{3+\log8}{20}-\frac3{128}-\frac{1+\log(6/\pi)}{16}.
$$
[有理区间核验](verify.py)取 $n=2048$，以 $H_n-\log n$ 和 $\sum_{j\le n}\log j/j-(\log n)^2/2$ 估计 $\gamma,\gamma_1$，各自误差在 $[-1/n,0]$、$[-\log n/n,0]$ 内，来自余段函数递减。$\pi$ 用 Machin 公式的交错级数界，对数先缩至 $[1,2]$ 再用 $2\operatorname{arctanh}((v-1)/(v+1))$ 的有理级数和几何余项。向外取整给 $A_*>3.645421$，代入未舍入界得 $q_2>3.265072$。由[单格界](cells.md)，离散系数大于 $3.461328$。
