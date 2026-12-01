# 同一原核的反射配对与零密度分层：全实数正性扩展至 10^34

日期：2026-12-01（Asia/Shanghai）。

作者分工：`negative_budget` 推导与精确有理实现；父线程提供并核对 Chourasiya–Simonič 新来源；`source_recovery` 核对密度公式、重数、反射因子、边界及数值。均属于共享上下文的作者协作，不作为独立 Review。

## 1. 结论及实际增量

保留第11、12轮同一个核与完整整数背景：

\[
\Omega_x(t)=\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其余},
\end{cases}
\qquad
G(x)=\sum_{n\ge1}(1-\mathbf1_{\mathbb P}(n)\log n)\Omega_x(n).
\]

本稿得到分别固定外部依赖的无条件有限范围结果：

\[
\boxed{G(x)>\sqrt x/50\quad(1\le x\le10^{29},\ x\in\mathbb R)}\tag{T18}
\]

使用 Kadiri–Lumley–Ng (2018) 的显式零密度估计；再结合 Chourasiya–Simonič, arXiv:2507.15184v2 (2025-09-30) 的 Corollary 1 / 表1及式(119) / 表4，得到

\[
\boxed{G(x)>\sqrt x/50\quad(1\le x\le10^{34},\ x\in\mathbb R).}\tag{T25}
\]

新解析区间本身还有更大余量：

\[
\boxed{G(x)>2\sqrt x/25\quad(10^{14}\le x\le10^{33}).}\tag{T25a}
\]

第12轮已经给出所有实数 \(1\le x\le3\cdot10^{19}\) 上的 \(\sqrt x/50\) 余量。本文复用其初段及有限高度证明，不重算其素数、核值或零点；新增步骤是高零点的反射配对、实部分层、显式密度尾积分，以及这些费用与原平方偏置的准确接合。新上端相对原上端增加 \(10^{34}/(3\cdot10^{19})=10^{15}/3\) 倍。

本文是 Heartbeat X6 已有固定原生轴辅助标量观察接口的继续研究。完整整数道路、合数背景和素数权重均保留；这些标量尾估计没有宣称替代完整多轴原生状态。

## 2. 精确复用的前驱

第12轮 `finite_height/FINITE_HEIGHT_SIGN_TRANSFER.md` 已逐项证明，对实数 \(x>1\)，

\[
G(x)=T(x)-K(x)+Q(x),\qquad |K(x)|\le2,
\]

\[
T(x)=Z(x)+J(x),\qquad J(x)\ge0,
\qquad c_\rho=\frac1{\rho(1-\rho)},\quad |c_\rho|\le\gamma^{-2}.
\]

后文使用的准确零点项是

\[
Z(x)=\sum_\rho c_\rho x^\rho(3\,2^\rho-4^\rho-2).\tag{2.1}
\]

所有零点按重数计；该和绝对收敛。平凡零点的三点尾非负。

固定 \(H=3\cdot10^{12}\)。Platt–Trudgian 的已发表有限高度验证覆盖 \(|\gamma|\le H\) 的全部零点。第12轮从 Rosser 计数积分精确认证

\[
R_H:=\sum_{|\gamma|>H}\gamma^{-2}<3\cdot10^{-12}.\tag{2.2}
\]

其低谱质量不依赖逐个零点的位置，且不要求高零点满足 RH：低谱负贡献不超过

\[
\sqrt x(C_T+4\sqrt2R_H),\qquad
\delta_*=(6\sqrt2-8)-C_T
>0.21997921744308347363772603210364505.\tag{2.3}
\]

若 \(|\vartheta(t)-t|\le\epsilon t\) 在 \([\sqrt x,2\sqrt x]\) 上成立，则平方贡献满足

\[
Q_2(x)\ge(6\sqrt2-8-2\sqrt2\epsilon)\sqrt x.
\]

因此，只要 \(E_H(x)\) 是高零点项绝对值除以 \(\sqrt x\) 的上界，就有

\[
\boxed{\frac{G(x)}{\sqrt x}\ge
\delta_*-2\sqrt2\epsilon-4\sqrt2R_H-E_H(x)-\frac2{\sqrt x}.}\tag{2.4}
\]

本文只替换 \(E_H\)。旧估计为 \(12\sqrt xR_H\)；其余项、原核和科学语义不变。

准确旧证书：`finite_height_certificate.json`，SHA-256
`063d29cb31979cb2b717767310d5bce6b1b9f28ed6bb7deb8f990fec9ef415c7`。
它读取的第11轮偏置常数证书 SHA-256 为
`4df1492d99051c6fc30568359d4787299f16960a42c036ea24684a514167ccb8`。

