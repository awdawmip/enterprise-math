# 有限正平滑观察的融合定理：标签、相位、尾项与完整源支付

状态：第 13 轮作者解析证明；沿用 `EM-DIRECT-E7559A / TASK_RESEARCH`，不构成新的 formal Result 或独立 Review。本文使用同目录两篇分支证明，并把无限正平均的低观察数落实到有限盒原语。此前的真实无界帽亏缺和原道路骨架控制仍未解决。

前置：`smooth_sampling/POSITIVE_SMOOTHING_POLYLOG_SAMPLING.md`（简称 S）、`finite_smoothing/FINITE_BOX_KERNELS_AND_TAIL_COMPRESSION.md`（简称 F）。直接科学前置为第 12 轮 Source `11b17f47212ecdbc90b65e8951e4f15ff5c897d8`，完整依赖随归档保留。

## 1. 对象和结论

沿用普通素数定向亏缺

\[
G(x)=\sum_{n\ge1}\Omega_x(n)-\sum_{p\ \mathrm{prime}}\Omega_x(p)\log p,
\quad
\Omega_x(n)=
\begin{cases}
2-2x/n,&x<n\le2x,\\
4x/n-1,&2x<n<4x,\\
0,&\text{其他}.
\end{cases}
\]

第一项包括合数和全部整数。取独立均匀变量 \(V_j\in[0,1]\)，令

\[
r_j=1+\frac1{4j(j+1)},\quad h_j=\log r_j,\quad
U_J=\sum_{j=1}^Jh_jV_j,\quad U=\sum_{j\ge1}h_jV_j,
\]

\[
F_J(x)=\mathbb E G(xe^{U_J}),\qquad F(x)=\mathbb E G(xe^U).
\]

这是同一个固定无限平滑器 \(F\) 及其有限盒原语 \(F_J\)。由 Wallis 乘积，

\[
R_\infty=\prod_{j\ge1}r_j=4/\pi<4/3,
\quad S=\log(4/\pi)<1/4.
\]

**融合定理。** 对每个整数 \(k\ge4\)，令 \(X=2^k\)。可以有效生成一个有限列表

\[
\{(n_{ki},m_{ki\ell},w_{ki\ell}):
1\le i\le4k(k+1),\ 1\le\ell\le k+1\},
\]

其中 \(n_{ki},m_{ki\ell}\) 为整数，\(n_{ki}\in[X,2X]\)，\(w_{ki\ell}>0\) 为有理数且总和为 1。所需有限盒阶数为

\[
J_k=4(k+1),
\qquad
\boxed{N_k^{\rm finite}=4k(k+1)^2.}
\tag{1}
\]

每个原语 \(F_{J_k}(m_{ki\ell})\) 只使用不超过 \(11X\) 的完整整数与普通素数源。每个整数及权重分子、分母均有 \(O(k)\) 位表示。

定义两种分别成立的单侧根能量

\[
\boxed{
\mathcal B_{k,\pm}^2
=\sum_{i,\ell}w_{ki\ell}
\frac{F_{J_k}(m_{ki\ell})_\pm^2}{n_{ki}}.}
\tag{2}
\]

则对于任一固定符号，

\[
\boxed{\mathrm{RH}
\iff\sup_{k\ge4}\mathcal B_{k,\pm}<\infty
\iff\mathcal B_{k,\pm}=X^{o(1)}.}
\tag{3}
\]

这里的 \(X^{o(1)}\) 指对每个 \(\epsilon>0\) 都有 \(O_\epsilon(X^\epsilon)\) 的上界，允许该量为零。若 \(\Theta\) 为非平凡零点实部的上确界，则

\[
\boxed{
\limsup_{k\to\infty}
\frac{\log(1+\mathcal B_{k,+}^2)}{k\log2}
=\limsup_{k\to\infty}
\frac{\log(1+\mathcal B_{k,-}^2)}{k\log2}
=2\Theta-1.}
\tag{4}
\]

