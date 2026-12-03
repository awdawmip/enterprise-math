# 每个充分大幂次窗口的双向深计数与均方误差门槛

日期：2026-12-03（UTC）。作者分支：finite_tail / spectral。
固定科学前驱：Round16 Source `27c758e11b3d34d8da630223b6b36fbc382b5c97`。
范围：P000 / Heartbeat X6 原固定标量观察 \(G=G_2\)，保留普通素数、完整整数背景、原权及真实端点。

本稿是作者推导，不是独立 Formal Review；不新增实际离线零点、素数查询或 G 查询。
全部新结论从已保存的完整累计极限和准确帽权推出，不重放前驱程序。

## 1. 固定输入、计数对象与主要结论

写

\[
\Theta=\sup_\rho\Re\rho,\qquad \kappa=2\Theta-1\in[0,1].
\]

第16轮高斯谱包定理已证，两个符号分别有

\[
S_\pm(B)=\sum_{n\le B}\frac{G(n)_\pm^2}{n^2},\qquad
\lim_{B\to\infty}\frac{\log(1+S_\pm(B))}{\log B}=\kappa.
\tag{1.1}
\]

若非 RH，则对每个固定 \(b<\Theta,d>0\)，

\[
\#\{n\le B:\ \pm G(n)>d n^b\}=B^{1+o(1)}.
\tag{1.2}
\]

沿用四分之一次方网格

\[
Y_k=2^k,\quad r_k=2^{\lfloor3k/4\rfloor},\quad
M_k=2^{\lceil k/4\rceil},\quad y_{k,i}=Y_k+i r_k
\quad(0\le i\le M_k),
\]

以及准确帽权

\[
\mu_{k,i}=\sum_{n=Y_k}^{2Y_k}\frac{\phi_{k,i}(n)}{n^2}.
\]

第16轮已证累计帽权单侧能量相对于 \(2^K\) 的完整指数是 \(\kappa\)，
累计 \(d y^b\) 深节点出现次数的完整指数是 \(1/4\)。
节点出现次数保留相邻闭窗口端点的两次出现；实际中心最多因此重复一次。

固定 \(\Lambda>1\)，令 \(B=X^\Lambda\)。本稿使用两类标签：

* \(\alpha=1\)：\(\mathscr L_1(X,\Lambda)=\{n\in\mathbb N:X\le n\le B\}\)，位置 \(y=n\)，权 \(w=n^{-2}\)。
* \(\alpha=1/4\)：令
  \[
  K_0=\lceil\log_2X\rceil,\qquad K_1=\lfloor\Lambda\log_2X\rfloor-1,
  \]
  并取 \(\mathscr L_{1/4}(X,\Lambda)=\{(k,i):K_0\le k\le K_1,0\le i\le M_k\}\)，位置 \(y=y_{k,i}\)，权 \(w=\mu_{k,i}\)。这些完整闭网格窗口全部包含于 \([X,B]\)。

定义两种深度约定

\[
N^{\rm pt}_{\alpha,\pm}(X; a,c)
=\#\{\ell\in\mathscr L_\alpha:\ \pm G(y_\ell)>c y_\ell^a\},
\]

\[
N^{\rm base}_{\alpha,\pm}(X; a,c)
=\#\{\ell\in\mathscr L_\alpha:\ \pm G(y_\ell)>c X^a\}.
\tag{1.3}
\]

这里 \(\Lambda,\alpha\) 在左侧略去，始终预先固定。

**定理 A（每个充分大的幂次窗口）。** 假设非 RH。对两个符号分别有：

\[
\boxed{a<\Theta, c>0
\quad\Longrightarrow\quad
\lim_{X\to\infty}\frac{\log(1+N^{\rm pt}_{\alpha,\pm}(X;a,c))}{\log X}
=\Lambda\alpha.}
\tag{1.4}
\]

\[
\boxed{a<\Lambda\Theta, c>0
\quad\Longrightarrow\quad
\lim_{X\to\infty}\frac{\log(1+N^{\rm base}_{\alpha,\pm}(X;a,c))}{\log X}
=\Lambda\alpha.}
\tag{1.5}
\]

等价地，对每个 \(\varepsilon>0\)，存在阈值 \(X_0\)，使每个 \(X\ge X_0\)
的相应深标签数至少为 \(X^{\Lambda\alpha-\varepsilon}\)。
阈值可依赖 \(G,\Lambda,a,c,\varepsilon\)，没有要求 \(\Theta\) 被取得。

