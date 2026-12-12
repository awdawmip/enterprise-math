# P11 原始核的二 Selmer 维数、第一配对秩与二挠直和因子的联合正态极限

母题 55，`OBJ-P000-SIX-AXIS-ARITHMETIC-TROPICAL-INTEGRATION`。`EM-DVR-3EFD0A` 知情作者候选证明及复算，未经独立审查。使用经典外部数学，保持原生六条离散 Cell 空间轴和独立时间，不写正式任务、工具、审查或真值记录。

[前篇](../core98_sha/README.md)在专门构造的子族上证明第一配对秩无界，同时有理秩一致有界。这里转向全体允许的原始核。证明五个量有同一个正态涨落，给出平均有理秩的上界，并在密度一的核上取得大的二挠直和因子。证明包括从整数核到随机矩阵的误差估计。

## 1. 定理

在
\[
       1\le s< r\le X,\quad \gcd(r,s)=1,\quad r-s\text{ 奇}
\]
中排除保留输入 \((9,8),(11,8)\)，对余下的有序原始核等概率抽样。记
\[
  a=r^2-s^2,\quad b=2rs,\quad P=a+b,\quad Q=|a-b|,\quad D=P^2-Q^2=4ab,
\]
\[
               E=E_{r,s}:\quad y^2=x(x-P^2)(x-Q^2).
\]
记 \(W\) 为完整二 Selmer 群，\(V\) 为其按 \(0,P^2,Q^2\) 根序给出的竖直类 \((1,c,c)\) 子空间。写 \(R=\operatorname{rank}E(\mathbf Q)\)，\(\operatorname{Sha}=\operatorname{Sha}(E/\mathbf Q)\)。所有维数和配对秩都在 \(\mathbf F_2\) 上。取
\[
  \mathbf N=(n,v,h,t,s_2),
  \quad n=\dim W,\quad v=\dim V,\quad
  h=\operatorname{rank}\langle\, ,\,\rangle|_{V\times V},\quad
  t=\operatorname{rank}\langle\, ,\,\rangle|_{W\times W},\quad
  s_2=\dim\operatorname{Sha}[2],
\]
其中 \(\langle\, ,\,\rangle\) 为第一 Cassels 配对。以下令 \(X\to\infty\)，\(L=\log\log X\)，用自然对数，\(\Phi\) 为标准正态分布函数。

**联合极限定理。** 一致于全部实门槛，有
\[
  \sup_{x\in\mathbf R^5}
  \left|
    \Pr\!\left(\frac{N_j-3L}{\sqrt{5L}}\le x_j\ (1\le j\le5)\right)
                       -\Phi\!\left(\min_j x_j\right)
  \right|\ \ll\ \frac{\log L}{\sqrt L}.                            \tag{1}
\]
对任意 \(i,j\) 同时有
\[
  \mathbf E N_i=3L+O(\log L),\qquad
  \operatorname{Cov}(N_i,N_j)=5L+O(\sqrt L\log L).                  \tag{2}
\]
特别五个量在该标准化下共同趋于 \((Z_0,Z_0,Z_0,Z_0,Z_0)\)，其中 \(Z_0\) 是一个标准正态变量。

每个允许核上可以取
\[
      \operatorname{Sha}\simeq(\mathbf Z/2)^h\oplus G,\qquad
                R+\dim G[2]=n-2-h.
\]
这里 \(h\) 为偶数，直和因子上 Cassels–Tate 配对非退化。记
\(B_0=R+\dim G[2]+\dim(W/V)\)。有绝对常数 \(C_0\) 使
\[
           \Pr(B_0>C_0\log L)\ll L^{-9},\qquad
                         \mathbf E B_0^2\ll(\log L)^2.              \tag{3}
\]
因此平均有理秩至多为 \(O(\log\log\log X)\)。对任意固定 \(\epsilon>0\)，除去比例趋于零的例外，能在整个 \(\operatorname{Sha}\) 中分出维数介于 \((3-\epsilon)L\) 和 \((3+\epsilon)L\) 之间的初等二群。更细地，由 (1) 对任意实 \(u\)，分出的这个因子的维数大于 \(3L+u\sqrt{5L}\) 的概率为 \(1-\Phi(u)+O(\log L/\sqrt L)\)。

## 2. 证明安排

1. [任意窗口的确定性估计](arithmetic.md)先由完整二 Selmer 的局部兼容矩阵给出 \(n\) 的上界，再从竖直配对本身给出 \(h\) 的下界。两界共享主项 \(Z\)，即窗口中 \(ab\) 的不同奇素因子数减去 \(PQ\) 的不同 \(1\bmod8\) 素因子数。这里只抽取部分素数，须计入窗口外素因子和重复赋值造成的秩误差。
2. [局部标记](labels.md)证明一个随 \(X\) 增长的窗口中，所有素数的整组标记分布可换成独立模型，同时控制遗漏、重复赋值和大偏差。\(ab\) 与 \(PQ\) 的两类计数分别给出 \(4L\) 和 \(L\) 的一阶主项，故差值的均值与方差分别以 \(3L,5L\) 为首项。
3. [剩余位比较](symbols.md)保留标记素数所在的二进区间和模 8 余类。对所需的每对素数只取一个方向的二次剩余位，利用二次字符区间和与 Fourier 展开，证明在该信息层次上可换成均匀独立的位。
4. [限制矩阵与转回真实样本](probability.md)先证明 \(h\) 的下界只损失 \(O(\log L)\)，除去概率 \(O(L^{-9})\) 的例外。再证明五个量与同一个 \(Z\) 的二范数差均为 \(O(\log L)\)，由此得到 (1)–(3)。对 (2) 的非对角情形，分别将 \(N_i,N_j\) 换成 \(Z\)，每次的协方差误差用 Cauchy 不等式即为 \(O(\sqrt L\log L)\)。

[有限核对及来源](examples.md)列出程序、摘要和依赖。数值复算检查有限恒等式与秩不等式，联合极限由上述证明给出。抽样按 \(r\) 截断，没有改用椭圆曲线的通常高度。这里不假设 \(\operatorname{Sha}\) 有限，也没有证明平均有理秩一致有界、固定秩密度或严格纤维的典型大小。

全文只用第一配对。没有对两项保留输入求值或搜索点，没有请求 Magma、求高阶位或操作 `RS-P11-CORE98-EXISTING-MAGMA-MIXED-BIT`。不主张历史首创、独立验证或母题关闭。