同一有限列表还有最终符号判据：

\[
\boxed{\mathrm{RH}
\iff\text{所有充分大的窗口内，全部 }F_{J_k}(m_{ki\ell})\ge0.}
\tag{5}
\]

这不是声称已经证明式 (3) 的任何一个无条件预算，也不把有限样本正性外推至所有窗口。新测试对象是正平滑后的有限盒观察；原 \(G\) 的旧同核采样定理保持自己的范围。

## 2. 外层求积与无限尾的正压缩

S §4 给出在 \([\log X,\log(2X)]\) 上的固定正 Gauss 网格：每段阶数 \(k\)，分段数 \(4(k+1)\)。设物理外中心为 \(x_{ki}\in(X,2X)\)，归一化权为 \(p_{ki}>0\)，\(\sum_i p_{ki}=1\)。对任意复参数紧集 \(K\)，

\[
\left|
\int_X^{2X}F(x)x^{-s-1}dx
-(\log2)\sum_i p_{ki}F(x_{ki})x_{ki}^{-s}
\right|
\le C_K(k+1)X^{3/8-\sigma},\quad\sigma=\Re s.
\tag{6}
\]

同一网格适用于所有 \(s\)，不依赖待检零点。

取 \(r=k+1,\ J=4r\)，令尾 \(V=U-U_J\) 的 \(r\) 点正 Gauss 规则为 \((\alpha_{k\ell},v_{k\ell})\)。它满足

\[
\alpha_{k\ell}>0,\quad\sum_\ell\alpha_{k\ell}=1,
\quad 0<v_{k\ell}<T_J:=\sum_{j>J}h_j\le\frac1{4(J+1)}.
\]

F §5 用完整高阶导数和尾中心矩证明

\[
\left|F(x)-\sum_{\ell=1}^r\alpha_{k\ell}
F_J(xe^{v_{k\ell}})\right|
\le\frac{L_0x}{27r^2}
\left(\frac{27r^3}{2J^3}\right)^r,
\quad L_0=24\log2(2+\log2).
\tag{7}
\]

因为 \(27/128<1/4\)，在 \(x\le2X\) 上

\[
\boxed{
\left|F(x)-\sum_\ell\alpha_{k\ell}F_J(xe^{v_{k\ell}})\right|
<\frac{L_0}{54(k+1)^2X}.}
\tag{8}
\]

所需尾原子数和盒层数均为对数阶。注意 (8) 是平均误差，不意味着各 \(F_J(xe^{v_\ell})\) 单独与 \(F(x)\) 有同样误差；下文从实际原语的有符号变换证明预算判据。

## 3. 真实中心、Mellin 标签和有理权分别支付

### 3.1 两种中心不混同

外层的 Mellin 标签是 \(x_{ki}\)，有限原语实际求值中心是

\[
y_{ki\ell}=x_{ki}e^{v_{k\ell}}.
\]

尾压缩替换后的正确项为

\[
F_J(y_{ki\ell})x_{ki}^{-s},
\]

而不是 \(F_J(y_{ki\ell})y_{ki\ell}^{-s}\)。后一个表达式会无故改变 Mellin 相位。

分别求外中心和物理中心的有理近似，绝对误差至多 \(1/4\)。外中心近似先夹入 \([X,2X]\)，再取最近整数；物理中心取最近整数后以下界 \(X\) 截断。得到

\[
n_{ki}\in[X,2X],\quad m_{ki\ell}\ge X,
\quad|n_{ki}-x_{ki}|\le3/4,
\quad|m_{ki\ell}-y_{ki\ell}|\le3/4.
\tag{9}
\]

半整数处使用固定的有理取整规则；不需要判定真实超越点处于半整数的哪侧。

原 \(G\) 在 \(0<x\le1/4\) 为零，结合全局 Lipschitz 界有 \(|G(x)|\le L_0x\)。正平均给出与 \(J\) 无关的 Lipschitz 界

