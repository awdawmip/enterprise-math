# 次数增长时，固定阶的宽度常数在哪个尺度失效

本附录与[主稿](../comparison.md)采用相同的未归一测度。结论均针对平方多项式尾证书的宽度比 $G$。设 $k,d\ge1$ 为整数，$0<z=u/4<1$，$A=1/z$，$w=1-z$，$K=k+2d$。记

$$
\begin{aligned}
 d\nu_k(x)&=x^{k-1}\sqrt{1-x}\,dx,\qquad
 d\mu_k(x)=\phi(x)d\nu_k(x),\\
 \phi(x)&=\frac{\operatorname{atanh}\sqrt{1-x}}{\sqrt{1-x}}
       =\sum_{r\ge0}\frac{(1-x)^r}{2r+1},\\
 B_k&=\int d\nu_k,\qquad M_k=\int d\mu_k
 =4^{k-1}c_k=(1+1/(2k))B_k,\\
 \lambda_d(\sigma,A)&=\min_{\deg p\le d,\ p(A)=1}\int p^2\,d\sigma,\qquad
 G=\frac{\lambda_d(\mu_k,A)}{z^{2d}M_K}.
\end{aligned}
$$

最后一个质量等式由分部积分 $M_k=\mathrm B(k,1/2)/(2k)$ 直接得到。$B_k=\mathrm B(k,3/2)$。记号 $(a)_r$ 为上升阶乘。

## 三个结论

**一、转折在 $d$ 与 $\sqrt{k}$ 同阶处。** 令 $G_0=d!(3/2)_d/(kw)^{2d}$。在任一 $0<z\le z_0<1$ 上一致地，$k\to\infty,\ d=o(k)$ 时有

$$
 \boxed{\displaystyle
 \log\frac{G}{G_0}
 =-\left(1+\frac2w\right)\frac{d^2}k
 +\left(\frac{13}{6}-\frac1w\right)\frac dk
 +O_{z_0}\!\left(\frac{d^3}{k^2}\right).}
 \tag{1}
$$

所以 $G\sim G_0$ 只延伸到 $d=o(\sqrt{k})$。沿 $d/\sqrt{k}\to c>0,\ z\to z_*<1$，修正因子趋于 $\exp[-(1+2/(1-z_*))c^2]$。若 $\sqrt{k}\ll d=o(k)$ 且 $d/\sqrt{k}\to\infty$，则 $G/G_0\to0$。只保留第一项作指数修正时，相对误差趋零的充分范围扩展到 $d=o(k^{2/3})$。

**二、全比例的一致相对首项。** [比例极限证明](outer.md)给出 $d\to\infty$ 时对全部 $k\ge1,\ 0<z\le z_0<1$ 一致的等价式，包括 $k/d\to0$ 的对数奇端。记 $\kappa=k/d$，$q$ 是 $(1+\kappa)wq^2+\kappa wq=1$ 的正根。指数部分恰为

$$
 \Xi^{-2d},\qquad
 \Xi=\frac{(1+q)(1+wq)^{1+\kappa}}q .
$$

在这一窗内，相对首项为显式的 $d^{3/2}$ 量级因子乘这个指数，见[式 (9)](outer.md)。[过渡估计](bridge.md)进一步证明，同一等价式在 $z\to1$ 且 $d(k+d)(1-z)\to\infty$ 时仍成立，此时前因子的量级随 $z$ 变化。例如 $k/d\to0$ 且 $z\to z_*<1$ 时，$G^{1/d}\to(1+\sqrt{1-z_*})^{-4}$。若只把 $k/d$ 换成极限零来算首常数和指数，通常会丢掉随 $k$ 变化的因子。

**三、分支端的窗口缩至 $1/[d(k+d)]$。** 允许 $z$ 逼近 1，设 $\Lambda=d(k+d)(1-z)$，$E(v)=\sum_{r\ge0}v^r/[(3/2)_r r!]$。当 $d\to\infty$ 时对 $k\ge1$、$0<\Lambda\le L$ 一致地有

$$
 \boxed{\displaystyle
 G\frac{(5/2)_d}{d!}\frac{(k+d)_d}{(k+d+3/2)_d}
 =
 \left[\frac32\int_0^1 s^{1/2}E(\Lambda s)^2\,ds\right]^{-1}
 +O_L(1/d).}
 \tag{2}
$$

这是辅助测度在靠近分支端时的宽度比，见[端点证明](edge.md)。在原首模范围 $0<z\le1/2$ 只能使用前两个结论。这些公式没有把相位尾宽度等同于经输入区间传递、最终开方及舍入后的目标宽度。

