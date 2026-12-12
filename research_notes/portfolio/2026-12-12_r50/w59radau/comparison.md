# 从相位密度的对数导数到严格二倍界

按[有限矩公式](exact.md)的记号，设
$$
 d\nu_{k,\alpha}(x)=x^{k-1}(1-x)^\alpha\,dx,\qquad
 \phi(x)=\int_0^1\frac{dt}{1-(1-x)t^2},\qquad
 d\mu_k=\phi\,d\nu_{k,1/2}.
$$
整数 $k\ge1$，这里不对 $\mu_k$ 另作归一。真实密度等于 $x^{k-1}\operatorname{atanh}\sqrt{1-x}$。本节证明
$$
 \delta_{N-2}(\nu_{k,2})<\delta_N(\mu_k)<\delta_N(\nu_{k,0})\quad(N\ge2).
 \tag{3}
$$
两侧只涉及 Jacobi 多项式，适用于每个 $0<z<1$。上界对 $N=1$ 也成立。

## 一个总质量至多半的表示

在 $0<x<1$，$g(x)=-\phi'(x)/\phi(x)$ 是下述正和的逐点极限
$$
 g_m(x)=\sum_i\frac{c_i}{x+s_i},\qquad c_i>0,\quad s_i\ge0,\quad \sum_i c_i\le\frac12 .
 \tag{4}
$$
由 $2(1-x)\phi'=\phi-1/x$，只须在 $[1/(x\phi)-1]/[2(1-x)]$ 中将 $\phi$ 换成原积分的 $m$ 个等长小区间中点和 $\phi_m$。写 $H_m=x\phi_m$，它是有限个 $a x/(x+b)$ 之和，各 $a,b>0$ 且 $b$ 互异。负实极点左右依次趋于正无穷、负无穷，极点之间严格递增，零点恰为 0 和每个相邻极点之间的一个简单根。故 $1/H_m$ 的部分分式为常数加 $b_i/(x+s_i)$ 之和，每个 $b_i>0$。从 $H_m(1)=1$ 得
$$
 \frac{1/H_m(x)-1}{2(1-x)}
 =\sum_i\frac{b_i}{2(1+s_i)(x+s_i)}.
$$
常数项为 $1/H_m(\infty)>0$，故总质量小于 $1/2$。又 $xg_m\le1/2$，所以以下含 $x(1-x)g$ 的积分可取极限。为保留严格性，注意 $g_m(1/2)\to g(1/2)>0$，因此有一固定紧区间 $[0,S]$ 上的质量一致下有界于正数（充分大 $m$）。若对单个 $s$ 有连续且严格的正差，取极限后仍严格。

## 逐个典范矩的双向控制

仍用 $\mu_k$ 的四族多项式。取 $n=d-1$，简记 $F=F_n,G=G_n$。对 $x(1-x)F G$ 乘 $\mu_k$ 的密度积分其导数，边界项为零，包括 $k=1$ 的对数端。比较最高项并用正交性可得
$$
 (n+k)h(G)-(n+3/2)h(F)
 =\int x(1-x)g F G\,d\mu_k .
$$
具体地，$xF'+kF$ 与 $(1-x)G$ 配对时的首项系数为 $n+k$，而 $(1-x)G'-(3/2)G$ 与 $xF$ 配对时的首项系数为 $-n-3/2$。对右端将 $g$ 替换成 $1/(x+s)$ 得 $I_s$，则
$$
\begin{aligned}
 I_s&=-h(F)+(1+s)\frac{G(-s)}{F(-s)}
            \int\frac{x F^2}{x+s}\,d\mu_k>-h(F),\\
 I_s&=h(G)-s\frac{F(-s)}{G(-s)}
            \int\frac{(1-x) G^2}{x+s}\,d\mu_k\le h(G).
\end{aligned}
$$
对 $s>0$，从 $G$ 减去 $G(-s)F/F(-s)$ 再除以 $x+s$，所得多项式次数低于 $n$，便给出第一式。第二式交换两多项式即可。$s=0$ 由连续极限解释。上界即使只取非严格式仍足够。

再取 $P=P_d,S=S_{d-1}$，同样积分分部得
$$
 d\,h(S)-(d+k+1/2)h(P)
 =\int x(1-x)g P S\,d\mu_k .
