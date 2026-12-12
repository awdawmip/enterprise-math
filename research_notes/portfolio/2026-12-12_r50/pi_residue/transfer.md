# 两变量差分与精确余差

## 1　记号和所用前提

本篇使用 [整块转移](../pi_power/block.md) 与 [秩五幂次定理](../pi_power/rank5.md)。两种族均取素数 $p\ge5$，$\mathscr A=\mathbf Z_p\langle X,Y\rangle$，以 $\nu$ 记最低系数赋值。定义
$$
 \begin{aligned}
 B(X,Y)&=Y^3(X+Y)^2,\\
 A_{\rm A}(X,Y)&=\frac1{16}(Y+1/2)^3(Y+1/4-X/2)(Y+3/4-X/2),\\
 A_{\rm B}(X,Y)&=-\frac14(Y+1/2)^3(Y+1/2-X)(Y+1/2+X),\\
 b_n(X,Y)&=\prod_{i=0}^{n-1}\frac{A(X,Y+i)}{B(X,Y+i+1)},\\
 \mathcal D h&=A(X,Y) h(X,Y+1)-B(X,Y)h(X,Y).
 \end{aligned}
$$
$A$ 含基数 $z$，A 族取 $1/16$，B 族取 $-1/4$。记 $A_0=A/z$。下文简写 $b_n(X)=b_n(X,0)$，$b_n=b_n(0)$。两种权为
$$
 \begin{aligned}
 w_{\rm A}(X,Y)&=120Y^2+(34+84X)Y+3+10X,\\
 w_{\rm B}(X,Y)&=20Y^2+(8+12X)Y+1+2X .
 \end{aligned}
$$
取
$$
 M_{X,N}(f)=\sum_{n=0}^{N-1} b_n(X)f(X,n),\qquad W_N(X)=M_{X,N}(w).
$$
从上引两篇取单位 $\Phi,G,C=\Phi/G$ 及转移
$$
 \mathcal L f=C(X,Y)\sum_{i=0}^{p-1} b_i(pX,pY) f(pX,pY+i).
 \tag{1}
$$
$\Phi,C,G$ 都同余于一模 $p$，$\Phi(X,0)=G(0)=1$。设 $x_m=m+1/2$，写
$$
 \mathscr K=\bigcap_{m\ge0}
       \ker(f\mapsto M_{x_m,m+1}(f)).
$$
[秩五幂次定理 (17)](../pi_power/rank5.md) 给出
$$
 \mathcal L\mathscr K\subset p^5\mathscr K,\qquad
 F=\frac{\mathcal Lw-p^2w}{p^5}\in\mathscr K .
 \tag{2}
$$
该前提对 $p=5$ 也成立，不用 $z-1$ 可逆。以下提升 (2)。

## 2　所需差分及其次数

**定理一。** 对两种族，存在唯一 $L\in\mathscr A$ 使
$$
 \boxed{F=\mathcal D(C L).}
 \tag{3}
$$
并且 $L\bmod p$ 是常数。$p\ge7$ 时还对全部公共核有 $\mathscr K=\mathcal D\mathscr A$。

首先，
$$
 M_{X,N}(\mathcal D h)=B(X,N)b_N(X)h(X,N).
 \tag{4}
$$
这由相邻项抵消得到。对 $X=x_m,N=m+1$，$b_{m+1}(x_m)=0$，没有分母零点，所以 $\mathcal D\mathscr A\subset\mathscr K$。模 $p$ 后若 $h\ne0$，$\mathcal D h$ 的最高次齐次项为
$$
 (A_{\rm top}-B_{\rm top}) h_{\rm top},
$$
其中前两个下标都表示总次数五的部分。$p\ge7$ 时 $Y^5$ 系数 $z-1$ 非零。$p=5$ 时 $X Y^4$ 系数在两种族分别为 $-z-2$ 与 $-2$，均非零。由此 $\mathcal D$ 不改变系数赋值，且模 $p$ 总次数增加五。特别地 (3) 中解唯一。

