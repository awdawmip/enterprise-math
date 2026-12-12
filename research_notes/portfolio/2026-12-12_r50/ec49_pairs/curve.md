# 固定临界参数时的覆盖界

取[主文](README.md)的 $\lambda\to\lambda_0\in(0,\infty)$。下面的概率均来自对每个尺度上所有约分锚等权取样。先说明不需要知道素数分布的一部分。

## 1. 极限局部参数

取相互独立的随机变量

- $V\in[1,2]$，密度为 $2z/3$。
- 对每个素数 $p$，$(\alpha_p,v_p)$ 在 $(\mathbb Z/p)^2\setminus\{(0,0)\}$ 上均匀。

记 $\alpha,v$ 为 $p=2,5,11$ 三组值用 CRT 合成的模 $110$ 值，$r_v(\alpha)$ 如[式 (5)](local.md)。令
$$
             Z=\frac{r_v(\alpha)}{V}
                     \prod_{p:v_p=0}(1-1/p)^{-1}.
$$
因 $\Pr(v_p=0)=1/(p+1)$，乘积几乎处处收敛，且有任意固定正阶矩。事实上每一素数的 $s$ 次矩为
$1+((1-1/p)^{-s}-1)/(p+1)=1+O_s(p^{-2})$，可用单调收敛。

由等权取约分锚，$b/B$ 与任意有限多个 $(a,b)\bmod p$ 的联合极限分布就是上面给出的各分布之积。固定相应素数的乘积 $H$。对每个允许的剩余类对，先在 $1\le a<b,\ z_1B<b\le z_2B$ 内按格点面积计数，$1\le z_1<z_2\le2$。再按 $d\mid(a,b)$ 用 Möbius 反演。只剩 $(d,H)=1$ 的项，每个的计数为
$$
       \frac{(z_2^2-z_1^2)B^2}{2H^2d^2}+O_H(B/d+1),
$$
故误差加总为 $O_H(BL)$，主项与类对无关。总锚数归一化后即得所述分布。

将乘积截在 $p\le y$ 后，$B\delta$ 的分布与各次矩可以相同方式取极限。要去掉截断，写
$$
  f(b)^s=(b/\varphi(b))^s=\sum_{d\mid b} h_s(d),\qquad
  h_s(d)=\mu^2(d)\prod_{p\mid d}\big((1-1/p)^{-s}-1\big),
$$
乘积仅取素数。丢去 $p>y$ 后的正差额在约分锚上的平均至多
$$
       O\left(\sum_{d:\exists p>y,\ p\mid d}\frac{h_s(d)}d\right)=o_y(1)
$$
对 $B$ 一致，因为每个 $b$ 至多给 $2B$ 个锚，且 $\sum h_s(d)/d$ 收敛。结合 (5) 和 $b/B\ge1$，证明 $B\delta$ 收敛于 $Z$，包括与固定局部权的混合矩收敛。分布收敛也可直接把上述一次矩尾用于有界 Lipschitz 函数。以下只需 $H$ 平方自由、$F$ 关于 $b/B$ 为分段常值的情形。

## 2. 在每个可见局部事件上使用整数不等式

记 $\mathbb E_B$ 为对 $\mathcal A_B$ 的平均。沿用符号 $F$ 表示极限中同一局部权。由 $\Pi/B\to2\lambda_0$，$m=\Pi\delta$ 对应极限 $m_0=2\lambda_0 Z$。配合主文 (2)、(3)，
$$
 \mathbb E_B(FN)\longrightarrow\mathbb E(Fm_0),\qquad
 \mathbb E_B(FN^2)\longrightarrow\mathbb E(F(m_0+m_0^2)).               \tag{17}
$$
特别地 $\mathbb E m_0=c_1\lambda_0,\ \mathbb E m_0^2=2c_2\lambda_0^2$，由[式 (8)](local.md)和[式 (14)](sparse.md)得出。这里只对 $m$ 取分布极限，(17) 没有预设 $N$ 的概率极限。

对整数 $n\ge0$ 和任意整数 $j\ge1$，
$$
       \frac{n(2j+1-n)}{j(j+1)}
          \le [n>0]\le n,\qquad [n>0]\le1.
$$
左式在 $n\ge1$ 时由 $(n-j)(n-j-1)\ge0$ 得到。若 $m_0$ 可见，最好的左侧极限为
$$
 g(m_0)=\max_{j\ge1}\frac{m_0(2j-m_0)}{j(j+1)},
 \qquad  j=\max(1,\lceil m_0\rceil)
$$
可达到最大值，比较相邻两项即可。右侧可取 $\min(1,m_0)$。

为落实这一选择，先仅用 $p\le y$，$y\ge11$，并把 $V$ 以网格 $1/\lceil y\rceil$ 近似，得到 $m_y$。令 $j_y=\max(1,\lceil m_y\rceil)$。此选择和比较 $m_y\le1$ 都只需要有限个固定局部事件。用这些事件的指示函数分别套 (17)，得到
$$
 \mathbb E\frac{m_0(2j_y-m_0)}{j_y(j_y+1)}
 \le\liminf\frac{C_B}M\le\limsup\frac{C_B}M
 \le \mathbb E\big([m_y\le1]\,m_0+[m_y>1]\big).
$$
现在令 $y\to\infty$。$m_y\to m_0$ 几乎处处，且 $m_0$ 无原子，因为 $V$ 具有密度并独立于正的分子。以 $1+2m_0+m_0^2$ 控制，支配收敛给主文 (4)。

最后，对 $t>0$ 和 $j=\lceil t\rceil$，
$$
 \frac{t(2j-t)}{j(j+1)}-\frac{t}{1+t}
  =\frac{t(j-t)(t-j+1)}{j(j+1)(1+t)} .
$$
除整数外严格为正。因此
$$
 \mathbb E g(m_0)>\mathbb E\frac{m_0}{1+m_0}
       \ge\frac{(\mathbb E m_0)^2}{\mathbb E(m_0+m_0^2)}.
$$
最后一步为 Cauchy。这给出了相对于只使用无权两矩的严格改进。