$$
其中 $P'$ 的首项系数为 $d$，将 $S$ 及其导数项合在一起则给 $-(d+k+1/2)$。这次单个核的积分 $J_s$ 有
$$
\begin{aligned}
 J_s&=-h(P)-s(1+s)\frac{S(-s)}{P(-s)}
          \int\frac{P^2}{x+s}\,d\mu_k\ \ge -h(P),\\
 J_s&=h(S)+\frac{P(-s)}{S(-s)}
          \int\frac{x(1-x)S^2}{x+s}\,d\mu_k<h(S).
\end{aligned}
$$
第一式用 $x(1-x)/(x+s)=1+s-x-s(1+s)/(x+s)$，第二式用 $[P-P(-s)S/S(-s)]/(x+s)$ 首一且次数 $d-1$。现在 $P(-s)/S(-s)<0$。第一式在 $s=0$ 时亦用原积分的连续值。

由 (4) 代回，按两范数之和归一，得到
$$
\begin{aligned}
 \frac{d+k-3/2}{2d+k-1}
 &\le p_{2d-1}(\mu_k)
 <\frac{d+k-1}{2d+k-1},\\
 \frac{d-1/2}{2d+k}
 &\le p_{2d}(\mu_k)
 \le\frac{d}{2d+k}.
\end{aligned}\tag{5}
$$
偶项右端实际也严格。上面的 $J_s+h(P)$ 对 $s>0$ 严格正，而 $xg(x)$ 在零端趋零、在一端趋 $1/3$。取 $0<x_1<x_2<1$ 使 $x_2g(x_2)-x_1g(x_1)>0$。对应单个核的差为 $s(x_2-x_1)/[(x_2+s)(x_1+s)]$，在 $s\to0$ 及 $s\to\infty$ 时均趋零。由 (4) 知某个远离零的紧区间对所有充分大的 $m$ 有一致的正质量下界，故积分极限中严格性保留。

对 $\nu_{k,\alpha}$ 同样计算，右端恒为零，给
$$
 p_{2d-1}=\frac{d+k-1}{2d+k+\alpha-1},\qquad
 p_{2d}=\frac d{2d+k+\alpha}.
$$
因此 (5) 的右侧是 $\nu_{k,0}$ 的典范矩。左侧严格大于在 $\nu_{k,2}$ 典范矩序列前添两个零所得的每一项（$d=1$ 直接看）。由 (2) 的单调性得 (3)。

## Jacobi 端的微分方程

设 $Q$ 为 $\nu_{b,a}$ 下的 $n$ 次首一正交多项式，$b>0,a\ge0$。设
$$
 H_{n,b,a}=AD\,\frac{Q'(A)}{Q(A)}-nD
          =D\sum_{Q(\xi)=0}\frac{\xi}{A-\xi}.
$$
由 $[x(1-x)\nu'_{\rm den} / \nu_{\rm den}]=(b-1)(1-x)-a x$（$\nu_{\rm den}$ 表示密度）和积分分部，算子 $x(1-x)\partial_x^2+[b-(b+a+1)x]\partial_x$ 对称，保持多项式次数上界。比较最高次项，$Q$ 的特征值为 $-n(n+b+a)$。代入其对数导数得
$$
 AD H'+H^2+[(2n+b-1)D+aA]H=n(n+b-1)D.
 \tag{6}
$$
由[式 (2)](exact.md)，对 $\nu_{k,\alpha}$ 的 $\delta_N=H_1-H_2$，下标及参数取值如下。

| $N$ | $H_1$ | $H_2$ | $\beta$ | $c$ |
|---|---|---|---:|---:|
| $2d$ | $H_{d,k+1,\alpha}$ | $H_{d,k,\alpha+1}$ | $2d+k$ | $d$ |
| $2d-1$ | $H_{d,k,\alpha}$ | $H_{d-1,k+1,\alpha+1}$ | $2d+k-1$ | $d+k-1$ |

两行均有
$$
 AD\delta_N'+[H_1+H_2+\beta D+\alpha A]\delta_N=cD+H_2 .
 \tag{7}
$$
在 $A\downarrow1$ 时 $\delta_N\to0$。若首次达到 $1/2$，则
$$
 AD\delta_N'=(c-\beta/2)D-\alpha A/2-1/4.
$$
取上比较测度 $\nu_{k,0}$，偶数 $N$ 的右端为 $-kD/2-1/4$，奇数 $N$ 且 $k=1$ 时为 $-1/4$，均不可能首次从下方达到。于是对 $\mu_1$ 的全部 $N$，以及对 $\mu_k$ 的全部偶数 $N$，$\delta_N<1/2$。等价地，相同预算下单平方余项宽度严格小于完整矩宽度的两倍。$N=0$ 时本来就相等。
