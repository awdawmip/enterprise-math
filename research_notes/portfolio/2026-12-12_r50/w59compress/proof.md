# 对数奇性、正交多项式的负矩与近优保证

记
$$
 d\nu_{K,\alpha}=x^{K-1}(1-x)^\alpha dx,\qquad
 \phi(x)=\int_0^1\frac{dt}{1-(1-x)t^2},\qquad
 d\mu_k=\phi\,d\nu_{k,1/2}.
$$
沿用[单尺度相位的有限矩](../w59rg/comparison.md)。已知 $M_k,\ldots,M_{k+N}$ 时，只允许用到 $\mu_k$ 的第零至第 $N$ 次矩，$k\ge1$。取 $z\in(0,1),\ A=1/z$。

## 一、一个统一的二次极值

记
$$
 Z=x^b(1-x)^a(1-zx)^e,\quad
 Q_f(p)=\int\frac{Zp^2}{1-zx}\,f\,d\nu_{k,1/2},\qquad
 L_f=\min_{\deg p\le d,\ p(A)=1}Q_f(p).
 \tag{1}
$$
真实权用 $f=\phi$。这里每次只取下表一行，$a,b,e$ 依次各为 0 或 1。

| 用途 | $(b,a,e)$ | 次数 $d$ | 最大已知矩次数 $N$ |
|---|---|---:|---:|
| Radau 下端 | $(1,0,0)$ | $d\ge0$ | $2d$ |
| Radau 上端 | $(0,1,0)$ | $d\ge0$ | $2d$ |
| Gauss 下端 | $(0,0,0)$ | $d\ge1$ | $2d-1$ |
| Lobatto 上端 | $(1,1,0)$ | $d\ge0$ | $2d+1$ |
| 单平方余项 | $(0,0,1)$ | $d\ge0$ | $2d$ |

对 $e=0$，上下端多项式是
$$
 H_p=\frac{1-Zp^2/Z(A)}{1-zx}.
$$
第一、三行给下端，第二、四行给上端，实际误差都是 $Q_\phi(p)/|Z(A)|$。由[有限矩精确证明](../w59radau/exact.md)，最优宽度 $W_N$ 恰等于同一 $N$ 两个最小误差之和。行中 $d$ 是各端自己的次数。对 $e=1$，$Q_\phi(p)$ 直接由已知矩算出，区间宽度为 $zQ_\phi(p)/(1-z)$。奇数 $N$ 取出第一项后对 $x\mu_k=\mu_{k+1}$ 用单平方行，再乘 $z$。

对任意正权 $f$，可行多项式之间的差为 $(1-zx)q,\ \deg q<d$，故 (1) 的极小多项式恰为 $Z f\nu_{k,1/2}$ 下 $d$ 次正交多项式 $P$ 除以 $P(A)$。在 $e=0$ 时 $L_\phi$ 本身可能用到未知的真实值，但改变 $p$ 所产生的二次型差只用到已知矩。

## 二、正有理权

取整数 $m\ge2$，$J=2m,\ \epsilon=2^{-J}$。令 $y=1-x$，把 $\phi$ 的积分先截到 $[0,1-\epsilon]$ 得 $\phi_\epsilon$。在第 $j$ 段 $[u,v]=[1-2^{-j},1-2^{-j-1}]$，$0\le j<J$，取
$$
 f(x)=\sum_{j=0}^{J-1}
 \sum_{i=0}^{m-1}
 \frac{y^i}{(1-u^2 y)^{i+1}}
 \int_u^v(t^2-u^2)^i\,dt
 =\frac{H(x)}{D(x)} .
 \tag{2}
$$
所有系数有理，共同分母 $D=\prod_j(1-u^2 y)^m$，其中 $u=0$ 的因子为一。故
$$
 r=\deg D=m(2m-1),\qquad \deg H\le r+m-1 .
