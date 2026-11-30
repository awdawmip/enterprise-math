# 单一调和梯形亏缺：完整 Mellin 判据与稀疏整数采样

日期：2026-11-30（Asia/Hong_Kong）。第 11 轮作者研究分支；沿用
EM-DIRECT-E7559A / TASK_RESEARCH 和前驱 Source
`8fc84f24d5fd8a39e53cf62abaeca4ff4d40bf12`。

本稿保持 P000 / Heartbeat X6 固定轴辅助标量观察的范围。所有背景和均遍历
全部整数；普通素数亏缺的约化仅针对本稿明确的线性观察。当前证明没有把
这种标量观察提升为完整原生状态等价。

## 1. 新观察：同一形状同时覆盖两个相邻倍乘块

对实数 `t>0` 定义完整整数累计场

\[
F_\theta(t)=\lfloor t\rfloor-\theta(t),\qquad
\theta(t)=\sum_{p\le t}\log p.
\]

令

\[
A(x)=2x\int_x^{2x}\frac{F_\theta(t)}{t^2}\,dt,
\qquad G(x)=A(2x)-A(x),\qquad x>0. \tag{1.1}
\]

当 `x=N` 为正整数时，单位区间上 `F_theta(t)=n-theta(n)`，故准确有

\[
A(N)=2N\sum_{n=N}^{2N-1}\frac{n-\theta(n)}{n(n+1)}
=H[N,2N), \tag{1.2}
\]

这里 H 正是第 10 轮的调和均值。对任意实 `x>0` 设

\[
\Omega_x(m)=
\begin{cases}
0,&m\le x,\\
2-2x/m,&x<m\le2x,\\
4x/m-1,&2x<m<4x,\\
0,&m\ge4x.
\end{cases} \tag{1.3}
\]

边界 `m=2x` 的两式都等于 1，另外两个边界等于 0。每项保留原来的
`1/m`，并且 `0<=Omega<=1`。交换有限和，或直接计算两个概率尾之差，得

\[
\boxed{G(x)=\sum_{m\ge1}\Omega_x(m)
-\sum_{p\ {\rm prime}}\Omega_x(p)\log p.} \tag{1.4}
\]

这是一个固定形状的非负调和梯形，支撑恰为 `[x,4x]`。旧前史在这一
局部观察中代数相消。正部在整个背景—素数差取得后才取。

对整数 N，完整背景还可准确写成

\[
Z(N):=\sum_m\Omega_N(m)
=2N\bigl(2H_{4N}^{\rm harm}-3H_{2N}^{\rm harm}
+H_N^{\rm harm}\bigr). \tag{1.5}
\]

因此一个 G 值可以从两个调和块均值取得，也可以直接从包内全部整数及
普通素数的加权质量取得；两条路径相等。取得所需源前缀最远到 `4N`。

## 2. 正确的 Mellin 乘子及全部极点

记普通素数幂补项

\[
P_{\rm pp}(s)=\sum_p\sum_{j\ge2}\frac{\log p}{p^{js}}.
\tag{2.1}
\]

它在 `Re s>1/2` 绝对收敛并全纯。因为对紧子半平面 `Re s>=sigma>1/2`，
其绝对值被
`(1-2^{-sigma})^{-1} sum_{n>=2}(log n)n^{-2sigma}` 控制。

在 `Re s>1`，完整源 Dirichlet 级数是

