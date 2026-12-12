# 两端如何随每增加一个矩而移动

给定真实全支撑测度 $\mu$，此页先设其质量为一。$M$ 表示已知矩数，最大已知次数为 $M-1$。写
$$
 F=\int\frac{d\mu(x)}{1-zx},\quad W_M=U_M-L_M,\quad
 B_M=\frac{F-L_M}{W_M},\qquad
 s=\sqrt{1-z},\quad t=\frac{1-s}{1+s},\quad0<z<1 .
$$
$L_M,U_M$ 为[有限矩最优下端和上端](../w59radau/exact.md)。此页 $B_M$ 是实际值在区间中的位置。用 $p_j$ 表示同一前稿定义的典范矩，令 $q_j=1-2p_j$。

## 一、分母递推和两端移动量

以前稿的首一正交多项式 $P,S,F_j,G$ 记两端的分母。沿用 $Q^*(z)=z^{\deg Q}Q(1/z)$，令
$$
 l_{2d+1}=F_d^*,\quad h_{2d+1}=G_d^*,\qquad
 l_{2d}=P_d^*,\quad h_{2d}=S_{d-1}^* .
$$
于是下端分母为 $l_M$，上端分母为 $(1-z)h_M$。由前稿式 (1)，
$$
 \begin{aligned}
 h_{M+1}&=(1-p_M)l_M+p_M h_M,\\
 l_{M+1}&=(1-p_M)l_M+s^2p_M h_M.
 \end{aligned}
 \tag{1}
$$
设 $C_1=1,\ C_{M+1}=C_Mp_M(1-p_M)$，则 $W_M=C_M z^M/(s^2 l_M h_M)$。另有
$$
 L_{M+1}-L_M=\frac{p_M C_M z^M}{l_M l_{M+1}} .
$$
确实，下端分子次数至多 $\lfloor(M-1)/2\rfloor$，分母次数至多 $\lfloor M/2\rfloor$。两式通分后次数至多 $M$，从零次到 $M-1$ 次都相消。第 $M$ 次系数由下端插值误差首项给出，$M=2d$ 时为 $h(P_d)$，$M=2d+1$ 时为 $h(F_d)$，均等于 $p_M C_M$。此处 $h(P_d)$ 等表示平方范数。

写 $u_M=p_M h_M/[(1-p_M)l_M]$，则
$$
 a_M:=\frac{L_{M+1}-L_M}{W_M}=\frac{s^2u_M}{1+s^2u_M},\qquad
 b_M:=\frac{U_M-U_{M+1}}{W_M}=\frac1{1+u_M},\qquad
 c_M:=\frac{W_{M+1}}{W_M}=\frac{z u_M}{(1+u_M)(1+s^2u_M)}.
$$
只需将 (1) 代回，并用 $a_M+b_M+c_M=1$。因此 $B_M=a_M+c_MB_{M+1}$。

## 二、相位测度的每一层都有同一个严格方向

设
$$
 H_0=1,\qquad H_M=\frac{1-su_M}{1+su_M}\quad(M\ge1).
$$
由 (1)，$(l_M-sh_M)/(l_M+sh_M)=tH_{M-1}$，也包含 $l_1=h_1=1$ 的起始步。于是
$$
 \boxed{\begin{aligned}
 H_M&=\frac{q_M+tH_{M-1}}{1+q_M t H_{M-1}},\\
 c_M&=t\frac{1-H_M^2}{1-t^2H_M^2},\\
 B_M-\tfrac12&=-\frac{(1-t^2)H_M}{2(1-t^2H_M^2)}
                  +c_M(B_{M+1}-\tfrac12).
 \end{aligned}}\tag{2}
$$

现在取 $\mu=\mu_1$，即密度为 $\operatorname{atanh}\sqrt{1-x}$ 的相位测度。由[典范矩式 (5)](../w59radau/comparison.md)，对所有 $j\ge1$，
$$
 0<q_j\le2/(j+1).
$$
故 $0<H_M<1$，$0<c_M<t$。从 (2) 末行往后迭代，末项因 $0<B_j<1$ 和 $c_j<t<1$ 趋零。得到
$$
 \boxed{\qquad L_M<F<\frac{L_M+U_M}{2}<U_M .\qquad}
$$
这条严格方向对每个 $M$ 和 $0<z<1$ 都成立。把 $z$ 代入内部首模时，使用实际相位测度的额外结构，可将上界直接改为中点。若比较类仍包含同矩的所有测度，原上端仍可达，不能作此替换。

## 三、宽度的乘积常数与一致估计

由于 $W_1=z/(1-z)$，有
$$
 \frac{W_M}{t^M}
 =\frac{(1+s)^2}{s^2}\prod_{1\le j<M}
      \frac{1-H_j^2}{1-t^2H_j^2}.
$$
这是严格递减的正数列。定义其极限 $C(z)$。对任意 $j\ge2$，将 $H_j\le q_j+tH_{j-1}$ 从大约半程处迭代，得
$$
 H_j\le t^{\lfloor j/2\rfloor}
       +\frac4{j(1-t)}
 \le\frac{C_0}{js}
 \tag{3}
$$
其中 $C_0$ 为绝对常数。故固定 $0<z<1$ 时尾部对数绝对可和，$C(z)>0$。更精确地，
$$
 \log\frac{W_M}{t^MC(z)}
  =\sum_{j\ge M}
     \log\!\left(1+\frac{(1-t^2)H_j^2}{1-H_j^2}\right).
 \tag{4}
$$
当 $Ms$ 大于足够大的绝对常数时，$H_j\le1/2$ 对 $j\ge M$ 成立。又 $1-t^2\le4s$，故 (4) 为 $O(1/(Ms))$。在同一区域，(2) 末行非齐次项为 $O(1/M)$，后继倍率至多 $t$。用几何和便得
$$
 W_M=C(z)t^M\big(1+O(1/(Ms))\big),\qquad
 B_M=\tfrac12+O(1/(Ms)).
 \tag{5}
$$
量词容许 $z$ 任意趋近 0 或在 $Ms\to\infty$ 的限制下趋近 1。$C(z)$ 在 $0<z\le1/2$ 与[第八十七轮的常数](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/eightyseventh/quadrature.md)相同，因为沿偶数 $M$ 取极限即唯一确定。本文无需对外部常数求值。
