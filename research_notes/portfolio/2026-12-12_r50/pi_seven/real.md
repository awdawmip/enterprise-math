# 以正实参数消去周期因子

沿用 [七个半参数的 WZ 恒等式](wz.md) 中 (1)–(7) 的记号。本篇给出 [Guillera 第 4.5 节](https://arxiv.org/pdf/2503.00570v1) 含参求和在实数 $X\ge0$ 上的另一种证明，只用正项集中与 Gamma 比值渐近。

**定理二。** 对所有实数 $X\ge0$，有
$$
 \boxed{\displaystyle
 \sum_{n=0}^\infty b_n(X)w(X,n)
 =\frac{32\,\Gamma(2X+1)^5}
        {\Gamma(X+1/2)^4\Gamma(3X+1/2)^2}.}
 \tag{8}
$$
取 $X=0$，得到 Gourevitch 的求和式
$$
 \boxed{\displaystyle
 \sum_{n=0}^\infty
  \frac{\binom{2n}{n}^{7}}{2^{20n}}
 (168n^3+76n^2+14n+1)=\frac{32}{\pi^3}.}
 \tag{9}
$$

由 (2)，$S(X)/P(X)$ 有周期一。仅靠相邻参数的比和正半整数上的等式还不能确定这个周期函数。下面对每个固定的 $\eta\in[0,1]$ 比较 $X$ 与 $X+\eta$ 的主要求和区间。

## 1　项集中在一个固定比例处

令 $a_n(X)=b_n(X)w(X,n)$。由上篇的权下界及两项相减，$X\to+\infty$ 时，
$$
 \frac{w(X,n+1)}{w(X,n)}=1+O(1/X)
$$
对所有 $n\ge0$ 一致。相邻项递推为
$$
 \begin{aligned}
 a_{n+1}(X)&=R_X(n)a_n(X),\\
 R_X(n)&=\frac{w(X,n+1)}{w(X,n)}
 \left(\frac{X+n+1/2}{X+n+1}\right)^3
 \left(\frac{(X-n-1/2)(3X+n+1/2)}{8(n+1)(2X+n+1)}\right)^2 .
 \end{aligned}
 \tag{10}
$$
这是乘法等式，在半整数情形零项之后也成立。

当 $n/X$ 在 $(0,1/2]$ 的紧子区间中，$R_X(n)$ 一致趋近于
$$
 g(n/X),\qquad
 g(t)=\left(\frac{(1-t)(3+t)}{8t(2+t)}\right)^2 .
$$
在 $0<t\le1/2$，分子递减且正，分母递增，$g(t)=1$ 的唯一解为
$$
 \tau=\frac2{\sqrt3}-1.
$$
两端的估计也可取一致。$0\le n/X\le1/2$ 时将最后一因子中的 $(n+1)/X$ 提到外面，余下的平方根因子在 $X$ 充分大时有正下界，故当 $n/X$ 足够小时 $R_X(n)$ 一致大于二。$n/X\ge1/2$ 时有
$$
 |X-n-1/2|\le n+1,\qquad
 \frac{3X+n+1/2}{2X+n+1}\le\frac32 .
$$
于是 $R_X(n)\le(1+O(1/X))9/256$。

因此，对任意固定的 $0<\epsilon<\min(\tau,1/2-\tau)$，存在与 $X$ 无关的 $q\in(0,1)$，使充分大的 $X$ 满足
$$
 R_X(n)\ge q^{-1}\quad (n/X\le\tau-\epsilon/2),\qquad
 R_X(n)\le q\quad (n/X\ge\tau+\epsilon/2).
$$
左边从 $\lfloor X(\tau-\epsilon/2)\rfloor$ 向前比较，右边从 $\lceil X(\tau+\epsilon/2)\rceil$ 向后比较。两个参照项都不超过 $S(X)$，故几何级数求和给出
$$
 \frac1{S(X)}\sum_{|n/X-\tau|\ge\epsilon}a_n(X)
    \le \frac{2}{1-q}\,q^{\epsilon X/2-2}=o(1).
 \tag{11}
$$
同一个区间 $I_X=\{n:|n/X-\tau|<\epsilon\}$ 对 $S(X+\eta)$ 也包含其总和的 $1-o(1)$。确实，充分大时 $I_X$ 包含 $|n/(X+\eta)-\tau|<\epsilon/2$ 的所有下标。由此无需在终止点附近比较单项的比值。

## 2　比较两个集中区间的和

在 $I_X$ 上 $n<X/2$，所以两组被比较的项都严格为正。记 $t=n/X$。权的比 $w(X+\eta,n)/w(X,n)=1+O(1/X)$ 在此一致成立，因为导数的增长至多二次。对固定 $d$ 和 $u\ge cX,\ c>0$，
$$
 \log(1+d/u)=d/u+O(X^{-2}).
$$
将这个实对数展开分别用于 $b_n(X+\eta)/b_n(X)$ 的各因子。第一对上参中的 $1/2-X+j$ 为负，先在比中同时变号。得到
$$
 \begin{aligned}
 \log\frac{a_n(X+\eta)}{a_n(X)}
 &=\eta\sum_{j=0}^{n-1}
 \left(\frac2{X-j-1/2}
   +\frac3{X+j+1/2}-\frac3{X+j+1}
   +\frac6{3X+j+1/2}-\frac4{2X+j+1}\right)
    +O(1/X)\\
 &=\eta\int_0^t
       \left(\frac2{1-u}+\frac6{3+u}-\frac4{2+u}\right)du+O(1/X).
 \end{aligned}
$$
中间的两项相减共为 $O(1/X)$。其余项是有界导数函数的 Riemann 和，误差对 $I_X$ 一致。于是
$$
 \frac{a_n(X+\eta)}{a_n(X)}
    =K(t)^\eta(1+O(1/X)),\qquad
 K(t)=\frac{(1+t/3)^6}{(1-t)^2(1+t/2)^4}.
 \tag{12}
$$

由 (11)，$S(X+\eta)/S(X)$ 等于 $I_X$ 上两和之比乘以 $1+o(1)$。该区间上的比值是各个 (12) 的加权平均，权非负。取上下极限，再令 $\epsilon\downarrow0$，由 $K$ 在 $\tau$ 的连续性得
$$
 \lim_{X\to\infty}\frac{S(X+\eta)}{S(X)}
 =K(\tau)^\eta
 =\left(\frac{1024}{729}\right)^\eta .
 \tag{13}
$$
最后一步使用 $\tau=2/\sqrt3-1$，代入可得 $(1+\tau/3)^3/((1-\tau)(1+\tau/2)^2)=32/27$。

## 3　回到精确值

由 Stirling 公式的直接推论 $\Gamma(x+c)/\Gamma(x)\sim x^c$，有
$$
 \frac{P(X+\eta)}{P(X)}
 \sim\frac{(2X)^{10\eta}}{X^{4\eta}(3X)^{6\eta}}
 =\left(\frac{1024}{729}\right)^\eta .
$$
结合 (13)，记 $Q=S/P$，即得 $Q(X+\eta)/Q(X)\to1$。令 $X$ 只走正整数，周期性使这个比值恒等于 $Q(\eta)/Q(0)$，故 $Q(\eta)=Q(0)$。对每个 $\eta\in[0,1]$ 都成立，由 (3) 的 $Q(1/2)=1$ 得 $Q\equiv1$。这就证明了 (8) 和 (9)。
