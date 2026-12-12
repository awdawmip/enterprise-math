# 前缀上确界和极值向量的两次限制

记 $\mathcal B(X,Y)$ 为矩阵
$$
    \big(\chi_a(b)\big)_{\substack{\mu^2(a)=1,\ Na\le X\\
                                   \mu^2(b)=1,\ Y\le Nb\le2Y}}
$$
的算子范数**平方**。长边取前缀，短边取二进层。允许 $Y\ge1/2$，空矩阵记零。取 $C\ge4,\ 0<\epsilon\le1$，定义
$$
          S=S_{\epsilon,C}=
          \sup_{\substack{Y\ge1/2\\X\ge CY}}
          \frac{\mathcal B(X,Y)}
               {X^\epsilon\{X+(XY)^{2/3}\}} .                              \tag{4}
$$
本节及[一次 Poisson 估计](poisson.md)除明确说明外，所有隐常数都独立于 $C,\epsilon,S$。证明中另用的固定小幂损失将记为 $\eta$，与 $\epsilon$ 无关。

## 1. 反设和取极值

对每个 $\epsilon,C$，由[原始三次大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L158-L169)取损失幂 $\epsilon/2$ 得 $S<\infty$，因为 $(XY)^{\epsilon/2}\le X^\epsilon$。当 $1/2\le Y<1$ 时，改用短边上截断 $2Y\ge1$ 的版本，长度变化至多二倍，仍是同一估计。此处允许上界常数依赖 $\epsilon$，此后不再使用该常数。

若某个固定 $C$ 有 $\sup_{0<\epsilon\le1} S_{\epsilon,C}<\infty$，则对每个 $X,Y$ 令 $\epsilon\downarrow0$，即得 $X\ge CY$ 上不带损失的前缀界。说明它如何推出[正文式 (1)](README.md)。先由互反和转置取 $A\ge B$。输入 $Nb\le\sqrt A$ 时，用[普通大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L181-L196)对偶，平方代价 $\ll A$ 乘这一部分的输入能量。这里 $b$ 平方自由，$\chi_a(b)$ 在 $a$ 上的本原特征由 $b$ 区分，导子范数 $\ll\sqrt A$。将 $a$ 的前缀扩大到固定比例的加性平面盒也可得同一结论，见下段。对其余二进层 $Y\ge\sqrt A/2$，将行前缀扩大到 $X=\max(A,CY)\le CA$，算子范数平方 $\ll_C A+(AY)^{2/3}\ll_C(AY)^{2/3}$。在输出范数上用三角不等式再对层作 Cauchy，$\sum_Y(AY)^{2/3}\ll(AB)^{2/3}$。这一步只需一个固定 $C$。

为明确普通大筛的前缀版本，可把[原普通大筛证明](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L198-L232)中的输入直接支撑在 $Na\le A$。证明先把本原特征和控制为平面加性大筛，输入只需在直径 $O(\sqrt A)$ 的盒中，原点附近的前缀同样满足。也可把所有输入标签同时平移一个足够大的格点再用加性估计，模方不变。

故若正文式 (1) 失败，可以令 $C\to\infty$，并给每个 $C$ 选 $\epsilon$ 使 $S\to\infty$。对每一组取满足
$$
     A\ge CB,\qquad
     \mathcal B(A,B)=:\mathcal M\ge
             \tfrac12 S A^\epsilon\{A+R\},\qquad R=(AB)^{2/3}              \tag{5}
$$
的尺度。取这个有限矩阵 $T$ 的真极值单位向量 $c$，即 $T^*T c=\mathcal M c$。上确界只需接近，矩阵特征方程则取等号。

