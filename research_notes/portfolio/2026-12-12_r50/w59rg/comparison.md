# 一组能替代逐次 Hankel 求逆的 Jacobi 多项式

## 1　准确相位余项和归一

沿用 [SC-3 至 SC-8](https://github.com/awdawmip/enterprise-math/blob/fd07b3c9a4311e4aa401c790eb774e131d4ef054/research_notes/SINGLE_SCALE_FORMAL_PHASE_COMPLETION_CERTIFICATES_20260905.md) 的内部相位 $\ell(u)=\sum_{j\ge1}c_j u^j$、$c_j=2/(j^2\binom{2j}j)$。置 $z=u/4\in(0,1)$，$A=1/z$，$k\ge1$ 为余项开始的序号，$d\ge0$ 为多项式次数上限。定义

$$
 w(x)=\int_x^1\frac{dv}{2v\sqrt{1-v}},\qquad
 d\mu_k=x^{k-1} w(x)\,dx,\qquad
 M_k=\int_0^1d\mu_k=4^{k-1}c_k .
$$

交换两个非负积分得 $M_k=B(k,1/2)/(2k)$，由 Beta 递推与 $M_1=1$ 得最后一个等式。$w(x)=\operatorname{atanh}\sqrt{1-x}$ 仅为辅助密度的解析记法。本文沿用第十二和八十七轮的测度以及后继的平方余项。注意这里 $\mu_k$ **没有除以 $M_k$**。

对正测度 $\sigma$，记
$$
 \lambda_d(\sigma,A)=\min_{\deg p\le d,\ p(A)=1}
          \int_0^1 p(x)^2\,d\sigma(x).
$$
令 $H=(1-p^2)/(1-zx)$。多项式整除使 $\deg H\le 2d-1$，$d=0$ 时 $H=0$。将已知和 $4\sum_{i<k} M_i z^i$ 加到以下两端，即给出 $\ell(u)$ 的上下界。求和从 $i=1$ 开始。

$$
 4z^k\left(\int H\,d\mu_k+\rho\right)
 < \ell(u)-4\sum_{i<k} M_i z^i
 <4z^k\left(\int H\,d\mu_k+\frac{\rho}{1-z}\right),
 \qquad \rho=\int p^2\,d\mu_k.
 \tag{1}
$$

这由 $1/(1-zx)=H+p^2/(1-zx)$ 及支撑得出。宽度为 $4z^{k+1}\rho/(1-z)$。取单项式 $p=(zx)^d$ 给 $\rho=z^{2d}M_{k+2d}$，与原来的正级数截位用同一组系数。平方余项族中最优与单项式的宽度比为

$$
 G=\frac{\lambda_d(\mu_k,A)}{z^{2d}M_{k+2d}} .
 \tag{2}
$$

只在此族和此系数口径内比较。第十二与八十七轮的完整 Hausdorff 矩约束另有最优求积，本文不声称替代其最优性。

## 2　定理 1　所有次数上的相对误差保证

令 $\alpha=1/2$，$d\nu_t=x^{t-1}(1-x)^\alpha dx$，其中 $t>0$。取 $p_*$ 为 $\nu_{k-1/3}$ 的极小多项式。对任意 $A\ge1$ 都有

$$
 \lambda_d(\nu_k,A)\ \le\ \lambda_d(\mu_k,A)
 \ \le\ \int p_*^2\,d\mu_k\ \le\ \lambda_d(\nu_{k-1/3},A)
 \ \le\ C_{k,d}\lambda_d(\nu_k,A).
 \tag{3}
$$

可取
$$
 C_{k,d}^3=
 \begin{cases}
 \dfrac{(k+2d+\alpha)(k+2d+\alpha-1)}
 {(k+d+\alpha-1)(k+d-1)},&k\ge2,\\[4pt]
 35/6,& k=1 .
 \end{cases}
 \tag{4}
$$
第一行总小于 4，并且在 $d=o(k)$ 时 $C_{k,d}=1+O((d+1)/k)$。第二行给 $C_{1,d}<1.801$。因此同一个显式构造在所有 $k,d$ 上有有界相对损失，在次线性增长区间渐近达到最优值。结论包括 $A=1$ 的极值问题，(1) 的有限宽度结论仍要求 $z<1$。

**密度夹逼。** 令 $y=1-x$。在 $0\le y<1$ 有

$$
 1\ \le\ \frac{w(x)}{\sqrt{1-x}}
 =\sum_{n\ge0}\frac{y^n}{2n+1}
 \ \le\ (1-y)^{-1/3}.
 \tag{5}
$$

最后的幂级数常数项同为 1，下一项与本项的比为 $(n+1/3)/(n+1)$，至少为 $(2n+1)/(2n+3)$。这就给出 $\nu_k\le\mu_k\le\nu_{k-1/3}$。在右侧只允许单位常数乘一个幂的情形，比较一次项知指数 $1/3$ 已最小。于是 (3) 中前四个量顺序成立。

**正交核。** 写
$$
 J_{j,t}(x)=P_j^{(\alpha,t-1)}(2x-1),\qquad
 h_{j,t}=\int_0^1J_{j,t}^2\,d\nu_t .
$$
为避免归一歧义，可直接用 Rodrigues 公式
$$
 J_{j,t}(x)=
 \frac{(-1)^j}{j!\,x^{t-1}(1-x)^\alpha}
 \left(\frac{d}{dx}\right)^j
 \left[x^{j+t-1}(1-x)^{j+\alpha}\right].
$$
分部积分 $j$ 次，所有低阶边界项都消失，得到正交性和 $\int x^jJ_{j,t}\,d\nu_t=B(j+t,j+\alpha+1)$。乘积求导及 Vandermonde 恒等式给出展开与首项

$$
 J_{j,t}(x)=\sum_{r=0}^j
 \binom{j+\alpha}{r}\binom{j+t-1}{j-r}x^r(x-1)^{j-r},\qquad
 [x^j]J_{j,t}=\binom{2j+\alpha+t-1}{j}.
 \tag{6}
$$

将首项系数乘以上述积分，得
$$
 h_{j,t}=
 \frac{\Gamma(j+\alpha+1)\Gamma(j+t)}
 {j!(2j+\alpha+t)\Gamma(j+t+\alpha)}.
$$
定义 $K_{d,t}(x,A)=\sum_{j=0}^d J_{j,t}(x)J_{j,t}(A)/h_{j,t}$。把 $p$ 展开成正交基后用 Cauchy 不等式即得

$$
 \lambda_d(\nu_t,A)=\frac1{K_{d,t}(A,A)},\qquad
 p_{d,t}(x)=\frac{K_{d,t}(x,A)}{K_{d,t}(A,A)}.
 \tag{7}
$$

本稿取 $p_*=p_{d,k-1/3}$。$h_{j,t}/h_{0,t}$ 和 $J_{j,t}$ 的系数全有理，因此不要求对 Gamma 函数求值。

**外点比较。** 先取 $0\le\eta<k$。式 (6) 在 $A>1$ 的各项为正。两套参数 $k$ 和 $k-\eta$ 对应的第 $r$ 项比为
$$
 \prod_{i=r}^{j-1}\frac{k+i}{k-\eta+i},
$$
随 $r$ 递减。将 $A^r(A-1)^{j-r}$ 中的公因子 $(A-1)^j$ 去掉，剩余权 $(A/(A-1))^r$ 随 $r$ 递增。故加权平均的项比不超过取剩余权 1 时的比值。这个逆序平均不等式直接将差通分，按 $r<s$ 配对即可。于是

$$
 \frac{J_{j,k}(A)}{J_{j,k-\eta}(A)}
 \ \le\ \frac{\binom{2j+\alpha+k-1}{j}}
                {\binom{2j+\alpha+k-\eta-1}{j}} .
$$

连续延伸到 $A=1$。以 $a=k+2j+\alpha,\ b=k+j+\alpha,\ c=k+j$ 记参数。两项的平方比乘 $h_{j,k-\eta}/h_{j,k}$ 后，其上界化为

$$
 R_j(\eta)=\frac{a}{a-\eta}
 \prod_{i=0}^{j-1}\left(\frac{b+i}{b+i-\eta}\right)^2
 \frac{B(c-\eta,\alpha)}{B(c,\alpha)}.
 \tag{8}
$$

在 $c>1$ 时，右式在 $0\le\eta\le1$ 对数凸。各有理因子直接求导即可，Beta 因子对积分用 Hölder 不等式。即使 $k=1$，只要 $j\ge1$，这里延伸到 $\eta=1$ 的只是 (8) 的数值函数，不需要定义 $\nu_0$。于是 $R_j(1/3)^3\le R_j(1)$，且

$$
 R_j(1)=
 \frac{(k+2j+\alpha)(k+2j+\alpha-1)}
      {(k+j+\alpha-1)(k+j-1)} .
$$

当 $k\ge2$，两个对应因子分别随 $j$ 增加且小于 2。当 $k=1,j\ge1$，两因子都递减，$j=1$ 给 $35/6$。最后 $k=1,j=0$ 的精确项比为
$$
 \frac{B(2/3,3/2)}{B(1,3/2)}
 \le\frac32\int_0^1x^{-1/3}(1-x/2)\,dx
 =9/5<(35/6)^{1/3}.
$$
两核在 $(A,A)$ 的比不超过各项比的最大值，结合 (7) 便证 (3)–(4)。

## 3　对算法的含义

$J_{j,t}$ 在 $(0,1)$ 内恰有 $j$ 个不同实根。否则将全部变号点的一次因子相乘，所得低次多项式与 $J_{j,t}$ 的内积不为零，与正交性冲突。同理适用于 $\mu_k$。故 $A\ge1$ 时每个对角核项随 $A$ 不减。式 (1) 的最优宽度随 $z$ 严格增加。这允许只在第一模态的有理下端点构造一次证书，单独补上定向舍入损失。

[整数实现与舍入证明](integer.md)处理高阶时的核值、证书代价和误差传递。[增长次数分析](asymptotics/)另研究 (2) 在不同 $k,d,z$ 比例下的尖锐行为。全程不需要已知完成常数。
