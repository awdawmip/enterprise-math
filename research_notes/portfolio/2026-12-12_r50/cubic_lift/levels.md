# 两个将短列测试化到已知方向的引理

## 1. Type I 在层系数单位球上

以下用[冻结的层 Voronoi 估计](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L302-L400)，遵循[原 Type I 证明](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L491-L614)的截断。原命题按除数有界系数陈述。这里需要平方和计费，特列出各步。

令 $R_0 U=\mathfrak X$，$\mathfrak X^{.40}\le R_0\le\mathfrak X^{.51}$，层变量 $Nr\asymp R_0$，$a_r$ 任意。$w$ 是正实轴上的光滑紧支撑函数，支撑固定且各固定阶导数有统一界。则
$$
 \left|\sum_r a_r\sum_j
       \left(G(rj)-c_*\mu^2(rj)(N(rj))^{-1/6}\right)w(Nj/U)\right|
 \ll \mathfrak X^{5/6-1/100}R_0^{-1/2}\|a\|_2 .                           \tag{8}
$$
非平方自由 $r$ 项恒为零。先设 $\|a\|_2=\sqrt{R_0}$，故 $\sum|a_r|\ll R_0$。

- 依原稿把未完成的和写成
$$
 \sum_{(c,r)=1}\mu(c)|c|\,\mathcal C_r\big(U/(Nc)^3;w\big),\qquad
 \mathcal C_r(V;w)=\sum_{(d,r)=1}\sum_j |d|G(rj)w(N(jd^3)/V).
$$
只在 $Nc\le C=\mathfrak X^{.02}$ 处套上述 Voronoi 估计。逐层误差 $\ll_\epsilon\mathfrak X^\epsilon R_0^{1/2}C^{3/2}$，求和 $\ll_\epsilon\mathfrak X^{.795+\epsilon}$。主项补全 $c$ 和的尾部 $\ll_\epsilon\mathfrak X^{5/6+\epsilon}C^{-1}$。完成后的单层主项为
$$
 A_0 \mathcal M w(5/6) U^{5/6}
             \frac{\varphi(r)}{(Nr)^{7/6}}\sum_{(c,r)=1}\frac{\mu(c)}{(Nc)^2},
 \qquad A_0=c_*\frac{2\pi}{9\sqrt3}.
$$
这里 $\varphi$ 为理想 Euler 函数，$\mathcal M w(s)=\int_0^\infty w(x)x^{s-1}dx$。用[外稿平方自由计数](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L549-L575)时每个 $r$ 与 (8) 中模型的差 $\ll_\epsilon \mathfrak X^\epsilon R_0^{-1/6}U^{1/3}$。合计 $\ll_\epsilon\mathfrak X^{.589+\epsilon}$。
- 对未处理的尾部把 $cd$ 合并为 $e$，在 $Ne\asymp E\gg C$ 的一层上逐个固定 $e$。模不超过 $O(\mathfrak X^\epsilon E^{1/2})$ 的系数以外，$r$ 上是 $a_r1_{(r,e)=1}$，平方和仍至多 $R_0$。$j$ 长度 $U_e=U/E^3$，两边由 Gauss 和自动限制平方自由。扭曲乘法、Cauchy 及[带小幂三次大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L158-L169)给每个 $e$ 至多
$$
   O_\epsilon\!\left(\mathfrak X^\epsilon
          \sqrt{R_0 U_e}\big(R_0+U_e+(R_0U_e)^{2/3}\big)^{1/2}\right).
$$
把 $e$ 的系数和个数补回，该层至多
$$
 O_\epsilon\!\left(\mathfrak X^{1/2+2\epsilon}
   \big(R_0+U/E^3+(\mathfrak X/E^3)^{2/3}\big)^{1/2}\right).
$$
三项指数去掉 $2\epsilon$ 后分别不超过 $.755,\ .77,\ 5/6-1/50$。求和取固定足够小的 $\epsilon$，再按齐次性即得 (8)。

这也给出对内层余项的 $\ell^2(r)$ 估计。仅有原命题中坐标有界的结论并不能直接充当这个估计。

## 2. 小扭转列

