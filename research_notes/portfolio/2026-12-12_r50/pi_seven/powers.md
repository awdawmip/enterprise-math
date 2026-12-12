# Gourevitch 权在全部幂次和整倍截断下的同余

令
$$
 b_n=\binom{2n}n^7/2^{20n},\quad
 w_0(n)=168n^3+76n^2+14n+1,\quad
 W_N=\sum_{n=0}^{N-1}b_n w_0(n).
$$
**定理三。** 对所有素数 $p\ge5$ 及正整数 $a,N$，有
$$
 \boxed{\displaystyle
 W_{p^a N}-\chi p^3 W_{p^{a-1}N}\in p^{7a}\mathbf Z_p,\qquad
 \chi=(-1)^{(p-1)/2}.}
 \tag{14}
$$
本篇取 $p\ge5$，包括 $z-1$ 非单位的 $p=7$。只需 [终止和 (3)](wz.md)，无需对无限级数求值。

## 1　整块转移

沿用 [整块转移](../pi_power/block.md) 的定义，取秩七，$z=1/64$，所有 $\alpha_j=1/2$，平移量为
$$
 \lambda=(-1,-1,1,1,1,3,3),\qquad
 \mu=(0,0,1,1,1,2,2).
$$
写 $\mathscr A=\mathbf Z_p\langle X,Y\rangle$。最低系数赋值记为 $\nu$。记
$$
 b_n(X,Y)=z^n\prod_{j=1}^7
       \frac{(1/2+\lambda_j X+Y)_n}{(1+\mu_j X+Y)_n}.
$$
于是 $b_n(X,0)=b_n(X)$ 正是 [式 (1)](wz.md) 的变形核，$b_n(0,0)=b_n$。令 $w(X,Y)$ 也取自该式。半参数的后继仍为半参数，故上参重排条件成立。

由整块转移得到 $\Phi\in1+p\mathscr A$，满足 $\Phi(X,0)=1$ 及
$$
 b_{pq}(pX,0)=b_q(X,0)\Phi(X,q)\qquad(q\ge0).
$$
记
$$
 Q_f(X,Y)=\sum_{i=0}^{p-1} b_i(pX,pY)f(pX,pY+i),\qquad
 \mathcal T f=\Phi Q_f .
$$
对 $f\in\mathscr A$，$Q_f$ 的总次数 $j$ 系数均被 $p^j$ 整除。又
$$
 \deg(\Phi^{\pm1}\bmod p^k)\le k-1,\qquad 1\le k\le4 .
 \tag{15}
$$
这里和下文的次数均指总次数。前述 [两变量单位积的次数证明](../pi_residue/transfer.md) 第 3 节适用于任意等长上、下参组。具体地，对 $\log\Phi$ 的编号 $\ell\ge1$ 的逆幂项，离散求和后次数至多 $\ell+1$，赋值至少 $\ell-v_p(\ell)-\lfloor\log_p(\ell+1)\rfloor$。$\ell=1,2,3$ 的整块逆幂和都多一个 $p$，所以实际下界为 $2,3,4$。$\ell\ge4$ 时唯一需要补到四的两处是 $p=5$ 的 $\ell=4,5$。前者只有 $Y^4$ 项的离散原函数可能损失一位，七条上参和七条下参单位四次逆幂和模五相同。后者每一条单位五次逆幂和都为零模五。再计入一次项 $Y\log K$ 并取指数，得到 (15)。四次及以上的乘积除以阶乘后赋值仍至少为四。

## 2　精确伸缩与归一化

