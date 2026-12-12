# 素数幂平移算子的范数如何记录零点

本文研究[半宽 $11/4$ 证书](README.md)中实际出现的算子。设 $A>0$，在 $L^2[-A,A]$ 上把函数补零到整条实轴，定义

$$
 P_A f(x)=\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
 \left(f(x+\log n)+f(x-\log n)\right),\qquad R(A)=\|P_A\|_{2\to2}.
$$

$\Lambda$ 为 von Mangoldt 函数。只需 $n\le e^{2A}$，相切项几乎处处为零。算子自伴、保非负函数。由 $|\langle f,P_A f\rangle|\le\langle |f|,P_A|f|\rangle$，范数就是 Rayleigh 商上确界。按物理支撑包含关系 $R(A)$ 单调不减，无需假定顶端是特征值。

**结论一。** 记 $\Theta=\sup_\rho\Re\rho$，取遍 Riemann $\zeta$ 的非平凡零点。无条件有

$$
 2\Theta-1=\limsup_{A\to\infty}
 \frac{\log\big(1+\max(0,R(A)-e^A)\big)}{A}. \tag{1}
$$

**结论二。** 若高度 $|\Im\rho|\le H$ 内的非平凡零点均在临界线上，且 $H\ge e^{5A}$，则当 $A$ 充分大时有一致渐近

$$
 R(A)= e^A+2A-2-2\gamma_{\rm E}
 -\sum_{|\gamma|\le H}\frac{e^{2i\gamma A}}{(1/2+i\gamma)^2}
 +o(1). \tag{2}
$$

$\gamma_{\rm E}$ 为欧拉常数，$\gamma$ 为零点虚部，正负都取，计重数。一致的含义是给定任意误差，存在只依赖它的 $A_0$，使所有满足所列假设的 $A\ge A_0$ 和 $H$ 都适用。没有假定有限高度验证能延伸到任意大高度。由 (1)、(2) 得

$$
 \mathrm{RH}\quad\Longleftrightarrow\quad R(A)\le e^A+2A+O(1)\quad(A\longrightarrow\infty). \tag{3}
$$

判据右侧需要对全部大窗成立，几个有限窗的精确计算不会给出该方向的证明。式 (2) 另给出[有限高度到 Weil 正性窗宽的传递](height.md)。

## 1. 初等归约和单向检验

后文写 $P=P_A$，$X=e^{2A}$，并记

$$
 \psi_0(y)=\sum_{n\le y}\Lambda(n),\quad E(y)=\psi_0(y)-y,\quad
 m(y)=\sum_{n\le y}\frac{\Lambda(n)}n,\quad
 S(y)=\sum_{n\le y}\Lambda(n)\log(y/n).
$$

这里 $\psi_0$ 是右连续的 Chebyshev 函数。用经典素数定理及其 $E(y)\ll y/\log^2 y$ 误差，有

$$
 \int_1^\infty E(y)\frac{dy}{y^2}=-1-\gamma_{\rm E},\qquad
 m(y)=\log y-\gamma_{\rm E}+o(1). \tag{4}
$$

第一式由 $-\zeta'(s)/(s\zeta(s))-1/(s-1)$ 在 $s\downarrow1$ 的极限得到，第二式由分部求和得到。

取 $w(x)=\cosh(x/2)$。直接平移积分得

$$
\begin{aligned}
 \|w\|_2^2&=A+\sinh A,\\
 \langle w,Pw\rangle
 &=\tfrac12 S(X)+\tfrac12\sum_{n\le X}\frac{\Lambda(n)}n\log(X/n)
 +\sqrt X\,m(X)-\psi_0(X)/\sqrt X . \tag{5}
\end{aligned}
$$

例如对 $d=\log n$，交叠积分为 $(2A-d)\cosh(d/2)/2+\sinh(A-d/2)$。正反两向都计入 (5)。

