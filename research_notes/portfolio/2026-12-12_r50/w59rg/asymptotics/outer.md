# 任意比例 $k/d$ 下的相对首项

沿用[附录的定义与式 (3)、(4)](README.md)。让 $d\to\infty$，$k\ge1$ 任意，$0<z\le z_0<1$。以下等价式对这两个参数一致。取

$$
 \kappa=\frac kd,\qquad a=\frac{1+\kappa}{(2+\kappa)^2},\qquad
 b=1-2a,\qquad
 t=\frac{2az}{1-bz+\sqrt{(1-bz)^2-4a^2z^2}} .
$$

$t$ 为 $t=az/(1-bz-azt)$ 的小根。令 $Y$ 服从辅助 $\operatorname{Beta}(1/2,1/2)$ 分布，$y=2Y-1$，$X=b+2ay$。$X$ 在 $[(\kappa/(\kappa+2))^2,1]$ 上取值。定义正函数 $f$ 的因子

$$
 \mathcal D_f(t)=
 \exp\mathbb E\!\left[
 \frac{1-t^2}{1-2ty+t^2}\log f(X)\right].
$$

$\kappa=0$ 的极限处，$f=\phi$ 的对数仍可积。因为 $X\ge Y$，而 $1\le\phi(X)\le X^{-1/2}$，后一界由 $\operatorname{atanh}r\le r/\sqrt{1-r^2}$ 的导数比较得到。

## 真实测度与局部递推

先证

$$
 \boxed{\displaystyle G\sim
  (1-t^2)\mathcal D_\phi(t)\,\frac{h_d}{M_K A_d(z)^2}.}
 \tag{6}
$$

对任意输入序列取子列使 $z$ 趋向 $[0,z_0]$ 内某点，$\kappa$ 趋向 $[0,\infty]$ 内某点。先看 $\kappa$ 极限有限的情形。极限表达中的 $a,b,t$ 等连续量可用其当前值或极限值，因为 $\log\phi(X)$ 被 $-\tfrac12\log Y$ 控制，期望也连续。

由 (4)，固定 $i$ 时 $a_{d+i},b_{d+i}$ 各自与 $a,b$ 的差趋零。令 $J^{(j)}$ 为乘 $x$ 压缩至次数 $<j$ 的 Jacobi 矩阵。递推或余子式公式给

$$
 \frac{p_{j-1}(A)}{p_j(A)}
 =za_j[(I-zJ^{(j)})^{-1}]_{j-1,j-1}.
$$

由于 $0\le J^{(j)}\le I$，逆矩阵的几何级数可一致截断。对 $j=d+i$，固定次幂末对角元只涉及固定宽度的局部递推，因而趋于常系数半无限三对角矩阵的相应边界项。分离半无限矩阵的首行首列得逆矩阵首对角 $R=1/(1-bz-a^2z^2R)$，取在零点连续的根。故上述比值与 $t=azR$ 的差趋零，且除去公因子 $z$ 后仍成立。

另由 (3) 比较 $A_j,A_{j-1}$ 的相同幂 $w^r$，有 $A_j/A_{j-1}\ge(j+1/2)/j$。结合 $h_j/h_{j-1}\le(j+1/2)/j$，得 $p_{j-1}(A)/p_j(A)\le z$。于是把评价向量逆序、除以 $p_d(A)$ 再延长零，所得 $v_d$ 在 $\ell^2(\mathbb N_0)$ 中与 $e(t)=(1,t,t^2,\ldots)$ 的差趋零。特别地 $t\le z_0$ 且

$$
 \lambda_d(\nu_k,A)\sim(1-t^2)/p_d(A)^2 .
 \tag{7}
$$

**有正下界的连续乘子。** 在 $p_d,p_{d-1},\ldots,p_0$ 基中，权 $f\nu_k$ 的 Gram 矩阵记为 $T_d(f)$，在其余坐标以单位阵延长。先设 $0<c\le f\le C$ 连续。对任一多项式 $f$，固定行列指标的极限是对称 Laurent 多项式 $f(b+a(U+U^{-1}))$ 相应的差指标系数。这里先在完整多项式空间做乘法再取 Gram 矩阵，局部路径允许经过高于 $d$ 的层。因此极限来自双向常系数递推再压缩到非负下标。多项式时带宽有限，故在有限支撑向量上有范数收敛。一致算子范数界和一致多项式逼近把它拓展成连续 $f$ 的强算子收敛，极限记作 $T(f)$。一致正下界使逆矩阵也强收敛，由 $T_d^{-1}-T^{-1}=T_d^{-1}(T-T_d)T^{-1}$ 即得。

