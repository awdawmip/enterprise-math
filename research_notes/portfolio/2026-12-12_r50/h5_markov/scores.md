# 可直接在整数读数上计算的三阶、六阶统计量

沿用[主文](README.md)的完整六轴平移与固定步序 $n$。本节对每个固定符号词都成立，不要求它由 Markov 链产生。取 $k=1,\ldots,5$，令
$$
 W_i=(\mathbf1_{j=i}-1/6)_{1\le j\le k},\qquad
 \Sigma=\frac16\sum_{i=1}^6 W_iW_i^t
        =\frac16(I_k-\mathbf1\mathbf1^t/6),\qquad
 \kappa(t)=\frac16\sum_{i=1}^6(t\cdot W_i)^3 .
$$
记 $x=(H_1,\ldots,H_k)/\sqrt n$，$\gamma$ 是协方差 $\Sigma$ 的中心 Gaussian 密度。$\kappa$ 是一步正号读数的三次累积量。定义
$$
 U(x)=-\frac{\kappa(\partial)\gamma(x)}{6\gamma(x)},\qquad
 B(x)=\frac{\kappa(\partial)^2\gamma(x)}{72\gamma(x)}.                 \tag{1}
$$
$\kappa(\partial)$ 表示将变量换成常系数偏导。$\gamma$ 在分子分母中可约去，两个统计量均为有理多项式。它们分别给出[端点与内部检验](testing.md)的首项。

## 1　有限步均值恰为仿射函数

令
$$
 J_k=\int U^2\gamma,\qquad I_k=\int B^2\gamma,\qquad
 b_k=\frac16\sum_i B(W_i).
$$
对任意符号词，令 $S$ 为其符号和。仅对六轴路由作条件期望即有
$$
 \boxed{\quad
 \mathbb E(n^{3/2}U(x)\mid\epsilon)=J_k S,\qquad
 \mathbb E(n^3 B(x)\mid\epsilon)=n b_k+I_k(S^2-n).
 \quad}                                                              \tag{2}
$$
因此在定常对称链中，令 $V=\mathbb E S^2,\ v_n=V/n$，
$$
          \mathbb E B(x)=\{b_k+I_k(v_n-1)\}/n^2 .                      \tag{3}
$$

证明取形式变量 $t$，写 $C(t)=\tfrac16\sum_i\exp(t\cdot W_i)$，$Q=t^t\Sigma t$，记 $\kappa_j$ 为 $\log C$ 的 $j$ 次齐次项乘 $j!$。所以 $\kappa_3=\kappa$。固定符号词下各步条件独立，
$$
 \log \mathbb E[\exp(t\cdot x-Q/2)\mid\epsilon]
    =\frac{S\kappa}{6n^{3/2}}+\frac{\kappa_4}{24n}
     +\frac{S\kappa_5}{120n^{5/2}}+\frac{\kappa_6}{720n^2}
     +\text{次数高于六的项}.
$$
对数中没有一、二次项。自身指数展开的三次项为首项，六次项为 $\kappa_6/(720n^2)+S^2\kappa^2/(72n^3)$。

要提取这些系数，对 $P=\kappa/6$ 或 $\kappa^2/72$ 取
$$
 \mathcal W_P(x)=
 \left.P(\Sigma^{-1}\partial_t)\exp(t\cdot x-Q/2)\right|_{t=0}.
$$
由 $\exp(t\cdot x-Q/2)=\gamma(x-\Sigma t)/\gamma(x)$ 可知两者依次是 $U,B$。对同次齐次多项式 $P,R$ 有
$$
         \int\mathcal W_P\mathcal W_R\gamma
                  =P(\Sigma^{-1}\partial) R .
$$
这是将两个生成函数相乘后积分得 $\exp(t^t\Sigma u)$，再各取一次系数。因而三次项给出 (2) 第一式。六次项中 $S^2$ 的系数为 $I_k/n^3$，另一项为常数除 $n^2$，在 $n=S=1$ 代入得常数 $b_k-I_k$。即证第二式。

## 2　全部常数的有理式

令 $\ell_i=W_i^t\Sigma^{-1}x$，$G_{ij}=W_i^t\Sigma^{-1}W_j$。有
$$
 \ell_i=\begin{cases}6x_i&i\le k,\\
       -6\sum_{j\le k}x_j/(6-k)&i>k,\end{cases}
 \qquad
 G_{ij}=\begin{cases}
    6\mathbf1_{i=j}-1 & \min(i,j)\le k,\\
     k/(6-k) & i,j>k .
 \end{cases}
