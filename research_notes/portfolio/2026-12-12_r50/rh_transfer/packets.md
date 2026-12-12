# 移动极点的整簇滤波与两侧下界

沿用[主文](README.md)和[变换](transform.md)记号。记 $U=\log X$。对每个固定 $0<\eta<1$，先证
$$
\int_{X^\eta}^X V_\pm(y)\frac{dy}y=X^{\Theta+o(1)}.
\tag{11}
$$
上界由 (10) 立即得到。以下选取的零点和各辅助实数在 $X$ 趋于无穷以前固定。所有常数允许依赖这些选择。

## 1. 目标簇与可控系数

取 $3/4<\alpha<1$，$d_0>0$ 使 $[\alpha-d_0,\alpha+d_0]\subset(\eta,1)$，取 $\tau=1/32$。令 $\Theta<\sigma<9/8$，$\rho=\beta+i\lambda$ 为固定非平凡零点，$\beta>2/5$，重数 $m$。$\sigma-\beta$ 最后取足够小。令
$$
z=s-\sigma-i\lambda,\qquad E(s)=\alpha z+\tau z^2.
$$
将直线 $\sigma$ 的中段移至 $b\in[1/4,1/3]$，两水平边的高度为 $\lambda\pm R,\ 1\le R\le2$，避开所有零点。因矩形固定，厚度最终充分小，矩形内的潜在极点恰可用其中未移位零点和它们的小实平移来覆盖。在 $G$ 情形令 $H=\{0\}$，单厚度情形令 $H=\{0,a\}$，其余情形令 $H=\{0,h_1,\ldots,h_k\}$。

在矩形内每个异于 $\rho$ 的零点 $\nu$，重数 $m_\nu$，引入因子 $\prod_{h\in H}(s-\nu+h)^{m_\nu}$。它们的积记为 $B_U(s)$，消去全部非目标簇，系数有界，且在 $\rho$ 的值趋于非零常数。对目标簇令
$$
u=s-\rho,\qquad Q_U(u)=\prod_{h\in H}(u+h)^m.
$$
令 $r_0$ 是极限变换在 $\rho$ 的极点阶数，对 $D_{\bf h}$ 为 $k+1$，其余为 1。取唯一的次数小于 $\deg Q_U$ 的 Hermite 插值多项式 $L_U$，在每个 $u=-h$ 至 $m-1$ 阶导数均等于
$$
\exp\{-U[(\alpha+2\tau(\beta-\sigma))u+\tau u^2]\}.
$$
故 $(e^{UE(s)}L_U(u)-e^{UE(\rho)})/Q_U(u)$ 全纯。令
$$
P_U(s)=B_U(s)u^{r_0-1} L_U(u).
$$
在 $[-\max H,0]$ 上，插值对象的任意固定阶 $j$ 导数有界于 $O_j((1+U)^j e^{O(U\max H)})$。使用可重节点的 Newton 形式和实差商中值界，$P_U$ 的次数有固定上界且系数均为 $e^{o(U)}$ 以内，**没有任何节点间距的倒数**。允许 $U\max H\to\infty$。

对 $\widehat V(s)P_U(s)e^{UE(s)}$，矩形内的留数之和精确为
$$
e^{UE(\rho)}\frac1{2\pi i}\oint_{|s-\rho|=r}
\widehat V(s) B_U(s) (s-\rho)^{r_0-1}\,ds,
\tag{12}
$$
其中 $r>0$ 固定并充分小，圆只围住目标簇。由变换在圆上的一致极限和 (8) 及其一阶版本，积分除以 $2\pi i$ 后趋向非零常数。对实际参数无需单独判断哪一个极点被消去。

## 2. 去调制和正负部

在水平边和左边，写 $v=\sigma-\Re s$，则
$$
\Re E(s)=-\alpha v+\tau v^2-\tau(\Im s-\lambda)^2.
$$
水平边上 $0\le v<1,\ |\Im s-\lambda|\ge1$，左边 $v\ge1/6$，所以两类边上均 $\Re E\le -c_1$，可取 $c_1=1/32$。边上变换一致有界。直线 $\sigma$ 在两水平边以外的尾积分由 (9) 和高斯衰减控制。于是
$$
I=\frac1{2\pi i}\int_{(\sigma)}\widehat V(s)P_U(s)e^{UE(s)}ds
=e^{UE(\rho)}(c_\rho+o(1))+O(e^{-c_1U+o(U)}),\qquad c_\rho\ne0.
\tag{13}
$$
此处以及下文的指数衰减常数可在选逼近 $\Theta$ 的零点之前固定，前面的乘法常数不必统一。

