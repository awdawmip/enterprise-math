# 端点指数矩与伽马因子的局部下界

本页给出[渐近证明](asymptotic.md)所用的小窗构造。取
$$
 A=L+e^{-L},\qquad E=\exp(e^L+2L),\qquad M=\lceil c_0 E\rceil
$$
其中 $c_0\ge1$ 是固定常数。设 $u_-(x)=A+x,\ u_+(x)=A-x,\ u(x)=A-|x|$，定义
$$
 V(x)=2\log^+u(x),
$$
其中 $0\le u\le1$ 时取零。以下估计只要求 $L$ 充分大。记
$$
 r=\lceil\log_2(2A)\rceil,\quad U_j=2^j,\quad
 m_j=\lfloor M/U_j\rfloor,\quad
 \sigma_j=\frac{m_j}{2U_j},\quad T_j=\frac{M}{100U_j^2},
 \qquad 0\le j\le r.
$$
特别地 $2A\le U_r<4A$，各 $m_j\ge M/(2U_j)$。

## 1. 端点矩逼近低频

设 $g$ 支撑于 $[-A,A]$，光滑，$\|g\|_2=1$。要求它满足
$$
 \int_{-A}^A g(x)e^{-\sigma_j u_\pm(x)}u_\pm(x)^n\,dx=0,
 \qquad 0\le n<2m_j,\quad 0\le j\le r . \tag{1}
$$
有绝对常数 $d>0$，使得当 $U_j\le A/4$ 时，
$$
 \int_{|t|\le T_j}|\widehat g(t)|^2\frac{dt}{2\pi}
 \le \int_{u(x)>U_j}|g(x)|^2 dx+O(e^{-dM/A}). \tag{2}
$$
另有
$$
 \int_{|t|\le T_r}|\widehat g(t)|^2\frac{dt}{2\pi}
 +|\widehat g(i/2)|^2+|\widehat g(-i/2)|^2
 \ll e^{-dM/A}. \tag{3}
$$

固定一端，简写 $w=u_\pm(x)$，$m=m_j,\sigma=\sigma_j$。构造
$$
 p(w)= e^{-\sigma w}\sum_{n=0}^{m-1}\frac{(\sigma w)^n}{n!}.
$$
这是均值 $\lambda=\sigma w$ 的 Poisson 变量 $X$ 满足 $X<m$ 的概率。所以 $0\le p\le1$。若 $\lambda\le m/2$，利用 $\mathbb E 2^X=e^\lambda$ 得 $1-p\le2^{-m}e^\lambda\le e^{-m/8}$。若 $\lambda\ge2m$，利用 $\mathbb E 2^{-X}=e^{-\lambda/2}$ 得 $p\le2^m e^{-\lambda/2}\le e^{-\lambda/8}$。

对实 $|t|\le T_j$，把 $e^{itx}$ 写成固定相位乘 $e^{\mp itw}$，后者用 $m-1$ 次 Taylor 多项式代替。乘上 $p(w)$ 后，所得函数被 (1) 消去。因 $|t|/\sigma\le1/25$，在 $\lambda\le2m$ 处，乘 $p$ 后的误差至多
$$
 (|t|w)^m/m!\le(2e/25)^m.
$$
在 $\lambda\ge2m$ 处，改用
$$
 e^{-\lambda/8}(1+e^{|t|w})\le2e^{-\lambda/16}.
$$
这在整窗上一致给出指数小的误差。故 $p(u_\pm)g$ 的变换在 $[-T_j,T_j]$ 上逐点模长至多 $O(\sqrt A e^{-m/8})$。从逐点转成带内平方积分时，$O(AM)$ 因子可吸收到指数中，因为 $m\ge M/(8A)$ 且 $\log(AM)=o(M/A)$。

当 $U_j\le A/4$，把 $g$ 写成两份这样的端点项及余项。余项乘子 $1-p(u_+)-p(u_-)$ 的绝对值至多 1。在 $u(x)\le U_j$ 上，较近端的 $\lambda\le m/2$，较远端的 $\lambda\ge2m$，故余项乘子的绝对值至多为 $2e^{-m/8}$。三角不等式及 Plancherel 即给 (2)。对 $j=r$ 仅取一端，此时全窗 $\lambda\le m/2$，余项 $1-p(w)$ 在全窗至多为 $e^{-m/8}$，同理得到 (3) 的积分部分。

对两极点，在 $j=r$ 仍取一端。$|t|=1/2<T_r$，但 $t$ 为虚数。去掉 $1-p$ 时额外付出至多 $e^{A/2}$，Taylor 误差用 $e^{A/2}e^{w/2}(|t|w)^m/m!$，因 $w\le2A$ 且 $A=o(M/A)$，这些因子都能吸收。必要时统一缩小绝对常数 $d$，得 (3)。

## 2. 积分权与素数平移

