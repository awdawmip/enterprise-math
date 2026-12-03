# 原四分之一次方网格的累计完整指数与稀疏检查点判据

日期：2026-12-03（UTC）。作者分支：exception_arithmetic。

本稿只使用原固定核 \(G=G_2\) 和第12轮已经证明的四分之一次方整数网格。完整整数背景、普通素数、原 \(1/n\) 权和真实端点均不改变。新输入是本轮 `spectral/GAUSSIAN_PACKETS_AND_FULL_CUMULATIVE_EXPONENTS.md` 的累计单侧能量完整极限；不引入一般 \(\alpha\) 网格所需的额外插值假设。

这是作者推导及定向核查稿，不是独立 Formal Review。没有新增素数源计算、实际 G 查询、零点查询或有限证书。

## 1. 结论与准确计数对象

写

\[
\Theta=\sup_\rho\Re\rho,\qquad \kappa=2\Theta-1\in[0,1].
\]

沿用固定网格

\[
X_k=2^k,\qquad r_k=2^{\lfloor3k/4\rfloor},\qquad
M_k=2^{\lceil k/4\rceil}=X_k/r_k,
\]

\[
x_{k,i}=X_k+i r_k\quad(0\le i\le M_k),\qquad k\ge1.
\tag{1.1}
\]

令 \(\phi_{k,i}\) 为该闭窗口上的准确线性帽函数，定义

\[
\mu_{k,i}=\sum_{n=X_k}^{2X_k}\frac{\phi_{k,i}(n)}{n^2},
\qquad
\mathcal A_{k,\pm}^2=\sum_i\mu_{k,i}G(x_{k,i})_\pm^2,
\]

\[
\mathcal T_\pm(K)=\sum_{k=1}^K\mathcal A_{k,\pm}^2.
\tag{1.2}
\]

**定理 1。** 对两个符号分别有

\[
\boxed{\lim_{K\to\infty}
\frac{\log(1+\mathcal T_\pm(K))}{K\log2}=\kappa.}
\tag{1.3}
\]

对固定 \(a<\Theta\)、\(c>0\)，累计深节点数定义为

\[
D^{(4)}_{a,\pm}(K;c)
=\sum_{k=1}^K\#\{0\le i\le M_k:\ \pm G(x_{k,i})>c x_{k,i}^a\}.
\tag{1.4}
\]

**定理 2。** 若非 RH，则

\[
\boxed{\lim_{K\to\infty}
\frac{\log(1+D^{(4)}_{a,\pm}(K;c))}{K\log2}=\frac14.}
\tag{1.5}
\]

将深条件改为 \(\pm G(x_{k,i})>0\)，记相应累计数为 \(D^{(4)}_\pm(K)\)，非 RH 时同样有完整指数 \(1/4\)。这里计的是**节点出现次数**：相邻闭窗口共有的端点按两次出现计入。每个实际整数至多因此重复一次，这不影响所声明的指数。

结合 RH 下原 G 最终严格正的前驱结果，得到

\[
\boxed{\lim_{K\to\infty}
\frac{\log(1+D^{(4)}_-(K))}{K\log2}
=\begin{cases}0,&\mathrm{RH},\\[1mm]1/4,&\neg\mathrm{RH}.
\end{cases}}
\tag{1.6}
\]

本稿结论都是累计量；没有将每个单独窗口的 limsup 结论提升成逐窗完整极限。

## 2. 已有单向插值不等式足够支付累计能量

第12轮 `continuous_sign/QUARTER_POWER_SINGLE_KERNEL_GRID.md` 的 (4.2)、(5.1) 已证

\[
\left(\sum_{n=X_k}^{2X_k}\frac{G(n)_\pm^2}{n^2}\right)^{1/2}
\le\mathcal A_{k,\pm}+\nu_{k,\pm},
\qquad
\nu_{k,\pm}^2\le
\frac{c_\pm(X_k)^2(r_k^4-1)}{30X_k^3}=O(k^2).
\tag{2.1}
\]

其中 \(c_-(X)=1+(3/2)\log(4X)\)、\(c_+(X)=1+2\log(4X)\)，且 \(r_k^4\le X_k^3\)。这些费用已经包含全部未采样整数；无需再假设反方向的插值比较。

令

