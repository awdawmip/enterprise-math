# 双变量差分除法中的奇偶性损失

采用[主文](README.md)的 $x,y,z,w,\mathscr A,\nu$。对限制幂级数取全部系数的最低 3 进赋值，允许先在 $\mathscr A_\mathbf Q=\mathbf Q_3\langle x,y\rangle$ 中运算。

## 1. 中心坐标与整块单位

令
$$
 \begin{aligned}
 A^\circ(x,y)&=(y+1/2)^3\big((y+1/2)^2-4x^2\big)^2,\qquad A=zA^\circ,\\
 B(x,y)&=y^3(y^2-x^2)^2,\\
 c_n(x,y)&=\prod_{j=0}^{n-1}\frac{A^\circ(x,y+j)}{B(x,y+j+1)},\qquad
 b_n(x,y)=z^n c_n(x,y),\\
 \mathcal D^\circ h&= A^\circ(x,y)h(x,y+1)-B(x,y)h(x,y),\\
 \mathcal D h&= A(x,y)h(x,y+1)-B(x,y)h(x,y).
 \end{aligned}
$$
此处 $c_n(x,y)$ 取中心坐标，相当于[前篇转移](../pi_three_alt/transfer.md)的 $c_n(X,Y)$ 在 $X=x,Y=y-x$ 处的值。因此 $b_n(x,x)$ 就是[主文](README.md)的原始项。

用带重数的平移组
$$
 \eta=(-2,-2,0,0,0,2,2),\qquad
 \theta=(-1,-1,0,0,0,1,1).
$$
沿用前篇 $J,l$，令 $c=-1/2$ 并定义
$$
 \begin{aligned}
 \log\phi^\circ(x,y)&=\sum_i J(c+3(y+\eta_i x))-
                       \sum_i J(3(y+\theta_i x)),\\
 \phi(x,y)&=z^{2y}\phi^\circ(x,y),\\
 T^\circ f&=\phi^\circ(x,y)\sum_{i=0}^2 c_i(3x,3y) f(3x,3y+i),\\
 Tf&=\phi(x,y)\sum_{i=0}^2 b_i(3x,3y)f(3x,3y+i).
 \end{aligned}
\tag{6}
$$
$\phi^\circ,\phi$ 属于 $1+3\mathscr A$，且在 $y=0$ 取一，因为 $J(c+u)$ 与 $J(u)$ 在 $u\in3\mathbf Z_3$ 上为奇函数。设 $w^\circ=z^y w$。有 $T^\circ(z^y f)=z^y Tf$ 及 $\mathcal D^\circ(z^y h)=z^y\mathcal D h$。将三项一块的非单位因子逐一抽出给
$$
 \phi^\circ(x,y+1)/\phi^\circ(x,y)=
 \frac{A^\circ(3x,3y)A^\circ(3x,3y+2)}
 {B(3x,3y+1)B(3x,3y+2)} .
\tag{7}
$$
也可由 $J$ 的三步差分直接得到。两边模 3 都为一，故由对数相等即得 (7)。

令 $\Phi$ 为[前篇式 (4)](../pi_three_alt/transfer.md)的单位，旧坐标的平移分别是 $\eta_i+1,\theta_i+1$。则
$$
 \Phi(x,y-x)=\phi^\circ(x,y)\,\Phi(x,-x),\qquad
 \Phi(x,-x)=G(x)z^{2x}.
\tag{8}
$$
第一式由定义。第二式取对数，用 $J(6x-1)=J(6x)$ 后，直接有
$$
 \log\Phi(x,-x)-\log G(x)=
 3\big[J(c+3x)+J(3x)-J(6x)\big]=-12x l(2)=2x\log z .
$$
这里用了[三进奇偶拆分式](../pi_three_alt/quotient.md) $J(c+3x)=J(6x)-J(3x)-4x l(2)$，$l(2)=\tfrac12\log4$。由 (7)、(8) 和抽因子得
$$
 b_{3n}(3x,0)=\phi(x,n)b_n(x,0),\qquad
 b_{3n}(3x,3x)=G(x)\phi(x,x+n)b_n(x,x).
