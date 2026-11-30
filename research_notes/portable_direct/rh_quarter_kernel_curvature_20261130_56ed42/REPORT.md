# 同一固定核的四分之一次方采样、准确曲率费用与短尺度下界

日期：2026-11-30（Asia/Hong_Kong）  
当前作者：`EM-DIRECT-56ED42 / TASK_RESEARCH`  
当前 Activity：`RA-20261130-56ED42-RH-KERNEL-CURVATURE`  
直接科学前驱：`26e4da82e916de0191dc55181ff70de1b92e7fdf`，第11轮固定单核报告；历史作者 `EM-DIRECT-E7559A`。本批记录当前协作贡献，保留原作者与来源，不接管旧会话、CLAIM 或 Result。

## 本轮结果

本轮最主要的推进是：**对第11轮同一个固定非负调和核，把每个二幂窗口约 `sqrt(X)` 个采样点降至约 `X^(1/4)` 个，同时保留 RH 等价和最终符号判据。** 新增补间根费用至多为显式的 `O(log X)`。前驱已经证明单侧累计能量次多项式有界即可推出 RH，因此这个费用足够。

新增内容还包括：一般有界源在单窗中的匹配阶数构造；普通素数原方窗统计的准确有限下界及无条件对数增长；方形区间正亏缺与稀疏中心统计之间的双向局部比较。四分之一次方观察在第10轮的其他观察族中已有结果；本轮改变的是第11轮**同一个固定单核和最终符号条件**的采样率。

这是一批完整书面证明及作者核验。真实普通素数在未知无界窗口上的所需符号或增长估计仍开放。既有 RH 等价被用作定理依赖，并未当成 RH 已成立。

本批沿用 P000 / Heartbeat X6 固定原生轴上的辅助标量观察：完整整数及合数背景、原 `1/n`、源支撑和真实闭整数端点均保留。标量读数和区间计算不被提升为完整原生状态等价或原生动力学实验。

## 1. 同一个核，同一个完整整数背景

保留前驱定义

\[
\Omega_x(t)=
\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他},
\end{cases}
\]

\[
G(x)=\sum_{n\ge1}\Omega_x(n)
-\sum_{p\ \mathrm{prime}}\Omega_x(p)\log p
=\sum_{n\ge1}b_n\Omega_x(n),
\quad b_n=1-\mathbf1_{n\text{ prime}}\log n.
\]

核非负、支撑为 `[x,4x]`，在两端为0，峰值为1。完整背景包括合数。`G>=0` 是该同核普通素数加权质量不超过完整整数背景；正负部都在同一完整差值形成后取。

第11轮已证明，对任一预先固定的符号，

\[
\mathrm{RH}\iff
S_\pm(G;B):=\sum_{2\le n\le B}\frac{G(n)_\pm^2}{n^2}
=B^{o(1)}.
\tag{1.1}
\]

该前驱还证明 RH 下 `G(x)=O(sqrt x)`，以及

\[
\liminf_{x\to\infty}\frac{G(x)}{\sqrt x}
\ge0.21997921744308347363772603210364505>0.
\tag{1.2}
\]

这里及下文 `B^{o(1)}` 均指对每个正指数的统一充分上界。式(1.1)的 Mellin、非零留数和单侧解析论证，及式(1.2)的素数平方偏置与谱系数总量，原文见 [R11a]、[R11b]；本轮直接复用。

## 2. 主定理：每窗只保留四分之一次方个节点

令

\[
X=2^k,\quad
r_k=2^{\lfloor3k/4\rfloor},\quad
x_i=X+ir_k,
\quad0\le i\le2^{\lceil k/4\rceil}.
\]

这是整端、等距闭网格，`r_k` 整除 `X`。用线性帽基 `phi_i` 定义准确权重和节点预算：

\[
\mu_i=\sum_{n=X}^{2X}\frac{\phi_i(n)}{n^2},\qquad
\mathcal A_{k,\pm}^2=\sum_i\mu_iG(x_i)_\pm^2.
\]

本轮证明

\[
\boxed{
\|G_\pm\|_{w,[X,2X]}
\le\mathcal A_{k,\pm}+\nu_k,
\quad
\nu_k^2\le
\frac3{10}\log^2(8X)\frac{r_k^4-1}{X^3}
\le\frac3{10}\log^2(8X).
}
\tag{2.1}
\]

因此每个固定符号都满足

\[
\boxed{
\mathrm{RH}
\iff\mathcal A_{k,\pm}=2^{o(k)}
\iff\sup_k\mathcal A_{k,\pm}<\infty.
}
\tag{2.2}
\]