以下 $T$ 及 $T_c$ 沿用[模 9 证明](ramified.md)，$W$ 在 $1\le Nz\le2$ 上至少为一。用 $T_{\rm pr}$ 表示只取 $X\le N\pi\le2X$ 的主素元行，行权置为 1。设 $0<\gamma<1/200$ 固定，
$$
                X^{1-1/100}\le Y\le X^{1-\gamma}.
$$
对于无立方因子的主生成元 $U$、$\eta\in\mathcal E$，取
$$
                 y_\eta(b)=w_0(Nb/Y)\overline{\chi_b(U\eta)}
$$
在平方自由列上，$w_0$ 为任意固定光滑函数，支撑于 $(1,2)$，允许固定支撑内所有导数一致有界的族。

存在 $\tau,\sigma>0$，使 $NU\le X^\tau$ 时一致有
$$
 \begin{aligned}
   \|T_c y_\eta-A_\eta(cU)T_c y_1\|
               &\ll R_{XY}^{1/2}Y^{1/2}X^{-\sigma},\\
   T_{\rm pr} y_1(\pi)
               &= C(U)\,(N\pi/X)^{-1/6}\overline{G(\pi)}\chi_\pi(U)
                  +\mathcal R(\pi),\\
     \|\mathcal R\|_2 &\ll R_{XY}^{1/2}Y^{1/2}X^{-\sigma},\qquad
      |C(U)|\ll (XY)^{1/3}\sqrt{Y/X}.
 \end{aligned}                                                             \tag{9}
$$
$C(U)$ 可依赖 $X,Y,w_0$，$U$ 非平方自由时取零。第一式中的 $T_c$ 范数是带权行范数，且不要求 $U$ 为平方自由。

### 2.1 非主有限特征的误差

