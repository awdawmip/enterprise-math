# 两个秩五族的精确终止恒等式与五位增益

以下两个选择都取 $p\ge5$。沿用 [整块转移](block.md) 的 (1)–(10)。置 $r=5$，下参是三个 $1$ 和两个 $1+X$。上参、基数与权如下。

| 族 | 五个上参 | $z$ | $w(X,n)$ |
|---|---|---:|---|
| A | 三个 $1/2$，$1/4-X/2,\ 3/4-X/2$ | $1/16$ | $120n^2+(34+84X)n+3+10X$ |
| B | 三个 $1/2$，$1/2-X,\ 1/2+X$ | $-1/4$ | $20n^2+(8+12X)n+1+2X$ |

加上 $Y$ 即为 (1) 中平移后的参数。两族均满足 (1) 的重排要求。A 的四分母对在 $p\equiv3\bmod4$ 时交换，平移系数相同。

**定理一。** 定义 $W_N=M_N(w)$。两族对任意正整数 $a,N$ 均满足
$$
 \boxed{W_{p^a N}-p^2 W_{p^{a-1}N}\in p^{5a}\mathbf Z_p.}
 \tag{11}
$$
证明还给出逐系数的算子同余 (18)。两族对 $a=N=1,p=5$ 的差都恰有五个 5 因子。B 对 $a=N=1,p=3$ 的差赋值仅四，不能把同一全称式向下扩一个素数。A 对 $p=3,a=N=1$ 的结论可沿用 Zudilin 定理二，本篇不处理 A 在 3 处的所有层。

## 1　精确终止

写 $b_n(X)=b_n(X,0)$，$x_m=m+1/2$，$m=0,1,\ldots$。此时 A 的两个可变上参合起来的积为 $4^{-n}(-m)_{2n}$，B 有 $(-m)_n$。实际支持分别为 $0\le n\le\lfloor m/2\rfloor$ 和 $0\le n\le m$，均无分母零点。置 $t_m=(1/2)_m/m!$。我们将用恒等式
$$
 S_m=\sum_{n=0}^m b_n(x_m)w(x_m,n)
      =s\, (2m+1)^2 t_m^2,
 \qquad s_A=8,\quad s_B=2 .
 \tag{12}
