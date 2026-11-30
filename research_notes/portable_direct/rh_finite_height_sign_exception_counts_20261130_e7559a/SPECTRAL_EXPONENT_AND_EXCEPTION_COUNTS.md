# 单侧能量的准确增长指数与负例数量判据

日期：2026-11-30（Asia/Hong_Kong）。作者 EM-DIRECT-E7559A / TASK_RESEARCH。
固定科学前驱为第11轮 Source26e4da82e916de0191dc55181ff70de1b92e7fdf。
本稿沿用 P000 / Heartbeat X6 固定轴辅助标量观察范围、原完整道路、全部整数
背景及闭窗口权重。新结论是解析命题，不以有限样本推断无界符号。

## 1. 原对象与无条件平方根以上的增长上界

沿用第11轮

\[
\Omega_x(t)=
\begin{cases}2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\0,&\text{其他},\end{cases}
\qquad
G(x)=\sum_n\Omega_x(n)-\sum_p\Omega_x(p)\log p.
\]

令

\[
\Theta=\sup_{\zeta(\rho)=0,\ 0<\Re\rho<1}\Re\rho,
\qquad \kappa=2\Theta-1.
\tag{1.1}
\]

经典零点位置与反射对称给 \(1/2\le\Theta\le1\)。前驱完整展开为

\[
q^*(y)=\log(2\pi)+\sum_\rho
\frac{y^\rho}{\rho(1-\rho)}-\mathcal T(y),\qquad
\sum_\rho\frac1{|\rho(1-\rho)|}<\infty .
\]

对 \(y\ge2\)，逐项 \(|y^\rho|\le y^\Theta\)，故无条件有
\(q^*(y)=O(y^\Theta)\)。这里不需要上确界被取得。
将它代入 \(G=3q^*(2x)-q^*(4x)-2q^*(x)-K+Q\)，使用
\(K(x)=O(1)\) 及初等 \(Q(x)=O(\sqrt x)\)，得到

\[
\boxed{|G(x)|\le Cx^\Theta\quad(x\ge1)}
\tag{1.2}
\]

其中 C 为一个固定有限常数。以下计数证明只使用它的存在，不假装已求得
全体未知零点对应的有效数值常数。

## 2. 增长指数能够准确读出最右零点实部

令

\[
S_\pm(B)=\sum_{1\le n\le B}\frac{G(n)_\pm^2}{n^2}.
\]

**定理1。** 对任一预先固定的符号，准确有

\[
\boxed{
\limsup_{B\to\infty}
\frac{\log(1+S_\pm(B))}{\log B}=2\Theta-1=\kappa .
}
\tag{2.1}
\]

证明上界：由(1.2)，若 \(\Theta>1/2\)，则
\(S_\pm(B)=O(B^\kappa)\)；若 \(\Theta=1/2\)，则
\(S_\pm(B)=O(\log(2B))\)。因此左侧不超过 \(\kappa\)。

证明下界：\(\kappa=0\) 时由非负性已足够。设 \(\kappa>0\)，反设左侧
小于 \(\kappa\)，选择介于两者之间的 \(a>0\)，则
\(S_\pm(B)=O(B^a)\)。第11轮统一 Lipschitz 界把同侧连续能量控制为
\[
\int_1^T G(x)_\pm^2x^{-2}\,dx=O(T^a).
\]
对每个 \(\sigma>(1+a)/2\)，在二幂窗口用 Cauchy--Schwarz，
\[
\int_X^{2X}G(x)_\pm x^{-\sigma-1}\,dx
\ll X^{1/2-\sigma+a/2},
\]
所以同侧非负 Mellin 变换在 \(\Re s>(1+a)/2\) 绝对收敛。

