# 带门槛条件的分段筛

沿用[比较定理](README.md)的 $u,z_u,Z_u,\mu,\nu$。隐常数可以依赖一次选定的 $u_0$。令
$$
 \theta=1/32,\quad
 \Delta_u=\prod_{\substack{17<p\le z_u\\ p\text{ 非空}}}p,\qquad
 G_u=\{\Delta_u\le X^\theta\}.
$$
若 $u>u_0$，令 $H_u=G_u\setminus G_{u/2}$，否则 $H_{u_0}=G_{u_0}$。大写 $H_u$ 表示事件。另记 $Q_u=\#\{p\in\mathcal F:p^2\mid PQ,\ 17<p\le z_u\}$。令
$$
    W_u=\prod_{p\in\mathcal F,\ 17<p\le z_u}(1+(e-1)/p).
$$

## 1　小乘积内的逐图样估计

对窗口内精确标记图样 $b$，设其非空乘积 $d\le X^\theta$。另指定平方自由 $f$，只用图样中 $\mathcal F$ 类的素数，要求 $f^2\mid PQ$。还可指定平方自由 $g\le X^\theta$，只用 $p>z_u$ 的素数，要求 $g\mid PQD$，其中 $D=4ab$。允许 $f,g$ 为一。则
$$
 \mu(b,\ f^2\mid PQ,\ g\mid PQD)=
      \nu(b)\frac1f\prod_{p\mid g}\pi_p
         (1+O(e^{-cu}))+r(b,f,g).                                   \tag{4}
$$
对固定 $u$，有 $\sum_{b,f,g}(e-1)^{\omega(f)}|r(b,f,g)|\ll X^{-1/2}$，求和遍及以上允许范围。式中 $\pi_p$ 为四类标记的总概率，定义延伸至全部 $p>17$。

证明时沿用[分段容斥](../core98_tail/sieve.md)式 (6)–(7)，只在窗口内未占用的素数上展开，所得 $m\le X^{1/64}$。原始性计数现在模 $dfgm$，仍只允许模每个素因子非零的余类对。对 $p\mid f$，$\mathcal F$ 的每条射影方向是单根，模 $p$ 合格的每个余类对在模 $p^2$ 的 $p^2$ 种提升中恰好 $p$ 种使根继续成立。故多出的概率因子是 $1/p$。对 $p\mid g$ 只指定非空，余类合并计算。主项仍乘未占用标记的排除概率及相对误差 $1+O(e^{-cu})$。两边夹逼时，可将主项相对误差以外的部分取为 $r$，其绝对值至多两侧计数余项绝对值之和。

这里模数至多 $X^{7/64}$，所以单个计数余项 $\ll X^{-1+14/64}\log X$。$d$ 和 $g$ 各有至多 $X^{2/64}$ 种选择，$m$ 至多 $X^{1/64}$ 种。每个 $d$ 对应图样数至多 $4^{\omega(d)}\le d^2$，$f$ 的种数至多 $d$，权重至多 $d$。故总余项 $\ll X^{-1+27/64}\log X\ll X^{-1/2}$，证得 (4)。

令 $\ell_u=\log z_u$。对只用窗口内标记定义的任意事件 $B$，(4) 蕴含
$$
 \begin{split}
 \mathbf E_\mu[{\bf1}_{B\cap H_u} e^{Q_u}]
 \ \ll\ e^{-cu}\,
       \mathbf E_\nu[{\bf1}_B W_u\Delta_u^{1/\ell_u}]+X^{-1/2}.
                                                                    \tag{5}
 \end{split}
$$

为证 (5)，把 $e^{Q_u}$ 拆成对 $f$ 的加权和，权 $(e-1)^{\omega(f)}$，条件 $f^2\mid PQ$。应用 (4) 后主项给 $W_u$。当 $u=u_0$ 时用 $g=1$ 即可，固定因子 $e^{-cu_0}$ 由隐常数吸收。其余 $u$ 分两种情形。

- 若 $\Delta_u>X^{\theta/2}$，指示函数至多 $e^{-\theta u/2}\Delta_u^{1/\ell_u}$，仍取 $g=1$。
- 若 $\Delta_u\le X^{\theta/2}$ 且 $\Delta_{u/2}>X^\theta$，则 $(z_u,z_{u/2}]$ 中非空素数乘积超过 $X^{\theta/2}$。逐个相乘至首次超过，所得 $g\le X^{\theta/2+2/u}\le X^\theta$。对所有可能的 $g$ 用 (4) 求和，多出的主项因子至多
$$
 e^{-\theta u/2}\prod_{z_u<p\le z_{u/2}}(1+\pi_p p^{1/\ell_u})
                  \ll e^{-\theta u/2},
