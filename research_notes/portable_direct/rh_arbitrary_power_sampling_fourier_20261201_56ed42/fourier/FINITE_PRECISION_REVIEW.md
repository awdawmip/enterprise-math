# 固定无限盒核的有限 Fourier 分离：承重核验与精度预算

日期：2026-12-01（Asia/Hong_Kong）。当前主作者 `EM-DIRECT-56ED42` 群体内部的协作核验，非独立 Review。第13轮固定科学前驱：

`ec2e0c96394c64da59b11fcbb7f622711ab4aed4:research_notes/portable_direct/rh_positive_smoothing_polylog_observations_20261130_e7559a/`

已读取该轮 `FINITE_POSITIVE_SMOOTHING_RETURN.md`、盒宽和均值修正原文。第13轮的尾均值修正及 J⁻³ 阶不计作本轮新结论；本稿核验的是 Fourier 分离、避免2^J盒样条展开的有限求值及其明确误差/成本。

## 核验结论

父线程给出的主要公式、方向和常数成立。需要落实三点表述：

1. 有限均值修正核的支撑**包含于** [0,log4+S]；其准确支撑端点向内收缩半个尾宽。
2. 3/8·log(11X) 的最终误差可保留，并有足够空间支付有限精度；下文给明确预算。
3. 本实现应逐频率直接求 `cis(m·angle)`，不要使用未经控制的矩形复区间相位递推。后者会产生 wrapping；O(k) 位精度证明不覆盖这种实现。

在规定的有界精度基本/超越调用模型下，O((X+J+Q)M) 调用数成立；将超越函数拆成基本算术或改计位复杂度时须再支付相应内部成本。

## 1. 对象与卷积方向

令

\[
w(u)=\Omega_1(e^u),\qquad
h_j=\log\left(1+\frac1{4j(j+1)}\right),
\quad U=\sum_{j\ge1}h_jV_j,
\]

其中 V_j 独立且均匀于 [0,1]。第13轮固定了

\[
S=\sum_{j\ge1}h_j=\log(4/\pi)<1/4.
\]

因为 Ω_{xe^U}(n)=w(log(n/x)−U)，准确有

\[
F(x)=\mathbb E G(xe^U)
=\sum_n b_n W(\log(n/x)),
\quad W(z)=\mathbb E w(z-U),
\quad b_n=1-\mathbf1_{n\text{ prime}}\log n.
\tag{1.1}
\]

这里的卷积是 w 与 U 的分布卷积，没有反射 U，也没有对特征函数作除法或反卷积。

w 的支撑为 [0,log4]，分段导数分别为 2e⁻ᵘ、−4e⁻ᵘ、0，所以它在整条实轴上2-Lipschitz。它连续且在两个支撑端点为0。

直接积分得

\[
\int_\mathbb Rw(u)\,du=\log2.
\tag{1.2}
\]

## 2. C^{1,1} Taylor与均值修正

固定

\[
X=2^k, k\ge1,\quad q=k+2,\quad M=64q^2,
\quad J=\max\{q,\lceil X^{1/3}\rceil\}.
\tag{2.1}
\]

令 H_J=∑_{j≤J}h_j、τ_J=S−H_J，并设

\[
U_J^*=\sum_{j\le J}h_jV_j+\tau_J/2,
\quad W_J^*(z)=\mathbb Ew(z-U_J^*).
\]

准确支撑是

\[
\operatorname{supp}W_J^*
\subseteq[\tau_J/2,\log4+S-\tau_J/2]
\subseteq[0,\log4+S].
\tag{2.2}
\]

令 W_J=w*law(∑_{j≤J}h_jV_j)。先和第一只盒卷积，则其导数为

\[
\frac{w(z)-w(z-h_1)}{h_1}.
\]

该导数的 Lipschitz 常数至多4/h₁；再与其余概率分布卷积不会增加该常数。因此 W_J 属于全局 C^{1,1}，且二阶导数几乎处处满足 ∥W_J''∥∞≤4/h₁。无需在原核折点假设经典二阶可微。

