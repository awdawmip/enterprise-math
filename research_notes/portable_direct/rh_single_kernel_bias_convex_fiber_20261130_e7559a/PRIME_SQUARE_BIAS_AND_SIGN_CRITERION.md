# 单核普通素数亏缺的平方主项、准确谱幅值与最终符号判据

日期：2026-11-30（Asia/Hong_Kong）。作者：EM-DIRECT-E7559A / TASK_RESEARCH。
本稿在第11轮单调和梯形定理及第8轮完整道路绝对零点展开上继续推导。
固定原生轴辅助标量观察的范围、全部整数背景、真实 `1/n` 与完整道路
沿用前驱，不作原生状态压缩等价声明。以下条件定理和解析等价式由正文
证明；剩余的真实素数最终符号仍待无条件证明。

## 1. 同一核及其准确分解

对实 `x>=1`，令

\[
\Omega_x(t)=\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他}.
\end{cases}
\]

完整整数背景的普通素数亏缺为

\[
G(x)=\sum_{n\ge1}\Omega_x(n)
-\sum_{p\ \mathrm{prime}}\Omega_x(p)\log p.
\]

定义 `Q(x)=sum_{p,j>=2}Omega_x(p^j)log p`、
`K(x)=2x log2-sum_n Omega_x(n)` 和原道路三点组合

\[
T(x)=3q^*(2x)-q^*(4x)-2q^*(x).
\]

逐源计算对所有实 x 准确给

\[
\boxed{G(x)=T(x)-K(x)+Q(x).}\tag{1.1}
\]

整数 `N>=2` 时，上一稿已证 `0<=K(N)<=log2/(3N)`。
实 x 时也有 `K(x)=O(1)`：`t->Omega_x(t)` 连续、支撑紧、单峰，
总变差为2，且积分 `int Omega_x(t)dt=2x log2`，逐单位区间的
积分—格点差至多总变差。这里只为实参数扩展使用此有界费用。

## 2. 高次幂中的平方贡献具有无条件准确主项

记 `Q_2(x)=sum_p Omega_x(p^2)log p`。设

\[
f(u)=\begin{cases}
2-2/u^2,&1<u\le\sqrt2,\\
4/u^2-1,&\sqrt2<u<2,\\
0,&\text{其他}.
\end{cases}
\]

则 `Q_2(x)=int f(t/sqrt x)d theta(t)`。由素数定理
`theta(t)=t+o(t)`，在固定区间 `sqrt x<=t<=2sqrt x` 上分部积分，
由于 f 连续且分段光滑、两端为零，

\[
Q_2(x)=\sqrt x\int_1^2f(u)du+o(\sqrt x).
\]

两段积分恰好相同：

\[
\int_1^{\sqrt2}(2-2/u^2)du
=\int_{\sqrt2}^2(4/u^2-1)du=3\sqrt2-4.
\]

因此

\[
c_{\rm sq}=6\sqrt2-8>0,\qquad
Q_2(x)=c_{\rm sq}\sqrt x+o(\sqrt x).\tag{2.1}
\]

对 j>=3，由单核的 `0<=Omega<=1` 及初等 Chebyshev 界，

\[
\sum_{j\ge3}\sum_p\Omega_x(p^j)\log p
\le\sum_{3\le j\le\log_2(4x)}\vartheta((4x)^{1/j})
\ll x^{1/3}\log x=o(\sqrt x).
\]

故无条件地

\[
\boxed{Q(x)=c_{\rm sq}\sqrt x+o(\sqrt x).}\tag{2.2}
\]

这里使用素数定理，不使用 RH。该主项来自普通素数与全部素数幂的
真实差别，不把它丢弃为无符号误差。素数定理及非负 Mellin 引理的
文献约定见 Suzuki (2025) §§2.1、2.4；本稿不采用该文的其他判据。

## 3. 在 RH 下保留三点相位，得到准确系数总量

复用第8轮已证的绝对零点展开

\[
q^*(y)=\log(2\pi)+\sum_\rho c_\rho y^\rho-\mathcal T(y),
\quad c_\rho=\frac1{\rho(1-\rho)},
\quad\mathcal T(y)=\sum_{j\ge1}\frac{y^{-2j}}{2j(2j+1)}.
\]

RH 下，`rho=1/2+i gamma_rho`，且 `c_rho>0`，零点按重数计。
已证

\[
\sum_\rho c_\rho=C_*=2+\gamma_E-\log(4\pi).
\tag{3.1}
\]

令 `h=log2`。三点组合的常数项恰好相消，其零点乘子为

