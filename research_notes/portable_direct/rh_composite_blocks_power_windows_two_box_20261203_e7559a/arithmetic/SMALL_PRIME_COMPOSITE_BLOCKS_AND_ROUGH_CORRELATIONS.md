# 小素数合数源块的无条件上界与剩余真实相关

日期：2026-12-03（UTC）。作者分支：exception_arithmetic。
科学前驱：第16轮 Source `27c758e11b3d34d8da630223b6b36fbc382b5c97`。

本稿保持原固定核 \(G=G_2\)、完整整数背景、普通素数、原 \(1/n\) 权与真实端点。第16轮文件保持冻结。本轮的新结论是一个真实合数源块的能量上界及其非对角正部上界；随后准确支付混合块，将未闭合目标收缩到与指定小素数互素的真实源。没有取得剩余相关的无界上界，没有增加核的光滑度，也没有扩展 \(R=o(X^{4/5})\) 的幂次范围。

## 1. 原对象与新增结果

沿用经典权

\[
L_R(n)=\sum_{d\mid n,\ d\le R}\lambda_d
=\sum_{q\le R}\frac{\mu(q)}{\varphi(q)}c_q(n),
\qquad
\sum_{q\mid d\le R}\frac{\lambda_d}{d}=\frac{\mu(q)}{\varphi(q)}.
\tag{1.1}
\]

完整道路观察仍为

\[
F_R(x)=\sum_n\bigl(L_R(n)-\mathbf1_{n\ {\rm prime}}\log n\bigr)\Omega_x(n)
=G(x)+\Delta_R(x).
\]

对一个窗口 \([X,2X]\)，写

\[
\|f\|_X^2=\int_X^{2X}\frac{|f(x)|^2}{x^2}\,dx,
\quad
K_X(m,n)=\int_X^{2X}\frac{\Omega_x(m)\Omega_x(n)}{x^2}\,dx.
\]

其中所有源仍完整位于 \(X<n<8X\)，核外源值为零。

**偶数块定理。** 若 \(2\le R<X\)，令

\[
B_2(x)=\sum_{2\mid n}L_R(n)\Omega_x(n),
\quad
\mathfrak J_{2,R}=\sum_{\substack{R/2<q\le R\\q\ {\rm odd}}}
\frac{\mu(q)^2q^4}{\varphi(q)^2}\prod_{p\mid q}(1-p^{-4}).
\]

则

\[
\boxed{\|B_2\|_X^2
\le\frac{\pi^2}{20}\frac{X+2R^2}{X^4}\mathfrak J_{2,R}.}
\tag{1.2}
\]

活跃偶数源均为合数。若 \(D_2\) 是这些源的真实对角平方和，\(C_{22}\) 是同一批源的全部非对角和，则

\[
\boxed{(C_{22}(X))_+\le\|B_2\|_X^2.}
\tag{1.3}
\]

因此对第16轮临界安排

\[
R=\left\lfloor\frac{X^{4/5}}{\log X}\right\rfloor,
\tag{1.4}
\]

有 \((C_{22})_+=O((\log X)^{-5})\)。这是无条件的上界，不是由正半定性给出的下界。

更一般，第4节给出对任意平方自由 \(1<W\le R<X\) 的准确合数源分组

\[
B_W(x)=\sum_{(n,W)>1}L_R(n)\Omega_x(n),
\]

并证明有效上界

\[
\boxed{\|B_W\|_X^2
<10W^4\frac{R^3(X+R^2)}{X^4}.}
\tag{1.5}
\]

若同时 \(R^2\ge X\)，右端可放宽为 \(20W^4R^5/X^4\)。

## 2. 同一权在整除源上的准确抵消

先取平方自由整数 \(a\ge2\)。将有贡献的平方自由 q 唯一写成 \(q=st\)，其中 \(s\mid a\)、\((t,a)=1\)。Ramanujan 和的乘法性给

\[
c_{st}(am)=\varphi(s)c_t(m).
\]

于是定义有限整数

\[
m_a(v)=\sum_{\substack{s\mid a\\s\le v}}\mu(s),
\]

可准确得到

\[
\boxed{L_R(am)=\sum_{\substack{q\le R\\(q,a)=1}}
\frac{\mu(q)}{\varphi(q)}m_a(R/q)c_q(m).}
\tag{2.1}
\]

若 \(R\ge a\)，则 q≤R/a 时完整包含所有 s|a，故
\(m_a(R/q)=\sum_{s\mid a}\mu(s)=0\)。低分母部分全部消失，特别是均值频率 q=1 消失。这不是对 Möbius 符号随机性的假设。

对于 a=2，\(m_2(v)=\mathbf1_{v\ge1}-\mathbf1_{v\ge2}\)，所以

