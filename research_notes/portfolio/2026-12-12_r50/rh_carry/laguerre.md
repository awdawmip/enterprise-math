# 只看稀疏阶数的一侧带符号矩

保留[两壳公式](shells.md)中的 $J(n), W(N)$。以下检验用的输入只有原进位和 $\Lambda$。这是一个等价的解析障碍，不能从有限阶检验推出 RH。

## 1. 每阶一个实数，且可截成有限和

令 $L_m(x)=\sum_{k=0}^m\binom mk(-x)^k/k!$，定义
$$
 j(t)=e^{t/2}\frac{J(\lfloor e^t\rfloor)}{\lfloor e^t\rfloor},\qquad
 A^{\rm Lag}_m=\int_0^\infty j(t)e^{-t}L_m(2t)\,dt,\qquad m=0,1,\ldots.
$$
$t$ 仅是自然对数坐标。此处 $\int_{\log N}^{\log(2N)}j(t)^2dt=W(N)$ 精确成立。记
$$
 P_m(t)=2\sum_{v=0}^{m}2^v\frac{d^v}{dt^v}L_m(2t),\qquad
 F_m(x)=x^{-1/2}P_m(\log x).
$$
因 $P_m/2-P_m'=L_m(2t)$，按整数格积分即为
$$
 A^{\rm Lag}_m=\sum_{n\ge1}\frac{J(n)}n\,[F_m(n)-F_m(n+1)].
 \tag{1}
$$
给实际检验取
$$
 X_m=2^{14(m+1)},\qquad a_m=\sum_{1\le n<X_m}\frac{J(n)}n\,[F_m(n)-F_m(n+1)].
$$
则 $|a_m-A^{\rm Lag}_m|\ll (2/5)^m$。具体地，由生成函数
$\sum_{m\ge0}L_m(2t)z^m=(1-z)^{-1}\exp(-2tz/(1-z))$，在 $|z|=1/20$ 上 $\Re(-z/(1-z))\le1/21$，故
$$
 |L_m(2t)|\le(20/19)20^m e^{2t/21}.
$$
又 $|J(n)/n|\le3/2$，从 $t=\log X_m$ 积到无穷，误差 $\ll20^m X_m^{-17/42}$。由于 $50^3<2^{17}$ 得结论。这里的指数长截断是严谨的有限表达式，未给出多项式时间算法。

## 2. 单侧判据

**定理。** 令 $m_k=\lfloor k^{3/2}\rfloor$。以下命题等价。

1. RH 成立。
2. 存在固定有限的 $A$ 使 $W(2^k)=O((1+k)^A)$。
3. $\limsup_{k\to\infty}a_{m_k}\le1/10$。
4. 对每个 $\varepsilon>0$，充分大 $k$ 都有 $a_{m_k}\le e^{\varepsilon m_k}$。

第 3、4 项也可以统一把 $a$ 换成 $-a$，或者改用未截断的 $A^{\rm Lag}$。第 1、2 项的等价是原前沿结论。本文给原算术到第 3、4 项的桥。每个 $k$ 只需一个实数的一侧，且阶数集合自然密度为零。

先给出不依赖 RH 的公式。记
$$
 q_\rho=\frac{\rho+1/2}{\rho-3/2},\qquad
 w_\rho=\frac{m_\rho(2^\rho-b)}{\rho(3/2-\rho)} .
$$
则
$$
 A^{\rm Lag}_m=\sum_\rho w_\rho q_\rho^m+e_m,\qquad
 \sum_{m\ge0}|e_m|^2<\infty,\qquad |e_m|\ll (1+m)^{-1/4}. \tag{2}
$$
对每个 $m$，零点和绝对收敛。任意 $T\ge2$ 时删掉 $|\gamma|>T$ 部分的误差还有无条件显式阶
$$
 \left|\sum_{|\gamma|>T}w_\rho q_\rho^m\right|
 \ll\frac{\log(2T)}{T}\exp(m/T^2). \tag{3}