\[
\mathcal E_\pm(K)=\sum_{k=1}^K\sum_{n=X_k}^{2X_k}\frac{G(n)_\pm^2}{n^2},
\quad B=2^K,
\quad S_\pm(Y)=\sum_{n\le Y}\frac{G(n)_\pm^2}{n^2}.
\]

这些闭窗口覆盖 \([2,2B]\)，仅相邻的二幂端点重复一次。因此

\[
S_\pm(2B)-S_\pm(1)\le\mathcal E_\pm(K)\le2S_\pm(2B).
\tag{2.2}
\]

新高斯定理给 \(S_\pm(Y)\) 的完整指数 \(\kappa\)，故非 RH 时 \(\mathcal E_\pm(K)\) 相对于 B 也有完整指数 \(\kappa>0\)。对 (2.1) 再用有限维 Minkowski 不等式，得到

\[
\sqrt{\mathcal E_\pm(K)}
\le\sqrt{\mathcal T_\pm(K)}+
\left(\sum_{k=1}^K\nu_{k,\pm}^2\right)^{1/2}
\le\sqrt{\mathcal T_\pm(K)}+O(K^{3/2}).
\tag{2.3}
\]

正幂能量超过这个多项式于 K 的根费用，所以 \(\mathcal T_\pm\) 的 liminf 指数至少为 \(\kappa\)。

上界不需要反向插值。帽函数组成单位分解，所以

\[
\sum_i\mu_{k,i}=\sum_{n=X_k}^{2X_k}\frac1{n^2}\le\frac2{X_k}.
\tag{2.4}
\]

本轮全局界 \(|G(x)|\le81x^\Theta\) 与 \(x_{k,i}\le2X_k\) 给

\[
\mathcal A_{k,\pm}^2\le 8\cdot81^2 X_k^\kappa.
\tag{2.5}
\]

当 \(\kappa>0\) 时求和为 \(O_\kappa(B^\kappa)\)；当 RH 成立、\(\kappa=0\) 时求和为 \(O(K)\)。由此得到定理 1 的两个方向及 RH 情形。

## 3. 深节点仍承载完整能量指数

非 RH 下固定 \(a<\Theta\)、\(c>0\)。把每个节点按 (1.4) 分为深层与浅层，并令 \(\mathcal T_{a,\pm}^{\rm deep}(K;c)\) 为仅在深节点求和的累计平方预算。

浅层满足 \(G(x_{k,i})_\pm\le c x_{k,i}^a\)，由 (2.4) 得每窗费用

\[
\sum_{i\ {\rm shallow}}\mu_{k,i}G(x_{k,i})_\pm^2
\le2c^2\max\{1,2^{2a}\}X_k^{2a-1}.
\]

累计浅层费用的指数至多 \(\max(0,2a-1)<\kappa\)；边界 \(a=1/2\) 只多出因子 K。因此定理 1 蕴含

\[
\lim_{K\to\infty}
\frac{\log(1+\mathcal T_{a,\pm}^{\rm deep}(K;c))}{K\log2}=\kappa.
\tag{3.1}
\]

下面把这个完整能量指数转为计数。准确帽权已有统一上界
\(\mu_{k,i}\le2X_k^{-5/4}\)，因而每个节点出现所能贡献的能量至多

\[
\mu_{k,i}G(x_{k,i})_\pm^2
\le C_1 X_k^{\kappa-1/4},\qquad C_1=8\cdot81^2.
\tag{3.2}
\]

不需要帽权的下界。

## 4. 两种权指数的计数转换

整个累计网格的节点出现总数满足

\[
\sum_{k=1}^K(M_k+1)
\le3\sum_{k=1}^K2^{k/4}
\le\frac{3}{1-2^{-1/4}}B^{1/4}<20B^{1/4}.
\tag{4.1}
\]

同时最后一个窗口已有至少 \(B^{1/4}\) 个节点出现。下面记所选深节点出现数为 D。

### 4.1 \(\kappa\ge1/4\)

此时 (3.2) 的尺度权非减，\(X_k\le B\)，所以

\[
\mathcal T_{a,\pm}^{\rm deep}(K;c)
\le C_1 B^{\kappa-1/4}D.
\tag{4.2}
\]

由 (3.1)，\(D\ge B^{1/4-o(1)}\)。配合 (4.1)，计数的完整指数为 \(1/4\)。\(\kappa=1/4\) 包含在此情形。

### 4.2 \(0<\kappa<1/4\)