**当 $p\ge7$。** 此时照 [秩三两变量差分](../jt2_exact/README.md) 按 $Y$ 降幂。$\mathcal D Y^j$ 首项为 $(z-1)Y^{5+j}$，故对 $f\in\mathscr K$ 可整分解
$$
 f=\mathcal D h+R,\qquad R\in\mathbf Z_p\langle X\rangle[Y],\qquad \deg_Y R<5 .
$$
余项 $R\in\mathscr K$。若 $R(0,Y)\ne0$，由 [一变量商的初等因子](../pi_power/quotient.md)，$\mathcal L^j R$ 在 $X=0$ 的商坐标赋值至多 $\nu(R(0,Y))+4j$，而 (2) 给出下界 $5j$，矛盾。故 $R(0,Y)=0$。每个 $x_m$ 都非零，所以 $R/X$ 仍在公共核中。迭代即得 $R=0$。这证明 (3) 的存在性。

**当 $p=5$。** $z-1$ 已非单位。以下三篇按顺序完成存在性。
1. [水平差分](horizontal.md) 的第 1、2 节证明 $F$ 满足式 (13)，无需假定 (3)。
2. [四维商](singular.md) 在 $X=0$ 将 $z^Y$ 吸收到权中，用整系数衰减排除公共核中可能的低次余项。
3. [参数提升](lifting.md) 将逐阶消失变为有理函数系数上的整除，再用 (13) 恢复两个变量上的整系数。

以下关于系数的估计独立于 (3)。

## 3　次数与衰减

**引理。** 有
$$
 \deg(C^{\pm1}\bmod p^4)\le3,\qquad
 \deg(F\bmod p)\le5.
 \tag{5}
$$
在 $p=5$ 时，若 $f=\mathcal L g,\ g\in\mathscr A$，则
$$
 \nu([Y^n]f)\ge 5n/8,\qquad
 \nu([Y^n]F)\ge 5n/8-5.
 \tag{6}
$$
这里第一行使用总次数，第二行的系数视为 $X$ 的限制幂级数。

先看 $\Phi$。在 [整块转移第 2 节](../pi_power/block.md) 的对数构造中，除 $Y\log K$ 外，次数 $\ell\ge1$ 的逆幂项作求和原函数后，总次数至多 $\ell+1$，赋值至少
$$
 \ell-v_p(\ell)-\lfloor\log_p(\ell+1)\rfloor.
$$
$\ell=1,2,3$ 时，整块逆幂和为零模 $p$，故实际下界分别为二、三、四。$\ell\ge4$ 时，要证明下界为四只需补 $p=5,\ \ell=4,5$。$\ell=5$ 时仍用整块五次逆幂和为零模五。$\ell=4$ 时只有 $Y^4$ 的求和原函数会损失一位，然而 $Y^4$ 原系数里五条上参与五条下参的单位逆幂和模五相等，正好多一位。由此取指数得到 $\deg(\Phi^{\pm1}\bmod p^4)\le3$。取指数时四次及以上的乘积除以阶乘后赋值仍至少为四。

在 $p=5$ 时，上述各层，包括 $Y\log K$ 对应的 $\ell=0$，赋值均至少
$$
 \tfrac58(\ell+1)+\tfrac14.
$$
对 $\ell=0,\ldots,7$，上述赋值下界依次为 $1,2,3,4,4,4,5,6$，逐一代入即可。对 $\ell\ge8$，用 $v_5(\ell)+\lfloor\log_5(\ell+1)\rfloor\le 2\lfloor\log_5(\ell+1)\rfloor\le(3\ell-7)/8$。后一个不等式在每个对数取整区间的左端 $8,24,124,\ldots$ 验证即可，左端从 $5^j-1$ 到 $5^{j+1}-1$ 时，右边增长 $3\cdot 5^j/2$，左边只增二。取指数时 $v_5(k!)\le k/4$，故总次数 $j$ 的系数赋值至少为 $5j/8$。此证明对同一组参数改取 $z=1$ 也成立。式 (1) 的内和总次数 $j$ 的系数赋值至少为 $j$，$G$ 与 $Y$ 无关，这给出 (6)。