\[
D(s)=\sum_{m\ge1}
\frac{1-\mathbf1_{m\ {\rm prime}}\log m}{m^s}
=\zeta(s)+\frac{\zeta'(s)}{\zeta(s)}+P_{\rm pp}(s).
\tag{2.2}
\]

这里第一项 `zeta(s)` 保存完整整数背景；不能删成只有素数项的表达。
对每个固定 m，把 (1.3) 视为 x 的函数：它在 `[m/4,m/2]` 上等于
`4x/m-1`，在 `[m/2,m]` 上等于 `2-2x/m`，区间外为零。直接积分给

\[
\int_0^\infty\Omega_x(m)x^{-s-1}\,dx=m^{-s}K(s),
\]

\[
\boxed{K(s)=
\frac{2(2^s-1)(2^{s-1}-1)}{s(s-1)}.} \tag{2.3}
\]

`s=0,1` 是可去点，值分别为 `log 2`、`2 log 2`。由绝对收敛交换积分
与源和，

\[
\boxed{\int_0^\infty G(x)x^{-s-1}\,dx=K(s)D(s),
\qquad\Re s>1.} \tag{2.4}
\]

`G(x)=0` 对 `0<x<=1/4` 成立。因此减去 `[1/4,1]` 上的有限积分，
得到从 1 开始的 Mellin 变换

\[
\widehat G(s)=K(s)D(s)-E(s),
\quad E(s)=\int_{1/4}^1G(x)x^{-s-1}\,dx, \tag{2.5}
\]

其中 E 为整函数。

乘子的非可去零点仅在 `Re s=0` 或 `Re s=1`。特别地，

\[
K(\rho)\ne0\quad\text{若 }1/2<\Re\rho<1. \tag{2.6}
\]

对重数 `m_rho` 的非平凡零点 rho，(2.5) 的留数准确为

\[
\boxed{\operatorname*{Res}_{s=\rho}\widehat G(s)
=m_\rho K(\rho)\ne0.} \tag{2.7}
\]

在每个实 `s>1/2`，右侧则局部全纯：`s=1` 处 zeta 与 zeta'/zeta 的
主部相消，实区间 `(0,1)` 的 zeta 无零点，P_pp 全纯。这里没有假设
最右零点实部被取得，也没有使用零点简单性或频率独立性。

## 3. 整数到连续观察的显式支付

先给完全初等的统一界。对整数 n，`(n,2n]` 内的每个素数整除
`binom(2n,n)`，所以

\[
\theta(2n)-\theta(n)\le2n\log2.
\]

在二幂端点求和，再以不超过两倍的二幂端点覆盖 t，得到

\[
\theta(t)\le C_\theta t,\qquad C_\theta=4\log2,
\qquad t\ge1. \tag{3.1}
\]

对 `0<t<1` 同样有 `F_theta(t)=0`。故所有 `t>0` 满足
`|F_theta(t)|<=C_theta t`。从 (1.1)，A 局部绝对连续，几乎处处有

\[
A'(x)=A(x)/x+\{F_\theta(2x)-2F_\theta(x)\}/x.
\]

同时 `|A(x)|<=2 C_theta x log2`。因此 G 在整个正半轴 Lipschitz，

\[
\boxed{|G(y)-G(x)|\le L_0|y-x|,
\qquad L_0=24\log2\,(2+\log2).} \tag{3.2}
\]

常数只用于统一充分界；有限实例可以用同一已知源的准确折线斜率代替。

定义一个预先固定符号的闭整数前缀平方能量

\[
S_\pm(G;B)=\sum_{1\le n\le B}\frac{G(n)_\pm^2}{n^2}.
\tag{3.3}
\]

单位区间上 `G(x)_+<=G(n)_++L_0`；负侧相同。对 `T>=1`，得显式充分界

\[
\int_1^T\frac{G(x)_\pm^2}{x^2}\,dx
\le2S_\pm(G;\lceil T\rceil)+4L_0^2. \tag{3.4}
\]

这里用了 `sum n^{-2}<=2`，末端整数包含在闭前缀内。

## 4. 单一局部亏缺的单侧 RH 等价条件

**定理 1。** 对一个预先固定的符号 `+` 或 `−`，分别有

\[
\boxed{\begin{aligned}
\mathrm{RH}
&\iff S_\pm(G;B)=O(\log(2B))\\
&\iff \forall\varepsilon>0,\quad
S_\pm(G;B)\ll_\varepsilon B^\varepsilon.
\end{aligned}} \tag{4.1}
\]

### 4.1 次多项式单侧能量推出 RH

先取正侧。由 (3.4)，对任意 `sigma>1/2` 选择
`0<epsilon<2sigma-1`，在每个二幂块应用 Cauchy–Schwarz，得到

\[
\int_X^{2X}G(x)_+x^{-\sigma-1}\,dx
\ll X^{1/2-\sigma+\varepsilon/2}.
\]

二幂求和使非负 Mellin `P(s)=int_1^infty G(x)_+ x^{-s-1}dx` 在
`Re s>1/2` 绝对收敛、全纯。由 `G(x)=O(x)`，负部 Mellin N 至少在
`Re s>1` 收敛。在那里 `N=P-KD+E`。

使用前驱已证明的非负 Mellin Landau 引理：有限收敛横坐标是非负 Mellin
的实奇点。若 N 的收敛横坐标大于 1/2，(2.5) 在该实点局部全纯，P 也
全纯，便使 N 在其收敛横坐标解析，矛盾。所以 N 也在 `Re s>1/2` 全纯。
于是 (2.5) 在该半平面没有极点，与 (2.7) 排除所有 `Re rho>1/2`。
由标准零点反射对称，RH 成立。负侧交换 P、N，证明相同。

### 4.2 RH 推出对数能量

用第 10 轮准确的有限道路尾恒等式，在整数 N 定义

\[
R_N=N(H_N^{\rm harm}-\log N-\gamma),\qquad0<R_N<1/2.
\]

若 `A_psi(N)` 表示把 F_theta 换为 `n-psi(n)` 的同一均值，则

\[
A_\psi(N)=2q^*(N)-q^*(2N)-2R_N+R_{2N}.
\]

从而

\[
\boxed{G(N)=3q^*(2N)-q^*(4N)-2q^*(N)
+2R_N-3R_{2N}+R_{4N}+G_{\rm pp}(N),} \tag{4.2}
\]

这里 `G_pp=A_pp(2N)-A_pp(N)>=0`，A_pp 是非减函数
`psi(t)-theta(t)` 的同一概率均值。两个有序不交块的概率均值差非负。

高次幂项具有初等平方根界。由 (3.1)，

\[
\psi(t)-\theta(t)
\le C_\theta\sqrt t+C_\theta t^{1/3}\log_2t
\le C_{\rm pp}\sqrt t,
\quad C_{\rm pp}=4\log2+24/e. \tag{4.3}
\]

第二步使用 `(log t)t^{-1/6}<=6/e`；`1<=t<2` 左侧为零。因此

\[
0\le G_{\rm pp}(N)\le4C_{\rm pp}(\sqrt2-1)\sqrt N.
\tag{4.4}
\]

RH 下，前驱绝对收敛规范零点展开给 `q*(y)=O(sqrt y)`。代入 (4.2)，
得到 `G(N)=O(sqrt N)`，故两个符号各有 `S_\pm=O(log(2B))`。
这也完成 (4.1) 的其余方向。

## 5. 一种固定核的稀疏闭整数采样

取 `X=2^k`、`r=2^{floor(k/2)}`、`M=X/r`，闭节点
`x_i=X+ir (0<=i<=M)`。记通常线性帽基为 phi_i，准确权重为

\[
\mu_i=\sum_{n=X}^{2X}\frac{\phi_i(n)}{n^2},
\qquad
\mathcal A_{k,\pm}^2=\sum_{i=0}^M\mu_iG(x_i)_\pm^2.
\tag{5.1}
\]

完整闭窗口包含两端。Jensen 给
`||(I_Pi G)_pm||_w<=A_k,pm`。对一个间隙 `[a,a+r]`，(3.2) 给

\[
|G(a+t)-I_\Pi G(a+t)|
\le\frac{2L_0}{r}t(r-t),\qquad0\le t\le r. \tag{5.2}
\]

令 nu_k 为右侧在全部闭整数点上的准确加权二范数。由于
`sum_{t=1}^{r-1} t²(r-t)²=(r⁵-r)/30`，

\[
\boxed{\begin{aligned}
\|G_\pm\|_{w,[X,2X]}
&\le\mathcal A_{k,\pm}+\nu_k,\\
\nu_k^2
&\le\frac{2L_0^2}{15X}(r^2-r^{-2})
\le\frac{2L_0^2}{15}.
\end{aligned}} \tag{5.3}
\]

`r=1` 时余量准确为零。

**定理 2。** 对任一固定符号，

\[
\boxed{\mathrm{RH}
\iff\mathcal A_{k,\pm}=2^{o(k)}
\iff\sup_k\mathcal A_{k,\pm}<\infty.} \tag{5.4}
\]

次多项式方向由 (5.3) 在所有二幂窗求和，再用定理 1。RH 方向使用
`G(x_i)^2<=C²x_i` 及准确一阶帽矩

\[
\sum_i\mu_i x_i=\sum_{n=X}^{2X}\frac1n=O(1).
\]

这一输入使用每窗 `M+1=2^{ceil(k/2)}+1` 个同形状、局部的普通素数亏缺。
它把窗口内部统计与跨窗桥合并成一种观察；观察数量较第 10 轮四分之一次方
均值族更大。对所有这些 N 的核值或均值的取得仍要支付源聚合成本。
闭窗 `[X,2X]` 的全部 G 需要的最远源位置为 `8X`；在固定已知前缀 B 下，
本定理的整窗数值应用只覆盖 `8X<=B` 的窗口。

## 6. 结论、未决条件与复算范围

新增的是一个固定非负调和核的单侧完整算术判据。其 Mellin 乘子准确保留
每个右半临界面零点留数，完整整数背景及高次素数幂分别出现在 (2.2)。
因而该判据无需把 q* 的真实锚点列为独立假设。仍待证明的是它的真实普通
素数亏缺在无界窗口上的所需统一单侧控制。同轮统筹稿
`PRIME_SQUARE_BIAS_AND_SIGN_CRITERION.md` 进一步保留普通素数与素数幂的
差别，将负侧条件强化为最终符号判据；其严格正偏置与常数由该稿承担。

`verify_one_trapezoid.py` 只用 Fraction 做新的有限代数核验：连续有理 x
及整数 N 的完整背景和源脉冲、分段核的 Mellin 整数值、调和均值差恒等式、
概率均值、稀疏帽矩和 Lipschitz 插值支付。解析定理由上述证明承担，有限
核验不代替无界结论。实际素数的新增区间计算由本轮统筹单独记录。

依赖：第 8 轮 `return_energy/LOGARITHMIC_RETURN_ENERGY.md` 的绝对零点
展开与非负 Mellin Landau 引理；第 10 轮
`anchor_bridge/HARMONIC_MEANS_WITH_COHERENT_BRIDGES.md` 的有限道路恒等式。
当前稿为作者推导及作者复算，不是独立 Review 或形式证明器结果。