\[
3\,2^\rho-4^\rho-2
=e^{i\gamma_\rho h}(3\sqrt2-4\cos(\gamma_\rho h)).
\tag{3.2}
\]

因 `3sqrt2>4`，括号严格为正。于是存在绝对一致收敛的实概周期函数

\[
\mathcal F_T(t)=\sum_\rho
c_\rho(3\sqrt2-4\cos(\gamma_\rho h))e^{i\gamma_\rho t},
\]

使

\[
\frac{T(x)}{\sqrt x}=\mathcal F_T(\log x+h)+O(x^{-5/2}).
\tag{3.3}
\]

现在准确计算其全部非负系数之和。若
`F(t)=sum c_rho exp(i gamma_rho t)`，则

\[
C_T:=\sum_\rho c_\rho(3\sqrt2-4\cos(\gamma_\rho h))
=3\sqrt2 C_*-4F(h).
\]

原道路 `q*(2)=2(1+gamma_E-log2)`，而

\[
\mathcal T(2)=1+\log2-\tfrac32\log3
\]

由两条初等幂级数相减得到。将 y=2 代回完整零点展开，消去 F(h)，可得

\[
\boxed{C_T=\sqrt2\,[3\log3-\gamma_E-\log(4\pi)].}\tag{3.4}
\]

这是此核谱系数的准确总量，显著小于先分别估计三个道路值所得
`(4+3sqrt2)C_*`。由非负系数和共轭配对，

\[
|\mathcal F_T(t)|\le C_T.
\tag{3.5}
\]

新常数证书复用旧 C_*、log(4pi)、log2 区间，另计算 log3 及一次整数
平方根包围。实际执行包含辅助模块初始化的 log2 与 log(3/2) 两条
有限 atanh 级数；这项初始化也计入成本。它认证

\[
\boxed{\delta_*=c_{\rm sq}-C_T>0.}\tag{3.6}
\]

各常数的严格向外小数在 `prime_bias_constants_certificate.json` 中。

## 4. 最终恒正与 RH 的等价

由 (1.1)、(2.2)、(3.3)，RH 下对实 x 有

\[
\frac{G(x)}{\sqrt x}
=c_{\rm sq}+\mathcal F_T(\log x+h)+o(1).
\tag{4.1}
\]

所以

\[
\boxed{\liminf_{x\to\infty}\frac{G(x)}{\sqrt x}\ge\delta_*>0.}\tag{4.2}
\]

任取 `0<delta<delta_*`，充分大的所有 x 都满足 `G(x)>=delta sqrt x`。
在 (4.1) 中对有限频率同时回返，再控制绝对可和的尾，给出
`limsup_{t->infty}F_T(t)=F_T(0)=C_T`。因 `log(n+1)-log n->0`，
一致连续性将同一正峰传到整数样本。因此还准确有

\[
\boxed{\limsup_{N\to\infty}\frac{G(N)}{\sqrt N}
=c_{\rm sq}+C_T.}\tag{4.3}
\]

本稿不把下界 (4.2) 宣称为准确 liminf；那需要额外相位信息。

### 4.1 正能量的对数主项与负能量的有限性

将相同零点的重数先合并，定义

\[
d_\rho=\frac{m_\rho(3\sqrt2-4\cos(\gamma_\rho\log2))}
{\gamma_\rho^2+1/4},\qquad
V_T=\sum_{\rho\ \mathrm{distinct}}d_\rho^2>0.
\]

RH 下，由绝对一致收敛的 Fourier 级数，`M(F_T)=0`、`M(F_T^2)=V_T`。
(4.1) 的归一化误差为 o(1)，故其平方均值误差也是 o(1)。于是

\[
\boxed{S_+(G;B)=(c_{\rm sq}^2+V_T)\log B+o(\log B),
\qquad S_-(G;\infty)<\infty.}\tag{4.5}
\]

整数—连续的差得到显式可求和控制：G 全局 Lipschitz，且 RH 下
`G(x)=O(sqrt x)`，故 `G(x)^2/x^2` 的几乎处处导数为 `O(x^{-3/2})`。
逐单位区间积分误差总和有限。最终正性使负部只留有限初段，正部于是
继承完整平方能量的同一对数主项。无需频率线性独立或零点简单性。

此外，无条件地

\[
\limsup_{B\to\infty}\frac{S_+(G;B)}{\log B}
\ge c_{\rm sq}^2=136-96\sqrt2.
\tag{4.6}
\]

这是两种情形的合并：RH 下由 (4.5)；非 RH 时，单核定理使
`S_+(G;B)=O(log B)` 失败，所以相应非负比值的 limsup 为无穷。
因此正亏缺累计能量的目标应保留次多项式增长类，不能要求其统一趋零。