由 (10) 可在 $\sigma$ 线上直接换序。令
$$
W(v)=(4\pi\tau U)^{-1/2}
\exp\bigl(-(v-\alpha U)^2/(4\tau U)\bigr),\qquad
S=[(\alpha-d_0)U,(\alpha+d_0)U].
$$
傅里叶变换给
$$
I=\int_0^\infty V(e^v)e^{-\sigma v-i\lambda v}
P_U(\sigma+i\lambda-\partial_v)W(v)\,dv .
$$
有限阶求导至多引入系数有界的 $(v-\alpha U)/U$ 多项式（$U\ge1$）。在 $S$ 内，作用后的核绝对值至多 $e^{o(U)} W(v)$。在 $S$ 外，由 (10) 取 $\Theta<\omega<\sigma$，有 $|V(e^v)|e^{-\sigma v}\ll1$。高斯尾部吸收多项式，外段贡献 $\ll e^{-c_2U+o(U)}$，可取 $c_2=d_0^2/(8\tau)$。

另取 $\lambda=0$，$P_U=1$，对相同 $\alpha,\tau,\sigma$ 作相同积分。由 $\zeta$ 在 $0<s<1$ 实轴无零点（交错级数即可），$[1/4,9/8]$ 有固定的无零点复邻域，$s=1$ 处变换解析。用此邻域内的固定小高度和左线 $1/4$ 移线，内部无极点。与上段相同，有
$$
\left|\int_S V(e^v)e^{-\sigma v}W(v)\,dv\right|
\ll e^{-c_3U+o(U)}
\tag{14}
$$
其中 $c_3>0$ 独立于 $\sigma$ 和目标 $\rho$。

现在取 $\sigma,\beta$ 充分接近 $\Theta$，使 $\alpha(\sigma-\beta)<\frac12\min(c_1,c_2,c_3)$。由 (13)，因 $E(\rho)=-\alpha(\sigma-\beta)+\tau(\sigma-\beta)^2$，得
$$
\int_S |V(e^v)|e^{-\sigma v}W(v)\,dv\ge
e^{-\alpha(\sigma-\beta)U-o(U)}.
$$
与 (14) 比较，正负部各自满足同一下界（常数并入 $o(U)$）。在 $S$ 上去掉 $e^{-\sigma v}W(v)$ 得
$$
\int_{X^\eta}^X V_\pm(y)\frac{dy}y\ge
X^{\alpha\beta-\sigma d_0-o(1)} .
$$
先对每个固定选择取下极限，再让 $\alpha\uparrow1,d_0\downarrow0$ 并令 $\sigma,\beta$ 依前述要求逼近 $\Theta$。这就证明 (11)。

## 3. 整数、任意幂和深计数

由 (6)，正负部在单格的振幅和 $1/n$ 换成 $1/y$ 的误差，把连续与整数 (11) 拉开至多 $O_k((1+\log X)^{k+3})$。两端残格也包括在内。故整数版本同样成立。若 $V$ 在 $J$ 上另有一致的任意固定对数幂扰动，(11) 仍成立，且 (10) 在 $J$ 内照旧可用。

以下 $d\mu$ 指 $dy/y$ 或 $1/n$。先取上端为 $Z$ 的任一固定比例幂窗 $[Z^s,Z],0<s<1$。由 (10)、(11)，$\int V_\pm^r\,d\mu=Z^{r\Theta+o(1)}$。当 $r\ge1$ 用 Hölder 给下界，当 $0<r<1$ 用
$\int V_\pm\,d\mu\le(\sup V_\pm)^{1-r}\int V_\pm^r\,d\mu$。最大值的指数亦由 (11) 和总质量 $O(\log Z)$ 立即得到。

取回 $J$，(10) 逐点给 (2) 的上界。若 $\Theta\ge\theta$，下界用 $[X^{1-\varepsilon},X]$；若 $\Theta<\theta$，用 $[X^\eta,X^{\eta+\varepsilon}]$，均取 $0<\varepsilon<1-\eta$。这些子窗沿用全窗原参数，因无速度限制，前段结论均适用。在子窗按最小的 $y^{-\theta}$ 下估，再令 $\varepsilon\downarrow0$ 得 (2) 及上确界版本。

令 $b<\Theta$，取 $[X^{1-\varepsilon},X]$。未超过 $c_0n^b$ 的整数对 (11) 的贡献至多 $O(X^{\max(b,0)}\log X)$。其余每个整数贡献至多 $X^{\Theta-1+\varepsilon+o(1)}$。由 (11) 再令 $\varepsilon\downarrow0$ 即得 (3)。