\[
|F_J(a)-F_J(b)|\le L_0R_J|a-b|<\frac43L_0|a-b|,
\qquad |F_J(a)|\le\frac43L_0a.
\]

结合 \((x^{-s})'=-sx^{-s-1}\)，两次舍入在任意紧集上总计

\[
|F_J(m)n^{-s}-F_J(y)x^{-s}|\le C_KX^{-\sigma}.
\tag{10}
\]

正权总和为 1，因此加总不会再乘以节点数。

### 3.2 联合正权有理化

精确联合概率权为 \(b_{ki\ell}=p_{ki}\alpha_{k\ell}>0\)。令

\[
M_k=2^{8k+10},\quad N_k=4k(k+1)^2.
\]

取得每个 \(b\) 宽度至多 \(1/M_k\) 的有理包围，令 \(a=\lceil M_k b^+\rceil\ge1\)，再令 \(w=a/\sum a\)。则

\[
w_{ki\ell}>0,\quad\sum w_{ki\ell}=1,
\quad\sum|w_{ki\ell}-b_{ki\ell}|
\le\frac{4N_k}{M_k}\le X^{-4}.
\tag{11}
\]

最后一步例如由 \(k\le2^k,\ k+1\le2^k\) 推出。公分母不超过 \(M_k+2N_k\)，故权重均有 \(O(k)\) 位。由 \(|F_J(m)|=O(X)\)，权重改变的窗口变换费用为

\[
O_K(X^{-3-\sigma}).\tag{12}
\]

### 3.3 舍入后的完整源界

利用 \(v_{k\ell}\le T_J\)、\(R_Je^{T_J}=R_\infty\) 及 (9)，

\[
4R_Jm_{ki\ell}
\le8R_\infty X+4R_J
<\frac{32}3X+\frac{16}3
\le11X\qquad(X\ge16).
\tag{13}
\]

因此源上界 \(B=11X\) 包含全部有限原语，已支付相位平移和整数舍入的边界。每个原语仍是完整有限源求和，未丢弃合数背景。

## 4. 有效取得不等于低运行成本

这里给出的列表确实可用有限算法取得。先说明尾矩的有效性。对于 \(M'>J\)，用有限尾

\[
V_{J,M'}=\sum_{j=J+1}^{M'}h_jV_j
\]

逼近 \(V\)，有 \(0\le V-V_{J,M'}\le1/[4(M'+1)]\)。因为二者均在 \([0,T_J]\)，对 \(d\ge1\)

\[
|\mathbb EV^d-\mathbb EV_{J,M'}^d|
\le\frac{dT_J^{d-1}}{4(M'+1)}.
\tag{14}
\]

有限尾矩由有限个有理系数多项式、均匀矩 \(\mathbb EV_j^d=1/(d+1)\) 和可计算对数 \(h_j\) 组成。式 (14) 给出明确趋零余量。

尾分布的支撑不是有限集，因而有限 Hankel 矩阵严格正定。由逐渐收紧矩区间可最终验证所需主子式正性并求出首一正交多项式系数。其全部根简单、位于支撑内部，故用有理区间求根可最终隔离；Gauss 权严格正，也可有效包围。所有指定有限精度均会在有限步内取得。外层 Legendre 根和权同理可计算；乘法相位的指数也可在有理区间中计算到 (9) 所需精度。

这证明的是有效有限构造，没有给出尾矩截断长度、Hankel 条件数或区间求根次数的多对数上界。实际有限核的显式公式又含

\[
2^J=2^{4(k+1)}=16X^4
\]

个子集；每源为 \(3\cdot2^J\) 个截断多项式项。完整源仍延伸到 \(11X\)。因此式 (1) 只是标量观察原语数，不是素数取得数、内部算术操作数或端到端时间。

## 5. 全部误差合成后的 Mellin 恒等式

定义

\[
\mathscr D_{\rm fin}(s)
=(\log2)\sum_{k\ge4}\sum_{i,\ell}
w_{ki\ell}F_{J_k}(m_{ki\ell})n_{ki}^{-s}.
\tag{15}
\]

初始 \(\Re s>1\) 绝对收敛。各窗口差都是整函数，四类费用及总和的全纯域如下：

| 费用 | 每窗上界，\(s\) 在任意紧集内 | 总和全纯域 |
|---|---|---|
| 固定无限核的外 Gauss 求积 | \(O_K((k+1)X^{3/8-\sigma})\) | \(\Re s>3/8\) |
| 正尾 Gauss 替换 | \(O_K(X^{-1-\sigma})\) | \(\Re s>-1\) |
| 物理中心及 Mellin 标签舍入 | \(O_K(X^{-\sigma})\) | \(\Re s>0\) |
| 联合权有理化 | \(O_K(X^{-3-\sigma})\) | \(\Re s>-3\) |

因此，包含有限起始窗口在内，

\[
\boxed{
\mathscr D_{\rm fin}(s)
=P(s)K(s)\mathscr A(s)+H_{\rm fin}(s),
\quad H_{\rm fin}\text{ 在 }\Re s>3/8\text{ 全纯}.}
\tag{16}
\]

这里

\[
P(s)=\prod_{j\ge1}\frac{e^{sh_j}-1}{sh_j},\quad
K(s)=\frac{2(2^s-1)(2^{s-1}-1)}{s(s-1)},
\]

\[
\mathscr A(s)=\zeta(s)+\frac{\zeta'(s)}{\zeta(s)}
+\sum_p\sum_{a\ge2}\frac{\log p}{p^{as}}.
\]

S §2 已证明 \(P\) 在 \(\Re s>0\) 无零点；原 \(K\) 在任何 \(\Re\rho>1/2\) 的非平凡零点处也不为零。因此 \(\mathscr D_{\rm fin}\) 在每个这样的零点保留准确非零留数

\[
m_\rho P(\rho)K(\rho),\tag{17}
\]

且在每个实点 \(s>1/2\) 的邻域全纯。所有移动相位均已在 (9)–(16) 支付。

## 6. 实际有限原语的正锥预算和最终符号

以下使用原语各自的正负部，不能将其改成正尾平均后的正负部；正化和平均不交换。

对每窗 Cauchy–Schwarz 给出

\[
\sum_{i,\ell}w_{ki\ell}
F_{J_k}(m_{ki\ell})_\pm n_{ki}^{-\sigma}
\le\mathcal B_{k,\pm}
\left(\sum_{i,\ell}w_{ki\ell}n_{ki}^{1-2\sigma}\right)^{1/2}
\ll_\sigma\mathcal B_{k,\pm}X^{1/2-\sigma}.
\tag{18}
\]

若任意一侧 \(\mathcal B=X^{o(1)}\)，该侧非负原子 Dirichlet 变换在 \(\Re s>1/2\) 全纯。另一侧的收敛横坐标至多为 1。若它大于 \(1/2\)，由 (16) 的实轴全纯性及已控制的一侧，可在该收敛横坐标附近延拓；这与非负原子测度的 Landau 实轴奇性矛盾。故两侧都在 \(\Re s>1/2\) 全纯，(17) 排除该域中的零点，RH 成立。Landau 事实的正项 Taylor/Tonelli 证明见 S §6.2。

反之，RH 下 \(|G(z)|\le C\sqrt z\)，所以对所有 \(J\)

\[
|F_J(m)|\le C\sqrt m\,\mathbb Ee^{U_J/2}
\le C\sqrt{R_\infty m}.
\]

由 \(m/n\) 的一致有界性，(2) 立即给 \(\mathcal B_{k,\pm}=O(1)\)。这证明 (3)。

同理，前置的 \(G(z)=O(z^\Theta)\) 给出 (4) 的上界。若 \(\Theta>1/2\) 而某一侧平方预算指数小于 \(2\Theta-1\)，取介于其间的 \(e\ge0\)。式 (18) 使该侧变换在 \(\Re s>(1+e)/2\) 全纯；Landau 将此传到另一侧，(17) 遂排除全部实部大于 \((1+e)/2<\Theta\) 的零点，与上确界定义矛盾。若 \(\Theta=1/2\)，上界为零，\(\log(1+\mathcal B^2)\ge0\) 给下界。无需零点单重、频率线性独立或上确界被达到。

最后，前置的 RH 严格正裕量给 \(G(z)\ge(\delta_*/2)\sqrt z\) 对充分大的全部实数成立。任意 \(J\) 的正平均因而满足

\[
F_J(m)\ge(\delta_*/2)\sqrt m\ge(\delta_*/2)\sqrt X
\]

对充分大窗口一致成立。反向，若所有实际有限原语最终非负，则负侧预算最终为零；由 (3) 得 RH。这证明 (5)。

同一物理中心若重复，求值可复用；其外标签和正权仍应保留在观察记录中。只合并相同标签与中心的记录不会改变式 (2)、(15)。

## 7. 厚度匹配及认证误差返回

使用 F §6 明确定义的校正源观察

\[
G_D^\circ(x)=\sum_n\Omega_x(n)(1-D_n)
+\sum_{p,a\ge2}\Omega_x(p^a)\log p,
\quad F_{D,J}^\circ(x)=\mathbb E G_D^\circ(xe^{U_J}).
\]

令 \(B_k=11X\)，选择既有有理厚度族，使 \(\eta_{B_k}\sqrt{B_k}\to0\)。由完整背景上界和 (13)，各实际原语都有

\[
|F_{D,J}^\circ(m)-F_J(m)|
\le\eta_{B_k}(2R_Jm\log2+2)
\le C X\eta_{B_k}=o(\sqrt X).
\tag{19}
\]

其中 \(+2\) 是实中心完整整数背景费用，保留在公式内。

对于任意一批值 \(Z_{ki\ell}\)，若

\[
\max_{i,\ell}|Z_{ki\ell}-F_J(m_{ki\ell})|
\le\epsilon_k\sqrt X,
\]

则由正负部的 1-Lipschitz 性及加权范数三角不等式，

\[
|\mathcal B_{k,\pm}(Z)-\mathcal B_{k,\pm}(F_J)|\le\epsilon_k.
\tag{20}
\]

因此 (19) 下式 (3)、(4) 继续成立；最终全部非负亦仍等价 RH：正向由一致严格正裕量，反向由原负侧预算 \(o(1)\)。若每个值另外有宽度 \(o(\sqrt X)\) 的可靠包围区间，那么“全部节点最终得到严格正证书”也等价 RH；这里要求真实包含关系和统一误差支付，不能把区间中点符号当成证明。

匹配修正的窗口变换为 \(o(X^{1/2-\sigma})\)，仅需、也仅在此处保证 \(\Re s>1/2\) 上局部一致可求和；它没有被写入前面更强的 \(\Re s>3/8\) 结论。

上述观察包含明确的高次素数幂校正，仍不是原完整道路的点值。原道路前史、真实背景 \(\kappa\)、闭窗口端点和锚点，需依既有恒等式单独返回；本稿没有因此得到真实骨架的无界控制。

## 8. 本轮核验边界

本稿的无限窗结论由以上解析证明承担。配套 `certify_finite_return_parameters.py` 只对固定范围的精确有理常数、列表大小、联合权界、源上界和尾误差简化进行可复算检查；没有实际生成无限尾的 Gauss 节点，没有取得大窗素数源，也没有运行完整对数立方列表。

有限分支另有 28 个实际 \(F_J\) 严格区间与全部 1,864 个有效源脉冲核验证书。两种证据的范围在报告中分别列明。

经典正 Gauss 权、正交精确性和余项可参见 NIST DLMF §3.5(v)：<https://dlmf.nist.gov/3.5#v>；本稿使用的尾矩、实际相位、Mellin 标签和误差域由上述推导另外承担。
