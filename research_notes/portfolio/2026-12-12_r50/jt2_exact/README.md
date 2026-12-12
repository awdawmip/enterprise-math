# 秩三原始加权和的精确两变量余差

本稿把 [整块转移商的初等因子定理](../pi_power/quotient.md) 移用于 [JT2 素数幂证明](../jt2/powers.md)。结果给出了整个公共核，也使 [归一化余差的极限](../jt2/limit.md) 成为一个整系数解析函数的原点值。

设 $p>3$ 为素数，$\varepsilon=(\frac p3)$。写
$$
 \begin{aligned}
 b_n(X)&=2^{-n}\frac{(1/2+X)_n(1/3)_n(2/3)_n}
                       {(1)_n(1+X)_n(1+2X)_n},\\
 w(X,Y)&=1+6X+6Y,\qquad
 W_N(X)=\sum_{n=0}^{N-1}b_n(X)w(X,n),\\
 A(X,Y)&=(X+Y+1/2)(Y+1/3)(Y+2/3),\\
 B(X,Y)&=Y(X+Y)(2X+Y).
 \end{aligned}
$$
沿用 [JT2 素数幂证明](../jt2/powers.md) 的 $\Phi,G,C=\Phi/G,\mathcal T,\mathcal L=\varepsilon\mathcal T/G$，其中 $G(0)=\Phi(X,0)=1$。所有系数在 $\mathscr A=\mathbf Z_p\langle X,Y\rangle$ 中。定义与 [原归一化](../jt2/limit.md) 一致的差分算子
$$
 \mathcal D h=9 A(X,Y)h(X,Y+1)-18B(X,Y)h(X,Y).
$$

**定理。** 存在唯一 $L\in\mathscr A$ 满足
$$
 \mathcal T w/G-\varepsilon p w=p^3\mathcal D(CL).
 \tag{1}
$$
$L\bmod p$ 为常数。对任意 $a,N\ge1$ 有精确等式
$$
 \begin{aligned}
 & W_{p^aN}(p^aX)-
   \varepsilon p\,G(p^{a-1}X)W_{p^{a-1}N}(p^{a-1}X)\\
 &\qquad=18p^{3a} B(X,N)b_{p^aN}(p^aX)
              L(p^{a-1}X,p^{a-1}N).
 \end{aligned}
 \tag{2}
$$
这里在一变量限制幂级数的分式域内理解，允许直接代入各分母非零的 $X\in\mathbf Z_p$，包括 $X=0$。

## 公共核的完全刻画

令 $x_m=-m-1/2$，取公共核
$$
 \mathscr K=\bigcap_{m\ge0}
 \ker\left(f\mapsto\sum_{n=0}^m b_n(x_m)f(x_m,n)\right).
$$
有
$$
 \boxed{\mathscr K=\mathcal D\mathscr A.}
 \tag{3}
$$
先看右含于左。连续项由比值相消，$B(x_m,0)=A(x_m,m)=0$，故上下端也为零。这一写法在 $m=0$ 仍然有效。

对 $f\in\mathscr A$ 按 $Y$ 的次数做整除。$\mathcal D Y^j$ 的 $Y$ 最高项为 $-9Y^{j+3}$，系数是单位。故有唯一分解
$$
 f=\mathcal D h+R(X,Y),\qquad
 R\in\mathbf Z_p\langle X\rangle[Y],\quad\deg_Y R<3 .
$$
整除在有限多项式上不降系数赋值，再由连续性延拓到限制幂级数。模 $p$ 比较首项给出唯一性，详见 [一变量情形](../pi_power/quotient.md)。

若 $f\in\mathscr K$，则 $R\in\mathscr K$。在 $X=0$ 处，$\mathcal L$ 是 [一变量转移](../pi_power/block.md) 的 $\varepsilon$ 倍，参数为 $z=1/2,\ \alpha=(1/2,1/3,2/3)$，换用 $\mathcal D$ 时多出的 18 是单位。由 [JT2 的公共核收缩](../jt2/powers.md) 有
$$
 \nu\big((\mathcal L^j R)(0,Y)\big)\ge3j,
$$
其中 $\nu$ 表示最低系数赋值。若 $R(0,Y)\ne0$，则其在一变量商中的类非零。由 [初等因子定理二](../pi_power/quotient.md)，商转移初等因子恰为 $1,p,p^2$，故迭代后的商坐标赋值至多是 $\nu(R(0,Y))+2j$。整除投影不降赋值，矛盾。因此 $R(0,Y)=0$。

