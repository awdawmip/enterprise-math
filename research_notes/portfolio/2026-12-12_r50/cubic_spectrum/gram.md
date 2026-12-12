# 多项式个扭转在素元层上的 Gram 阵

这一节只用[冻结稿普通大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L181-L196)、[三次互反与 Kummer 判据](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L24-L64)、[固定域素理想定理与 Siegel–Walfisz 估计](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L99-L126)。不要求多项式导子上逐个有素理想定理的相对余项。

取 $L=\log B$，记
$$
        Z_B=\sum_{\pi\in\mathcal P_B}(N\pi/B)^{-1/3}
             \sim B I/L,\qquad e_v=b_v/\sqrt{Z_B}.
$$
若 $1\le T\le B^{1/50}$，在 $\mathcal V_T=\{v\in\mathcal V:Nv\le T\}$ 定义 $A_T=(\langle e_w,e_v\rangle)_{v,w}$。则对每个固定 $D>0$，一致有

$$
             \sum_{v,w\in\mathcal V_T}
              |(A_T)_{vw}-[v=w]|^2\ll_D T L^{-D}.                         \tag{14}
$$

因此对 $T$ 达正幂长度，除至多 $O_D(T L^{-D})$ 个特征值外，其余都在 $[1-1/L,1+1/L]$。这不保证每一个特征值都在该区间。

## 1. 一个小导子一阶绝对矩

令 $Q=B^{1/20}$，$\mathcal X$ 为导子范数至多 $Q$、3 上导子整除固定模、无穷型平凡的本原非主三次射线类特征。定义
$$
 s(\chi)=\frac1{Z_B}
      \sum_{\pi\in\mathcal P_B}(N\pi/B)^{-1/3}\chi(\pi).
$$
存在固定常数 $C$ 使
$$
                         \sum_{\chi\in\mathcal X}|s(\chi)|\ll L^C.         \tag{15}
$$

先证未归一化、带 von Mangoldt 权、截在 $B\le Nn\le y\le2B$ 的一阶绝对矩 $\ll B L^{C'}$，对 $y$ 一致。采用[冻结稿短 Möbius 恒等式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dual.tex#L293-L350)。令 $M(n)=\mu(n)1_{Nn\le\sqrt{2B}}$，则在 $Nn\le2B$ 上
$$
                    \Lambda=(2M-M*M*1)*\log N .
$$
这里 $1$ 为常数函数。因卷积单位减去 $M*1$ 的卷积平方在此区间为零，恒等式也可直接卷积验证。

每项二进分割成至多四个因子，长度乘积 $\asymp B$。设最长长度为 $V$。

**$V\le B^{4/5}$。** 将该因子与其余因子的乘积作为两块，长度 $V,U$，则 $\min(U,V)\gg B^{1/5}$。两块系数的平方和分别至多为长度乘固定对数幂，由固定阶除数函数矩即可。精确保留总范数区间，只需付 $O(L^2)$ 的分离成本。具体地，把两块范数比较中的两侧值按大小共同编号，等值同秩，在足够大的循环群上对秩差非负的区间指标作有限 Fourier 展开。每项分成两侧模一因子，总绝对和为秩数的对数级，见[双块证明末节](../cubic/two_blocks.md)。上下两个界分别处理。由 Cauchy 和普通大筛，每个分离项的绝对矩至多
$$
             L^{O(1)}\sqrt{(U+Q^2)U(V+Q^2)V}
                \ll B L^{O(1)} .
$$
这里即使二进块乘积形成的是固定比例区间，也只需再分成有界个二进层。

**$V>B^{4/5}$。** 最长因子只能是 $1$ 或 $\log N$。固定其余因子，剩下一个范数区间上的完整非主特征和，可带一重对数。设本原导子为 $\mathfrak f$，模 $[(3),\mathfrak f]$ 的主生成元剩余类上完整和为零。事实上可将模 $\mathfrak f$ 的单位类代表选到与 3 互素，再乘单位化为主生成元，特征值不变。于是主生成元单位类群上的限制仍非主。按类计格点，面积项抵消，边界误差合计
$O((Q+\sqrt{VQ})L)$，对数用分部求和。所有其余因子的选择至多 $O(B^{1/5})$，特征数 $O(Q^2)$，因为类数为一。总量
$$
        \ll L^{O(1)} Q^2 B^{1/5}(Q+\sqrt{BQ})\ll B^{33/40}L^{O(1)} .
$$

对数个分割的固定次幂计入 $C'$。去掉高次素元幂每个特征至多损失 $O(B^{1/2}L^2)$，再对 $(N\pi/B)^{-1/3}/\log N\pi$ 分部求和，除以 $Z_B$ 得 (15)。

## 2. 同一商特征有多少对

对角元恰为 1。若 $v\ne w$，则 $v/w$ 不是 $K=\mathbb Q(\omega)$ 中的立方。各素指数差绝对值至多 2。若全为零，单位商也只有 $\omega,\omega^2$ 两种非平凡可能，均非立方。取 $vw^2$ 使用 Kummer 判据，故
$$
                 (A_T)_{vw}=s(\chi)
$$
对一个本原非主三次特征成立。因 $T<B$，大素元不遇到去掉的 Euler 因子。由互反，3 外导子恰由两个标签上指数不同的素元各一次构成，3 上导子有固定界。故其范数 $q\ll T^2\le B^{1/25}$，充分大时属于 $\mathcal X$。

固定这个本原特征。记 3 外导子的素元集为 $S$，其范数积 $\asymp q$。两个标签在 $S$ 外除 $\eta$ 以外的部分完全相同，记这个公共主生成元为 $a$。在 $S$ 内的指数分配至多为 $9^{|S|}$，而两个 $S$ 内部分的范数积至少是 $\prod_{\rho\in S}N\rho$。故 $Na\ll T/\sqrt q$，从而对应有序对至多为
$$
                         O_\epsilon(Tq^{-1/2+\epsilon}).
$$
这里 $9^{|S|}\ll_\epsilon q^\epsilon$，可由先固定有限多个小素元直接看出。

取 $\epsilon=1/6$，则 (14) 的左侧至多为
$$
       O\left(T\sum_{\chi\in\mathcal X}q^{-1/3}|s(\chi)|^2\right).
$$
当 $q>L^M$，用 $|s|\le1$ 及 (15)，括号内的和为 $O(L^{C-M/3})$。当 $q\le L^M$，每项由固定域 Siegel–Walfisz 及分部求和省任意对数幂，特征数至多 $O(L^{2M})$。先选 $M$ 再选对数节省，得 (14)。最后以阈值 $1/L$ 对特征值的平方差求和，用 (14) 的 $D+2$ 即得所述异常个数。