## (1) 的证明

取 $J_{j,k}(x)=P_j^{(1/2,k-1)}(2x-1)$，$h_{j,k}=\int J_{j,k}^2d\nu_k$。以下固定 $k$ 省略第二下标，$p_j=J_j/\sqrt{h_j}$，$D_j=(3/2)_j/j!$。令 $A_j(z)=z^j J_j(1/z)$。从 Jacobi 的 Rodrigues 式按乘积法则展开，积分分部 $j$ 次给出

$$
\begin{aligned}
 A_j(z)&=\sum_{r=0}^j
  \binom{j+1/2}{j-r}\binom{k+j-1}{r}w^r,\\
 h_j&=\frac{\Gamma(j+3/2)\Gamma(k+j)}
 {(2j+k+1/2)\,j!\,\Gamma(k+j+1/2)},\\
 \frac{h_d}{B_K}&=D_d\,\frac{(k+d+1/2)_d}{(k+d)_d}.
\end{aligned}\tag{3}
$$

正交归一基中，乘 $x$ 的三项递推为 $xp_j=a_{j+1}p_{j+1}+b_jp_j+a_jp_{j-1}$，$a_0=0$。比较前两项系数及范数可得

$$
\begin{aligned}
 a_j^2&=\frac{j(j+1/2)(k+j-1)(k+j-1/2)}
 {(k+2j-1/2)^2(k+2j-3/2)(k+2j+1/2)}\quad(j\ge1),\\
 b_j&=\frac12\left[1+
 \frac{(k-1)^2-1/4}{(k+2j-1/2)(k+2j+3/2)}\right].
\end{aligned}\tag{4}
$$

例如 $J_j$ 的最高次系数是 $\binom{2j+k-1/2}{j}$，$a_j$ 是相邻最高次系数比乘 $\sqrt{h_j/h_{j-1}}$。式 (4) 给 $a_j+1-b_j=O((j+1)/k)$，所以次数不超过 $d$ 的多项式乘 $1-x$，其 $L^2(\nu_k)$ 范数至多扩大 $O(d/k)$ 倍。输出允许升一次，用三对角矩阵行列和界即可。

**保留实际测度的一阶修正。** 对 $k\ge2$ 及任意次数不超过 $n$ 的多项式 $Q$，记 $X=\int Q^2d\nu_k$、$Y=\int Q^2(1-x)d\nu_k/x$。积分 $[x^{k-1}(1-x)^{3/2}Q^2]'$，再用 Cauchy–Schwarz，有

$$
 (k-1)Y\le \tfrac32 X+2\sqrt{YX\,n(n+k+1/2)}.
$$

