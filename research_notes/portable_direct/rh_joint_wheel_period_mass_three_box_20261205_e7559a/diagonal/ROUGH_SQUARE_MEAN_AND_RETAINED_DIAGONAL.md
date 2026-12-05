# 小素数块移除后的真实平方均值与保留对角

日期：2026-12-05（UTC）。作者分支：finite_tail / diagonal。
固定前驱：Round17 Source `ff0bc590165c4e3859a48123c66cb1131a02ab4c`。
范围保持 P000 / Heartbeat X6 原固定 \(G=G_2\)、完整整数背景和普通素数源。

这是作者推导，尚不是独立 Formal Review。本文不直接把 Hooley 的全体平方均值
Lemma 2 改写为互素平方均值。第4–7节重新证明所需的平滑扩展，明确保留轮积因子。
初始判断“仅引用原 Lemma 2 不足以完成此转移”仍然正确。

## 1. 记号和结论

沿用经典准确除数权

\[
\lambda_d=\frac{d\mu(d)}{\varphi(d)}
\sum_{\substack{v\le R/d\\(v,d)=1}}\frac{\mu(v)^2}{\varphi(v)},
\qquad
L_R(n)=\sum_{d\mid n,\ d\le R}\lambda_d,
\qquad
h_R=\sum_{q\le R}\frac{\mu(q)^2}{\varphi(q)}.
\tag{1.1}
\]

R 可以是任意实数 \(R\ge1\)，有限和按真实端点理解。
令 W 是平方自由正整数，\(P=\varphi(W)/W\)，并定义

\[
H_W(u)=\sum_{\substack{t\mid W\\t\le u}}\frac1{\varphi(t)},
\qquad
\mathcal M_W(R)
=P\sum_{\substack{r\le R\\(r,W)=1}}
\frac{\mu(r)^2}{\varphi(r)}H_W(R/r)^2,
\qquad
b_W(R)=h_R-\mathcal M_W(R).
\tag{1.2}
\]

这些分别是完整共同周期内 \(L_R(n)^2\) 在互素源和被移除源上的准确均值。
定义只与 W 的素因子有关的有限因子

\[
\mathfrak s(W)=\prod_{p\mid W}(1+p^{-3/4}).
\tag{1.3}
\]

**定理 A（对 R 一致的周期损失）。** 有

\[
\boxed{0\le b_W(R)
<6\sum_{p\mid W}\frac{1+\log p}{p}
\le\frac{15}{2}\log W\quad(W>1).}
\tag{1.4}
\]

还可统一写成 \(b_W(R)=O(1+\log\log(3W))\)，其中常数绝对，和 R 无关。
W=1 时准确有 \(b_1(R)=0\)。

**定理 B（平滑互素平方均值）。** 固定 \(0<r_0<1\)。存在仅依赖 \(r_0\)
的正常数 \(C_{r_0},c_{r_0},x_{r_0}\)，使对每个

\[
x\ge x_{r_0},\qquad 1\le R\le x^{r_0},\qquad W\ge1\text{ 平方自由},
\]

都成立

\[
\boxed{
\sum_{(n,W)=1}L_R(n)^2\Omega_x(n)^2
=xI\mathcal M_W(R)
{}+O_{r_0}\!\left(x\mathfrak s(W)^3e^{-c_{r_0}\sqrt{\log x}}\right),
\quad I=12-16\log2.}
\tag{1.5}
\]

同样，移除源平方和等于

\[
\boxed{
\sum_{(n,W)>1}L_R(n)^2\Omega_x(n)^2
=xI b_W(R)
{}+O_{r_0}\!\left(x\mathfrak s(W)^3e^{-c_{r_0}\sqrt{\log x}}\right).}
\tag{1.6}
\]

O 常数和 \(c_{r_0}\) 都不依赖 R、W。没有把文献的未数值化零自由区常数
变成新的有限起点证书。

在一个观察窗 \([X,2X]\) 内固定 R、W，若所有 \(p\mid W\) 都小于 X，
则移除源全是合数。令原真实对角分解为
\(D_R=D_W^{\rm good}+D_W^{\rm bad}\)，并写 \(d=I\log2\)。
对固定 \(R\le X^{r_0}\)，定理 B 给

\[
\boxed{
D_W^{\rm bad}(X)=d b_W(R)
{}+O_{r_0}\!\left(\mathfrak s(W)^3e^{-c_{r_0}\sqrt{\log X}}\right).}
\tag{1.7}
\]

因此对任意固定幂次界内的 \(R=X^{4/5}/\log X+O(1)\)，
若 \(W\le(\log X)^A\)，保留对角满足

\[
\boxed{D_W^{\rm good}(X)
=\frac d5\log X+d\log\log X+O_A(1+\log\log\log X).}
\tag{1.8}
\]