\[
\boxed{L_R(2m)=\sum_{\substack{R/2<q\le R\\q\ {\rm odd}}}
\frac{\mu(q)}{\varphi(q)}c_q(m).}
\tag{2.2}
\]

均值消失还可以从除数系数独立核对：

\[
\sum_{d\le R}\frac{\lambda_d}{[d,a]}
=\frac1a\sum_{q\mid a}\varphi(q)
\sum_{q\mid d\le R}\frac{\lambda_d}{d}
=\frac1a\sum_{q\mid a}\mu(q)=0.
\tag{2.3}
\]

这里 \([d,a]\) 表示最小公倍数，(2.3) 只在所有 q|a 均≤R时使用。

## 3. 整除源的原核均方费用

对 a|W 且 a>1 定义

\[
B_a(x)=\sum_{a\mid n}L_R(n)\Omega_x(n)
=\sum_mL_R(am)\Omega_{x/a}(m),
\]

\[
\mathfrak J_{a,R}=
\sum_{\substack{q\le R\\(q,a)=1}}
\frac{\mu(q)^2q^4}{\varphi(q)^2}m_a(R/q)^2
\prod_{p\mid q}(1-p^{-4}).
\tag{3.1}
\]

因为 q=1 系数为零，同第16轮的准确 Bernoulli 分布计算，(2.1) 的二阶周期原函数，其平方 Fourier 系数总和恰为 \(\mathfrak J_{a,R}/180\)。不同约分频率间距至少 \(R^{-2}\)，原核导数测度的总变差仍为 6。第16轮自包含的 sinc² 均方引理直接给，在 y 的窗口 \([Y,2Y]\) 上

\[
\int_Y^{2Y}\frac{|B_a(ay)|^2}{y^2}\,dy
\le\frac{\pi^2}{80}\frac{Y+R^2}{Y^4}\mathfrak J_{a,R}.
\]

作准确代换 x=ay、Y=X/a，注意 dx/x²=(1/a)dy/y²，得到

\[
\boxed{\|B_a\|_X^2
\le\frac{\pi^2}{80}
\frac{a^2(X+aR^2)}{X^4}\mathfrak J_{a,R}.}
\tag{3.2}
\]

a=2 即为 (1.2)，包括尺度因子 4 及高频项中的额外 2。R=2 时该奇分母区间为空，准确有 B2=0。

为控制一般 a，只需 \(|m_a(v)|\le\tau(a)=2^{\omega(a)}\) 及前驱 \(\mathfrak J_R<7R^3\)，因此

\[
\mathfrak J_{a,R}<7\tau(a)^2R^3.
\tag{3.3}
\]

## 4. 一组小素数的全部合数源

固定平方自由 \(1<W\le R<X\)。准确容斥给

\[
B_W(x)=-\sum_{\substack{a\mid W\\a>1}}\mu(a)B_a(x).
\tag{4.1}
\]

由 (3.2)、(3.3)、\(X+aR^2\le a(X+R^2)\) 以及 \(\pi^2<10\)，有

\[
\|B_W\|_X
<\sqrt{\frac78}\frac{R^{3/2}\sqrt{X+R^2}}{X^2}
\sum_{a\mid W}a^{3/2}\tau(a).
\tag{4.2}
\]

以下给出一个简单有效的有限乘积界。平方自由 a 满足

\[
\frac{\tau(a)}{\sqrt a}=\prod_{p\mid a}\frac2{\sqrt p}
\le\frac4{\sqrt6}<2,
\]

因为只有 p=2,3 的因子大于 1。于是

\[
\sum_{a\mid W}a^{3/2}\tau(a)
<2\sum_{a\mid W}a^2
=2W^2\prod_{p\mid W}(1+p^{-2})
<\frac{10}{3}W^2.
\tag{4.3}
\]

末步仅用前驱有理证明的 \(\zeta(2)<5/3\)。将 (4.3) 平方代入 (4.2)，系数为
\((7/8)(10/3)^2=175/18<10\)，证明 (1.5)。

### 4.1 临界除数长度下允许增长的 W

取 (1.4)，并令

\[
z_X=\frac{\log\log X}{20},\qquad
W_X=\prod_{p\le z_X}p.
\tag{4.4}
\]

对足够大的 X，\(W_X\le R<X\)。前驱已证 \(\vartheta(t)\le5t\) 给

\[
W_X=e^{\vartheta(z_X)}\le(\log X)^{1/4}.
\]

因此

\[
\boxed{\|B_{W_X}\|_X^2=O((\log X)^{-4}).}
\tag{4.5}
\]

没有用未知的素数二点相关来证明 (4.5)。若 zX<2，约定空乘积为1、B1=0；这不影响渐近结论。