置 $h=(p-1)/2,\ m'=pm+h,\ x_m=m+1/2$。注意 $x_{m'}=p x_m$。记 $S_m=S(x_m)$。我们证明
$$
 \boxed{S_{m'}=\chi p^3 G(x_m) S_m,}
 \qquad
 G\in1+p\mathbf Z_p\langle X\rangle,\quad G(0)=1,\quad
 \deg(G^{\pm1}\bmod p^k)\le k-1\quad(1\le k\le4).
 \tag{16}
$$

写 $U(n)=\prod_{1\le j\le n,\ p\nmid j}j$。由 [式 (3)](wz.md)，
$$
 \frac{S_{m'}}{S_m}
 =p^3\frac{U(2m')^5}{U(m')^4 U(3m'+1)^2}.
 \tag{17}
$$
确实，$2m'=p(2m+1)-1,\ 3m'+1=p(3m+1)+h$，剥去 $p$ 倍数后，$p$ 的显式次数为 $5+5(2m)-4m-2(3m+1)=3$。整块单位积等于 $-1$ 模 $p$，用 $(h!)^2\equiv(-1)^{h+1}\bmod p$，(17) 里的单位比模 $p$ 为 $-1/(h!)^6=\chi$。

取 [离散原函数](../jt2_gamma/limit.md) 中的 $J$，即对正整数 $n$ 有 $J(n)=\log_p U(n)$，单位对数杀去单位的有限阶部分。由 $J(-1-x)=-J(x)$，$J(pX-1)=J(pX)$，可取
$$
 G(X)=\exp\left(
 5J(2pX)-4J(-1/2+pX)-2J(-1/2+3pX)\right).
 \tag{18}
$$
在 $X=x_m$ 时，指数正是 (17) 中单位比的对数。指数映射选取同余于一模 $p$ 的分支，因此 (16) 中的 $\chi$ 必须保留。$J(0)=J(-1/2)=0$，故 $G(0)=1$。

还需控制 (18) 的次数，特别是 $p=5$ 的五次项。由 [原函数界 (4)](../gauss_dual/central.md)，$J(c+py)$ 的 $y^j$ 系数赋值至少为 $\min(j,3)$，$j\ge6$ 时至少为四。$c=0,-1/2$ 时都只有奇次项。若 $p\ge7$，五次项也被 $p^4$ 整除，见该文 (5) 的证明。若 $p=5$，写 $-1/2=h-p/2$，则
$$
 J(-1/2+py)=J(p(y-1/2))+
        \sum_{i=1}^h\log_p(i+p(y-1/2)).
$$
后面各对数的五次系数都含 $p^4$。首项作平移时，六次以上各项也都含 $p^4$。故两支的 $y^5$ 系数模 $p^4$ 相同。它在 (18) 指数中乘以
$$
 5\cdot2^5-4-2\cdot3^5=-330\equiv0\bmod5 ,
$$
正好补足一位。取正负指数后即得 (16) 的所有次数界。

## 3　公共核的有限代数引理

令
$$
 \Lambda_m(f)=\sum_{q=0}^m b_q(x_m) f(x_m,q),\qquad
 \mathscr K=\bigcap_{m\ge0}\ker\Lambda_m\subset\mathscr A.
$$
泛函在 $\mathbf Q_p$ 中取值，所以 $\mathscr K$ 对除去公共 $p$ 因子封闭。

**引理。** 若 $f\in\mathscr K$ 且 $f\bmod p$ 总次数至多六，则 $f\in p\mathscr K$。

只用 $m=0,\ldots,49$ 的泛函。把每个 $b_q(x_m)$ 向量乘同一非零有理数化成互素整数向量。按 [秩五有限代数方法](../pi_power/rank5.md) 将各行作用在
$$
 e_{ij}=(X-1/2)^{\underline i}Y^{\underline j},\qquad
 0\le i,j<50,\qquad
 t^{\underline i}=\prod_{k=0}^{i-1}(t-k)
$$
上。按 $i+j$ 递增、同度按 $i$ 递增排列，共 2500 列，前 28 列是总次数至多六的基。该基与普通幂基双向按次数三角变换，系数都在 $\mathbf Z_p$。下标 $i\ge50$ 或 $j\ge50$ 的基元在全部采样点都为零。因此，任何行的有理组合只要在 2500 列上都取整值，就把 $\mathscr A$ 映到 $\mathbf Z_p$。这先对多项式成立，再按连续性延拓。这样的行可以作用在 $f\bmod p$ 上，并且在公共核上为零。

**大素数。** 取前 28 列与连续 28 行，首行 $m=0,\ldots,22$。这 23 个行列式的最大公因数为
$$
 2^{129}3^{58}5^{24}7^{21}11^{10}13^6 17^5 19^3 .
$$
故 $p\ge23$ 时前 28 列模 $p$ 满秩。

**小素数。** 逐行消去前面保存的主元模 $p$ 的余数。如果全行 2500 个坐标都能被 $p$ 整除，就将全行除以 $p$，再消去已保存的主元。否则取最左边非零模 $p$ 的坐标为新主元，乘整数使其等于一模 $p$ 后保存。始终先处理全部坐标，故除以 $p$ 后仍是上述允许的取整泛函。前 28 列全部成为主元所需的初始行数如下。

| $p$ | 5 | 7 | 11 | 13 | 17 | 19 |
|---|---:|---:|---:|---:|---:|---:|
| 行数 | 36 | 28 | 33 | 30 | 28 | 28 |

[复算程序](powers.py) 以整数无损消元计算 [全部子式、主元序列与整除次数](powers.json)。基的端项用 [wz.py](wz.py) 直接生成，并逐行核对式 (3)。因前 28 列模 $p$ 满秩，$f\bmod p$ 的每个坐标都为零，引理得证。这里没有把模 $p$ 的函数值消失直接当作多项式系数消失。

## 4　核内每步增益

置
$$
 C=\Phi/G,\qquad \mathcal L=\mathcal T/G=C Q.
$$
由 $x_{m'}=px_m$，分块有 $\Lambda_m(\mathcal T f)=\Lambda_{m'}(f)$。左侧覆盖 $0\le n\le pm+p-1$，超过 $m'$ 的项因上参 $-m'$ 已为零。在实际求值点上所有分母都非零。由 (16)，
$$
 \mathcal L\mathscr K\subset\mathscr K,\qquad
 \mathcal L w-\chi p^3 w\in\mathscr K.
$$
对 $g=\mathcal L f,\ f\in\mathscr K$ 或 $g=\mathcal L w-\chi p^3 w$，两种情形均有
$$
 \deg(C^{-1}g\bmod p^7)\le6 .
$$
第一种情形直接用 $Q_f$ 的次数界。第二种情形的附加项为 $-\chi p^3 w C^{-1}$，只需 $C^{-1}\bmod p^4$ 次数至多三。由 (15)、(16) 可得，因为两者的模 $p^k$ 界在 $1\le k\le4$ 同时成立，所以乘法也保持这些界。

若 $\nu(g)=j<7$，则 $g/p^j\in\mathscr K$，其模 $p$ 值等于 $C^{-1}g/p^j\bmod p$，即为一个非零六次或以下多项式，与引理矛盾。于是
$$
 \boxed{\mathcal L\mathscr K\subset p^7\mathscr K,\qquad
        \mathcal Lw-\chi p^3w\in p^7\mathscr K .}
 \tag{19}
$$
归纳得
$$
 \mathcal L^a w-\chi p^3\mathcal L^{a-1}w\in p^{7a}\mathscr K .
 \tag{20}
$$
最后，$G(0)=1$，所以对 $M_N(f)=\sum_{n<N} b_n f(0,n)$ 有 $M_N(\mathcal L f)=M_{pN}(f)$。全部 $b_n$ 都在 $\mathbf Z_p$ 内，将 $M_N$ 作用到 (20) 即得 (14)。
