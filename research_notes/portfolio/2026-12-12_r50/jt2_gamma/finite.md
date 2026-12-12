# 两种对偶权的有限精度加强

[极限证明](limit.md) 已足以确定 $c_\infty$。这里进一步将两个极限各自提高到逐层同余。仍令 $N=p^d,\ M=N/p,\ p>3,\ d\ge1$。沿用 [极限证明](limit.md) 的全部记号。

**定理。** 设 $m_+=3,\ m_-=6$，则
$$
 \boxed{\frac{S_N(v_\sigma)-\varepsilon S_M(v_\sigma)}{N^2 C_N}
 \equiv -m_\sigma\varepsilon^d H_d \pmod{p^d}.}
 \tag{21}
$$
特别地，两种差在 $N^2$ 之后都能再读 $d$ 位。$C_N$ 是单位，因为 $C_1=2/9$ 且各相邻层之比 $V_N$ 都是单位。第二种权可能有分母被 $p$ 整除，取值时保持有理数，或将单位部分及赋值分开。

## 1　带精度的加权求和

称函数 $F$ 满足本节的整性条件，当对每个 $i\in\{0,\ldots,p-1\}$ 都有
$$
 F(i+py)=F(i)+p d_i y+p^2 R_i(y),
 \qquad F(i),d_i\in\mathbf Z_p,\quad R_i\in\mathbf Z_p\langle y\rangle.
 \tag{22}
$$
则下列两个条件各自保证相应符号的 $\mathcal B_{N,\sigma}(F)\in p^d\mathbf Z_p$。

* $\sigma=1$，且 $F(-1-x)=-F(x)$。
* $\sigma=-1$，且 $\sum_{i=0}^{p-1} F(i)\equiv0\bmod p$。

确实，由 [式 (16) 之前的拆积](limit.md)，
$$
 \mathcal B_{N,\sigma}(F)
 \equiv p\mathcal B_{M,\sigma}(F_1)\pmod{p^d},
 \qquad
 F_1(y)=\frac1p\sum_{i=0}^{p-1}(-\sigma)^i F(i+py).
$$

两种情形的常数和都为零模 $p$。第一种用 $i\mapsto p-1-i$ 及 (22)。所以 $F_1\in\mathbf Z_p\langle y\rangle$，并且模 $p$ 至多一次。任何整系数限制幂级数都满足 (22)，第一种情形的反射性也由同一换元保持。第二种情形只需注意一次及以下多项式在全体剩余类上的和为零模 $p$。这样可以反复应用上式，直到 $M=1$，结论成立。

## 2　把局部解析界提高到整数界

对任意 $c\in\mathbf Z_p$，$H(c+py),J(c+py)$ 的次数 $k$ 系数赋值均至少为 $\min(k,3)$。按 (12) 的构造，先令 $c=0,\ldots,p-1$。末尾的部分块逐项直接满足该界。对于所有完整块，在取离散原函数前，次数 $\ell\ge3$ 的项经过求和后赋值至少
$$
 \ell-v_p(\ell)-\lfloor\log_p(\ell+1)\rfloor\ge3.
$$
$\ell=1,2$ 的项各至少多一个 $p$，因为整块逆幂和的指数只会是 $1,2,3$，都小于 $p-1$。这补足求和时次数增加的一阶。$\ell=0$ 时，$H$ 的整块逆元和为零模 $p$，$J$ 则因 $l$ 的每一值均在 $p\mathbf Z_p$ 内。对其他 $c$，平移 $y$ 不破坏这些界。

由此 (15)、(16) 的两个 $O(N^3)$ 实际都属于 $p^{3d}\mathbf Z_p$。在 (15) 中对三次及以上的项用 $y=p^{d-1}$，在 (16) 中直接用对数展开。另由 $H$ 的系数界，各 $K_\alpha$ 及 [提取首项](interpolation.md) 中所用的 $U=V/x$ 均满足 (22)。

具体地，除数在相应支上为单位时，其倒数的 $k$ 次项含 $p^k$。除数落在 $p\mathbf Z_p$ 内时，在零点将分子平移成无常数项的级数，然后除去 $py$，只损失一次幂和一位精度。[极限证明](limit.md) 中 $V$ 由 $H$ 的有限个整仿射代入及加减得到，常数 $c$ 也整，所以同样适用。

在 (18) 中，指数二次及以上项除去 $N(j+\alpha)$ 后的误差确实属于 $p^d\mathbf Z_p$。这是因为 $D_j=(j+\alpha)K_\alpha(j)$ 且 $K_\alpha(j)$ 整，另有 $v_p(j+\alpha)\le d$。合并 (18)、(19) 和 [求和分部公式 (9)](interpolation.md)，(21) 左侧同余于
$$
 V'(0)-\mathcal B_{N,\sigma}(F),\qquad
 F(x)=U(x)-\sigma U(x+1)+2\sum_{\alpha=a,b}
             \lambda_{\sigma,\alpha} K_\alpha(x)\pmod{p^d}.
$$
$F$ 满足 (22)。$\sigma=1$ 时 $F(-1-x)=-F(x)$，第一节已经给出结论。$\sigma=-1$ 时还需证明剩余类总和为零模 $p$，只用偶对称性不能直接得到全部精度。

## 3　负号下的剩余类总和

以下都在 $\mathbf F_p$ 中计算。令 $s$ 在 $0,\ldots,p-1$ 间取值，写
$$
 D_s=\sum_{\substack{0\le i<p\\i\ne s}}\frac{H(i)}{i-s}.
$$
$D_0=0$，因为 $\sum_{i=1}^{p-1}H(i)/i$ 是整段调和和的平方与逆平方和之和的一半。将下标循环平移一位，用 $H(i+1)-H(i)=h(i+1)$ 及 $H(0)\equiv H(p-1)\equiv0$，对 $0\le s<p-1$ 得
$$
 D_{s+1}-D_s=\sum_{u\ne0,s+1}\frac{1}{u(u-s-1)}
             =\frac{2}{(s+1)^2}
$$
其中末步为部分分式。故 $D_s=-2H'(s)$。

$\sigma=-1$ 时 $U(0)=V'(0)=6H'(-a)$。对 $1\le i<p$，
$$
 U(i)=-\frac3i\sum_{j=0}^{i-1}(h(j+a)-h(j+b)).
$$
交换有限和，并用 $\sum_{i=j+1}^{p-1}i^{-1}=-H(j)$，得到
$$
 \sum_{i=0}^{p-1}U(i)
   =6H'(-a)+3(D_{i_a}-D_{i_b})
   =-6H'(-a).
$$
这里利用了 (14) 之前 $H'$ 的同余保持性，及 $H'(-b)=-H'(-a)$。而 (22) 给出 $K_\alpha(i_\alpha)\equiv K_\alpha(-\alpha)=H'(-\alpha)\bmod p$，其余剩余类上的取值为零。所以
$$
 \sum_{i=0}^{p-1}\sum_{\alpha=a,b}\lambda_{-,\alpha}K_\alpha(i)
        =3(H'(-a)-H'(-b))=6H'(-a).
$$
两项相消，$\sum_i F(i)=0$。由第一节和 (14)，(21) 也对 $\sigma=-1$ 成立。
