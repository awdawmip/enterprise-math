# 全部奇合数与全部偶数层的直接算术分解

沿用[主文](README.md)的真实源和 $|\xi|\le C$ 的固定窗截断。令 $O$ 为全部奇数层合数，$D$ 为全部偶数层合数，$P$ 为普通素数组。这里的奇偶一律指含重数的素因子个数。对于支撑在固定正紧区间 $[a,b]$ 且有统一有界变差范数的 $f$，以 $P[f],O[f],D[f]$ 表示这些源按 $f(n/X)$ 求和。令

$$
 k_\xi(u)=c_S+\xi-\tfrac12\log u .
$$

存在常数 $c>0$，使以下三式的余项都为 $O(Xe^{-c\sqrt L})$，允许常数依赖于窗、变差范数上界和 $C$，

$$
\begin{aligned}
 D[f]&=\tfrac X2\int f(u)\,du+O(Xe^{-c\sqrt L}),\\
 O[f]&=-X\int f(u)\frac{k_\xi(u)}{L+\log u}\,du+O(Xe^{-c\sqrt L}),\\
 P[f]&=-\tfrac X2\int f(u)\,du+
 X\int f(u)\frac{k_\xi(u)}{L+\log u}\,du+O(Xe^{-c\sqrt L}).
\end{aligned}
\tag{1}
$$

证明将算术定义中的奇偶层整个相加，不需要交换固定层渐近式与层数无穷求和。

## 1. 全部粗源的均值

记 $\lambda_d=\mu(d)d h_{R/d}^{(d)}/\varphi(d)$。根据真实互素条件，令 $k=dm$，两部分均平方自由且互素，可得

$$
 \sum_{\substack{d\le R\\(d,W)=1}}\frac{\lambda_d}{d}
 =\sum_{k\le R}\frac{\mu(k)^2}{\varphi(k)}
 \sum_{\substack{d\mid k\\(d,W)=1}}\mu(d)
 =\sum_{k\mid W}\frac1{\varphi(k)}=\frac W{\varphi(W)} .
\tag{2}
$$

最后两步用 $\mu(k)^2=1$ 时内和恰为 $\mathbf1_{k\mid W}$，以及 $W\le X^{1/12}<R$。这里 $W$ 的上界来自前驱的 $\vartheta(z)\le5z$，充分大的 $X$ 即可。保留同样的真实内层，对绝对质量有

$$
 \sum_{d\le R}\frac{|\lambda_d|}{d}\le h_R^2\ll L^2 .
\tag{3}
$$

令 $T[f]=\sum_{(n,W)=1}L_R(n)f(n/X)$。展开 $d\mid n$，写 $n=d m$，对 $(m,W)=1$ 用容斥。对每个 $q\mid W$，变差界给 $\sum_{j\ge1}f(dqj/X)=(X/(dq))\int f+O(1)$。由 (2) 和 $\sum_{q\mid W}\mu(q)/q=\varphi(W)/W$，

$$
 T[f]=X\int f+O(R\,\tau(W)L^2).
\tag{4}
$$

这个误差使用 (3)，$\tau(W)$ 为正因子数，即使用 $\tau(W)\le W$ 也远小于所需精度。

## 2. 以含重数的奇偶性分组

