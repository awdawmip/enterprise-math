# 第一阶段主剩余信号在端点的对数均方下界

固定原稿允许的有限阶 Hecke 特征 η 和有限删素集 S。在原稿的式 `eq:common-residue` 及第一阶段 `C_I(s)=s−2/3` 中，先取 w=1、z=1/6 的两个留数。此时原先的两项变换给出正数 c_S，实际随 s 变化的平滑因子为整个平面无零的高斯。归一化后的信号为

$$
 K(s)=e^{(s-5/6)^2}\frac{H_\eta(s)}{L_F^S(s,\eta)},\qquad
 f(Z)=\frac1{2\pi i}\int_{(2)}Z^{s-2/3}K(s)\,ds .
$$

更一般地，下文也允许把 K 再乘主文所列的一个非零紧支撑 Mellin 权，或其有限仿射乘积。取 $\sigma_*=5/12$。主文给出的极点存活下界保证了 $\sigma_*\le\Re s<1/2$ 中有无穷多个极点，计数含重数。其他行与总探针均另有项；本结论的对象为上式 f。[原稿式 `eq:common-residue`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L416) · [第一阶段及正归一常数](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L5521) · [极点阶数与权](README.md)

**端点定理。** 第一阶段主剩余的归一信号满足

$$
 M_2=\limsup_{R\to\infty}\frac1{\log R}\int_1^R |Z^{1/4} f(Z)|^2\,\frac{dZ}{Z}>0 .
$$

如果 K 在 $\Re s>\sigma_*$ 有任何极点，或在边界线上有任何重数至少二的极点，则 $M_2=+\infty$。如果 $M_2$ 有限，边界上所有极点均为简单极点。对其任一有限子集 $\sigma_*+it_j$，有

$$
 M_2\ \ge\ \sum_j |\operatorname{Res}_{s=\sigma_*+it_j}K(s)|^2 .
$$

因此 $f(Z)=o(Z^{-1/4})$ 不成立。有限集的下界使用实际复留数的平方绝对值，无需假定一阶零点或证明留数符号一致。

**证明。** 令 $u=\log Z$、$g(u)=e^{u/4}f(e^u)$。在任意固定的闭竖带 $2\le c\le A$，算术因子由绝对收敛的 Euler 乘积一致有界；整高斯的模有 $e^{-t^2}$ 衰减，有限附加权至多指数增长。因此可在该带右移，得到 $f(Z)=O_A(Z^{A-2/3})$ 于 $0<Z\le1$，其中 A 任取。原积分在 $Z\ge1$ 给 $O(Z^{2-2/3})$。对 $c>2$，$e^{-(c-\sigma_*)u}g(u)$ 及 $K(c+it)$ 均可积。竖线反演即普通傅里叶反演，故

$$
 K(s)=\int_{-\infty}^{\infty}g(u)e^{-(s-\sigma_*)u}\,du\quad(\Re s>2).
$$

其负半轴积分是整函数。若 $M_2<\infty$，则 $A(U)=\int_0^U|g(u)|^2du=O(1+U)$。由 Cauchy–Schwarz 和分部积分，正半轴积分在任意 $\Re s\ge\sigma_*+\delta$（$\delta>0$）绝对且局部一致收敛。解析唯一性使已知的亚纯 K 在开半平面 $\Re s>\sigma_*$ 内全纯。又由 $A(U)$ 的定义和分部积分，

$$
 \limsup_{\delta\downarrow0}\ \delta\int_0^\infty e^{-\delta u}|g(u)|^2du
 =\limsup_{\delta\downarrow0}\ \delta^2\int_0^\infty e^{-\delta U}A(U)dU\ \le M_2 .
$$

在边界频率 t 上，$\delta K(\sigma_*+\delta+it)$ 的模因而有界，负半轴的贡献乘 δ 后趋零。这排除了边界高阶极点。若该点为简单极点，这一极限恰为其留数。对给定的有限组不同频率，在概率测度 $\delta e^{-\delta u}du$（$u\ge0$）中取向量 $e^{it_j u}$，其 Gram 矩阵的对角为 1，非对角为 $\delta/(\delta\pm i(t_j-t_k))$，故趋于单位阵。正交投影不增加范数，将 g 投影到这些向量的张成空间并令 δ 趋零，即得所给留数平方和下界。最后，若均方有限，已知存活的各极点必都在边界或更左，而主文已在闭左端的条带找到无穷多个；因此边界至少有一个非零留数，$M_2>0$。证毕。
