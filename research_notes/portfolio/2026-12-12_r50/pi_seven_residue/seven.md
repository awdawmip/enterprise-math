# $p=7$ 时的六维商

本篇处理 [差分整除 (4)](exact.md) 的唯一奇异素数 $7$。采用该篇的 (1)–(3)。因为 $z=1/64\in1+7\mathbf Z_7$，可以像 [秩五在五进处的证明](../pi_residue/singular.md) 那样把 $z^y$ 吸收到权中。这里的参数平移对称，首项系数与参数 $x$ 无关，故可直接做两变量除法。

## 1　过收敛与投影

记
$$
 f^\circ=z^y f,\quad
 T^\circ=z^y T z^{-y},\quad
 K^\circ=z^y K,\quad
 \mathcal D^\circ h=z^{-1}A(x,y)h(x,y+1)-B(x,y)h(x,y).
$$
$z^y=\exp(y\log_7 z)$ 属于 $1+7\mathscr A$。这里 $z^y\mathcal D h=\mathcal D^\circ(z^y h)$，且 $T^\circ$ 是同一整块转移把 $z$ 换成一。记新单位积为 $\phi^\circ$，即 $\phi^\circ=z^{-6y}\phi$。由 (2)，$T^\circ K^\circ\subset7^7 K^\circ$。

**衰减界。** 对 $f\in\mathscr A$，
$$
 \nu([y^j]\phi^\circ)\ge5j/8,\quad
 \nu([y^j]T^\circ f)\ge\nu(f)+5j/8,\quad
 \nu([y^j]g^\circ)\ge5j/8-7 .
 \tag{8}
$$
这里的系数属于 $\mathbf Z_7\langle x\rangle$。对 $\log\phi^\circ$，在 [单位积的构造](../pi_power/block.md) 中，编号 $r\ge1$ 的项总次数至多 $r+1$，赋值至少
$$
 r-v_7(r)-\lfloor\log_7(r+1)\rfloor .
$$
当 $r=1,2,3,4,5,7$ 时整块逆幂和均为零模七，可再加一。连同一次项 $y\log K_0$ 的赋值至少一（$K_0$ 为单位块的常数项），每层下界均不低于 $5(r+1)/8+1/6$，其中一次项按 $r=0$ 计。对 $r\le7$ 可直接代入，$r\ge8$ 时用 $2\lfloor\log_7(r+1)\rfloor\le(3r-7)/8$。取指数时 $v_7(k!)\le k/6$，得到第一个界。由短和项的总次数 $j$ 系数含 $7^j$ 得到第二个。最后 $g^\circ=(T^\circ w^\circ-\chi7^3 w^\circ)/7^7$，$z^y$ 的 $j$ 次系数赋值至少 $5j/6$，故第三界也成立。

**降幂。** $\mathcal D^\circ y^j$ 关于 $y$ 的次数为 $j+6$，首项系数为 $j+7/2$。这是因为上、下平移量之和均为零。按 $y$ 降幂，任何多项式可分解为
$$
 f=\mathcal D^\circ h+R,\qquad \deg_y R<6 .
 \tag{9}
$$
对 $y^n$，商与余项系数的赋值损失至多
$$
 \beta_n=\sum_{0\le j\le n-6}v_7(2j+7)\le n/4 .
 \tag{10}
$$
确实，每一级的首项系数只需除一次。$n\ge6$ 时，令 $r=\lfloor\log_7(2n-5)\rfloor$。在从七至 $2n-5$ 的奇数中数 $7^i$ 的倍数得
$$
 \beta_n\le\sum_{i=1}^r
      \left(\frac{2n-5}{2\cdot7^i}+\frac12\right)
 \le\frac{2n-5}{12}+\frac r2\le n/4 ,
$$
最后用 $n\ge(7^r+5)/2$ 即得。

