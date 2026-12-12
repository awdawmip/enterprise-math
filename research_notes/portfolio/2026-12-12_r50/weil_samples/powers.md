# 保留原来的紧支撑观测

[前稿第 4 节](../weil_negative/scalar.md)使用四次卷积的权重
$a(z)^4$，其中 $a(z)=(1-e^{-7/2-z})/(7/2+z)$。令
$$
 \alpha_\rho=\rho-1/2,\quad s_*=\sup_\rho\Re\alpha_\rho,\qquad
 S_p(z)=\sum_{n\ge n_0}\frac{C((p/2)\log n)}{n^{1+pz}},
 \quad C(L)=\sum_\rho a(\alpha_\rho)^4e^{2\alpha_\rho L}.
$$
这里 $p>0$ 固定，$n_0$ 为任意充分大的固定整数。同前稿，有 $Q(f_L^\pm)=2Q(g)\pm2C(L)$，可由任何一个符号的观测和固定常数 $Q(g)$ 取得 $C$。

**结论。** 在 $\Re z>s_*-7/(2p)$ 内，$S_p$ 有亚纯延拓。极点恰为此开半平面内的 $\alpha_\rho$，留数为 $m_\rho a(\alpha_\rho)^4/p$。所以 $p\le 7/2$ 时覆盖全部非平凡零点。即使 $p=7$，也仍覆盖所有 $\Re\rho>1/2$ 的零点，因 $s_*\le1/2$。

**证明。** 在 $\Re z>1/2$ 先由绝对收敛写作
$$
 \sum_\rho a(\alpha_\rho)^4\left[
 \zeta(1+p(z-\alpha_\rho))-
 \sum_{1\le n<n_0}n^{-1-p(z-\alpha_\rho)}\right].
$$
在 $\Re z>s_*-7/(2p)$ 的任意紧集上，括号内 $\zeta$ 的自变量实部在固定有界区间中，且下端严格大于 $-5/2$。对 $|\Im\rho|$ 充分大，括号是
$O((1+|\Im\rho|)^{3-\delta})$，其中 $\delta>0$ 可依赖紧集和 $p$。例如在实部 $\sigma\le-1/4$ 时由函数方程及 Stirling 公式有 $O((1+|\Im\rho|)^{1/2-\sigma})$。在 $\sigma\ge-1/4$ 时用 Euler–Maclaurin 展开至二阶导数，以 $N=\lceil 2+|\Im\rho|\rceil$ 截断。前段 $O(N^{5/4})$，尾部积分首项及两个端点项同样满足此界，余项至多
$O(N^2\int_N^\infty u^{-\sigma-2}\,du)=O(N^{5/4})$。

因 $|a(\alpha_\rho)|^4\ll(1+|\Im\rho|)^{-4}$，[单位段零点计数](../weil_local/count.md)给出远端在紧集上一致绝对收敛。余下有限项逐个取留数，且权重非零，即得结论。无需假设右端被某个零点达到，也没有断言此半平面是最大解析域。

本页只处理原来的 $Q$ 读数。[主文](README.md)的 $A(t)$ 读数直接来自另一种素数幂加权和，使用的稀疏格不满足固定幂次的密度。
