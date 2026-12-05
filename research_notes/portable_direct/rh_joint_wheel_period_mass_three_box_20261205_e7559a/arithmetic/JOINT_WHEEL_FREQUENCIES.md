# 合数轮的共同频率：准确合并、三次轮费用与闭整数支付

日期：2026-12-05（Asia/Hong_Kong）。作者：EM-DIRECT-E7559A / root。
科学前驱：第17轮 Source `ff0bc590165c4e3859a48123c66cb1131a02ab4c`。

本稿在 P000 / Heartbeat X6 的既定单轴辅助标量观察内继续原固定核。完整整数和合数源、普通素数、真实端点及原来的 `1/n` 权均保留。以下合数块的删除只是带显式误差的观察分解。

## 1. 结论

令 `W` 为平方自由整数，`2 <= W <= R < X`，并沿用

\[
L_R(n)=\sum_{q\le R}\frac{\mu(q)}{\varphi(q)}c_q(n),\qquad
B_{R,W}(x)=\sum_{(n,W)>1}L_R(n)\Omega_x(n).
\]

令 `||f||_X^2 = integral_X^{2X} |f(x)|^2 dx/x^2`。本稿证明

\[
\boxed{\|B_{R,W}\|_X^2
\le\frac{\pi^2}{80}\frac{X+WR^2}{X^4}\,\mathfrak J_{R,W}
<6W^2\frac{R^3(X+WR^2)}{X^4}.}
\tag{1}
\]

`J_{R,W}` 是下面定义的准确有限有理数。旧通用界是
`10 W^4 R^3 (X+R^2)/X^4`。在 `R^2 >= X` 的主范围，轮因子由四次降为三次；前面的 `X` 项只需二次轮因子。对给定有限参数可取新旧已证上界的较小者。

## 2. 先合并所有轮因子

记

\[
P_W=\frac{\varphi(W)}W,\quad
H_W(u)=\sum_{\substack{t\mid W\\t\le u}}\frac1{\varphi(t)},\quad
h_r=P_WH_W(R/r).
\]

因为 `sum_{t|W}1/phi(t)=1/P_W`，故 `0 <= h_r <= 1`。每个有贡献的分母唯一写为 `q=rs`，其中 `(r,W)=1`、`s|W`，且 `r` 平方自由。用

\[
\mathbf1_{(n,W)=1}=P_W\sum_{s\mid W}\frac{\mu(s)}{\varphi(s)}c_s(n)
\tag{2}
\]

以及互素源上的 `c_t(n)=mu(t)`，先把 `L_R` 限制到互素源，再乘 (2)，得到

\[
\mathbf1_{(n,W)=1}L_R(n)
=\sum_{\substack{r\le R,(r,W)=1\\s\mid W}}
\frac{\mu(rs)}{\varphi(rs)}h_r c_{rs}(n).
\tag{3}
\]

因此完整坏块的准确 Ramanujan 系数是

\[
\boxed{b_{rs}=\frac{\mu(rs)}{\varphi(rs)}
\bigl(\mathbf1_{rs\le R}-h_r\bigr).}
\tag{4}
\]

所有 `r <= R/W` 均为零：此时 `H_W(R/r)` 已包含每个轮除数，而且 `rs <= R`。特别是 `b_1=0`。这在有限代数中成立，不需要假定 Möbius 符号随机。

## 3. 共同轮带来的间距

任取两个分母 `q=rs`、`q'=r's'`。其互素于轮的部分和轮内部分互素，故