[式 (4)](ramified.md)中的截断先取 $Z=X^\nu$，其中 $\nu>0$ 相对于 $\gamma$ 和该式允许的截断幂充分小。取 $0<\tau<\nu/10$。每个泛函 $L_{fmltd}(D_{\eta'}y_\eta)$，若 $z\ne U$ 或 $\eta'\ne\eta$，都有一致估计
$$
              |L_{fmltd}(D_{\eta'}y_\eta)|
                         \ll X^{3/4+O(\nu)}.                               \tag{10}
$$
下文 $O(\nu)$ 的系数绝对有界。证明时令 $b=fl b'$。固定部分若令某个特征为零则整个和为零。否则 $b'$ 上的变动特征由 $(z/U)(\eta'/\eta)$ 给出，还需有限个互素限制。此商为非立方，故用[冻结稿互反与 Kummer 判据](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L24-L64)得非主有限特征。连同互素条件可取一个范数 $X^{O(\nu)}$ 的模。对模 9 的主类按 (5) 处理。完整主生成元剩余类和为零，因为非主理想特征在主生成元上仍非主。

展开 $\Phi(b')=\sum_{k\mid b'}\mu(k)/Nk$，并用 $\mu^2(b')=\sum_{a^2\mid b'}\mu(a)$。截在 $Nk,Na\le X^{1/4}$，按倍数计数，任一尾的总量 $\ll_\epsilon X^{3/4+\epsilon}$，其中另一重的绝对和可用除数界。对固定 $a,k$ 令 $l'=[k,a^2]$ 为最小公倍数。若与模不互素则消失，否则按剩余类计格点，面积项消失，光滑权下误差 $\ll X^{O(\nu)}(1+\sqrt X)$。这里也可以先对锐范数区间计数再分部求和。对 $a$ 付 $O(X^{1/4})$，对 $k$ 带 $1/Nk$ 求和，得 (10)。同一论证在 $t$ 中另附一个范数 $\le X^{O(\nu)}$ 的固定乘子也成立，只要商特征仍非主。

### 2.2 消去分歧因子

对 $y_\eta-A_\eta(cU)y_1$ 使用式 (4)。在内层四项中，第一部分只能在 $z=U,\eta'=\eta$ 时不受 (10) 控制，第二部分只能在 $z=U,\eta'=1$ 时不受 (10) 控制。此时 $D_\eta y_\eta=y_1$，两个可能的大项恰消去。总标签数和每个数值权都是 $X^{O(\nu)}$，故 (10) 平方后相对于 $Y^2$ 仍省固定幂。加入截断误差即得 (9) 第一式。对 $T_{\rm pr}$ 可据此将 $A_\eta(cU)$ 换成随素元行变动的 $A_\eta(\pi U)$，因为 $\chi_\pi(\eta)$ 只依赖于 $\pi\bmod9$。

### 2.3 指数 2 不能留在互素长行上

若 $\rho^2\mid U$，置 $x=N\rho$，$y=y_1$，则 $y$ 的支撑与 $\rho$ 互素。以下仅看 $X\le N\pi\le2X$ 的素元，均不等于 $\rho$。令
$$
 K_j=\sum_n\mu^2(n)W\big(n/\sqrt{X/x^j}\big)
     |T(y\overline{\chi_\bullet(\rho)}^{\,j})(n)|^2 ,
$$
即输入在 $b$ 坐标乘 $\overline{\chi_b(\rho)}^j$。$K_j^\circ$ 另限 $(n,\rho)=1$。径向性、平方自由性和乘法给 $K_j=K_j^\circ+K_{j+1}^\circ$，因此
$$
        \|T_{\rm pr} y\|_2^2\le K_0^\circ
                           =K_0-K_1+K_2-K_3^\circ
                           \le K_0-K_1+K_2 .                              \tag{11}
$$
后三个要估的 $K_0,K_1,K_2$ 的长度仍在非平衡区间，可从一开始在式 (4) 选取它们共用的间隔。对每项用[不分模 9 的平方自由核](../cubic_dense/kernel.md)式 (10)。截断时将 $f,l,t,d$ 的 $\rho$ 外部分分别限制在范数 $Z$ 内，$\rho$ 上各指数全部保留。这只需把准许的最大截断放到 $Z x^2$，再按该文式 (11) 对被删的标签求和，仍得 $O(Z^{-1/3}\|y\|^2)$ 的归一化误差。对 $d$ 部分用 $\sum_{Nd>Z}(Nd)^{-4/3}\ll Z^{-1/3}$。

$\rho\mid fl$ 的项恒为零。令 $i=0,1,2$ 与 $e=0,1$ 分别记 $t,d$ 在 $\rho$ 的指数，变动特征指数为 $k=i+e-j\bmod3$。由 $\rho\nmid b$，把 $\chi_{b/f}(\rho)^i$ 换为 $\chi_b(\rho)^i$ 只差固定模一常数，在绝对值平方中消失。$k\ne2$ 的项由 (10) 省幂。对 $k=2$，固定其余全部标签与分歧因子后，平方项相同，前系数之和恰为零。具体地，记
$$
   a=1-1/x,\qquad
   H_r=\sum_{i+e\equiv r\bmod3}(-1)^e x^{-(i+4e)/3}.
$$
则 $(H_0,H_1,H_2)=(1-x^{-2},a x^{-1/3},a x^{-2/3})$，且
$$
      H_2-x^{-2/3}H_0+x^{-4/3}H_1=0 .
$$
这里 $x^{-2j/3}$ 来自行长度缩小。故 (11) 仅剩幂误差，即 (9) 中 $C(U)=0$ 的结论。

### 2.4 平方自由扭转

若 $\mu^2(U)=1$ 则
$$
       T_{\rm pr}y_1(\pi)
           =\overline{G(\pi U)}
                    \sum_b G(\pi U b)\,w_0(Nb/Y).
$$
因为 $NU\le X^\tau$，$\pi\nmid U$。在 (8) 取 $R_0=X NU$，该式光滑变量长度取 $Y$，$\mathfrak X=R_0Y$，层系数只支撑在 $r=\pi U$ 上。取 $\tau$ 小于 $1/1000$ 即满足层范围。余项的 $\ell^2(\pi)$ 范数至多
$$
           O\big((XY)^{1/3}\sqrt Y (NU)^{1/3}\mathfrak X^{-1/100}\big).
$$
又 $2Y<X$ 对充分大的 $X$ 成立，模型里的 $\mu^2(\pi U b)=\mu^2(U b)$。由 Gauss 乘法得到 (9) 中的常数
$$
        C(U)=c_*\overline{G(U)}(X NU)^{-1/6}
                \sum_b \mu^2(Ub)(Nb)^{-1/6}w_0(Nb/Y).
$$
其模界由计数立得。至此 (9) 全部证完。

