# 附近已有窄带信息时的计数界

本页由[局部插值](interpolation.md)的必要条件推出[主文 (3)](README.md)。写 $\rho=\beta+i\gamma$，给定实数 $T$ 和 $D\ge\log(11+|T|)$，设 $B=3+D/2$。

## 1. 覆盖所有零点的权重

不需要任何有限高度假设，有
$$
 \sum_\rho \frac1{4+(\gamma-T)^2}\le B,\qquad
 \#\{\rho:|\gamma-T|\le8\}\le9B . \tag{1}
$$
两式均计重数。取 $s=2+it$，由 $\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)/2$ 的 Hadamard 乘积，
$$
 \sum_\rho\frac{2-\beta}{(2-\beta)^2+(t-\gamma)^2}
 =\Re\frac{\xi'}{\xi}(s)
 \le 3+\tfrac12\log(1+|t|).
$$
其中等号可由对数导数在 $s$ 和 $1-\bar s$ 相减再取实部得出。两点相减消去常数项，函数方程和 $\rho\mapsto1-\bar\rho$ 的配对分别使两边都得到所列各式的两倍。对上界，$1/s,1/(s-1)$ 的实部之和至多 $3/2$，而
$$
 |\zeta'/\zeta(s)|\le\sum_{n\ge2}(\log n)n^{-2}
 \le(\log 2)/4+(1+\log2)/2<1.1 .
$$
又
$$
 \Re\psi(1+iy)=-\gamma_{\rm E}
 +\sum_{n\ge1}\frac{y^2}{n(n^2+y^2)}
 \le 1+\tfrac12\log(1+y^2)
 \le 1+\log(1+|y|).
$$
这里把递减函数的和用首项及从 1 开始的积分控制。再用 $\log\pi>1$ 即可。$\xi$ 的积分及乘积公式亦见 [Montgomery–Vaughan, Multiplicative Number Theory I](https://doi.org/10.1017/CBO9780511618314)。

取 $t=T$，$1<2-\beta<2$ 给 (1) 第一式。再将同一对数导数在 $[T-10,T+10]$ 上积分。每个 $|\gamma-T|\le8$ 的零点贡献至少
$$
 \arctan(2/2)+\arctan(18/2)
 \ge3\pi/4-1/9>20/9,
$$
因为在 $2-\beta\le2$ 时反正切之和最小的情形是分母取 2 且纵坐标在所论区间的一个边缘，后一点由反正切在正半轴的凹性得到。被积函数至多 $B$，证成第二式。

## 2. 宽度 $u$ 处的计数

设 $D\ge8$，$b=\log D$，
$$
 \Delta=\max_{|\gamma-T|\le D^2}|\beta-1/2|,\qquad
 N_T(u)=\#\{\rho:|\gamma-T|\le u\}.
$$
若没有邻近零点则取 $\Delta=0$。对任意 $0<u\le1$，有
$$
 N_T(u)\le44D\big(u+\sqrt{\Delta}+2/b\big). \tag{2}
$$
取
$$
 \ell=\min(1/u,\Delta^{-1/2},b/2),\qquad
 S(z)=(\sin z/z)^2,\qquad U(z)=S(\ell(z-T)).
$$
$\Delta=0$ 时删去相应约束。$1\le\ell\le(\log D)/2$，$e^\ell\le\sqrt D$。$U$ 是 $[-\ell,\ell]$ 上调制均匀密度的变换模方的整延拓。它满足[插值证明第 1 节](interpolation.md)的显式公式条件，此处无需任何窗正性假设。

**几何侧。** 两极项绝对值和至多 $2e^\ell$，因 $\sin z/z$ 是 $[-1,1]$ 上均匀概率的变换。$U$ 的反变换模长至多 $1/(2\ell)$，故平移项绝对值至多
$$
 \frac1\ell\sum_{n\le e^{2\ell}}\frac{\Lambda(n)}{\sqrt n}\le4e^\ell .
$$
伽马因子满足 $D_\Gamma(t)\le1+\log(1+|t|)$。事实上，由递推 $\Re\psi(1/4+iy)\le\Re\psi(5/4+iy)$，而 $\psi(5/4)<\psi(2)<1$，从 $\psi(5/4)$ 起的实部增量级数逐项不超过第 1 节 $1+iy$ 处的增量级数，再扣除 $\log\pi$ 即得。令 $v=\ell(t-T)$，则
$$
 \int_{\mathbb R} D_\Gamma(t)U(t)\frac{dt}{2\pi}
 \le\frac{(1+D)\pi+6\log 2}{2\pi\ell}\le D/\ell .
$$
用了 $\int S(v)dv=\pi$，以及用 $\min(1,v^{-2})$ 控制 $S(v)$ 时 $\int S(v)\log(1+|v|)dv\le6\log2$。因 $\ell e^\ell\le D$，显式公式给
$$
 \sum_\rho U(z_\rho)\le7D/\ell. \tag{3}
$$
该和为实，非实项按共轭频点配对。

**远处零点。** 对 $j\ge J=\lfloor D^2\rfloor$，由 (1) 第一式在 $T\pm j$ 处应用，$j\le|\gamma-T|<j+1$ 内的零点数至多
$$
 10\big(3+(D+\log(1+j))/2\big)\le10(D+\log(1+j)).
$$
所以
$$
 \sum_{|\gamma-T|>D^2}(\gamma-T)^{-2}
 \le10\sum_{j\ge J}\frac{D+\log(1+j)}{j^2}
 \le\frac{10(D+\log2+\log(J-1)+1)}{J-1}\le40/D .
$$
第二步用 $\log(1+j)\le\log(2j)$ 并从 $J-1$ 起积分。最后用 $J-1\ge D^2/2$ 和 $\log2+2\log D+1\le D$。因 $|\Im z_\rho|\le1/2$，远处各项绝对值和至多 $40e^\ell/(D\ell^2)\le2D/\ell$。

**附近零点。** 写 $v=\ell(\gamma-T)$。在从 $v$ 到 $\ell(z_\rho-T)$ 的线段上，虚部绝对值至多 $\ell\Delta\le1$。令 $c=\cosh(1)<1.55$。$\sin z/z=\int_0^1\cos(sz)\,ds$ 及其导数的绝对值分别至多为 $c,c/2$。当 $|v|\ge1$ 时也可直接用 $c/|v|,2c/|v|$。故在线段上
$$
 |S'(z)|\le c^2\min(1,4/v^2)\le\frac{20}{4+(\gamma-T)^2}.
$$
最后用 $\ell\ge1$ 和 $8c^2<20$。因此由 (1)
$$
 \sum_{|\gamma-T|\le D^2}|U(z_\rho)-U(\gamma)|
 \le20\ell\Delta B\le20D/\ell .
$$
实轴的 $U(\gamma)$ 非负，在 $|\gamma-T|\le u$ 上至少为 $(5/6)^2>2/3$。结合 (3) 与两处误差，
$$
 (2/3)N_T(u)\le(7+2+20)D/\ell .
$$
这就给出 (2)。

## 3. 将计数代入插值代价

对[主文的目标点](README.md)，有 $d\le9B$ 且 $1+\frac12\log(68B)\le2D$，后一界从 $D=2.39<\log 11$ 起由直接代入和导数比较得到。若 $D\ge8$，则 $d\le9D$，并由 (2) 得
$$
 \Lambda_*\le\int_\sigma^1 N_T(u)\frac{du}{u}
 \le44D\big(1+(\sqrt\Delta+2/b)\log(1/\sigma)\big).
$$
若 $D<8$，则 $d\le16D$，直接用 $\Lambda_*\le d\log(1/\sigma)$，因 $16\log 8<88$，也可用 $44D(2/b)\log(1/\sigma)$ 控制。将两种情形分别代入主文 (2)，用 $\log 3>1$、$\lfloor2L\rfloor\ge2L-1$，得到主文 (3)。