为控制 $G$，记
$$
 c_k=\frac{(1/2)_k^2}{(k!)^2},\qquad
 R(X)=\frac{(X+1/2)^2}{(X+1)^2}.
$$
有精确等式
$$
 G(k)=c_k/c_{pk}\quad(k\ge0),\qquad
 \prod_{\ell=0}^{p-1}R(pX+\ell)=R(X)G(X)/G(X+1).
 \tag{7}
$$
证明先用 [终止和 (12)–(14)](../pi_power/rank5.md)。在那里 $S_m=W_{m+1}(x_m)$，$S_{m'}=p^2G(x_m)S_m$，$m'=pm+(p-1)/2$，且 $R(x_m)S_{m+1}=S_m$。在 $m'$ 连走 $p$ 步即得 (7) 第二式于 $X=x_m$，因为 $x_{m'}=px_m$。清分母后由稠密性得一般恒等式。取 $X=k$，用 $G(0)=1,\ c_{k+1}=R(k)c_k$ 归纳即得第一式。

取 [整块转移](../pi_power/block.md) 的一变量 $z=1$、唯一上参 $1/2$ 的单位积 $\Phi_{1/2}$。由 (7) 有 $G(X)=\Phi_{1/2}(X)^{-2}$，因为在非负整数上一致。该篇 (8) 遂给出 $\deg(G^{\pm1}\bmod p^4)\le3$。同一论证给出 $\Phi,G$ 及其逆模 $p^j$ 总次数至多 $j-1$，$1\le j\le4$，故乘积 $C^{\pm1}$ 也满足。

最后，$p^5 F/C$ 是 (1) 内和减去 $p^2w/C$。模 $p^6$ 后第一项总次数至多五，第二项只需 $C^{-1}\bmod p^4$，也是至多五。用 $C\equiv1\bmod p$ 可得 (5)。于是只要 (3) 存在，由第 2 节的总次数增量，$L\bmod p$ 就是常数。

## 4　精确端点式

由块内相邻项消去得到
$$
 \mathcal L(\mathcal D h)=p^5\mathcal D\big(C(X,Y)h(pX,pY)\big).
 \tag{8}
$$
具体地，下端为 $-p^5 B(X,Y)C(X,Y)h(pX,pY)$。上端使用
$$
 C(X,Y)b_p(pX,pY) B(X,Y+1)=A(X,Y) C(X,Y+1),
$$
它由每个上、下参剥去唯一含显式 $p$ 的因子得到。该等式先在分式域化简，故可用于消去可能的分母。

由 (3)、(8)，
$$
 \mathcal L^a w-p^2\mathcal L^{a-1}w
   =p^{5a}\mathcal D\left(
       L(p^{a-1}X,p^{a-1}Y)\prod_{j<a}C(p^jX,p^jY)\right).
$$
再用 (4) 及 $M_{X,N}(\mathcal L f)=G(X)^{-1}M_{pX,pN}(f)$，得到
$$
 \boxed{\begin{aligned}
 &W_{p^a N}(p^a X)
   -p^2 G(p^{a-1}X) W_{p^{a-1}N}(p^{a-1}X)\\
 &\qquad=p^{5a} B(X,N)b_{p^aN}(p^aX)
                    L(p^{a-1}X,p^{a-1}N).
 \end{aligned}}
 \tag{9}
$$
这里用到了 $b_{pN}(pX)=b_N(X)\Phi(X,N)$。等式在限制幂级数的分式域内理解，可代入使分母非零的 $X\in\mathbf Z_p$。特别地 $X=0$ 总可用。下一篇 [水平差分](horizontal.md) 将确定 $L(X,0)$ 以及原点值。