$$
其 WZ 对取自 [Guillera，arXiv:1104.0396，式 (14) 与 (18) 的证明](https://arxiv.org/pdf/1104.0396)，也可比较 [Zudilin，arXiv:0805.2788，定理二和文末 WZ 对](https://arxiv.org/pdf/0805.2788)。这里用正半整数参数平移，归一化与端点单独证明。

取 $h(X)=(X+1/2)^2/(X+1)^2$，$\ell=n+X+1$。用下表的 $t,\rho,u,\sigma,C$ 记
$$
 E_n(X)=b_n(X)\,C n^3/t.
$$

| 族 | $t$ | $\rho$ | $u$ | $\sigma$ | $C$ |
|---|---|---|---|---:|---:|
| A | $2n-X-1/2$ | $(X+1/2)^3$ | $2n+1/2-X$ | $1$ | $256$ |
| B | $n-X-1/2$ | $(X+1/2)^2(n+X+1/2)$ | $n+X+1/2$ | $-1$ | $16$ |

有
$$
 h(X)b_n(X+1)w(X+1,n)-b_n(X)w(X,n)=E_{n+1}(X)-E_n(X).
 \tag{13}
$$
除以 $b_n(X)$ 再乘 $t\ell^2$ 后，就是
$$
 -\rho w(X+1,n)-t\ell^2 w(X,n)
   =4\sigma(n+1/2)^3u t-C n^3\ell^2 .
$$
这是两个逐变量次数至多五的多项式。可直接展开或用 [36 点有理插值](verify.py) 核查。分母 $t$ 在 $n\ge1$ 时恰为 $b_n(X)$ 的分子末因子或其常数倍，先约去再取值。$E_0=0$，$E_{m+2}(x_m)=0$。将 (13) 对 $0\le n\le m+1$ 求和得 $h(x_m)S_{m+1}=S_m$。用 $S_0=s$ 就得 (12)。

## 2　同比例伸缩

令 $h_0=(p-1)/2,\ m'=pm+h_0$。则 $x_{m'}=p x_m$。我们需要一个 $G\in1+p\mathbf Z_p\langle X\rangle$ 使得
$$
 S_{m'}=p^2 G(x_m)S_m,\qquad
 G(0)=1,\qquad \deg(G^{\pm1}\bmod p^3)\le2.
 \tag{14}
$$
将 $t_{m'}$ 写成 $1,\ldots,p(2m+1)-1$ 中奇数相乘除以偶数相乘，抽出 $p$ 倍数后正好约掉 $t_m$。余下的偶数 $2j$ 与奇数 $p(2m+1)-2j$ 对应，故
$$
 \left(\frac{t_{m'}}{t_m}\right)^2
   =\prod_{\substack{1\le j\le pm+h_0\\p\nmid j}}
      (1-p x_m/j)^2 .
$$

取 $m=X-1/2$。以 [离散原函数](block.md) 的 $P_l$ 构造
$$
 H_d(m)=
 \sum_{u=1}^{p-1}\sum_{l\ge0}
 \binom{-d}l p^l u^{-d-l}P_l(m)
 +\sum_{u=1}^{h_0}(u+pm)^{-d}.
$$
对非负整数 $m$，这就是上式全部 $j^{-d}$ 的和。第 $l$ 项系数赋值至少 $l-\lfloor\log_p(l+1)\rfloor$，故为整系数限制幂级数。$H_1$ 模 $p^2$ 至多一次，因为 $l=1$ 的整块逆平方和为零模 $p$。$H_2\equiv0\bmod p$，用到了半块逆平方和也为零模 $p$。于是
$$
 G(X)=\exp\left(-2\sum_{d\ge1}\frac{p^d X^d}{d}H_d(X-1/2)\right)
$$
给出 (14)。这里对 $d\ge3$ 用 $d-v_p(d)\ge3$。$(2m'+1)^2=p^2(2m+1)^2$ 给出的 $p^2$ 正是所需非单位因子。

## 3　公共核中没有模 $p$ 非零的四次及以下多项式

置 $\mathscr A=\mathbf Z_p\langle X,Y\rangle$，定义
$$
 \Lambda_m(f)=\sum_{q=0}^{m}b_q(x_m) f(x_m,q),\qquad
 \mathscr K=\bigcap_{m\ge0}\ker\Lambda_m .
$$
允许 $\Lambda_m$ 的取值在 $\mathbf Q_p$ 内。若 $p f\in\mathscr K$ 且 $f\in\mathscr A$，则 $f\in\mathscr K$。

**有限代数引理。** 若 $f\in\mathscr K$ 且 $f\bmod p$ 总次数至多四，则 $f\in p\mathscr K$。

只用 $0\le m<30$。每一行先将 $(b_q(x_m))_{0\le q\le m}$ 化为互素整数向量，再作用于降阶乘基
$$
 B_{ij}=(X-1/2)^{\underline i}Y^{\underline j},
 \qquad 0\le i,j<30,\quad
 t^{\underline i}=\prod_{l=0}^{i-1}(t-l).
$$
按 $i+j$ 递增，同度按 $i$ 递增。多项式的该基与普通幂基之间是双向 $p$ 整的三角变换，且所有 $i\ge30$ 或 $j\ge30$ 的基元在所用点上都为零。因此任一行的有理线性组合只要在 **900 个坐标** 上均为 $p$ 整，便将 $\mathscr A$ 映到 $\mathbf Z_p$。这先对多项式成立，再用有限点求值的连续性。此时方可直接作用于 $f\bmod p$。

取前 15 列和连续 15 行，首行 $m=0,\ldots,15$。这 16 个行列式的最大公因数为

| 族 | 最大公因数 |
|---|---|
| A | $2^{96}3^{31}5^9 7^9$ |
| B | $2^{181}3^{21}5^{16}7^5 11^2$ |

故 $p\ge13$ 时前 15 列模 $p$ 满秩。对 $5,7,11$，按 $m$ 递增依次处理全行，减去已保存行的整数倍，使之前各主元位都为零模 $p$。当全部 900 坐标都能被 $p$ 整除时，将全行除以 $p$ 再消元。否则取首个非零模 $p$ 的位置作主元，乘整数使该处为一模 $p$ 并保存。各行均为原泛函的有理组合，始终在 $\mathscr K$ 上为零。达到前 15 列满秩时用到的初始行数如下。

| 族 | $p=5$ | $p=7$ | $p=11$ |
|---|---:|---:|---:|
| A | 26 | 29 | 15 |
| B | 22 | 24 | 16 |

[计算程序](verify.py) 用整数精确除法给出 [子式、各主元下标与逐行除法次数](checked.json)。所取行在前 15 列模 $p$ 满秩，故 $f\bmod p$ 的全部系数为零。引理得证。

## 4　一次转移与迭代

令
$$
 C(X,Y)=\Phi(X,Y)/G(X),\qquad
 \mathcal L f=\mathcal T f/G(X)=C(X,Y)Q_f(X,Y),
$$
其中 $Q_f$ 是 (9) 中的内和。由 (2)–(3) 及 $px_m=x_{m'}$ 有
$$
 \Lambda_m(\mathcal T f)=\Lambda_{m'}(f).
 \tag{15}
$$
具体说，左边恰好覆盖 $n=pq+i$，$0\le n\le pm+p-1$。多出的 $n>m'$ 项被上参消去，A 的短支持还会更早终止。所有求值处均无实际零分母。由 (12)、(14)、(15) 得
$$
 \mathcal L(\mathscr K)\subset\mathscr K,\qquad
 \mathcal Lw-p^2 w\in\mathscr K .
 \tag{16}
$$

令 $g$ 为 (16) 中任一个核元素，即 $g=\mathcal L f$ 且 $f\in\mathscr K$，或 $g=\mathcal Lw-p^2w$。两种情形下
$$
 C^{-1}g\bmod p^5
 \quad\text{总次数均至多四}.
$$
第一种直接用 $Q_f$ 的次数 $j$ 系数属于 $p^j\mathbf Z_p$。第二种剩余项 $p^2 w C^{-1}$，只需要 $C^{-1}\bmod p^3$ 总次数至多二，这由 (5)、(14) 给出。

如果 $\nu(g)=k<5$，则 $g/p^k\in\mathscr K$。由于 $C\equiv1\bmod p$，它模 $p$ 等于 $C^{-1}g/p^k\bmod p$，后者是非零的四次或以下多项式。与引理矛盾。因此
$$
 \mathcal L(\mathscr K)\subset p^5\mathscr K,\qquad
 \mathcal L w-p^2 w\in p^5\mathscr K.
 \tag{17}
$$
归纳得
$$
 \mathcal L^a w-p^2\mathcal L^{a-1}w\in p^{5a}\mathscr K .
 \tag{18}
$$
最后 $G(0)=1$，故 (10) 对 $\mathcal L$ 同样成立。取 $M_N$ 即得 (11)。

这里从 $p^2$ 到 $p^5$ 的三位增益依赖所有短和同时保持的终止恒等式，并依赖公共核在四次及以下的消失。仅有 $S_{m'}\in p^2 G(x_m)\mathbf Z_p$ 之类的整除估计不能替换 (14) 的精确乘法关系。下面的 [商空间定理](quotient.md) 会将 (18) 提升成有限秩空间中的精确特征向量等式。