## 3. 反射配对：不将每个高零点都放到最右侧

令

\[
f_x(s)=(4x)^s+3(2x)^s+2x^s,
\qquad
q_x(s)=\frac{f_x(s)+f_x(1-s)}{2\sqrt x},
\quad \frac12\le s\le1.
\tag{3.1}
\]

对单个零点，式(2.1)中对应项绝对值不超过 \(\gamma^{-2}f_x(\beta)\)。函数方程把 \(\beta+i\gamma\) 与 \(1-\beta+i\gamma\) 配对，保留重数和 \(\gamma^{-2}\) 权重。对全高谱求和后准确有

\[
\sum_{|\gamma|>H}\frac{f_x(\beta)}{\gamma^2\sqrt x}
=\sum_{|\gamma|>H}\frac{q_x(\max\{\beta,1-\beta\})}{\gamma^2}.\tag{3.2}
\]

这里仍遍历每个实际零点；没有再次乘重数或将临界零点强行复制。定义正测度

\[
\mu_H=\sum_{|\gamma|>H}\gamma^{-2}
\delta_{\max\{\beta,1-\beta\}}.
\]

它的总质量为 \(R_H\)。于是

\[
\frac{|Z_{>H}(x)|}{\sqrt x}\le\int q_x(s)\,d\mu_H(s).\tag{3.3}
\]

一个立即后果是 \(q_x(1)=6\sqrt x+3/\sqrt x\)，故单纯反射已把旧的 \(12\sqrt xR_H\) 改为 \((6\sqrt x+3/\sqrt x)R_H\)。后面的密度分层进一步利用最右侧实际允许的零点数量。

## 4. 实部尾质量与零密度：系数8的来源

定义正虚部严格计数

\[
N_>(\sigma,T)=\#\{\rho:\beta>\sigma,\ 0<\gamma\le T\},
\quad \sigma\ge1/2,
\]

按重数计。对于 \(\mu_H((\sigma,1])\)，函数方程反射贡献左右两个实部，复共轭贡献上下两个虚部，因此

\[
\mu_H((\sigma,1])
=4\sum_{\gamma>H,\ \beta>\sigma}\gamma^{-2}.\tag{4.1}
\]

有限高度验证给 \(N_>(\sigma,H)=0\)。部分求和遂给

\[
\mu_H((\sigma,1])
=8\int_H^\infty\frac{N_>(\sigma,t)}{t^3}\,dt.\tag{4.2}
\]

若采用外部 \(\beta\ge\sigma\) 的计数，它包含所需严格子集，(4.2)改为上界即可。特别地，\(\sigma=1/2\) 时严格计数 \(N_>(1/2,H)=0\)，外部包含临界线的计数仅用于积分上界，不能把后者的边界值说成零。零点恰在某个高度不会影响该 Lebesgue 积分；在 \(H\) 上没有非临界零点，严格计数的边界项确为零。

设某条已验证的显式密度界为

\[
N_>(\sigma,t)\le A t^a(\log t)^b+B(\log t)^2,
\quad t\ge H,
\tag{4.3}
\]

其中 \(a<2\)、\(b\ge0\)。写 \(t=He^v\)，利用 \(28<\log H<29\) 和

\[
(\log H+v)^b
\le(\log H)^b\exp\!\left(\frac{bv}{\log H}\right)
\le29^b e^{bv/28},
\]

只要 \(2-a-b/28>0\)，就有纯常数上界

\[
\boxed{U_\sigma=
\frac8{H^2}\left[
\frac{A H^a29^b}{2-a-b/28}
+\frac{B29^2}{2-2/28}\right].}\tag{4.4}
\]

实际每层使用

\[
M_\sigma=\min\{3\cdot10^{-12},U_\sigma\}.\tag{4.5}
\]

一个阈值若位于两条外部表行的公共边界，可计算各条完整 \(U_\sigma\) 后取小者；不拼接不同表行的 \(A\)、\(B\)。

如果显式密度界另含 \(C\log t\)，则式(4.4)再加
\[
\frac8{H^2}\frac{C\,29}{2-1/28}.\tag{4.6}
\]
不同定理给出的完整 \(U_\sigma\) 也可分别计算后取最小值。

## 5. 有限正层差支付及全实区间覆盖

取 \(1/2\le\sigma_0<\sigma_1<\cdots<\sigma_m=1\)。因为 \(q_x\) 对 \(s\ge1/2\) 单调增加，逐点有