这恢复了完整的 \(d/5\) 首项。第9节另证明 (1.3) 的一致增长界，
使任意固定多项式大小的 W 都可吸收进指数余项。
特别地，对所有平方自由 \(1\le W\le R\le X^{r_0}\)，有一致的真实对角公式

\[
\boxed{
D_W^{\rm good}(X)=d\{\log X-h_R-b_W(R)\}
+\frac32 I\log^22+O_{r_0}(1/\log X).}
\tag{1.9}
\]

## 2. 周期均值的准确代数

写 \(f(q)=\mu(q)^2/\varphi(q)\)。前驱 Ramanujan 恒等式为

\[
L_R(n)=\sum_{q\le R}\frac{\mu(q)}{\varphi(q)}c_q(n).
\tag{2.1}
\]

在 \((n,W)=1\) 上，将 \(q=rt\)、\((r,W)=1,t\mid W\)，并用
\(c_t(n)=\mu(t)\)，得到

\[
L_R(n)=\sum_{\substack{r\le R\\(r,W)=1}}
\frac{\mu(r)}{\varphi(r)}H_W(R/r)c_r(n).
\]

互素指示函数准确为

\[
\mathbf1_{(n,W)=1}
=P\sum_{s\mid W}\frac{\mu(s)}{\varphi(s)}c_s(n).
\]

因 \((r,s)=1\)，乘积 \(c_rc_s=c_{rs}\)。所以保留源的合并系数为

\[
g_{rs}=\frac{\mu(rs)}{\varphi(rs)}
P H_W(R/r),\qquad (r,W)=1,\ s\mid W.
\tag{2.2}
\]

在共同完整周期上，Ramanujan 正交式
\(\mathbb E c_qc_{q'}=\mathbf1_{q=q'}\varphi(q)\)
给 (1.2)，其中使用 \(\sum_{s\mid W}1/\varphi(s)=1/P\)。
全体平方均值为 \(h_R\)。两个指示函数不交，因此被移除的平方均值
准确是 \(b_W=h_R-\mathcal M_W\ge0\)。

对于单个素数 p，(2.1) 中含 p 和不含 p 的项准确抵消，给

\[
L_R(pm)=\sum_{\substack{R/p<q\le R\\(q,p)=1}}
\frac{\mu(q)}{\varphi(q)}c_q(m).
\]

再次取完整周期平均，并支付 n 中 p 倍数的比例 \(1/p\)，得到

\[
\boxed{b_p(R)=\frac1p\sum_{\substack{R/p<q\le R\\(q,p)=1}}f(q).}
\tag{2.3}
\]

该公式也涵盖 \(p>R\)。非负平方与并集界给

\[
b_W(R)\le\sum_{p\mid W}b_p(R).
\tag{2.4}
\]

### 2.1 一个对所有乘法区间有效的有理卷积界

定义乘法函数 g，其局部值为

\[
g(1)=1,\quad
g(p)=\frac1{p(p-1)},\quad
g(p^2)=-\frac1{p(p-1)},\quad
g(p^j)=0\ (j\ge3).
\]

准确有 \(f=(n\mapsto1/n)*g\)。绝对质量满足

\[
\sum_{d\ge1}|g(d)|
=\prod_p\left(1+\frac2{p(p-1)}\right)
\le2\exp\left(2\sum_{n\ge3}\frac1{n(n-1)}\right)
=2e<6.
\tag{2.5}
\]

对任意 \(a>0,b\ge1\)，

\[
\sum_{a<m\le ba}\frac1m\le1+\log b.
\]

若 \(a\ge1\)，用首项加积分；若 \(a<1\)，非空时上端不大于 b，
直接用调和和界。故

\[
\sum_{y<n\le by}f(n)
\le\sum_{d\le by}|g(d)|\sum_{y/d<m\le by/d}\frac1m
<6(1+\log b).
\tag{2.6}
\]

将 \(y=R/p,b=p\) 代入 (2.3)，得到 (1.4) 的第一界。
又因 \(\log2>2/3\)，有 \(1+\log p<(5/2)\log p\)，
而 \(1/p\le1/2\)，所以得到 \((15/2)\log W\) 的统一界。

### 2.2 对数的对数界

沿用前驱已证的无条件 \(\vartheta(t)\le5t\)。令
\(z=\max\{2,\log W\}\)。分部积分和大素因子部分分别给

\[
\sum_{p\le z}\frac{\log p}{p}\le5+5\log(z/2),\qquad
\sum_{\substack{p\mid W\\p>z}}\frac{\log p}{p}
\le\frac{\log W}{z}\le1.
\]

结合上一节，可取例如

\[
b_W(R)<90+75\log\!\left(\frac{\max\{2,\log W\}}2\right)
\quad(W>1).
\tag{2.7}
\]

它证明所声明的 \(O(1+\log\log(3W))\)，且没有 R 依赖。