\[
[q,q']=[r,r']\,[s,s']\le R^2W.
\tag{5}
\]

任何两个不同约分有理频率 `a/q`、`a'/q'` 的差是非零整数除以 `[q,q']`，所以在整条实频率轴上

\[
\boxed{|a/q-a'/q'|\ge1/(WR^2).}
\tag{6}
\]

该证明也覆盖相差一个整数的频率；使用的是实际有限分母族，不是只用最大分母 `RW`。

## 4. 原核的准确谱质量

将完整坏块写成有限除数源 `sum_d e_d 1_{d|n}`。上一轮已有

\[
e_\ell=-\sum_{\substack{a\mid W,a>1\\d\le R,[a,d]=\ell}}
\mu(a)\lambda_d,
\quad
\sum_\ell e_\ell/\ell=0.
\tag{7}
\]

Ramanujan 反演给 `b_q=sum_{q|ell}e_ell/ell`。利用原背景
`Z(y)=2y log2-K(y)` 和第16轮的准确 Bernoulli 表示，

\[
B_{R,W}(x)=\frac1{2x}\int_{[1,4]}S_{R,W}(xu)\,d\nu(u),
\quad \|\nu\|_{TV}=6,
\]

\[
S_{R,W}(t)=-\frac1{2\pi^2}
\sum_q q^2b_q\sum_{\substack{a\ne0\\(a,q)=1}}\frac{e(at/q)}{a^2}.
\tag{8}
\]

定义

\[
\mathfrak J_{R,W}
=\sum_q b_q^2 q^4\prod_{p\mid q}(1-p^{-4}).
\tag{9}
\]

所有频率的平方系数和准确为 `J_{R,W}/180`。第16轮自包含的 sinc 平方均方引理，对间距 `1/(WR^2)` 给

\[
\int_I |S_{R,W}(t)|^2dt
\le\frac{\pi^2}{720}(|I|+WR^2)\mathfrak J_{R,W}.
\]

在 (8) 中换元并对 `|nu|` 用 Minkowski，即得 (1) 的首个不等式。相同源位置、相同有理频率均在绝对值之前合并。

## 5. 不依赖轮素数个数的通用常数

对平方自由 `m` 设

\[
F(m)=\frac{m^4}{\varphi(m)^2}\prod_{p\mid m}(1-p^{-4}),\qquad F(1)=1.
\]

第16轮的 Euler 乘积论证同时给出包含 `m=1` 的版本：对每个实数 `T>=1`，

\[
\sum_{m\le T}\mu(m)^2F(m)<C_0T^3,
\qquad C_0=3125/512.
\tag{10}
\]

具体地，左侧不超过 `T^2 sum_{m<=T}(m/phi(m))^2`；均值乘积的 `p=2` 因子为 `5/2`，其余因子不超过 `(1-p^{-2})^{-4}`，再用 `zeta(2)<5/3` 得 (10)。所以不必为了 `m=1` 增加常数。

因 `0<=h<=1` 及 `I in {0,1}`，有 `(I-h)^2 <= I+h^2`。由 (4) 得

\[
\mathfrak J_{R,W}
<C_0R^3+P_W^2\sum_{s\mid W}F(s)
\sum_{\substack{r\le R\\(r,W)=1}}\mu(r)^2F(r)H_W(R/r)^2.
\tag{11}
\]

保留平方中两个轮除数，按 (10) 逐项求和：

\[
\begin{aligned}
\sum_r\mu(r)^2F(r)H_W(R/r)^2
&\le C_0R^3\sum_{t,u\mid W}
\frac1{\varphi(t)\varphi(u)\max(t,u)^3}\\
&\le C_0R^3\left(\sum_{t\mid W}\frac1{\varphi(t)t^{3/2}}\right)^2
<4C_0R^3.
\end{aligned}
\tag{12}
\]

最后一个常数有完全初等的证明。`phi(n)>=sqrt(n/2)` 来自逐素数幂乘积：除 `2^1` 的因子为 `1/2` 外，`phi(p^a)^2/p^a >=1`。因此

\[
\sum_{n\ge1}\frac1{\varphi(n)n^{3/2}}
\le1+\sqrt2(\zeta(2)-1)<2.
\]

另一个轮乘积准确为

\[
P_W^2\sum_{s\mid W}F(s)
=\prod_{p\mid W}(p^2+1-2/p)
<\frac53 W^2.
\tag{13}
\]

这里每个归一化因子 `1+p^{-2}-2p^{-3}` 小于 `(1-p^{-2})^{-1}`。
把 (12)、(13) 代入 (11)，用 `W>=2`，得到

\[
\mathfrak J_{R,W}
<C_0(1+20W^2/3)R^3
\le\frac{259375}{6144}W^2R^3.
\tag{14}
\]

因为 `pi^2/80<1/8` 且 `259375/49152<6`，(1) 的通用常数 6 随即成立。

## 6. 闭整数观察继续完整支付

令 `X` 为正整数，`U=sum|e_ell|`、`V=sum ell|e_ell|`。沿用上一轮已证明的

\[
U<8RW,\qquad V<8R^2W^2,
\]

以及 `|B'(x)|<=4U/x`、`|B(x)|<=V/(2x)`，逐个单位段和闭右端点给

\[
\boxed{\left(\sum_{n=X}^{2X}\frac{B_{R,W}(n)^2}{n^2}\right)^{1/2}
\le \frac\pi{\sqrt{80}}
\frac{\sqrt{(X+WR^2)\mathfrak J_{R,W}}}{X^2}
+\frac{4U}{\sqrt3X^{3/2}}+\frac{V}{2\sqrt3X^{5/2}}+\frac{V}{8X^2}.}
\tag{15}
\]

可复算的全有理平方界为

\[
\frac38\frac{(X+WR^2)\mathfrak J_{R,W}}{X^4}
+\frac{(4U+V/(2X))^2}{X^3}+\frac{3V^2}{64X^4}.
\tag{16}
\]

## 7. 无界安排的实际扩大

若 `R=floor(X^{4/5}/log X)`、`W<=(log X)^b` 且 `W` 平方自由，则连续及闭整数能量均有

\[
\|B_{R,W}\|^2
=O\bigl(X^{-3/5}(\log X)^{2b-3}+(\log X)^{3b-5}\bigr)
+\text{negative-power integer fees}.
\tag{17}
\]

因此固定 `b<5/3` 即可使根误差趋零；旧通用轮费用只给 `b<5/4`。要保留平方费用 `O((log X)^{-4})`，可由 `b=1/4` 扩到 `b=1/3`。借用第17轮 `theta(z)<5z` 的已有简单界，取

\[
W=\prod_{p\le(\log\log X)/15}p
\]

即有 `W<=(log X)^{1/3}`；旧选择的分母为 20。

更一般，对 `X=2^k`、`R<=X^{4/5}/k^alpha`、`W<=k^b`，主根费用是
`O(k^{(3b-5alpha)/2})`。因此任一预先固定 `p>0` 满足

\[
p(5\alpha-3b)/2>1
\tag{18}
\]

时，所有窗口的第 `p` 次根费用可求和；原整数化费用因指数衰减同样可求和。
这些都是已支付背景误差的结论。剩余与 `W` 互素的真实普通素数相关上界继续按其实际开放状态保留。

## 8. 有限证书与依赖

`joint_wheel.py` 从原有限除数系数独立变换出全部 Ramanujan 系数，与 (4) 逐项比较；检查所有低分母抵消、轮分母的最小公倍数界、准确谱质量、(14)、(16)，并与前驱六个真实完整合数块能量逐个绑定。前驱能量只读取，不重新生成；没有新增 G、普通素数对数或零点输入。

完整证明依赖第16轮的原核 Bernoulli 表示及 sinc 平方均方引理、第17轮的准确合数块分解和闭整数费用。它们在完整包内保留原字节。作者团队交叉核对与形式独立 Review 的状态分别记录。