$$
因为单项中 $p^{1/\ell_u}\le e^2$，段上 $\sum\pi_p\le32$。这里允许同一核因多个可用的 $g$ 被重复计入，方向为上界。两种情形合并得 (5)。

另记最大的 $u$ 为 $u_*$，则 $L/2<u_*\le L$。由[指数尾稿的筛](../core98_tail/sieve.md)对大乘积的控制，
$$
                 \mu(G_{u_*}^c)+\nu(G_{u_*}^c)\ll e^{-cL}.          \tag{6}
$$

## 2　倾斜后保留点概率

设 $|\tau|\le1/10$。用常数 $b_0>0$ 表示与 $u,X,\tau$ 无关的固定幂。对
$$
            W\in\{1,\ \Delta_u^{1/\ell_u},\ W_u\Delta_u^{1/\ell_u}\}
$$
和任意整数 $j$，有
$$
 \mathbf E_\nu[{\bf1}_{Z_u=j}W]
           \ll u^{b_0}L^{-1/2} A(\tau)e^{-\tau j}.                  \tag{7}
$$
为证此式，在 $\nu$ 下乘 $W e^{\tau Z_u}$ 再归一化。加权仍为逐素数乘积。每个局部权均在两个绝对正常数之间。比较 $\mathbf E_\nu W e^{\tau Z_u}$ 和 $\mathbf E_\nu e^{\tau Z_u}$，对数差至多
$$
     O\left(\sum_{17<p\le z_u}
                \frac1p\left(\frac{\log p}{\ell_u}+\frac1p\right)\right)=O(1).
$$
这里用 $e^x-1\ll x$ 对 $0\le x\le1$。从 $Z_u$ 补到 $Z$，对数差的绝对值又至多 $O(1+\log u)$，由[素数倒数和](../core98_normal/labels.md)立得。所以归一化因子 $\ll u^{b_0}A(\tau)$。

在新概率下，对每个素数，零贡献概率 $\gg1$，正一概率 $\gg1/p$。若 $\phi_p(\xi)$ 是其特征函数，取两份独立副本相减，利用上述两种值的交叉项，得
$$
          |\phi_p(\xi)|^2\le1-c(1-\cos\xi)/p .
$$
故对 $|\xi|\le\pi$，全部乘积绝对值 $\le\exp(-c' L\xi^2)$，这里 $\log\log z_u=L-\log u\sim L$。Fourier 反演给出每个整数的质量上界 $O(L^{-1/2})$。除去倾斜因子即得 (7)。

## 3　从标记到秩

记 $\alpha_u,\beta_u$ 为[指数尾稿式 (3)](../core98_tail/README.md)中此窗口的亏秩和根基维数，置
$$
                M_j=L^{-1/2}A(\tau)e^{-\tau j}.
$$
有绝对 $c>0$ 使对 $m\ge0$ 和所有整数 $j$，
$$
 \begin{split}
 \mu(H_u,\ Z_u=j,\ Q_u\ge m)&\ll e^{-cu-m} M_j + X^{-1/2}e^{-m},\\
 \mu(G_u,\ Z_u=j,\ \alpha_u\ne0\ \text{或}\ \beta_u>m)
     &\ll 2^{-m}u^{b_0} M_j + e^{-cL}.                             \tag{8}
 \end{split}
$$
第二行的“或”在同一个括号中，前两项条件都要满足。第一行用 (5)–(7)，以指数因子吸收 $u^{b_0}$。第二行的事件由窗口素数标记决定，先用 (4) 取 $f=g=1$，因在 $G_u$ 内只需常数倍上界，得到相应的独立模型概率乘常数，加 $O(X^{-1/2})$。

在独立模型中**先去掉 $G_u$ 限制**。$Z_u$ 只用标记的总数，因此是[内块比较](../core98_tail/rank.md)的保留信息。替换内块后，除去 $O(e^{-cL})$ 的总概率，$\alpha_u=0$，且在固定其余信息时根基阶的条件平均至多 5。故坏事件和 $Z_u=j$ 同时出现的概率为 $O(2^{-m}\nu(Z_u=j)+e^{-cL})$。用 (7) 即得第二行。这里不能以完整大素数乘积给定为条件去独立化符号。

特别地，在 $H_u\cap\{Z_u=j\}$ 上若还要求 $\alpha_u\ne0$ 或 $\beta_u>m$，可取第一行 $m=0$ 与第二行的较小主项，误差直接相加。由 $\min(a,b)\le\sqrt{ab}$，再减小 $c$ 以吸收幂次，得到
$$
 \mu\left(H_u,\ Z_u=j,\ \{\alpha_u\ne0\}\cup\{\beta_u>m\}\right)
        \ll e^{-c(u+m)}M_j+e^{-cL}.                                \tag{9}
$$
估计不要求平方因子事件与矩阵秩条件相互独立。