设 $D(t)$ 如[主文](README.md)。因 $T_j/T_{j+1}=4$，$T_r\to\infty$，在全实轴
$$
 \begin{aligned}
 D(t)\ge\ &\log(T_0/(2\pi))-1/T_r
  -(\log4)\sum_{j=0}^{r-1}\mathbf1_{\{|t|\le T_j\}}\\
 &-(\log T_0+7)\mathbf1_{\{|t|\le T_r\}} .
 \end{aligned}
$$
对 $U_j\le A/4$ 的项用 (2)，其余至多 4 项各按总质量 1 估算，最后一项用 (3)。误差总和为 $o(1)$。在每个 $x$ 处，满足 $2^j<u(x)$ 的非负整数 $j$ 个数至多为 $1+\log^+(u(x))/\log 2$。因此有绝对常数 $K_0$ 使得
$$
 \int D(t)|\widehat g(t)|^2\frac{dt}{2\pi}
 +2\Re\big(\widehat g(i/2)\overline{\widehat g(-i/2)}\big)
 \ge\log M-K_0-\int V(x)|g(x)|^2dx. \tag{4}
$$
这里 $K_0$ 可在选择固定 $c_0$ 前取定，误差趋零的起点允许依赖 $c_0$。

写 $P_A$ 为[素数幂平移算子](../weil/prime_norm.md)。若 $|\Im\rho|\le H$ 内的非平凡零点均在临界线上且 $H\ge e^{5A}$，则
$$
 \langle g,(P_A+V)g\rangle\le e^A+2A+K_1 \tag{5}
$$
对绝对常数 $K_1$ 成立。为说明势函数只引入常数，令 $w=e^{-2A}P_A^2 v$，$v(x)=\cosh(x/2)$。由上述平移算子证明第 2、6、7 节，有一致估计
$$
 w\asymp v,\qquad P_Aw\le(e^A+2A+O(1))w,\qquad P_A1\ll e^{A/2}v.
$$
因 $Vv\ll e^{A/2}$，有 $P_A(Vw)\ll e^A w$。取 $\widetilde w=(1+2e^{-A}V)w$，则
$$
 \frac{(P_A+V)\widetilde w}{w}
 \le e^A+2A+O(1)+V+2e^{-A}V^2
 \le (e^A+2A+K_1)(1+2e^{-A}V).
$$
最后一步因 $V=O(\log A)$。对每个固定窗，$\widetilde w$ 与倒数均有界。以此作 Schur 权得 (5)。该处使用了有限高度零点条件。

由于 $e^A+2A=e^L+2L+1+o(1)$，可固定 $c_0$ 足够大，例如 $\log c_0>K_0+K_1+3$。由 (4)、(5)，每个满足 (1) 的 $g$ 均有
$$
 Q(g)\ge \|g\|_2^2. \tag{6}
$$
这里已按齐次性恢复范数。

## 3. 同时制造所有端点矩

记 $S=\sum_{j=0}^r m_j\le 2M$，取 $b=e^{-L}/(4S)$，$s(z)=\sin(bz)/(bz)$，在 0 处补值 1。定义
$$
 v_j(z)=1-\frac{s(z)^2}{s(i\sigma_j)^2},\qquad
 H_1(z)=\prod_{j=0}^r v_j(z)^{2m_j},\qquad h_1=H_1^2 .
$$
$H_1$ 是支撑在 $[-4bS,4bS]$ 的有限实测度的变换。$\widehat g=H_1 F$ 来自扩大窗 $[-A,A]$。在每对 $\pm i\sigma_j$ 处，$\widehat g$ 至少有 $2m_j$ 阶零。取导数得到带权单项式 $e^{\pm\sigma_j x}x^n$ 的矩为零。平移多项式原点并乘常数，即得 (1)。实轴上 $0\le v_j\le1$，且 $H_1^\#=H_1$。由 (6)，
$$
 \mathcal W(h_1G)\ge Z_1 .
$$

在实轴，$v_j(t)\ge1-s(i\sigma_j)^{-2}$，而
$$
 \frac{e^{-L}}{32 U_j^2}\le b\sigma_j\le 1,\qquad
 1-s(i\sigma_j)^{-2}\ge\frac{(b\sigma_j)^2}{6}.
$$
第二步用 $\sinh y/y\ge1+y^2/6$ 以及 $1-(1+x)^{-2}\ge x$ 在 $0\le x\le1/6$ 上成立。因此
$$
 -\log h_1(t)\le4\sum_j m_j\big(2L+4\log U_j+O(1)\big)
 \le(16+o(1))ML \tag{7}
$$
在实轴一致成立，因 $\sum_j j2^{-j}<\infty$。这给出整个频带的最低质量。

最后，若 $|\Im z|\le1/2$，记 $s_*=s(z)/s(i\sigma_j)$。均匀概率的积分表示给 $|s_*|^2\le e^b<2$ 及 $|\Im s_*|\le (b/2)e^{b/2}\le b$。于是
$$
 |v_j(z)|^2=(1-|s_*|^2)^2+4(\Im s_*)^2\le1+4b^2.
$$
因此复带上 $|h_1|\le\exp(8Sb^2)=1+o(1)$。这用于保持未知零点处第二个乘子的衰减。
