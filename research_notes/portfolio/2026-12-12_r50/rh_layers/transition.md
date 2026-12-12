# 完整因子层的第一次相位变化

前面的[阶乘界](tail.md)在较短的层数范围内把算术层同极限层比较。现在将层数推到
$$
 J_0=\sqrt{L/\ell},\qquad L=\log X,\quad\ell=\log L .
$$
在这个尺度上，轮积的一阶校正已经不能当作小误差。它同高阶项合成一个可计算的复指数。

沿用[原始对象](all_orders.md)及[指数余项 (1)](exponential.md)。固定 $D_0>0$，令 $2\le j\le D_0J_0$。仍允许 $r\in[\delta,1-\delta]$ 和有界 $\xi$ 随 $X$ 变化，所有估计对 $t\in[1/2,2]$ 一致。写
$$
 \lambda=\log((1-r)/r),\quad A=\lambda+i\pi=\tau e^{i\theta},\quad
 R_0=r(1-r),\quad b=\gamma+\sum_{p\le z}\frac{\log p}{p-1},\quad
 \kappa=\frac b{R_0L},\qquad m_0=2\log2.
$$
[素数定理与部分求和](../rh_critical/odd_second/analytic.md)给出 $b=\log z+o(1)$。

**定理。** 对上述范围内的增长层，
$$
 \boxed{\displaystyle
 \frac{A_j(Xt)}{Xt}=
 -\frac{m_0 R_0 \tau^{j+1}}{\pi(j+1)!}
 \left\{\operatorname{Im}
 \left(e^{i(j+1)\theta}\exp\!\left(\frac{\kappa j^2}{A^2}\right)\right)
 +O_{\delta,C_0,D_0}(1/j)\right\}.} \tag{1}
$$
误差在括号内按**绝对值**计。若 $r$ 固定，$j/J_0\to a>0$，则新因子趋于 $\exp(a^2/(R_0 A^2))$。模长的变化由 $\cos(2\theta)$ 决定，附加角由 $-\sin(2\theta)$ 决定。在临界 $r=1/2$，偶数层有
$$
 \frac{A_j(Xt)}{m_0 Xt\,c_j(1/2)}\longrightarrow e^{-4a^2/\pi^2}.
 \tag{2}
$$
临界奇数层需要另保留下一阶。特别地，即使取首个不消失的偶数层，在这一增长尺度上也不能继续使用无校正的相对等价式。

## 1. 只在显式和上放大标记圆

为避免对随层变化的算术级数移线，以下估计的是 $G_M$，其中 $M=\lfloor L^{11/20}\rfloor$。固定任意 $D_1>0$，取
$1\le q\le D_1J_0$ 和 $|w|\le q$。下文常数允许依赖这些固定界。令
$$
 H^*(S,U)=e^{bwU}H(S,U)=\sum H^*_{ij}(w)S^i U^j .
$$
在 $|S|,|U|\le c/(\sqrt q\,\ell)$ 上有
$$
 |H^*|\ll1,\qquad |H^*_{ij}|\ll(C\sqrt q\,\ell)^{i+j},
 \quad H^*_{00}=1,\quad H^*_{i0}=0\ (i>0),\quad
 |H^*_{01}|\ll1. \tag{3}
$$

为证明这些估计，将[原 Euler 积](all_orders.md)中 $p\le z$ 的标记因子连同去极点的 $Z$ 因子写成
$$
 \exp\{w(f(S)-f(S+U)+bU)\},\qquad
 f(v)=\log Z(v)+\sum_{p\le z}\log(1-p^{-1-v}).