窗口单侧能量以及在 (1.4) 或 (1.5) 深标签上保留的单侧能量均满足

\[
\boxed{\lim_{X\to\infty}
\frac{\log\left(1+\sum_{\mathscr L_\alpha}w_\ell G(y_\ell)_\pm^2\right)}{\log X}
=\Lambda\kappa.}
\tag{1.6}
\]

在 (1.6) 仅限制到上述任一种深标签集合时，右侧仍为 \(\Lambda\kappa\)。
整数计数的指数是 \(\Lambda\)，原四分之一网格计数的指数是 \(\Lambda/4\)。
去掉重复中心不会改变后一个指数。

这些是整个幂次窗口的结论；不把它们改写成每个单独二幂窗口的完整极限，
也不声称深例有正自然密度。

## 2. 由完整累计极限到全部幂次窗口

先记一个直接引理。设 \(F\) 非减且

\[
\lim_{Y\to\infty}\frac{\log(1+F(Y))}{\log Y}=d>0.
\]

对固定 \(1\le s<t\)，若 \(Y_-(X)=X^{s+o(1)}\)、\(Y_+(X)=X^{t+o(1)}\)，
则

\[
F(Y_+(X))-F(Y_-(X))=X^{td+o(1)}.
\tag{2.1}
\]

证明：任取足够小 \(\eta>0\)，有下端费用至多 \(X^{sd+\eta}\)，
上端质量至少 \(X^{td-\eta}\)。因 \(td>sd\)，前者最终不到后者的一半。
配合总上界即可。若有闭端点，额外有限个端点不影响所用粗前缀上界。

对整数深计数使用 (1.2)，在 \(X\) 与 \(X^\Lambda\) 相减，即得 (1.4)。
网格使用第16轮的累计深节点数，在 \(K_1\) 与 \(K_0-1\) 相减；
\(2^{K_1}=X^{\Lambda+o(1)}\)、\(2^{K_0-1}=X^{1+o(1)}\)，所以同样成立。
更一般地，删掉位置 \(y<X^s\) 的标签，只要 \(1<s<\Lambda\)，仍保留满指数
\(\Lambda\alpha\)：早期标签总数至多 \(O(X^{s\alpha})\)。

同理，对累计单侧能量相减得到 (1.6)。这里非 RH 给 \(\kappa>0\)，
因此低端能量指数与高端能量指数有严格差。

固定 \(a<\Theta\) 时，浅层能量在整数上至多

\[
c^2\sum_{n\le B}n^{2a-2}=B^{\max(0,2a-1)+o(1)},
\]

网格上由帽函数的单位分解也有相同指数。
因为 \(\max(0,2a-1)<\kappa\)，删除浅层不改变窗口能量的完整指数。

现在证明以窗口下端为基准的 (1.5)。给定 \(a<\Lambda\Theta\)，
选 \(b\) 与 \(s\) 满足

\[
\max\{1/2,a/\Lambda\}<b<\Theta,
\qquad 1<s<\Lambda,
\qquad sb>a.
\tag{2.2}
\]

在晚段 \(y\ge X^s\) 的 \(y^b\) 深标签上，有 \(y^b\ge X^{sb}>cX^a\)
（对充分大 X）。该晚段深计数仍有满指数，证明 (1.5)。
用 (2.1) 对晚段深能量作同样处理，证明下端基准深层的 (1.6)。

## 3. 深度边界：超过边界与未取得的临界值

前驱统一上界为

\[
|G(y)|\le81y^\Theta\quad(y\ge1).
\tag{3.1}
\]

因此，对每个固定 \(c>0\)：

\[
a>\Theta\ \Longrightarrow\ N^{\rm pt}_{\alpha,\pm}(X;a,c)=0
\quad\text{对充分大 X},
\tag{3.2}
\]

\[
a>\Lambda\Theta\ \Longrightarrow\ N^{\rm base}_{\alpha,\pm}(X;a,c)=0
\quad\text{对充分大 X}.
\tag{3.3}
\]

若非 RH 且 \(\Theta\) 未被任何零点取得，绝对收敛谱展开给

\[
G(y)=o(y^\Theta).
\tag{3.4}
\]

