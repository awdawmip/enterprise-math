# $p=5$ 的四维商

本篇与 [参数提升](lifting.md) 专用于 $p=5$。沿用 [两变量差分](transfer.md) 的 (1)–(7)。两种族中 $z\equiv1\bmod5$，故 $z^Y=\exp(Y\log z)\in1+5\mathbf Z_5\langle Y\rangle$，其 $Y^n$ 系数赋值至少 $3n/4$。定义
$$
 f^\circ=z^Y f,\qquad
 \mathcal D^\circ h=A_0(X,Y)h(X,Y+1)-B(X,Y)h(X,Y).
$$
有 $z^Y\mathcal D h=\mathcal D^\circ(z^Y h)$。记 $\mathscr K^\circ=z^Y\mathscr K$，它正是将定义公共核的各个 $b_n(X)$ 换成 $b_n^\circ(X)=b_n(X)/z^n$ 后所得的核。

在 $X=0$，令 $D_0$ 为 $\mathcal D^\circ$ 的一变量限制，$T$ 为 $z^Y\mathcal L z^{-Y}$ 的一变量限制。于是
$$
 D_0 h=A_0(0,Y)h(Y+1)-Y^5h(Y).
$$
$T$ 正是 [整块转移](../pi_power/block.md) 的一变量 $z=1$ 版，因为 $G(0)=1$，$z^{-(p-1)Y}$ 从 $\Phi(0,Y)$ 中消去基数带来的单位。记该版的单位为 $\Phi^\circ(Y)$。由 (6) 的证明及 (8) 中的直接相消，有
$$
 \begin{aligned}
 \nu([Y^j]Tg)&\ge\nu(g)+5j/8,\\
 T D_0 h &=5^5 D_0\big(\Phi^\circ(Y)h(5Y)\big).
 \end{aligned}
 \tag{18}
$$
在这里和下文，允许先统一乘一个五的幂使限制幂级数的系数整，再除回去。

## 1　按 $Y$ 降阶所需的精度

$D_0Y^j$ 的次数是 $j+4$，首项系数是 $j+5/2$。因此每个多项式有唯一分解
$$
 g=P+D_0h,\qquad \deg P<4,\qquad \pi(g)=P.
 \tag{19}
$$
系数在 $\mathbf Q_5$ 中。一般不能无损地做此除法。对 $Y^n$ 的全程，写
$$
 \beta_n=\sum_{0\le j\le n-4}v_5(2j+5).
$$
则 $P,h$ 的系数赋值至少为 $-\beta_n$。每步按最高次数降一，只需将相应的首项系数除一次。并且
$$
 \beta_n\le n/3,\qquad
 \beta_n\le n/4+O(\log(n+2)).
 \tag{20}
$$
确实，$n\ge4$ 时令 $r=\lfloor\log_5(2n-3)\rfloor$，则
$$
 \beta_n
 \le\sum_{i=1}^r\left(\frac{2n-3}{2\cdot5^i}+\frac12\right)
 \le\frac{2n-3}{8}+\frac r2 .
$$
因只计算 $5,\ldots,2n-3$ 中的奇数，每隔 $2\cdot5^i$ 至多有一个相应倍数。用 $r\le n/6+3/4$ 即得 (20)，后者在 $r\ge1$ 时由 $n\ge(5^r+3)/2$ 可见。

对满足
$$
 \nu([Y^n]g)\ge\lambda n-O(1)
              \quad\text{其中 }\lambda>1/4
 \tag{21}
$$
的级数，(19) 可以逐项求和得到，$h$ 至少为限制幂级数。对任何本身满足 (21) 的 $u$，都有 $\pi(D_0u)=0$。事实上，截去 $u$ 的高次项后，平移 $Y\mapsto Y+1$ 不损失整性，一个 $Y^n$ 项经 $D_0$ 再投影的全部系数损失至多 $\beta_{n+4}$。由 (20) 高次尾部对投影的影响趋于零。

设 $\overline T$ 为四维矩阵，其第 $k$ 列为 $\pi(TY^k)$，$k=0,1,2,3$。则对满足 (21) 的 $g$，
$$
 \pi(Tg)=\overline T\,\pi(g).
 \tag{22}
$$
因为 $g=P+D_0h$，虽然目前只知 $h$ 是限制幂级数，但 $\Phi^\circ(Y)h(5Y)$ 已由 (6) 的证明满足 (21)，故 (18) 右侧的差分投影为零。

## 2　有限代数证书

下表两矩阵是 $\overline T\bmod 5^9$，按升幂基排列。
$$
 \begin{aligned}
 {\rm A}:\quad&
 \begin{pmatrix}
 230797&86216&347056&949361\\
 1870235&1791205&1058690&1927240\\
 41250&351000&1206750&729625\\
 1556250&1843125&1626250&677500
 \end{pmatrix},\\[2mm]
 {\rm B}:\quad&
 \begin{pmatrix}
 1622620&166820&1137097&1562026\\
 816125&1597275&471050&1059155\\
 1632250&566625&1279500&1699000\\
 0&1950625&1250&1360000
 \end{pmatrix}.
 \end{aligned}
$$

为给出可逐步检验的计算，记 $c_i^\circ=b_i(0)/z^i$。对 $k=0,1,2,3$，先在非负整数 $s=0,\ldots,31$ 取精确有理值
$$
 (TY^k)(s)=\sum_{i=0}^4\frac{c_{5s+i}^\circ}{c_s^\circ}(5s+i)^k.
$$
这是从 (1) 剥去基数后的分块公式。取次数小于 32 的插值多项式，再用 (19) 精确除法，最后取模 $5^9$。

**误差说明。** 对任意 $n\ge32$，单项式 $Y^n$ 的插值多项式就是模首一多项式 $\prod_{s<32}(Y-s)$ 的余式，故系数整。将原项及其插值项各自投影，分别至多损失 $\beta_n,\beta_{31}$ 位。因此用 (18) 得截断造成的每一项误差的赋值下界为
$$
 5n/8-\beta_n\ge 7n/24\ge 9 .
$$
对 $n<32$ 插值无误差。这里还可见矩阵本身是五进整的。

[residues.py](residues.py) 中的 `resonance` 实现上述计算，并穷举全部子式。两矩阵的 $1,2,3,4$ 阶子式的最低赋值依次为 $0,1,4,8$，每阶均小于九。[输出](checked.json) 列出达到最低赋值的具体行列。于是两者初等因子赋值均为
$$
 \boxed{0,\ 1,\ 3,\ 4.}
 \tag{23}
$$
特别地，$\overline T$ 在 $\mathbf Q_5$ 上可逆，$\overline T^{-1}$ 的系数赋值下界为 $-4$。

## 3　公共核的标量限制

取 $f^\circ\in\mathscr K^\circ\otimes\mathbf Q_5$。若 $g(Y)=f^\circ(0,Y)$ 满足 (21)，则
$$
 \boxed{\pi(g)=0.}
 \tag{24}
$$
确实，先将 $f^\circ$ 乘固定的 $5$ 的幂使其整。由 (2)，$\nu(T^{j-1}g)\ge5(j-1)$。再用 (18)、(20)，
$$
 \nu(\pi(T^j g))
 \ge5(j-1)+\inf_{n\ge0}(5n/8-\beta_n)
 =5(j-1).
$$
另一方面，若 $\pi(g)\ne0$，由 (22)、(23)，$\nu(\pi(T^j g))\le\nu(\pi(g))+4j$。取充分大 $j$ 矛盾。这项结论没有要求整个公共核都满足同一个过收敛界，只约束其 $X=0$ 的取值。
