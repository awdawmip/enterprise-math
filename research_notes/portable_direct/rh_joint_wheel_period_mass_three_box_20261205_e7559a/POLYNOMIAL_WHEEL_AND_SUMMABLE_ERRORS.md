# 多项式大小的合数轮：较稀的真实源与统一可求和观察误差

日期：2026-12-05（Asia/Hong_Kong）。作者：EM-DIRECT-E7559A / root。
依赖：本轮 `arithmetic/JOINT_WHEEL_FREQUENCIES.md`，第16轮原核有限除数背景，第17轮单侧 p 次能量定理。

## 1. 原观察与固定窗口

对 `X=2^k` 的每个窗口，固定整数 `R=R_k` 和平方自由 `W=W_k`，满足 `2<=W<=R<X`。令

\[
F_{R,W}(x)=\sum_{(n,W)=1}
\bigl(L_R(n)-\mathbf1_{n\ {\rm prime}}\log n\bigr)\Omega_x(n).
\]

活跃源满足 `X<n<8X`，因 `W<X`，所有活跃普通素数均与 `W` 互素。因此准确有

\[
G(x)=F_{R,W}(x)+B_{R,W}(x)-\Delta_R(x),
\qquad F_{R,W}-G=\Delta_R-B_{R,W}.
\tag{1}
\]

完整整数背景通过 (1) 保留并支付。观察参数还是原来的实数 `x`，闭整数能量仍使用所有整数输出。

## 2. 两个幂次的允许区域

预先固定 `1/2 <= r < 4/5`、`0<=w<=r`，若

\[
\boxed{5r+3w<4,}\tag{2}
\]

且 `R<=X^r`、`W<=X^w`，则连续与闭整数平方误差均为

\[
\boxed{\|F_{R,W}-G\|^2=O(X^{5r+3w-4}).}\tag{3}
\]

核对全部项：新连续坏块费用的两个指数是 `2w+3r-3` 和 `3w+5r-4`；因为 `w+2r>=1`，第二个不小于第一个。闭整数费用的最大端点指数为 `4r+4w-4`，因 `w<=r`，也不大于第二个。导数项的指数 `2r+2w-3`、`4r+4w-5` 更小。原背景 `Delta_R` 的主平方指数 `5r-4` 同样被 (3) 覆盖。

旧通用合数轮界相应给 `5r+4w<4`。这两个区域描述当前已证明的支付范围，而非实际能量的必要条件。

## 3. 一个完全指定、具有显式根常数的家族

令自然对数为 `log`，选

\[
R_k=\lfloor X^{3/4}\rfloor,\qquad
z_k=\frac{\log X}{80},\qquad
W_k=\prod_{p\le z_k}p.
\tag{4}
\]

前驱的有效粗界 `theta(z)<=5z` 给 `W_k<=X^{1/16}`。当 `z_k>=2` 时 `W_k>=2`，且 `W_k<=R_k<X`。初始有限多个窗口可独立保留，不影响下述收敛判据。

记闭整数根范数为

\[
\|f\|_{X,\mathbb Z}=
\left(\sum_{n=X}^{2X}\frac{|f(n)|^2}{n^2}\right)^{1/2}.
\]

新坏块的连续平方费用不超过
`6(X^{-5/8}+X^{-1/16})`。由于 `U<8X^{13/16}`、`V<8X^{13/8}`，闭整数支付给

\[
\begin{aligned}
\|B_{R_k,W_k}\|_{X,\mathbb Z}
<&\sqrt6(X^{-5/16}+X^{-1/32})
+\frac{32}{\sqrt3}X^{-11/16}
+\frac4{\sqrt3}X^{-7/8}+X^{-3/8}\\
<&27X^{-1/32}.
\end{aligned}
\tag{5}
\]

最后一步仅用 `2sqrt6<5` 和 `12sqrt3<21`。
原 `Delta_R` 支付中使用 `W_R+1<=9R`、`A_R+1<=9R^2`，同样得到

\[
\|\Delta_{R_k}\|_{X,\mathbb Z}
<(2+27\sqrt3/2+9/8)X^{-1/8}<27X^{-1/8}.
\tag{6}
\]

所以

\[
\boxed{\|F_{R_k,W_k}-G\|_{X,\mathbb Z}
<54X^{-1/32},\qquad
\|F_{R_k,W_k}-G\|_{X,\mathbb Z}^2<2916X^{-1/16}.}
\tag{7}
\]

这是闭整数平均平方误差，不是逐点 `o(sqrt X)` 声明。

## 4. 剩余真实源候选数的明确上界

对 `z>=2`、`W=product_{p<=z}p`，有限 Euler 乘积的倒数至少包含 `1<=n<=floor z` 的全部调和项：

\[
\frac W{\varphi(W)}
=\prod_{p\le z}(1-p^{-1})^{-1}
\ge H_{\lfloor z\rfloor}\ge\log(\lfloor z\rfloor+1).
\]

区间整除计数的误差逐项不超过 1，因此

\[
\#\{X<n<8X:(n,W)=1\}
\le7X\frac{\varphi(W)}W+\tau(W)
\le\frac{7X}{\log(\lfloor z\rfloor+1)}+W.
\tag{8}
\]

对 (4)，得到

\[
\boxed{\#\{\hbox{remaining source candidates}\}
\le\frac{7X}{\log(\lfloor(\log X)/80\rfloor+1)}+X^{1/16}
=O(X/\log\log X).}\tag{9}
\]