对固定 \(0<\varepsilon<3/10\)，也可取
\(R=\lfloor X^{4/5-\varepsilon}\rfloor\)、
\(z_X=(\varepsilon/5)\log X\)。同一个粗界给 \(W_X\le X^\varepsilon\) 及
\(\|B_{W_X}\|_X^2=O(X^{-\varepsilon})\)。这消耗了除数长度已有的幂次余量，没有突破四分之五上端。

## 5. 闭整数观察也保留完整费用

以 (4.1) 展开最小公倍数并合并相同位置，定义有限准确系数

\[
e_\ell=-\sum_{\substack{a\mid W\\a>1}}\mu(a)
\sum_{\substack{d\le R\\[d,a]=\ell}}\lambda_d,
\quad
U_W=\sum_\ell|e_\ell|,
\quad V_W=\sum_\ell\ell|e_\ell|.
\tag{5.1}
\]

则 \(\sum e_\ell/\ell=0\)，并由完整背景 K 得

\[
B_W(x)=-\sum_\ell e_\ell K(x/\ell).
\]

所以几乎处处有

\[
|B_W'(x)|\le4U_W/x,
\qquad |B_W(x)|\le V_W/(2x).
\]

若 \(\nu_W\) 是任一已证连续根费用，完全重复第16轮的单位格比较而不修改原源，可得

\[
\boxed{\left(\sum_{n=X}^{2X}\frac{B_W(n)^2}{n^2}\right)^{1/2}
\le\nu_W+
\frac{4U_W}{\sqrt3X^{3/2}}+
\frac{V_W}{2\sqrt3X^{5/2}}+
\frac{V_W}{8X^2}.}
\tag{5.2}
\]

最后一项支付闭右端点。粗而足够的界是

\[
U_W\le\tau(W)W_R<8RW,
\qquad
V_W\le\sigma_1(W)A_R<8R^2W^2.
\tag{5.3}
\]

使用了 \(\tau(W)\le W\)、\(\sigma_1(W)\le W\tau(W)\le W^2\)。
在 (1.4)、(4.4) 下，(5.2) 的附加项均为 X 的负幂乘对数，故闭整数平方费用同为 \(O((\log X)^{-4})\)。固定 ε 的上一节安排也保留 \(O(X^{-\varepsilon})\) 平方费用。

单独偶数块可用更紧的
\(U_2\le W_R\)、\(V_2\le2A_R\)；其闭整数平方费用仍为 \(O((\log X)^{-5})\)。

## 6. 已支付的真实非对角块与混合项

定义互素剩余观察

\[
F_{R,W}(x)=\sum_{(n,W)=1}
\bigl(L_R(n)-\mathbf1_{n\ {\rm prime}}\log n\bigr)\Omega_x(n).
\tag{6.1}
\]

因为每个活跃普通素数都大于 X>W，全部原普通素数源均在 (6.1) 中。非互素源确实全是合数。准确恒等式为

\[
F_R=F_{R,W}+B_W,
\qquad
\boxed{G=F_{R,W}+B_W-\Delta_R.}
\tag{6.2}
\]

完整整数背景没有被无费用地删除。连续和闭整数根范数均满足

\[
\|F_{R,W}-G\|\le\|B_W\|+\|\Delta_R\|=o(1)
\tag{6.3}
\]

对于本稿两种安排成立。

将真实对角按两类源拆成 \(D_R=D_W^{\rm bad}+D_W^{\rm good}\)，相应同类非对角和为

\[
C_W^{\rm bad}=\|B_W\|_X^2-D_W^{\rm bad},\qquad
C_W^{\rm good}=\|F_{R,W}\|_X^2-D_W^{\rm good}.
\]

首先得到完全无条件的块上界

\[
\boxed{(C_W^{\rm bad})_+\le\|B_W\|_X^2.}
\tag{6.4}
\]

它控制的是该合数源集合内部的完整双和，不是只选出有利的源对。

总非对角还包含准确混合项 \(2\langle B_W,F_{R,W}\rangle_X\)。对任意 η>0 使用 Young 不等式，可得

\[
\boxed{C_R\le(1+\eta)C_W^{\rm good}
-D_W^{\rm bad}+\eta D_W^{\rm good}
+(1+\eta^{-1})\|B_W\|_X^2.}
\tag{6.5}
\]

混合项本身没有被声称为 o(1)；这里是把其 η 比例准确吸收到保留的真实相关中。

第16轮 Hooley 无条件输入已经给 (1.4) 下
\(D_R=(d/5)\log X+O(\sqrt{\log X})=O(\log X)\)，且
\(0\le D_W^{\rm good}\le D_R\)。令 \(\eta=(\log X)^{-2}\)，由 (4.5) 得

