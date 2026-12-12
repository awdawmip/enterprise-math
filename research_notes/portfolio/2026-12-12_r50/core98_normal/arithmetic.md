# 任意素数窗口下的确定性秩估计

沿用[正文](README.md)的原始核和配对记号。设
\[
 a=r^2-s^2,\quad b=2rs,\quad P=a+b,\quad Q=|a-b|,\quad D=P^2-Q^2=4ab .
\]
\(a\) 奇、\(b\) 被 4 整除，\(P,Q\) 互素且奇。由
\(P=(r+s)^2-2s^2,\ a-b=(r-s)^2-2s^2\) 可知 \(PQ\) 的每个素因子都是 \(1\) 或 \(7\bmod8\)。以下集合只计不同的奇素数。

## 1. 四种标记和三张矩阵

取任意奇素数集合 \(\mathcal I\)，称为窗口。在窗口内作标记
\[
 \begin{aligned}
  \mathcal A&=\{p:p\mid a\},&\mathcal B&=\{p:p\mid b\},\\
  \mathcal C&=\{p:p\mid PQ,\ p\equiv1\bmod8\},&
  \mathcal F&=\{p:p\mid PQ,\ p\equiv7\bmod8\}.
 \end{aligned}
\]
四类互不相交。记 \(A,B,C,F\) 为各自个数，\(\mathcal D=\mathcal A\sqcup\mathcal B\) 按此顺序拼接。设 \(\eta_p(t)\) 为 Legendre 负号位。三张二元矩阵为
\[
      U=(\eta_p(q))_{\mathcal A\times\mathcal B},\quad
      J=(\eta_p(q))_{\mathcal C\times\mathcal D},\quad
      Y=(\eta_p(q))_{\mathcal F\times\mathcal D}.
\]
置 \(e\in\mathbf F_2^{A+B}\) 在 \(\mathcal A\) 上为 \(\eta_p(-1)\)，在 \(\mathcal B\) 上为零，定义
\[
 \begin{split}
 K&=\ker J,\quad \alpha=C-\operatorname{rank}J,\quad Z=A+B-C,\\
 H&=\begin{pmatrix}0&U\\U^t&0\end{pmatrix}+ee^t+Y^tY,\qquad
 \beta=\dim\operatorname{rad}(H|_{K\times K}).
 \end{split}                                                       \tag{4}
\]
\(\operatorname{rad}\) 表示与整个空间正交的向量所成的根基。这里 \(H\) 是对称矩阵，窗口截断后不要求交替。

用
\[
   T=\#\{p\mid PQD:p\text{ 奇且 }p\notin\mathcal I\}
       +\#\{p\in\mathcal F:p^2\mid PQ\}
\]
计可能遗漏的行、列或赋值。全群维数为 \(n\)，竖直维数为 \(v\)，竖直配对秩为 \(h\)。

**引理。** 对每个允许核和每个窗口均有
\[
 \begin{aligned}
   n-v&\le\alpha+T,\\
   n&\le Z+2+2\alpha+3T,\\
   h&\ge Z+\alpha-\beta-3T .                                     \tag{5}
 \end{aligned}
\]

## 2. 完整二 Selmer 的两条上界

将窗口扩到全部奇素数，用 \(d,m,J_*\) 分别记 \(\mathcal D,\mathcal C\) 的全体大小和完整的对应矩阵。设 \(\alpha_*=m-\operatorname{rank}J_*\)。由[完整群压缩](../core98_full/odd.md)第 3 节
\[
       v=1+\mathbf1_{32\mid D}+d-\operatorname{rank}J_*,
            \qquad n-v\le\alpha_* .
\]
特别，当 \(32\mid D\) 时，2 对 \(1\bmod8\) 的素数为平方，因此可以把 2 列提到独立的竖直基向量中。\(J\) 是 \(J_*\) 的子矩阵，故
\[
         \alpha_*\le\alpha+(m-C)\le\alpha+T,\qquad
                  d-m\le Z+T.
\]
代入即得 (5) 前两式。

## 3. 竖直配对下界，包括 \(a<b\) 的情形

向量 \(x\in\mathbf F_2^{A+B}\) 表示 \(\mathcal D\) 中选出的素数乘积 \(c>0\)。只考虑 \((1,c,c)\) 这些竖直类。\(x\in K\) 已表示在窗口中 \(\mathcal C\) 的所有平方条件。再施加窗口外的同类条件，得到 \(K'\subset K\)，余维至多 \(T\)。由同一局部像判据，\(K'\) 单射进完整 \(V\)。

对两个合格乘积 \(c,f\)，用 \([c,f]_p\) 表示 Hilbert 负号位。[竖直矩形式 (7)](../core98/README.md)给
\[
   \sum_{p\mid a,\ p\ {\rm odd}}[c,f]_p+
   \sum_{\substack{p\mid PQ\\p\equiv7\bmod8}}v_p(PQ)\eta_p(c)\eta_p(f).       \tag{6}
\]
须说明第一项为何可固定在 \(a\) 侧。当 \(a>b\)，\(P+Q=2a\) 的二进赋值为一，原式即此。当 \(a<b\)，原式在 \(b\) 的全部奇素因子处求和，再加 \([c,f]_2\)。因 \(c,f\) 正奇且支撑于 \(ab\)，实处和其他奇素数均无贡献，用 Hilbert 互反律就等于 (6) 第一项。这里 \(v_2(D)\ge4\)，故没有赋值三分支。原式中的四次剩余指数也都因 \(f\) 与 \(PQ\) 互素而为零。

(6) 第一项在 \(\mathcal D\) 的原素数基上给
\(\left(\begin{smallmatrix}0&U\\U^t&0\end{smallmatrix}\right)+ee^t\)。同属 \(\mathcal A\) 的不同素数用二次互反律，自项用 \([p,p]_p=\eta_p(-1)\)。同属 \(\mathcal B\) 的两项在所列地方全为单位。交叉项只取 \(\mathcal A\) 中的那处素数。(6) 第二项与 \(Y^t Y\) 只差窗口外或重复素因子的一些向量外积，秩差至多 \(T\)。

因此 \(H\) 在 \(K\) 上的秩为 \(\dim K-\beta=Z+\alpha-\beta\)，缩到 \(K'\) 最多损失 \(2T\)，再修正遗漏项最多损失 \(T\)。这个子空间的配对秩给 \(h\) 的下界，证毕。以上没有把任意平方类的形式矩阵认作已在 Selmer 群上定义的配对。