## 3. 固定 W 的准确极限及其适用范围

只在本节固定 W。记

\[
A_W(y)=\sum_{\substack{r\le y\\(r,W)=1}}f(r),\qquad
m_W=\sum_{p\mid W}\frac{\log p}{p}.
\]

前驱 \(h_y=\log y+c_S+o(1)\) 的 Euler 因子去除给

\[
A_W(y)=P(\log y+c_S+m_W)+o_W(1).
\tag{3.1}
\]

也可用第2节的绝对卷积直接证明：互素限制在 \(p\mid W\) 处把 g 的局部因子
换成 \(1-p^{-1}\)；其在零点参数的导数贡献为 \(P\log p/p\)。

展开 \(H_W^2\) 后，(1.2) 等于

\[
\mathcal M_W(R)
=P\sum_{t,u\mid W}\frac{A_W(R/\max(t,u))}{\varphi(t)\varphi(u)}.
\]

设独立随机除数 T、U 仅用于表达这个有限正平均，并令

\[
\Pr(T=t)=\Pr(U=t)=P/\varphi(t),\quad t\mid W.
\]

每个素数 p 独立地以概率 \(1/p\) 出现在 T 中，且 \(\mathbb E\log T=m_W\)。
于是

\[
\boxed{\lim_{R\to\infty}b_W(R)
=\mathbb E\log\max(T,U)-\mathbb E\log T
=\frac12\mathbb E|\log T-\log U|.}
\tag{3.2}
\]

特别地，\(b_p(R)\to(p-1)\log p/p^2\)，且固定 W 的极限不超过 m_W。
例如 W=6 时，除数1、2、3、6的概率分别为 \(1/3,1/3,1/6,1/6\)，所以

\[
b_\infty(6)=\frac5{36}\log2+\frac29\log3
=b_\infty(2)+b_\infty(3)-\frac19\log2.
\tag{3.2a}
\]

它保留了同时含两个小素数的重叠源平方贡献，未把联合损失替换成素数并集上界。
本稿没有把 (3.1) 或 (3.2) 的 \(o_W(1)\) 当成增长 W 的统一估计。
第2节的损失界已经直接一致；下面另行支付增长 W 的有限误差。

### 3.1 增长 W 的准确余项

令 \(f_W(n)=\mathbf1_{(n,W)=1}f(n)\)。准确有
\(f_W=(n\mapsto1/n)*g_W\)，其中 \(p\nmid W\) 时 g 的局部值同第2节，
\(p\mid W\) 时则为

\[
g_W(p)=-1/p,\qquad g_W(p^j)=0\quad(j\ge2).
\]

固定 \(\eta=1/4\)，其加权绝对质量满足

\[
\sum_{d\ge1}|g_W(d)|d^{1/4}
\le C_0\mathfrak s(W),\qquad
C_0=\prod_p\left(1+\frac{p^{1/4}+p^{1/2}}{p(p-1)}\right)<\infty.
\tag{3.3}
\]

\(C_0\) 与 W 无关。局部 Euler 因子给

\[
\sum_dg_W(d)=P,\qquad
\sum_dg_W(d)\log d=-P\{c_S-\gamma_E+m_W\},
\quad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\]

在 \(A_W(y)=\sum_{d\le y}g_W(d)H_{\lfloor y/d\rfloor}\) 中，
使用 \(H_{\lfloor v\rfloor}=\log v+\gamma_E+O(1/v)\)（\(v\ge1\)）。
有限段余项由
\(\sum_{d\le y}|g_W(d)|d/y\le y^{-1/4}\sum|g_W(d)|d^{1/4}\) 支付。
补齐主项的尾部用
\(\log u\le u^{1/4}/(e/4)\)（\(u\ge1\)）以及同一加权绝对质量支付。
因此对所有 \(y\ge1\)、所有平方自由 W，严格得到

\[
\boxed{
A_W(y)=P(\log y+c_S+m_W)
{}+O\!\left(C\mathfrak s(W)y^{-1/4}\right),}
\tag{3.4}
\]

其中 C 为绝对常数。定义有限量

\[
b_\infty(W)=\frac12\mathbb E|\log T-\log U|.
\]

对 \(1\le W\le R\)，展开 \(H_W^2\) 后所有内层参数
\(R/\max(t,u)\ge1\)，所以 (3.4) 可以逐项使用。因
\(\sum_{t,u\mid W}1/(\varphi(t)\varphi(u))=P^{-2}\)，得到

\[
\boxed{
b_W(R)=b_\infty(W)
{}+O\!\left(\frac{\mathfrak s(W)}P(W/R)^{1/4}\right).}
\tag{3.5}
\]