**定理。** 对真实普通素数与完整整数背景形成的 G，以下条件等价：

1. RH 成立。
2. 存在 N0，使所有整数 N>=N0 满足 `G(N)>=0`。
3. 存在 x0，使所有实 x>=x0 满足 `G(x)>=0`。
4. `sum_{N>=2}G(N)_-^2/N^2<infty`。

**证明。** (1) 推出 (3) 由 (4.2)；(3) 推出 (2)，(2) 推出 (4) 显然。
(4) 使负部累计平方能量有界，从而次多项式。第11轮单核定理的固定
负号方向推出 RH。该定理的依据是准确 Mellin 乘子

\[
K_{\rm M}(s)=\frac{2(2^s-1)(2^{s-1}-1)}{s(s-1)},
\]

它在 `1/2<Re s<1` 不为零；高次幂 Dirichlet 项在 `Re s>1/2` 全纯；
完整变换在实 `s>1/2` 无奇点。非负 Mellin 引理因此排除所有该半平面
中的非零 ζ 极点留数，不需要最右零点实部上确界被取得。证毕。

这把继续任务收束为同一非负核的**最终素数质量上界**：

\[
\sum_{p\ \mathrm{prime}}\Omega_N(p)\log p
\le\sum_n\Omega_N(n)\qquad(N\ge N_0).
\tag{4.4}
\]

它与原来的正亏缺增长目标通过 RH 具有已证明的等价关系；二者的
不等式方向不同，不能逐个窗口互相替换。本轮未无条件证明 (4.4)。

## 5. 平方根网格及随窗口匹配的真实道路

令 X=2^k，r=2^{floor(k/2)}，Pi_k 为 `[X,2X]` 的等距闭整数网格。
单核定理表明固定负号的节点预算 `A_Pi(G_-)=X^{o(1)}` 已等价于 RH。
因此，只要求**所有充分大的 k、所有该网格节点**满足 `G(N)>=0`，
也与 RH 等价。每窗约 sqrt X 个节点，此处不是只保留一个几何点。

若每窗取 B=8X 的有理厚度匹配族，定义真实三点量 `T_D`，并把已知
离散背景与高次幂加回：

\[
\widetilde G_D(N)=T_D(N)+Q_N-K_N=G(N)-e_N.
\]

当 `eta_B sqrt B->0` 时，上一稿 (8) 给节点误差预算趋零；逐点也有
`|e_N|/sqrt N<=2log2 eta_B sqrt{2X}->0`。

于是下面的最终符号条件亦与 RH 等价：

\[
\boxed{\widetilde G_{D^{(8X)}}(N)\ge0
\quad\text{对所有充分大的 dyadic }X\text{ 及其全部网格节点 }N.}\tag{5.1}
\]

正向使用 (4.2) 的严格正余量；反向从 `G(N)>=-|e_N|` 得节点负部预算
趋零，再用单核判据。原有 `m=ceil(0.7 log B)`、`theta=1/2` 家族满足
该匹配条件。这里只使用两侧误差的绝对半径，没有假设实际匹配误差同号。

## 6. 文献与证据范围

经典输入：素数定理、ζ 的解析延拓和函数方程、非负 Mellin 变换的
Landau 性质。主线精确核、单核统计、有限端点项以及本稿准确相位常数
在本项目中逐项推导。文献中已有多种加权 Chebyshev 最终符号判据，
不能据此把本稿的具体核、方向和常数直接归给既有定理；本稿亦不作
未经系统文献比较的首创声明。

- M. Suzuki, *On variants of Chebyshev’s conjecture*, Ramanujan J 68,95(2025),
  https://doi.org/10.1007/s11139-025-01238-9 ，§§2.1、2.4。
- NIST DLMF https://dlmf.nist.gov/27.12 ，式27.12.4、27.12.5 的素数定理；
  `theta(x)=pi(x)log x-int_2^x pi(t)/t dt` 通过分部求和给出所用的
  `theta(x)~x`。ζ 的约定参见 https://dlmf.nist.gov/25.2 。
- 同文更正 https://doi.org/10.1007/s11139-025-01289-y 已查阅；所用
  素数定理与非负 Mellin 引理不属列出的更正项。
- 第8轮 `return_energy/LOGARITHMIC_RETURN_ENERGY.md` 的完整展开、C_* 及
  实常数证书；第11轮 `laplace_deficit/ONE_HARMONIC_TRAPEZOID_AND_RH.md`。

这些是作者证明与作者复算；正式 Result 和独立 Review 状态另行据实记录。