$$
例如 $T=\sqrt m$ 时这部分 $O(\log m/\sqrt m)$。$q_\rho$ 是 [Sekatskii 广义 Li 判据](https://arxiv.org/abs/1304.7895)中参数 $a=-1/2$ 的既有分式。此处的系数 $w_\rho$、误差与单侧稀疏抽取来自固定计数中心的真实进位观察。本稿不主张分式或一般 Li 型方法的首创性。

**证明 (2)。** 依 (3) 式的[两壳推导](shells.md)把上、下两行相加，在 $kL\le t<(k+1)L$ 上有
$$
 j(t)=bZ(t)-\sqrt2\,Z(t+L)+r_1(t),
 \qquad \|r_1\|_{L^2([kL,(k+1)L])}\ll2^{-k/4}.
$$
再把 $Z$ 的光滑修正归入 $r$，得到
$$
 j(t)=\sum_\rho \frac{m_\rho(2^\rho-b)}{\rho}e^{(\rho-1/2)t}+r(t),
 \qquad \int_0^\infty |r(t)|^2e^{t/4}dt<\infty .
$$
首窗的对数奇性平方可积。零点和按高度在每个紧窗的 $L^2$ 意义收敛。由两壳式 (5) 的粗尾界，第 $k$ 个窗在高度 $T$ 以上的误差至多 $O(2^{k/2}\log(2T)/\sqrt T)$。对固定 $m$ 乘 $e^{-t} L_m(2t)$ 积分，因 $\sum_k2^{-k/2}(1+k)^m<\infty$，可交换极限与积分。每项用有限展开
$$
 \int_0^\infty e^{-zt}L_m(2t)\,dt=(z-2)^m/z^{m+1}
 \quad(\Re z>0)
$$
代入 $z=3/2-\rho$。$|w_\rho|\ll m_\rho/(1+\gamma^2)$ 且
$$
 |q_\rho|^2=1+\frac{4(\beta-1/2)}{(3/2-\beta)^2+\gamma^2}.
$$
所以 $|q_\rho|^m\le e^{m/T^2}$ 对 $|\gamma|>T$ 成立，零点计数给 (3)。

剩下 $e_m=\int_0^\infty r(t)e^{-t}L_m(2t)\,dt$。由 Laguerre 多项式在权 $e^{-x}$ 下的正交归一性，$\sqrt2 e^{-t}L_m(2t)$ 是正交归一系，故 Bessel 不等式给平方可和。再用带权 Cauchy–Schwarz，
$$
 |e_m|^2\ll\int_0^\infty e^{-9t/4}L_m(2t)^2dt
 =\frac49\sum_{j=0}^m \left[\binom mj(8/9)^j(1/9)^{m-j}\right]^2
 \ll (1+m)^{-1/2}.
$$
中间等号把 $x=9t/4$ 代入，用 $L_m(px)=\sum_j\binom mjp^j(1-p)^{m-j}L_j(x)$，这是直接按幂比较的恒等式。末步用二项分布最大点质量的 Stirling 界。后续只需 $e_m\to0$。

**临界线上的绝对常数。** 若 RH 成立，则所有 $|q_\rho|=1$，且 $|3/2-\rho|>|\rho|$。所以
$$
 \limsup_{m\to\infty}|a_m|\le\sum_\rho|w_\rho|
 \le(\sqrt2+b)\sum_\rho m_\rho|\rho|^{-2}
 =(\sqrt2+b)(2+\gamma_E-\log(4\pi))<1/10 . \tag{4}
$$
最后等号由 $\xi(s)=\tfrac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)$ 的 Hadamard 乘积，将 $\xi'/\xi$ 在 1 和 0 的值相减，得 $\sum m_\rho/(\rho(1-\rho))=2\xi'(1)/\xi(1)=2+\gamma_E-\log(4\pi)$。RH 下 $1-\rho=\bar\rho$。粗常数已足够，$\gamma_E<H_{1000}-\log1000<0.578$，Archimedes 界 $\pi>223/71>3.14$ 给 $\log(4\pi)>\log(12.56)>2.53$，且 $\sqrt2+b<2.03$。对数下界均由[有理级数](phase.md)核对。