这是一条独立证明的统一余项，未使用固定 W 极限作无费用交换。
在多对数 W 和本轮 \(W\le X^{1/16},R\asymp X^{3/4}\) 两个安排中，它都为 o(1)。
第9节再证明 \(\mathfrak s(W)/P=W^{o(1)}\) 的一致界，因此对固定
\(0\le w<r\)、\(W\le X^w\)、\(R\asymp X^r\)，此处余项为
\(X^{-(r-w)/4+o(1)}\)。特别地，本轮安排的周期误差为
\(X^{-11/64+o(1)}\)，不必另引素数乘积渐近。

## 4. 所需的 Hooley 内层界：范围和修正后的 Euler 因子

外部原文为 C. Hooley, *On the Barban–Davenport–Halberstam theorem: XIII*,
Acta Arithmetica 94 (2000), 53–86，§3 式(36)–(53)，尤其 p.63–65。
原文：<https://matwbn.icm.edu.pl/ksiazki/aa/aa94/aa9414.pdf#page=13>。
本文使用的是该段证明中的内层估计和零自由区输入；新的互素平滑结论由后文推导。

为允许非平方自由的内层参数，暂定义
\(\mathfrak s(k)=\prod_{p\mid k}(1+p^{-3/4})\)。
存在绝对正常数 \(a,A,C,x_0\)，使令

\[
T=\exp(A\sqrt{\log x}),\qquad
\beta=\frac a{\log T}=\frac a{A\sqrt{\log x}},
\quad s=1-\beta+it,
\]

则对所有 \(x\ge x_0\)、\(|t|\le T\)、\(1\le z\le x\)、任意整数 \(k\ge1\)，有

\[
\boxed{
M_k(s,z):=\sum_{\substack{m\le z\\(m,k)=1}}
\frac{\mu(m)m}{\varphi(m)m^s}
\ll \mathfrak s(k)\log x.}
\tag{4.1}
\]

这里的 k 可以大于 x；需要的全部 k 依赖正是明确的 \(\mathfrak s(k)\)。
下面核对这一点及原文 Euler 因子的排印问题。

### 4.1 不能省略的逆因子与素数2

内层 Dirichlet 级数先在 \(\Re w>1\) 绝对收敛并准确分解为

\[
\sum_{(m,k)=1}\frac{\mu(m)m}{\varphi(m)m^w}
=\frac{B_{\rm odd}(w)H_{{\rm odd},k}(w)}{\zeta(w)}E_{2,k}(w),
\]

\[
B_{\rm odd}(w)=\prod_{p\ge3}
\frac{1-\frac p{p-1}p^{-w}}{1-p^{-w}},\qquad
H_{{\rm odd},k}(w)=\prod_{\substack{p\mid k\\p\ge3}}
\left(1-\frac p{p-1}p^{-w}\right)^{-1},
\]

\[
E_{2,k}(w)=
\begin{cases}
(1-2^{-w})^{-1},&2\mid k,\\
(1-2^{1-w})/(1-2^{-w}),&2\nmid k.
\end{cases}
\tag{4.2}
\]

右端随后给出所用零自由区域内的解析延拓；并未声称原无限级数在
\(\Re w=7/8\) 已经收敛。下述 Euler 因子的界在 \(\Re w\ge7/8\) 使用。
奇素数的逆次方以及素数2的独立处理都已保留。
\(B_{\rm odd}\) 一致绝对收敛且有界；\(E_{2,k}\) 在该半平面一致有界。
对充分大的素数 p，

\[
\left(1-\frac p{p-1}p^{-7/8}\right)^{-1}\le1+p^{-3/4}.
\]

把有限个小奇素数吸入一个绝对常数，得到
\(|H_{{\rm odd},k}(w)|\ll\mathfrak s(k)\)，对所有 k 一致。
这说明不能因 k 中含额外轮积因子就沿用一个没有 k 费用的常数。

### 4.2 Perron 估计的具体范围

取 a 足够小，使 Hooley 式(36)–(38) 的标准零自由区结论适用于

\[
|\Im w|\le2T,\qquad \Re w\ge1-2\beta,
\]

并有
\(1/\zeta(w)\ll\log T\)、
\(\zeta(w)-1/(w-1)\ll\log(|\Im w|+2)\)。
将 \(M_k\) 的 Perron 线从 \(2\beta\) 移至 \(-\beta\)，使用 (4.2)，
同 Hooley 式(49)–(51) 的直接估计给

\[
M_k(s,z)\ll
\mathfrak s(k)(\log T)^2
{}+\frac{z^{2\beta}\mathfrak s(k)\log T}{T}
{}+\frac{z^\beta\log^2(2z)}{T}.
\tag{4.3}
\]

最后两个项是相加关系，均已显示；此处没有省略 Perron 截断误差。
非半整数 z 可用 \(\lfloor z\rfloor+1/2\) 表示同一有限和，最多把 z 上界改成
\(x+1\)，不改变常数。截断误差取绝对值后删除互素限制，故不引入额外 k 费用。