\[
q_x(u)\le q_x(\sigma_0)+
\sum_{j=0}^{m-1}[q_x(\sigma_{j+1})-q_x(\sigma_j)]\mathbf1_{u>\sigma_j}.
\]

故

\[
\boxed{E_H(x)=q_x(\sigma_0)(3\cdot10^{-12})+
\sum_{j=0}^{m-1}[q_x(\sigma_{j+1})-q_x(\sigma_j)]M_{\sigma_j}}\tag{5.1}
\]

是式(2.4)所需的上界。无密度输入的层使用总质量上界。实部恰在阈值处归入左侧，严格 \(>\) 指示与式(4.1)相符；完整覆盖没有边界缺口。

为覆盖所有实数 \(x\)，重写

\[
q_x(s)=2\cosh((s-\tfrac12)\log(4x))
+3\sqrt2\cosh((s-\tfrac12)\log(2x))
+2\cosh((s-\tfrac12)\log x).
\tag{5.2}
\]

对 \(u\ge0,L\ge0\)，\(u\sinh(uL)\) 随 \(u\) 增加。因此，当 \(x\ge1\) 时，\(q_x(\sigma_0)\) 及每个层差 \(q_x(\sigma_{j+1})-q_x(\sigma_j)\) 均随 \(x\) 不减。所有质量权非负，所以 \(E_H(x)\) 不减。认证窗口上端的费用便严格控制整个连续实区间；这不是采样式验证。

## 6. 外部密度输入与三组实际计算

### 6.1 2018年来源

Kadiri–Lumley–Ng, *Explicit zero density for the Riemann zeta function*, J. Math. Anal. Appl. 465 (2018), 22–46。使用作者2018年5月版的式(4.71)、表1（印刷第23页），对每个选定的表内固定 \(\sigma\) 取其整行：

\[
a=\frac83(1-\sigma),\qquad b=5-2\sigma.
\]

其中表行的 \(k=1\)，故原式中的两个对数因子准确合并。所需高度阈值 \(3.0610046\cdot10^{10}\) 小于本稿 \(H\)。完整表行在 `density_inputs.json`；分层阈值为

\[
0.80,\ 0.85,\ 0.86,\ldots,\ 0.99,\ 1.
\]

精确有理证书给

\[
E_H(10^{29})<0.16670612121356016788398980581238941.
\tag{6.1}
\]

### 6.2 2025年来源的式(119)

Chourasiya–Simonič, *An explicit form of Ingham's zero density estimate*, arXiv:2507.15184v2，2025-09-30。使用第6节式(119)、表4（印刷第31页），其明确覆盖每行整个闭实部区间及所有 \(T\ge3\cdot10^{12}\)：

\[
a=\frac83(1-\sigma),\qquad b=6-4\sigma.
\]

采用 \(\sigma_0=1/2\)，之后为 \(i/160\)、\(100\le i\le160\)。\(1/2\) 到 \(5/8\) 的首层只用总质量，随后60个阈值都在表4有效区间内。它们是谱尾支付参数，不是新测得的零点或普通素数观察。

精确有理证书给

\[
E_H(10^{33})<0.13683629221644081098749790719271327.
\tag{6.2}
\]

外部新定理在这里承担密度输入。反射正测度、层差转移和当前原核的正性范围是本文的应用推导。

### 6.3 同一2025年来源的 Corollary 1 与联合支付

该论文 Corollary 1、式(3)、表1（印刷第2页）另给对每个表内闭实部区间及 \(T\ge3\cdot10^{12}\) 成立的

\[
N(\sigma,T)\le B_1T^{3(1-\sigma)/(2-\sigma)}
(\log T)^{(7-5\sigma)/(2-\sigma)}
+B_2\log^2T+B_3\log T.
\tag{6.3}
\]

套用式(4.4)、(4.6)时，取
\(a=3(1-\sigma)/(2-\sigma)\)、
\(b=(7-5\sigma)/(2-\sigma)\)、
\(A=B_1,B=B_2,C=B_3\)。

本稿第三组证书取 \(\sigma=i/320\)、\(160\le i\le320\)，共160层。每层分别计算总尾、式(119)的全部适用整行、Corollary 1 的全部适用整行，最后取完整上界的最小值。所选方案与系数均逐层保留在证书中，没有将不同定理的部分系数混搭。

纯有理结果为

\[
\boxed{E_H(10^{34})<
0.17794657151599314528935950004256687.}\tag{6.4}
\]

这一层差网格是对全部未知高零点的解析包围，不是160个实际零点样本。各层的正性和单调性继续由第5节承担。

