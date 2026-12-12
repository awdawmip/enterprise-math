# 只删小素数会留下多大的均值

取固定 $1/2<\theta<1$，每块用 $y=N^\theta$。以下对象仅包含普通素数，并取固定 $g=2\log 2-1$，
$$
 H_y(n)=\sum_{y<p\le n}(c_p(n)-g)\log p,\qquad
 \mathcal D_\theta(N)=N^{1-2\theta}\|H_y\|_N^2,\qquad c=1/2-g>0.
$$
$H_y$ 包括 $N<p\le n$ 的全部外侧素数。本文把它与[保留整数背景的 $G_y$](cutoff.md)逐项比较。$g$ 若换成真正的 $\alpha_n$，下列结论相同，因两行差为 $O(n^{1/3}\log(2n))$。

## 1. 删截均值的尖锐下界

**定理。** 无条件有
$$
  \boxed{\displaystyle
      \limsup_{k\to\infty}\mathcal D_\theta(2^k)\ \ge\ \frac{c^2}{2}.}  \tag{18}
$$
等号成立当且仅当 $\zeta$ 没有实部 $\ge\theta$ 的非平凡零点。这时 $\mathcal D_\theta(N)\to c^2/2$，取遍整数 $N$。若有零点实部 $>\theta$，(18) 左端无穷。若只有恰在 $\theta$ 线上和更左侧的零点，等号能否成立由该线上有无零点决定，以下处理可能的频率重合。

因此，即使只在倍增块上要求 $\|H_y\|_N^2$ 有某个固定的对数幂上界，也**无条件不可能**。这适用于 $y=N^{2/3-\epsilon}$，$0<\epsilon<1/6$。没有否定逐素数的进位恒等式，也没有否定保留整数背景后对应的 RH 判据。

由[式 (13)](cutoff.md)和有界原函数估计，
$$
 H_y(n)=G_y(n)-cy+O(n^{1/3}\log(2n)+y^2/n).
$$
确实 $\sum_{m\le y}(c_m(n)-g)$ 的主项为 $cy$，而 $\sum_{m\le n}(c_m(n)-g)$ 只有除数误差，换中心的费用同样由除数误差界吸收。$1/2$ 是小 $m$ 在多周期下的平均进位，$g$ 是整个旧群体的极限进位比例。由[式 (11)](cutoff.md)和[式 (3)](../carry_gram/identities.md)，于是
$$
 \|H_y-Y+cy\|_N\ll
    1+ N^{2\theta-3/2}+N^{\theta\Theta-1/2}\log^3(2N).             \tag{19}
$$
若 $\Theta>\theta$，右侧及常数行 $cy$ 的范数都以严格小于 $\Theta-1/2$ 的幂增长。[式 (9)](aliases.md)取零空间，得到
$$
 \limsup_{k\to\infty}
 \frac{\log(1+\mathcal D_\theta(2^k))}{k\log2}
                         =2(\Theta-\theta)>0.
$$
余下只须考虑 $\Theta\le\theta$。

## 2. 恰处在右端的零点

设 $\mathcal L_\theta=\{\rho:\Re\rho=\theta\}$，重数记作 $m_\rho$。置
$$
 A_\rho=\frac{m_\rho(2^\rho-b)}{\rho},\qquad
 F_\theta(s)=\sum_{\rho\in\mathcal L_\theta} A_\rho e^{i\gamma s}.
$$
该级数按高度截断，在任意单位区间上有一致的 $L^2$ 尾界 $O(\log(2T)/\sqrt T)$。由[局部显式公式](../carry_gram/identities.md)，对 $s=\log N$、$L=\log2$、$0\le u\le L$ 有
$$
 \mathcal D_\theta(N)
    =\int_0^L
       \left| e^{(\theta-1/2)u}F_\theta(s+u)-c e^{-u/2}\right|^2du
           +o(1).                                                 \tag{20}
$$
具体地，在该窗取整数 $n=\lfloor Ne^u\rfloor$，以 $N^{1/2-\theta}\sqrt{Ne^u}/n$ 乘原观察后作 $L^2(du)$ 积分。常数 $cy$ 给出 $c e^{-u/2}+O(1/N)$。式 (19) 的误差乘 $N^{1/2-\theta}$ 后趋零。显式公式中实部 $\beta<\theta$ 的截断有限和逐项趋零，全部高尾则由[式 (6) 后的估计](../carry_gram/identities.md)给出与 $N$ 无关的 $O(\log(2T)/\sqrt T)$，因为 $N^{2\beta-2\theta}\le1$。这一步允许零点实部趋于 $\theta$ 而没有一个取得它。

若 $\mathcal L_\theta$ 为空，(20) 直接给出所述极限。若非空，则
$$
 \lim_{K\to\infty}\frac1K\sum_{k=1}^K\mathcal D_\theta(2^k)
     \ge \frac{c^2}{2}+
         \frac{2L}{3}\sum_{\rho\in\mathcal L_\theta}|A_\rho|^2
      > \frac{c^2}{2}.                                          \tag{21}
$$
确实有限截断下 (20) 的平均极限存在，一致尾界使总极限也存在。先将 $|F_\theta|^2$ 的权 $e^{(2\theta-1)u}$ 以下界 1 替代，按 $k$ 求和后区间正好首尾相接，故这部分的极限下界为 $L\sum|A_\rho|^2$。常数项为 $c^2/2$。

交叉项中只有 $e^{i\gamma L}=1$ 的零点可能留下。对此类零点，
$$
 \begin{aligned}
 \Re\left(A_\rho\int_0^L e^{(\rho-1)u}du\right)
 &=m_\rho(2^\theta-b)
    \frac{(1-2^{\theta-1})(\gamma^2+\theta(1-\theta))}
         {|\rho|^2|\rho-1|^2}\\
 &\le \frac{L\theta}{2^\theta-b}|A_\rho|^2.
 \end{aligned}
$$
这里用 $1-2^{\theta-1}\le L(1-\theta)$ 及
$(\gamma^2+\theta(1-\theta))/|\rho-1|^2\le\theta/(1-\theta)$。再乘交叉系数 $2c$ 后至多 $L|A_\rho|^2/3$，因为 $2c/(\sqrt2-b)<1/3$。这证明 (21)，并以通常的上极限支配平均极限得到 (18) 的严格情形。不需要断言 $\zeta$ 在任何给定的离散高度上无零点。

只想删除 $cy$ 时还需注意次级的周期误差。[下一页](waves.md)给出它对剩余量增长指数的影响。