选 A 为足够大的绝对常数，例如同时要求 \(A^2>16a\) 以及原文截断步骤需要的
绝对下界。由 \(z\le x+1\)，(4.3) 的后两项指数下降，而
\((\log T)^2=A^2\log x\)。这证明 (4.1)。
整个步骤只用 ζ 的无条件零自由区域。

## 5. 互素除数二次型的完整界

定义整函数型有限 Dirichlet 多项式

\[
Q_W(s)=\sum_{\substack{d,e\le R\\(de,W)=1}}
\frac{\lambda_d\lambda_e}{[d,e]^s}.
\tag{5.1}
\]

用 \((d,e)^s=\sum_{\rho\mid d,e}\varphi_s(\rho)\)、
\(\varphi_s(\rho)=\prod_{p\mid\rho}(p^s-1)\)，得到

\[
Q_W(s)=\sum_{\substack{\rho\le R\\(\rho,W)=1}}
\frac{\mu(\rho)^2\varphi_s(\rho)}{\rho^{2s}}
\Gamma_W(s,R,\rho)^2,
\]

\[
\Gamma_W(s,R,\rho)
=\sum_{\substack{u\le R/\rho\\(u,\rho W)=1}}
\frac{\lambda_{\rho u}}{u^s}
=\frac{\mu(\rho)\rho}{\varphi(\rho)}
\sum_{\substack{v\le R/\rho\\(v,\rho)=1}}
f(v)M_{\rho vW}\!\left(s,\frac R{\rho v}\right).
\tag{5.2}
\]

v 不必与 W 互素；该限制不能擅自添加。
真正改变的内层参数是 \(\rho vW\)，且
\(\mathfrak s(\rho vW)\le\mathfrak s(\rho)\mathfrak s(v)\mathfrak s(W)\)。

两个初等乘法函数界为

\[
\rho/\varphi(\rho)\ll\mathfrak s(\rho),\qquad
\sum_{v\le y}f(v)\mathfrak s(v)\ll\log(ey).
\tag{5.3}
\]

第一式逐素数比较并吸收有限小素数。
第二式可写成正除数卷积：在平方自由 v 上，
\(v f(v)\mathfrak s(v)=\prod_{p\mid v}(1+u(p))\)，
其中 \(u(p)=\frac p{p-1}(1+p^{-3/4})-1\ge0\)。
因此和式不超过 \(\sum_d u(d)/d\) 乘一个调和和；
\(\prod_p(1+u(p)/p)\) 收敛。

由 (4.1)、(5.2)–(5.3)，在 \(s=1-\beta+it, |t|\le T\) 上有

\[
|\Gamma_W|\ll
\mu(\rho)^2\mathfrak s(W)\mathfrak s(\rho)^2\log^2x.
\]

又 \(|\varphi_s(\rho)|\le\rho^{1-\beta}\mathfrak s(\rho)\)，故

\[
|Q_W(s)|\ll\mathfrak s(W)^2\log^4x
\sum_{\rho\le R}\frac{\mu(\rho)^2\mathfrak s(\rho)^5}{\rho^{1-\beta}}
\ll\boxed{\mathfrak s(W)^2\frac{R^\beta\log^4x}{\beta}}.
\tag{5.4}
\]

最后的均值界也可直接用正除数卷积证明：置
\(u_5(p)=(1+p^{-3/4})^5-1\)，则 \(\sum_d u_5(d)/d<\infty\)；
内层 \(\sum_{m\le R/d}m^{-1+\beta}\le(R/d)^\beta/\beta\)。
该步骤的常数对 \(0<\beta\le1/8\) 一致。

### 5.1 高频上所需的粗界

第2节给 \(h_R<6\log(eR)\)，所以
\(|\lambda_d|\le6(d/\varphi(d))\log(eR)\)。
按平方自由 \(m=[d,e]\) 分组，每个 m 至多有 \(3^{\omega(m)}\) 对。
因此对所有实 t，

\[
|Q_W(1-\beta+it)|
\le\sum_{d,e\le R}\frac{|\lambda_d\lambda_e|}{[d,e]^{1-\beta}}
\ll R^{2\beta}\log^5(eR).
\tag{5.5}
\]

为核对对数次数，在平方自由 m 上，把
\(3^{\omega(m)}(m/\varphi(m))^2\) 展开为 \(d_3\) 与正平方自由函数的卷积，
后者素数值为 \(3\{(p/(p-1))^2-1\}=O(1/p)\)。
其除以 d 的总和收敛，且
\(\sum_{m\le R^2}d_3(m)/m\le H_{\lfloor R^2\rfloor}^3\)。
配合外面的 \(\log^2(eR)\) 就是 (5.5)。此界没有 W 费用。

## 6. 准确 Dirichlet 级数及原核平方的 Mellin 费用

对 \(\Re s>1\)，逐除数绝对展开给

