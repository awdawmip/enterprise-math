# 奇数层投影与复圆盘上一致的二阶余项

**本篇使用的额外前提。** 采用[同轮 `rh_layers/all_orders.md` 的式 (7)、(8)](../../rh_layers/all_orders.md)在 $M=3,\ r=1/2$ 时的结论，尤其需要其余项在任意预先固定的复圆盘上成立。下文把所需前提完全写出，展示从它到奇层二阶式的推导。[实变量证明](real.md)对固定奇数 $j$ 无须这一前提。全部段落均为同轮知情作者研究。

## 1. 记号和输入

沿用[共同输入](../README.md)，$H=1+\log L,\ s=\log 2,\ z=L/60,\ R=\lfloor e^\xi\sqrt X\rfloor$。固定 $|\xi|\le C$，$t\in[1/2,2]$，令

$$
 Y=L+\log(tv),\quad B=\log R,\quad
 S_0(w)=\frac{\sin\pi w}{\pi},\qquad
 I(Y,B)=\mathscr C(w,B/Y).
$$

$\mathscr C$ 是[前驱整生成函数](https://github.com/awdawmip/enterprise-math/blob/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/generating/COMPLETE_LAYER_GENERATING_FUNCTION.md)，其 $r$ 导数为 $S_0(w)\exp(w\log((1-r)/r))$，且 $\mathscr C(w,1/2)-\mathscr C(-w,1/2)=w$。对 $x=Xt$，写
$$
 \mathcal T(w)=\frac1x\sum_{(n,W)=1} w^{\nu(n)} L_R(n)\Omega_x(n).
$$

额外前提给出，任意固定 $Q>1$，一致于 $|w|\le Q$，

$$
 \mathcal T(w)=
 \int_1^4\Omega_1(v)
 \left(I+H_{01}\partial_B I
 +H_{11}\partial_Y\partial_B I+H_{02}\partial_B^2 I\right)dv
 +O_Q(H^3/L^3).
\tag{1}
$$

各偏导保持另一个变量不动，$H_{ij}=[S^i U^j]\mathcal H(S,U)$，$H_{i0}=0$ 对 $i>0$，$H_{ij}\ll_Q H^{i+j}$。用 $Z_0(v)=v\zeta(1+v)$，$f_p(v)=\log(1-p^{-1-v})$。将同轮输入的 $p\le z$ 因子显式分离，记
$$
\begin{aligned}
 g(v)&=\log Z_0(v)+\sum_{p\le z}
       \left[\log(1+p^{-v}/(p-1))+f_p(v)\right],\\
 b(v)&=\log Z_0(v)+\sum_{p\le z} f_p(v),\\
 \log\mathcal H(S,U)&=g(U)+w(b(S)-b(S+U))+\mathcal R(S,U).
\end{aligned}
$$
这里对数取原点附近的解析支，$g(0)=0,\ \mathcal R(S,0)=0$。对 $p>z$，输入的局部因子在 $|S|,|U|\le1/24$ 上为 $1+O_Q(p^{-7/4})$，故大素数的对数尾 $\mathcal R$ 在原点的固定阶偏导均为 $O_Q(z^{-3/4})$，由 Cauchy 界即可。第一阶偶投影需要更高精度，下一节单独计算。

## 2. Euler 因子中能保留的项

记 $g_i=g^{(i)}(0),\ b_i=b^{(i)}(0)$，令 $\rho=e^{-c\sqrt{\log z}}$，$c>0$ 可减小。由定义和普通素数定理，

$$
 g_1=\gamma+\sum_{p\le z}\frac{\log p}{p(p-1)}=c_S+O(1/z),
 \qquad
 b_1=\gamma+\sum_{p\le z}\frac{\log p}{p-1}=\log z+O(\rho).
\tag{2}
$$

为核对第二个常数，$\sum_{n\le y}\Lambda(n)=y+O(y e^{-c\sqrt{\log y}})$ 由 $\vartheta$ 界及素数幂的计数得到。部分求和给 $\sum_{n\le y}\Lambda(n)/n=\log y+C+O(e^{-c'\sqrt{\log y}})$。以 $\epsilon y^{-1-\epsilon}$ 在 $[1,\infty)$ 上积分，左边为 $-\zeta'(1+\epsilon)/\zeta(1+\epsilon)=1/\epsilon-\gamma+O(\epsilon)$，故 $C=-\gamma$。把素数幂端点换成 $p\le z$ 且幂次无限，只增加 $O((\log z)/\sqrt z)$，可按 $p\le\sqrt z$ 与 $p>\sqrt z$ 分开求几何尾。

记 $[A]_{\mathrm e}=(A(w)+A(-w))/2,\ [A]_{\mathrm o}=(A(w)-A(-w))/2$。由输入的一次项
$$
 H_{01}=g_1-w b_1+
 \sum_{p>z}\frac{(1-w)^2\log p}{(p-1)(p-w)} .
$$
这里 $w=0$ 时恰为 $c_S$。大素数尾的一阶及以上偶次项由 $(1-w)^2/(p-w)$ 在 $w=0$ 展开。二次系数为 $\sum_{p>z}(p-1)\log p/p^3=(1+O(\rho))/z$。三次及以上合计 $O_Q(\sum_{p>z}\log p/p^3)=O_Q(z^{-2})$。于是
$$
 [H_{01}]_{\mathrm e}=c_S+w^2/z+O_Q(\rho/z),\qquad
 [H_{01}]_{\mathrm o}=-w\log z+O_Q(\rho).
\tag{3}
$$

二次导数只需 $o(1)$ 的绝对精度。用 $\mathcal H(S,0)=1$ 和 $\log\mathcal H$ 的表达式，
$$
 H_{11}=-w b_2+O_Q(z^{-3/4}),\qquad
 2H_{02}=g_2-w b_2+(g_1-w b_1)^2+O_Q(H z^{-3/4}).
$$
因此 $b_2$ 的两个二次贡献相消，得到
$$
 \left[(2w-1)H_{11}-4w H_{02}\right]_{\mathrm e}
 =4w^2g_1 b_1+O_Q(H z^{-3/4})
 =4w^2 c_S\log z+O_Q(\rho).
\tag{4}
$$
在 (3) 中只支付 $o(1)$ 将丢掉 $1/z$ 项。在 (4) 中仅保留 $H_{01}$ 也会丢掉 $c_S\log z$ 的贡献。

## 3. 微分和奇数次投影

令 $\lambda=\xi-\tfrac12\log(tv)$。$B/Y=1/2+\lambda/Y+O_C(X^{-1/2}/Y)$。对 (1) 在 $1/2$ 展开，取整误差可并入 $O_Q(H^3/L^3)$。括号内的函数等于
$$
\begin{aligned}
 \mathscr C(w,1/2)
 &+\frac{S_0(w)}Y(\lambda+H_{01})\\
 &+\frac{S_0(w)}{Y^2}
 \left[-2w\lambda^2-4w\lambda H_{01}
              +(2w-1)H_{11}-4wH_{02}\right]
 +O_Q(H^3/L^3).
\end{aligned}
$$
特别地，$\partial_Y\partial_B I=(-D-r\partial_r D)/Y^2$，其中 $r=B/Y,\ D=\partial_r\mathscr C$，故有 $(2w-1)H_{11}$。$S_0$ 为奇函数，所以两行中只需取其乘数的偶部。由 (3)、(4)，奇部为
$$
 \frac w2+
 S_0(w)\left[
 \frac{k_\xi(tv)}Y+\frac{w^2}{zY}
 +\frac{4w^2\log z\, k_\xi(tv)}{Y^2}
 \right]+O_Q(\rho/L^2),
\tag{5}
$$
其中 $k_\xi(u)=c_S+\xi-\tfrac12\log u$。此时 $H^3/L^3$、$\rho/(zL)$ 和 $\rho/L^2$ 均在声明的余项之内。

用 $m=\tfrac52s-1,\ \sigma^2=1-23s^2/12$，定义
$$
 h_\xi(t)=\log t+m-2(c_S+\xi),\qquad
 Q_\xi(t)=h_\xi(t)(\log t+m)+\sigma^2 .
$$
沿用[二阶核矩](../prime_cross/README.md)，积分 (5) 即得
$$
 \boxed{
 [\mathcal T(w)]_{\mathrm o}
 =s w+s S_0(w)
 \left[-\frac{h_\xi}{L}+
 \frac{Q_\xi+w^2(120-4\log z\,h_\xi)}{L^2}\right]
 +O_Q(\rho/L^2).}
\tag{6}
$$

该余项是复圆盘上的一致界，各函数对 $w$ 解析。在半径 $Q$ 的圆周取系数，对于所有奇数 $j\ge3$ 有
$$
 \frac{A_j(Xt)}{Xt}
 =-s d_j h_\xi/L
 +\frac{s}{L^2}\{d_j Q_\xi+d_{j-2}(120-4\log z\,h_\xi)\}
 +O_Q(Q^{-j}\rho/L^2).
\tag{7}
$$
$w$ 的一次项则是未扣除 $\sum_p\log p\,\Omega_x(p)$ 的普通素数源。对应的 $s$ 项正说明不能先把该源与 $P$ 混同。

对偶数次只需一阶。由 (1) 和 (3)，对于所有偶数 $j\ge2$，
$$
 \frac{A_j(Xt)}{Xt}
 =2s c_j(1/2)-2s\,d_{j-1}\frac{\log z}{L}
 +O_Q(Q^{-j}\rho/L).
\tag{8}
$$
这里 $H^2/L^2\ll\rho/L$。特别重要的是第二项为常数方向，配对时必须保留首行的 $A_3$ 二阶式。

## 4. 逐层误差和闭整数费用

对任意固定 $Q>1$，把实际系数的加权绝对质量按 $X/2<n<8X$ 求和。由完全积性记号 $Q^{\nu(n)}$ 和 $(n,W)=1$，
$$
\begin{aligned}
 \sum_{(n,W)=1,\ n<8X}Q^{\nu(n)}|L_R(n)|
 &\le\sum_{\substack{d\le R\\(d,W)=1}}Q^{\nu(d)}|\lambda_d|
   \sum_{\substack{m<8X/d\\(m,W)=1}} Q^{\nu(m)}\\
 &\ll_Q X L^{C_Q} \sum_{\substack{d\le R\\(d,W)=1}}
          Q^{\nu(d)}|\lambda_d|/d
 \ll_Q X L^{C'_Q}.
\end{aligned}
$$
内和由 $8X d^{-1}\prod_{z<p<8X}(1-Q/p)^{-1}$ 控制，外和由 $h_R\prod_{z<p\le R}(1+Q/(p-1))$ 控制。两乘积均为固定次对数幂，因为 $z$ 最终超过 $2Q$。故每层实际绝对质量 $\ll_Q Q^{-j} X L^{C'_Q}$。按[上级费率 $73/4$](../README.md)支付与普通素数组的 Bernoulli 转移，乘 $2L^2/X$ 后的费用 $\ll_Q Q^{-j}L^{C'_Q+2}/X^2$，远小于 $Q^{-j}\rho$。不加权的任意子集对及其能量沿用上级 $O(L^4/X)$ 费用即可。
