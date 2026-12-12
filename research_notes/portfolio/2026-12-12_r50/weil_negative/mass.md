# 四次卷积与一个小于万分之一的无条件权重

从[主文](README.md)的 $\eta$ 出发，写
$$
 a(z)=\int_0^1 e^{-(7/2+z)v}dv
 =\frac{1-e^{-(7/2+z)}}{7/2+z} .
$$
在分母为零处补值 1。$\eta,g,h$ 的双边 Laplace 变换依次是 $a,a^2,a^4$。具体地，
$$
 g(v)=e^{-7v/2}\max(0,\min(v,2-v)),\qquad
 h(v)=\frac{e^{-7v/2}}6\sum_{j=0}^4(-1)^j\binom4j (v-j)_+^3 .
$$
后一式由四个 $[0,1]$ 示性函数卷积的容斥式得到。四重和至多为 $v$ 的体积按四个坐标是否超过 1 容斥，再对 $v$ 求导即可。$g$ 在两端为零且属于 $H^1$，$h$ 支撑在 $[0,4]$ 且为 $C^2$ 函数。

## 1. 用对数导数之差估计四次权重

对非平凡零点 $\rho$ 写 $\alpha_\rho=\rho-1/2$。无条件有
$$
 \boxed{\displaystyle \sum_\rho |a(\alpha_\rho)|^4<10^{-4}.} \tag{1}
$$
使用 $\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)/2$ 的 Hadamard 乘积及函数方程，参见[已有的乘积计算](../weil/README.md)。在 $s=1,2$ 取
$$
 C_s=\frac1{s-1/2}\frac{\xi'}{\xi}(s)
 =\sum_\rho\frac1{s(s-1)+\rho(1-\rho)} .
$$
此式由 $s$ 和 $1-s$ 处的对数导数作差得到，级数绝对收敛。

若 $\rho=\beta+i\gamma$，写 $\rho(1-\rho)=x+iy$，则
$x=\gamma^2+\beta(1-\beta)>0,\ y^2\le\gamma^2\le x$。因此
$$
 \Re\left(\frac1{x+iy}-\frac1{x+2+iy}\right)
 =\frac{2(x(x+2)-y^2)}{(x^2+y^2)((x+2)^2+y^2)}
 \ge \frac{2}{(x+2)(x+3)} .
$$
这里用到 $(x+2)^2+y^2\le(x+2)(x+3)$。另一方面，
$$
 |a(\alpha_\rho)|^4
 \le\frac{(1+e^{-3})^4}{((3+\beta)^2+\gamma^2)^2}
 \le\frac{(21/20)^4}{(x+3)^2}.
$$
所以 (1) 的左端至多为 $(21/20)^4(C_1-C_2)/2$。此估计没有假设 $\beta=1/2$。

## 2. 有理包围

记 $D(s)=\sum_{j\ge1}(-1)^{j-1}j^{-s}$，于是 $\zeta(s)=D(s)/(1-2^{1-s})$。将 $\zeta'/\zeta$ 在 1 的 Laurent 展开和在 2 的取值代入，
$$
 \begin{aligned}
 C_1&=2+\gamma_{\rm E}-\log(4\pi),\\
 C_2&=1-\tfrac13\log\pi-\tfrac13\gamma_{\rm E}
           +\tfrac23(D'(2)/D(2)-\log 2),\\
 C_1-C_2&=1+\tfrac43\gamma_{\rm E}-\tfrac43\log 2
                  -\tfrac23\log\pi-\tfrac23 D'(2)/D(2).
 \end{aligned}
$$
这里用了 $\psi(1/2)=-\gamma_{\rm E}-2\log2$ 和 $\psi(1)=-\gamma_{\rm E}$。

[复算程序](verify.py)用以下三项包围。

1. 取 $n=1024$，用 $\gamma_{\rm E}\le\sum_{j\le n}1/j-\log n-1/(2(n+1))$。因为
$$
 \log(1+1/j)-1/(j+1)=\int_0^1\frac{1-u}{(j+u)(j+1)}du
 \ge\frac1{2(j+1)^2},
$$
对 $j\ge n$ 求和并与积分比较即可。
2. $D(2)$ 及 $D'(2)$ 分别取至第 2049 项。前者以正项结束，给上界。后者从 $j=2$ 开始以正项起，至第 2049 项是负项，且 $\log j/j^2$ 从 2 起递减，给下界。程序另验下界为正。
3. 由 Machin 恒等式 $\pi=16\arctan(1/5)-4\arctan(1/239)$，前一反正切用六项交错和作下界，后一用首项作上界，得 $\pi>3.14159$。对数沿用[此前的有理包围](../weil/verify.py)，各个和按 $10^{-24}$ 的单位向外取整。

由[复算结果](checked.json)，
$$
 C_1-C_2\le0.000149103513,\qquad
 \sum_\rho |a(\alpha_\rho)|^4\le0.000090618126,
$$
从而 (1) 成立。没有使用零点样本。