\[
\boxed{
\sum_{(n,W)=1}\frac{L_R(n)^2}{n^s}
=\zeta(s)\Pi_W(s)Q_W(s),
\qquad \Pi_W(s)=\prod_{p\mid W}(1-p^{-s}).}
\tag{6.1}
\]

因为在互素 n 中只有 \((de,W)=1\) 的除数对贡献；对其倍数求和正好产生
\([d,e]^{-s}\zeta(s)\Pi_W(s)\)。这不是关于等差数列的未证类推。
残数为

\[
\Pi_W(1)Q_W(1)=\mathcal M_W(R).
\tag{6.2}
\]

在 \(\Re s\ge7/8\) 上，\(|\Pi_W(s)|\le\mathfrak s(W)\)。
于是低频区的费用为 \(\mathfrak s(W)^3\)，高频粗界至多费 \(\mathfrak s(W)\)。

令 \(w(u)=\Omega_1(u)^2\)，支持于 \([1,4]\)，以及

\[
\widehat w(s)=\int_1^4w(u)u^{s-1}\,du.
\]

它是整函数，\(\widehat w(1)=I\)。对 \(7/8\le\sigma\le2\)，有例如

\[
\boxed{|\widehat w(\sigma+it)|\le\frac{4096}{1+t^2}.}
\tag{6.3}
\]

一个明确验证如下：令 \(v=\log u\)。\(w(e^v)\) 连续且两端为零，
其一阶导数两端也为零，在 \(v=\log2\) 有大小6的跳跃。
分段有 \(|w_v|\le4\)、\(|w_{vv}|\le12\)。
故 \(e^{\sigma v}w(e^v)\) 的二阶导数总变差不超过
\(16(4+16+12)\log4+24<1048\)，而函数的 L1 范数小于32。
两次分部积分给 (6.3)。这一步正是不用无平滑 Tauberian 误差的原因。

## 7. 移线的低频与高频尾全部支付

Mellin 反演及 (6.1) 给初始线 \(\Re s=2\) 上的积分

\[
\sum_{(n,W)=1}L_R(n)^2w(n/x)
=\frac1{2\pi i}\int_{(2)}
\zeta(s)\Pi_W(s)Q_W(s)x^s\widehat w(s)\,ds.
\]

移到 \(\Re s=1-\beta\)，唯一越过的极点为 \(s=1\)。
有限 Dirichlet 多项式没有其他极点。由 (5.5)、(6.3) 及
\(\zeta(\sigma+it)\ll(1+|t|)^{1/8}\)（\(\sigma\ge7/8,\ |t|\ge2\)），
横边趋零，新直线绝对可积。

### 7.1 低频 \(|t|\le T\)

零自由区输入在该线上给 \(|\zeta(s)|\ll\log T\)：
小 t 处的 \(1/|s-1|\) 由 \(1/\beta\asymp\log T\) 支付。
由 (5.4)、(6.3)，低频误差至多

\[
\ll x^{1-\beta}R^\beta\mathfrak s(W)^3
\frac{\log^4x\log T}{\beta}
\ll x\mathfrak s(W)^3
\exp\left(-\frac{a(1-r_0)}A\sqrt{\log x}\right)\log^5x.
\tag{7.1}
\]

### 7.2 高频 \(|t|>T\)

这里不使用 \(M_k\) 的零自由区界。由 (5.5)、(6.3)，高频误差至多

\[
\ll x^{1-\beta}R^{2\beta}\mathfrak s(W)\log^5x
\int_T^\infty t^{-15/8}\,dt
\ll x^{1-\beta}R^{2\beta}\mathfrak s(W)\log^5x\,T^{-7/8}.
\tag{7.2}
\]

其中指数因子相对于 x 不超过

\[
\exp\left(\left\{\frac aA(2r_0-1)-\frac{7A}8\right\}
\sqrt{\log x}\right).
\]

已选的充分大 A 使括号严格为负，例如 \(A^2>16a\) 已足够支付这一条件。
将两式中的 \(\log^5x\) 吸收到较小的正指数常数中，即得 (1.5)。
全体情形是 W=1；两式相减并用 \(\mathfrak s(W)\ge1\)，得到 (1.6)。

这给出了对 R、W 一致的完整误差形式。把误差称为 o(x) 还需要实际安排满足
\(\mathfrak s(W)^3e^{-c_{r_0}\sqrt{\log x}}\to0\)，该条件不会自动删除。

## 8. 向原真实对角的准确转移

在整个 \([X,2X]\) 固定同一 R、W。将 (1.6) 乘 \(x^{-2}\) 积分，得到 (1.7)。
若 \(p\mid W\) 均小于 X，移除源没有活跃普通素数，故这里正是实际
\(D_W^{\rm bad}\)，没有改换对角定义。