若某个 $0<b<1$ 满足 $R(A)\le e^A+O(e^{bA})$，代入 (5)，用中间对数和非负、$\psi_0(X)\ll X$、$\log X=O(X^{b/2})$，得

$$
 S(X)\le X+O(X^{(1+b)/2}) .
$$

记 $\sigma=(1+b)/2$，取 $C>0$ 使 $g(X)=X+C X^\sigma-S(X)$ 在 $[1,\infty)$ 非负。其 Mellin 变换在 $\Re s>1$ 为

$$
 \int_1^\infty g(X)X^{-s-1}dX
 =\frac1{s-1}+\frac C{s-\sigma}+\frac{\zeta'(s)}{s^2\zeta(s)} .
$$

右侧在实轴 $s>\sigma$ 无奇点，$s=1$ 的两个留数抵消。由 Landau 正性原理，左侧在 $\Re s>\sigma$ 收敛。确实，若收敛横坐标更大，可在其右侧足够近的实点展开，以向左位移为变量。因横坐标本身是正则点，级数能越过它，且每个积分系数非负，由单调收敛将给出横坐标以左的积分收敛，矛盾。具体说，若实点 $\sigma_c>\sigma$ 是收敛横坐标而右侧在其半径 $d$ 的圆盘内正则，则可选中心 $\sigma_c+d/4$ 和向左位移 $d/2$。各阶积分系数含非负因子 $(\log X)^j/j!$，求和后积分的实指数即 $\sigma_c-d/4$。因此在 $\Re s>\sigma$ 没有非平凡零点。

## 2. 两次平移与零点实部

下文的常规分析数论输入可参见 [Montgomery–Vaughan, Multiplicative Number Theory I](https://doi.org/10.1017/CBO9780511618314) 中的 $\zeta$ 显式公式、零点计数和素数定理。为明确统一误差，写出实际使用的积分公式。对 $y>1$ 有

$$
 \int_1^y\psi_0(t)\,dt
 =\frac{y^2}2-\sum_\rho\frac{y^{\rho+1}}{\rho(\rho+1)}
 -y\log(2\pi)+\frac{\zeta'}{\zeta}(-1)
 -\sum_{k\ge1}\frac{y^{1-2k}}{2k(2k-1)}. \tag{6}
$$

这是对 $-(\zeta'/\zeta)(s)y^{s+1}/(s(s+1))$ 的 Perron 积分左移所得。$1$、非平凡零点、$0,-1$ 和负偶数依次给出各项。每个固定左边界可取负奇数 $\le-3$，在相邻高度区间中避开所有零点纵坐标至少 $c/\log T$ 的水平线上，标准局部对数导数展开给 $O(\log^2 T)$，两条水平积分趋零。再由函数方程在这些负奇数直线上令左边界趋于负无穷。零点和由 Riemann–von Mangoldt 公式给出的单位高度计数 $O(\log(2+|t|))$ 绝对收敛。左边界上对数导数由函数方程为 $O(\log(2+|s|))$，故整个竖直积分为 $O(y^{1-m}\log(2+m)/m)$，这里左边界是负奇数 $-m$。

对 $y$ 和 $y+1$ 作差，左侧与 $\psi_0(y)$ 至多差 $O(\log(2y))$。在 (6) 中截至高度 $U\ge2$ 时，两端尾部之和为 $O(y^2\log U/U)$。若 $\Re\rho\le\sigma$ 对 $|\Im\rho|\le U$ 成立，保留项的差用 $\int_y^{y+1} t^\rho\,dt/\rho$ 估计。因此取 $U=(2+y)^2$ 即有

$$
 |E(y)|\ll y^\sigma\log^2(2y). \tag{7}
$$

全体零点都满足 $\Re\rho\le\Theta$，所以可无条件取 $\sigma=\Theta$。在 (2) 的假设下，对于 $1\le y\le4X$、充分大的 $A$ 可取 $\sigma=1/2$。

写 $Y=e^{A+x}$、$Z=e^{A-x}$。精确计算

$$
 Pw(x)=\tfrac12 e^{x/2}\{m(Y)+\psi_0(Z)\}
       +\tfrac12 e^{-x/2}\{\psi_0(Y)+m(Z)\}. \tag{8}
$$

固定窗端的等号取值不影响算子。由 $\psi_0(t)\ll t$ 及对 $Y,Z$ 中较大者的素数定理，$Pw\asymp e^A w$。由分部求和，$P1\ll(\sqrt Y+\sqrt Z)\ll e^{A/2}w$。式 (7)、(8) 及 $\Theta\ge1/2$ 给

$$
 |Pw-e^A w|\ll A w + A^2 e^{(2\Theta-1/2)A}.
$$

再施一次 $P$，除以 $Pw$，得到 $P^2 w/(Pw)\le e^A+O(A^2e^{(2\Theta-1)A})$。以正函数 $Pw$ 作 Schur 权，逐对使用加权均值不等式，即得 $R$ 的同一上界。结合第 1 节对任意 $0<b<1$ 的单向检验，证成 (1)，包括 $\Theta=1/2,1$ 的端点。事实上若右端上极限严格小于 $2\Theta-1$，任选两者之间的 $b$ 即得 $\Theta\le(1+b)/2$，矛盾。

## 3. 有限高度下的均方近似

以下一直使用 (2) 的假设。对固定整数 $J\ge1$ 定义

$$
 Z_J(v)=-\sum_{|\gamma|\le J}\frac{e^{i\gamma v}}{1/2+i\gamma},\qquad
 E_J(y)=E(y)-\sqrt y\,Z_J(\log y),\qquad
 \eta_J=\frac{\log(2+J)}{\sqrt{1+J}} .
$$

取 $A$ 足够大使 $J<H$。$Z_J$ 在实轴取实值。我们将用

$$
 \left(\frac1{V^2}\int_V^{2V}|E_J(y)|^2dy\right)^{1/2}
 \ll \eta_J+O_J(\log(2V)/\sqrt V),
 \qquad 1\le V\le2X . \tag{9}
$$

其中首项的常数与 $J$ 无关。不扣任一零点时也有左侧对 $E$ 的 $O(1)$ 界。

为证 (9)，在 (6) 的差分中取 $U=H$。因 $H\ge e^{5A}$，$y^2\log H/H=O(1)$ 在 $y\le4X$ 一致成立。于是

$$
 E(y)=\int_y^{y+1}\sqrt t\,Z_H(\log t)\,dt + O(\log(2y)).
$$

有限和 $Z_J$ 的相应积分等于 $\sqrt y Z_J(\log y)+O_J(1/\sqrt y)$。对剩余零点，在任意单位区间 $I$ 上有

$$
 \int_I |Z_H(v)-Z_J(v)|^2dv
 \ll \sum_{k\in\mathbb Z}
 \left(\sum_{\substack{J<|\gamma|\le H\\ k\le\gamma<k+1}}\frac1{|\rho|}\right)^2
 \ll \eta_J^2 .
$$

第一步以固定光滑非负紧支撑函数的平移盖住区间指示函数，展开平方。相隔 $j$ 个单位格的交项由傅里叶衰减获得 $O((1+|j|)^{-2})$ 因子，再用 $2ab\le a^2+b^2$。第二步用单位高度零点计数。对长度为 1 的积分用 Cauchy–Schwarz，在交换积分后用每个 $t$ 对应的 $y$ 区间长至多为 1，再换元 $v=\log t$，就得到 (9)。

## 4. 从区间均方到素数幂采样

我们需要对变化的伸缩 $c$ 一致。若 $1\le c\le U^{1/2}$，$D=cU\le X$，则

$$
 \frac1{U\sqrt D}\sum_{U\le n\le2U}\Lambda(n)|E_J(cn)|
 \ll \eta_J+o_J(1)\qquad(U\to\infty). \tag{10}
$$

不扣零点时用 $E$ 代替 $E_J$，右侧为 $O(1)$。这一步不能直接把逐点采样当作积分。

固定 $J$，取 $h=\eta_J\sqrt D$。函数 $t+\sqrt t\,Z_J(\log t)$ 在 $[D/2,3D]$ 上的导数绝对值至多 2，只须 $U$ 足够大。由于 $\psi_0$ 单调，若 $E_J(y)$ 为正就向右看长度 $h$，否则向左看。两种情形都给出

$$
 |E_J(y)|\le 2h+\frac1h\int_{y-h}^{y+h}|E_J(t)|\,dt,\qquad D\le y\le2D .
$$

记 $r=h/c=\eta_J\sqrt{U/c}$。对充分大的 $U$，有 $U^{1/5}\le r\le\sqrt U$。由 [Brun–Titchmarsh 不等式](https://doi.org/10.1112/S0025579300004708)，$[U,2U]$ 中任意长度至多 $2r$ 的区间内 $\Lambda$ 权重之和为 $O(r)$。具体地，可扩至长 $2r$ 后对素数用 $O(r/\log r)$ 个、每个权重 $O(\log U)$。对指数至少 2 的幂，逐指数估计整数根个数给 $O((1+r/\sqrt U)\log^2 U)$ 的权重。因而

$$
 \sum_{U\le n\le2U}\Lambda(n)|E_J(cn)|
 \ll hU+\frac1c\int_{D/2}^{3D}|E_J(t)|\,dt .
$$

右端的积分区间用起点为 $D/2,D,2D$ 的三个倍长区间覆盖。由 (9) 与 Cauchy–Schwarz，积分至多为 $O(D^{3/2})(\eta_J+o_J(1))$，因 $D=cU$ 即得 (10)。不扣零点时取 $h=\sqrt D$ 即可。

上面只用了短区间中素数个数的绝对常数上界。为说明不需更强的分布假设，也可用如下平方筛直接得到它。对长度 $l\ge2$ 的区间 $I$，取 $z=l^{1/8}$，$G=\sum_{d\le z}\mu(d)^2/\varphi(d)\gg\log z$。最后一步用 $\varphi(d)\le d$ 和平方自由数有正下密度，后者由 $\sum_{n\ge2}n^{-2}<1$ 即得。置 $y_m=\mu(m)/(\varphi(m)G)$，$\lambda_d=d\sum_{d\mid m,\ m\le z}\mu(m/d)y_m$。则 $\lambda_1=1$，且 Möbius 反演给 $\sum_{m\mid d,\ d\le z}\lambda_d/d=y_m$。筛去不超过 $z$ 的素因子时，剩下的每个素数在下式左端贡献 1。

$$
 \sum_{n\in I\cap\mathbb Z}\left(\sum_{d\mid n,\ d\le z}\lambda_d\right)^2
 = l\sum_{m\le z}\varphi(m)y_m^2 + O\left(\left(\sum_{d\le z}|\lambda_d|\right)^2\right)
 \ll l/\log l+z^4 .
$$

这里展开后以 $\gcd(d,e)=\sum_{m\mid d,\,m\mid e}\varphi(m)$ 化简，且 $|\lambda_d|\le z$。加回至多 $z$ 个小素数仍是 $O(l/\log l)$。

## 5. 边缘附近的平均

定义保非负函数的变换和偶函数

$$
 Kf=\frac{P(wf)}{e^A w},\qquad
 r(x)=\frac{Pw(x)}{w(x)}-e^A-2A .
$$

用一次平移得到的 $r(x)$ 本身可以起伏很大。下面证明加权再平均两次后，其主项不再随 $x$ 变化。

由 (8)，对 $0\le u\le A$，精确有

$$
 r(A-u)=
 \frac{m(Xe^{-u})+E(e^u)+e^{-A+u}\big(m(e^u)+E(Xe^{-u})\big)}
 {1+e^{-A+u}}-2A . \tag{11}
$$

由 (4)、(7) 得 $|r(A-u)|\ll A^2 e^{u/2}$，故 $\|r\|_\infty\ll A^2 e^{A/2}$，$w|r|\ll A^2e^{A/2}$。再用 $P1\ll e^{A/2}w$ 得

$$
 K1=1+O(A^2e^{-A/2}),\qquad K|r|\ll A^2,\qquad
 K\mathbf1_{\{|x|<3A/4\}}\ll e^{-A/8}. \tag{12}
$$

最后一式只用到该集合上 $w\le e^{3A/8}$。

先在 $3A/4\le x\le A$ 估计 $Kr(x)$。用 (8) 中同样的两支指数函数展开，负向平移中系数为 $e^{-x/2}/2$ 的一支给主项。记 $u_n=\log(Y/n)$。因 $r$ 为偶函数，

$$
 Kr(x)=\frac1Y\sum_{n\le Y}\Lambda(n)r(A-u_n)+o(1) . \tag{13}
$$

确切地，主项原本有因子 $1/(1+e^{-x})$。将其改成 1 及删去另三支，共付出 $O(\|r\|_\infty(e^{-x}+Ae^{-A}))=o(1)$，因未归一的另三支只涉及 $m(Y),m(Z),\psi_0(Z)$。

**第一步，远离边缘的项一致可忽略。** 若 $u_n>3A/4$，则 $n<Y e^{-3A/4}$，这一段在 (13) 里至多贡献 $O(A^2 e^{-A/4})$。对余下的 $u_n$，由 (11) 得

$$
 |r(A-u_n)|\ll (1+u_n)^2 e^{u_n/2}+
              e^{-A+u_n}|E(Zn)|,
$$

因 $Xe^{-u_n}=Zn$，且 $A e^{-A+u_n}$ 一致有界。把 $j\le u_n<j+1$ 对应的 $n$ 区间用有界个 $[U,2U]$ 覆盖，$U\asymp Ye^{-j}$。可以取 $U\le Y$，且 $U\gg e^A$，故 $Z\le e^{A/4}\le U^{1/2}$ 及 $ZU\le X$。第一项用 $\psi_0(2U)\ll U$，第二项对 $c=Z$ 用 (10) 的未截零版本。因 $\sqrt{ZU}\asymp e^{A-j/2}$，该段绝对贡献为

$$
 \ll (1+j)^2 e^{-j/2} .
$$

所以在任意固定的 $V$ 以上截尾，误差随 $V\to\infty$ 一致趋零。

**第二步，在 $0\le u_n\le V$ 中把主项变成积分。** 由 (4)、(7)、(11) 一致有

$$
 r(A-u_n)= -u_n-\gamma_{\rm E}+E(e^{u_n})
           +e^{-A+u_n} E(Zn)+o_V(1).
$$

利用 (10)，可在 (13) 的这段加权平均中把最后一个 $E$ 项改成 $e^{u_n/2} Z_J(2A-u_n)$，总误差 $O_V(\eta_J)+o_{V,J}(1)$。于是定义

$$
 F_{J,A}(u)=-u-\gamma_{\rm E}+E(e^u)+e^{u/2}Z_J(2A-u).
$$

固定 $V,J$ 时，此族在 $[0,V]$ 上绝对值和总变差一致有界。由素数定理和分部求和，

$$
 \frac1Y\sum_{0\le u_n\le V}\Lambda(n)F_{J,A}(u_n)
 =\int_0^V e^{-u} F_{J,A}(u)\,du+o_{V,J}(1).
$$

**第三步，求出常数。** 上式积分可把右端延至无穷。前三项的尾部由 (4) 的绝对收敛及指数衰减一致控制。最后一项的积分尾绝对值由逐项积分控制为

$$
 e^{-V/2}\sum_{|\gamma|\le J}|\rho|^{-2}\ll e^{-V/2}.
$$

故可先选大 $V$，再选大 $J$，最后选大 $A$。此顺序只需依次压低
$$
 \sum_{j\ge V-1}(1+j)^2e^{-j/2}
 +\int_{e^V}^\infty |E(t)|t^{-2}\,dt
 +O_V(\eta_J)+O(\log(2J)/J)+o_{V,J}(1).
$$
首个求和取整数 $j$。最后一项关于所有满足假设的 $x,H$ 一致，因为被采样的每个 $U\gg e^A$，且 (9) 的尾部常数与 $H$ 无关。利用 (4)，代入
$\int_0^\infty e^{-u/2-i\gamma u}du=1/(1/2+i\gamma)$，将所得零点和从 $J$ 补至 $H$ 只需 $O(\log(2J)/J)$ 的误差。结论是在 $3A/4\le |x|\le A$ 上一致有

$$
 Kr(x)=\theta(A,H)+o(1),\qquad
 \theta(A,H)=-2-2\gamma_{\rm E}-\sum_{|\gamma|\le H}
                       \frac{e^{2i\gamma A}}{(1/2+i\gamma)^2}. \tag{14}
$$

另一半区间由偶性给出。这里 $\theta(A,H)$ 是一致有界的实数。

## 6. 将边缘结论传到整个窗

在 $K^2r=K(Kr)$ 内，$|x|<3A/4$ 部分由 (12) 至多贡献 $O(A^2 e^{-A/8})$。其余部分用 (14)，再用 $K1=1+o(1)$，得 $K^2r=\theta(A,H)+o(1)$，在整个窗上一致。由定义

$$
 \frac{P^3w}{P^2w}
 = e^A+2A+\frac{K^2r}{K^2\mathbf1}
 = e^A+2A+\theta(A,H)+o(1).
$$

$P^2w$ 严格正并与 $e^{2A}w$ 可比。以上比值的上界由 Schur 检验控制 $R(A)$，下界对 $P^2 w$ 取 Rayleigh 商即控制 $R(A)$ 的下界。这证明 (2)。本步骤只使用三个有限平移和，不要求算子紧、存在谱隙或算子范数下的极限核。

## 7. 一致上界和回读重数

由 [固定窗证明](README.md) 中的 Hadamard 恒等式，$|\gamma|\le H$ 的零点对 $\sum_\rho 1/(\rho(1-\rho))$ 的贡献均为 $|\rho|^{-2}$，其余各项的实部为正。所以

$$
 \left|\sum_{|\gamma|\le H}\frac{e^{2i\gamma A}}{(1/2+i\gamma)^2}\right|
 \le 2+\gamma_{\rm E}-\log(4\pi).
$$

特别地，在 (2) 的假设下

$$
 R(A)\le e^A+2A-\gamma_{\rm E}-\log(4\pi)+o(1). \tag{15}
$$

在 RH 下，式 (2) 的和可改为全体非平凡零点的绝对一致收敛级数。因而对每个 $t\in\mathbb R$，若 $m_t$ 是 $1/2+it$ 的零点重数（非零点取 0），则

$$
 \lim_{U\to\infty}\frac1U\int_0^U
 \big(R(A)-e^A-2A+2+2\gamma_{\rm E}\big)e^{-2itA}\,dA
 =-\frac{m_t}{(1/2+it)^2}.
$$

这是直接逐频率取平均所得，未用零点单性或纵坐标的有理独立性。

---

2026-12-12，母题 EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY，Driver EM-DVR-3EFD0A 作者线，子代理 weil 推导。[来源及原问题](README.md)。本文为作者证明，尚待独立审阅。式 (1) 和 (3) 是等价关系。未经证明的全窗上界或超出已知高度的零点验证仍是实质前提。
