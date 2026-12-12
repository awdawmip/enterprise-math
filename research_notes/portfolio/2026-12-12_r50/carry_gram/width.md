# 宽度至少 1/10 的非对角和

沿用[逐点恒等式](identities.md)。中心观察 $J(n)$ 的实际能量与对数权转移后的 $Y(n)$ 只差 (3) 的低阶量。这里对后者的非对角项给出带数值余量的过线标准。

## 1. 等价命题

对整数 $N\ge1$、实数 $h>0$ 定义
$$
 T_h(N)=\sum_{N\le n<Ne^h}\frac{Y(n)^2}{n^2},\qquad
 X_h(N)=\sum_{N\le n<Ne^h}\frac{X(n)}{n^2}.
$$
**定理。** 下列三项等价。

* RH 成立。
* 对所有充分大的整数 $k$，$X_L(2^k)\le0$，其中 $L=\log 2$。
* 对所有充分大的整数 $N$，同时对所有 $h\ge 1/10$ 有 $X_h(N)<-h$，且 $X_L(N)<-4$。

更定量地，RH 蕴含一致于一切 $h>0$ 的界
$$
 \begin{aligned}
 T_h(N)&\le \frac{14}{25}+\frac7{10}h+O(N^{-1/2}\log(2N)),\\
 X_h(N)&\le \frac{14}{25}-\left(D_*-\frac7{10}\right)h
                        +O(N^{-1/7}\log^4(2N)).                       \tag{7}
 \end{aligned}
$$
误差的绝对常数与 $h$ 无关。因 $D_*>73/10$，在 $h=1/10$ 与 $h=L$ 处都有严格余量。

若第二项成立，由[式 (2)](identities.md)，$T_L(2^k)$ 一致有界。分块 Cauchy 不等式给 $\mathcal Y(s)$ 的积分在 $\Re s>1/2$ 绝对收敛，与[式 (4)](identities.md)的极点比较即得 RH。第三项显然推出第二项。以下在 RH 下证明 (7)。

## 2. 零点的正核上界

记 $\rho=1/2+i\gamma$，始终在不同零点上求和，重数 $m_\rho$ 明列。定义
$$
 K_a(t)=\sum_\rho \frac{m_\rho a}{a^2+(t-\gamma)^2}
       =\Re\frac{\xi'}{\xi}(1/2+a+it)\quad(a>0),\qquad
 S=\sum_\rho\frac{m_\rho}{|\rho|^2}<0.048.
$$
第一式是标准完备函数
$\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)/2$ 的 Hadamard 乘积，在 $1/2$ 两边对称配对后对数求导得到。第二式用 $S=2+\gamma_E-\log(4\pi)$，见[前稿式 (4)](../rh_carry/laguerre.md)。此处用到了 RH。由[低段证书](../rh_carry/phase.md)知 $|\gamma|>14$。

在 $a=5/2$ 处，对 $|t|\ge14$，
$$
 K_{5/2}(t)
 \le \frac12\log\frac{|t|}{2\pi}+\frac{27}{100}.                  \tag{8}
