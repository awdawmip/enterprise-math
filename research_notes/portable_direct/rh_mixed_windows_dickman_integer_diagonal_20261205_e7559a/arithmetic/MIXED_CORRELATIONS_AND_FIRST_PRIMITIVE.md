# 原固定核的实际混合项：一次周期原函数与完整端点支付

第19轮作者分支：exception_arithmetic。仅在本目录写入；第18轮前驱冻结。
原固定核、完整整数与合数、普通素数、真实端点及倒数权保持不变。
本稿不以已知坏块非对角为负推断混合项的符号。

## 0. 本轮新的最小核对

旧的第18轮 R=7,W=6 手算预测失败记录保持，不用旧绿色套件充当本轮新证据。
本轮先把研究范围放在一次分部积分实际需要的核代数上。

执行前预测：令 \(f(u)=\Omega_1(u)\)、\(\nu=df'\)。
其原子依次为
\[
2\delta_1-\frac32\delta_2+\frac14\delta_4,
\]
连续密度在 \((1,2)\) 为 \(-4u^{-3}\)，在 \((2,4)\) 为 \(8u^{-3}\)。
因此
\[
\|\nu\|_{\rm TV}=6,\qquad
\boxed{\int_{[1,4]}\frac{d|\nu|(u)}u=\frac{205}{48}}.
\]

独立检查预先固定为：让符号微分从原核两段
\(2-2/u\)、\(4/u-1\) 生成导数与跳跃，再对所得绝对密度作有理端点积分。
不从上述预测值反推输入，不运行前驱生成器。
实际执行结果：PASS。符号微分独立给出三原子
2、-3/2、1/4，两段密度 -4/u^3、8/u^3，总变差6，
以及加权总变差205/48，均与事前预测相同。
该新证据只覆盖本轮将要使用的核代数；原失败记录不改判。

## 1. 准确对象

在 \([X,2X]\) 上固定整数 \(2\le W\le R<X\)，W 平方自由，沿用
\[
B=B_{R,W},\qquad F=F_{R,W},\qquad \Delta=\Delta_R,
\qquad G=F+B-\Delta.
\]
故实际混合项为
\[
M_{R,W}(X)=2\langle F,B\rangle_X
=2\langle G,B\rangle_X+2\langle\Delta,B\rangle_X-2\|B\|_X^2.
\]
这里 \(\langle f,g\rangle_X=\int_X^{2X}f(x)g(x)x^{-2}\,dx\)。
后续证明须分别支付三项，不把 F 直接替换成 G。

定义方便使用的有理参数费用
\[
\mathcal B_{X,R,W}
=\frac{W^2R^3(X+WR^2)}{X^4}.
\]
第18轮给
\[
\|B\|_X^2<6\mathcal B_{X,R,W},\qquad
\|\Delta\|_X^2<
\frac78\frac{R^3(X+R^2)}{X^4}
\le\frac7{8W^2}\mathcal B_{X,R,W}.
\tag{1.1}
\]
因此
\[
2|\langle\Delta,B\rangle_X|+2\|B\|_X^2
<15\mathcal B_{X,R,W},
\qquad
\|\Delta-B\|_X^2<9\mathcal B_{X,R,W}.
\tag{1.2}
\]
前者用 \(12+\sqrt{21}/W<15\)，后者用
\(\sqrt6+\sqrt{7/32}<3\)。这些费用从未省略。

## 2. 新的硬窗口结论

**定理2.1。** 对每个实数 \(X\ge3594642\)，以及上述整数 R、W，
同一原核的实际混合项满足

\[
\boxed{
|M_{R,W}(X)|
<
\frac{2W^2R^3}{X^2\log^2X}
+\frac{17W^2R^3}{X^3}
+\frac{15W^3R^5}{X^4}.}
\tag{2.1}
\]

并且实际保留观察的连续能量有绝对误差界

\[
\boxed{
\left|\|F_{R,W}\|_X^2-\|G\|_X^2\right|
<
\frac{5W^2R^3}{2X^2\log^2X}
+\frac{11W^2R^3}{X^3}
+\frac{9W^3R^5}{X^4}.}
\tag{2.2}
\]

这里是能量自身的绝对误差，不仅是根能量误差。
两式只涉及连续硬窗口；本稿没有据此声称同样的闭整数混合项结论。

若预先固定 \(r>0,\ 0\le w\le r\)，并在实际
\(2\le W\le R<X\) 范围内取 \(R\le X^r,\ W\le X^w\)，则闭区域

\[
\boxed{3r+2w\le2}
\tag{2.3}
\]

足以无条件推出 \(M_{R,W}(X)\to0\) 和
\(\|F_{R,W}\|_X^2-\|G\|_X^2\to0\)。

证明这一幂次结论时，第一项由 \(\log^{-2}X\) 支付边界；
第二项至少有 \(X^{-1}\)；而
\[
5r+3w=\frac53(3r+2w)-\frac w3\le\frac{10}3,
\]
所以第三项至少有 \(X^{-2/3}\)。特别地 r≤2/3。

一个完整的边界家族是
\[
R=\lfloor X^{1/2}\rfloor,\qquad
W=\prod_{p\le(\log X)/20}p.
\tag{2.4}
\]
由前驱 \(\vartheta(t)\le5t\)，有 \(W\le X^{1/4}\)；
在非平凡且 \(W\le R\) 的适用窗口内，
\[
|M_{R,W}(X)|
<\frac2{\log^2X}+\frac{17}X+\frac{15}{X^{3/4}},
\tag{2.5}
\]
\[
\left|\|F_{R,W}\|_X^2-\|G\|_X^2\right|
<\frac{5}{2\log^2X}+\frac{11}X+\frac9{X^{3/4}}.
\tag{2.6}
\]

## 3. 实际联合系数的一次周期原函数

沿用第18轮准确表示
\[
B(x)=\frac1{2x}\int_{[1,4]}S_{R,W}(xu)\,d\nu(u),
\]
\[
S_{R,W}(t)=-\frac1{2\pi^2}
\sum_q q^2b_q
\sum_{\substack{a\ne0\\(a,q)=1}}\frac{e(at/q)}{a^2},
\quad
b_{rs}=\frac{\mu(rs)}{\varphi(rs)}
(\mathbf1_{rs\le R}-h_r).
\]

再取一次周期原函数：
\[
T_{R,W}(t)=-\frac1{4\pi^3 i}
\sum_q q^3b_q
\sum_{\substack{a\ne0\\(a,q)=1}}\frac{e(at/q)}{a^3}.
\tag{3.1}
\]
有限分母和绝对收敛分子级数保证
\(T'_{R,W}=S_{R,W}\)，且 T 为实值。

**引理3.1。**
\[
\sum_q q^3|b_q|<\frac{35}6W^2R^3,
\qquad
\boxed{\|T_{R,W}\|_\infty<\frac17W^2R^3.}
\tag{3.2}
\]

证明：前驱的
\(\sum_{n\le T}(n/\varphi(n))^2<(3125/512)T\)
与 Cauchy 给
\[
\sum_{n\le T}\frac{n^3}{\varphi(n)}
\le T^2\sum_{n\le T}\frac n{\varphi(n)}
<\frac52T^3.
\]
由 \(|I-h|\le I+h\)，先合并实际 b 系数，再展开 h 中的有限 H：
\[
\begin{aligned}
\sum_q q^3|b_q|
&<\frac52R^3\left[
1+
P_W\sum_{s\mid W}\frac{s^3}{\varphi(s)}
\sum_{t\mid W}\frac1{\varphi(t)t^3}\right]\\
&<\frac52R^3\left[1+\frac53W^2\cdot\frac54\right]
\le\frac{35}6W^2R^3.
\end{aligned}
\tag{3.3}
\]
这里
\[
P_W\sum_{s\mid W}\frac{s^3}{\varphi(s)}
=\prod_{p\mid W}(p^2+1-p^{-1})<\frac53W^2,
\]
且
\(\sum_t1/(\varphi(t)t^3)\le\zeta(3)<5/4\)；
最后一步用 W≥2。两项都包含除数1。

故
\[
\|T_{R,W}\|_\infty
\le\frac{\zeta(3)}{2\pi^3}\sum_q q^3|b_q|
<\frac{175}{1296}W^2R^3<\frac17W^2R^3,
\]
仅使用 \(\pi>3\)。

对原背景 \(\Delta_R\) 同样构造 \(T_\Delta\)，其系数没有轮因子，
因此
\[
\|T_\Delta\|_\infty<\frac{25}{432}R^3<\frac1{16}R^3.
\tag{3.4}
\]
对真实误差 \(e=F-G=\Delta-B\)，取
\(T_e=T_\Delta-T_{R,W}\)，得到
\[
\boxed{\|T_e\|_\infty<\frac16W^2R^3.}
\tag{3.5}
\]
这一步使用 \(W\ge2\)，因为 \(1/7+1/64<1/6\)。

## 4. 原 G 及其真实分段导数的普通素数误差界

记
\[
\epsilon_X=\sup_{X\le t\le8X}\frac{|\vartheta(t)-t|}{t}.
\]
在整个 \([X,2X]\) 上，原整数背景
\(|K(x)|\le1/(2x)\) 与一次 Stieltjes 分部积分给
\[
|G(x)|\le6(\log2)\epsilon_X x+\frac1{2x}.
\tag{4.1}
\]
这里准确使用
\(\int_x^{4x}t|\partial_t\Omega_x(t)|dt=6x\log2\)。

在原四分折点之外，直接对原核求导，令
\[
D(a)=\sum_{a<n\le2a}\frac1n-
\sum_{a<p\le2a}\frac{\log p}{p},
\]
则
\[
G'(x)=-2D(x)+4D(2x).
\]
整数调和和误差不超过 \(1/a\)；对普通素数的精确分部积分给
\[
\left|\sum_{a<p\le2a}\frac{\log p}{p}-\log2\right|
\le(2+\log2)\epsilon_X
\]
（此处 \(a=x\) 或 \(2x\)）。所以几乎处处
\[
\boxed{
|G'(x)|\le6(2+\log2)\epsilon_X+\frac4x.}
\tag{4.2}
\]
使用的是连续分段仿射函数的真实一阶导数；没有把 G 的二阶导数误当普通有界函数。

定义
\[
\alpha_X=6(\log2)\epsilon_X+\frac1{2X^2},\qquad
\beta_X=6(2+\log2)\epsilon_X+\frac4X,
\]
\[
\mathcal L_X=19\alpha_X+3\beta_X
=(36+132\log2)\epsilon_X+\frac{12}X+\frac{19}{2X^2}.
\tag{4.3}
\]
则 \(|G(x)|\le\alpha_Xx\)、\(|G'(x)|\le\beta_X\)。

本轮亲自重新打开 Dusart 的作者论文
*Estimates of Some Functions Over Primes without R.H.*，
arXiv:1002.0442v1，第4页 Theorem5.2，并读取该页图像核对表项：
\[
|\vartheta(t)-t|\le\frac{0.2t}{\log^2t}
\quad(t>3594641).
\]
为统一避开阈值端点，本稿数值定理取 \(X\ge3594642\)，故
\[
\epsilon_X\le\frac1{5\log^2X}.
\tag{4.4}
\]
原文 URL：https://arxiv.org/pdf/1002.0442 。
这复用已有显式算术输入，没有新增高零点验证假设。

## 5. 一次分部积分：两个真实端点都保留

若
\[
H(x)=\frac1{2x}\int S(xu)\,d\nu(u),\qquad S=T',
\]
则对 \(a(x)=G(x)/x^3\) 准确有
\[
\begin{aligned}
\langle G,H\rangle_X
=\frac12\int_{[1,4]}\frac{d\nu(u)}u
\left\{
\left[a(x)T(xu)\right]_{X}^{2X}
-\int_X^{2X}a'(x)T(xu)\,dx
\right\}.
\end{aligned}
\tag{5.1}
\]
没有丢弃硬窗口端点。由 (4.3)，
\[
|a(X)|+|a(2X)|+\int_X^{2X}|a'(x)|dx
\le\frac{19\alpha_X+3\beta_X}{8X^2}.
\]
本轮新核常数 \(\int u^{-1}d|\nu|=205/48\) 因而给
\[
\boxed{
|\langle G,H\rangle_X|
\le\frac{205}{768}\frac{\|T\|_\infty}{X^2}\mathcal L_X.}
\tag{5.2}
\]

对 H=B，(3.2) 与 (1.2) 得
\[
|M_{R,W}(X)|
<
\frac{205}{2688}\frac{W^2R^3}{X^2}\mathcal L_X
+15\mathcal B_{X,R,W}.
\tag{5.3}
\]
用 \(\log2<7/10\) 和 (4.4)，其中三个系数分别满足
\[
\frac{205}{2688}\frac{642}{25}<2,\quad
\frac{205}{2688}\,12<1,\quad
\frac{205}{2688}\frac{19}2<1.
\]
合并较快的 \(X^{-1},X^{-2}\) 项，即得 (2.1)。

对 H=e，(3.5) 和 \(\|e\|^2<9\mathcal B\) 给
\[
\left|\|F\|^2-\|G\|^2\right|
<
\frac{205}{2304}\frac{W^2R^3}{X^2}\mathcal L_X
+9\mathcal B_{X,R,W}.
\]
相应系数满足
\[
\frac{205}{2304}\frac{642}{25}<\frac52,\qquad
\frac{205}{2304}\left(12+\frac{19}2\right)<2,
\]
证明 (2.2)。

## 6. 接到实际保留源相关

令 \(C_R\) 为全部有限除数源 \(F_R=F+B=G+\Delta\)
的实际非对角量，\(C_{\rm good}\) 为保留互素源的实际非对角量。
两源组不相交，故准确分解为
\[
C_R=C_{\rm good}+C_{\rm bad}+M_{R,W},
\qquad C_{\rm bad}=\|B\|^2-D_{\rm bad}.
\]
于是，在 (2.3) 的区域内，
\[
\boxed{C_{\rm good}(X)=C_R(X)+D_{\rm bad}(X)+o(1).}
\tag{6.1}
\]

第18轮对真实平滑对角的转移适用于当前固定 \(r\le2/3<1\)，给
\[
D_{\rm bad}(X)=d\,b_W(R)+o(1).
\]
所以
\[
\boxed{C_{\rm good}(X)=C_R(X)+d\,b_W(R)+o(1).}
\tag{6.2}
\]

若另外 \(R\asymp X^r\)、\(W\le X^w\)、\(w<r\)，则第18轮的
\(\mathfrak s(W)P_W^{-1}(W/R)^{1/4}\) 余项趋零，进一步得到
\[
\boxed{C_{\rm good}(X)=C_R(X)+d\,b_\infty(W)+o(1).}
\tag{6.3}
\]
给 R 下侧量级仅用于这最后一步；(2.1)、(2.2) 和 (6.2) 不需要
\(R\asymp X^r\)。

若轮最终包含2，(6.3) 中准确轮修正至少为
\(d\log2/4+o(1)\)。这没有给 C_good 或 C_R 的绝对符号：
新增结论是以前没有支付的小混合项现在在该区域内绝对趋零。

### 6.1 进一步回到原始整数—普通素数相关

同轮根稿 INTEGER_DIAGONALS_AND_ORIGINAL_CORRELATIONS.md §4
给出原始系数 \(1-\mathbf1_p\log n\) 的连续对角
\[
D_G(X)=d(\log X-1)+\frac32d\log2+O(1/\log X).
\]
与第18轮 \(D_{\rm good}\) 相减，并使用本稿实际能量差 (2.2)，得到
\[
\boxed{
C_{\rm good}(X)-C_G(X)
=d\{h_R+b_W(R)-1\}+o(1).}
\tag{6.4}
\]
若周期统一余项趋零，仍可把 \(b_W(R)\) 换为 \(b_\infty(W)\)。
这里的 \(C_G\) 是原始完整整数与普通素数的真实非对角量，
没有把有限除数背景当作原背景本身。

## 7. 与直接 Cauchy 条件的比较

前驱 \(|G(x)|=O(x^\Theta)\) 直接给
\(\|G\|_X=O(X^{\Theta-1/2})\)。
在 \(r\ge1/2\) 时，只用 Cauchy 的确可在
\[
5r+3w+2\Theta<5
\]
推出混合项趋零；用无条件 \(\Theta\le1\) 得 \(5r+3w<3\)。
再用 (4.1) 的普通素数误差，可包括 \(5r+3w=3\) 的边界。

本稿利用真实导数和周期原函数，把这个区域扩大为
\(3r+2w\le2\)。例如 \(r=1/2,w=1/4\) 不满足旧闭条件
\(5r+3w\le3\)，却满足本稿的新条件。

本稿没有从 C_bad 已知为负推出混合项为负；实际估计的是
\(|M_{R,W}|\)。其余普通素数—除数—普通素数的保留异源相关
仍须直接研究，没有取得 RH 所需的无界次幂上界。