**尺度归约。** 若 $A\ge B^2$，普通大筛对偶直接给 $\mathcal M\ll A$，与 (5) 矛盾。因 $C\to\infty$，必有 $B\to\infty$。若 $B^{1+1/100}\le A\le B^2$，由[非平衡上界](https://github.com/awdawmip/enterprise-math/blob/c7f2f43f4d12b92d6c48f944d7a22ca348bb6eb2/research_notes/portfolio/2026-12-12_r50/cubic_dense/upper.md)可知 $\mathcal M\ll R$。具体地，$Na\le B^{1+1/200}$ 用一次原始三次大筛取固定足够小的损失幂，所得 $\ll R$。余下按 $a$ 二进分层，用非平衡上界取固定间隔 $1/300$，各层平方上界几何求和。于是只须处理
$$
         CB\le A\le B^{1+1/100},\qquad C\le B^{1/100}.                    \tag{6}
$$

## 2. 第一次限制给出除数质量

对任意主生成元 $e$ 记 $E=Ne$。令 $P_e$ 为保留 $e\mid b$ 坐标的正交投影，$D_e=\|P_e c\|^2$。若 $e$ 非平方自由则 $D_e=0$。由特征方程
$$
          \mathcal M D_e=\langle T P_e c,Tc\rangle,\qquad
          D_e^2\le\frac{\|T P_e c\|^2}{\mathcal M}.                        \tag{7}
$$
这第二个不等式保留了实际受限向量。初次先用 $\|T P_e c\|^2\le\mathcal B(A,B/E)D_e$。事实上 $b=en$，$\chi_a(e)$ 只贡献模至多一的行因子，$n$ 平方自由。对 $E\le B^{1/5}$，仍有 $A\ge CB/E$ 且 $A\le (B/E)^2$。由 (4)、(5)、(7)，
$$
                  D_e\le 4 E^{-2/3} .                                    \tag{8}
$$
若 $D_e=0$ 无需相除。此处 $A^\epsilon$ 在同一行尺度上正好消去。

## 3. 再估受限向量

固定 $\theta=10^{-5}$。对 $E\le B^{2\theta}$，令 $Y=B/E,\ R_e=(AY)^{2/3}=R E^{-2/3}$，并记
$$
 \mathcal L_e=\sum_{\substack{F=Nf\le B^\theta,\ V=Nl\le B^\theta\\m\mid f}}
       F^{-1}(Nm)^{-1/3}V^{-2/3}\,
       \min\{C,\max(1,V/E)\}^{2/3}\,D_{efl}.
$$
各个字母取主生成元。非平方自由乘积自动不计。由[一次 Poisson 估计](poisson.md)，一致有
$$
  \|T P_e c\|^2
        \ll R_e D_e+
             S A^\epsilon R_e (Y/A)^{1/3}\mathcal L_e .                   \tag{9}
$$
其中 $Y/A\le1/(CE)$。在 (9) 的右侧保持了 $D_{efl}$，不对所有受限矩阵分别用同一个最坏输入。

因 $EFV\le B^{4\theta}<B^{1/5}$，可以用 (8) 控制每个 $D_{efl}$。$\sum_f F^{-5/3}\tau(f)<\infty$，而
$$
 \sum_l V^{-4/3}\min\{C,\max(1,V/E)\}^{2/3}
                \ll 1+C^{1/3}E^{-1/3}.                                   \tag{10}
$$
确实 $V\le E$ 的部分绝对可和，$E<V\le CE$ 时至多
$E^{-2/3}\sum_{V\le CE}V^{-2/3}\ll C^{1/3}E^{-1/3}$，$V>CE$ 则至多 $C^{2/3}\sum_{V>CE}V^{-4/3}\ll C^{1/3}E^{-1/3}$。各处按主生成元求和，使用范数至多 $X$ 的个数 $O(X)$。所以
$$
                   \mathcal L_e\ll E^{-2/3}(1+C^{1/3}E^{-1/3}).
$$
由 (7)、(9) 和 (5)，再用 (8) 控制第一项，得
$$
  D_e^2\ll S^{-1}E^{-4/3}+ C^{-1/3}E^{-5/3}+E^{-2},
  \qquad
  \boxed{\displaystyle D_e\ll S^{-1/2}E^{-2/3}+E^{-5/6}.}                \tag{11}
$$

## 4. 未限制的向量

在 (9) 取 $e=1$。外部的 $F V\le B^{2\theta}$，恰在 (11) 的范围内。于是
$$
 \begin{aligned}
 \mathcal L_1
 &\ll S^{-1/2}\sum_l V^{-4/3}\min(C,V)^{2/3}
                   +\sum_l V^{-3/2}\min(C,V)^{2/3}\\
 &\ll S^{-1/2}C^{1/3}+C^{1/6}.
 \end{aligned}
$$
两次 $f$ 和 $m$ 的和均绝对有界。第一项用 (10)，第二项在 $V\le C$ 是 $\sum V^{-5/6}\ll C^{1/6}$，其后是 $C^{2/3}\sum V^{-3/2}\ll C^{1/6}$。现在 $D_1=1$，$\|Tc\|^2=\mathcal M$。由 (5)、(9) 得
$$
           1\ll S^{-1}+C^{-1/3}\mathcal L_1
             \ll S^{-1}+S^{-1/2}+C^{-1/6}.
$$
这与 $S,C$ 同时趋于无穷矛盾，完成正文式 (1)。只用 (8) 会给 $\mathcal L_1\ll C^{1/3}$，最后一步恰好没有严格节省。
