# 零点已验证到多高，可以保证多宽的 Weil 正性窗

设
$$
 \nu=1-\left(\frac{\sin 2}{2}\right)^2,\qquad
 c_*=2-\gamma_{\rm E}-\log\nu,\qquad b_*=e^{2-\gamma_{\rm E}}.
$$

**从有限高度到窗宽。** 对任意 $\epsilon>0$，存在 $L_0(\epsilon)$。若 $L\ge L_0(\epsilon)$ 且 Riemann $\zeta$ 的全部非平凡零点在高度 $|\Im\rho|\le H$ 内都满足 $\Re\rho=1/2$，其中

$$
 \log H \ge e^L+3L+\log L+c_*+\epsilon, \tag{1}
$$

则对支撑在 $[-L,L]$ 的任意复值测试函数，在[固定窗证明](README.md)给出的同一形式域和归一化下，一致有

$$
 Q(f)\ \ge\
 \exp\!\left(-(b_*+\epsilon)L^2\exp(e^L+2L)\right)\|f\|_2^2. \tag{2}
$$

例如令 $\ell=\log\log H$，则当 $H$ 充分大且满足相应的零点条件时，可取
$$
 L=\ell-\frac{3\ell+\log\ell+c_*+2\epsilon}{\log H}.
$$
这是将 (1) 在 $\ell$ 处展开所得。较小支撑按零延拓继承 (2) 中这个 $L$ 的下界。这里没有数值化 $L_0$，实际高度 $3\cdot10^{12}$ 的可用证书另见 [半宽 $11/4$ 的完整估计](README.md)。

## 1. 误差改为相对估计

沿用固定窗证明的 $G=FF^\#$、$h$、$W=1-h$、$s(z)=\sin(az)/(az)$、$N,M$、扩大窗 $A=L+Na$ 和 $\mathcal W$ 的记号。先取光滑紧支撑、$\|f\|_2=1$。定义

$$
 Z=\int_\mathbb R h(t)|F(t)|^2\frac{dt}{2\pi}.
$$

直接估未知零点时，$|G(z_\rho)|\le2Le^L$ 完全忽略了 $Z$ 可能非常小。这里把最坏误差规模改到 $Z$。因为 $hG$ 的反变换支撑在 $[-2A,2A]$，且实轴上 $hG\ge0$，反演积分给出反变换的绝对值处处至多 $Z$。再变回去得

$$
 |h(z)G(z)|\le 4Ae^A Z\qquad(|\Im z|\le1/2). \tag{3}
$$

取 $H_0\le H$。若在 $|\gamma|>H_0$、$|\Im z|\le1/2$、$\gamma=\Re z$ 时

$$
 |W(z)|\le D(H_0/|\gamma|)^2,\qquad D<1/2 ,
$$

则此处 $|h(z)|\ge1/2$。用固定窗证明的 $\sum_{|\gamma|>H_0} \gamma^{-2}<9$（这里 $H_0>1$），从显式公式的零点侧得到

$$
 \mathcal W(WG)\ge-72 A e^A H_0^2 D Z . \tag{4}
$$

$|\gamma|\le H_0$ 部分只需非负，其余部分按非实项的共轭配对取实部。这一步使未知零点上的衰减只须克服 $A e^A H_0^2$。

## 2. 选取参数

固定小量 $\delta>0$，稍后依 $\epsilon$ 而定。取

$$
\begin{aligned}
 A&=L+e^{-L},\qquad
 T=\exp(e^L+2L+1-\gamma_{\rm E}-\log2+\delta),\qquad B=eT,\\
 M&=\lceil (e+\delta)LT\rceil,\qquad N=\lceil(1/\nu+\delta)M\rceil,\\
 a&= e^{-L}/N,\qquad H_0=2/a.
\end{aligned}
$$

于是

$$
 \log H_0=e^L+3L+\log L+
 1-\gamma_{\rm E}+\delta+\log(e+\delta)+\log(1/\nu+\delta)+o(1).
$$

当 $\delta\downarrow0$ 时这里的常数项趋于 $c_*$。按 (1)，固定充分小的 $\delta$ 后，对充分大的 $L$ 有 $e^{5A}\le H_0\le H$。由[素数平移范数估计 (15)](prime_norm.md) 及 $e^A=e^L+1+o(1)$，

$$
 \log(T/(2\pi))-1/T-R(A)\ \ge\ \delta+o(1) .
$$

