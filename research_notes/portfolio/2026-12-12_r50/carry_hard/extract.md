# 在单块内部抽出指定的离线频率

## 1. 算术量和检验区间

取整数 $N\ge 3$，$T=\log N$，$L=\log2$，$g=2L-1$，$b=1-g$。对 $m\le n$ 令
$$
 \kappa(t)=\lfloor2t\rfloor-2\lfloor t\rfloor,\quad
 c_m(n)=\kappa(n/m),\quad
 \alpha_n=\frac1n\sum_{m\le n}c_m(n),\quad
 P(m)=1_{\{m\text{ 为素数}\}}\log m.
$$
本稿的截点可以是一个实数或随行变化的函数。约定
$$
 G_y(n)=\sum_{y<m\le n}(c_m(n)-\alpha_n)(P(m)-1),\qquad
 E(x)=\psi(x)-x=\sum_{m\le x}\Lambda(m)-x.
$$
对应的全行量用 $\Lambda$ 代替 $P$ 并取 $y=0$，记为 $J$。$N$ 不必是二的幂。所有常数可依赖固定选择，均不依赖 $N$ 或当块的截点。

在 $[1,2)$ 的固定有限分割上，$V$ 为任一固定有限维实空间，每个基函数在每段由有限个 $z^\lambda(\log z)^r$ 的实线性组合给出，$\lambda$ 实，$r$ 非负整数，段左闭右开。允许任意实指数和零空间。给定 $f(n)$，设
$$
 \Delta_N(f;V)=\min_{\phi\in V}
 \left(\sum_{N\le n<2N}\frac{|f(n)-\phi(n/N)|^2}{n^2}\right)^{1/2}.
$$
记 $f_N(u)=f(\lfloor Ne^u\rfloor)$，$D=d/du$。取固定实多项式 $p$，含因子 $z$，又对每个出现的 $(\lambda,r)$ 含 $(z-\lambda)^{r+1}$，且全部根为实数。于是 $p(D)$ 在每一个分段内部都消去 $\phi(e^u)$，也消去常数。

若 $f(n)=O(N)$，在 $0\le u<L$ 上有
$$
 \|f_N(u)-\phi(e^u)\|_{L^2(du)}
      \ll \sqrt N\,(1+\Delta_N(f;V))                              \tag{1}
$$
对最优拟合成立。事实上，离散 Gram 矩阵乘 $N$ 后收敛到各基函数按 $dz/z^2$ 的正定 Gram 矩阵。由投影收缩，最优系数为 $O(N)$。每个基函数有界变差，各整数格上的变差平方和有界，格长在 $u$ 变量下为 $O(1/N)$。故以 $\phi(e^u)$ 替换 $\phi(\lfloor Ne^u\rfloor/N)$ 的误差为 $O(\sqrt N)$。式 (1) 来自此替换和 $du$ 与 $1/n$ 的格长比较。$G_y$ 满足所用的 $O(N)$，由 Chebyshev 界即可。

## 2. 稀疏频率与检验函数

$\rho=\beta+i\gamma$ 表示不同的 $\zeta$ 非平凡零点，重数为 $m_\rho$，$\Theta=\sup_\rho\beta$。为下界暂设 $\Theta>1/2$。固定一枚 $\rho_0=\beta_0+i\gamma_0$，并取
$$
 \tfrac12<a<\beta_0,\qquad \delta_a=\frac{3(1-a)}{2-a}<1 .
$$
只用经典 Ingham 密度界和单位高度零点计数，见[同轮前件第 3 节](../carry_ports/aliases.md)及[全行显式公式](../carry_gram/identities.md)。对 $H\ge 3$，
$$
       \sum_{\beta>a,\ |\gamma|\le H}m_\rho
               \ll_a H^{\delta_a}\log^5(2H).                         \tag{2}
$$
不要求零点间有统一的最小距离。

选择一段 $I\subset[0,L]$，内部不穿过 $V$ 的分点。设其中含以 $u_0$ 为中心、半径 $d\ell$ 的区间，$d>0$ 固定，$0<\ell\le 1$ 可变。可将 $d$ 取小于 $1/10$。取实数 $W\to\infty$，$W\le T$，置
$$
 H=W/\ell,\qquad B=H^{\delta_a}\log^6(2H).
$$
本页要求 $B=o(W)$。记 $D_0$ 为满足 (2) 左端条件且不同于 $\rho_0$ 的不同零点数。取
$$
 h=\frac1{10H},\qquad
 \sum_{j=0}^{D_0}r_j z^j=
    \prod_{\substack{\rho\ne\rho_0\\\beta>a,\ |\gamma|\le H}}
                  \frac{z-e^{h\rho}}{1+|e^{h\rho}|}.                  \tag{3}
$$
因此 $\sum|r_j|\le1$，所有格点 $u_j=u_0+jh$ 距 $u_0$ 都是 $o(\ell)$。当 $z=e^{h\rho_0}$，每个因子的模至少为 $c_{\rho_0}/H$。这是因为 $|h(\rho-\rho_0)|\le1/3$，在该圆盘 $|e^z-1|\gg |z|$，而固定 $\rho_0$ 到其他零点有严格正的距离。于是
$$
             \left|\sum_j r_j e^{jh\rho_0}\right|
                         \ge \exp(-C_{\rho_0,a} B).                   \tag{4}
$$
这里的常数允许依赖目标零点。任意两枚被消去的零点即使彼此十分接近，也不影响此下界。

