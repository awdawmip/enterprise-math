# 退化素数 5 的二维商

本篇和[参数提升](lifting.md)只处理 $p=5$。采用同轮[秩五奇异商](../pi_residue/singular.md)的思路，重新计算本族的首项、分母损失、低维转移和有限证书。这里 $z=-4\equiv1\bmod5$，写
$$
 u^\circ=z^Y u,\qquad \mathcal D^\circ h=A(X,Y)h(X,Y+1)-B(X,Y)h(X,Y),
 \qquad \mathscr K^\circ=z^Y\mathscr K .
$$
权 $z^Y=\exp(Y\log z)$ 的第 $n$ 次系数赋值至少 $3n/4$，$z^{-Y}$ 也如此。由定义 $z^Y\mathcal D u=\mathcal D^\circ(z^Y u)$。在 $X=0$ 记
$$
 D_0 h=(Y+1/2)(Y+1/3)(Y+2/3)h(Y+1)-Y^3 h(Y)
$$
为 $\mathcal D^\circ$ 的限制。$T$ 表示 $z^Y(\mathcal T/G)z^{-Y}$ 在同一处的限制。因为 $G(0)=1$，$T$ 是去掉基数后的长 5 分块，即采用基数 1 并保留 $1/2,1/3,2/3$ 的一变量转移。其单位因子记为 $\Phi^\circ(Y)=\Phi(0,Y)z^{-4Y}$。由[交换式 (10)](transfer.md) 有
$$
 T D_0 h=5^3 D_0\big(\Phi^\circ(Y)h(5Y)\big).
\tag{26}
$$

## 1. 衰减界

用 $\nu$ 表示系数最低赋值。下列两式第二式中的 $X$ 保留为参数，
$$
 \nu([Y^n]Tg)\ge\nu(g)+5n/8,\qquad
 \nu([Y^n]z^Y F)\ge 5n/8-3 .
\tag{27}
$$
这里 $F=(\mathcal T w/G-\varepsilon p w)/p^3$。为证明，回到[整块对数的原函数](../jt2/powers.md)第 2 节。每个单位阶乘组对数中的总次数 $\ell\ge1$ 项，在对 $Y$ 取离散原函数后总次数至多 $\ell+1$，系数赋值至少
$$
 \ell-\nu(\ell)-\lfloor\log_5(\ell+1)\rfloor .
$$
这个估计还可提高到 $5(\ell+1)/8+1/4$。当 $\ell=1,2,3$，每个单位组的 $\ell$ 次逆幂和模五为零，改进后下界分别为 $2,3,4$。当 $\ell=4$，只有 $Y^4$ 的离散求和可能损失一位。该系数中三条上参与三条下参的四次逆幂和模五相消，故总下界为 4。当 $\ell=5$，五次逆幂和仍为零模五，下界为 4。$\ell=6,7$ 时 $\nu(\ell)=0$，直接代入即可。$\ell\ge8$ 用
$2\lfloor\log_5(\ell+1)\rfloor\le(3\ell-7)/8$，在分段左端 $8,24,124,\ldots$ 验证即得。整块常数取对数后在 $5\mathbf Z_5$ 内，其乘 $Y$ 的一次项也满足所需界。

取指数时 $\nu(k!)\le k/4$，故 $\Phi$ 的总次数 $n$ 系数赋值至少 $5n/8$。$\Phi^\circ$ 同样满足。块内和的总次数 $n$ 系数赋值至少为 $n$，另有 $G^{\pm1}$ 与 $Y$ 无关，而 $p w$ 在 $Y$ 上惟有零、一次项。这证明了 (27)。

## 2. 允许损失的投影

$D_0Y^j$ 的次数为 $j+2$，首项系数 $j+3/2$。对有限多项式有唯一分解
$$
 g=D_0 h+P,\qquad \deg P<2,\qquad \pi(g)=P .
$$
系数在 $\mathbf Q_5$ 中。对 $Y^n$ 的除法，商与余式最多损失
$$
 \beta_n=\sum_{0\le j\le n-2}v_5(2j+3)
 \le n/3,\qquad \beta_n\le n/4+O(\log(n+2)).
\tag{28}
$$
事实上，按最高次降幂，每个首项分母至多用一次。对 $n\ge2$，令 $r=\lfloor\log_5(2n-1)\rfloor$，数 $3,\ldots,2n-1$ 中的奇数倍可得
$\beta_n\le (2n-1)/8+r/2$。对 $n\ge5$ 有 $r\le n/6+1/4$，$r\ge2$ 时由 $n\ge(5^r+1)/2$ 见到。$n=0,\ldots,4$ 的 $\beta_n$ 分别为 $0,0,0,1,1$。

若
$$
 \nu([Y^n]g)\ge \mu n-O(1)\qquad(\mu>1/4),
\tag{29}
$$
则按单项式求和即可得到以上分解，商至少为限制幂级数。若 $u$ 本身满足 (29)，则 $\pi(D_0u)=0$，因为每项的投影总损失至多 $\beta_{n+2}$，且 $Y\mapsto Y+1$ 不降低系数的这一衰减斜率。由 (26)、(27) 得到
$$
 \pi(Tg)=\overline T\pi(g),
 \qquad \overline T=\big(\pi(T1),\,\pi(TY)\big)
$$
按升幂基记列。这里 $g$ 的商 $h$ 即使只有普通收敛性，$\Phi^\circ(Y)h(5Y)$ 也满足 (29)。

## 3. 两个初等因子与消失条件

用 $c_j=b_j/z^j=\binom{2j}j^2\binom{3j}j/108^j$。在 $s=0,\ldots,31$ 精确计算
$$
 (TY^k)(s)=\sum_{i=0}^4\frac{c_{5s+i}}{c_s}(5s+i)^k\qquad(k=0,1).
$$
分别取次数小于 32 的插值多项式，再按第 2 节中的多项式投影，得到
$$
 \overline T\equiv
 \begin{pmatrix}
 1292300 & 1932634\\
 1909100 & 660825
 \end{pmatrix}
 \pmod{5^9}.
\tag{30}
$$
见[程序](verify.py)的 `singular` 及[结果](verification.json)。对 $n\ge32$，单项式 $Y^n$ 的插值多项式即模首一多项式 $\prod_{s=0}^{31}(Y-s)$ 的余式，系数整。原项与插值项分别投影，最多损失 $\beta_n,\beta_{31}$ 位。由 (27)、(28)，造成的每项误差赋值至少 $5n/8-\beta_n\ge 7n/24\ge9$。故这是带尾界的精确有限证书。

矩阵有单位元素，行列式赋值为 2，初等因子赋值为 $0,2$。因此若 $\pi(g)\ne0$，则 $\nu(\pi(T^j g))\le\nu(\pi(g))+2j$。另一方面，若 $g(Y)=u^\circ(0,Y)$，其中 $u^\circ\in\mathscr K^\circ\otimes\mathbf Q_5$，可先乘一固定 $5$ 幂使 $u^\circ$ 整。由[公共核收缩](transfer.md)有 $\nu(T^{j-1}g)\ge3(j-1)$。由 (27)、(28) 再作用一次并投影，赋值仍至少为 $3(j-1)$。于是
$$
 \boxed{\pi\big(u^\circ(0,Y)\big)=0}
\tag{31}
$$
对所有上述 $u^\circ$ 成立，只要求其 $X=0$ 截面满足 (29)。这一条件将在[参数提升](lifting.md)中逐次使用。