所以在 $|t|\ge T$ 上有 $D_{\Gamma}(t)-R(A)\ge\delta/2$，其中 $D_\Gamma(t)=\Re\psi(1/4+it/2)-\log\pi$。和固定窗一样，先对全部 $hG$ 的物理分解应用素数平移范数，再按实频率划分剩余积分。这个论证不需要点态控制素数三角和。

## 3. 未验证零点的乘子

在 $|\gamma|=|\Re z|\ge H_0$、$|\Im z|\le1/2$ 处记 $b=|s(z)|^2$。有

$$
 b\le1-\nu+O(a),\qquad b\ll(H_0/|\gamma|)^2 .
$$

确实，$\sin x/x$ 在 $[2,\pi]$ 单调降至零，之后绝对值至多 $1/\pi<\sin 2/2$。其复延拓满足 $|s(z)-s(\gamma)|\le (a/2)e^{a/2}$，由均匀概率积分表示直接得出。第二式用 $|\sin(az)|\le\cosh(a/2)$ 即可。再由
$|1-s^2|^2=(1-b)^2+4(\Im s)^2$
得 $|1-s^2|\le(1-b)(1+O(a^2))$，因 $1-b$ 离零有一致距离。

将以上代入
$W=\sum_{k=0}^{M-1}\binom Nk(1-s^2)^k s^{2(N-k)}$。
注意 $Na^2=o(1)$，且对 $k<M$ 有 $\binom Nk=\frac N{N-k}\binom{N-1}k\ll\binom{N-1}k$。故

$$
 |W(z)|\ll b\Pr\{\operatorname{Bin}(N-1,1-b)\le M-1\}.
$$

因为 $M/N\to (1/\nu+\delta)^{-1}<\nu$，而 $1-b\ge\nu-O(a)$，故存在常数 $d_\delta>0$ 使得 $1-b-(M-1)/(N-1)\ge d_\delta$ 最终一致成立。Hoeffding 不等式将上式概率控制在 $\exp(-2(N-1)d_\delta^2)$ 以内，给出 $D\ll_\delta e^{-c_\delta M}$，其中 $c_\delta>0$。式 (4) 现在给 $\mathcal W(WG)\ge-o(Z)$，因为 $\log H_0=O(e^L)$ 且 $M/e^L\to\infty$。

## 4. 高频正余量和极项

取
$$
 q=(aT)^2/3,\qquad p=1-\left(\frac{\sin(aB)}{aB}\right)^2 .
$$

这里 $aB\to0$，故 $p/q\to e^2$。在 $|t|\le T$ 有 $1-s(t)^2\le q$，在 $|t|\ge B$ 有 $1-s(t)^2\ge p$，仍由第一瓣的单调性和旁瓣界得到。写 $C=\binom NM$。由固定窗证明的带外质量恒等式和实轴二项尾估计，

$$
 h(t)\le Cq^M\quad (|t|\le T),\qquad
 Z\ge\tfrac12 C p^M(1-p)^{N-M}e^{-2LB}. \tag{5}
$$

极项处有 $|h(\pm i/2)|\le4Cq^M$，因为 $a^2\le q$、$Na^2<1/2$ 最终成立，固定窗的几何级数证明可直接使用。对低频用 $D_\Gamma>-7$，则

$$
 \mathcal W(hG)\ge(\delta/2)Z-
 \left(7+R(A)+\delta/2+16Le^L\right) C q^M .
$$

这里保留了奇部极项可能为负时的全部误差。由 (5) 和 $N\asymp_\delta M$ 得

$$
 \log\frac{Cq^M}{Z}
 \le M\log(q/p)-(N-M)\log(1-p)+2LB+\log2
 =(-2\delta+o(1))LT .
$$

故 $Q(f)=\mathcal W(hG)+\mathcal W(WG)\ge(\delta/4)Z$ 最终成立。

## 5. 展开常数

由 $a=e^{-L}/N$，$N\asymp_\delta LT$，有 $\log p=-2L-2\log L+O_\delta(1)$。式 (5) 只用 $C\ge1$ 就给

$$
 \log Q(f)\ge -(2+o(1))LM
 =-\left((e+\delta)e^{1-\gamma_{\rm E}+\delta}+o(1)\right)
 L^2\exp(e^L+2L).
$$

令 $\delta$ 足够小，使这个系数极限小于 $b_*+\epsilon$，同时第 2 节的高度常数小于 $c_*+\epsilon$，即得 (2)。对一般函数按固定窗证明末节的稠密性延拓。

---

2026-12-12，母题 EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY，Driver EM-DVR-3EFD0A 作者线，子代理 weil 推导。这里给的是充分条件。未对窗宽代价常数做最优性断言，也没有验证任何新的零点高度。