此时不能把每节点的负幂尺度权粗暴放在最大端点 B。将所选节点出现按所属窗口尺度递增排列，记第 j 个出现的窗口尺度为 \(Y_j\)。截至尺度 \(Y_j\) 的全部节点出现数由 (4.1) 至多为 \(20Y_j^{1/4}\)，故

\[
j\le20Y_j^{1/4},\qquad Y_j\ge(j/20)^4.
\tag{4.3}
\]

由于 \(\kappa-1/4<0\)，(3.2) 的方向因此是

\[
\mathcal T_{a,\pm}^{\rm deep}(K;c)
\le C_1\sum_{j=1}^D Y_j^{\kappa-1/4}
\le C_1 20^{1-4\kappa}\sum_{j=1}^D j^{4\kappa-1}
\le\frac{C_1 20^{1-4\kappa}}{4\kappa}D^{4\kappa}.
\tag{4.4}
\]

最后一步对递减可积函数在 \([0,D]\) 上积分。用 (3.1) 取对数，得到
\(\liminf\log(1+D)/\log B\ge1/4\)；(4.1) 给反向上界。定理 2 证毕。

普通正、负节点计数分别不少于对应深节点数，也不超过全部节点数，所以非 RH 时同样具有完整指数 \(1/4\)。RH 下 G 最终具有严格平方根正余量，负节点只可能来自有限个早期窗口，故 \(D^{(4)}_-(K)\) 最终为常数。这证明 (1.6)。

## 5. 只在无界累计检查点要求固定幂次节省

**推论 3（原四分之一次方网格）。** 以下等价：

\[
\boxed{\mathrm{RH}
\iff
\exists\,0<\delta<\frac14\ \exists\,K_j\to\infty:
\quad D^{(4)}_-(K_j)\le2^{(1/4-\delta)K_j}.}
\tag{5.1}
\]

Kj 可以任意稀疏，无需对相邻检查点之比或之差作假设。固定的乘法常数也可以加入右端，不改变等价性。

证明：RH 时累计负节点数有界，取任何固定 \(0<\delta<1/4\)，不等式对全部充分大的 K 成立。非 RH 时 (1.6) 是完整极限，故对每个固定 \(\delta>0\)，所有充分大的 K 都有

\[
1+D^{(4)}_-(K)>2^{(1/4-\delta/2)K},
\]

最终严格大于任何固定常数乘 \(2^{(1/4-\delta)K}\)。所以不可能存在无界的合格检查点列。

这里“检查点稀疏”只放宽了验收量词：\(D^{(4)}_-(K_j)\) 仍计入第 1 至第 Kj 窗口的**全部**网格节点出现，不能把未检查窗口从累计对象中删除。

## 6. 全部整数上的同类累计检查点判据

令

\[
C_-(B)=\#\{1\le n\le B:G(n)<0\}.
\]

本轮高斯定理给非 RH 时
\(\lim\log(1+C_-(B))/\log B=1\)；RH 下前驱严格正余量使 \(C_-(B)\) 最终有界。因此同样有

\[
\boxed{\mathrm{RH}
\iff
\exists\,0<\delta<1\ \exists\,B_j\to\infty:
\quad C_-(B_j)\le B_j^{1-\delta}.}
\tag{6.1}
\]

这里可取 Bj 为整数，也可只取二幂整数；均没有检查点密度要求。证明与上一节完全相同，使用完整指数 1 而非前驱的上极限指数。

这些推论加强的是无界判据的量词。它们尚未给出实际普通素数在任一无界检查点列上满足所需幂次节省的证明，也没有提高原固定核已经认证的有限正性上端。

## 7. 依赖与本次工作范围

本稿读取的原四分之一次方网格前驱位于冻结包：

`previous/riemann_divisor_gram_critical_height_20261201/previous/riemann_density_tail_arbitrary_power_sampling_20261201/previous/riemann_finite_height_sign_exception_counts_20261130/continuous_sign/QUARTER_POWER_SINGLE_KERNEL_GRID.md`。

用到的仅是该稿第4–5节已证的单向闭整数能量比较及其 \(O(k)\) 根费用、准确帽权的单位分解、原核的全局增长界和 RH 下最终严格正性；新增完整累计极限来自本轮高斯稿。没有重放前驱程序，没有把本稿推广到尚未逐项支付观察误差的其他网格。