为计算 $\langle e(t),T(f)^{-1}e(t)\rangle$，先取 $\log f$ 为多项式，写

$$
 \log f\big(b+a(U+U^{-1})\big)
 =c_0+\sum_{n=1}^N c_n(U^n+U^{-n}),\qquad
 D(U)=\exp(c_0/2+\sum_{n=1}^N c_nU^n).
$$

$D$ 和其倒数均有绝对可和的幂级数。若 $S$ 是单边右移，则 $T(f)=D(S)^*D(S)$，因为各矩阵元正是 $D(U^{-1})D(U)$ 的差指标系数。又有 $D(S)^*e(t)=D(t)e(t)$，故所求内积为 $\|e(t)\|^2/D(t)^2$。

$D(t)^2=\mathcal D_f(t)$ 可纯代数核对。$y$ 的奇矩为零，偶矩为 $\binom{2j}{j}4^{-j}$，与 $((U+U^{-1})/2)^n$ 的常数项逐次对应。将 $(1-t^2)/(1-2ty+t^2)$ 展为 $\sum_{n\in\mathbb Z} t^{|n|}U^n$ 再取常数项即可。任意连续 $\log f$ 由一致多项式逼近处理，保留一致上下界。由评价向量的 Gram 公式

$$
 \frac{\lambda_d(f\nu_k,A)}{\lambda_d(\nu_k,A)}
 =\frac{\langle v_d,v_d\rangle}{\langle v_d,T_d(f)^{-1}v_d\rangle}
 \sim\mathcal D_f(t).
 \tag{8}
$$

**无界乘子。** 当 $0<\lim\kappa<\infty$，上文对 $X,Y$ 两个二次型的估计给 $\int P^2d\nu_k/x\le C\int P^2d\nu_k$，常数只依赖比例下界，$\deg P\le d$。取 $f_N=\min(\phi,N)$，则 $\sup_{0<x\le1}x|\phi-f_N|\to0$。所以截断引起的相对范数误差一致趋零。先用 (8)，再令 $N\to\infty$。

当 $\kappa\to0$，仍可从 $f_N$ 得到所需下极限。上极限需防止靠近 $x=0$ 的质量漏失。用低一阶多项式乘 $zx$，有

$$
 \lambda_d(\mu_k,A)\le z^2\lambda_{d-1}((x^2\phi+\varepsilon)\nu_k,A),\qquad \varepsilon>0.
$$

右侧乘子连续且有正下界，(8) 仍适用。由 (7) 及除去 $z$ 的相邻评价比值，$z^2\lambda_{d-1}(\nu_k,A)/\lambda_d(\nu_k,A)$ 与 $(z/t)^2$ 的差趋零，即便 $z\to0$。此处的极限 $a=1/4,b=1/2$ 给 $t/z=(1+t)^2/4$。令 $\varepsilon\downarrow0$，对数有可积控制。在该极限分布上 $X=(1+U)(1+U^{-1})/4$，故

$$
 \mathcal D_{x^2}(t)=\frac{(1+t)^4}{16}=(t/z)^2 .
$$

严格地，先把两个线性因子中的 $U,U^{-1}$ 换为 $\rho U,\rho U^{-1}$，$0<\rho<1$，展开对数求常数项，再令 $\rho\uparrow1$。对应的实变量为 $(1-\rho)^2/4+\rho Y$，其对数由常数加 $|\log Y|$ 控制。由此上界引入的两个因子恰好相消，(8) 对 $\phi$ 成立。

最后当 $\kappa\to\infty$，$a,t\to0$，$X\to1$ 一致，$\mathcal D_\phi(t)\to1$。此时 [式 (5)](README.md) 直接给出 (6)。子列论证完成整个参数窗的相对一致性。

## 正项系数和的首常数

取

$$
\begin{gathered}
 (1+\kappa)wq^2+\kappa wq=1,\quad q>0,\qquad
 r=\frac1{1+q},\\
 V=r(1-r)+r\left(1-\frac r{1+\kappa}\right),\qquad
 C_d=4^{-d}\binom{2d}d,\qquad
 \Xi=\frac{(1+q)(1+wq)^{1+\kappa}}q .
\end{gathered}
$$