$$
确实，令 $s=3+it$。来自 $1/s+1/(s-1)$ 的实部至多 $5/t^2$。对 $\Re z>0$，由 Euler 求和有
$$
 \left|\frac{\Gamma'}{\Gamma}(z)-\log z+\frac1{2z}\right|
   \le\frac12\int_0^\infty |z+v|^{-2}dv\le\frac{\pi}{4|\Im z|}.
$$
最后一式用于 $\Im z\ne0$。这可把 $\sum_{n=0}^{M-1}1/(z+n)$ 写成积分、半端点与锯齿余项后令 $M\to\infty$。在 $z=s/2$ 取实部，主对数的误差至多 $9/(4t^2)$，这里已乘对数导数上的 $1/2$。再用
$|\zeta'(s)/\zeta(s)|\le-\zeta'(3)/\zeta(3)<17/100$，
总误差小于 $5/196+9/(4\cdot196)+\pi/56+17/100<27/100$。最后的 $\zeta$ 常数可对分母取前 64 项，对分子的尾用 $\int_{64}^\infty x^{-3}\log x\,dx$，由[程序](check.py)核验。

为处理剩余的对数，取 $C=12$。对 $u\ge C$，
$$
 K_u(0)\le\frac12\log\frac{u}{2\pi}+\frac{12}{5u}.
$$
在实轴 $\Gamma'/\Gamma(z)\le\log z$，可由 Gamma 密度上的 Jensen 不等式得到。又 $\zeta'/\zeta(u+1/2)<0$，$2/(u-1/2)+1/(4u)<12/(5u)$，故有该界。现在用
$$
 \log\frac{|\gamma|}{C}
 \le\int_C^\infty\frac{\gamma^2\,du}{u(u^2+\gamma^2)}
     =\tfrac12\log(1+\gamma^2/C^2).
$$
乘 $m_\rho/|\rho|^2$ 求和并用 $\gamma^2/|\rho|^2\le1$ 得到
$$
 \sum_\rho\frac{m_\rho}{|\rho|^2}\log\frac{|\gamma|}{C}
 \le \int_C^\infty K_u(0)\frac{du}{u^2}
 \le \frac{\log(C/(2\pi))+1}{2C}+\frac{6}{5C^2}.
$$
合并 (8)，用 $\sqrt2+b<2.03$、$\log(C/(2\pi))<0.65$，即得
$$
 \boxed{\displaystyle
 \mathcal B=\sum_\rho \frac{m_\rho |2^\rho-b|^2}{|\rho|^2} K_{5/2}(\gamma)
 < (2.03)^2\left(0.048(0.27+0.325)+\frac{1.65}{48}
                                  +\frac{3}{5\cdot12^2}\right)<0.28.}   \tag{9}
$$

## 3. 在任意长度上保留真实核

设 $I$ 为任意长度 $h$ 的实区间，$s_0$ 为其中点。以
$\Phi(s)=\exp(-a\,\operatorname{dist}(s,I))$ 覆盖 $1_I$。它的 Fourier 变换为
$$
 \int_{\mathbb R}\Phi(s)e^{-ivs}\,ds
  =e^{-ivs_0}\frac{2a}{a^2+v^2}
       \left(\cos(vh/2)+\frac av\sin(vh/2)\right).
$$
在 $v=0$ 按连续值取。故其模至多 $2(1+ah/2)a/(a^2+v^2)$。取 $a=5/2$，写
$$
 Q(s)=\sum_\rho m_\rho B_\rho e^{i\gamma s},
 \qquad B_\rho=\frac{2^\rho-b}{\rho}.
$$
先截到有限高度后展开平方。对每一对使用
$|B_\rho B_{\rho'}|\le(|B_\rho|^2+|B_{\rho'}|^2)/2$，按重数求和，再由[式 (6) 的局部收敛](identities.md)取极限，得
$$
 \int_I|Q(s)|^2ds
   \le 2(1+5h/4)\mathcal B
   \le \frac{14}{25}+\frac7{10}h.                           \tag{10}
$$
特别地 $\mathcal B$ 已包括同高度重零的全部平方项，没有用零间距下界。

对 $y(s)$ 用[式 (6)](identities.md)，在 RH 下 $y-Q=O((1+s)e^{-s/2})$ 几乎处处成立。将 $[\log N,\infty)$ 分成单位窗，用 (10) 与 Cauchy 不等式，任意子区间上的两个平方积分之差都是 $O(N^{-1/2}\log(2N))$。对
$I=[\log N,\log\lceil Ne^h\rceil)$，
$\int_I y^2=T_h(N)$ 精确成立，区间长度为 $h+O(N^{-1})$。由此得到 (7) 第一式。再按[式 (2)](identities.md)求和，误差从 $N$ 到无穷绝对可和，给出第二式。