如今 $R/X$ 仍在 $\mathscr K$ 中，因为各 $x_m$ 都是非零有理数，原始终止泛函有精确零值。重复论证，$R$ 被每个 $X^j$ 整除，只能为零。这证明了 (3)。

## 从差分到端点

由 [JT2 的 (29) 及随后整除结论](../jt2/powers.md)，(1) 左边属于 $p^3\mathscr K$。用 (3) 与 $C$ 为单位得到唯一的 $L$。又
$$
 C^{-1}\left(\mathcal T w/G-\varepsilon p w\right)\bmod p^4
$$
总次数至多三。第一项是内和，次数 $j$ 系数被 $p^j$ 整除。第二项只需 $C^{-1}\bmod p^3$ 的二次界，见 [JT2 式 (24)、(26)](../jt2/powers.md)。于是 $\mathcal D(CL)\bmod p$ 至多三次。$\mathcal D$ 作用于任何模 $p$ 非零多项式时，总次数恰增加三，最高次齐次部分乘上 $-9Y(X+Y)(4X+Y)$。因此 $CL\bmod p$ 是常数。$C\equiv1\bmod p$，故 $L$ 也是。

由 [差分交换公式 (33)](../jt2/limit.md)
$$
 \mathcal L(\mathcal D h)=\varepsilon p^3\mathcal D\big(C(X,Y)h(pX,pY)\big).
$$
所以
$$
 \mathcal L^a w-p\mathcal L^{a-1}w
 =\varepsilon^a p^{3a}\mathcal D
 \left(L(p^{a-1}X,p^{a-1}Y)
       \prod_{j=0}^{a-1}C(p^j X,p^jY)\right).
$$
令 $M_{X,N}(f)=\sum_{n<N} b_n(X)f(X,n)$，则
$$
 M_{X,N}(\mathcal D h)=18B(X,N)b_N(X)h(X,N),\qquad
 M_{X,N}(\mathcal T f)=M_{pX,pN}(f).
$$
第一式为普通望远镜求和，第二式由 [JT2 (23)](../jt2/powers.md) 分块直接得到。将 $M_{X,N}$ 作用于前式，乘以 $\varepsilon^a\prod_{j=0}^{a-1}G(p^jX)$，再用同一分块将 $b_N(X)\prod_{j<a}\Phi(p^jX,p^jN)$ 化为 $b_{p^aN}(p^aX)$，即得 (2)。

## 极限与额外精度

原始和的规范余差满足
$$
 \frac{W_{p^aN}(0)-\varepsilon p W_{p^{a-1}N}(0)}
      {18p^{3a}N^3 b_{p^a N}(0)}
  =L(0,p^{a-1}N).
 \tag{4}
$$
即使 $p$ 整除 $N$ 或 $b_{p^aN}(0)$，右边仍然整。特别，原来的 $c_a=L(0,p^{a-1})$，$c_\infty=L(0,0)$。由 $L\bmod p$ 为常数，(4) 与 $c_\infty$ 的差属于 $p^{a+v_p(N)}\mathbf Z_p$。

对任意 $a,d\ge1$，用 $d$ 个相邻层能得到更高精度的原点值。令
$$
 u_j=p^{a-1+j},\qquad
 \omega_j=\prod_{\substack{0\le i<d\\ i\ne j}}
            \frac{-u_i}{u_j-u_i}.
$$
则 $\omega_j\in\mathbf Z_p$，且
$$
 c_\infty\equiv\sum_{j=0}^{d-1}\omega_j c_{a+j}
       \pmod {p^{1+d(a-1)+d(d-1)/2}} .
$$
确实，每个分式的分子赋值不低于分母。插值多项式就是 $L(0,Y)$ 除以 $\prod_{j<d}(Y-u_j)$ 的余式，商在 $p\mathbf Z_p\langle Y\rangle$ 内，因为 $L$ 模 $p$ 为常数。将该多项式除法的等式代入 $Y=0$ 即得结论。此推论不提供 $c_\infty$ 的特殊函数闭式。

归属为 `EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE` 的 R50 知情 Driver 作者补充，EM-DVR-3EFD0A，PORTABLE。含参除去 $X$ 的论证吸收了同组并行讨论。仍待独立核验，无正式领取、准入、状态操作或原生实验。