理由是每个谱项 \(a_\rho y^{\rho-\Theta}\to0\)，并由可求和的
\(\sum|a_\rho|\) 支配；余项 \(P(y)=O(\sqrt y)\) 也因
\(\Theta>1/2\) 而消失。这里**非 RH 限定不能删除**。

由 (3.4)，(3.2) 在 \(a=\Theta\) 仍成立，(3.3) 在

\[
a=\Lambda\Theta
\tag{3.5}
\]

仍成立。后者使用尾部统一的 little-o：
\(\sup_{y\in[X,B]}|G(y)|/B^\Theta\le
\sup_{y\ge X}|G(y)|/y^\Theta\to0\)。

若 \(\Theta\) 被取得，临界处的行为需要最高实部谱的实际幅度信息；
本稿不由 (3.1) 推出临界处的满计数，也不推出临界处空集。
第15轮最高实部近周期附录可在给定严格幅度余量后提供进一步结论，
但不是本稿的输入。

## 4. 任意实际观察的均方误差：严格幂次门槛

在每个幂次窗口的标签上，允许实际观察

\[
H_X(\ell)=G(y_\ell)+e_X(\ell).
\]

不同 X 的误差不必相同，也不要求点态最大误差趋零。定义真实权下的费用

\[
V_X^2=\sum_{\ell\in\mathscr L_\alpha(X,\Lambda)}w_\ell|e_X(\ell)|^2.
\tag{4.1}
\]

**定理 B（保留逐窗满计数的误差条件）。** 假设非 RH，且对某个固定实数 v，

\[
\boxed{V_X^2=O(X^v),\qquad v<\Lambda\kappa.}
\tag{4.2}
\]

则把定理 A 的计数条件中 G 换为 \(H_X\) 后，(1.4)、(1.5) 仍成立。
总单侧能量及对应深层单侧能量也仍具有完整指数 \(\Lambda\kappa\)。

### 4.1 权的准确下界与前缀数量

两类标签均满足

\[
w_\ell\ge\frac1{16}y_\ell^{-1-\alpha},
\qquad \#\{\ell:y_\ell\le Y\}\le20Y^\alpha.
\tag{4.3}
\]

整数情形可把常数分别改善为1。网格情形沿用已证

\[
\frac1{8M_kY_k}\le\mu_{k,i}\le\frac2{M_kY_k},
\qquad Y_k^\alpha\le M_k\le2Y_k^\alpha.
\]

因为 \(Y_k\le y_{k,i}\le2Y_k\)，得到 (4.3)。前缀数量是第16轮的
\(\sum_{k\le K}(M_k+1)<20(2^K)^{1/4}\)。

### 4.2 深标签不能被全部误差覆盖

先处理点态阈值 \(c y^a\)。选 b 满足

\[
\max\left\{a,\frac12,\frac{1+v/\Lambda}{2}\right\}<b<\Theta.
\tag{4.4}
\]

置

\[
q=2b-1>0,\qquad m=\Lambda q-v>0.
\]

选 \(0<\delta<\Lambda-1\)，令 \(s=\Lambda-\delta>1\)。
若 \(q>\alpha\)，还要求

\[
\delta(q-\alpha)\le m/2.
\tag{4.5}
\]

这总可做到。考虑真值满足 \(\pm G(y)>2y^b\) 的标签。
其总数是 \(X^{\Lambda\alpha+o(1)}\)。
删除 \(y<X^s\) 的标签，只损失 \(O(X^{s\alpha})\)。
再删除 \(|e_X|>y^b\) 的标签；称其为坏标签。
每个坏标签在 (4.1) 至少付出 \(y^{q-\alpha}/16\)。

若 \(q\ge\alpha\)，晚段上的坏标签数至多

\[
O\left(X^{v-s(q-\alpha)}\right)
=O\left(X^{\Lambda\alpha-m+\delta(q-\alpha)}\right)
=O\left(X^{\Lambda\alpha-m/2}\right).
\tag{4.6}
\]

若 \(q<\alpha\)，不能把递减权放在下端。此时用 \(y\le B\)，得坏标签数至多

\[
O\left(X^{v-\Lambda(q-\alpha)}\right)
=O\left(X^{\Lambda\alpha-m}\right).
\tag{4.7}
\]

两种删除均有固定正指数差。剩余标签仍有满指数，且

\[
\pm H_X\ge\pm G-|e_X|>y^b>c y^a
\]

对充分大 X 成立。这证明观测版 (1.4)。

