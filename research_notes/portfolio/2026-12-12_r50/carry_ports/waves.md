# 去掉均值以后还要修正几阶

继续令 $y=N^\theta$，$1/2<\theta<1$ 固定。沿用[原素数和 $H_y$](drift.md)与[距离 $\Delta_N$](aliases.md)。置 $Q_0(v)=\kappa(v)-1/2$，对 $j\ge1$ 递归取 $Q_j$ 为 $Q_{j-1}$ 的周期一、均值零原函数。第一项为
$$
 Q_1(v)=\frac18-\frac12\min(\{v\},1-\{v\}).
$$
这些函数在每个半周期上都是显式有理系数多项式。固定任意整数 $r\ge0$，令
$$
 H_y^{[r]}(n)=H_y(n)+cy-
     \sum_{j=1}^{r} j!\frac{y^{j+1}}{n^j}Q_j(n/y),
 \qquad \lambda_j=(j+1)\theta-j .
$$
$c=1/2-g$。取 $r=0$ 时只校正均值。若拟合空间 $V$ 含常数函数，定义中 $cy$ 可以任意增删。

## 1. 增长指数及门槛

**定理。** 对[式 (9)](aliases.md)允许的每个固定 $V$，
$$
 \boxed{\displaystyle
 \limsup_{k\to\infty}
    \frac{\log(1+\Delta_{2^k}(H^{[r]}_{(2^k)^\theta};V)^2)}{k\log 2}
        = \max(2\Theta-1,\,2\lambda_{r+1}-1).}                       \tag{22}
$$
于是以下两个范围不同。

* $\theta\le 1-1/(2r+4)$ 时，原 RH 障碍的完整增长指数得到保留，固定对数幂上界与 RH 等价。事实上在 RH 下块能量有界。
* $\theta>1-1/(2r+4)$ 时，即使每块扣掉所允许的趋势项，固定对数幂上界也不可能。此处第一个未减去的周期项已能单独造成幂次增长，证明还要处理算术项可能同阶的情形。

具体地，只减均值时门槛为 $3/4$。再减一项 $\frac{y^2}{n}Q_1(n/y)$，门槛变为 $5/6$。每个固定 $\theta<1$ 总能用有限阶达到完整的指数。

取 $j=r+1$。当 $\lambda_j>1/2$ 且 $\Theta\le\lambda_j$ 时，对所有整数起点还有
$$
 \frac{\Delta_N(H_y^{[r]};V)^2-\Delta_N(Y;V)^2}
             {N^{2\lambda_j-1}}
   = (j!)^2\int_1^2 t^{-2j-2}dt\int_0^1 Q_j(v)^2dv+o(1).           \tag{23}
$$
例如 $r=0$ 时右端常数为 $7/4608$。这里 $Y$ 为[对数权转移后的全量观察](../carry_gram/identities.md)。公式允许 $\Theta=\lambda_j$。

## 2. 期望密度的周期余项

按[式 (13)](cutoff.md)，以及 $K(n)=O(n^{1/3}\log(2n))$，
$$
  H_y(n)-G_y(n)=-cy-n\int_{n/y}^\infty Q_0(v)\frac{dv}{v^2}
                   +O(N^{1/3}\log(2N)).
$$
对积分逐次分部，任意固定 $j\ge1$ 有
$$
 -n\int_{n/y}^\infty Q_0(v)\frac{dv}{v^2}
   =\sum_{i=1}^j i!\frac{y^{i+1}}{n^i}Q_i(n/y)
     +O_j\!\left(\frac{y^{j+2}}{n^{j+1}}\right).
$$
余项再取一次有界原函数即可。于是
$$
 H_y^{[r]}(n)=G_y(n)+
           j! N^{\lambda_j}(n/N)^{-j}Q_j(n/y)
          +O_j(N^{\lambda_{j+1}}+N^{1/3}\log(2N)).                  \tag{24}
$$

若 $\lambda_j<\Theta$ 且 $\Theta>1/2$，第二项与余项的块范数增长指数均严格小于 $\Theta-1/2$，由[式 (12)](cutoff.md)和距离的 Lipschitz 性得到 (22)。若 $\max(\lambda_j,\Theta)=1/2$，(24) 和 (11) 给一致有界。只剩 (23) 的情形。

## 3. 同阶时的正交

在 $1\le t<2$ 上使用 Hilbert 空间 $L^2(dt/t^2)$。把序列 $f$ 嵌入为
$$
          f^{(N)}(t)=N^{-\lambda_j} f(\lfloor Nt\rfloor).
$$
其平方范数为 $\sum_{n=N}^{2N-1}N^{1-2\lambda_j}|f(n)|^2/(n(n+1))$。该量与 $N^{1-2\lambda_j}\|f\|_N^2$ 的比值在非零时为 $1+O(1/N)$，此比较同时适用于取极小距离。嵌入后的拟合空间 $V_N$ 的基函数是 $\phi_i(\lfloor Nt\rfloor/N)$，在此空间中收敛至固定基函数 $\phi_i(t)$。Gram 矩阵极限正定，故正交投影算子以算子范数收敛至 $V$ 的投影。

由[式 (11)](cutoff.md)与[全量观察的式 (3)](../carry_gram/identities.md)，$G_y^{(N)}-Y^{(N)}\to0$，因 $\theta\Theta<\lambda_j$ 且 $\lambda_j>1/2$。$Y^{(N)}$ 构成相对紧的族。确实，将[式 (6)](../carry_gram/identities.md)代入后，对任一固定截断高度 $T$，$Y^{(N)}$ 由有限和
$$
         \sum_{|\gamma|\le T} A_\rho N^{\rho-\lambda_j} t^\rho
$$
逼近，各系数有界。以 $\lfloor Nt\rfloor/(Nt)$ 换回 1 只引入 $o(1)$ 误差。高尾在范数下至多为 $O(\log(2T)/\sqrt T)$，对 $N$ 一致，因为每个 $\beta\le\Theta\le\lambda_j$。故得相对紧性。

(24) 中的周期项经嵌入后距
$$
          j!t^{-j}Q_j(N^{1-\theta}t)
$$
一致趋零，因 $Q_j$ 有界且 Lipschitz，格点位移在其自变量上至多为 $1/y$。该函数弱收敛到 0，平方范数趋于 (23) 的右端常数。两个断言都是周期平均，先对连续测试函数按周期求和，再用一致有界性逼近一般测试函数。因此它在 $V_N$ 上的投影趋零，且与相对紧族 $Y^{(N)}$ 的内积趋零。由 (24) 在投影的正交补上展开平方即得 (23)。因 $Q_j$ 不恒零，该极限常数严格为正。最后用 $\Delta_N(Y;V)\ll N^{\Theta-1/2}$，即补足 (22)。

首项常数的直接计算为
$\int_1^2 t^{-4}dt=7/24$，$\int_0^1 Q_1^2=1/192$。消去更多阶时，周期修正仅依赖 $n$ 和 $y$，不需要补读截点以下的素数。