第11轮已证明完整变换为
\[
\widehat G(s)=
\frac{2(2^s-1)(2^{s-1}-1)}{s(s-1)}
\left(\zeta(s)+\frac{\zeta'(s)}{\zeta(s)}+P_{\rm pp}(s)\right)-E(s),
\]
其中 \(P_{\rm pp}\) 在 \(\Re s>1/2\) 全纯，E 整；它在每个实 \(s>1/2\)
处全纯，在任何 \(1/2<\Re\rho<1\) 的零点处有非零留数。
另一侧非负 Mellin 的收敛横坐标若大于 \((1+a)/2\)，其在该实横坐标
被上述等式解析延拓，违反非负 Mellin 的 Landau 性质。因此两侧都在
\(\Re s>(1+a)/2\) 全纯，迫使 \(\Theta\le(1+a)/2\)，与 \(a<\kappa\) 矛盾。
这完成两个符号各自的证明。

该结论将第11轮的“次多项式当且仅当 RH”细化成准确指数，并且保持
上确界未取得时的有效性。

### 2.1 每个二幂窗口与平方根网格

设 \(X=2^k\)，
\[
E_{k,\pm}=\sum_{n=X}^{2X}G(n)_\pm^2/n^2.
\]
则
\[
\boxed{\limsup_{k\to\infty}
\frac{\log(1+E_{k,\pm})}{k\log2}=\kappa.}\tag{2.2}
\]
上界由(1.2)。如果下界失败，选某个 \(0<a<\kappa\) 统一控制所有充分大
窗口 \(E_{k,\pm}=O(2^{ak})\)，二幂求和便违反(2.1)。闭端点的重复只使
上界增加，且每个整数最多进入两个窗口，不影响指数。

仍取第11轮 \(r=2^{\lfloor k/2\rfloor}\)、\(x_i=X+ir\)，准确帽权
\[
\mu_i=\sum_{n=X}^{2X}\phi_i(n)/n^2,\qquad
A_{k,\pm}^2=\sum_i\mu_iG(x_i)_\pm^2.
\]
已有 \(E_{k,\pm}^{1/2}\le A_{k,\pm}+\nu_k\)，其中 \(\sup_k\nu_k<\infty\)。
又 \(\sum_i\mu_i=\sum_{n=X}^{2X}n^{-2}=O(X^{-1})\)，所以
\[
\boxed{\limsup_{k\to\infty}
\frac{\log(1+A_{k,\pm}^2)}{k\log2}=\kappa.}\tag{2.3}
\]
上界仍由(1.2)；正指数的下界由(2.2)和有界的 \(\nu_k\) 得到。
\(\kappa=0\) 时两侧上界有界且对数比非负，结论同样成立。

## 3. 允许负例，但固定幂次的稀疏负例已经足够

定义整数负例计数
\[
C_-(B)=\#\{1\le n\le B:G(n)<0\}.
\]

**定理2。** 以下条件等价：

1. RH；
2. 存在固定 \(0<\delta<1\)，使 \(C_-(B)=O(B^{1-\delta})\)；
3. \(\limsup_{B\to\infty}\log(1+C_-(B))/\log B<1\)。

事实上，上计数指数只有如下两种情形：
\[
\boxed{
\limsup_{B\to\infty}\frac{\log(1+C_-(B))}{\log B}
=\begin{cases}0,&\mathrm{RH},\\1,&\neg\mathrm{RH}.\end{cases}}
\tag{3.1}
\]

RH 下，第11轮严格正余量使负例仅有有限个，正向成立。
反向设非 RH，则 \(\Theta>1/2\)、\(\kappa>0\)。记
\[
C_{k,\pm}=\#\{X\le n\le2X:G(n)_\pm>0\}.
\]
由(1.2)，
\[
E_{k,\pm}\le C_1 X^{2\Theta-2}C_{k,\pm}
=C_1X^{\kappa-1}C_{k,\pm}.\tag{3.2}
\]
对任意 \(\varepsilon>0\)，(2.2) 给无穷多个 k，使
\(E_{k,\pm}\ge X^{\kappa-\varepsilon}\)。于是这些窗口满足
\[
C_{k,\pm}\ge C_1^{-1}X^{1-\varepsilon}.
\tag{3.3}
\]
因此非 RH 时两个符号各自的窗口计数上指数都为1，尤其负例前缀计数也为1。
这证明(3.1)及所列等价式。

这里的结论是上计数指数，并未证明非 RH 时负例具有正自然密度或在每个
大窗口都占正比例。若进一步要求每个窗口的固定幂次稀疏，它确实已经蕴含 RH。

### 3.1 稀疏观察节点上的纯符号条件

定义
\[
J_{k,-}=\#\{i:G(x_i)<0\},\qquad M_k=X/r.
\]
每个帽权满足
\[
0\le\mu_i\le(r+1)/X^2\le2r/X^2.
\]
从而
\[
A_{k,\pm}^2\le C_2X^{2\Theta-3/2}J_{k,\pm}
=C_2X^{\kappa-1/2}J_{k,\pm}.\tag{3.4}
\]
由(2.3)，非 RH 时
\[
\boxed{\limsup_{k\to\infty}
\frac{\log(1+J_{k,-})}{k\log2}=\frac12.}\tag{3.5}
\]
上界来自 \(M_k+1=2^{\lceil k/2\rceil}+1\)，下界来自(3.4)。
RH 下 \(J_{k,-}=0\) 对全部充分大的 k 成立。

所以可以把第11轮“全部节点最终非负”放宽成
\[
\boxed{\mathrm{RH}
\iff \exists\delta>0:\quad
J_{k,-}=O(X^{1/2-\delta}).}\tag{3.6}
\]
等价地，存在固定 \(\epsilon>0\)，使负节点数
\(O(M_k^{1-\epsilon})\)。这是只计符号、不需要负值幅度的条件；
其证明利用真实完整道路无条件的 \(x^\Theta\) 增长上界，不能转用于任意
没有该上界及 Mellin 身份的数列。

### 3.2 本轮四分之一次方网格：负例上计数指数变成1/4

本轮 continuous_sign/QUARTER_POWER_SINGLE_KERNEL_GRID.md 利用实际普通素数
跳跃结构证明，在同一闭中心窗上改取

\[
r^{(4)}_k=2^{\lfloor3k/4\rfloor},\qquad
x^{(4)}_{k,i}=2^k+i r^{(4)}_k,\quad
0\le i\le2^{\lceil k/4\rceil},
\]

对应准确帽权与节点预算记为 \(\mu^{(4)}_{k,i}\)、\(A^{(4)}_{k,\pm}\)。
两侧都满足

\[
E_{k,\pm}^{1/2}\le A^{(4)}_{k,\pm}+\nu_{k,\pm},
\qquad \nu_{k,\pm}=O(k).
\tag{3.7}
\]

这里误差是已支付的对数阶，不是有界误差；每窗节点为
\(2^{\lceil k/4\rceil}+1=O(X^{1/4})\)。
由于 \(O(k)\) 不改变任何严格正幂指数，重复第2.1节证明得到

\[
\limsup_{k\to\infty}
\frac{\log(1+(A^{(4)}_{k,\pm})^2)}{k\log2}=\kappa.
\tag{3.8}
\]

当 \(\kappa=0\) 时，节点预算的无条件 \(x^\Theta\) 上界仍给
\(A^{(4)}_{k,\pm}=O(1)\)，所以同式成立。精确帽权满足
\(\mu^{(4)}_{k,i}\le2r^{(4)}_k/X^2\le2X^{-5/4}\)，于是

\[
(A^{(4)}_{k,\pm})^2
\le C X^{\kappa-1/4}J^{(4)}_{k,\pm},
\quad
J^{(4)}_{k,-}:=\#\{i:G(x^{(4)}_{k,i})<0\}.
\tag{3.9}
\]

非 RH 时 \(\kappa>0\)，(3.8)与(3.9)给

\[
\boxed{\limsup_{k\to\infty}
\frac{\log(1+J^{(4)}_{k,-})}{k\log2}=\frac14.}
\tag{3.10}
\]

RH 时这些负节点最终全部消失。因此新的纯符号判据为

\[
\boxed{\mathrm{RH}\iff
\exists\,0<\delta<1/4:\quad
J^{(4)}_{k,-}=O(X^{1/4-\delta}).}
\tag{3.11}
\]

这比要求所有粗节点最终非负更宽松，仍然是尚待证明的实际素数负例计数
上界。上述上计数指数不声称每个窗口都达到满阶。

## 4. 随窗口匹配与区间认证仍保留计数判据

令 \(v_{k,i}\) 是每窗的实际观察，满足
\[
\max_i|v_{k,i}-G(x_i)|=o(\sqrt X).\tag{4.1}
\]
第11轮实际修正道路
\(\widetilde G_{D^{(8X)}}=T_D+Q-K\)
在 \(\eta_B\sqrt B\to0\) 时满足(4.1)，其中 \(B=8X\)。

正负部都是1-Lipschitz。由准确帽权总量，
\[
|A_{k,\pm}(v)-A_{k,\pm}(G)|
\le\left(\sum_i\mu_i|v_{k,i}-G(x_i)|^2\right)^{1/2}
=o(1).\tag{4.2}
\]
因此非 RH 时(2.3)的正指数 \(\kappa\) 保持；同时
\(|v_{k,i}|=O(X^\Theta)\)，由(3.4)同样得到负节点计数上指数1/2。
RH 下的严格余量 \(\delta_*\sqrt{x_i}\) 与(4.1)则使所有 v 节点最终严格正。
故(3.6)对这些随窗口实际观察仍成立。

还有一个直接面向证书的形式。若区间
\(I_{k,i}=[l_{k,i},u_{k,i}]\) 包含真实 \(G(x_i)\)，且
\[
\max_i(u_{k,i}-l_{k,i})=o(\sqrt X),
\]
令
\[
U_k=\#\{i:l_{k,i}\le0\},
\]
即“尚未认证为严格正”的节点数。RH 下 \(U_k=0\) 最终成立；
非 RH 时 \(U_k\ge J_{k,-}\)，而总节点数仍为 \(O(\sqrt X)\)，故
\[
\boxed{\mathrm{RH}
\iff\exists\delta>0:\quad U_k=O(X^{1/2-\delta}).}\tag{4.3}
\]
这样允许少量未决区间或负例；区间宽度和匹配费用仍按实际生成过程支付。

本节逐项适用于第3.2节的四分之一次方网格：帽权总量仍为
\(\sum_{n=X}^{2X}n^{-2}\)，故(4.2)的 \(o(1)\) 不变；非 RH 时
节点能量的准确指数仍为 \(\kappa>0\)。把本节所有节点计数指数 \(1/2\)
换成 \(1/4\)，便得到移动匹配观察负例数及未认证正区间数的判据
\[
\mathrm{RH}\iff
\exists\,0<\delta<1/4:\quad
U^{(4)}_k=O(X^{1/4-\delta}),
\tag{4.4}
\]
以及 \(J^{(4)}_{k,-}(v)\) 的相同结论。这里没有增加新的源误差假设；
实际节点误差及区间宽度仍要求一致为 \(o(\sqrt X)\)。

## 5. 适用范围及证据

本稿没有新增数值计算。新增部分是从已有完整零点展开、准确 Mellin 身份
及单核稀疏支付推出增长指数和异常计数的解析证明。

当本轮可变倍率核具有同样非零 Mellin 乘子、\(O(x^\Theta)\) 完整道路上界
及 RH 条件严格正余量时，同一证明逐项适用。特别是本轮已认证正余量的
固定倍率8/5等核，可以使用相同的计数路线；源覆盖范围则按该核真实支撑计算。

作者证明及交叉核对与独立 Review 分别记录。剩余算术任务可以选择为
实际整数、实际平方根网格或新四分之一次方网格上的固定幂次负例节省；上述等价式本身不提供
该无界计数估计。
