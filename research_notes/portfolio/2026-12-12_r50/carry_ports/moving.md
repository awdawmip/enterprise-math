# 只取 $n/m\le(\log n)/2$ 的移动权

## 1. 有限观察

沿用[计数中心](../carry_gram/identities.md)。$c_m(n)=\lfloor2n/m\rfloor-2\lfloor n/m\rfloor$，
$\alpha_n=n^{-1}\sum_{m\le n}c_m(n)$，
$g=2\log2-1,\ b=1-g$。取 $\kappa(t)=\lfloor2t\rfloor-2\lfloor t\rfloor$。记 $P(m)=1_{\{m\text{ 为素数}\}}\log m$，所有对数都是自然对数。$\Theta$ 为 $\zeta$ 非平凡零点的实部上确界。

取 $x\ge32,\ q=d\log x,\ d=7/5$。令 $U_x$ 有形状 $q$、速率 $6$ 的 Gamma 分布，置
$$
 W_x(t)=\Pr(U_x\ge t)=\frac1{\Gamma(q)}
               \int_{6t}^{\infty} z^{q-1}e^{-z}\,dz,\qquad
 w_x(t)=
 \begin{cases}
  1,&t\le (7/90)\log x,\\
  W_x(t),&(7/90)\log x<t<(\log x)/2,\\
  0,&t\ge(\log x)/2.
 \end{cases}
$$
本文测试的单个实数为
$$
 \boxed{\displaystyle
 B(n)=\sum_{32\le m\le n}
   w_m(n/m)\,(c_m(n)-\alpha_n)\,(P(m)-1).}                         \tag{1}
$$
因权重的支撑，只有 $m>2n/\log n$ 才可能贡献，商口 $j=\lfloor n/m\rfloor$ 严格小于 $(\log n)/2$。$\alpha_n$ 仍由全体旧群体的计数决定，可用除数求和式计算。所有算术权只用这一小段中的普通素数，整个块中 $N<p\le n$ 依旧按点纳入。在 $1\le n/m\le (7/90)\log m$ 上原权完全保留。这是一个显式移动权，其他任意截断没有由本页自动得到相同结论。

对任意序列 $f$ 记
$\|f\|_N^2=\sum_{N\le n<2N}|f(n)|^2/n^2$。
本页将证明
$$
 \boxed{\displaystyle
 \limsup_{k\to\infty}
 \frac{\log(1+\|B\|_{2^k}^2)}{k\log2}=2\Theta-1.}                    \tag{2}
$$
因而倍增块上任一固定对数幂的平方能量上界足以推出 RH。反过来 RH 给 $\|B\|_N^2\ll\log^6(2N)$。在 (2) 中还可以逐块扣除[分片回归项](aliases.md)。

## 2. 粗上界和连续延拓

记 $E(x)=\psi(x)-x$，$dE(x)$ 是在 $m$ 有质量 $\Lambda(m)$ 再减去 Lebesgue 测度的有符号测度。使用标准截断显式公式的推论
$$
 |E(x)|\ll x^\Theta\log^2(2x).
$$
可在半整数处取高度与 $x$ 可比的截断，误差 $O(\log^2(2x))$，用零点计数给 $\sum_{|\gamma|\le 2x}m_\rho/|\rho|\ll\log^2(2x)$，再按右连续约定回代。见[单网格前件第 2 节](../../../portable_direct/2026-12-02_r2_rhcarry_single_grid_mellin_density_f053bba0.md)。从 $\Lambda$ 换成 $P$ 的累计损失至多 $O(\sqrt x)$，由 Chebyshev 界逐幂求和即可。

固定 $n$，$x\mapsto w_x(n/x)$ 非减。速率相同的 Gamma 分布可按形状参数相加，故中段随 $x$ 非减，外段的切换也保持该方向。支撑内 $x\mapsto\kappa(n/x)$ 总变差为 $O(\log(2n))$。于是对 (1) 分部求和，
$$
                    |B(n)|\ll n^\Theta\log^3(2n).                       \tag{3}