\tag{9}
$$
等式在分式域中理解，消除可去奇点后再代值。

## 2. 公共核与足够的衰减

写 $x_r=r+1/2$，取
$$
 K=\bigcap_{r\ge0}\ker\left(f\longmapsto
             \sum_{j=0}^r c_j(x_r,x_r) f(x_r,x_r+j)\right)
                  \quad\text{于 }\mathscr A_\mathbf Q .
$$
由 $B(x_r,x_r)=A^\circ(x_r,x_r+r)=0$ 和相邻项比，有 $\mathcal D^\circ\mathscr A_\mathbf Q\subset K$。此外
$$
 f^\circ=T^\circ w^\circ+27w^\circ\in K.
\tag{10}
$$
确实，若 $f_*$ 为[前篇式 (7)](../pi_three_alt/transfer.md)的原差，(8) 给出 $f^\circ(x,y)=z^x G(x)^{-1}f_*(x,y-x)$，故 (10) 由全部终止等式成立。

**系数估计。** $\phi^\circ$ 与 $f^\circ$ 在总次数 $n$ 的系数均有赋值至少 $n/2$。

先估计 $\log\phi^\circ$。一次项为 $-28 y l(2)$，赋值为一。其余仅有奇次 $n\ge3$。写 $J(3t)=\sum a_n t^n$，则由[单位逆幂平均的估计](../pi_three_alt/quotient.md)有
$$
 \nu(a_n)\ge n-1-\nu(n(n-1)).
$$
用 (8) 后的奇偶拆分式，$\log\phi^\circ$ 的第 $n$ 次齐次部分为
$$
 a_n\left[
 (2^n-2)\sum_i (y+\eta_i x)^n
       +\sum_i (y+\eta_i x)^n-\sum_i (y+\theta_i x)^n\right].
$$
第一项的 $2^n-2$ 带来 $1+\nu(n-1)$ 位。后两组可按 $\eta_i\equiv\theta_j\bmod3$ 配对，因为两表模三的多重集相同。每对 $n$ 次幂之差被 $3^{1+\nu(n)}$ 整除，对 $a^n-(a+3b)^n$ 用二项式展开，$k$ 次项的赋值至少 $k+\nu(n)-\nu(k)$。故整个齐次部分的赋值至少
$$
 n-\max\{\nu(n),\nu(n-1)\}\ge(n+1)/2.
$$
最后一式由 $3^e\ge 2e+1$ 得到。对数取指数时，含 $j$ 个因子的项除以 $j!$ 至多损失 $j/2$ 位，故 $\phi^\circ$ 满足所求界。

在 $T^\circ w^\circ$ 的三项内和中，$c_i(3x,3y)$ 的分母常数是单位，$w^\circ$ 可先作整平移再代入 $3x,3y$，故总次数 $n$ 的系数至少有 $n$ 位。$27w^\circ$ 的同次系数赋值至少 $3+\frac32\max(0,n-3)$，因为 $\nu(\log z)=2$。这就得到 (10) 的系数界。

## 3. 奇偶切换会补回一位

写 $s=y-1/4,\ t=y+1/4$。有
$$
 \begin{aligned}
 \mathcal D^\circ s^j
 &=\sum_{d=0,2,4}x^d\big[
    a_d(t+1/4)^{7-d}(t+1/2)^j
       -b_d(t-1/4)^{7-d}(t-1/2)^j\big],\\
 (a_0,a_2,a_4)&=(1,-8,16),\qquad
 (b_0,b_2,b_4)=(1,-2,1).
 \end{aligned}
\tag{11}
$$
右边的 $t$ 次数是 $j+6$，首项系数 $(2j+7)/2$ 与 $x$ 无关。如果 $k$ 与 $j$ 奇偶不同，$t^k$ 系数的每项都含 $a_d-b_d$，故是三的倍数。