置 R=∑_{j>J}h_j(V_j−1/2)，则 ER=0，并独立于前 J 盒。全局 C^{1,1} Taylor不等式给

\[
|W_J(z-\tau_J/2-R)-W_J(z-\tau_J/2)
+R W_J'(z-\tau_J/2)|
\le\frac2{h_1}R^2.
\]

取期望后一次项准确消去。又 h_j≤1/(4j²)，故

\[
\operatorname{Var}R
=\frac1{12}\sum_{j>J}h_j^2
\le\frac1{576J^3}.
\]

因此

\[
\boxed{\|W-W_J^*\|_\infty
\le\frac1{288h_1J^3}
<\frac1{32J^3}\le\frac1{32X}.}\tag{2.3}
\]

最后使用 h₁=log(9/8)>1/9 与 J³≥X。h₁ 的下界可由 log(1+t)>t/(1+t)、t=1/8直接得到。

## 3. 周期4不发生混叠

把 W_J^* 以周期4延拓。对所有 x∈[X,2X]、整数 X≤n≤11X，

\[
z=\log(n/x)\in[-\log2,\log11].
\]

此区间中，任何 z+4ℓ、ℓ≠0 都不落入 [0,log4+S]：

- 向右最近的副本始于 4−log2>log4+S；
- 向左最近的副本止于 log11−4<0。

故周期延拓值在全部所需 z 上准确等于非周期 W_J^*，没有未付的周期混叠项。

固定真核 W 的最大支撑端为 log4+S=log(16/π)。所以 x≤2X 时，真源支撑最多到 (32/π)X<11X；左端至少为x≥X。因而 [X,11X] 外的真实源贡献为0。有限 Fourier 多项式本身一般不紧支撑，所以算法应明确定义在这个已证明充分的有限源包上求和，不能向包外继续求无穷个多项式项。

## 4. Fourier系数及全部相位符号

令 ω_m=πm/2。采用重构约定

\[
W_{J,\mathrm{per}}^*(z)=\sum_{m\in\mathbb Z}c_m e^{i\omega_mz}.
\]

核的变换为

\[
K(s)=\int w(u)e^{su}\,du
=\frac{(2^s-1)(2^s-2)}{s(s-1)}.
\tag{4.1}
\]

所以 c₀=log2/4。对 m≠0，

\[
\boxed{c_m=\frac14K(-i\omega_m)
e^{-i\omega_m S/2}
\prod_{j=1}^J\operatorname{sinc}(\omega_mh_j/2).}\tag{4.2}
\]

其中 sinc(v)=sin(v)/v、sinc(0)=1。负相位来自 Fourier 系数定义中的 e⁻ⁱωᶻ；均值修正使有限变量均值仍恰为 S/2，因此相位用完整 S，而不是 H_J。

不存在特征函数倒数，sinc 的真实零点不会引入除零或病态反演。c₋ₘ=overline(c_m)，可按共轭对重构。

## 5. Fourier尾常数

对 ω≠0，

\[
|K(-i\omega)|\le\frac6{\omega^2}.
\tag{5.1}
\]

分子两个因子的模分别至多2与3，分母模为 |ω|√(1+ω²)≥ω²。

由 log(1+t)≥t/(1+t)，

\[
h_j\ge\frac1{(2j+1)^2}\ge\frac1{16j^2}.
\]

因为 J≥q，m>M 时只取前 q 个盒因子就有

\[
\prod_{j=1}^J|\operatorname{sinc}(\omega_mh_j/2)|
\le\left(\frac{32q^2}{\omega_m}\right)^q
\le\left(\frac M{2m}\right)^q.
\tag{5.2}
\]

最后一步只用 π≥2、M=64q²。令

\[
\widetilde W(z)=c_0+2\Re\sum_{m=1}^{M}c_m e^{i\omega_mz}.
\]

则两侧频率合计的尾满足