对于下端阈值 \(cX^a\)，将 (4.4) 的 a 换成 \(a/\Lambda\)，
并缩小 \(\delta\) 使 \((\Lambda-\delta)b>a\)。
此时剩余晚段标签满足 \(\pm H_X>y^b\ge X^{sb}>cX^a\)，证明观测版 (1.5)。

### 4.3 能量及深层能量

逐点 \(|u_\pm-v_\pm|\le|u-v|\)，所以加权欧氏范数满足

\[
\left|\left(\sum w H_{X,\pm}^2\right)^{1/2}
-\left(\sum w G_\pm^2\right)^{1/2}\right|\le V_X.
\tag{4.8}
\]

因 (4.2) 与 \(\Lambda\kappa\) 有严格指数差，总观测单侧能量保留 (1.6)。
点态阈值的浅层能量仍由 \(c^2\sum w y^{2a}\) 支付，指数严格较低。
下端阈值则先限制到晚段 \(y\ge X^s\)，其中

\[
s<\Lambda,\qquad 2a-s<\Lambda\kappa.
\tag{4.9}
\]

因为 \(a<\Lambda\Theta=\Lambda(\kappa+1)/2\)，这样的 s 可选。
晚段真值能量仍有指数 \(\Lambda\kappa\)，晚段误差不超过总误差；
晚段的下端浅层费用由 \(c^2 X^{2a}\sum_{y\ge X^s}w=O(X^{2a-s})\) 支付。
整数与帽权都满足这里的权尾界。故下端深层观测能量也保留 (1.6)。

## 5. 临界误差指数不能仅以 little-o 替代

在任意误差类中，取

\[
H_X\equiv0,\qquad e_X(\ell)=-G(y_\ell).
\tag{5.1}
\]

它抹去了所有正负观察，所需费用却正好只是

\[
V_X^2=\sum_{\mathscr L_\alpha}wG(y)^2=X^{\Lambda\kappa+o(1)}.
\tag{5.2}
\]

非 RH 且 \(\Theta\) 未取得时，(3.4) 进一步给

\[
V_X^2=o(X^{\Lambda\kappa}).
\tag{5.3}
\]

整数情形用 \(G(n)^2\le\eta(X)^2 n^{\kappa+1}\)、\(\eta(X)\to0\)
求和；网格用每窗 \(\sum_i\mu_{k,i}\le2/Y_k\)，
再对 \(Y_k^\kappa\) 作几何求和。常数可依赖固定 \(\kappa>0\)。

因此，在没有误差额外结构时，单独的 (5.3) 不能代替 (4.2) 的固定幂次差。
这是所声明误差类的障碍，不是说实际匹配或实际除数修正会产生 (5.1)。

另有一个可用的反向费用界。若 \(a>\Lambda\Theta\)，或非 RH 且 \(\Theta\)
未取得而 \(a=\Lambda\Theta\)，则真值最终满足
\(|G(y)|\le(c/2)X^a\)。任一 \(\pm H_X>cX^a\) 的标签必有
\(|e_X|>(c/2)X^a\)。由 (4.3)，

\[
\boxed{\#\{\pm H_X>cX^a\}
=O\left(X^{v+\Lambda(1+\alpha)-2a}\right).}
\tag{5.4}
\]

若右侧指数为负，则这种标签最终不存在；指数为零时是 \(O(1)\)。
在未取得的临界 \(a=\Lambda\Theta\)，计数指数上界为

\[
\Lambda\alpha-(\Lambda\kappa-v),
\tag{5.5}
\]

与临界深度以下的满指数之间有严格差。

## 6. 已支付的逐二幂窗误差如何接入

设在每个闭二幂窗取得观察 \(H_k=G+e_k\)，并在对应的准确权下有

\[
V_k^2=\sum_{\ell\in\text{第 k 窗}}w_\ell|e_k(\ell)|^2
=O(Y_k^\tau).
\tag{6.1}
\]

若 \(\tau<\kappa\)，则在任意固定幂次窗口内累加 (6.1)，满足定理 B：

* \(\tau>0\) 时，总费用为 \(O(X^{\Lambda\tau})\)；
* \(\tau=0\) 时，总费用为 \(O(\log X)\)；
* \(\tau<0\) 时，总费用为 \(O(X^\tau)\)。

