# 从十五参 WZ 到四个半参数的差分

对任意奇素数 $p$，取 [Cullen 的终止篇](../pi_nine/wz.md) 和 [转移篇](../pi_nine/transfer.md) 的符号。特别 $G(0)=1$，$C(X,0)=1/G(X)$。记
$$
 a=1/2,\quad h=(p-1)/2,\quad s=9-\mathbf1_{p=5},\qquad
 H_j(x)=\left(\frac{(x+a)_j}{(x+1)_j}\right)^4,\quad
 f_t(x)=\frac1{x-t}+\frac1{x+a+t}.
$$
这里 $H_j$ 是有理函数。分母含变量时先在分式域计算，再证明所取特殊值处可约去极点。

## 1　一般的水平相消

先将前篇权的分母吸收，令
$$
 U_i(X,Y)=d_i(X,Y)\frac{P(X,Y)}{P(X,Y+i)},\qquad
 \rho(X,Y)=r(X,Y)\frac{P(X,Y)}{P(X+1,Y)},\qquad E=P S .
$$
记 $X,Y$ 的单位平移分别为 $\tau,\sigma$，$\rho_j=\prod_{k=0}^{j-1}\tau^k\rho$，$\mathcal I=1-\rho\tau$。则
$$
 U_1=\frac{A}{\sigma B},\qquad
 U_i\,\sigma^i\rho_j=\rho_j\,\tau^j U_i,\qquad
 \mathcal I F=\mathcal D(E/B),\qquad
 \mathcal D v=A\,\sigma v-Bv .
 \tag{1}
$$
第二式由 $r(X,n)d_n(X)=H_1(X)d_n(X+1)$ 相除得到。先在非负整数 $Y$ 处证明，清分母后是有理恒等式。第三式是 [终止篇 (2)](../pi_nine/wz.md) 乘 $P$ 的结果。

置
$$
 \Psi=C(X,Y)\frac{P(X,Y)}{P(pX,pY)},\qquad
 \mathcal L F=\Psi\sum_{i=0}^{p-1}U_i(pX,pY)F(pX,pY+i).
$$
用 [转移篇 (10)、(12)](../pi_nine/transfer.md) 有
$$
 \begin{aligned}
 H_p(px)&=H_1(x)G(x)/G(x+1),\\
 U_{pn}(pX,0)&=U_n(X,0)\Psi(X,n)/\Psi(X,0).
 \end{aligned}
 \tag{2}
$$
首式也可直接用终止值之比，在 $x=m+a$ 上比较 $m$ 与 $m+1$ 各自伸缩前后的递推，再由连续性延拓。由 (1)、(2)，
$$
 \begin{aligned}
 \Psi\, U_p(pX,pY)\,(\sigma B)&=A\,(\sigma\Psi),\\
 \Psi\,\rho_p(pX,pY)&=\rho\,(\tau\Psi).
 \end{aligned}
 \tag{3}
$$
第一式用 (2) 相邻两式相除。第二式先在 $Y=0$ 由
$\rho_j(X,0)=H_j(X) P(X,0)/P(X+j,0)$ 得到，再用 (1) 的相容性和 (2) 推至 $Y=n$。在这两步里可先清分母求值，再用非负整数在 $\mathbf Z_p$ 的稠密性。

由 (1)、(3) 有
$$
 \begin{aligned}
 \mathcal I\mathcal D v&=\mathcal D\left(v-\rho\,\frac{\tau B}{B}\,\tau v\right),\\
 \mathcal I\mathcal L F&=\mathcal D Z,\qquad
 BZ=\Psi\sum_{j=0}^{p-1}\rho_j(pX,pY)E(pX+j,pY).
 \end{aligned}
 \tag{4}
$$
第二式的详细相消如下。先对 $\mathcal I\mathcal L F$ 用 (3) 第二式和 (1)，将短和中 $F$ 替换为 $F-\rho_p\tau^pF$，此处各函数在 $(pX,pY+i)$ 取值。再写成 $\sum_{j<p}\rho_j\tau^j(\mathcal I F)$。用 (1) 把 $\rho_j$ 从 $pY+i$ 移至 $pY$，原来的 $U_i$ 则从 $pX$ 移至 $pX+j$。于是内层按 $i$ 求和只剩
$$
 U_p(pX+j,pY)E(pX+j,pY+p)-E(pX+j,pY).
$$
将上端的 $\rho_j$ 按相容性移回，再用 (3) 第一式，得到 $A\,\sigma Z-BZ$。

## 2　取 $Y=0$ 的首个非零系数

用 [前篇的精确差分 (21)](../pi_nine/quotient.md)，
$$
 \mathcal L F-p^4 F=128 p^s\mathcal D(C L_p).
$$
两边作用 $\mathcal I$，由 (4) 可消去 $\mathcal D$，再乘 $B$ 得
$$
 128p^s\{B C L_p-\rho\,\tau(B C L_p)\}
     =\Psi\sum_{j=0}^{p-1}\rho_j(pX,pY) E(pX+j,pY)-p^4 E .
 \tag{5}
$$
消去的合法性如下。出现的每个分式都能写成限制幂级数除以非零多项式。若 $\mathcal D(u/Q)=0$，则 $A Q\,\sigma u-B(\sigma Q)u=0$。假定 $u\ne0$，分别去掉 $Q,u$ 的公共 $p$ 幂再约化，最高齐次项为 $(A_{\rm top}-B_{\rm top})Q_{\rm top}u_{\rm top}$。由 [前篇 (22)](../pi_nine/quotient.md) 的首项检验，该式非零，矛盾。

在 (5) 先除以 $Y^5$ 再令 $Y=0$。以下各系数都按 $X=x$ 的分式计算，
$$
 \begin{aligned}
 (B/Y^5)(x,0)&=2^{-10} x^5(x+1)^5,\quad P(x,0)=x(1+x)^5,\\
 (E/Y^5)(x,0)&=2^{16}P(x,0)f_0(x),\\
 \Psi(x,0)&=P(x,0)/(G(x)P(px,0)),\\
 \rho_j(x,0)&=H_j(x) P(x,0)/P(x+j,0).
 \end{aligned}
$$
例如 $E=2^{15}Y^5(4X+6Y+1)(1+X+2Y)^5/(X+a-Y)$，故第三个因子 $2x f_0(x)=(4x+1)/(x+a)$ 给出第二行。右边第一项中 $E(pX+j,pY)$ 的五次系数还须乘 $p^5$。消去 $2^{16}p^4P(x,0)$ 后，得到
$$
 \boxed{
 x^4 V(x)-(x+a)^4 V(x+1)=
 \frac{p}{G(x)}\sum_{j=0}^{p-1}H_j(px) f_0(px+j)-f_0(x),\qquad
 V(x)=\frac{p^{s-4}}{2^{19}}\frac{L_p(x,0)}{G(x)}.}
 \tag{6}
$$
这里 $V$ 在整个整球上解析。左边表明右边的潜在极点可以约去。下篇将 $f_0$ 的两个极点同时移动，利用第二个终止和计算 $V(0)$。
