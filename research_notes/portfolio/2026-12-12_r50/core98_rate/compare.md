# 门槛比较与相邻截点的抵消

沿用[局部筛](local.md)记号。令
$$
 F_k(x)={\bf1}_{x\le k},\qquad M_k=L^{-1/2} A(\tau)e^{-\tau k},
 \qquad |k|\le10^4L .
$$
以下先取 $|\tau|\le1/10$，再缩到充分小的固定区间。每次出现 $O(e^{-cL})$ 的误差时，$c$ 都可在初始区间上一致选取。最后由 Jensen 不等式和 $|\mathbf E_\nu Z|\le 4L$（$X$ 充分大），
$$
       M_k\ge L^{-1/2}\exp(-(10^4+4)|\tau|L).
$$
因此所有这类误差都可吸收进 $O(M_k)$。

## 1　算术统计量与固定截点

真实核上，$PQD\le X^9$。由[大偏差粗界](../core98_tail/sieve.md)式 (9)，除去 $O(e^{-cL})$ 的概率，可设 $\omega(PQD)\le 2400\lceil L\rceil$，故每个 $|Z_u|\le 5000 L$。又由局部筛式 (6)，余下只需处理互不相交的 $H_u$。

在 $H_u$ 上，$|Z-Z_u|\le9u$，因为只差 $z_u$ 以上的素因子。窗口误差数 $T$ 至多 $6+9u+Q_u$。当 $\alpha_u=0$ 时，由[确定性估计](../core98_tail/README.md)式 (3) 和 $h\le V\le n$，
$$
 \max(|V-Z_u|,|Z-Z_u|)\le 50u+3Q_u+\beta_u .                         \tag{10}
$$
设 $Z_u=j$。若 $F_k(V)\ne F_k(Z)$，则 $k$ 落在两值之间。若 $|j-k|>100u$，这要求
$$
 \alpha_u\ne0,\quad\text{或}\quad
 Q_u\ge |j-k|/12,\quad\text{或}\quad \beta_u>|j-k|/4 .
$$

对 $|j-k|\le100u$ 直接取局部筛式 (8) 第一行的 $m=0$。对其余 $j$ 用式 (8) 第一行和式 (9)。减小 $c$ 即得统一上界
$$
  \mu(H_u,\ Z_u=j,\ F_k(V)\ne F_k(Z))
     \ll e^{-c(u+|j-k|)}M_j + e^{-cL}.
$$
将 $M_j/M_k\le e^{|\tau||j-k|}$ 代回，取 $|\tau|<c/2$。在 $|j|\le5000L$ 和全部 $u$ 上求和，得到
$$
          |\mathbf E_\mu(F_k(V)-F_k(Z))|\ll M_k+e^{-c'L}.              \tag{11}
$$
这里先按整数 $j$ 分组再求和，没有将每个 $u$ 的全变差付给每一个点。

## 2　独立模型中的相邻段

取 $u<u_*$，记
$$
  D_u=F_k(Z_u)-F_k(Z_{2u}),\qquad
  B_u=\#\{z_{2u}<p\le z_u:p\text{ 非空}\}.
$$
若 $D_u\ne0$ 则 $|Z_{2u}-k|\le B_u$。在独立模型中 $B_u$ 与 $Z_{2u}$ 独立，且 $\mathbf E_\nu[e^{t B_u}]\le\exp(32(e^t-1))$ 对每个固定 $t\ge0$ 成立。又
$$
 \Delta_u^{1/\ell_u}
 \le\Delta_{2u}^{1/\ell_{2u}} e^{B_u}.
$$

故给定整段的标记后，对 $Z_{2u}$ 使用[局部筛式 (7)](local.md)，有
$$
 \begin{split}
 \mathbf E_\nu |D_u|
 \le\mathbf E_\nu[\Delta_u^{1/\ell_u}|D_u|]
 &\ll u^{b_0} M_k\,
          \mathbf E_\nu[(2B_u+1)e^{(1+|\tau|)B_u}]\\
 &\ll u^{b_0}M_k .
 \end{split}                                                        \tag{12}
$$
在 $G_u$ 上用局部筛式 (4)，取 $f=g=1$。阈值事件之差由图样确定，故
$$
 \left|(\mathbf E_\mu-\mathbf E_\nu)[{\bf1}_{G_u}D_u]\right|
          \ll e^{-cu} u^{b_0}M_k+X^{-1/2}.                           \tag{13}
$$
在 $G_u^c$ 上的独立模型贡献由 (12) 直接乘 $e^{-\theta u}$ 即可。

## 3　真实大乘积上的门槛

在真实模型的 $G_u^c$ 上，除去局部筛式 (6) 的例外，必有某个后续截点 $v\ge2u$ 满足 $H_v$。若又有 $D_u\ne0$，则因 $Z_u,Z_{2u}$ 都与 $Z_v$ 相差至多 $9v$，有 $|Z_v-k|\le9v$。于是
$$
 \begin{aligned}
 \mathbf E_\mu[{\bf1}_{G_u^c}|D_u|]
 &\ll e^{-cL}+\sum_{v\ge2u}
              \sum_{|j-k|\le9v}\mu(H_v,\ Z_v=j)\\
 &\ll e^{-c'L} + M_k\sum_{v\ge2u}
                     (18v+1)e^{-cv+9|\tau|v}.
 \end{aligned}
$$
求和只取前述截点。末式用局部筛式 (8) 第一行取 $m=0$，以及 $v\le L$。缩小 $|\tau|$ 后第二项 $\ll M_k e^{-c''u}$。

最后用逐样本恒等式
$$
         F_k(Z)=F_k(Z_{u_*})+\sum_{u<u_*}D_u .
$$
首项用[前篇的全变差估计](../core98_tail/sieve.md)，误差 $O(e^{-cL})$。对其余项合并 (12)、(13) 及真实大乘积界，求和得
$$
 \left|(\mathbf E_\mu-\mathbf E_\nu)F_k(Z)\right|
                         \ll M_k+e^{-cL}.
$$
代入 (11)，按本页开头的估计吸收末项，[比较定理 (3)](README.md)得证。所有选择的常数及截点起始值都在 $X$ 趋于无穷之前固定。
