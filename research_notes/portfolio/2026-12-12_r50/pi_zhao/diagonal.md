# 沿 $(x,y)\mapsto(x-1,y+1)$ 传递精确余差

固定奇素数 $p$，$s=9-\mathbf1_{p=5}$。以小写 $x,y$ 表示 [Cullen 水平篇](../pi_nine_axis/horizontal.md) 的旧坐标，沿用其中的 $F,E,A,B,\rho,U_i,\rho_j,P,\Psi,C,L_p$。

## 1　两个方向的相消

从格点 $(x,y)$ 出发，竖直向上一步记值 $F(x,y)$，权比为 $U_1(x,y)=A(x,y)/B(x,y+1)$。水平向右一步记值 $-E(x,y)$，权比为 $\rho(x,y)$。沿路径求和时，每一步前乘已走各步的权比连乘。反向一步用原来权比的倒数，并将原步值取负再除以原权比。

在限制幂级数的分式域内计算。由 [水平篇 (1)](../pi_nine_axis/horizontal.md)，
$$
 \begin{aligned}
 U_1(x,y)\rho(x,y+1)&=\rho(x,y)U_1(x+1,y),\\
 F(x,y)-U_1(x,y)E(x,y+1)&=-E(x,y)+\rho(x,y)F(x+1,y).
 \end{aligned}
 \tag{1}
$$
故每个格方的两条路径权比与加权和都相等。交换相邻两步或插入往返不改变这两个量。

置 $\Omega=B C L_p$。由 [Cullen 差分商 (21)](../pi_nine/quotient.md) 与 [水平篇 (5)](../pi_nine_axis/horizontal.md)，
$$
 \begin{aligned}
 &\Psi(x,y)\sum_{i<p} U_i(px,py) F(px,py+i)-p^4 F(x,y)\\
 &\hspace{17mm}=128p^s\{U_1(x,y)\Omega(x,y+1)-\Omega(x,y)\},\\
 &\Psi(x,y)\sum_{j<p}\rho_j(px,py)E(px+j,py)-p^4 E(x,y)\\
 &\hspace{17mm}=128p^s\{\Omega(x,y)-\rho(x,y)\Omega(x+1,y)\}.
 \end{aligned}
 \tag{2}
$$
求和指标从零开始。第二组写正号 $E$，向右的实际步值为 $-E$。

考虑先向左再向上的斜向步，记值与权比分别为
$$
 D(x,y)=\frac{E(x-1,y)+F(x-1,y)}{\rho(x-1,y)},\qquad
 u(x,y)=\frac{U_1(x-1,y)}{\rho(x-1,y)}.
$$
令 $u_i(x,y)=\prod_{k=0}^{i-1}u(x-k,y+k)$。由 (1)，走 $p$ 个斜向步可以改为先向左 $p$ 步再向上 $p$ 步。于是有
$$
 \begin{aligned}
 &\Psi(x,y)\sum_{i<p}u_i(px,py)D(px-i,py+i)-p^4D(x,y)\\
 &\hspace{18mm}=128p^s\{u(x,y)\Omega(x-1,y+1)-\Omega(x,y)\}.
 \end{aligned}
 \tag{3}
$$
具体地，改道后的和等于在 $(px-p,py)$ 起的两组正号短和（用 $E$ 和 $F$）之和除以 $\rho_p(px-p,py)$。由 [水平篇 (3)](../pi_nine_axis/horizontal.md)，
$$
 \frac{\Psi(x,y)}{\rho_p(px-p,py)}
 =\frac{\Psi(x-1,y)}{\rho(x-1,y)}.
$$
故将 (2) 在 $(x-1,y)$ 处相加再除以 $\rho(x-1,y)$ 即得 (3)。中间端点 $\Omega(x-1,y)$ 完全相消。

## 2　消去多余的五次因子

取 $X=x+y,\ Y=y$，则斜向步变为 $Y\mapsto Y+1$。记 $a=1/2$，
$$
 \begin{aligned}
 J(X,Y)&=(X+Y+1)^5,\\
 A_*(X,Y)&=-2^{-8}(Y+a)^5(Y+1/4-X/2)(Y+3/4-X/2)(X+3Y)_3,\\
 B_*(X,Y)&=Y^5(X+Y)^5,\qquad
 U_i^*(X,Y)=\prod_{j=0}^{i-1}\frac{A_*(X,Y+j)}{B_*(X,Y+1+j)},\\
 w_*(Y)&=4528Y^4+3180Y^3+972Y^2+147Y+9,\\
 F_*(X,Y)&=X^3(1640Y^2+360Y+26)\\
 &\quad+X^2(6560Y^3+2260Y^2+284Y+13)\\
 &\quad+X(9160Y^4+4600Y^3+942Y^2+88Y+3)+Y w_*(Y).
 \end{aligned}
$$
其中 $(X+3Y)_3=(X+3Y)(X+3Y+1)(X+3Y+2)$，$J$ 只是本篇的多项式。定义
$$
 C_*(X,Y)=C(X-Y,Y),\qquad L_*(X,Y)=L_p(X-Y,Y).