## 7. 平方、低谱与整数背景的统一支付

第12轮已经依据 Dusart 的 \(\vartheta\) 双侧估计证明：对所有 \(x\ge10^{14}\)，可取 \(\epsilon=1/1280\)。因为 \(\sqrt x\ge10^7\)、\(\log10^7>16\)，该估计在所需完整平方区间成立。

取严格上界 \(\sqrt2<283/200\)，统一费用为

| 费用 | 有理上界 |
|---|---:|
| 平方误差 \(2\sqrt2\epsilon\) | 0.0022109375 |
| 低谱质量调整 \(4\sqrt2R_H\) | 0.00000000001698 |
| 完整实整数背景 \(2/\sqrt x\) | 0.0000002 |

与三组高谱支付相加，分别得到

\[
\frac{G(x)}{\sqrt x}>
0.05106195871254330575373622629125564
\quad(10^{14}\le x\le10^{29}),
\tag{7.1}
\]

\[
\frac{G(x)}{\sqrt x}>
0.08093178770966266265022812491093178
\quad(10^{14}\le x\le10^{33}).
\tag{7.2}
\]

\[
\boxed{\frac{G(x)}{\sqrt x}>
0.03982150841011032834836653206107818
\quad(10^{14}\le x\le10^{34}).}\tag{7.3}
\]

前驱的全实数 \([1,3\cdot10^{19}]\) 证书与这些解析区间重叠，因此得到 (T18)、(T25)；式(7.2)还给 (T25a)。

## 8. 可直接复用的负预算上界

对任意 \(X\ge10^{14}\) 和 \([X,2X]\) 内的任意正权观察族 \(n_j\)，\(\sum w_j=1\)，由同一解析推导有

\[
\sum_j w_j\frac{G(n_j)_-^2}{n_j}
\le\left[
E_H(2X)+\frac{2\sqrt2}{1280}+4\sqrt2R_H+
\frac2{\sqrt X}-\delta_*
\right]_+^2.
\tag{8.1}
\]

这保留了全部未验证高零点的支付，适用于任意大的有限窗口。它在本次认证范围内给负预算为零；固定有限 \(H\) 的该包络随 \(X\) 增大，尚未给无界次多项式负预算。原母问题中的无界算术目标仍开放。

对 \(X=2^k\) 的完整二幂窗口，(T25)覆盖 \(0\le k\le111\)；第112窗只被覆盖到 \(10^{34}\)。这个结论来自全实数定理，无需逐点生成核值。

## 9. 精确算术、重放和证据范围

运行：

```bash
python certify_density_layers.py \
  --prior-height-certificate PATH_TO_R12/finite_height_certificate.json
```

输入：`density_inputs.json`。输出：`density_certificate.json`。

实现只使用 Python 整数及 `fractions.Fraction`。对每个代数幂 \(a^{p/q}\)，把固定精度分母乘入后，以整数 \(q\) 次根不等式认证上下界；每次都准确核对 \(r^q\le N<(r+1)^q\)。平方根、\(q\) 函数、层差及所有费用均以有理区间向外传播。\(28<\log H<29\) 以及 \(\log10^7>16\) 由正系数指数Taylor多项式和几何尾认证；这些是三个常数证明，不是素数或零点查询。

成本：新素数筛0，新增素数对数0，零点求值0，旧证书生成程序执行0。外部有限RH和密度定理的原始计算不被计为本脚本重跑。

## 来源

1. 冻结第12轮科学源：`11b17f47212ecdbc90b65e8951e4f15ff5c897d8`，路径 `research_notes/portable_direct/rh_finite_height_sign_exception_counts_20261130_e7559a/finite_height/FINITE_HEIGHT_SIGN_TRANSFER.md`。
2. KLN 2018 作者PDF：<https://www.cs.uleth.ca/~kadiri/articles/Explicit-zero-density-for-the-Riemann-zeta-function-JMAA-May2018.pdf>，式(4.71)、表1。实际已读取正文、计数定义、表格与阈值；不是从搜索摘要外推。
3. CS 2025 固定v2：<https://arxiv.org/pdf/2507.15184v2>，Corollary 1 / 表1及式(119) / 表4；版本记录 <https://arxiv.org/abs/2507.15184v2>。实际核对闭区间适用范围、\(T\) 阈值和按重数计数。
4. Platt–Trudgian 有限验证、Dusart平方输入、Rosser计数及初段证书仍在第12轮冻结依赖链中；本稿复用其已经固定的完整结论。
