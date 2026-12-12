# 上界第一步，按实际素因子与零剩余分层

沿用[模型](model.md)。设
$$
A=20H+100,\qquad y=k^A,\qquad W=uB,\qquad R_*=(X W)^{1/6}.
$$
由除数包含，窗口中任何失守都给出一个非零 $z\in M(N)$ 满足 $\|z\|<R_*$。本章只做上界，因而可以用此必要条件。真正的窗口重叠在[主项](large.md)中单独处理。

## 一、少数大平方因子和过大的小素数部分

若某个 $p>y$ 且 $p^2\mid N$，这样的 $N$ 总数为 $O(X/y)$。确实有 $p\le\sqrt{2X}$，逐个至多 $2X/p^2$ 个。对余下 $N$ 唯一分解
$$
N=dD n,\qquad
\begin{cases}
 d=\prod_{p\le y}p^{v_p(N)},\\
 D=\prod_{p>y,\ p\mid N,\ f_p=1}p,\\
 n=\prod_{p>y,\ p\mid N,\ f_p>1}p .
\end{cases}
\tag{1}
$$
三因子互素。大素数只有一次幂，$M(D)=J_D=\prod_{p\mid D}P_p$ 为指数 $D$ 的理想。所有乘数 $b\le B$ 只会影响小素数部分。

满足 $d>\exp(L^{5/2})$ 的 $N$ 数量，对每个固定 $J>0$ 均为 $O_J(X k^{-J})$。取 $\theta=1/\log y$，用整除计数，比例至多
$$
2 e^{-\theta L^{5/2}}\prod_{p\le y}(1-p^{\theta-1})^{-1}
\ll e^{-L^{3/2}/A}\log y .
$$
乘积上界由 $\theta\sum_{p\le y}(\log p)/p=O(1)$ 与 Mertens 估计得到。

## 二、大素数块的零剩余

若 $p\mid n$ 且 $z\in P_p$，它在该块的约束自动满足。不能用对非零剩余的衰减概率。以下证明，由这类见证产生的起点数 $Z_k$ 满足
$$
\mathbb E Z_k\ll X W k^2/y.
\tag{2}
$$
计数时允许所有 $\|z\|<R_*$ 的非零见证，要求它满足 $M(N)$，且至少一个 $p\mid n$ 给出零剩余。为方便，先在所有好种子未另作锁定的乘积上取期望。恢复四个锁定至多乘以该柱集概率的倒数常数。

写 $v_\ell(N)=f_\ell r_\ell+s_\ell$，$0\le s_\ell<f_\ell$，记 $T=\{\ell:s_\ell>0\}$，$J_0=\prod_\ell P_\ell^{r_\ell}$。按实际零剩余集合 $S\subseteq T$ 分类。所有相应 $z$ 属于理想 $J_0\prod_{\ell\in S}P_\ell$，在 $T\setminus S$ 中通过的总概率至多 $\prod_{\ell\in T\setminus S}a\ell^{-s_\ell}$。这里使用不同块的独立性。给定 $p\mid n$，用[理想装球界](model.md)对含 $p$ 的 $S$ 求和，得到期望计数上界
$$
\ll \frac{R_*^6}{N}\,p^{-(f_p-s_p)}
\prod_{\ell\in T\setminus\{p\}}\big(a+\ell^{-(f_\ell-s_\ell)}\big)
\ll W\,\frac{2^{\omega(N)}}{p}.
$$
其中 $\omega(N)$ 是不同素因子数。用 $\sum_{p\mid n}1/p\ll k/y$、$2^{\omega(N)}\le\tau(N)$ 与 $\sum_{N<2X}\tau(N)\ll Xk$ 得式 (2)。这里 $\tau$ 为因子数函数。无须假设同一整数的不同见证独立。

此后在[主项](large.md)中只计所有 $p\mid n$ 剩余均非零的见证。在[小 $n$](small.md)中直接确定性放宽条件，亦允许将零剩余再计一次。所有省略项最后由[汇总](README.md)控制，原格族与合数观察没有删去任何 $N$。