$$
在 $(x,y)=(X-Y,Y)$ 有
$$
 \begin{aligned}
 P(x,y)&=(X+3Y)J(X,Y),\qquad B(x,y)=2^{-10}J(X,Y)B_*(X,Y),\\
 \Psi(x,y)&=\frac{C_*(X,Y)J(X,Y)}{p J(pX,pY)},\\
 u_i(x,y)&=\frac{J(X,Y)}{J(X,Y+i)}U_i^*(X,Y),\\
 D(x,y)&=8J(X,Y)F_*(X,Y).
 \end{aligned}
 \tag{4}
$$
前两行直接代入。第三行只需看 $i=1$，在 $U_1(x-1,y)$ 中约去 $\rho(x-1,y)$ 所带的 $(X-a)^5(X+3Y-1)$ 和 $(X+Y+1)^5$，得到
$$
 u(x,y)=\frac{A_*(X,Y)}{(Y+1)^5(X+Y+2)^5}.
$$
末行清分母后为
$$
 \begin{aligned}
 &(X-a-2Y)F(X-Y-1,Y)+32768Y^5(4X+2Y-3)(X+Y)^5\\
 &\qquad=8(X-a)^5(X+3Y-1)F_*(X,Y).
 \end{aligned}
$$
两端总次数至多十一，[程序](verify.py) 在 $X,Y=0,\ldots,11$ 的有理网格上逐项核对，由逐变量插值证得。

将 (4) 代入 (3)，除去 $8J(X,Y)$ 得
$$
 \boxed{\begin{aligned}
 &\frac{C_*(X,Y)}p\sum_{i=0}^{p-1} U_i^*(pX,pY)F_*(pX,pY+i)
     -p^4 F_*(X,Y)\\
 &\qquad =\frac{p^s}{64}\mathcal D_*(C_* L_*),\\
 &\mathcal D_* v=A_*(X,Y)v(X,Y+1)-B_*(X,Y)v(X,Y).
 \end{aligned}}
 \tag{5}
$$
常数 $1/64=128\cdot2^{-10}/8$ 来自 (2) 和两个不同的归一化。短积 $U_i^*(pX,pY)$ 的分母在 $i<p$ 时是单位。故 (5) 在清除临时分母后是限制幂级数等式，允许 $p=3$。保留 $(X+3Y)_3$，没有使用 $1/3$ 为 $p$ 整的假设。

## 3　回到原权

在 $X=0$ 时设
$$
 \begin{aligned}
 A_0(Y)&=-\frac3{256}(Y+a)^5(Y+1/4)(Y+3/4)(3Y+1)(3Y+2),\\
 b_i^*(Y)&=\prod_{j=0}^{i-1}\frac{A_0(Y+j)}{(Y+1+j)^9},
     \qquad b_i^*=b_i^*(0),\quad \phi_*(Y)=C(-Y,Y),\\
 \ell_p^*(Y)&=\frac{L_p(-Y,Y)}{64}.
 \end{aligned}
$$
由 $A_*(0,Y)=Y A_0(Y)$，$B_*(0,Y)=Y^{10}$，有 $U_i^*(0,Y)=Y b_i^*(Y)/(Y+i)$。再用 $F_*(0,Y)=Y w_*(Y)$，在 (5) 除去 $Y$，得到
$$
 \phi_*(Y)\sum_{i<p} b_i^*(pY) w_*(pY+i)-p^4 w_*(Y)
 =p^s\left(A_0(Y)(\phi_*\ell_p^*)(Y+1)-Y^9(\phi_*\ell_p^*)(Y)\right).
 \tag{6}
$$

**块单位的核对。** 对每个 $n\ge0$，
$$
 b_n^*=(-2^{-10})^n
 \frac{(1/2)_n^5(1/2)_{2n}(1)_{3n}}{(1)_n^{10}},\qquad
 \phi_*(n)=b_{pn}^*/b_n^* .
 \tag{7}
$$
第一式来自相邻项比。第二式可直接剥去各升阶乘中的 $p$ 倍数。分子和分母的长度都为 $10n$，剩余单位比模 $p$ 为一。对数为
$$
 -10(p-1)n\log_p2+5J_h(n)+J_h(2n)+J_0(3n)-10J_0(n),
$$
正是 [Cullen 转移篇 (11)](../pi_nine/transfer.md) 的 $\log C(-n,n)$，其中 $J_h,J_0$ 是该篇的单位对数原函数。$p=3$ 时 $(1)_{3n}$ 仍可整块剥离，$p=283$ 时也无需在 $-27/256-1$ 上除法。

记 $W_M^*=\sum_{n<M} b_n^* w_*(n)$，$M\ge1$。在 (6) 取 $Y=n$，乘 $b_n^*$ 从零累加到 $M-1$。由 (7)，左端按长 $p$ 的块还原，右端只余末项，得
$$
 \boxed{W_{pM}^*-p^4W_M^*
   =p^s M^9 b_{pM}^*\ell_p^*(M),\qquad
       \ell_p^*(Y)=L_p(-Y,Y)/64.}
 \tag{8}
$$
