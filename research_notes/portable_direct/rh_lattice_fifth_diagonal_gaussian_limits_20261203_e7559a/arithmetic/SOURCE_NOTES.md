# 第 16 轮算术分支：主来源、权的识别与条件边界

访问日期：2026-12-03。以下只使用作者论文或出版方/数学文献馆原文。

## 1. 经典权的识别

Goldston–Yıldırım, *Higher correlations of divisor sums related to primes II*，作者稿：

<https://arxiv.org/pdf/math/0412366>

已读式 (1.1)、其后 Selberg 最优性的说明及第 4 节式 (4.7)。文中的 \(\lambda_R(n)\) 与本项目第 15 轮有限有理权一致。故本轮不把该权本身、有限二次型最优性或 Ramanujan 表达宣称为新发明；研究增量是这些输入在原固定道路核中的真实误差支付与更长范围。

## 2. 本轮使用的无条件平方均值

C. Hooley, *On the Barban–Davenport–Halberstam theorem: XIII*, Acta Arithmetica 94 (2000), 53–86，DOI：

<https://doi.org/10.4064/aa-94-1-53-86>

出版方入口：

<https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/94/1/111886/on-the-barban-davenport-halberstam-theorem-xiii>

数学文献馆原文：

<https://matwbn.icm.edu.pl/ksiazki/aa/aa94/aa9414.pdf>

已实际读取原文 §3、式 (13)、式 (27)、式 (43)–(45) 及 p.66 Lemma 2 的全文文本。Lemma 2 给出

\[
\sum_{n\le t}\Lambda_R(n)^2=tV(R)+O(t\sqrt{\log t}),
\quad1\le R\le t\exp[-(\log t)^{3/5}],
\]

没有 RH 条件。它的粗误差仅是对数节省，足够用于本轮对角首系数，不能写成一个新的平方根精度结论。文献没有在此提供可直接使用的数值误差常数；本轮没有声称已认证它的数值起点。

### 归一化并非凭记号相似认定

Hooley 记 \(\Lambda_R(n)=V(R)\sum_{d\mid n,d\le R}\lambda_d^{H}\)。其 Lemma 1 前准确恒等式为

\[
\sum_{\substack{d\le R\\q\mid d}}
\frac{V(R)\lambda_d^{H}}d=\frac{\mu(q)}{\varphi(q)},
\quad q\le R.
\]

有限 Möbius 反演的唯一性说明 \(V(R)\lambda_d^{H}\) 正好是本稿 \(\lambda_d\)。其式 (27) 再给
\(V(R)^2\sum\lambda_d^{H}\lambda_e^{H}/[d,e]=V(R)\)，而本稿准确二次型为 \(h_R\)，所以 \(V(R)=h_R\)。这也固定了有限端点与外乘因子的对应。

原文文本检索可读；一次 PDF 图页截取请求未成功，未将其记录为视觉核验。本轮理论输入来自上述可读原文条款，不依赖没有读到的页面内容。

## 3. Walker 的更新不能去掉其 RH 假设

Aled Walker, *Correlations of sieve weights and distributions of zeros*，作者 v2（2022-05-06）：

<https://arxiv.org/pdf/2101.04418>

已读式 (1.1)–(1.4)、Proposition 1.2、Proposition 1.3 和第 3 节。其式 (1.1)–(1.2) 也准确匹配本稿的权。Proposition 1.2 对非零位移无条件；Proposition 1.3 的较强对角幂次误差明确假定 RH。本轮的无条件对角转移使用上一节 Hooley 的较粗误差，不使用这个条件性幂次误差。

Walker v2 第 3 节脚注 4 指出 Hooley 的某个 \(H_k\) Euler 因子漏写逆次方，并修正了素数 2 因子。正确结构可写为

\[
G_k(w)=\frac{B_{\rm odd}(w)H_{{\rm odd},k}(w)}{\zeta(w)}
\begin{cases}
1+(2^w-1)^{-1},&2\mid k,\\
1-(2^w-1)^{-1},&2\nmid k,
\end{cases}
\]

其中

\[
H_{{\rm odd},k}(w)=
\prod_{\substack{p\mid k\\p\ge3}}
\left(1-\frac{p}{p-1}p^{-w}\right)^{-1}.
\]

在 Hooley 无条件论证使用的靠近 \(\Re w=1\) 的零自由区域，分离后的素数 2 因子一致有界，奇素数逆因子也保留原论证所需的有限除数型控制。这一排印更正本身不会引入 RH；它也不是将 Walker 条件定理改写成无条件定理的许可。

## 4. 原核自身输入与本轮证据

原核 Bernoulli 分布恒等式、\(\operatorname{TV}(\Omega_1')=6\)、\(h_R=\log R+c_S+o(1)\)、\(W_R<8R\)、\(A_R<8R^2\) 接续第 15 轮已经保存的证明。

本轮 Fourier 同频合并、sinc² 间距均方界、连续尺度换元、闭整数能量费用均在主稿自包含证明。它们没有引用任何 RH、素数对猜想或尚未知的算术级数分布上界。

`certify_lattice_energy.py` 只对有限代数、Bernoulli 有理值和常数进行精确核查。Hooley 输入及其向原核的渐近转移属于解析证明部分；有限证书不代替这个输入，也没有赋予它一个未计算的数值有效起点。
