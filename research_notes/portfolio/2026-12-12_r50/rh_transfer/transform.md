# 任意形状的校准和变换

沿用[主文](README.md)记号。本节证明三个事实。任意固定阶的校准在全部足够小且互异的正节点上成立。其归一化误差的 Mellin 变换具有确定的极点极限。每个实际读数都满足关于节点一致的点态上界。

## 1. 不除以节点间距的估计

按 $\zeta(1+z)=z^{-1}+\gamma-\gamma_1 z+\gamma_2 z^2/2+O(z^3)$ 定义 Stieltjes 常数。令 $A_j$ 表示 $(d-1,C)^t$ 的 $j$ 阶 Taylor 系数。直接反演得
$$
A_1=\binom{-\gamma}{\gamma+2\gamma^2+3\gamma_1},
\quad A_2=\binom{\gamma^2+\gamma_1}
{-3\gamma^3-\gamma^2-7\gamma\gamma_1-\gamma_1-2\gamma_2},
$$
$$
\Delta=\det(A_1,A_2)=\gamma^4+2\gamma^2\gamma_1+2\gamma\gamma_2-3\gamma_1^2>0.
$$
[原核验](../../../portable_direct/rh_three_thickness_green_macro_20261126_e7559a/three_thickness/THREE_THICKNESS_DOUBLE_CALIBRATION.md)第 2 节已有更精细包围。独立的粗界 $0.029004\le\Delta\le0.041778$ 可由[脚本](verify.py)复算。对 $j=0,1,2$，令 $f_j(x)=\log^j(x)/x$，$n=8192$。由 $f_j$ 在 $[n,\infty)$ 非负递减，
$$
-f_j(n)\le\gamma_j-\sum_{i=1}^n f_j(i)+\frac{\log^{j+1}n}{j+1}\le0.
$$
把整数拆为 $2^m v,\ 1\le v\le2$，对 $\log2,\log v$ 用 $2\sum_{\ell\ge0} t^{2\ell+1}/(2\ell+1)$，$t=(v-1)/(v+1)\le1/3$，取 16 项。尾界为 $2\cdot3^{-33}/(33(1-1/9))<10^{-14}$。逐项向下取整的误差各小于一个末位，程序向外包围全部求和。

写 $f_j^*=f[0,h_1,\ldots,h_j]$ 表示 Newton 差商。归一化泛函
$$
\mathcal D(f)=\frac{L(f)-f(0)}p=\sum_{j=1}^k b_j f_j^*
\tag{4}
$$
可直接如下构造。先令右边在 $d,C,a^3,\ldots,a^{k-1}$ 上全为零，再令
$$
\sum_{j=1}^k(-1)^j b_j\prod_{i>j}h_i=-1 .
\tag{5}
$$
这保证右边 $f(0)$ 的系数为 $-1/p$。右边已自动消去常数，故 $L(f)=f(0)+p\mathcal D(f)$ 只含正节点值并满足 (1)。差商加上 $f(0)$ 在互异节点上构成可逆的三角变换，反推亦成立。

各方程系数在节点全零处解析，因解析函数的差商可用同一个固定圆上的 Cauchy 积分表示。极限中 (5) 给 $b_k=(-1)^{k+1}$，幂矩方程给 $b_3=\cdots=b_{k-1}=0$，最后两未知量的系数行列式为 $\Delta$。故充分小邻域内系统一致可逆，所有 $b_j$ 有界且在节点全趋于零时有与形状无关的极限，特别地 $b_k\to(-1)^{k+1}$。有界的是 (4) 中的系数，原权 $w_i$ 可很大。

对实 $a\ge0,n\ge2$，由乘积求导和多项式定理，$|\partial_a^jR_a(n)|\le(\sum_{\ell\mid n,\ \ell\ {\rm prime}}\log\ell)^j\le\log^j n$，零阶取界 1。又 $R_a(n)/a=\int_0^1R'_{ta}(n)dt$，导数符号作用于厚度变量。故其第 $j$ 阶导数至多 $\log^{j+1}n$。由差商中值定理，$\mathcal D(R_\cdot(n)/\cdot)=O_k(\log^{k+1}(2n))$。对 $T_a,G,q_{\bf h},D_{\bf h}$ 的斜坡和逐格求导，得
$$
|V(y)|\ll_k y\log^{k+2}(2y),\qquad
|V'(y)|\ll_k\log^{k+2}(2y)
\tag{6}
$$
（导数在非整数处），且函数连续。对 $F_a/a$ 也有这些界，但允许整数跳跃 $\le\log n$。因此全部读数在长度不超过 1 的区间上的振幅为 $O_k(\log^{k+2}(2y))$，端点两种选择均可。

## 2. 极点簇的非零极限

