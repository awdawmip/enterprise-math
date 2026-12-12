# 所有起始项、所有评价点的相对误差

设 $N=2d$ 或 $2d-1$，$d\ge1$，并取
$$
 w=1-z,\quad \Lambda=d(k+d)w,\quad M=\sqrt{4\Lambda+k^2w^2},
 \qquad g_\pm=\frac{1\pm k w/M}{2}.
$$
以下用 $\delta=\delta_N(\mu_k)$ 表示改用全部矩所节省的宽度占单平方宽度的比例，$R=1-\delta=W_N/B_N$。若 $N=2d$ 取 $g=g_-$，若 $N=2d-1$ 取 $g=g_+$。定义
$$
 E_a(v)=\sum_{j=0}^\infty\frac{v^j}{j!(a+1)_j},\qquad
 h_a(v)=\frac{vE'_a(v)}{E_a(v)},\qquad
 b(v)=h_{1/2}(v)-h_{3/2}(v)
$$
（上升阶乘记作 $(\cdot)_j$）。本节证明一致估计
$$
\begin{array}{ll}
 |\delta-g|\le C/(1+M),&0<w<1,\\[2pt]
 |\delta-b(\Lambda)|\le C\Lambda/[d(1+\sqrt\Lambda)],&0<\Lambda\le d .
\end{array}\tag{8}
$$
常数绝对，未作数值最小化。第二行对于很小的 $\Lambda$ 仍给出有用的相对信息。

令 $f$ 在 $\Lambda\le d$ 为 $b(\Lambda)$，在 $\Lambda>d$ 为 $g$。对全部整数 $k\ge1$、全部 $0<z<1$，有
$$
 \boxed{\quad\delta/f=1+O(d^{-1/2}),\qquad R/(1-f)=1+O(d^{-1/2}).\quad}
 \tag{9}
$$
若 $0<z\le z_0<1$，两式直接用 $f=g$，误差改为 $O_{z_0}(1/d)$。当 $k/d$ 趋向无穷时，$g_-$ 可能很小，两式分别保证节省比例和留下的宽度。证明只用[夹逼式 (3) 及微分方程 (6)、(7)](comparison.md)。

## 一、外区与过渡区

暂取 Jacobi 测度 $\nu_{k,\alpha}$，$\alpha=0$ 或 $2$。为了与 (3) 的下界同步，允许表中的次数参数 $d$ 改用 $d-1$，而 $M,\Lambda,g$ 始终按原 $d$ 计算。只需考虑 $d\ge2$。把 $A$ 换为 $w$ 时，$AD\partial_A=w\partial_w$。除以 $A$ 后，单个 $H=H_{n,b_0,a}$ 满足
$$
 zw H_w + z H^2 +[(2n+b_0-1)w+a]H=n(n+b_0-1)w.
 \tag{10}
$$
由 $H=\sum_\xi w\xi/(1-\xi+w\xi)$ 即有 $0\le w H_w\le H$。令 $C_0=(2n+b_0-1)w+a,\ U=n(n+b_0-1)$。因而 $zH$ 介于
$$
 \frac{\sqrt{C^2+4zUw}-C}2,\qquad C=C_0+z,\ C_0
$$
这两根之间，二者相差至多一。对于表中两行及允许的降阶，都有
$$
 C_0=(2d+k)w+O(1),\qquad
 U=d(d+k)+O(d+k).
$$
而 $[(2d+k)w]^2+4z\Lambda=M^2$。替换平方根中的第一坐标时用欧氏范数的 Lipschitz 界，替换第二坐标的平方时用平方差除以至少 $M$ 的和（先固定第一坐标为 $(2d+k)w$）。误差为 $O((d+k)w/M)=O(1)$，因 $M\ge2d\sqrt w$ 且 $M\ge kw$。于是
$$
 zH=\frac{M-(2d+k)w}{2}+O(1).
 \tag{11}
$$
这一步允许 $k\gg d/w$，没有把 $k/d$ 先换成极限值。

将 (7) 除以 $A$，用 (11) 和 $0\le\delta_N<1$。偶行的 $c=d+O(1)$，奇行的 $c=d+k+O(1)$，故
$$
 zw\,\partial_w\delta_N+ M\delta_N = M g+O(1).
$$
又 $0\le w M_w\le M$ 且 $|w g_w|\le1$，所以 $e=\delta_N-g$ 满足 $zw e_w+M e=O(1)$。在 $M\ge1$ 上用 $C/(1+M)$ 作正负比较函数，因
$$
 (zw\partial_w+M)\frac1{1+M}\ \ge\ \frac{M^2}{(1+M)^2}\ \ge\ \frac14 .
$$
在 $M=1$ 处增大 $C$ 即可套用一阶微分不等式。$M<1$ 时由两值均在 $[0,1]$ 已完成。两侧比较测度都给出同一结论，由 (3) 即得 (8) 首行。对 $d=1$ 的下比较，偶行可直接用 $\delta_0=0$，奇行则需 $\delta_1$ 的实际值。此处若 $M$ 很大，$kw$ 也很大，$g_+=1-O(1/M)$，$g_-=O(1/M)$。由 (2) 与 (5)，$\delta_1=w p_1/(1-zp_1)$，$1-p_1=O(1/k)$，故 $1-\delta_1=O(1/M)$。$M$ 有界时增大常数即可。

## 二、分支端

这里改用 $\alpha=1/2$，先对 $\nu_{k,\alpha}$ 计算，再直接估计 $\mu_k$ 的零点移动。写 $v=\Lambda$，$0<v\le d$，因而 $w\le1/(d+k)$，$z\ge1/2$。由幂级数知
$$
 v h_a'+h_a^2+a h_a=v,\qquad h_a(0)=0.
 \tag{12}
$$
以 $v^j/[j!(a+1)_j]$ 归一为质量，$h_a$ 是 $j$ 的均值，$vh_a'$ 是方差，故 $0\le h_a\le\sqrt v$。还有 $v h_a'\le h_a$。实际 $h_a/v$ 为 $1/(j+a+1)$ 的均值，对 $\log v$ 求导得此函数与 $j$ 的协方差非正。代回 (12) 得 $h_a\ge[\sqrt{(a+1)^2+4v}-(a+1)]/2$。

取 (7) 表中的任一 $H=H_{n,b_0,a}$，也允许 $b_0$ 减少 $1/3$。现在 $U=d(d+k)+O(d+k)$，$\beta_0=2n+b_0-1=O(d+k)$，且 $\beta_0\ge0$。由 (10)、(12) 得到
$$
 zv (H-h_a)' + [z(H+h_a)+a+\beta_0 w](H-h_a)
 = U w-zv-(\beta_0+a)w h_a .
$$
从此处起导数均对 $v$。右侧的绝对值至多 $C(v/d)(1+h_a)$，左侧零阶系数至少 $(1+h_a)/2$。以常数倍 $v/d$ 作正负比较，就有
$$
 |H-h_a|\le C v/d.
 \tag{13}
$$
在 $v=0$ 的比较可先用正的任意小常数放宽上界，再令其趋零。特别地，$a+zH\ge c(1+\sqrt v)$，因为 $v/d\le1$，在大 $v$ 处用 (13) 与 $h_a$ 的下界，有界 $v$ 用 $a\ge1/2$。这里及下文小写 $c>0$ 用作绝对下界时不指 (7) 的参数。

直接将两个 (13) 相减会损失 $\sqrt v$。改用 $H_1=H_2+\delta_N$。令 $h=h_{3/2}(v)$，$\alpha=1/2$，(12) 相减给
$$
 v b'+(\alpha+2h)b+b^2=h.
 \tag{14}
$$
正半轴上 $0<b<1/2$。从 $b=4v/15+O(v^2)$ 起步，在 $0$ 和 $1/2$ 两界上导数符号都指向内部。又对 $v\ge1$ 有 $b\gg1$，因为 $h(v)\ge h(1)>0$，在任一足够小的正常数处右侧 $(1-2b)h(v)-\alpha b-b^2$ 均为正。结合零点展开，$b\gg\min(v,1)$。

将 (14) 乘 $z$ 后从 (7) 除以 $A$ 的形式中减去，得 $e=\delta_N-b$ 满足
$$
 zv e'+[\beta w+\alpha+2z H_2+z(\delta_N+b)]e
 =(c-\beta b)w+z(H_2-h)(1-2b)-\alpha w b .
$$
此处 $c$ 取 (7) 该行参数。右侧由 (13) 为 $O(v/d)$，左侧零阶系数至少为 $1+\sqrt v$ 的固定正倍。用递增的 $v/[d(1+\sqrt v)]$ 比较即得 (8) 第二行的 Jacobi 情形。

## 三、同一端点尺度下移回真实测度

把任一正交权乘上正递增函数，零点均右移（递减时反向）。给出此处需要的证明。令权经 $f^t$ 插值，$0\le t\le1$，$Q$ 是当前的首一正交多项式，$\xi$ 为其一个根，$L=Q/(x-\xi)$。对 $\int QL=0$ 求导，含 $L_t$ 的积分因次数较低消失。把 $Q_t(x)-Q_t(\xi)$ 除以 $x-\xi$ 也可用正交性，且 $\int L^2=L(\xi)\int L$。因此
$$
 \xi'(t)\int L^2 =\int(x-\xi)[\log f(x)-\log f(\xi)] L^2.
$$
这里各积分均按当前权。系数随矩光滑，简单根可求导。下文幂、对数的插值在两端有可积控制，允许逐项求导。

$\phi$ 递减，$x^{1/3}\phi$ 递增。后一条由
$$
 -x\phi'(x)/\phi(x)=\frac{1/\phi(x)-x}{2(1-x)}\le1/3
$$
得到，其中 $\phi\ge 1/[1-(1-x)/3]$ 可对 $t^2$ 用 Jensen 不等式。因此真实权的各零点在 $b_0-1/3$ 与 $b_0$ 两种 Jacobi 权的相应零点之间，附加 $x$ 或 $1-x$ 因子时照旧。$H$ 是每个零点的递增函数，所以也有相同夹逼。

对 (10) 中相差 $\eta=1/3$ 的两个 $b_0$ 作差，高参数记 $H_+$，低参数记 $H_-$，$e=H_+-H_-$，有
$$
 zv e'+[z(H_++H_-)+a+\beta_0 w]e=\eta w(n-H_-).
$$
右侧绝对值不超过 $C v/d$，因为 $0\le H_-\le n$。左边仍有 (13) 后给出的零阶系数下界。因此两组 $H$ 各自的移动量均为 $O(v/[d(1+\sqrt v)])$，两者相减也保留这个精度。真实测度的 (8) 第二行得证。

## 四、相对误差与锐性

若 $\Lambda\le d$，用 $b\gg\min(\Lambda,1)$ 和 $1-b>1/2$ 将绝对误差改成相对误差。若 $\Lambda>d$，
$$
 M g_-=\frac{2\Lambda}{M+kw}\gg \min(\sqrt\Lambda,d),
$$
因为 $M\le 2\sqrt\Lambda+kw$ 且 $\Lambda/(kw)\ge d$。这也控制 $M g_+$。由 (8) 得 (9)。当 $w$ 有固定正下界时 $\sqrt\Lambda\gg d$，故外区误差为 $O(1/d)$。固定 $k$ 与 $z$ 时 $g_\pm\to1/2$，两种矩预算的宽度比均逼近二，严格二倍界不能减小。若保留奇数 $N$ 而允许 $k\to\infty$，则 $g_+$ 可接近一，统一的二倍界在这个扩展问题中不成立。
