# 未取得的最右实部：真实深负例定理与抽象密度障碍

状态：本轮作者推导。第 1–2 节针对原固定核 \(G\)；第 3–5 节是一个明确不等于实际 \(\zeta\) 零点/普通素数源的抽象模型，用于界定既有谱方法的推论范围。它不是反 RH 例子。

## 1. 无需最右零点存在的逐幂深度计数

沿用前驱

\[
\Theta=\sup_\rho\Re\rho,
\quad\kappa=2\Theta-1,
\quad |G(x)|\ll x^\Theta.
\]

当 \(\neg\mathrm{RH}\) 时，\(\kappa>0\)。对任意预先固定的
\(a<\Theta\) 及 \(c>0\)，定义

\[
C_{a,-}(B;c)=\#\{n\le B:G(n)<-c n^a\},
\quad
C_{a,+}(B;c)=\#\{n\le B:G(n)>c n^a\}.
\]

**定理 1.1。** 假定 \(\neg\mathrm{RH}\)。无须假设 \(\Theta\) 被零点取得，两侧分别满足

\[
\boxed{
\limsup_{B\to\infty}
\frac{\log(1+C_{a,\pm}(B;c))}{\log B}=1.
}
\tag{1.1}
\]

对于本轮前驱的任意预先固定 \(0<\alpha\le1\) 网格，
\(M_k=2^{\lceil\alpha k\rceil}\)、\(X=2^k\)，令

\[
J_{k,a,-}(c)=\#\{i:G(x_{k,i})<-c x_{k,i}^a\}
\]

并类似定义正侧。则

\[
\boxed{
\limsup_{k\to\infty}
\frac{\log(1+J_{k,a,\pm}(c))}{\log X}=\alpha.
}
\tag{1.2}
\]

### 证明

使用前驱已证的两项输入：节点平方预算 \(\mathcal A_{k,\pm}^2\) 的准确指数为 \(\kappa\)，帽权满足
\(\sum_i\mu_i\ll X^{-1}\)、\(\max_i\mu_i\ll X^{-1-\alpha}\)。浅层节点的幅度至多 \(c\max(1,2^a)X^a\)，其能量至多 \(O(X^{2a-1})\)。深层每个节点的贡献至多 \(O(X^{\kappa-\alpha})\)。所以

\[
\mathcal A_{k,\pm}^2
\ll X^{2a-1}+X^{\kappa-\alpha}J_{k,a,\pm}(c).
\tag{1.3}
\]

若深层计数上指数小于 \(\alpha\)，(1.3) 右边的能量指数严格小于 \(\kappa\)，因为 \(2a-1<\kappa\) 且 \(\kappa>0\)，矛盾。这给 (1.2)。令 \(\alpha=1\)，再将二幂窗口计数与累计整数计数比较，得 (1.1)。

这是从平方根乘次多项式阈值扩展到每个严格低于 \(x^\Theta\) 的固定幂阈值。它不声称在每个大窗口发生，也不声称正自然密度。

## 2. 若上确界没有取得，准确边缘幅度反而趋零

固定核的绝对零点展开可写成

\[
G(x)=\sum_\rho a_\rho x^\rho+O(\sqrt x),
\quad
a_\rho=\frac{3\,2^\rho-4^\rho-2}{\rho(1-\rho)},
\quad\sum_\rho|a_\rho|<\infty.
\tag{2.1}
\]

若 \(\Theta\) 未被任何零点取得，则必有 \(\Theta>1/2\)，且每个 \(\beta<\Theta\)。对所有 \(x\ge X\)，

\[
\frac{|G(x)|}{x^\Theta}
\le\sum_\rho|a_\rho|X^{-(\Theta-\beta)}
+O(X^{1/2-\Theta}).
\tag{2.2}
\]

对绝对可和级数作支配收敛，得到

\[
\boxed{G(x)=o(x^\Theta).}
\tag{2.3}
\]

所以此情形下，对于每个固定 \(c>0\)，阈值 \(c x^\Theta\) 的两侧越界最终都消失；与此同时，第 1 节说明每个固定 \(a<\Theta\) 仍有完整的深负例和深正例上计数指数。

这两件事并不冲突：一个趋零但比所有固定负幂都慢的尺度仍能维持同一上幂指数。特别地，不能把“逐个 \(a<\Theta\)”无损换成“某个固定 \(c x^\Theta\)”或正密度结论。

## 3. 抽象模型：零自然密度也可保留完整的负能量指数