这是原核中的候选源数量。生成素数、构造 `lambda_d`、识别互素源、计算对数和权重的成本仍属于实际执行成本；(9) 单独不构成总运行时间界。

## 5. 同一个家族同时支付所有固定 `0<p<=2`

令 `e_k(n)=F_{R_k,W_k}(n)-G(n)`，按闭窗口计入节点出现次数。加权 Hölder 和 `sum_{n=X}^{2X}1/n<=2` 给

\[
\sum_{n=X}^{2X}\frac{|e_k(n)|^p}{n^{1+p/2}}
\le 2^{1-p/2}\|e_k\|_{X,\mathbb Z}^p
<2^{1-p/2}54^p2^{-kp/32}.
\tag{10}
\]

故从任意适用的 `K` 开始有准确几何尾界

\[
\boxed{\sum_{k\ge K}\sum_{n=2^k}^{2^{k+1}}
\frac{|e_k(n)|^p}{n^{1+p/2}}
<\frac{2^{1-p/2}54^p\,2^{-Kp/32}}{1-2^{-p/32}}.}\tag{11}
\]

与前驱的真实原核单侧 `p` 次能量定理结合，对每个预先固定 `0<p<=2`，

\[
\boxed{\mathrm{RH}\iff
\sum_{k}\sum_{n=2^k}^{2^{k+1}}
\frac{F_{R_k,W_k}(n)_-^p}{n^{1+p/2}}<\infty.}\tag{12}
\]

同一个 `R_k,W_k` 家族适用于所有这些固定 `p`；(11) 的常数随 `p` 改变。证明使用 `u->u_-` 的 Lipschitz 性，以及 `p<=1` 的次可加性或 `p>1` 的 `2^{p-1}` 不等式。RH 下原 `G` 最终有严格平方根正余量；非 RH 下原核的负 `p` 次预算发散。已支付的误差总量有限，因而两种结论可在 (1) 两端转移。

实际 `F_{R_k,W_k}` 的负预算是否有限，仍是该判据所提出的真实无界算术问题；本稿取得的是误差总量的无条件有限性。

## 6. 初等对角夹界与真实非对角目标

令 `D_good(X)` 为 `F_{R,W}` 的真实源对角项，`C_good(X)` 为全部异源相关，故
`||F_{R,W}||_X^2=D_good+C_good`。对固定 `r<1` 和 `R=floor X^r`，前驱 Hooley 无条件平方均值与普通素数主项给

\[
\bigl((1-r)^2d+o(1)\bigr)\log X
\le D_{\rm good}(X)
\le\bigl((1-r)d+o(1)\bigr)\log X,
\quad d=(12-16\log2)\log2.
\tag{13}
\]

下界仅保留真实普通素数的平方项：所有这些素数仍被保留，而且 `L_R(p)=h_R=log R+O(1)`；上界来自 `D_good<=D_R` 的准确非负分解。该参数化使用前驱的同一主项推导，不把周期平方均值替代有限区间平方均值。

对 (4)，范围成为

\[
\boxed{(d/16+o(1))\log X\le D_{\rm good}(X)
\le(d/4+o(1))\log X.}\tag{14}
\]

RH 下 `||F_good||_X^2=O(1)`，所以 `C_good<0` 最终成立。反向，若 `C_good,+=X^{o(1)}`，(13) 与 (3) 使原核能量次多项式，前驱判据即给 RH。新家族把需要估计的真实相关限制在 (9) 的源候选上；尚未得到这一实际相关的次多项式上界。

## 7. 本轮平滑对角定理的进一步加强

本轮 `diagonal/ROUGH_SQUARE_MEAN_AND_RETAINED_DIAGONAL.md` 已重新证明
带互素条件的实际平滑平方均值，包含对增长轮积 W 的全部费用。它使 (14)
的夹界加强为真实渐近式

\[
\boxed{D_{\rm good}(X)=\frac d4\log X-d\{c_S+b_\infty(W_k)\}
+\frac32d\log2+o(1)
=\frac d4\log X+O(1+\log\log X).}\tag{15}
\]

其中 `c_S=gamma_E+sum_p log(p)/(p(p-1))`，且有限正平均
`b_infinity(W)=(1/2) E|log T-log U|` 中，独立除数的概率为
`P(T=t)=phi(W)/(W phi(t))`、`t|W`。同一证明给出

\[
b_W(R)-b_\infty(W)
=O\!\left(\frac{\mathfrak s(W)}{P_W}(W/R)^{1/4}\right),
\qquad \mathfrak s(W)=\prod_{p\mid W}(1+p^{-3/4}).
\]

该费用在 (4) 中为 `X^{-11/64+o(1)}`；这里使用 `R asymp X^{3/4}`，
而非仅有 R 的上界。再结合本稿已经支付的连续合数块能量，得到

\[
\boxed{C_{\rm bad}(X)=-d b_\infty(W_k)+o(1)
\le-\frac{d\log2}{4}+o(1)<0\quad\text{最终}.}\tag{16}
\]

式(15)–(16)专用于连续窗口中的真实对角与同一移除合数块的异源相关。
闭整数观察误差和所有固定 p 的可求和性仍由 (7)、(11) 单独支付。
剩余互素源 `C_good` 的真实上界未因 (16) 自动得到；第6节的开放目标保持不变。