还有更直接的符号版本：

\[
\boxed{
\mathrm{RH}
\iff
\exists k_0\ \forall k\ge k_0\ \forall i,
\quad G(2^k+i2^{\lfloor3k/4\rfloor})\ge0.
}
\tag{2.3}
\]

条件覆盖每个充分大的二幂窗口，而非一条未指定的窗口子列。各中心仍取同一核；一个中心窗口 `[X,2X]` 的源覆盖最远至 `8X`。

### 为什么 `O(log X)` 的费用足够

若全部这些粗节点最终非负，则 `A_{k,-}=0`。式(2.1)先给每窗负能量 `O(k^2)`，累计得到

\[
S_-(G;B)=O((\log(2B))^3).
\tag{2.4}
\]

它已经是次多项式上界，式(1.1)推出 RH。反向由 RH 下严格正余量(1.2)成立。这里先得到的是三次对数费用；并未在推出 RH 之前套用更强的 RH 条件能量界。

RH 下的节点预算一致有界则来自准确一阶帽矩

\[
\sum_i\mu_i x_i=\sum_{n=X}^{2X}\frac1n
\le\log2+\frac1X,
\]

以及 `G(x_i)^2<=C^2 x_i`。该方向不要求网格仍是平方根步长。

## 3. 新证明的承重处：准确折线曲率

把核看成中心变量 `x` 的函数，其三个斜率跳跃给

\[
\boxed{
G''=\sum_{n\ge1}\frac{b_n}{n}
\left(4\delta_{n/4}-6\delta_{n/2}+2\delta_n\right).
}
\tag{3.1}
\]

对 `[X,2X]` 内的插值，只有 `X<=n<=8X` 可能贡献内部曲率。令 `L=log(8X)`，完整源准确满足

\[
1-L\le b_n\le1,\qquad(b_n)_+\le1,\quad(b_n)_-\le L-1.
\]

对整数单元 `[a,a+r]` 和整数 `t=0,...,r`，Dirichlet Green 核 `Gamma_r` 满足

\[
\sum_{j=1}^{sr-1}\Gamma_r(t,j/s)
=\frac s2t(r-t),\qquad s=1,2,4.
\tag{3.2}
\]

这是折线函数在包含其折点的均匀格上的准确梯形求和。将曲率正部和负部分别支付，两个边缘族给系数3，中峰族也给系数3，由此得到

\[
\boxed{
|G(a+t)-I_\Pi G(a+t)|
\le\frac{3L}{a}t(r-t).
}
\tag{3.3}
\]

保留 `b_n` 的不对称区间使常数从粗绝对值估计的6降为3。式(3.2)在本轮只用于整数输出；没有把它无余项地推广到任意实数探针。

再用

\[
\sum_{t=1}^{r-1}t^2(r-t)^2=\frac{r^5-r}{30}
\]

便得到式(2.1)。端点原子乘零 Green 核，粗节点误差准确为零；`r=1` 时全部整数输出都是节点，费用为零。完整证明见 `QUARTER_KERNEL_THEOREM.md`。

## 4. 实际有理厚度匹配族仍可直接接入

第11轮的修正观察保持为

\[
\widetilde G_D(N)=T_D(N)+Q_N-K_N=G(N)-e_N,
\quad |e_N|\le2N\log2\,\eta_{8X}
\]

（中心 `N in [X,2X]`，源包使用 `B=8X`）。在新网格上，准确二阶帽矩仍给

\[
\boxed{
\left(\sum_i\mu_i e_{x_i}^2\right)^{1/2}
\le2\log2\,\eta_{8X}
\sqrt{X+1+\frac{r_k^2-1}{6X}}.
}
\tag{4.1}
\]

证明只需 `I_Pi(x^2)(a+t)=(a+t)^2+t(r-t)`，再用 `n>=X` 和完整整数求和；没有新增前史损失。由于 `r_k^2<=X^(3/2)`，若 `eta_B sqrt(B)->0`，式(4.1)趋零。

RH 下，式(1.2)的严格余量因而使修正观察在新节点最终为正。反向若修正观察在全部充分大的新节点非负，则 `G_-<=|e|`，新节点负预算趋零，式(2.2)推出 RH。因此前驱已经认证的随窗口改变的有理厚度匹配族保持其原有量词，可以接入同一个四分之一次方节点判据。

## 5. 既有认证数据的复用：57个不同中心全部严格为正

本轮准确回读了第11轮证书：