$$
这里 $f'(0)=b$，且 $|v|\le 2c/\ell$ 上
$\sup|f''(v)|\ll1+\sum_{p\le z}(\log p)^2/p\ll\ell^2$。于是指数至多为常数。无标记部分 $Z(U)$ 和
$(1+p^{-U}/(p-1))(1-p^{-1-U})$ 的乘积也一致有界。
$p>z$ 的对数尾在稍大的 $|S|,|U|\le c/\ell$ 上为 $O(q^2/z)$，见[尾项第 2 节](tail.md)的一阶消去。此处 $q^2/z=O(1/\ell)$。由 Cauchy 界得一般系数估计。再由 $H(S,0)=1$ 和
$$
 H^*_{01}=\gamma+\sum_{p\le z}\frac{\log p}{p(p-1)}
 +\sum_{p>z}\frac{(1-w)^2\log p}{(p-1)(p-w)}
 \tag{4}
$$
得 (3) 的其余结论，最后一项为 $O(q^2/z)$。

## 2. 移动截断变量的解析值

记 $Y=L+\log(tv),\ B=\log R$ 和 $B_*=B-bw$。$B_*$ 只是显式项中的复变量，实际求和上限仍为原整数 $R$。以下两个多项式微分表达式的差为 $O(e^{-c M\ell})$，
$$
 \sum_{i+j<M}H_{ij}\partial_Y^i\partial_B^j I(Y,B),
 \qquad
 \sum_{i+j<M}H^*_{ij}\partial_Y^i\partial_B^j I(Y,B_*).
 \tag{5}
$$
右侧导数先取后代，$I(Y,B)=\mathscr C(w,B/Y)$。在实基点附近半径 $c_\delta L$ 的双圆盘内，$I$ 有解析延拓且有界于 $e^{Cq}$。实基点用[线段公式](tail.md)的阶乘界，偏离实点时沿短线段积分 $D=\partial_r\mathscr C$ 即可。

在右式中将 $B_*$ 处的导数向 $B$ 展开，添 $l$ 次导数便多出 $(-bw)^l/l!$。按 $i+j+l<M$ 截断时由卷积精确得到左式。令 $m=i+j$。在上述固定比例圆盘上用 Cauchy 界，将 $(j+l)!/l!\le j!\,2^{j+l}$ 代入，余下每项的模至多
$$
 C e^{C q}
 \left(\frac{CM\sqrt q\,\ell}L\right)^m
 \left(\frac{C q\ell}L\right)^l .
$$
两底数都小于 $L^{-1/7}$，足够大 $L$ 上一致。对 $m<M,\ m+l\ge M$ 求和即证 (5)。

## 3. 保持相位的导数界

令 $\mathcal E(w)=\exp(\lambda\Re w+\pi|\Im w|)$。对 $m=i+j\ge1,\ j\ge1$，有
$$
 |\partial_Y^i\partial_B^j I(Y,B_*)|
 \le \frac{C^m(q+m)^{m-1}}{L^m}\,\mathcal E(w). \tag{6}
$$
先写 $\partial_B I=D(w,B_*/Y)/Y$。在 $(Y,B_*)$ 周围半径 $c_\delta mL/(q+m)$ 的双圆盘内，$\log((1-u)/u)$ 在 $u=B'/Y'$ 处比 $\lambda$ 相差至多
$C(q\ell/L+m/(q+m))$。故 $D$ 至多 $e^{C(m+1)}\mathcal E(w)$，用到了 $q^2\ell/L=O(1)$。对余下 $m-1$ 阶用 Cauchy 界，阶乘被 $m^{m-1}$ 吸收，得到 (6)。

联合 (3)、(6)，总次数 $m\ge2$ 的所有项之和为
$$
 O\!\left(\mathcal E(w)\,\frac{q^2\ell^2}{L^2}\right).
$$
确切地，次数 $m$ 的上界可取 $(C\sqrt q\,\ell)^m(q+m)^{m-1}\mathcal E(w)/L^m$，其中项数已吸入 $C^m$。相邻上界比至多 $C'\sqrt q\,\ell(q+m+1)/L=o(1)$，故由首项控制。总次数一的项至多 $C\mathcal E(w)/L$。

对零阶项，把 $B_*/Y$ 换成 $r-bw/L$ 的代价为 $O(\mathcal E(w)/L)$。沿线段 $u=r-h,\ 0\le h/(bw/L)\le1$，有
$$
 \log((1-u)/u)=\lambda+h/R_0+O(|h|^2).