\[
\boxed{(C_R(X))_+
\le\left(1+\frac1{\log^2X}\right)(C_{W_X}^{\rm good}(X))_+
+O(1/\log X).}
\tag{6.6}
\]

固定 W=2 的版本也成立，此时背景能量项更小。式 (6.6) 是新的单侧相关上界；右边尚未取得无界次多项式控制。

## 7. 剩余对象、对角下界与 RH 接口

本节采用临界安排 (1.4)。固定 ε 的较短除数安排有更大的普通素数对角首项，可作同样处理。

剩余对象是明确有限双和

\[
\boxed{C_W^{\rm good}(X)=
2\sum_{\substack{X<m<n<8X\\(mn,W)=1}}
c_{R,m}c_{R,n}K_X(m,n),
\quad c_{R,n}=L_R(n)-\mathbf1_{n\ {\rm prime}}\log n.}
\tag{7.1}
\]

其中所有普通素数都保留，其余为没有 W 中小素因子的实际合数。可以将 (7.1) 再准确分为普通素数—素数、普通素数—互素合数、互素合数—互素合数三项；本稿没有分别估计这三项的未知相消。

RH 下原 G 能量有界，(6.3) 给 \(\|F_{R,W}\|_X^2=O(1)\)。此外，全部普通素数对角保留，且 \(L_R(p)=h_R\) 对 p>R 准确成立。因为 \(h_R/\log X\to4/5\)，最终 \(h_R<\log X\)。在全源范围内

\[
\frac{(\log p-h_R)^2}{\log p}
\ge\frac{(\log X-h_R)^2}{\log(8X)}.
\]

前驱素数平方核分部积分给

\[
\int_X^{2X}\frac1{x^2}\sum_p\Omega_x(p)^2\log p\,dx
=d+O(1/\log^2X),
\quad d=(12-16\log2)\log2>0.
\]

于是对本稿任意允许的 W，均有

\[
\boxed{D_W^{\rm good}(X)\ge(d/25+o(1))\log X.}
\tag{7.2}
\]

所以 RH 蕴含 \(C_W^{\rm good}(X)<0\) 最终成立。反向，若它的正部在二幂窗口是次多项式，则
\(\|F_{R,W}\|_X^2\le D_R+(C_W^{\rm good})_+\) 也是次多项式；(6.3) 与原 G 能量接口推出 RH。因此

\[
\mathrm{RH}\iff(C_{W_X}^{\rm good}(2^k))_+=2^{o(k)}
\iff C_{W_X}^{\rm good}(2^k)\le0\ \text{最终}.
\tag{7.3}
\]

式 (7.3) 是支付后的剩余目标，不是本稿已经证明的无界算术上界。实质已证部分是 (1.2)、(1.5)、(6.4)、(6.6)，以及为它们提供的准确同源抵消。

互素整数在一个完整模 W 周期中的比例准确为 \(\varphi(W)/W\)。本稿不把这一来源数的比例自动当作实际取得素数、筛选或权重计算的运行时间比例。

## 8. 为什么现有非零位移条款没有直接闭合全双和

本轮重读 Walker 作者稿 *Correlations of sieve weights and distributions of zeros*，arXiv:2101.04418v2，Proposition 1.2：对同一经典权，其无条件非零位移误差包含

\[
O_\epsilon\!\left(\min\{R^2,X^{47/74+\epsilon}R^{53/74}\}\right).
\]

其固定非零位移的有效幂次范围到 \(R<X^{27/53}\)。直接把此式用于 (1.4) 的 \(R\approx X^{4/5}\)，误差甚至超过长度 X；再对完整位移集合求和不能补救。其 Proposition 1.3 的更强对角幂次误差明确假设 RH，未被本稿使用。

因此本轮选用的是准确整除源抵消与既有均方大筛，而不是错误导入一个适用范围不足或带 RH 条件的相关估计。作者原文：<https://arxiv.org/pdf/2101.04418>。

## 9. 有限证据与未关闭对象

伴随 `certify_composite_blocks.py` 使用前驱冻结的有理权及 μ/φ 筛原语。检查内容为有限正规方程、(2.1) 的完整 Ramanujan 恒等式、同位置最小公倍数合并、真实合数源的准确离散观察与对角/非对角双和，以及 (5.2) 的向上有理平方费用。

这些计算不需要新的普通素数对数、G 查询或实际零点输入；有限源是明确的合数除数权。证书不替代本稿的无界证明，也不将某个小窗口当作 Hooley 渐近起点。

仍未关闭的对象是 (7.1) 的实际互素源非对角相关上界。Fourier 近频块中的 Möbius 相关也仍未取得足以扩大四分之五幂次范围的节省；仅有对数节省不能支付 \(R=X^{4/5+\delta}\) 的固定正幂费用。

