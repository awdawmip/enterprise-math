# 正分支高次尾项的连续两位

本节保留[主文](README.md)的 $g_M,h_M,W_M,T_M$。对任意正整数 $m$ 和 $a\ge1$，
$$
 \boxed{\displaystyle
 \frac{T_{p^a m}}{p^a}-\frac{T_{p^{a-1}m}}{p^{a-1}}
        \ \in\ p^{a+\lfloor a/2\rfloor}\mathbf Z_p.}
 \tag{34}
$$
这条关系逐层成立。其符号由正分支上 $\kappa\lambda=p$ 决定。

取[式 (18)](layers.md)中的 $e=A,X=0$，$M=p^{a-1}m$，由[矩阵式 (11)](matrix.md)
$$
 g_{pM}=\kappa h_M+O(p^{2a}),\qquad
 h_{pM}=\lambda g_M+O(p^{2a}).
$$
由[式 (17)–(19)](layers.md) 各归一化值整，故 $\kappa h_M$、$\lambda g_M$ 的赋值分别至少为 $\lceil a/2\rceil$ 和 $\lfloor a/2\rfloor$。于是
$$
 g_{pM}h_{pM}-p g_M h_M\in p^{2a+\lfloor a/2\rfloor}\mathbf Z_p.
$$
同样的估计对[式 (22)](layers.md)的 $B_a(\tau)$ 与导数权的乘积成立，前一层须取 $-\tau$。另由[秩三全层定理](../jt2/powers.md)，$W_{pM}-pW_M\in p^{3a}\mathbf Z_p$。相减再除以 $p^a$ 即得 (34)。故 $T_{p^a m}/p^a$ 收敛，第 $a$ 层的精度至少为 $a+1+\lfloor(a+1)/2\rfloor$。

令 $m=1$。$T_1=0$，从 $a=2$ 开始，(34) 右端至少含三个 $p$。因此
$$
 \frac{T_{p^a}}{p^{a+1}}\equiv\frac{T_p}{p^2}\pmod{p^2}\qquad(a\ge1).
$$
[原始端点反射](../jt2/ports.md)的输入为 $r=(p-1)/3$ 和
$$
 R_p=2\sum_{i=1}^{r/2} c_i
       \sum_{\ell=1}^i(6(i-\ell)+1)
       \frac{2^{\ell-1}((\ell-1)!)^2}{18(5/6)_\ell(2/3)_\ell}
       \pmod p .
$$
该式给出 $T_p/p^2\equiv R_p\bmod p$。只在第一层使用这条短边界式。由 $W_{p^a}/p^a\equiv1\bmod p^2$ 即得主文 (4)。这里 $g_{p^a}h_{p^a}$ 两因子分别有精确赋值 $\lceil a/2\rceil,\lfloor a/2\rfloor$，故也可用其中一个的单位部分恢复另一个。

## 首位为零的两个算例

原始二项式和可逐项按比值求到模 $p^4$。令 $d_0=e_0=1$，
$$
 d_{j+1}=d_j\frac{(6j+1)(3j+1)}{36(j+1)^2},\qquad
 e_{j+1}=e_j\frac{(2j+1)(3j+1)(3j+2)}{36(j+1)^3}.
$$
从 $j=0$ 递推到 $p-1$ 项为止，最后一次分母用 $(p-1)$ 的幂。则 $T_p$ 为
$(\sum d_j)(\sum(12j+1)d_j)-\sum(6j+1)e_j$。
两例的 $T_p/p^2\bmod p^2$ 为
$$
 \begin{array}{c|c|c}
 p & T_p/p^2 \bmod p^2 & T_p/p^3\bmod p\\\hline
 13 &104&8\\
 1171&571448&488
 \end{array}
$$
故每一层均有 $v_p(T_{p^a})=a+2$。此处只对这两个素数作这项精确赋值断言。[脚本](verify.py)另用分开记录单位和赋值的方式复算，包含分母可能有 $p$ 的高层。