**非临界线的有限最大模族。** 若 RH 不成立，函数方程给至少一个 $\beta>1/2$。由 $|q_\rho|\to1$ 当 $|\gamma|\to\infty$，最大模 $R>1$ 在非空有限集 $\mathcal M$ 上取得，其他模统一 $\le R'<R$，可取 $R'>1$。$q_\rho$ 对零点单射，因非平凡零点非实而无正实值。实区间 $(0,1)$ 上用正的交错级数 $\eta(s)$ 即排除实零点。$w_\rho\ne0$，因 $|2^\rho|>1>b$。由 (1)–(3)
$$
 a_m/R^m=\sum_{\rho\in\mathcal M} w_\rho(q_\rho/R)^m+o(1).
 \tag{5}
$$
右侧有限和实值且一致有界。

**稀疏阶数不丢频率。** 对任意 $|\omega|=1,\ \omega\ne1$，有
$$
 \frac1K\sum_{k=1}^K\omega^{\lfloor k^{3/2}\rfloor}\longrightarrow0 .
 \tag{6}
$$
简证如下。记 $e(x)=\exp(2\pi i x)$。对固定 $c\ne0$，序列 $e(c k^{3/2})$ 的均值为零。取固定正位移 $h$，相位差 $f(x)=c((x+h)^{3/2}-x^{3/2})$ 的导数模单调递减，且在 $[Y,2Y+1]$ 上为 $\asymp_{c,h}Y^{-1/2}$。令 $d_k=f(k+1)-f(k)$。大 $Y$ 时 $|d_k|<1/2$，倒数 $1/(e(d_k)-1)$ 的上界和总变差均 $O_{c,h}(\sqrt Y)$，后者由沿该实区间积分 $O(|d|^{-2})$ 得。以此倒数乘 $e(f(k+1))-e(f(k))$ 再分部求和，得该段的相位差和 $O_{c,h}(\sqrt Y)$。二分求和可知每个固定非零位移的相关均值为零。将原均值换成 $H$ 个相邻位移均值的平均，边缘误差 $O(H/K)$，Cauchy–Schwarz 展开后平方上极限至多 $1/H$。令 $H$ 增大即得断言。

因此 $\{k^{3/2}\}$ 等分布。写 $\omega=e(\theta),\ \theta\notin\mathbb Z$，把 $e(-\theta\{x\})$ 在一周期上用三角多项式作 $L^1$ 逼近。这里可先在端点短区间内改成连续周期函数，再一致逼近。绝对误差是 Riemann 可积的，故在 $\{k^{3/2}\}$ 上平均也可任意小。每个有限频率乘 $e(\theta k^{3/2})$ 都对应非零 $c=\theta+j$。得 (6)。

由 (5)、(6)，$a_{m_k}/R^{m_k}$ 一阶平均趋于 0，二阶平均趋于 $\sum_{\rho\in\mathcal M}|w_\rho|^2>0$。因此在某个常数 $\delta>0$ 下，它大于 $\delta$ 和小于 $-\delta$ 的两组 $k$ 都有正下密度。确实，统一上界 $M$ 给 $\operatorname{avg}|x_k|\ge\operatorname{avg}x_k^2/M$，再分别取正部和负部。取 $\varepsilon<\log R$ 就否定第 4 项及其负号版本。与 (4) 合并，得所述等价。另有精确增长率
$$
 \limsup_{k\to\infty}\frac{\log(1+\max(a_{m_k},0))}{m_k}
 =\max\{0,\sup_\rho\log|q_\rho|\}.
$$
在 RH 下，(2)、(6) 和绝对可和还给 $\operatorname{avg}_k a_{m_k}\to0$ 及 $\operatorname{avg}_k a_{m_k}^2\to\sum_\rho|w_\rho|^2>0$。

## 3. 对母题的含义

为完整起见，第 2 项也可直接连到第 4 项。若 $W(2^k)\ll(1+k)^A$，在 $0\le t\le\log X_m$ 上用 Cauchy–Schwarz 和 $\int_0^\infty e^{-2t}L_m(2t)^2dt=1/2$，得 $|a_m|\ll(1+m)^{(A+1)/2}$。反向从第 4 项先用 (5)、(6) 得 RH，再由两壳式 (5) 在 RH 下的一致窗范数界得到 $W(N)=O(1)$。这避免把未证明的上壳、下壳或端点小量插进推论。

留下的检验只含有限整数进位的显式和。在稀疏阶数上为这些和证明任一侧次指数上界，已需解决整条 RH 障碍。正权计数、首矩为正或有限多阶数值稳定均不能替代这条无限量词。