$$
这给 (2) 的上界。若有限计算中每项 $w_m(n/m)$ 在支撑内有至多 $1/n$ 的误差，由 $\sum_{m\le n}(1+P(m))\ll n$，整行只多 $O(1)$，(2) 不变。

下界用连续变量 $u$。对 $u>0$ 定义
$$
 B_0(u)=\int_{[32,u]} W_x(u/x)(\kappa(u/x)-g)\,dE(x)
$$
且 $u<32$ 时取零。这里先取消两端硬截断。对 $q=d\log x$，Gamma 指数矩给出
$$
 \Pr(U_x\ge aq/6)\le e^{-q(a-1-\log a)}\quad(a>1),
$$
$a<1$ 时同式界下尾。这可用矩母函数 $(1-z/6)^{-q}$，取 $z=6(1-1/a)$。两处截断对应 $a=1/3,15/7$。均有
$d(a-1-\log a)>0.53$，故 $|W_x(t)-w_x(t)|\le x^{-0.53}$。由此对 $u\ge32$，
$$
                 B(\lfloor u\rfloor)-B_0(u)=O(\sqrt u).             \tag{4}
$$
逐项说明如下。

* 对整数 $n$，把 $\alpha_n$ 换成 $g$ 代价为 $O(n^{1/3}\log(2n))$，用[除数误差界](../carry_gram/identities.md)。恢复素数幂的代价为 $O(\sqrt n)$。因 $w_x(n/x)(\kappa(n/x)-g)$ 的总变差为 $O(\log(2n))$，整数背景求和换成连续背景积分也只付同阶误差。再换回未硬截断的 $W$，由 $\int_{[32,n]} x^{-0.53}d|E|(x)\ll n^{0.47}$ 即可。
* 把 $n=\lfloor u\rfloor$ 换为 $u$。新增的积分区间长度小于 1，内部无整数。$W_x$ 的导数模至多 6，因为形状 $q>1$ 时密度是指数密度与概率密度的卷积。故权重变化总共只付 $O(\log(2u))$。$\kappa$ 每半整数一跳，对整数 $m$ 跳变只能在 $m\mid 2n+1$ 发生，$\Lambda$ 质量至多 $\log(2n+1)$。连续背景中第 $j/2$ 处的跳变涉及 $x$ 的长度至多 $2/j$，合计也为 $O(\log(2u))$。

所以
$\mathcal F(s)=\int_1^\infty B(\lfloor u\rfloor)u^{-s-1}du$
与 $B_0$ 的同一积分只差一个在 $\Re s>1/2$ 全纯的函数。

## 3. 周期部分的衰减

仅在带 $1/2<\Re s<2$ 内工作。记
$$
 R(t)=\kappa(t)-1/2,\qquad c=1/2-g>0,
 \qquad M(s)=\int_1^\infty(\kappa(t)-g)t^{-s-1}dt.
$$
分拆 $t=1,2,\dots$ 处和半整数处的跳变，或在 $\Re s>1$ 先逐项求和，可得
$$
 s M(s)=(2^s-2)\zeta(s)-2^s+b .                                 \tag{5}
$$
$R$ 是零均值周期函数。关键是一致于每个紧子集的估计
$$
 \int_1^\infty (1-W_x(t)) R(t)t^{-s-1}dt=O(x^{-0.51}).             \tag{6}
$$
选取实数 $d$ 和速率 $6$ 正是为了让下面的指数超过 $1/2$。

先把积分延至 $t>0$，误差任意幂小。确实
$1-W_x(t)\le (6t)^q/\Gamma(q+1)$ 且 $q>4$，故 $(0,1)$ 上的积分模至多 $6^q/((q-\Re s)\Gamma(q+1))$。取 $R$ 的 Fejér 和作逼近，逐点跳变外收敛，有一致上界，非零 Fourier 系数为 $O(1/|h|)$。对非零整数 $h$，以 Laplace 积分展开 $t^{-s-1}$ 得
$$
 \int_0^\infty(1-W_x(t))e^{2\pi iht}t^{-s-1}dt
   =\frac{1}{\Gamma(1+s)}\int_0^\infty
       \frac{\lambda^s}{\lambda-2\pi ih}
       \left(1+\frac{\lambda-2\pi ih}{6}\right)^{-q}d\lambda .