\[
\begin{aligned}
\|W_{J,\mathrm{per}}^*-\widetilde W\|_\infty
&\le\frac3{\omega_1^2}
\frac{M^q}{2^q}\sum_{m>M}m^{-q-2}\\
&\le\frac3{\omega_1^2(q+1)M}2^{-q}
<\frac1{256X}.
\end{aligned}\tag{5.3}
\]

这使用积分比较 ∑_{m>M}m⁻ᑫ⁻²≤M⁻ᑫ⁻¹/(q+1)、2⁻ᑫ=1/(4X)。实际上该常数还有很大余量。

系数本身绝对可和，周期核连续，故这个 Fourier 重构准确。可用 Fejér均值说明：连续原核与绝对收敛级数有相同全部 Fourier 系数，差函数的 Fejér均值恒零且一致逼近原差函数，因此差函数为零。

合并(2.3)、(5.3)，在所有所需 z 上有

\[
\boxed{|W(z)-\widetilde W(z)|<\frac9{256X}.}\tag{5.4}
\]

## 6. 有限源分离与精确算术误差

定义

\[
A_m=\sum_{n=X}^{11X}b_n e^{i\omega_m\log(n/X)},
\qquad A_0=\sum_{n=X}^{11X}b_n.
\]

则精确实数算术下的有限近似为

\[
\boxed{\widetilde F(x)=c_0A_0+
2\Re\sum_{m=1}^{M}c_mA_m
e^{-i\omega_m\log(x/X)}.}\tag{6.1}
\]

源相位为正，观察相位为负；因为 log(n/x)=log(n/X)−log(x/X)。这些方向与(4.2)一致。

设 L=log(11X)。源包长度为 N=10X+1，且 |b_n|≤L，所以

\[
\sup_{x\in[X,2X]}|F(x)-\widetilde F(x)|
<\frac{9(10X+1)}{256X}L
\le\frac{189}{512}L.
\tag{6.2}
\]

最后一步用 X≥2。这比3L/8=192L/512少了3L/512，为实际有限精度留出明确余量。

## 7. 稳定有限精度：逐频率直接求值

### 7.1 不使用未控矩形相位递推

对每个 m，直接求

\[
\operatorname{cis}(m\alpha)=\cos(m\alpha)+i\sin(m\alpha).
\]

α 为已认证的 log相位或固定常数相位。参数误差至多线性乘 m，不会因连续矩形复区间乘法出现 wrapping。各角参数的绝对大小为 O(M)=O(k²)，所需输入精度只须比输出再多 O(log M) 位。

普通复数中心及其明确的误差预算也可以实现同样结论；本审稿不依赖新的圆盘区间库。不能将本节结论直接用于未经另外证明的矩形区间幂递推。

### 7.2 sinc在零附近采用整函数分支

对 |v|≤1，用

\[
\operatorname{sinc}v=\sum_{a\ge0}\frac{(-1)^a v^{2a}}{(2a+1)!}
\]

及明确尾界；对 |v|>1，可用已认证 sin v 再除以 v。这样避免了极小盒宽造成的 sin(v)/v区间除法放大。还可用

\[
\operatorname{sinc}v=\int_0^1\cos(tv)\,dt,
\quad |\operatorname{sinc}'v|\le1/2
\]

证明实参数扰动的绝对条件数统一有界。h_j使用有理参数的 log1p形式；不把1+很小有理数先舍入成1。

### 7.3 一个充分的绝对误差预算

置 D=J+3，取

\[
\boxed{p=\left\lceil\log_2(2^{21}XMD)\right\rceil,
\qquad\delta=2^{-p}.}\tag{7.1}
\]

要求每个最终标量/复数基本块满足绝对误差≤δ：b_n、各直接cis相位、各sinc因子、K(−iω_m)、c₀等。基本乘加的绝对舍入也按≤δ预算；计算这些基本块时，输入相位额外留O(log M)位，有限内部求值须自行满足该输出精度。

