# 两层递推与高次边界的奇偶差异

取 $p\equiv17,23\bmod24$ 为素数。令
$$
 Q_N(z)=\sum_{n=0}^{N-1}
       \frac{(5/6)_n(2/3)_n}{(n!)^2} z^n,
 \qquad
 G_N(z)=\sum_{n=0}^{N-1}
       \frac{(1/2)_n(1/3)_n(2/3)_n}{(n!)^3} z^n .
$$
略写 $Q_N=Q_N(1/2)$，$L_N=3Q_N'(1/2)-5Q_N/2$。权 $L_N$ 在求和系数上即 $6n-5/2$。又记 $\theta=z\,d/dz$，
$$
 W_N=((1+6\theta)G_N)(1/2),\quad
 T_N=\left((1+6\theta)\big((1-z)Q_N(z)^2-G_N(z)\big)\right)(1/2).
$$
由 [形式解中的 Euler 对偶和对称平方](symmetric.md)，括号中的多项式从次数 $N$ 开始，且有精确等式
$$
 T_N=Q_N L_N-W_N .
 \tag{9}
$$

## 1　两步同余

对任意 $a\ge2,\ N\ge1$，有
$$
 \boxed{
 \begin{aligned}
 Q_{p^a N}+p Q_{p^{a-2}N}&\equiv0\pmod{p^{2a-1}},\\
 L_{p^a N}+p L_{p^{a-2}N}&\equiv0\pmod{p^{2a-2}}.
 \end{aligned}}
 \tag{10}
$$
对 $L_N$ 中的线性权可任换次数至多一的 $p$ 整权。两个式子都可把 $(5/6,2/3)$ 换成 $(1/6,1/3)$，同时更换相应截断项。

证明采用 [秩二转移](symmetric.md) 的记号，基数固定为 $t_0=1/2$。记 $\mathscr B=\mathbf Z_p\langle Y\rangle$。对 $e=A,B$ 和低次权 $f\in\mathbf Z_p[Y]$，$\deg f\le1$，有
$$
 \mathcal T_e f-M_e f\in p^2\mathcal D_{e'}\mathscr B .
 \tag{11}
$$
事实上 $\Phi_e\bmod p^2$ 次数至多一，且一次系数被 $p$ 整除，见 [整块转移式 (8)](../pi_power/block.md)。内和同样满足这个性质，故乘积在该模数下仍至多一次。按 $\mathcal D_{e'}$ 的首项 $-Y^2/2$ 做低次代表分解不降系数赋值，因此 (11) 成立。

由 [精确矩阵式 (1)](symmetric.md)，先后对 $e,e'$ 使用 (11)，再用交换律 (3) 得
$$
 (\mathcal T_{e'}\mathcal T_e+p)f\in p^2\mathcal D_e\mathscr B .
$$
具体地，第一次的差分余项在第二次转移后属于 $p^4\mathcal D_e\mathscr B$，第二次的余项则至少在 $p^2\mathcal D_e\mathscr B$ 内。当 $f=1$ 时，$M_e1$ 在两族中都属于 $p\mathbf Z_p[Y]$。这是因为 $M_A=P K,\ M_B=2K P^{-1}$，而 $K1=\kappa(1+12Y)$ 有 $\kappa\in p\mathbf Z_p$。所以第二次的余项也多得一个 $p$。

再按 $e,e'$ 交替继续转移 $a-2$ 次，每次在差分像上多得两个 $p$。最后以相应的 $N$ 项和取值，即得 (10)，因为每次转移都将一层 $p$ 倍截断改成上一层的截断。具体恒等式为
$$
 \sum_{n<N}2^{-n}c_{e',n}(0)\,(\mathcal T_e f)(n)
     =\sum_{n<pN}2^{-n}c_{e,n}(0)f(n).
$$
每个系数都 $p$ 整。两步后上参层别复原，所以可以相减。

## 2　精确赋值

由 (11) 在 $Y=0$ 的值，结合 $M_B1=2\kappa(1+12Y)$ 与 $M_B(6Y-5/2)=\lambda$，得到
$$
 Q_p\equiv2\kappa\bmod p^2,\qquad
 L_p\equiv\lambda\bmod p^2.
$$
所以 $v_p(Q_p)=1,\ v_p(L_p)=0$。对任意 $N$，由 $\mathcal T_B1\in p\mathscr B$ 还有 $Q_{pN}\equiv0\bmod p$。以此和 (10) 归纳得
$$
 v_p(Q_{p^a N})\ge\lceil a/2\rceil,\qquad
 v_p(L_{p^a N})\ge\lfloor a/2\rfloor .
 \tag{12}
$$
$N=1$ 时两者都是等号，具体为
$$
 \begin{aligned}
 Q_{p^{2j}}/(-p)^j&\equiv1\bmod p^2,&
 L_{p^{2j}}/(-p)^j&\equiv-5/2\bmod p,\\
 Q_{p^{2j+1}}/(-p)^j&\equiv Q_p\bmod p^4,&
 L_{p^{2j+1}}/(-p)^j&\equiv L_p\bmod p^3 .
 \end{aligned}
 \tag{13}
$$
这对 $j\ge0$ 成立。每次在偶数层 $a=2j$ 的两条误差除以 $p^j$ 后分别有 $3j-1,3j-2$ 位。奇数层 $a=2j+1$ 分别有 $3j+1,3j$ 位。从 $j=1$ 开始迭代即得 (13)。

## 3　整条高次边界

由 (9)、(12) 及 [秩三全层同余](../jt2/powers.md)，对任意 $N$，$T_{p^a N}$ 至少被 $p^a$ 整除。对 $a\ge2$，
$$
 \frac{T_{p^aN}}{p^a}
     -\frac{T_{p^{a-2}N}}{p^{a-2}}
 \in p^{a+\lceil a/2\rceil-2}\mathbf Z_p .
 \tag{14}
$$

对乘积差应用
$$
 Q_{p^aN}L_{p^aN}-p^2Q_{p^{a-2}N}L_{p^{a-2}N}
 =(Q_{p^aN}+p Q_{p^{a-2}N})L_{p^aN}
  -pQ_{p^{a-2}N}(L_{p^aN}+p L_{p^{a-2}N}).
$$
两项的赋值分别至少为 $2a-1+\lfloor a/2\rfloor$ 和 $2a-2+\lceil a/2\rceil$。而 $W$ 的单步同余为
$W_{p^aN}+pW_{p^{a-1}N}\in p^{3a}\mathbf Z_p$，两步合并后除以 $p^a$ 至少有 $2a-2$ 位。这就证明了 (14)。

特别地，$T_1=-5/2-1=-7/2$，而 $T_p\in p^2\mathbf Z_p$ 由 $Q_p L_p\equiv2\kappa\lambda=-p\bmod p^2$ 及秩三同余立得。因此
$$
 \boxed{
 \frac{T_{p^{2j}}}{p^{2j}}\equiv-\frac72\bmod p,\qquad
 \frac{T_{p^{2j+1}}}{p^{2j+2}}\equiv\frac{T_p}{p^2}\bmod p^2
 \quad(j\ge0).
 }
 \tag{15}
$$
第二式用到了首次奇数层比较 $a=3$ 的三位精度。于是偶数层的整个加权边界恰好具有赋值 $2j$，奇数层则可以直接读取第一层高次边界的两位。这里只讨论 $(1+6\theta)$ 在 $1/2$ 的加权值，未断言整个多项式的所有系数有相同的提升。