整数观察可以对每个整数采用其半开二幂窗 \([Y_k,2Y_k)\) 的版本，
闭窗费用仍控制该子集。网格则按节点出现次数保留各窗实际版本。
这避免假设两个闭窗对同一端点的实际观察必然相同。

特别地，固定 \(\eta>0\) 的 \(V_k^2=O(Y_k^{-\eta})\) 在非 RH 情形下
保留每个充分大幂次窗口中两个符号的全部深计数指数。

在 RH 下，原 G 最终有严格平方根正余量 \(G(y)\ge c_0\sqrt y\)。
凡 \(H_k\le0\) 的标签均满足 \(|e_k|\ge c_0\sqrt y\)，故每窗此类标签数至多

\[
O(Y_k^\alpha V_k^2)=O(Y_k^{\alpha-\eta}).
\]

累加到幂次窗口得到

\[
\boxed{\#\{H\le0\}\ =\begin{cases}
O(X^{\Lambda(\alpha-\eta)}),&0<\eta<\alpha,\\
O(\log X),&\eta=\alpha,\\
0\ \text{最终},&\eta>\alpha.
\end{cases}}
\tag{6.2}
\]

最后一种先得 \(O(X^{\alpha-\eta})\to0\)，再用计数的整数性。

第16轮真实除数修正 \(F_R=G+\Delta_R\) 在
\(R_k=Y_k^{4/5-\varepsilon}\)、固定 \(0<\varepsilon<3/10\) 时，
已经支付闭整数费用

\[
\sum_{n=Y_k}^{2Y_k}\frac{|\Delta_{R_k}(n)|^2}{n^2}
=O(Y_k^{-5\varepsilon}).
\tag{6.3}
\]

因此该实际观察的整数版可直接取 \(\alpha=1,\eta=5\varepsilon\)，
取得本节所有结论。**(6.3) 不自动证明稀疏帽权费用**；
网格版必须独立取得它实际所用的 (6.1)。
若认证区间包含实际观察，其宽度在同一权下也满足 (6.1)，
则区间下端与真值的根误差由两项根费用之和控制，结论同样适用。

## 7. 无需累计前缀的稀疏幂次窗检查点

固定 \(\Lambda>1\)，允许只检查任意预先固定的无界实数序列 \(X_j\to\infty\)。
对真实原 G，以下等价：

\[
\boxed{\mathrm{RH}
\iff\exists\delta\in(0,\Lambda\alpha):
\#\{\ell\in\mathscr L_\alpha(X_j,\Lambda):G(y_\ell)<0\}
\le X_j^{\Lambda\alpha-\delta}
\quad\text{对无穷多个 j}.}
\tag{7.1}
\]

RH 下负标签最终为零。非 RH 下定理 A 给每个充分大 X 的满指数，
所以任何固定 \(\delta>0\) 的节省都不可能在无界检查点上成立。

若实际观察满足 (6.1) 且 \(\tau=-\eta<0\)，则相同等价式对实际负观察成立；
可在 RH 方向选任意

\[
0<\delta<\Lambda\min\{\eta,\alpha\}.
\tag{7.2}
\]

计数也可以改为 \(H\le0\)，或在已付认证宽度后改为区间下端不大于零。
这些检查点只需要各自的幂次窗口，不要求把此前所有窗口累计进来。
相邻检查窗可以不相交，序列增长速度没有上界要求。

## 8. 实际核查范围与依赖

新证明只使用以下固定本地前驱：

1. `research_round16/spectral/GAUSSIAN_PACKETS_AND_FULL_CUMULATIVE_EXPONENTS.md`：累计完整指数、深整数计数、绝对增长界。
2. `research_round16/CUMULATIVE_CHECKPOINT_CRITERIA.md`：原四分之一网格的累计完整指数、深节点计数、帽权单位分解及前缀数量。
3. `research_round16/NEGATIVE_COUNTS_WITH_MEAN_SQUARE_ERRORS.md`：帽权下界、已支付的实际整数除数修正误差。
4. `research_round15/arithmetic/UNATTAINED_EDGE_DEPTH_AND_DENSITY.md`：未取得最右实部时的 little-o；本稿第3节重新给出所需证明。

本稿没有新的外部事实依赖。`certify_power_window_parameters.py` 以精确有理数
检查第4节参数选择算法的严格间隙、两种递增/递减权方向和第5节临界指数恒等式。
有限检查不是渐近定理的替代；渐近结论由上述完整推导承担。
