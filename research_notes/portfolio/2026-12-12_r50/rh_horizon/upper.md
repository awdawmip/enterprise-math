# 右侧带上的一致范数

用[定理页](README.md)的记号。$\Theta$ 是非平凡零点实部的上确界。只需经典事实 $1/2\le\Theta\le1$、$\zeta$ 的欧拉积、非平凡零点实部在 $(0,1)$ 以及正实轴上除 1 的极点外没有零点。后者在 $(0,1)$ 亦可由交错级数看出。下文不给 $\Theta$ 预设任何严格小于一的上界。

对 $n\ge2$ 有 $0\le R_a(n)\le a\log n$，故 $|F_a(x)|\ll ax(1+\log x)$。这已给出 $\sigma>1$ 时
$$
\int_1^\infty |F_a(x)|^2 x^{-1-2\sigma}\,dx\ll_\sigma a^2 .
$$
若 $\Theta<1$，只需再证 $\Theta<\sigma<1$，由单调性也包括 $\sigma=1$。

由 $R_a(n)=\sum_{d\mid n}\mu(d)d^{-a}$ 与绝对收敛，在 $\Re s>1$ 初始有
$$
G_a(s)=\int_1^\infty F_a(x)x^{-s-1}\,dx
=\frac{\zeta(s)/\zeta(s+a)-1}{s}-\frac{c_a}{s-1}.
\tag{4}
$$
右侧在 $\sigma\le\Re s\le2$ 全纯，$s=1$ 的留数精确消去。若 $s+a=1$，$1/\zeta(s+a)$ 取解析零值。$a$ 充分小时，在任意固定有限高度段上 $G_a=O_\sigma(a)$，隐常数也可依赖高度段。具体地，令 $b(z)=1/\zeta(z)$，则
$$
\frac{\zeta(s)}{s\zeta(s+a)}-\frac{c_a}{s-1}
=\frac{[(s-1)\zeta(s)/s]\, b(s+a)-b(1+a)}{s-1}.
$$
右侧差商在 $(s,a)=(1,0)$ 联合解析，在 $a=0$ 等于 $1/s$，故减去 $1/s$ 后确有上述一致界。

对 $|t|\ge4$ 以及 $\sigma\le u\le2$，
$$
|\zeta'(u+it)/\zeta(u+it)|\ll_\sigma\log(2+|t|).
\tag{5}
$$
为说明常数依赖，取 $\Theta<\sigma_0<\sigma$。在中心 $2+it$、半径 $2-\sigma_0$ 的圆盘内取 $\log\zeta$ 的解析分支，以欧拉积固定中心值。该值一致有界。由
$$
\zeta(s)=\frac{s}{s-1}-s\int_1^\infty\{x\}x^{-s-1}\,dx
$$
得圆盘上 $\log|\zeta|\ll_{\sigma_0}\log(2+|t|)$。Borel–Carathéodory 估计在稍小圆盘给出所选复对数的同阶界，Cauchy 导数估计给出 (5)。右侧更远处由绝对收敛控制。实部上确界固定后，可取 $\sigma_0=(\sigma+\Theta)/2$。

沿长度 $a$ 的水平线段积分 (5)，利用 $|e^v-1|\le |v|e^{|v|}$，
$$
|G_a(u+it)|\ll_\sigma
a\log(2+|t|)(2+|t|)^{-1+C_\sigma a}.
$$
取 $a$ 充分小使 $C_\sigma a\le1/4$，得到各直线上的 $L^2(dt)$ 范数 $O_\sigma(a)$。

最后说明左线是原函数的 Mellin 变换。在右线 $\Re s=2$，傅里叶逆变换为 $e^{-2v}F_a(e^v)\mathbf1_{v\ge0}$。对任意 $\phi\in C_c^\infty(\mathbb R)$，用整函数 $\int_{\mathbb R}\phi(v)e^{sv}dv$ 与 $G_a(s)$ 配对。此整函数在闭带上沿虚轴方向比任意幂衰减，故可移线至 $\sigma$。由此左线的 $L^2$ 逆变换乘回 $e^{\sigma v}$，作为分布等于 $F_a(e^v)\mathbf1_{v\ge0}$。Plancherel 定理给
$$
\int_1^\infty |F_a(x)|^2 x^{-1-2\sigma}\,dx
=\frac1{2\pi}\int_{\mathbb R}|G_a(\sigma+it)|^2\,dt
\ll_\sigma a^2 .
$$
没有在移线前假设左线的算术平方可积性。