下列保守界足够，不依赖抵消：

\[
|\widehat A_m-A_m|\le N(L+4)\delta,
\quad |A_m|\le NL,
\quad|\widehat A_m|\le2NL.
\tag{7.2}
\]

因为各sinc、相位、K的真实模都不超过1，且 Dδ极小，逐因子乘积误差给

\[
|\widehat c_m-c_m|\le8D\delta,
\quad |c_m|\le1/4.
\tag{7.3}
\]

例如乘积误差可递归为 E_{j+1}≤(1+δ)E_j+2δ，再用 Dδ≤1/32；最后除以4并计入舍入后，8Dδ仍充分。

对每项 \(\widehat c_m\widehat A_m\widehat{\operatorname{cis}}\) 展开误差，累计 M项、共轭倍数2、c₀A₀以及求和舍入，可保守取

\[
|\widehat F-\widetilde F|
\le100MDNL\delta.
\tag{7.4}
\]

因为 N≤11X，(7.1)使右端不超过

\[
\frac{1100}{2^{21}}L<\frac{L}{1024}.
\tag{7.5}
\]

因此，保留有限精度后的最终结论仍是

\[
\boxed{\sup_{x\in[X,2X]}|F(x)-\widehat F(x)|
<\left(\frac{189}{512}+\frac1{1024}\right)L
=\frac{379}{1024}L<\frac38L.}\tag{7.6}
\]

对离散给定观察列表，逐点保证其相位输入达到同一精度即可；若宣称作为整个连续区间上的算法，需要把 x 视为可按请求取得相应精度的输入，不能对未知不可计算实数作成本声明。

### 7.4 为什么工作位数仍是O(k)

这里 J=max(k+2,⌈2^{k/3}⌉)，M=64(k+2)²，故

\[
p=k+\log_2J+2\log_2(k+2)+O(1)=O(k).
\]

若使用相对精度浮点库，(7.1)首先是**绝对**误差预算。还需给最大中间量补整数部分保护位，例如以

\[
H=2^{12}(XLM+M^2+J^2+1)
\]

作保守幅值包络，再增加⌈log₂H⌉位，以及相位和内部求值所需的O(log M+log k)保护位。它们仍全部是O(k)。这一步不能省略成“mp.dps直接等于p”；p在此以二进制位计，并对应明确绝对预算。

直接cis只线性放大相位输入半径；sinc整函数分支、无倒数的盒因子乘积、有限源线性聚合均没有指数条件数。由此建立的是可实现的O(k)工作位数上界。实际代码仍应检查最终区间宽度或累计误差是否满足其宣称预算，不能把精确公式自动当作已执行认证。

## 8. 成本与原正核的关系

一次源包及其对数取得后：

- 构造全部 A_m：O(XM)个有界精度基本/直接超越调用；
- 构造全部 c_m：O(JM)个sinc/基本调用，无2^J子集展开；
- 对Q个观察点合成：O(QM)个基本/直接超越调用。

因此总调用数是

\[
\boxed{O((X+J+Q)M).}\tag{8.1}
\]

若 Q=O(k²)，则M=O(k²)，而源包取得仍包含筛到11X的成本，通常为O(X loglogX)的筛操作，另有实际对数求值。每个超越调用的内部位复杂度，以及输入节点自身的认证生成成本，必须按实际实现另计；(8.1)不声称端到端次线性，也不把O(k)位乘除当作常数位操作。

\(\widetilde W\) 可能在真实支撑外出现微小负值；它是误差认证的有限近似，不是新的正概率核。原固定 F 的正平滑性质仍属于 W；后续正负部预算应通过(7.6)及正负部映射的1-Lipschitz性质接回，不能直接宣称有限Fourier系数给出正求积权。

本稿没有运行第13轮旧生成器，没有重算旧素数数据，没有新尾Gauss参数。有限系数中的完整S相位、前J盒因子与显示的两个截尾界已经覆盖本方案所需尾信息。
