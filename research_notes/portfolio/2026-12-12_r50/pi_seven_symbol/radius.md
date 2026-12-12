# Wieferich 素数上的标量半径

沿用[齐次估计](growth.md)和[主文](README.md)。由 (1)、(2)，
$$
 \liminf_{k\to\infty}\nu(L_k)/k=(p-2)/(p-1).
$$
对相同半径的多圆盘，齐次部分的系数最低赋值即决定幂级数的收敛半径。故 $R(L)$ 为[式 (3)](README.md)所给的值。若 $q\not\equiv0\bmod p$，则 (2) 在 $x=0$ 仍有非零系数，标量结论也已成立。以下取 $q\equiv0\bmod p$。这时 $p\ne5,7$，因为 $q_5(2)=3,\ q_7(2)=9$。

## 1. 半步差分的交错乘积

对 $t\in\mathbf Z_p$，置 $V(t)=J(t)-J(t-1/2)$。则 $V(0)=0$ 且
$$
 V(t)+V(t-1/2)=l(t).
$$
从 $j=0$ 到 $p^s-1$ 交错相加，得
$$
 V(t)+V(t-p^s/2)
   =\sum_{j=0}^{p^s-1}(-1)^j l(t-j/2).
$$
在 $t=0$ 的 Taylor 展开中把常数项减掉再令 $s\to\infty$。因 $V$ 在 $p\mathbf Z_p$ 的同一分支解析，左端逐系数趋于 $2V(t)$。右边仅有 $p\nmid j$ 时的 $\log(1-2t/j)$ 留下。因此按形式幂级数逐系数有
$$
 R(t):=\exp V(t)=
 \lim_{s\to\infty}
 \prod_{\substack{1\le j<p^s\\p\nmid j}}
        (1-2t/j)^{(-1)^j/2}\in1+t\mathbf Z_p[[t]] .
\tag{14}
$$
指数与对数在这里作用于已去掉常数项的级数，固定次数只依赖有限个输入系数。每个二项式因子的指数属于 $\mathbf Z_p$，可用非负整数逼近，故其系数整。整体平方再取模 $p$，同一剩余类 $a$ 的整数指数沿 $a+ip,\ 0\le i<p^{s-1}$ 交错，和为 $(-1)^a$。于是
$$
 \overline{R}(t)^2=
 \prod_{a=1}^{p-1}(1-2t/a)^{(-1)^a}
        \quad\text{于 }\mathbf F_p[[t]] .
\tag{15}
$$
该有理函数在 $t=a/2$ 处零或极的阶为 $\pm1$。其七次幂在这些点的阶为 $\pm7$，故不可能是有理函数的平方。因此 $\overline R^7$ 在 $\mathbf F_p(t)$ 上有次数恰为二。

## 2. 变量放大后逐系数整

由[中心单位](growth.md)取 $x=0$，得到原点的形式恒等式
$$
 \Phi(t)^{-1}:=\phi(0,t/p)^{-1}
    = \exp\left(6\,\frac{\log(2^{p-1})}{p}\,t\right)R(t)^7 .
$$
因 $q\equiv0\bmod p$，指数里的一次系数至少有一位。其指数函数的 $t^j$ 系数在 $j\ge1$ 时赋值至少 $j-\nu(j!)\ge1$。由 (14)，$\Phi^{\pm1}\in\mathbf Z_p[[t]]$，且 $\overline\Phi^{-1}=\overline R^7$。于是 $[y^j]\phi(0,y)^{\pm1}$ 的赋值至少为 $j$。

先在 $x=0$ 使用[式 (7)](growth.md)，记 $h(y)=\phi(0,y)\ell(y)$。$[y^{j+7}]\mathcal D h$ 的赋值至少为 $j$，因为 $\phi(0,y)F(0,py)$ 的 $j+7$ 次部分至少有 $j+7$ 位，而 $w(0,y)$ 只有三次。此时 $z-1$ 为单位。用[齐次估计第 3 节](growth.md)的一变量版本，差分模每个 $p^d$ 都增加七次，故 $\nu([y^j]h)\ge j$。乘回 $\phi^{-1}$ 仍有 $\nu([y^j]\ell)\ge j$。这就证明 $\mathcal L(t)=\ell(t/p)$ 系数整。

## 3. 半径的反向界

把[式 (7)](growth.md) 的 $x$ 置零，$y=t/p$，得
$$
 z(t+p/2)^7\Phi(t+p)\mathcal L(t+p)
     -t^7\Phi(t)\mathcal L(t)
 =\Phi(t) F(0,t)-\chi p^3 w(0,t/p).
$$
左端平移后的级数定义良好，因为 $\Phi,\mathcal L$ 系数整，代入 $t+p$ 后每个系数的无限和都收敛。可先在 $t\in p\mathbf Z_p$ 读等式再取原点 Taylor 系数。模 $p$ 时平移无影响。因此
$$
 (z-1)t^7\overline{\mathcal L}(t)
       =\overline{F}(0,t)-168\chi\,t^3\overline R(t)^7 .
\tag{16}
$$
$\overline F(0,t)$ 是有理函数，$168$ 和 $z-1$ 均为单位。由 (15)，$\overline{\mathcal L}$ 的代数次数恰为二。其模 $p$ 展开特别不能是多项式，故 $\nu([y^j]\ell)=j$ 在无穷多个次数上成立。这给出 $R(\ell)=p$，完成[定理二](README.md)。