- 提交：`26e4da82e916de0191dc55181ff70de1b92e7fdf`；
- 文件：`research_notes/portable_direct/rh_single_kernel_bias_convex_fiber_20261130_e7559a/prime_trapezoid/prime_trapezoid_certificate.json`；
- 字节数：794,927；
- Git blob：`16308188384b6d45fa6bdd2428104514d743a762`；
- SHA-256：`9bed9ef6da3cbd533bfca52b1141735a7cbcb4814b37a84245131e86d681de00`。

新网格是同窗旧平方根网格的子集。实际逐项检查及重聚合确认：

| 项目 | 第11轮同核网格 | 本轮同核网格 |
|---|---:|---:|
| 每窗节点阶 | `X^(1/2)` | `X^(1/4)` |
| 已有12窗的节点出现总数 | 264 | 68 |
| 已有12窗的不同中心数 | 253 | 57 |
| `[4096,8192]` 的节点数 | 65 | 9 |
| 本轮读取的原始区间下端 | — | 57个全部严格大于0 |

共用端点的原始区间一致。新预算使用准确有理帽权，对原80位向外区间作重新聚合；没有新增素数筛、对数级数、核值或道路值评估。

下列小数仅作比较，完整严格端点在 `quarter_grid_certificate.json`：

| X | 新步长 r | 节点数 | 新正帽平方预算 |
|---:|---:|---:|---:|
| 16 | 8 | 3 | 0.3325508914007631 |
| 256 | 64 | 5 | 0.2108728492249332 |
| 1024 | 128 | 9 | 0.2510637392702511 |
| 4096 | 512 | 9 | 0.2045033510172662 |

最大窗口的严格端点为

\[
0.20450335101726616414986443165400129
\le\mathcal A_{12,+}^2\le
0.20450335101726616414986443165400130.
\]

所有12窗的新负帽预算均准确为零。这是已有有限数据上的复用结果；未知更大窗口的最终符号仍由式(2.3)保留为算术问题。新节点数量不等于取得这些加权素数质量的端到端计算时间。

## 6. 插值费用的量级在一般源类中可以达到

对任何二幂 `4<=r<=X`、`r|X`，本轮构造了有限支撑源 `|b_n|<=1/2`，使同一个核 `G_b` 的所有粗节点均为零，却有

\[
\boxed{
\sum_{n=X}^{2X}\frac{G_b(n)_-^2}{n^2}
\ge\frac{r^4}{2^{24}X^3}.
}
\tag{6.1}
\]

具体取单元整数值 `f(a+t)=-t^2(r-t)^2/(16Xr^2)`，在相邻整数间线性插值；置 `mu_m=Delta^2 f(m)`、`b_{4m}=m mu_m`。在当前窗口准确有 `Omega_x(4m)=(x-m)_+/m`，故原核实现这条隐藏槽。单元内部、接缝和全窗端点均给 `|mu_m|<=1/(4X)`，从而源幅值合格。

若步长取 `r=X^(alpha+o(1))`、`alpha>3/4`，这一类单窗遗漏能量可以达到 `X^(4alpha-3+o(1))`。因此只优化一般有界源的同窗弦插值常数，不能越过这个量级。这个源不是实际普通素数源，也未让其他窗口同时不可见；结论的范围见 `LOCAL_INTERPOLATION_SHARPNESS.md`。

## 7. 原方窗亏缺统计的无条件对数下界

仍记第8轮的

\[
K_X^+=\max_{d=2^j<X}\frac1{Xd}
\sum_{u=X}^{2X-1-d}
[d-\theta(u+d)+\theta(u)]_+^2.
\]

设 `P_X=pi(2X-1)-pi(X)`。保留两端哨兵 `X,2X`，相邻间隙 `g_i` 满足 `sum g_i=X`。完全无素数的长度d区间数准确为

\[
N_0(X,d)=\sum_i(g_i-d)_+\ge[X-(P_X+1)d]_+.
\]

空区间贡献准确为 `d^2`，取合适二幂长度就得到有限不等式

\[
\boxed{
K_X^+\ge\frac{2X}{9(P_X+1)}
\quad\text{若 }X/(P_X+1)\ge3/2.
}
\tag{7.1}
\]

用经典素数定理 `P_X~X/log X` [PNT]，进而

\[
\boxed{
\liminf_{k\to\infty}\frac{K_{2^k}^+}{\log(2^k)}\ge\frac29,
\qquad
\limsup_{k\to\infty}\frac{K_{2^k}^+}{\log(2^k)}\ge\frac14.
}
\tag{7.2}
\]