$$
记 $H_0=1,H_1=t,H_2=t^2-v,H_3=t^3-3vt$ 为参数 $v$ 下的前四项 Hermite 多项式。由上节生成函数，提取 $i,j$ 两种方向 $s,t$ 的三次项时，交叉因子为 $\exp(-G_{ij}st)$。故
$$
 \begin{aligned}
 U&=\frac1{36}\sum_i H_3(\ell_i,G_{ii}),\\
 B&=\frac1{2592}\sum_{i,j}\sum_{a=0}^3
        (-G_{ij})^a a!\binom3a^2
        H_{3-a}(\ell_i,G_{ii}) H_{3-a}(\ell_j,G_{jj}).
 \end{aligned}
$$
给定整数 $T=6H$，代入 $\sqrt n\,\ell_i$ 及 $nG_{ij}$ 就直接得到 (2) 左侧的两个统计量，无需求平方根。

由 $\mathcal W_P$ 的内积公式，
$$
 \begin{aligned}
 J_k&=\frac{1}{6^3}\sum_{i,j}G_{ij}^3,\\
 I_k&=\frac{\sum_{i,j,u,v}\sum_{a=0}^3
     36\binom3a^2(G_{iu}G_{jv})^a(G_{iv}G_{ju})^{3-a}}
               {72^2\,6^4}.
 \end{aligned}
$$
第二式的计数来自把三枚 $i$ 与三枚 $j$ 配给三枚 $u$ 与三枚 $v$，其中恰 $a$ 枚 $i$ 配给 $u$。所有下标从 1 至 6。直接相加得

| $k$ | $J_k$ | $I_k$ | $b_k$ |
|---:|---:|---:|---:|
|1| $8/15$ | $64/45$ | $-608/1125$ |
|2| $13/12$ | $485/144$ | $-559/576$ |
|3| $5/3$ | $53/9$ | $-11/9$ |
|4| $7/3$ | $83/9$ | $-43/36$ |
|5| $10/3$ | $140/9$ | $-10/9$ |

## 3　联合读出的简式及径向六阶量的效率

当 $k=5$ 时补 $x_6=-\sum_{i\le5}x_i$，令 $Q_2=\sum_i x_i^2,\ A_3=\sum_i x_i^3,\ A_4=\sum_i x_i^4$。有
$$
           U=6A_3,\qquad
           B=18A_3^2-27A_4+\tfrac92 Q_2^2+6Q_2-\tfrac53 .
$$
例如将 (1) 写成对最高次部分施加 $\exp(-\Delta_\Sigma/2)$，其中 $\Delta_\Sigma=\sum_{i,j}\Sigma_{ij}\partial_i\partial_j$。此式由上述生成函数作用于 $\exp(t\cdot x)$ 即得。补全六分量后可用秩五的 $(I_6-\mathbf1\mathbf1^t/6)/6$ 作同一微分，因为它沿零和子空间求导。对 $A_3$ 得零，对 $A_3^2$ 的一至三次作用依次为 $3A_4-Q_2^2/2,\ 8Q_2/3,\ 40/9$，给出简式。

[原六阶径向公式](https://github.com/awdawmip/enterprise-math/blob/b61af8438886a3c1eb8ff53297447837bd2ee507/experiments/brc_hidden_residual_20261003_fca717/HIDDEN_CORRELATED.md) 也给出 $V$ 的精确读出。记 $R=6Q_2$，则
$$
 \mathbb E R^3=315-270/n+80v_n/n^2 .
$$
$\mathbb E R,\mathbb E R^2$ 与 $v_n$ 无关。按[局部极限与矩控制](local.md)，$R$ 在固定混合参数区间的所有定阶矩都趋于五自由度卡方分布的相应矩。其第 $j$ 个矩为 $\prod_{i=0}^{j-1}(5+2i)$，由 Gaussian 分部积分即可得到。$R^3$ 的极限方差为 576450。加任意固定的低次径向修正，方差最小者差一个常数唯一，可取
$$
                       R^3-27R^2+189R-315 .
$$
这是因为该式与 $1,R,R^2$ 正交，其极限方差为 15120。

比较三种基于样本均值、按其精确有限步仿射关系反求 $v_n$ 的估计。前两种的方差系数为 $576450/80^2$ 及 $15120/80^2$，完整的 $B$ 为 $1/I_5$，均须再乘 $n^4/N$。所以相同渐近方差下，原始径向六阶均值与最佳低次径向修正所需样本分别是 $B$ 的 $44835/32$ 倍与 $147/4$ 倍。这是对指定矩均值估计器的比较。若保留径向读数的整个格点分布，其最优检验还可能利用别的结构，未在这里判定。