对系数在 $\mathbf Q_7\langle x\rangle$、且 $\nu([y^n]f)\ge\lambda n-O(1)$、$\lambda>1/4$ 的级数，可逐项使用 (9)，由 (10) 两部分均收敛。若 $f=g^\circ$，(8) 给出 $\nu([y^j]h)\ge 3j/8-7$，因为只有 $n\ge j+6$ 的项能贡献。记余项投影为 $\pi$，同样的定义在 $x=0$ 也适用。若 $u$ 自身满足上面的衰减条件，则 $\pi(\mathcal D^\circ u)=0$。这是因为可先截断 $u$，单个 $y^n$ 项的像再次投影最多损失 $\beta_{n+6}$，尾项趋于零。

## 2　六维矩阵

在 $x=0$ 记 $T^\circ$ 的限制为 $T_0$。定义六维线性算子 $\overline T$，第 $k$ 列为 $\pi(T_0 y^k)$ 在升幂基的坐标，$0\le k<6$。对满足上述衰减条件的一变量级数 $v$，
$$
 \pi(T_0 v)=\overline T\,\pi(v).
 \tag{11}
$$
证明只需看 (9) 中的差分部分。在 $x=0$，直接用整块内部的相消
$$
 T_0(\mathcal D^\circ h)
   =7^7\mathcal D^\circ\big(\phi^\circ(0,y)h(7y)\big).
$$
该式与 [普通基数的 (5)](exact.md) 同样由相邻项比得到，独立于 (4)。即使 $h$ 只知属于 $\mathbf Q_7\langle y\rangle$，由 (8) 知括号内也满足上述衰减条件，故其差分投影为零。

**有限代数引理。** $\overline T$ 是七进整矩阵，其初等因子赋值为
$$
 \boxed{0,\ 1,\ 2,\ 4,\ 5,\ 6.}
 \tag{12}
$$
为说明计算中截断的充分性，令 $c_n=(1/2)_n^7/(n!)^7$。对 $k=0,\ldots,5$，用精确有理值
$$
 T_0(y^k)(s)=\sum_{i=0}^6 \frac{c_{7s+i}}{c_s}(7s+i)^k,\qquad
 0\le s<52.
$$
这是基数为一的块转移公式。取这 52 点的次数小于 52 的插值多项式，再由 (9) 精确降幂，最后取模 $7^{19}$。

对 $n\ge52$，$y^n$ 的插值多项式是除以首一多项式 $\prod_{s=0}^{51}(y-s)$ 的余式，故系数整。投影原项及其插值多项式分别至多损失 $\beta_n,\beta_{51}$ 位。因此由 (8)、(10)，这种替代的每项误差赋值至少 $5n/8-n/4=3n/8\ge19$。低于 52 次的插值无误差。同理矩阵本身整。

[程序](certificate.py) 的 `singular` 计算 [六维矩阵、所有阶子式的最低赋值和达到它的行列](checked.json)。$1,\ldots,6$ 阶的最低赋值依次为 $0,1,3,7,12,18$，均低于十九。取相邻差即得 (12)。特别 $\overline T$ 在 $\mathbf Q_7$ 上可逆，逆矩阵至多损失六位。

## 3　从切片回到双变量

对 $g^\circ$ 取 (9) 的收敛分解。因差分项在 $K^\circ\otimes\mathbf Q_7$ 中，$R$ 也在其中。取某个固定 $7^e$ 使 $7^e R\in K^\circ$。若 $R(0,y)\ne0$，令 $v=7^eR(0,y)$。由 (2)，$\nu(T_0^{j-1}v)\ge7(j-1)$。再用 (8)、(10)，
$$
 \nu(\pi(T_0^j v))\ge7(j-1).
$$
但 $v$ 已是非零的六次以下多项式，由 (11)、(12)，左边至多 $\nu(v)+6j$。取充分大 $j$ 矛盾。故 $R(0,y)=0$。各 $x_m\ne0$，因此 $R/x$ 仍属于 $K^\circ\otimes\mathbf Q_7$。反复使用即得 $R=0$。

于是 $g=\mathcal D(z^{-y}h)$。由 [总次数与赋值](exact.md) 第 2 节，$\mathcal D$ 保持最低系数赋值。$g$ 整，故 $z^{-y} h$ 也整。除以单位 $\phi$ 就得到 (4) 所需的整系数 $L$。