$$
换序前以 $\Re s$ 代入即有绝对收敛，内层等式由对 $U_x<t$ 积分得到。令 $\sigma=\Re s$。模的上界中取出
$$
 (2\pi |h|)^{-1}
   (1+\pi^2/9)^{-(q-4)/2},
$$
余下积分由 $\int_0^\infty \lambda^\sigma(1+\lambda/6)^{-4}d\lambda$ 控制。因为
$d\log(1+\pi^2/9)/2>0.51$，再用 $\sum_{h\ne0}|h|^{-2}<\infty$，得 (6)。取 Fejér 极限合法，以上常数均可按所列紧集统一。

## 4. 主项和剩余均值

定义
$$
 Z(s)=\int_{[32,\infty)} x^{-s}dE(x)
     =-\frac{\zeta'(s)}{\zeta(s)}
       -\frac{32^{1-s}}{s-1}-\sum_{m<32}\frac{\Lambda(m)}{m^s}.
$$
积分在 $\Re s>1$ 取，右侧在本文带内给亚纯延拓，$s=1$ 可去。对 $x\ge32$，
$$
 \int_0^\infty(1-W_x(t))t^{-s-1}dt
 =\frac{\mathbf E\,U_x^{-s}}s
 =\frac{6^s}{s}\frac{\Gamma(q-s)}{\Gamma(q)}
 =\frac{6^s}{\Gamma(1+s)}
     \int_0^\infty e^{sv}(1-e^{-v})^{s-1}x^{-dv}\,dv.
$$
末式是 Beta 积分。把左端下限由 0 改成 1 的代价仍任意幂小。对 $B_0$ 的 Mellin 积分，先在 $1<\Re s<2$ 内用 $u=xt$ 换序。由 (4)–(6) 得
$$
 \boxed{\displaystyle
 \mathcal F(s)=M(s) Z(s)
       -\frac{c\,6^s}{\Gamma(1+s)}
             \int_0^\infty e^{sv}(1-e^{-v})^{s-1} Z(s+dv)\,dv
       +H_0(s).}                                                  \tag{7}
$$
$H_0$ 在 $1/2<\Re s<2$ 全纯，因 (6) 给出的 $x^{-0.51}$ 足以使所有未列项绝对局部一致收敛。尾积分在大 $v$ 由 $32^{-dv}$ 的衰减控制，因为 $d\log32>4$。靠近 0 时的因子为 $O(v^{\sigma-1})$。故 (7) 沿任一水平线向左可延到遇见第一枚 $\zeta$ 零点之前。这里是沿不遇零点的一段及其邻域作延拓，每个紧线段只涉及有界高度的有限多个零点。没有把右侧的积分宣称为全带亚纯函数。

若 $\rho=\beta+i\gamma$ 为同一高度最靠右的非平凡零点，$\beta>1/2$，令 $\delta\downarrow0$。积分在 $s=\rho+\delta$ 的大 $v$ 部分一致有界，近 0 部分至多
$$
 O_\rho\left(1+\int_0^1\frac{v^{\beta-1}}{\delta+dv}dv\right)
       =O_\rho(\delta^{\beta-1}) .
$$
所以积分不影响以下极限
$$
 \lim_{\delta\downarrow0}\delta\,\mathcal F(\rho+\delta)
   =-m_\rho M(\rho)=\frac{m_\rho(2^\rho-b)}{\rho}\ne0.             \tag{8}
$$
这里 $m_\rho$ 计重数，$0<b<1<|2^\rho|$。对比[未截断的观察](../carry_gram/identities.md)，(8) 完整保留了从右逼近时的一阶奇性系数。

若 (2) 左端严格小于 $2\Theta-1$，可取 $1/2<a<\Theta$ 使 $\|B\|_{2^k}\ll2^{k(a-1/2)}$。逐块 Cauchy 不等式使 $\mathcal F$ 在 $\Re s>a$ 全纯，与 (8) 在某个 $\beta>a$ 的高度矛盾。结合 (3) 即得 (2)。