$$
一次项的指数保持有界，二次误差乘 $w$ 后为 $O(q^3\ell^2/L^2)=o(1)$。沿该线段积分，并积掉 $v$，得到
$$
 G_M(w)=m_0\left\{\mathscr C(w,r)
       -R_0\,\frac{D(w,r)}{w}(e^{\kappa w^2}-1)\right\}
 +O\left(\mathcal E(w)
       \left\{\frac1L+\frac{q^2\ell^2}{L^2}
                      +\frac{q^4\ell^3}{L^3}\right\}\right). \tag{7}
$$
原点处取解析值。式 (5) 的误差可吸收，因为 $\mathcal E(w)\ge e^{-Cq}$。在所选尺度上括号为 $O(q^{-2})$。

## 4. 取系数并控制整条尾

在 $|w|=q$ 上，$\mathcal E$ 的角平均至多 $C e^{\tau q}/\sqrt q$。事实上它由两个半圆上形如 $\exp(\tau q\cos(u-u_0))$ 的函数拼成。用 $1-\cos v\gg v^2$ 于 $[-\pi,\pi]$ 即得。取 $q=j/\tau$，有界的最小几项可单独吸入常数。由 Cauchy 和 Stirling，
$$
 q^{-j}e^{\tau q}/\sqrt q\asymp \tau^j/j!.
$$
故 (7) 余项 $j$ 次系数至多 $O(\tau^{j+1}/((j+1)!\,j))$。[指数余项 (1)](exponential.md)在固定圆上给出的误差更小，因为 $j\log(2+j)=O(\sqrt{L\ell})$。

$\mathscr C$ 的系数由[前文 (3)](tail.md)给出，把 $j!(j-1)$ 换成 $(j+1)!$ 只改括号内 $O(1/j)$。又 $D(w,r)$ 的 $n$ 次系数为 $\operatorname{Im}(A^n)/(\pi n!)$。合并 (7) 的两个显式项，所需相位乘子为
$$
 \sum_{0\le 2l\le j+1}
 \frac{\kappa^l}{l! A^{2l}}\frac{(j+1)!}{(j+1-2l)!}
 =\exp(\kappa j^2/A^2)+O(1/j).
$$
因 $|\kappa j^2/A^2|\ll1$，只须将阶乘比除以 $j^{2l}$。其因子为 $1+1/j,1,1-1/j,\ldots$，乘积与 1 的差至多 $C l^2/j$。把截去的乘积视作零仍满足此界。绝对求和即得 (1)。

**绝对真尾。** 若 $J\to\infty,\ J\le D_0J_0$，则
$$
 \frac{\tau^{J+3}}{(J+3)!}
 \ll \sum_{j>J}\frac{|A_j(Xt)|}{Xt}
 \ll\frac{\tau^{J+2}}{(J+2)!}. \tag{8}
$$
下界用 $J+1,J+2$ 两项。附加复指数的模一致离零，相邻附加角只差 $O(1/J)$，而 $\sin\theta=\pi/\tau$ 一致离零。因此至少一项的正弦模有正常数下界。上界先对 $\mathscr C$ 用原阶乘界，再对 $G_M-m_0\mathscr C$ 用 (7) 的 $O(\mathcal E(w)/q)$ 界，在同一圆 $q=(J+1)/\tau$ 上一次控制全部后续系数，公比 $1/q$。最后加固定圆上的指数余项。这里各层均先完成内部实际求和再取绝对值。

特别地，任意固定 $a>0,\ J=\lfloor a\sqrt{L/\ell}\rfloor$ 给出
$$
 \sum_{j>J}\frac{|A_j(Xt)|}{Xt}
 =\exp\big(-(a/2+o(1))\sqrt{L\ell}\big).
$$
这个精度适用于完整有符号层的绝对质量。它没有断言尾内再次相消后的逐窗下界。