沿 $t$ 降幂，从 $t^n$ 求商和余式，写为 $\mathcal D^\circ H+R$，$\deg_y R<6$。我们证明两部分中任一系数的赋值损失至多
$$
 \gamma_n=(n-6)/3+\lfloor\log_3(2n-5)\rfloor
       \quad(n\ge6),\qquad \gamma_n=0\quad(n<6).
\tag{12}
$$
展开消元过程中的加法，每条乘积依次访问若干严格递减的 $j\in[0,n-6]$，每站至多损失 $\nu(2j+7)$，每次访问之间若奇偶切换则补回至少一位。只标出其中 $\nu(2j+7)\ge1$ 的站，所有这些下标在同一个模三剩余类。相邻标记之间的间距若为三，中间就至少有一次奇偶切换，可抵掉后一个标记的第一位损失。其余间距至少为六。因此第一位累计净损失至多 $1+(n-6)/6$。更深的损失可把全区间的下标都算入，总共不超过
$$
 \sum_{i=2}^{\lfloor\log_3(2n-5)\rfloor}
 \left(\frac{n-6}{3^i}+1\right)
 \le (n-6)/6+\lfloor\log_3(2n-5)\rfloor-1.
$$
相加即 (12)。这里按 $t$ 的次数计损失，无需假设消元不增加总次数。

对 (10) 逐项使用上述除法。平移 $y=t-1/4$ 后，总次数 $n$ 系数仍有至少 $n/2$ 的赋值。因 $\gamma_n$ 单调且 $n/2-\gamma_n\to+\infty$，商和余式都在 $\mathscr A_\mathbf Q$ 中收敛。因此得到
$$
 f^\circ=\mathcal D^\circ H+R,\qquad
 R\in K,\qquad \deg_y R<6 .
\tag{13}
$$

## 4. 消去余式

先看任意 $R\in K$ 且 $\deg_y R<6$。取一个 $3^e$ 使 $F(X,Y)=3^e R(X,X+Y)$ 整。按定义 $F$ 在[前篇的公共核](../pi_three_alt/kernel.md)中。设 $v(Y)=F(0,Y)$。前篇的三项转移限制于 $X=0$ 时记为 $T_0$。由该核的六位收缩，每个 $j\ge0$ 都有 $\nu(T_0^j v)\ge6j$。由[六维商式 (12) 至 (18)](../pi_three_alt/quotient.md)，再做一次转移即可用系数衰减界控制投影 $\pi$，且对应六维矩阵 $C$ 满足
$$
 \nu(\pi(T_0^{j+1}v))\ge6j-O(1),\qquad
 \pi(T_0^{j+1}v)=C^{j+1}v,\qquad
 \nu(C^{-(j+1)})\ge-11(j+1)/2-O(1).
$$
用到 $v$ 本身为次数小于六的多项式，$\pi(v)=v$。让 $j$ 趋于无穷得 $v=0$，即 $R(0,y)=0$。因每个 $x_r\ne0$，$R/x$ 仍在 $K$ 中，重复此论证得 $R=0$。

于是 (13) 给出精确恒等式 $f^\circ=\mathcal D^\circ H$。解唯一，因 $\mathcal D^\circ H=0$ 时先置 $y=0$，得 $A^\circ(x,0)H(x,1)=0$，故 $H(x,1)=0$。依次置 $y=1,2,\ldots$ 即得 $H$ 在全部正整数 $y$ 处为零，由解析唯一性 $H=0$。$f^\circ,\mathcal D^\circ$ 都关于 $x$ 偶，故所得 $H$ 也偶。

写
$$
 \boxed{\displaystyle L=\frac{H}{3^7 z^y\phi},\qquad
          Tw+27w=3^7\mathcal D(\phi L).}
\tag{14}
$$
[下一篇](certificate.md)证明 $L=3(y+1/2)U$，确定 $U\bmod9$，再回到两个原始截断。
