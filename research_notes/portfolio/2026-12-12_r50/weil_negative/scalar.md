# 一个形状、一个符号、任意固定幂次的采样

使用[主文](README.md)的 $g,h,c$ 和[权重估计](mass.md)的 $a(z)$，记
$$
 P(X)=\sum_{m\ge2}\frac{\Lambda(m)}{\sqrt m}\,h(\log(X/m)),\qquad
 R(X)=P(X)-c\sqrt X.
$$

## 1. 平移的交叉项

取 $L>2,\ X=e^{2L}$，令 $g_R(x)=g(L-x)$，$g_L(x)=g(L+x)$。下标 $R,L$ 在此分别表示右端、左端。使用 $F(z)=\int f(x)e^{izx}dx$ 的变换方向。记 $\mathcal W$ 为[原显式公式 (1)](../weil/README.md)，设
$$
 C(L)=\mathcal W(\widehat g_R\widehat g_L^\#),\qquad
 \alpha_\rho=\rho-1/2,\quad z_\rho=\alpha_\rho/i .
$$
$g_R,g_L$ 都是支撑有界的 $H^1$ 函数，可用[显式公式的延拓](../weil_local/interpolation.md)及极化。两个自相关的值均为 $Q(g)$，由平移与反射不变性得到。交叉相关实值，因 $g_R,g_L$ 为实函数且公式在频率反射下不变。直接在零点处代入给
$$
 C(L)=\sum_\rho e^{2\alpha_\rho L}a(\alpha_\rho)^4,\qquad
 Q(f_L^\pm)=2Q(g)\pm2C(L). \tag{1}
$$
该级数在每个有界 $L$ 区间绝对一致收敛。

再看几何侧。交叉项的物理函数为 $u(y)=\int g_R(x+y)g_L(x)dx=h(2L-y)$，支撑在正半轴。平移项是 $-P(X)$，两个极项之和是
$$
 e^L a(1/2)^4+e^{-L} a(-1/2)^4.
$$
对伽马项用
$$
 \Re\psi(1/4+it/2)-\psi(1/4)
 =\int_0^\infty\frac{e^{-v/4}(1-\cos(tv/2))}{1-e^{-v}}\,dv .
$$
由 digamma 级数逐项积分即得。$\widehat u(t)=O((1+|t|)^{-4})$，所以可用 $1-\cos(tv/2)\ll\min(1,t^2v^2)$ 交换积分。常数项由 $u(0)=0$ 消失，余项反演后为
$$
 -\int_0^\infty\frac{e^{-y/2}}{1-e^{-2y}}u(y)dy
 =-\sum_{j\ge0}e^{-(4j+1)L}a(-2j-1/2)^4 .
$$
展开几何级数时 $y\ge2L-4>0$。$j=0$ 抵消了第二个极项，因此
$$
 R(X)=-C(L)-T(X),\qquad
 T(X)=\sum_{j\ge1} X^{-2j-1/2}a(-2j-1/2)^4>0 . \tag{2}
$$
由积分式也有 $T(X)=O(X^{-5/2})$ 当 $X\to\infty$。这些公式计入了全部极项和所有平移。

## 2. 直接从连续变量得到的判据

记 $s_*=\Theta-1/2$，则 $0\le s_*\le1/2$。由 (1)、(2) 及[权重估计 (1)](mass.md)，
$$
 -10^{-4}X^{s_*}-T(X)\le R(X)\le10^{-4}X^{s_*}\qquad(X>e^4). \tag{3}
$$
若 RH 成立，$Q(f_L^\pm)$ 则直接由零点侧逐项非负。

反过来，若对某个 $0\le d<1/2$，在充分大的 $X$ 上有 $R(X)\le K X^d$ **或** $-R(X)\le K X^d$，其中 $K$ 为固定常数，则 $s_*\le d$。事实上对 $\Re z>1/2$，
$$
 \int_1^\infty R(X)X^{-z-1}dX
 =-a(z)^4\frac{\zeta'}{\zeta}(z+1/2)-\frac c{z-1/2}. \tag{4}
$$
代入 $P$ 后令 $v=\log(X/m)$ 即得。$c=a(1/2)^4$ 消去 $z=1/2$ 的极点，且 $a(z)$ 在 $\Re z\ge0$ 内无零点。右端在 $z>d$ 的实轴上正则，因 $\zeta$ 在实区间 $(0,1)$ 内无零点，后者由交错级数可见。

对 $K X^d\mp R(X)$ 去掉一个有界初段，得到非负函数。它的 Mellin 变换在 $z>d$ 的实轴上正则，故在半平面 $\Re z>d$ 收敛。具体地，若收敛横坐标 $\sigma_c>d$，取足够小的 $r>0$ 使延拓在 $\sigma_c$ 的 $r$ 邻域内解析。从 $\sigma_c+r/4$ 向左作 Taylor 展开，积分内各阶系数均非负，在左移量 $r/2$ 处单调收敛给出 $\sigma_c-r/4$ 处的积分有限，矛盾。由 (4)，不能有 $\Re\rho>1/2+d$ 的非平凡零点。这一步是 Landau 正性原理，与[平移范数判据](../weil/prime_norm.md)用到的原理相同。

## 3. 为什么固定幂次取样不损失指数

由 $a(\alpha_\rho)=O((1+|\Im\rho|)^{-1})$ 和[零点加权计数](../weil_local/count.md)，有
$\sum_\rho (1+|\alpha_\rho|)|a(\alpha_\rho)|^4<\infty$。
所以 $\frac{d}{dt}C(t/2)=O(e^{s_*t})$ 对 $t>4$ 一致成立。$T(e^t)$ 及其导数在 $t\ge5$ 均为 $O(e^{-5t/2})$。因此
$$
 \frac{d}{dt}R(e^t)=O(e^{s_*t})\qquad(t\ge5). \tag{5}
$$
这里保留的指数是实际 $s_*$。只用 $1/2$ 代替会限制可取的幂次。

令 $X_n=n^p$。若 $R(X_n)\le K X_n^d$ 对充分大的 $n$ 成立，在 $X_n\le X\le X_{n+1}$ 用 (5)，因 $\log(X_{n+1}/X_n)\ll_p X^{-1/p}$，得
$$
 R(X)\le K' X^d+O_p(X^{s_*-1/p}).
$$
若 $s_*>d$，则 $\max(d,s_*-1/p)<s_*$，由第 2 节的连续判据立刻矛盾。对 $-R$ 也完全相同。这里的常数允许依赖固定的 $p$。于是每个单边、每个固定 $p>0$ 都有
$$
 \limsup_{n\to\infty}
 \frac{\log(1+(\pm R(n^p))_+)}{\log n}=p\,s_* . \tag{6}
$$
若 $s_*=0$，上界用 (3)，下界直接用分子非负。若 $s_*>0$，任一严格更小的上极限都会给出上述矛盾。

取 $L_n=(p/2)\log n$。由 (1)、(2)，最终有 $Q(f_{L_n}^+)\ge0$ 蕴涵 $R(n^p)\le Q(g)$，最终有 $Q(f_{L_n}^-)\ge0$ 蕴涵 $-R(n^p)\le Q(g)+T(n^p)$。由 (6) 的相应一侧，两者均推出 RH。反向见第 2 节。同样由 (6) 可知，若 $s_*>0$，两个符号各自的负值部分都有上极限指数 $p s_*$。

## 4. 从连续的交叉项读出重数

由 (1)，对 $\Re z>1/2$，
$$
 \int_2^\infty C(L)e^{-2zL}dL
 =\frac12\sum_\rho
 \frac{a(\alpha_\rho)^4 e^{-4(z-\alpha_\rho)}}{z-\alpha_\rho}.
$$
右端在避开所有 $\alpha_\rho$ 的紧集上一致绝对收敛，给出全平面亚纯延拓。因 $a(\alpha_\rho)\ne0$，每个不同零点对应一个极点，留数为 $m_\rho a(\alpha_\rho)^4/2$，$m_\rho$ 是重数。这是连续变量的恒等式。第 3 节只从离散取样得出了增长指数。

事实上，对 $0<p\le2$，还有一个仅用离散数值的读法。令
$$
 H_z(x)=C\big((p/2)\log x\big)x^{-1-pz},\qquad
 S_p(z)=\sum_{n\ge n_0}H_z(n),
$$
其中 $n_0$ 固定充分大。从 $\Re z>1/2$ 起步，以梯形公式逐区间比较 $S_p$ 和 $\int_{n_0}^\infty H_z(x)dx$，两者之差在 $\Re z>s_*-2/p$ 全纯。确实，(5) 的推导对 $C$ 的二阶导数也适用，因 $\sum_\rho |\alpha_\rho|^2|a(\alpha_\rho)|^4<\infty$。在该开半平面的任意紧集上，
$$
 |H_z''(x)|\ll x^{-3+p(s_*-\Re z)} .
$$
每个 $[n,n+1]$ 上的梯形误差按二阶导数上界求和，一致绝对收敛，起点只差 $H_z(n_0)/2$。将积分换元为 $L=(p/2)\log x$，得到上述连续变换乘 $2/p$ 并去掉一段有限积分。因 $s_*-2/p\le-1/2$，全部非平凡零点都在所得延拓区域内，留数为 $m_\rho a(\alpha_\rho)^4/p$。单独知道任一符号的 $Q(f_{L_n}^\pm)$ 及固定常数 $Q(g)$，按 (1) 即得所需数据。该结论只说明解析延拓与留数的唯一性，未断言从有限精度数据稳定反演。