令 $\widehat V(s)=\int_1^\infty V(y)y^{-s-1}dy$，先取 $\Re s>1$。从 $R_a=1*(\mu(\cdot)(\cdot)^{-a})$ 和斜坡核的 Mellin 变换得
$$
Z_a(s)=\frac{\zeta(s)}{\zeta(s+a)},\quad
M_a(s)=\widehat{F_a/a}(s)=
\frac{Z_a(s)-1}{as}-\frac{d(a)}{s-1},
\qquad
N_a(s)=\widehat T_a(s)=\frac{M_a(s)-M_a(1)}{s-1}.
\tag{7}
$$
其中 $M_a(1)=\kappa(a)/a$，是 Laurent 展开在 1 的常数项。实际上
$$
\frac{Z_a(s)}s-\frac{c(a)}{s-1}
=\frac{[(s-1)\zeta(s)/s]/\zeta(s+a)-c(a)}{s-1}
$$
在 $(s,a)=(1,0)$ 联合解析，$a=0$ 取 $1/s$。从而 (7) 中 $s=1$ 和 $a=0$ 的可去性是联合的。$s+a=1$ 处 $1/\zeta$ 本身取零值。

其余变换为 $N_0,L(N_\cdot),\mathcal D(N_\cdot)$。在 $\Re s>0$ 的每个避开非平凡零点的固定紧集上，当参数趋零时，所有变换一致趋于亚纯函数在该集上的限制。理由是对复 $a$ 取固定小圆，(4) 中差商取 Taylor 系数的极限。对实际参数，潜在极点只在 $\rho$ 或 $\rho-a,\rho-h_i$，每个分量阶数不超过对应零点重数。

固定重数 $m\ge1$ 的非平凡零点 $\rho$。写 $\zeta(s)=(s-\rho)^m b(s-\rho)$，局部 $b$ 解析非零。$Z_a(s)$ 的 $a^\ell$ 系数在 $\rho$ 的最高阶项为
$$
(-1)^\ell\binom{m+\ell-1}{\ell}(s-\rho)^{-\ell}.
$$
因此 $M_0$ 有一阶极点，留数 $-m/\rho$。$N_a,N_0,L(N_\cdot)$ 的极限在此有留数 $-m/(\rho(\rho-1))$ 的一阶极点。对归一化差 $\mathcal D(N_\cdot)$，只有 (4) 的最高阶贡献 $(s-\rho)^{-k-1}$，其系数为
$$
\frac{\binom{m+k}{k+1}}{\rho(\rho-1)}\ne0 .
\tag{8}
$$
这里保留了 $1/a$ 引起的升阶和 $b_k$ 的符号。此为极限函数的 Laurent 系数，未要求移动极点逐个具有相同的主部。

## 3. 点态上界

取固定 $\Theta<\sigma<9/8$。在 $\sigma\le\Re s\le2$ 上，对每个 $\epsilon>0$，当厚度充分小时，
$$
|\widehat V(s)|\ll_{\sigma,k,\epsilon}(2+|\Im s|)^{-1+\epsilon}.
\tag{9}
$$
给出细节以说明节点一致性。有限高度由前述紧集结论。高处在严格大于 $\Theta$ 的稍宽带上 $\zeta'/\zeta=O_\sigma(\log(2+|\Im s|))$，见[同轮证明](../rh_horizon/upper.md)中的圆盘论证，右侧远处可直接用 Euler 积。沿足够短的复线段积分得 $|(Z_a-1)/a|\ll_\sigma H^{C_\sigma |a|}\log H$，$H=2+|\Im s|$。使 $|a|$ 在一固定圆上且 $C_\sigma |a|<\epsilon/2$，由 (7) 和 Cauchy 差商公式得 (9)，所有节点落在半径的一半内即可。

为避免逆变换边界问题，取非负光滑 $\phi$ 支撑于 $(0,1)$，积分 1，令 $l=1/(2y)$。对 $\int_0^1 V(ye^{lu})\phi(u)du$，Mellin 逆变换在 2 线上绝对可用，积分核为 $y^s\int_0^1\phi(u)e^{lsu}du$。后一个因子在闭带内为 $O_A((1+l|\Im s|)^{-A})$。移至 $\sigma$ 线，由 (9) 取 $0<\epsilon<1$ 得此平均 $\ll_{\sigma,k,\epsilon} y^{\sigma+\epsilon}$。原区间长度 $y(e^l-1)<1$，故 (6) 控制平均与真实值的差。调小 $\sigma,\epsilon$，结论为
$$
\boxed{ |V(y)|\ll_{\omega,k} y^\omega\quad(\omega>\Theta,\ y\ge1). }\tag{10}
$$
对实际整数读数也成立。特别在任何 $\Re s>\Theta$ 的固定线上取略小的 $\omega$，对充分小的参数，真实变换积分绝对收敛并等于 (7) 及相应组合。