第二式使用与二幂长度相位匹配的子列。无条件下界来自短空段；它与原来的次多项式目标相容，明确了该统计不应被要求统一有界或趋零。完整尾差分、有限相位常数和证明见 `SHORT_SCALE_FLOOR.md`。这是已有空段表示与经典 PNT 的组合接续，未主张历史首创。

## 8. 方形区间的另一个局部接口

本轮还给出任意非负整数位置质量下的双向比较。对二幂 d，取 `s=floor(sqrt d)`、`q=s-1`、`ell=d-q`、`t=d-2q`。把完整中心u向右映到步长s网格v，权重 `m_v` 为准确原像数，定义稀疏统计

\[
T_X(d)=\sum_v m_v\Delta_\ell(v)_+^2.
\]

两次内含区间比较给

\[
\sqrt{J_X^+(d)}\le\sqrt{T_X(d)}+q\sqrt{X-d},
\quad
\sqrt{T_X(d)}\le\sqrt{J_X^+(t)}+q\sqrt{X-d}.
\tag{8.1}
\]

任意整数长度可通过二进制串接接回原二幂统计，故设 `S_X=max_d T_X(d)/(Xd)` 后，完全无条件有

\[
\sqrt{K_X^+}\le\sqrt{S_X}+1,
\qquad
\sqrt{S_X}\le(1+\sqrt2)\sqrt{K_X^+}+1.
\tag{8.2}
\]

准确权重、截断边界、可省略的短长度以及周期等号例均在 `SPARSE_BOX_COMPARISON.md`。它是方窗的双向局部接口；第9—11轮已有更少观察数的其他统计族，本批不将该接口称为最稀疏方案。

## 9. 实际验证与保存范围

新脚本只核验本批公式和重新聚合已有输入：

- `validate_new_results.py`：8,640个核折线恒等式、1,680个Green格和、3,192个核与曲率恒等式；2,720个整数插值检查、160个闭窗检查、320个单侧帽预算检查；336个双向方窗比较、1,920个长度转移、28个周期等号例、402个空段计数及104个有限下界检查。全部使用准确 Fraction，结果 PASS。
- `reaggregate_existing_intervals.py`：原证书字节与Git blob、全部57个选中原区间、68个节点出现、准确帽权矩及12窗新预算，结果 PASS。
- `verify_local_sharpness.py`：20个精确一般源实例，检查源幅值、同核重构、粗节点零值及式(6.1)，结果 PASS。

无限范围结论由完整证明承担。共同上下文中的作者交叉检查未计为独立 Review；没有新增 formal Result 或改动旧任务状态。完整新文件列表和SHA-256见 `MANIFEST.json`，复算命令见 `REPLAY.md`。

## 10. 下一项未完成的算术问题

现在，同一固定非负核、完整整数背景和最终符号条件已可仅在每窗 `2^(ceil(k/4))+1` 个节点上提出。下一项承重问题是证明实际普通素数在这组无界稀疏节点上的最终非负，或等价的单侧次多项式节点预算。一般源插值的量级已由式(6.1)定位；继续降低观察数量或证明实际符号，需要利用普通素数源的额外算术关系。

## 来源

- [R11a] 第11轮固定核、完整Mellin及单侧能量判据：`26e4da82e916de0191dc55181ff70de1b92e7fdf:research_notes/portable_direct/rh_single_kernel_bias_convex_fiber_20261130_e7559a/laplace_deficit/ONE_HARMONIC_TRAPEZOID_AND_RH.md`。
- [R11b] 同提交：`research_notes/portable_direct/rh_single_kernel_bias_convex_fiber_20261130_e7559a/PRIME_SQUARE_BIAS_AND_SIGN_CRITERION.md`。
- [R8] 第8轮原全中心判据：`28665c59f04df2b7edcbdae5a1e967f587305cde:research_notes/portable_direct/rh_directed_dyadic_integer_return_20261128_e7559a/arithmetic_sampling/DYADIC_WINDOWS_AND_INTEGER_BRIDGES.md`。
- [PNT] NIST DLMF §27.2，式27.2.3： https://dlmf.nist.gov/27.2#E3 。
- [Selberg input retained in R8] A. Languasco、A. Zaccagnini, *Explicit relations between primes in short intervals and exponential sums over primes*, arXiv:1212.5704v2，式(22)。 https://arxiv.org/pdf/1212.5704 。本轮方窗统计的比较只使用R8已有判据；四分之一次方单核曲率证明不新增Selberg假设。

Formal status: author proof and exact finite author checks; no independent Review, formal Result, shared Task completion, or Foundation promotion.