所求的统一闭式为

$$
 \boxed{\displaystyle
 G\sim
 \frac{2(2d+1)V}{C_d}
 \sqrt{\frac{k+2d}{k+d}}\,
 \frac{(1+wq)^2}{1+q}\,
 (1-t^2)\mathcal D_\phi(t)\,\Xi^{-2d}.}
 \tag{9}
$$

先把 (3) 中 $A_d$ 的两处二项系数上标分别换为 $d,k+d$。所得和为 $(1+s)^d(1+ws)^{k+d}$ 的 $s^d$ 系数。以 $q$ 倾斜，若 $X_1,X_2$ 独立，分别服从参数

$$
 \left(d,\frac q{1+q}\right),\qquad
 \left(k+d,\frac{wq}{1+wq}\right)
$$

的二项分布，则该系数等于 $\Xi^d\Pr(X_1+X_2=d)$。定义方程使两均值是 $(1-r)d,rd$，总方差为 $Vd$。

给出所用一致局部估计的细节。若 $X$ 是二项分布，均值 $np$ 和方差 $np(1-p)=dv$ 均在 $d$ 的两个正定倍之间，设 $I=\int_{\mathbb R}e^{-s^2/2}ds$，则在 $|m-np|\le R\sqrt d$ 内一致地

$$
 \Pr(X=m)=\frac{\exp(-(m-np)^2/(2dv))}{I\sqrt{dv}}\,(1+o_R(1)).
$$

从最邻近均值的整数出发，把相邻概率比 $(n-j)p/[(j+1)(1-p)]$ 取对数。第 $j$ 步为 $-(j-np)/(dv)+O_R(1/d)$，因为 $np,n(1-p)$ 均至少是 $d$ 的正定倍。沿至多 $O_R(\sqrt d)$ 步相加，得所需指数及 $O_R(d^{-1/2})$ 误差。除以中心概率后的窗内和按 Riemann 和收敛，窗外概率由 Chebyshev 界至多 $O(R^{-2})$。再令 $R$ 趋于无穷即定出中心常数。众数距均值至多一，故全局点概率上界也是 $O(d^{-1/2})$。

本题中 $q\le 1/\sqrt w$，$r$ 远离零，$wq\le1$。故 $X_2$ 的方差不小于 $rd/2$，局部估计始终适用。当 $\kappa$ 沿子列有有限极限时，$X_1$ 也适用此估计，两者卷积得 $\Pr(X_1+X_2=d)\sim1/(I\sqrt{Vd})$。具体地，先只对 $X_1$ 的中心窗求和，余项至多 $O(R^{-2}/\sqrt d)$，中心窗内两个指数完成平方即可。当 $\kappa\to\infty$ 时，$X_1$ 的方差为 $o(d)$，将 $X_1$ 减均值除以 $\sqrt d$ 后依概率趋零。对 $X_2$ 单独用同一局部估计和全局上界仍得上述结论。又在 $2d$ 次公平试验的中心取值得 $C_d\sim1/(I\sqrt{d/2})$，于是所求概率渐近于 $C_d/\sqrt{2V}$。

恢复原始上标时，第 $j$ 个 $w^j$ 项要乘

$$
 \frac{\binom{d+1/2}{d-j}}{\binom{d}{d-j}}\,
 \frac{k+d-j}{k+d}
 =
 \prod_{\ell=j+1}^d\left(1+\frac1{2\ell}\right)
 \frac{k+d-j}{k+d}.
$$

在 $X_1+X_2=d$ 条件下 $j=X_2$，$j/d-r$ 依概率趋零。偏离固定正数的条件概率至多 $O(1/d)$，因为 $X_1$ 用方差界、$X_2$ 用全局点概率界，最后除以和事件概率。乘子全局为 $O(\sqrt d)$，故尾部均值为 $o(1)$。中心区乘积为 $\sqrt{d/j}(1+O(1/j))$，条件均值与 $\sqrt{1+q}/(1+wq)$ 的差趋零。由此

$$
 A_d(z)\sim \Xi^d\frac{C_d}{\sqrt{2V}}\frac{\sqrt{1+q}}{1+wq}.
$$

最后对 (3) 的有限乘积取对数，得到 $h_d/M_K\sim D_d\sqrt{(k+2d)/(k+d)}$，且 $D_d=(2d+1)C_d$。代入 (6) 即得 (9)。整个推导只使用辅助概率与解析量。