定义完全积性函数 $\ell(n)=(-1)^{\nu(n)}$。使用[已冻结的无条件 Möbius 部分和界，式 (2.1)](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/rh_coherent_tail_interval_spectrum_20261126_e7559a/coherent_tail/UNIFORM_CALIBRATED_MOBIUS_TAIL.md)，即 $\sum_{m\le y}\mu(m)\ll y e^{-c_0\sqrt{\log y}}$。其引文为 Lee 与 Leong 的 [Theorem 1.1，式 (9)](https://arxiv.org/pdf/2208.06141v5)。恒等式 $\ell(n)=\sum_{a^2b=n}\mu(b)$ 在每个素数幂上直接可验。对 $a\le y^{1/4}$ 用上述界并求和 $a^{-2}$，对其余 $a$ 用平凡界，得到

$$
 \sum_{n\le y}\ell(n)\ll ye^{-c_1\sqrt{\log y}}+y^{3/4}.
\tag{5}
$$

部分求和立即给出对应的有界变差加权估计。再将

$$
 T_\ell[f]=\sum_{(n,W)=1}\ell(n)L_R(n) f(n/X)
 =\sum_{\substack{d\le R\\(d,W)=1}}\lambda_d\,\ell(d)
 \sum_{q\mid W}\mu(q)\ell(q)
 \sum_{j\ge1}\ell(j)f(dqj/X)
$$

按最内层估计。每个 $X/(dq)\gg_C X^{5/12}$，故 (5) 的指数衰减在所有 $d,q$ 上一致。用 (3) 和 $\sum_{q\mid W}1/q\le1+\log W$，减小正指数常数后有 $T_\ell[f]\ll Xe^{-c\sqrt L}$。这个步骤包括 $j$ 与 $d q$ 有公共素因子的项，完全积性在这些位置也准确成立。

在支撑区间内最终没有 $n=1$，所以 $D[f]=(T[f]+T_\ell[f])/2$。对奇数层，先得到 $(T[f]-T_\ell[f])/2$，其中每个普通素数的权是 $h_R$。普通素数都大于 $R,z$。用[第 22 轮所列普通素数定理](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/SOURCE_NOTES.md)部分求和以及真实 $h_R=\tfrac12 L+c_S+\xi+O_C(X^{-1/8})$，有

$$
\begin{aligned}
 h_R\sum_p f(p/X)
 &=X\int f(u)\left(\tfrac12+\frac{k_\xi(u)}{L+\log u}\right)du
 +O(Xe^{-c\sqrt L}),\\
 \sum_p \log p\,f(p/X)&=X\int f(u)\,du+O(Xe^{-c\sqrt L}).
\end{aligned}
$$

扣除第一行得到 $O[f]$，两行相减得到 $P[f]$，证明 (1)。这给全奇层、全偶层的真实值，重复素数幂已由 $\ell$ 按重数计入，截断壳由有限反演 (2) 完整处理。

## 3. 原核中的第二阶混合项

令 $f(u)=\Omega_t(u)$，并写 $s=\log 2$，$\eta=\log t$。用概率密度 $\Omega_1(v)/(2s)$ 定义 $Y=\log v$，则

$$
 m=\mathbb EY=\frac52s-1,\qquad
 \sigma^2=\operatorname{Var}Y=1-\frac{23}{12}s^2>0.
$$

这是在两个原核区间直接积分 $\int\Omega_1(v)(\log v)^i\,dv$ 的结果。三个矩为 $2s,\ 5s^2-2s,\ 26s^3/3-10s^2+4s$。定义

$$
 B_\xi(t)=\int_1^4\Omega_1(v)
 \frac{k_\xi(tv)}{L+\log(tv)}\,dv,
 \qquad
 h_\xi(t)=\eta+m-2(c_S+\xi).
$$

由 (1)，在整个闭窗上，$P,D,O$ 除以 $Xt$ 后分别为 $-s+B_\xi,\ s,\ -B_\xi$，误差均为 $O(e^{-c\sqrt L})$。因 $tv\in[1/2,8]$，逐项展开分母得到

$$
 B_\xi(t)=-\frac{s h_\xi(t)}{L}
 +\frac{s}{L^2}\{h_\xi(t)(\eta+m)+\sigma^2\}
 +O(L^{-3}).
\tag{6}
$$

在 $\xi=\xi_*$，$h_\xi=h$。于是 $\int\chi h=0$ 给出

$$
 \int\chi B_{\xi_*}=\frac{s}{L^2}(V_\chi+M_0\sigma^2)+O(L^{-3}),
 \qquad
 \int\chi B_{\xi_*}^2=\frac{s^2 V_\chi}{L^2}+O(L^{-3}).
$$

乘回完整普通素数组和偶数层，得到

$$
\begin{aligned}
 \frac{2L^2}{X}\langle P,O\rangle_\chi&=2s^2M_0\sigma^2+O(1/L)>0
 \quad\text{最终},\\
 \frac{2L^2}{X}\langle D,O\rangle_\chi&=-2s^2(V_\chi+M_0\sigma^2)+O(1/L),\\
 \frac{2L^2}{X}\langle P+D,O\rangle_\chi&=-2s^2V_\chi+O(1/L).
\end{aligned}
\tag{7}
$$

这三行展示了先按完整组保留符号的重要性。单个 $P$ 与单个 $D$ 的常数项已计入，因此两者各自的混合项不等于把它们的常数项抹去后得到的配对。$P+O$ 的归一化值仍有常数 $-s$，从而 $E_\chi(P+O)/X=M_0s^2+O(e^{-c\sqrt L})$。以上连续与闭整数配对都成立，闭整数费用见[主文](README.md)。

## 4. 与全源和原观察的距离

由 (4) 及普通素数定理，$F=P+D+O$ 的归一化值在闭窗上为 $O(e^{-c\sqrt L})$。保留全部整数项的 $G$ 由普通素数定理与有界变差求和也满足相同上界。直接相减还给出

$$
 F(Xt)-G(Xt)=O(R\tau(W)L^2+1)
$$

一致于 $t$。在配对层面，若调用[前驱正窗比较的 (5.3)](https://github.com/awdawmip/enterprise-math/blob/97615c4bf1bcb59e2fd971c5eac726e1f0537b0c/research_notes/portable_direct/rh_true_blocks_integer_energy_dickman_second_order_20261205_e7559a/sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md)，其条件 $2\le W\le R<X/2$、$W$ 平方自由在当前参数下最终满足。第一项 $W^3R^4/X^3\ll X^{-3/4}$，第二项
$$
 W^2R^3(X+WR^2)/X^4\ll X^{-4/3}+X^{-5/4},
$$
采样项由 (3) 和普通素数绝对质量为 $O(L^4/X)$。因此得到可分列的附加结论
$$
 |E_\chi^{\mathbb Z}(F)-E_\chi^{\mathbb Z}(G)|=O(X^{-3/4}).
$$
该比较只涉及完整 $F$。无条件的 $O(Xe^{-c\sqrt L})$ 总能量界仍大于任何固定 $X^{1-\delta}$ 的尺度，不能推出所需次多项式结论。