W=1 的 (1.5) 同时把第16轮原完整平方项的粗误差改善为当前平滑误差。
普通素数项仍使用前驱已经支付的分部积分，得到

\[
D_R(X)=d(\log X-h_R)+\frac32I\log^22
{}+O_{r_0}(1/\log X).
\tag{8.1}
\]

其中平滑平方误差指数下降，可吸收入右侧；前驱素数费用
\(3.965\log2[I+4\log(8X)+8h_R]/\log^2X\) 为 \(O(1/\log X)\)。
这里没有要求 \(\log t-2h_R\) 为正，仍然分别支付两个素数项。

合起来得到更准确的保留公式

\[
\boxed{
D_W^{\rm good}(X)
=d\{\log X-h_R-b_W(R)\}+\frac32I\log^22
{}+O_{r_0}\!\left(\frac1{\log X}
{}+\mathfrak s(W)^3e^{-c_{r_0}\sqrt{\log X}}\right).}
\tag{8.2}
\]

最后 O 括号内的两项相加，都是已经分别支付的费用。
使用 \(h_R=\log R+c_S+o(1)\)、第2节一致界，以及
\(R=\lfloor X^{4/5}/\log X\rfloor\)，即可得到 (1.8)。
这里可固定任意 \(r_0\in(4/5,1)\)，以涵盖该 R 家族。

进一步，当 \(W\le R\) 时，(3.4) 在 W=1 给
\(h_R=\log R+c_S+O(R^{-1/4})\)，再用 (3.5)，可把 (8.2) 写成

\[
\boxed{\begin{aligned}
D_W^{\rm good}(X)
={}&d\{\log X-\log R-c_S-b_\infty(W)\}+\frac32I\log^22\\
&+O_{r_0}\!\left(\frac1{\log X}
+\frac{\mathfrak s(W)}P(W/R)^{1/4}
+\mathfrak s(W)^3e^{-c_{r_0}\sqrt{\log X}}\right).
\end{aligned}}
\tag{8.3}
\]

式(8.3)把真实保留对角中的轮积损失写成明确的有限正平均，并列出其全部误差。
对原四分之五安排以及多对数 W，得到

\[
D_W^{\rm good}(X)
=\frac d5\log X+d\log\log X-d\{c_S+b_\infty(W)\}
+\frac32I\log^22+o(1).
\tag{8.4}
\]

## 9. 轮积因子的一致增长界与多项式轮积

工作初期只显式看到了多对数 W 和小素因子截止的可吸收性。
下面的统一界消除了这个临时限制。

令 \(L_W=\max\{2,\log W\}\)。对素因子在 \(L_W\) 两侧分开，得到

\[
\begin{aligned}
\log\mathfrak s(W)
&\le\sum_{p\mid W}p^{-3/4}\\
&\le\sum_{2\le n\le L_W}n^{-3/4}
+L_W^{-3/4}\omega(W)\\
&<4L_W^{1/4}+\frac{\log W}{\log2}L_W^{-3/4}
<\frac{11}{2}L_W^{1/4}.
\end{aligned}
\tag{9.1}
\]

使用了 \(\omega(W)\log2\le\log W\)、\(\log2>2/3\)。因此

\[
\boxed{\mathfrak s(W)^3
\le\exp\left(\frac{33}{2}\max\{2,\log W\}^{1/4}\right).}
\tag{9.1a}
\]

若 \(W\le X^A\)、A 固定，该费用为
\(\exp(O_A((\log X)^{1/4}))\)，可以吸收到任一固定
\(e^{-c\sqrt{\log X}}\) 中。于是 (8.2) 对
\(W\le R\le X^{r_0}\) 的余项统一为 \(O_{r_0}(1/\log X)\)，
这证明 (1.9)。该范围还自动保证所有被移除的活跃源都是合数。

因此在原四分之五安排下，即使只假设任意平方自由 \(W\le R\)，
也有

\[
D_W^{\rm good}(X)=\frac d5\log X+O(1+\log\log X).
\tag{9.1b}
\]

多对数 W 的更细二阶项仍如 (1.8)、(8.4)。
同一分裂还给出对周期误差有用的较强费用。因为

\[
-\log P\le2\sum_{p\mid W}\frac1p
\le2\sum_{2\le n\le L_W}\frac1n+\frac{2\omega(W)}{L_W}
\le2\log L_W+\frac2{\log2},
\]

所以

\[
\boxed{
\frac{\mathfrak s(W)}P
\le e^{2/\log2}L_W^2
\exp\!\left(\frac{11}{2}L_W^{1/4}\right)=W^{o(1)}.}
\tag{9.1c}
\]

这里最后的记号描述 \(W\to\infty\)，前面的显式界对所有 W 一致。
故对固定 \(0\le w<r\)、\(W\le X^w\)、\(R\asymp X^r\)，(3.5) 的余项
一致为 \(X^{-(r-w)/4+o(1)}\)。这一步只用整数调和和与素因子个数，
没有使用素数乘积的渐近式。

