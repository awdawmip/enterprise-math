# 两变量精确式及加强的精度

本篇在[转移式 (9)](transfer.md) 的基础上再作差分整除。这个加强可独立于[端点插值](endpoint.md)阅读。记
$$
 F=F_1=\frac{\mathcal T w/G-\varepsilon p w}{p^3},\qquad
 \mathcal D f=zA(X,Y)f(X,Y+1)-B(X,Y)f(X,Y),
 \qquad C=\Phi/G .
$$
所有记号取自[三次核](rank.md)、[整块转移](transfer.md)。这里 $z=-4$，$A$ 未含 $z$。

**定理。** 对任何素数 $p>3$，存在唯一 $L\in\mathscr A=\mathbf Z_p\langle X,Y\rangle$ 满足
$$
 F=\mathcal D(CL).
\tag{18}
$$
$L\bmod p$ 为常数。任意正整数 $d,n$，令 $P=p^d,Q=P/p$，则
$$
 \boxed{\displaystyle
 V_{Pn}(PX)-\varepsilon p G(QX)V_{Qn}(QX)
   =P^3 B(X,n)b_{Pn}(PX)L(QX,Qn).}
\tag{19}
$$
等式按限制幂级数分式读出，允许常规代入使各原分母非零的 $X$。特别地 $X=0$ 总可用。

## 1. 存在性和差分迭代

对所有 $p>3$，若 $u\in\mathscr A$ 模 $p$ 不为零，$\mathcal D u$ 的模 $p$ 最高次齐次部分是 $u$ 的最高次齐次部分乘
$Y(X+Y)((z-2)X+(z-1)Y)$。由 $z-2=-6$ 是单位，次数恰增三且系数赋值不变。这给出 (18) 的唯一性。由[转移和收缩](transfer.md)第 2 节，$F\bmod p$ 的次数至多三。所以 (18) 一旦存在，$CL\bmod p$ 为常数，且 $C\equiv1\bmod p$，$L$ 亦如此。

当 $p\ge7$，$z-1$ 为单位，沿用[两变量公共核证明](../jt2_exact/README.md)的方法可得 $\mathscr K=\mathcal D\mathscr A$。具体地，$\mathcal D Y^j$ 对 $Y$ 的首项为 $(z-1)Y^{j+3}$，故可按 $Y$ 的最高次不断消元，赋值不降。由连续性，对 $f\in\mathscr K$ 得
$$
 f=\mathcal D h+R,\qquad R\in\mathbf Z_p\langle X\rangle[Y],
 \quad\deg_Y R<3,\quad R\in\mathscr K .
$$
若 $R(0,Y)\ne0$，则它在一变量商中非零。由[一变量商的初等因子定理](../pi_power/quotient.md)，在 $X=0$ 处对 $\mathcal L=\varepsilon\mathcal T/G$ 迭代 $j$ 次，其商坐标赋值至多 $\nu(R(0,Y))+2j$。这里 $G(0)=1$，乘 $\varepsilon$ 不改变赋值，$z$ 与 $z-1$ 均为单位，参数 $1/2,1/3,2/3$ 经整块提取后只允许互换。另一方面 $\mathcal L^j R\in p^{3j}\mathscr K$，矛盾。因此 $R(0,Y)=0$。因所有 $x_r\ne0$，$R/X$ 仍在公共核，重复得 $R=0$。取 $f=F$ 即可。

当 $p=5$，上述首项不再是单位。先用[水平式 (24)](horizontal.md) 和[二维商的消失条件](singular.md)，再用[两种参数展开的比较](lifting.md) 得 (18)。这里只对 $F$ 证明可整除，没有要求整个公共核都等于差分像。

由 (18) 及[交换式 (10)](transfer.md)，
$$
 F_d=\mathcal D\left(
 L(QX,QY)\prod_{j=0}^{d-1} C(p^j X,p^j Y)\right).
$$
代入[转移式 (12)](transfer.md) 的第一行，用[端点式 (6)](rank.md) 和[整块式 (7)](transfer.md) 即得 (19)。

## 2. 另一条参数轴上的精确值

沿用[端点插值](endpoint.md) 的 $C_j$ 与 $S_n(f)$。令 $f(j)=6-(2j+1)^{-1}$。有
$$
 \boxed{\displaystyle
 L(m,0)=\frac{S_{pm}(f)-\varepsilon S_m(f)}
                    {2(pm)^2 C_{pm}}\quad(m\ge1).}
\tag{20}
$$
为证此式，可直接使用[水平差分](horizontal.md)中的 $P_0,\rho,U$。令 $h=C L$。由该篇 (22)、(24)、(25) 的单射性，
$$
 P_0(X,Y) h(X,Y)+\rho(X,Y)h(X+1,Y)=-U(X,Y).
$$
取 $X=q\ge0,\ Y=0$。有
$$
 \begin{aligned}
 P_0(q,0)&=2(1+2q)q^2,\\
 \rho(q,0)&=-2(1+2q)(q+a)(q+b),\\
 C(q,0)&=C_{pq}/C_q,\\
 Z(q,0)&=(1+2q)\big(S_{p(q+1)}(f)-S_{pq}(f)\big)/C_q .
 \end{aligned}
$$
最后一式用 $r_\ell(pq,0)=C_{pq+\ell}/C_{pq}$。同乘 $C_q/(2(1+2q))$，代入 $U=(Z-\varepsilon(12X+3Y+5))/p^2$ 得
$$
 \begin{aligned}
 &(q+1)^2 C_{p(q+1)}L(q+1,0)-q^2 C_{pq}L(q,0)\\
 &\qquad=\frac{S_{p(q+1)}(f)-S_{pq}(f)-\varepsilon C_q f(q)}{2p^2}.
 \end{aligned}
$$
从 $q=0$ 加至 $m-1$ 即得 (20)。这些消元在 $\mathbf Q_p$ 中完成，允许 $2q+1$ 带 $p$ 因子。

取 $a=1/3$ 的 [Gauss 双权定理](../jt2_dash/README.md)，令 $a'$ 为其后继参数。$a'=a$ 或 $1-a$，两权的 $\lambda_\sigma$ 都为 $\varepsilon$。因此 (20) 对全部正整数 $m$ 给出
$$
 L(X,0)=3L_+(a',X)-\tfrac12 L_-(a',X)
 \quad\text{于 }\mathbf Z_p\langle X\rangle ,
$$
其中 $L_\pm$ 是该稿的两权余差函数。等式在 $m=p^j$ 处成立即确保解析唯一。令 $X=0$，由[两权的极限](../jt2_gamma/limit.md) 得
$L(0,0)=3(-3H_*)-(-6H_*)/2=-6H_*$，与[端点插值](endpoint.md)一致。

## 3. 可去掉任意高赋值的端项

在 (19) 取 $X=0$，得
$$
 \frac{V_{Pn}-\varepsilon p V_{Qn}}{P^3 n^3 b_{Pn}}
    = L(0,Qn)\equiv -6H_* \pmod{p^{d+\nu(n)}} .
\tag{21}
$$
因为 $L\bmod p$ 为常数，非恒定项都被 $p$ 整除。这个式子对所有 $n$ 成立，保留 $\nu(b_{Pn})$ 对原式精度的全部增益。若把 $H_*$ 换成 $\varepsilon^d H_d$，则右侧精度为 $p^d$。取 $\varepsilon^{d+\nu(n)}H_{d+\nu(n)}$ 可保留 (21) 的整段精度。