$$
在 $[0,1]$ 上 $D,H$ 皆正。几何展开的公比 $y(t^2-u^2)/(1-u^2y)$ 至多 $(v^2-u^2)/(1-u^2)\le1/2$，从而
$$
 (1-2^{-m})\phi_\epsilon\le f\le \phi_\epsilon\le\phi,\qquad
 0\le -xf'/f\le4/9 .
 \tag{3}
$$
后一条需检查导数。未截断项和余项按 $y$ 展开均为非负系数，故 $0\le -f'\le -\phi_\epsilon'$。$-\phi_\epsilon'/\phi_\epsilon$ 是 $t^2/(1-yt^2)$ 按 $(1-yt^2)^{-1}$ 加权的均值，恢复末段只会增大它。同时
$$
 -x\phi'/\phi=\frac{1/\phi-x}{2(1-x)}\le1/3.
$$
等式从原积分或 $\operatorname{atanh}$ 形式求导，不等式由 $\phi\ge 1/(1-y/3)$ 得出。除以 $1-2^{-m}\ge3/4$ 即证 (3)。

实际计算只用乘积 $H(1-zx)^e$ 的有理系数。设 $K=k+b,\ \alpha=1/2+a$，定义子空间
$$
 \mathcal V=\{p\in\mathbb R[x]_{\le d}:
  \int p(x)q(x)H(x)(1-zx)^e\,d\nu_{K,\alpha}(x)=0
               \text{ 对一切 }\deg q<d-r\}.
 \tag{4}
$$
$\dim\mathcal V=\min(d,r)+1$，因为这些条件在 $\deg p<d-r$ 上的矩阵正定。若 $d\le r$ 则条件为空。由 $H=D f$，(1) 中用权 $f$ 的多项式 $P$ 落在 $\mathcal V$，因为 $\deg Dq<d$。我们只在 $\mathcal V$ 上求真实极值
$$
 \widehat L=\min_{p\in\mathcal V,\ p(A)=1} Q_\phi(p).
$$
这个限制甚至无需计算 $P$ 或任何有理权的非有理积分。

## 三、正交密度在左端的负矩

下证对于 $d\ge1$、所有 $K\ge1,\ \alpha=1/2,3/2$，$e=0,1$ 及 (2) 的 $f$，概率测度
$$
 d\sigma=\frac{P^2\,d\omega}{\int P^2\,d\omega},
 \qquad d\omega=f(x)(1-zx)^e\,d\nu_{K,\alpha}
$$
满足
$$
 \boxed{\quad R(s):=\int\frac{d\sigma(x)}{x+s}\le\frac{C_e}{\sqrt s},
 \qquad C_e=\frac{18}{\sqrt{35}}\left(1+\frac{18e}{55}\right),\quad s>0 .\quad}
 \tag{5}
$$
这里 $P$ 为 $\omega$ 的首一 $d$ 次正交多项式，$K$ 无上界，$s$ 可以任意接近零。若仅用 $P$ 的次数和一般多项式的端点上界，会带入随 $d$ 增大的因子。