以下给出一个可完全证明的障碍。它满足既有绝对谱、非实极点、实轴解析、反射对称和零点计数上界类型的条件，却不具有实际 \(\zeta\) 的特定零点、留数或普通素数来源。

固定 \(1/2<\vartheta<1\)，置 \(d_*=\vartheta-1/2\)，并对 \(j\ge1\) 定义

\[
\beta_j=\vartheta-\frac{d_*}{j+1},
\quad N_j=2^{4j},
\quad\omega_j=2^{2^{j+4}},
\quad M_j=N_j\omega_j,
\quad a_j=e^{-M_j^2}.
\]

Fejér 核和零均值三角块定义为

\[
F_N(u)=\frac1N\left|\sum_{m=0}^{N-1}e^{imu}\right|^2
=1+2\sum_{m=1}^{N-1}(1-m/N)\cos(mu),
\]

\[
P_j(t)=1-F_{N_j}(\omega_jt).
\]

最后令

\[
\boxed{
H(x)=\sqrt x+
\sum_{j\ge1}a_j\bigl(x^{\beta_j}+x^{1-\beta_j}\bigr)
P_j(\log x),\qquad x\ge1.
}
\tag{3.1}
\]

**模型性质。**

1. 级数及全部局部导数正常收敛；\(H\) 为光滑函数，\(|H(x)|\ll x^\vartheta\)、\(|H'(x)|\ll x^{\vartheta-1}\)。
2. 谱的实部具有 \(\beta\leftrightarrow1-\beta\) 对称，最右上确界 \(\vartheta\) 未取得；每项系数为 \(O(\gamma^{-2})\)，谱计数为 \(O(T)\)，因而也满足 \(O(T\log T)\)。
3. Mellin 变换在 \(\Re s>\vartheta\) 由积分给出，并亚纯延拓到全平面；在实轴 \(s>1/2\) 解析。每个所列非实极点的留数都非零。
4. 负整数集合满足
   \[
   \boxed{\#\{n\le B:H(n)<0\}=o(B).}
   \tag{3.2}
   \]
   因此其整数对数密度也为零。
5. 两侧加权能量的上幂指数仍各为 \(2\vartheta-1\)；对每个固定 \(a<\vartheta\)，深负例整数计数的上幂指数仍为 1。

这些性质的关键证明如下。

## 4. 模型的解析性与零密度证明

### 4.1 绝对谱与变换

由于 \(|P_j|\le N_j\)，且任意固定 \(r\ge0\) 均有
\(\sum_j a_jN_jM_j^r<\infty\)，第 1 条成立。不同 \(j\) 的正频率带
\([\omega_j,(N_j-1)\omega_j]\) 互不相交；频率是整数。至频率高度 \(T\) 的谱项数为 \(O(T)\)，且 \(a_j\le M_j^{-2}\le(m\omega_j)^{-2}\)。

变换明确为

\[
\widehat H(s)=\frac1{s-1/2}
-\sum_j a_j\sum_{m=1}^{N_j-1}(1-m/N_j)
\sum_{b\in\{\beta_j,1-\beta_j\}}
\left(\frac1{s-b-im\omega_j}+\frac1{s-b+im\omega_j}\right).
\tag{4.1}
\]

每个紧集只遇到有限个极点；其余级数一致绝对收敛。因此这里没有实轴隐藏奇点，也没有有限高度的极点聚积。

### 4.2 大多数对数相位上，每个晚期块为正

令

\[
B_j=\{t\pmod{2\pi}:F_{N_j}(\omega_jt)>1/4\}.
\]

由 \(F_N(u)\le1/[N\sin^2(u/2)]\)，每个 \(B_j\) 在周期 \(2\pi\) 内的相对测度至多 \(2/\sqrt{N_j}\)。所以

\[
\frac1{2\pi}\left|\bigcup_{j\ge J}B_j\right|
\le\sum_{j\ge J}2\,4^{-j}\longrightarrow0.
\tag{4.2}
\]

在该尾并集之外，所有 \(j\ge J\) 均有 \(P_j(t)\ge3/4\)。有限个早期块的最右实部严格小于 \(\beta_J\)，故第 \(J\) 个正块最终压过它们的全部绝对值。由此先得到连续负集的对数密度为零。

### 4.3 整数密度不依赖一个未经证明的连续到离散跳跃

还须支付越来越高的频率。令 \(T=\log B\)，并截断到

\[
K(T)=\max\{j:M_j^2\le4T\}.
\]

尾部在整个 \(1\le x\le B\) 的绝对值至多

\[
2e^{\vartheta T}\sum_{j>K(T)}N_je^{-M_j^2}
\le C e^{(\vartheta-2)T}.
\tag{4.3}
\]

固定 \(J\)，当 \(B\) 足够大，在某个与 \(B\) 无关的 \(x_J\) 之后，若
\(\log x\notin\bigcup_{J\le j\le K(T)}B_j\)，第 \(J\) 个块压过全部早期块；(4.3) 的尾又小于 \(\sqrt x/2\)。故此处 \(H(x)>0\)。

每个 \(B_j\) 是次数至多 \(M_j\) 的三角多项式超水平集，因此每周期的区间分量数为 \(O(M_j)\)。又
\(\sum_{j\le K(T)}M_j\le2M_{K(T)}\le4\sqrt T\)。在对数段 \([\log x_J,T]\) 中，全部分量数至多 \(O(T^{3/2})\)。映到 \(x\) 轴后，分量数不变，每个区间内的整数个数与长度相差至多 2。

令 \(m_J=|\bigcup_{j\ge J}B_j|\) 为一个周期内的测度。对任何这样的周期集，按长度 \(2\pi\) 的对数区间从 \(T\) 向左分块，得到

\[
\int_0^T e^t\mathbf1_{\cup_{j\ge J}B_j}(t)dt
\le\frac{m_J}{1-e^{-2\pi}}e^T.
\]

于是

\[
\#\{n\le B:H(n)<0\}
\le x_J+\frac{m_J}{1-e^{-2\pi}}B+O((\log B)^{3/2}).
\tag{4.4}
\]

先令 \(B\to\infty\)，再令 \(J\to\infty\)，由 (4.2) 得 (3.2)。这也说明，不能只依靠连续集合的测度零直接宣称整数密度零；(4.3) 的频率截断是必需支付。

### 4.4 负号并未最终消失

在 \(\log x=2\pi n\) 时，全部 \(P_j=1-N_j<0\)。因 \(\beta_1>1/2\)，这些点上 \(H(x)<0\) 最终成立。更强的整数数量性质由下一节的 Mellin 论证得到。

## 5. 为什么这个零密度负集仍具有完整上幂指数

若某一侧加权二阶能量的指数严格小于 \(2\vartheta-1\)，二幂 Cauchy–Schwarz 将使其非负 Mellin 变换在某个 \(\Re s>a\)、\(a<\vartheta\) 中收敛。式 (4.1) 在实轴 \(s>1/2\) 解析，结合非负 Mellin 变换的 Landau 性质，会迫使另一侧也在该半平面收敛。于是完整变换在该处解析，与某个 \(\beta_j>a\) 上的非零极点矛盾。

上界由 \(H=O(x^\vartheta)\) 给出。这与前驱同核能量证明是同一个抽象论证。\(H'\) 的已证界又使连续与整数能量的根误差有界，因此两侧整数能量准确指数都为 \(2\vartheta-1\)。最后用第 1 节的浅层/深层分解，得每个 \(a<\vartheta\) 的深负例上计数指数为 1。

所以这个模型同时有

\[
C_-(B)=o(B),
\qquad
\limsup\frac{\log(1+C_-(B))}{\log B}=1.
\]

原固定核的特定留数、实际 \(\zeta\) 零点排列和普通素数结构未被该模型实现。这一点还能量化：对于实际系数

\[
a_\rho=-\frac{(2^\rho-1)(2^\rho-2)}{\rho(1-\rho)},
\]

若 \(\beta\in[b_0,b_1]\subset(1/2,1)\)，反三角不等式直接给

\[
|a_\rho|\ge
\frac{(2^{b_0}-1)(2-2^{b_1})}{\gamma^2+1}.
\tag{5.1}
\]

本模型的 \(e^{-M_j^2}\) 留数没有满足这个实际系数下界。故不能把它用来否定实际 \(G\) 可能成立的正密度定理。它说明的是：要在不假设最右实部取得的情况下证明原 \(G\) 负例具有正密度，必须使用这些未被抽象模型覆盖的额外算术信息，或取得一个新的统一谱非集中估计。既有绝对可和谱加 Landau 指数本身不够。

## 6. 与现有振荡文献的关系

本稿第 1 节是既有准确能量指数的阈值推论；第 3 节为自包含障碍构造。外部相关而非本证明必需的主来源是 Mahatab–Mukhopadhyay, *Measure Theoretic Aspects of Oscillations of Error Terms*, 作者稿 <https://arxiv.org/pdf/1512.03144>，其第 3 节研究由 Mellin 奇点和均方输入推出振荡集测度下界。本轮已打开作者全文；该文并不提供实际原核当前所缺的无界相关上界。