固定 $C^\infty$ 截断 $\chi$，在 $[-d/2,d/2]$ 等于 1，在 $(-d,d)$ 外等于 0。置
$$
 \Phi_j(u)=\frac{\sqrt W}{\sqrt{2\pi}\ell}
             e^{-W(u-u_j)^2/(2\ell^2)},\qquad
 \Psi(u)=p(-D)\left(\chi\left(\frac{u-u_0}{\ell}\right)
                           \sum_j r_j\Phi_j(u)\right).
$$
$\Psi$ 支撑在 $I$ 内，可取其支撑严格包含于 $I$ 的内部。$L^1,L^2$ 范数至多 $O_p(H^C)$，由高斯求导、$\ell^{-1}\le H$ 和 (3) 得到。下文的 $C$ 可逐式增大。按双线性积分配对，不对 $\Psi$ 取共轭。分部积分消去 $\phi(e^u)$ 和常数，故 (1) 给
$$
            \left|\int_I f_N(u)\Psi(u)\,du\right|
                 \ll H^C\sqrt N\,(1+\Delta_N(f;V)).                  \tag{5}
$$

## 3. 抽取引理

令 $A_N(\rho)$ 为一组复数，考虑双向零点级数
$$
 S_N(u)=\sum_\rho \frac{m_\rho}{\rho} A_N(\rho)\,N^\rho e^{\rho u}.      \tag{6}
$$
设对 $R_\gamma=1+|\gamma|$ 一致有
$$
 \begin{aligned}
  |A_N(\rho)|&\ll 1+|\rho|\log N,\\
  \frac{N^\beta |A_N(\rho)|}{|\rho|}
          &\ll N^\Theta R_\gamma^{-1/2}
                      \min(1,\sqrt{N/R_\gamma}).
 \end{aligned}                                                       \tag{7}
$$
则 (6) 在每个紧区间按 $L^2$ 收敛。对固定 $a$ 与上述选择，
$$
 \boxed{\displaystyle
 \left|\int_I S_N\Psi\,du\right|
 \ge c_{\rho_0}|A_N(\rho_0)|\,N^{\beta_0}e^{-C_{\rho_0,a}B}
       - C (1+T)^C\left(N^a+N^\Theta e^{-c_d W}\right).}              \tag{8}
$$
其中 $c_d>0$ 可统一取定，独立于 $a,\rho_0$。若 $|A_N(\rho)|\ll1$ 对所有 $\rho$ 一致成立，可把整个误差换为
$$
                  C\left(H^C N^a+N^\Theta e^{-c_d W}\right),          \tag{9}
$$
允许减小 $c_d$。后一种情形只用 $W\to\infty$ 与 $B=o(W)$，即使 $W$ 小于 $\log T$ 也适用。

**证明。** 用非负光滑大函数覆盖任一长为 1 的窗 $[z,z+1]$，先对有限零点和展开平方。两次分部积分给差频核 $O((1+|\gamma-\gamma'|)^{-2})$，用单位高窗计重数 $O(\log(2+|\gamma|))$ 及 $2|ab|\le |a|^2+|b|^2$。所得 $L^2$ 范数平方至多
$$
 C e^{2\max(z,0)}
 \sum_{\rho}\frac{m_\rho N^{2\beta}|A_N(\rho)|^2}{|\rho|^2}
                      \log(2+|\gamma|).
$$
和可限制在原有限集。由 (7)，全和为 $O(N^{2\Theta}(1+T)^3)$，所以尾部趋零，且级数在整条实轴上局部有上述界。若 $A_N$ 一致有界，用 $|\rho|^{-2}$ 可去掉 $(1+T)^3$。

在积分中去掉 $\chi$ 并延至全轴。因为所有 $u_j$ 至少离截断区 $d\ell/4$，用上一段的窗估计以及高斯导数衰减，代价为
$O((1+T)^C N^\Theta e^{-c_dW})$，有界系数时取 $O(N^\Theta e^{-c_dW})$。具体地，过渡区及更远处可从导数中取出 $O(H^C e^{-d^2 W/128})$，余下用半个高斯与 $e^{\max(z,0)}$ 求和。因 $\log H=o(W)$，固定的 $H$ 幂均可用减半指数吸收。这些界与有限集无关，故可先在有限和上积分再取极限。

对每枚零点，全轴的积分因子恰为
$$
       p(\rho)\, e^{\rho u_0+\rho^2\ell^2/(2W)}
                  \sum_j r_j e^{jh\rho}.                             \tag{10}
$$
这由分部积分和实高斯的复指数矩得到。$|\gamma|>H$ 时，高斯模至多
$C e^{-W/4}e^{-\gamma^2\ell^2/(4W)}$。由 (7) 第一式和单位高窗计数，对这些尾项求和至多
$O((1+T)H^C N^\Theta e^{-W/4})$。系数一致有界时不用 $1+T$。而 $|\gamma|\le H,\ \beta\le a$ 的全部项至多 $O((1+T)H^C N^a)$，系数一致有界时同样可去 $1+T$。因 $B=o(W)$ 且 $W\le T$，一般情形下 $H$ 至多是 $T$ 的固定幂。两种情形中 $\beta\le a$ 的误差均为 $o(N^{\beta_0}e^{-C_{\rho_0,a}B})$。

剩余低频右侧零点除目标外都被 (3) 逐一精确消去。$p(\rho_0)\ne0$，因为所有非平凡零点均非实，$p$ 只有实根。对固定 $\rho_0$，其余指数因子的模一致有正下界。代入 (4) 即证 (8) 和 (9)。