这里 $\int x(1-x)(Q')^2d\nu_k\le n(n+k+1/2)X$，因为相应自伴微分算子在 $p_j$ 上的特征值为 $j(j+k+1/2)$。也可直接分部积分，算子保持多项式次数且最高次系数乘上述特征值，故由对称性在正交基中对角。特别地若 $n=O(k)$，$\int Q^2d\nu_k/x=O(X)$。

用 $0\le\phi(x)-1-(1-x)/3\le(1-x)^2/(5x)$，在上段取 $Q=(1-x)P$。因此 $\mu_k$ 在 $p_0,\ldots,p_d$ 基中的 Gram 矩阵为

$$
 H=I+\tfrac13 T+O(d^2/k^2),\qquad
 T_{ij}=\int (1-x)p_i p_j\,d\nu_k,\qquad \|T\|=O(d/k).
$$

误差均取算子范数。记 $v=(p_j(A))_{0\le j\le d}$。从式 (3) 将 $A_{j-1}$ 的 $w^r$ 项与 $A_j$ 的 $w^{r+1}$ 项比较可得 $A_j/A_{j-1}\ge w(k+j-1)/j$，且 $h_j/h_{j-1}\le(j+1/2)/j$。所以 $p_{j-1}(A)/p_j(A)=O_{z_0}(d/k)$。归一化的 $v$ 与末坐标向量之差为 $O_{z_0}(d/k)$，平方范数 $\|v\|^2/p_d(A)^2=1+O_{z_0}(d^2/k^2)$。由极小值的 Gram 公式，

$$
 \frac{\lambda_d(\mu_k,A)}{\lambda_d(\nu_k,A)}
 =\frac{v^*v}{v^*H^{-1}v}
 =1+\tfrac13(1-b_d)+O_{z_0}(d^2/k^2)
 =1+\frac{2d+3/2}{3k}+O_{z_0}(d^2/k^2).
$$

除以 $M_K/B_K=1+1/(2K)$，其中的 $1/(2k)$ 项恰好消失。于是

$$
 \log G=\log\frac{h_d}{B_K A_d(z)^2}
         +\frac{2d}{3k}+O_{z_0}(d^2/k^2).
 \tag{5}
$$

**展开 $A_d$。** 从最高 $w$ 次项提出 $(k)_d w^d/d!$ 后写成 $F(\xi)$，其中 $\xi=d(d+1/2)/(kw)$，

$$
 F(s)=\sum_{r=0}^d\frac{s^r}{r!}
 \prod_{i=0}^{r-1}\beta_i,\qquad
 \beta_i=\frac{(1-i/d)(1-i/(d+1/2))}{1+i/k}.
$$

令 $c=2/d+1/k$，有 $1-ci\le\beta_i\le1$，包括 $\beta_d=0$。逐项比较给 $F-cs F'\le F'\le F$，故 $s-cs^2/2\le\log F(s)\le s$ 对一切 $s\ge0$ 都成立。这个估计允许 $\xi$ 本身趋于无穷。结合 $\sum_{i=0}^{d-1}\log(1+i/k)$ 的前两项界，

$$
 \log\frac{A_d(z)d!}{(kw)^d}
 =\frac{d(d-1)}{2k}+\frac{d(d+1/2)}{kw}
   +O_{z_0}(d^3/k^2).
$$

式 (3) 还给 $\log(h_d/(B_KD_d))=d/(2k)+O(d^2/k^2)$。代入 (5) 即得 (1)。

## 来源与复算

本附录为 EM-DVR-3EFD0A 下的知情作者研究，与主稿同属 1159 的 PORTABLE 数学材料。未独立审查。沿用 [EM-DIRECT-0C386E 的平方多项式族](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r1_w59a_moment_residual_certificates_f76291b0.md)及 [EM-DIRECT-780BBE 的固定次数 Laguerre 常数和固定次数边界窗](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-03_r6_w59a_moment_gap_laguerre_sharp_9d5ff835.md)。[第 87 轮](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/eightyseventh/quadrature.md)已给出实际权密度，并为另一组有限矩信息的最优求积端点推导了固定测度强渐近。这里比较倾斜后平方多项式证书与同数据单项式证书，量词和最优性范围各自保留。

[系数自查程序](coefficients.py)以整数和有理数核对辅助矩、恒等式与特定有限阶 Gram 界，运行 `python3 -BI coefficients.py` 应逐字节得到[输出](coefficients.json)。未生成首模输入，未运行原生 BRC 或经典对照，未用辅助系数检验给物理残差归因。下一步可寻求式 (9) 在整个过渡区上的显式相对误差常数，以便同一组参数下直接选择有限阶。

### 系数自查如何独立恢复式 (1) 的两个系数

程序对 $k=1,2,3,4,7,16,63,128,1024$、$0\le j\le12$ 核对 (3)、(4) 及 (10) 的逐项系数和正交性。另对每个 $k$ 以精确消元检验两次严格正定，分别是次数 12 上的 $\mu_k-\nu_k$ 与次数 11 上的 $\nu_k-x^2\mu_k$。

另一路仅用前作的正项缺口矩。令 $s=1/k$，对 $y=k(1-x)$ 取归一化 $\mu_k$ 下各阶矩的前两列。由前作公式，将 $(k)_i/(k+1/2)_i$ 的前两列 $1-is/2$ 及 $k^n/(k+1)_n$ 的前两列 $1-n(n+1)s/2$ 代入，得到

$$
 \mathbb E y^n=(3/2)_n\big(1-n(3n+4)s/6\big)+O_n(s^2).
$$

记前两列组成的 Hankel 矩阵为 $H_0,H_1$，$a=H_0^{-1}\mathbf e_d$。取值点为 $-kw/z$，将取值向量除以最高次幂后，前两列为 $\mathbf e_d-s(z/w)\mathbf e_{d-1}$。归一化矩 $\mathbb E x^{2d}=1-3ds+O_d(s^2)$。用一次逆矩阵求导，$\log(G/G_0)$ 中 $s$ 的系数应为

$$
 3d+\frac{a^*H_1a}{a_d}+2\frac zw\frac{a_{d-1}}{a_d}
 =-3d^2+\tfrac76d-(2d^2+d)\frac zw.
$$

程序对 $1\le d\le12$ 逐个核对常数列及 $z/w$ 列，与 (1) 一致。该检验不代入相位、根式或任何物理状态。增长次数时的误差控制仍由上面的解析证明提供。
