# 条件抽样下的有理秩

一个推论是，即使按异常大的二 Selmer 维数来选择样本，有理秩所有固定阶矩也能在小线性偏差区保持一致有界。这里用尾事件选择，并不声称逐个等值层都有此性质。

**定理。** 取[正文](README.md)的 $V$。存在绝对常数 $\delta,\lambda>0$，对充分大 $X$、两种 $\eta\in\{-1,1\}$ 和任意 $|k-3L|\le\delta L$ 的整数 $k$，
$$
  \mathbf E_\mu\!\left[
    \exp\big(\lambda(n-h)\big)\ \middle|\ \eta(V-k)\ge0
                 \right]\ll1 .                                     \tag{18}
$$
常数与 $V,\eta,k,X$ 无关。因 $n-h=2+R+\dim G[2]$，有理秩和分出非退化初等二群后余下的二挠维数同时受控。

记 $D_0=n-h,\ \mathcal E=\{\eta(V-k)\ge0\}$。当 $\eta(k-3L)\le C_0\sqrt L$，由正态近似得 $\mu(\mathcal E)\gg_{C_0}1$，直接用[无条件指数尾](../core98_tail/README.md)即可。以下设 $\eta(k-3L)>C_0\sqrt L$。用 $\Psi'(\tau)=k/L$ 定义实数 $\tau$，令 $a_0=|\tau|$，则
$$
 \operatorname{sgn}\tau=\eta,\qquad C_0/(6\sqrt L)\le a_0\le\delta/4 .
$$
取 $C_0$ 充分大、$\delta$ 充分小，由[式 (17)](tails.md)与 (14)，有
$$
       \mu(\mathcal E)\gg M_k/a_0,\qquad
       M_j=L^{-1/2}A(\tau)e^{-\tau j}.                              \tag{19}
$$
特别有 $\mu(\mathcal E)\gg L^{-1/2}e^{-C_1\delta^2 L}$，其中 $C_1$ 为绝对常数。

与[逐层比较](compare.md)一样，除去总概率 $O(e^{-cL})$ 后可限于 $H_u$ 和 $Z_u=j,\ |j|\le5000L$。在这些事件上若 $\alpha_u=0$，则
$$
       \max\{D_0,|V-j|\}\le 100u+6Q_u+\beta_u
$$
由[确定性界](../core98_tail/README.md)式 (3) 立得。对 $w\ge0$，若 $\mathcal E$ 成立且 $D_0>w$，左侧至少为 $b=\max(w,(-\eta(j-k))_+)$。当 $b\le200u$ 用[局部筛式 (8)](local.md)第一行取 $m=0$。其余情形必有 $Q_u\ge b/24$ 或 $\beta_u>b/5$ 或 $\alpha_u\ne0$，用 (8)、(9)。故一致地有
$$
 \mu(\mathcal E,\ D_0>w,\ H_u,\ Z_u=j)
       \ll e^{-c(u+w+(-\eta(j-k))_+)} M_j+e^{-cL}.
$$
按 $j$ 求和，在 $\eta(j-k)\ge0$ 一侧有 $M_j=M_k e^{-a_0|j-k|}$，故主项求和损失至多 $O(1/a_0)$。在另一侧用额外的指数衰减吸收 $e^{a_0|j-k|}$，必要时缩小 $\delta$。再对 $u$ 求和，除以 (19)，得
$$
        \mu(D_0>w\mid\mathcal E)\ll e^{-cw}+e^{-c'L}.
$$
这里选 $\delta$ 使 $C_1\delta^2$ 足够小。对 $w\le L$ 已足够。对 $w>L$，直接用无条件指数尾除以 (19)，再缩小 $\delta$，得到 $O(e^{-c''w})$。两段合并后求和即得 (18)。
