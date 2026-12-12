# 单坐标反演及其统计误差

使用 [主文](README.md) 的固定 BRC 平移包。以下积分与导数只用于有限质量多项式的系数证明。圆周积分均取归一 Haar 测度，不生成三角函数数值或原生相位。记 $\lambda=2/3$。

## 1. 三个分开的次数类

记 $a$ 为正步次数。由 $T_i=6X_i+n-2a$，任一终端坐标即可确定 $r=a\bmod 3$。在固定的 $r\in\{0,1,2\}$ 中设

$$
a=r+3b,\qquad s=2r-n,\qquad
Y_i=\frac{T_i-n+2r}{6}=X_i-b,\qquad \sum_iY_i=s.
$$

固定一条符号词，轴独立均匀。取任意实系数 $h_a$，写 $g_b=(-1)^b h_{r+3b}$（越界补零），令 $d_\ell$ 为该类对应的 $Y_1=\ell$ 终端质量线性组合。正负差只发生在读出层。对圆周局部参数 $z=\exp(i\theta)$ 记

$$
C(\theta)=\frac{5-z}{4}=L(\theta)\exp(i\phi(\theta)),\qquad
\psi=6\phi-\theta,\qquad
G(u)=\sum_b g_b\exp(ibu).
$$

单步对第 1 轴给出 $-z$ 或 $-z^{-1}$，其余五轴均给 1。由固定来源的平移组合律直接得

$$
\sum_\ell d_\ell(-1)^\ell\exp(i\ell\theta)
=\lambda^n L^n\exp(is\phi)G(\psi).
\tag{1}
$$

这是同一正权载体上两个终端质量读出的恒等式。$C$ 的实部为正，取 $\phi(0)=0$ 的连续辐角。令 $v=\operatorname{Re}z$，则

$$
L^2=(26-10v)/16,\quad
\phi'=(1-5v)/(26-10v),\quad
\psi'=-20(1+v)/(26-10v).
$$

故 $\psi$ 以度数 $-1$ 绕行圆周，除一个孤立导数零点外严格递减。$L\ge1$，等号仅在 $z=1$。在此点附近有

$$
\log L=5\theta^2/32+O(\theta^4),\qquad
\phi=-\theta/4+O(\theta^3),\qquad
\psi=-5\theta/2+O(\theta^3).
$$

## 2. 反演核的列和趋于 1

由 (1) 换元取 Fourier 系数，得

$$
g_b=\lambda^{-n}\sum_\ell(-1)^\ell d_\ell I_{\ell b},\qquad
I_{\ell b}=\int|\psi'|L^{-n}
 \exp(i(\ell\theta-s\phi-b\psi))\,d\mu(\theta).
\tag{2}
$$

核为实数。只需考虑 $0\le r+3b\le n$ 及实际支撑上的 $|\ell|\le 2n$。写

$$
D=\ell+s/4+5b/2,\qquad w=D/\sqrt n.
$$

对任意固定整数 $M>0$，一致有

$$
|I_{\ell b}|\le C_M n^{-1/2}(1+|w|)^{-M},
\qquad
\sqrt n I_{\ell b}=\tfrac52\gamma(w)+o(1), \tag{3}
$$

其中 $\gamma$ 是方差 $5/16$ 的中心 Gaussian 概率密度。这里 $\gamma$ 只作为 Fourier 系数的极限函数。

证明如下。用光滑截断取 $0$ 附近小弧。弧外 $L^{-n}$ 指数小。弧内置 $u=\sqrt n\theta$，移出振荡因子 $\exp(iwu)$。留下的振幅含 $|\psi'|$、$\exp(-n\log L)$ 和相位

$$
-s(\phi+\theta/4)-b(\psi+5\theta/2).
$$

对固定 $u$，最后一项一致为 $O(|u|^3/\sqrt n)$。任意固定阶的 $u$ 导数受固定多项式控制，因为括号在原点消失到三阶，$|s|+|b|=O(n)$。同理，$n\log L$ 的导数至多多项式增长且 $n\log L\ge c u^2$。乘积的各阶导数均受多项式乘 $\exp(-c u^2)$ 控制。分部积分给出第一式。振幅在 $L^1$ 中一致趋于 $\tfrac52\exp(-5u^2/32)$，取逆 Fourier 变换得第二式，归一化与 (2) 对应。

对固定 $\ell$，$w$ 随 $b$ 的步长为 $5/(2\sqrt n)$。把 $|w|\le R$ 内的和按 (3) 作 Riemann 和，外部用 $M>2$ 的一致界，令 $R\to\infty$。有限支撑只会减少 Gaussian 和，于是

$$
\sup_\ell\sum_b|I_{\ell b}|\le1+o(1),\qquad
\|h\|_1\le(1+o(1))\lambda^{-n}\|d\|_1.
$$

最后一步先在每个次数类应用 (2)，再使用这三个类的终端支撑互不相交。此处 $h,d$ 表示合并后的全向量。由[三步见证](witness.md) 知常数 1 不可降低。

## 3. 联合读出中需要的平滑估计

令 $\Delta^2g_b=g_{b+1}-2g_b+g_{b-1}$。由 (1)、Parseval 及换元，

$$
\|\Delta^2g\|_2^2
\le \lambda^{-2n}\|d\|_1^2
\int|1-\exp(i\psi)|^4 L^{-2n}|\psi'|\,d\mu
\le C n^{-5/2}\lambda^{-2n}\|d\|_1^2 .
$$

小弧上只需积分 $O(\theta^4)\exp(-cn\theta^2)$，其余区域指数小。$\Delta^2g$ 支撑大小为 $O(n)$，故

$$
\|\Delta^2g\|_1\le C n^{-3/4}\lambda^{-n}\|d\|_1. \tag{4}
$$

这里 $d$ 可替换为同类联合质量差，因为取边缘不增加 $\ell^1$ 范数。

## 4. 未知分布的估计上界

设每次独立按同一未知次数律 $p$ 取符号词，再独立均匀选轴。看到 $T_1$ 后可算 $r,\ell$。对编号 $a=r+3b$，用

$$
Z_a=\lambda^{-n}(-1)^{b+\ell}I_{\ell b}
$$

作一次样本的估计，其他次数类取零。由 (2) 有 $\mathbb E Z_a=p_a$。此估计量只作统计存在性证明。

给定任一符号词，$\ell=Y_1$ 的均值是 $s/6$。中心化后为 $n$ 个独立有界中心变量之和，展开四次方只剩四重项和成对项，故 $\mathbb E|\ell-s/6|^4\le Cn^2$ 一致成立。用

$$
D=(\ell-s/6)+\tfrac52(b+s/6)
$$

及 $1+|x+y|\le(1+|x|)(1+|y|)$，从 (3) 取 $M=2$ 即得

$$
\sqrt{\mathbb E Z_a^2}\le
C\lambda^{-n} n^{-1/2}(1+|b+s/6|/\sqrt n)^{-2}.
$$

对所有 $a$ 求和为 $O(\lambda^{-n})$。因此 $N$ 次样本平均的期望 $\ell^1$ 误差为 $O(\lambda^{-n}/\sqrt N)$。取与其 $\ell^1$ 距离最近的概率向量最多将此误差加倍。Markov 不等式给出以至少 $2/3$ 概率达到 TV 误差 $\epsilon$ 的充分样本量 $C\lambda^{-2n}/\epsilon^2$。联合读出包括该坐标，同一上界适用。此处未将统计上界转成算法时间界。