root 本轮的实际观察家族是

\[
R=\lfloor X^{3/4}\rfloor,\qquad
W=\prod_{p\le(\log X)/80}p
\]

满足 \(W\le X^{1/16}\)（由前驱 \(\vartheta(z)\le5z\)）。
一致均值界已适用，背景观察误差另外由 root 的联合频率定理支付。
保留对角为

\[
\boxed{D_W^{\rm good}(X)=\frac d4\log X+O(1+\log\log X).}
\tag{9.2}
\]

利用第3节的统一余项，还可保留其准确轮积修正：

\[
D_W^{\rm good}(X)
=\frac d4\log X-d\{c_S+b_\infty(W)\}
+\frac32I\log^22+o(1).
\tag{9.3}
\]

本稿只恢复真实对角质量。它没有估计剩余互素源非对角双和的未知正部，
也没有把对角首项自动当成该非对角项的相消证明。

### 9.1 被移除合数块的完整非对角取得带符号渐近

本小节只讨论连续窗口。写

\[
E_{R,W}(X)=\|B_{R,W}\|_X^2,\qquad
C_W^{\rm bad}(X)=E_{R,W}(X)-D_W^{\rm bad}(X).
\]

这是同一批实际合数源的完整非对角双和。由 (1.7)、(3.5)，

\[
\boxed{\begin{aligned}
C_W^{\rm bad}(X)={}&-d b_\infty(W)\\
&+O_{r_0}\!\left(E_{R,W}(X)
+\frac{\mathfrak s(W)}P(W/R)^{1/4}
+\mathfrak s(W)^3e^{-c_{r_0}\sqrt{\log X}}\right).
\end{aligned}}
\tag{9.4}
\]

root 本轮联合频率定理无条件支付

\[
E_{R,W}(X)<6W^2R^3(X+WR^2)/X^4.
\]

因此以下安排都给

\[
\boxed{C_W^{\rm bad}(X)=-d b_\infty(W)+o(1):}
\tag{9.5}
\]

* \(R=\lfloor X^{4/5}/\log X\rfloor\)，任意平方自由
  \(W\le(\log X)^a\)，固定 \(0<a<5/3\)；主能量费用为
  \(O((\log X)^{3a-5})\)。
* \(R=\lfloor X^{3/4}\rfloor\)，任意平方自由 \(W\le X^{1/16}\)；
  主能量费用为 \(O(X^{-1/16})\)，周期余项为 \(X^{-11/64+o(1)}\)。
* 更一般地，固定 \(r\ge1/2\)、\(0\le w\le r\)、\(5r+3w<4\)，
  取 \(R\asymp X^r\)、任意平方自由 \(W\le X^w\)。这些条件迫使
  \(w<r<4/5\)，所以 (9.1c) 使周期误差趋零；又

  \[
  E_{R,W}(X)=O\!\left(X^{2w+3r-3}+X^{3w+5r-4}\right)
  =O\!\left(X^{3w+5r-4}\right)=o(1),
  \]

  其中第二个指数不小于第一个，因为 \(w+2r-1\ge0\)。
  选择固定 \(r_0\in(r,1)\) 后，平滑误差也一致趋零。
  因而 (9.5) 覆盖这个完整已支付的多项式参数区间。

原第17轮增长小素数轮与 root 本轮素数截止轮都包含在这些安排内。
若 \(2\mid W\) 最终成立，则周期中 \(b_W(R)\ge b_2(R)\to\log2/4\)。
也可直接从独立除数分散表示用 Jensen 得
\(b_\infty(W)\ge b_\infty(2)=\log2/4\)。于是

\[
\boxed{C_W^{\rm bad}(X)\le-\frac{d\log2}{4}+o(1)<0
\quad\text{最终}.}
\tag{9.6}
\]

这是无条件的实际合数块有符号结论，增强了前驱仅有的正部趋零。
它不包括剩余互素源块或两块之间的混合项；也未把连续对角移线结论称作离散对角结论。

## 10. 能力样本、有限证据与实际来源

任务开始时先固定 \(R=3,W=2\) 的预测：保留平方均值9/4、移除均值1/4。
再由原除数定义独立生成权与完整周期6的源值，准确核对通过。
该任务代表性样本及结果保存在现有 `TASK_RECORD.md` 与 `minimal_probe.json`。

本分支有限统计使用 root 新联合系数接口和已冻结的纯有理权 helper；
准确周期平均、LCM 整除二次型、Ramanujan Parseval 以及小完整周期分别比较。
不重跑旧套件，不取得新普通素数 G 或零点数据。

主来源与读取范围另见 `SOURCE_NOTES.md`；本稿的有限统计不认证 Hooley 常数，
也不赋予 (1.5)、(8.2) 一个已数值化的有限起点。