令 $L(s)=\sum_{P(\xi)=0}1/(s+\xi)$，$\eta=4/9$。密度 $\omega_{\rm den}$ 有
$$
 B(x)=x(1-x)\frac{\omega_{\rm den}'(x)}{\omega_{\rm den}(x)}
 \ \ge\ (K-1-\eta)(1-x)-(\alpha+e)x
$$
因为 $z(1-x)\le1-zx$。积分 $[v(x)P(x)^2\omega_{\rm den}(x)]'$，其中
$v=x(1-x)/(x+s)=1+s-x-s(1+s)/(x+s)$，两端的边界项为零。用正交性，
$$
 \int\frac{P'P}{x+s}\,d\omega
 =\frac{P'(-s)}{P(-s)}\int\frac{P^2}{x+s}\,d\omega
 =-L(s)R(s)\int P^2\,d\omega.
$$
第一式只需减去使分子在 $-s$ 取零的 $P$ 倍数并作多项式除法。又 $\int x P'P\,d\omega=d\int P^2\,d\omega$。因此
$$
 s(1+s)(-R'+2LR)+[(K-1-\eta)(1+s)+(\alpha+e)s]R\le S+e,
 \quad S=2d+K+\alpha-\eta .
 \tag{6}
$$

因为 $f(1-zx)^e$ 递减，按[零点移动公式](../w59radau/uniform.md)（第三节），$P$ 的零点逐个不大于 $\nu_{K,\alpha}$ 的 $d$ 次正交零点。故 $L\ge L_0$，其中 $L_0$ 以对应 Jacobi 零点定义。[Jacobi 方程](../w59radau/comparison.md)在 $-s$ 给出
$$
 s(1+s)(L_0^2+L_0')+[K+(K+\alpha+1)s]L_0=d(d+K+\alpha).
$$
$L_0'<0$，从而
$$
 2s(1+s)L\ge
 \Psi-[K+(K+\alpha+1)s],\qquad
 \Psi=\sqrt{[K+(K+\alpha+1)s]^2+4s(1+s)d(d+K+\alpha)}.
$$
$\sqrt s R(s)$ 在两端趋零，右端显然，左端因 $K\ge1$、固定 $f,P$ 的密度有界而为 $O(\sqrt s\,|\log s|)$。取其内部最大值点，此时 $-R'=R/(2s)$。代入 (6)，得
$$
 [\Psi-(1/2+\eta)-(3/2+\eta-e)s] R(s)\le S+e .
$$
直接展开
$$
 \Psi^2\ge (1+9s/4)^2+s S^2.
$$
事实上常数项为 $K^2$，减去 $s S^2$ 后的一次项为 $K^2+2K-\alpha^2+2\eta(2d+K+\alpha)-\eta^2$，在 $d=K=1$、两种 $\alpha$ 下都大于 $9/2$，此后增加。二次项不小于 $(1+1/2+1)^2$。以上减去的两个线性项之和至多 $(17/18)(1+9s/4)$。由 Cauchy 不等式，中括号至少为 $(\sqrt{35}/18)\sqrt s\, S$。$S\ge55/18$，这就证明 (5)。

## 四、相对损失

由 $\phi\ge f$ 和 (4) 中 $P$ 的可行性，
$$
 1\le\frac{\widehat L}{L_\phi}
 \le\frac{Q_\phi(P/P(A))}{L_f}
 =\frac{\int (1-zx)^{-1}(\phi/f)\,d\sigma}
         {\int(1-zx)^{-1}\,d\sigma}.
$$
右侧用 (3) 把 $\phi/f$ 换为 $\phi/\phi_\epsilon$ 乘 $1/(1-2^{-m})$。刚才的对数导数比较说明 $\phi/\phi_\epsilon$ 递减，核 $(1-zx)^{-1}$ 递增。逆序平均不等式允许去掉这个核，即上界为
$$
 \frac1{1-2^{-m}}\left(1+\frac{\int(\phi-\phi_\epsilon)\,d\sigma}{1-\epsilon}\right)
$$
因为 $\phi_\epsilon\ge1-\epsilon$。末段令 $u=1-t\in[0,\epsilon]$，则 $1-(1-x)t^2\ge (2-\epsilon)u+(1-\epsilon)^2x$。由 (5) 和非负交换积分，
$$
 \int(\phi-\phi_\epsilon)\,d\sigma
 \le \frac{2C_e\sqrt\epsilon}{(1-\epsilon)\sqrt{2-\epsilon}}.
$$
$0<\epsilon\le1/16$，因此 $2C_e/[(1-\epsilon)^2\sqrt{2-\epsilon}]$ 在 $e=0$ 时小于 $5$，在 $e=1$ 时小于 $7$。代回得
$$
 \boxed{\qquad 1\le\widehat L/L_\phi\le1+\frac{6+2e}{2^m-1} .\qquad}
 \tag{7}
$$
$d=0$ 或 $d\le r$ 时两个极值本来就相等。对于 $e=0$，上下端分别乘各自的正因子 $1/|Z(A)|$ 再相加得宽度比的同一上界。没有把符号不同的两端函数值当成正量各自作相对估计。
