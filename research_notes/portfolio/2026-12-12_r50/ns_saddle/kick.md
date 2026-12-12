# 从初值响应到真实零初值外力

取[波包证明](packet.md)末段的固定 $\rho,\kappa$ 及 $N=\kappa n$。令 $R$ 为 $n^{1/3}$ 的足够小固定倍数，$S=\log R>1$。仍记 $h$ 为初值 $w_0=\mathbb P(u f_0)$ 的真解。由 (1) 的证明
$$
   \|h(t(S))\|_{\dot H^{1/2}}\gtrsim R^{3/2}\sqrt N,
   \qquad \|w_0\|_{\dot H^{1/2}}\lesssim\sqrt N.
$$
因而 $M_{\rm in}\gtrsim x^{1/4}$。要估计 $G_v$，关键是启动同一条轨道所需的 $Y$ 范数。初始 $L^2$ 误差小本身不足以给出这一代价。

## 1. 负阶范数

沿用[包络和相位](packet.md)的记号。定义
$$
           \mathcal R a=-\partial_e(a/p_0),\qquad p_0=\partial_e\theta_0 .
$$
$p_0\ge1/2$ 在支撑附近成立，$\|\nabla^j p_0\|_\infty\lesssim R^j$，$j=1,2$。$\rho$ 已固定，$\|\nabla^j A_0\|_2\lesssim R^j$。对任一支撑在此处的光滑 $a$，
$$
     a e^{iN\theta_0}
       =(iN)^{-1}\partial_e[(a/p_0)e^{iN\theta_0}]
            +(iN)^{-1}(\mathcal R a)e^{iN\theta_0}.
$$
在 $A_0$ 上连续使用两次，得
$f_0=\partial_e V+W$，其中
$$
       \|V\|_2\lesssim N^{-1}+R N^{-2},\qquad
       \|W\|_2\lesssim R^2N^{-2}.
$$
由于去掉零模后 $|k|\ge1$，投影不增范数，从而 $\|w_0\|_{\dot H^{-1}}\lesssim N^{-1}$。

在 $0\le s\le1$ 上，解保持
$$
       \|h(t(s))\|_{\dot H^{-1}}\lesssim N^{-1},
       \qquad \|h(t(s))\|_{\dot H^{-1/2}}\lesssim N^{-1/2}.             \tag{14}
$$
为证第一式，记 $H=h(t(s))$，用 $L=\Lambda^{-2}H$ 与[式 (5)](flow.md)配对。时间导数给 $\tfrac12(\|\nabla L\|_2^2)'$，黏性非负。输运项先用 $b$ 无散，再用 $H=-\Delta L$ 分部积分，最高阶项是对 $|\nabla L|^2$ 的输运，积分为零，余下至多 $O(\|\nabla b\|_\infty\|\nabla L\|_2^2)$。应变项同样积分一次，用 $\|L\|_2\le\|\nabla L\|_2$，代价 $O(\|b\|_{C^2}\|\nabla L\|_2^2)$。Gronwall 即得第一式。第二式由 $L^2$ 上界及插值。

## 2. 光滑启动

取实光滑函数 $\chi$，在 $s\le1/4$ 时为零，$s\ge3/4$ 时为一。实际零初值解 $\chi(s(t))h(t)$ 的外力正好为
$$
          g(t)=\nu(n^2-2s(t))\chi'(s(t))h(t).
$$
这是因为将时间标量乘到真齐次解只产生导数项。由 (14)
$$
    \|g\|_Y^2
     =\nu\int_0^1(n^2-2s)|\chi'(s)|^2
                           \|h(t(s))\|_{\dot H^{-1/2}}^2ds
       \lesssim \nu n^2/N .
$$
在 $t(S)$，启动后的解与原真解相等。用 $X$ 中这一时刻的临界范数给下界，有
$$
           \sqrt\nu\,\|G_v\|_{Y\to X}
                    \gtrsim R^{3/2} N/n\gtrsim x^{1/4}.
$$
仍可对输入 $g$ 和末端输出分别用 Hilbert 空间的实虚分解，故同样下界适用于实场。得到[主文 (2)](README.md)。
