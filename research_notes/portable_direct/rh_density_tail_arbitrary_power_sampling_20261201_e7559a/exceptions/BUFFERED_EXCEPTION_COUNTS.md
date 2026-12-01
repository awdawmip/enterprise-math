# 带负阈值的异常计数：允许次多项式的归一化误差

日期：2026-12-01。作者附录，沿用原核、前驱谱指数及父分支的实际采样定理。

## 1. 明确的通用输入

设 \(X=2^k\)，\(x_{k,i}\in[X,2X]\) 是一组已由实际采样定理认证的节点，
正权 \(\mu_{k,i}\) 满足

\[
\sum_i\mu_{k,i}\ll X^{-1},\qquad
\max_i\mu_{k,i}\ll X^{-1-\alpha},\qquad
\#\{i\}\ll X^\alpha,
\tag{1}
\]

其中 \(\alpha>0\) 固定。还要求对应原核负侧节点能量
\(A_{k,-}^2=\sum_i\mu_{k,i}G(x_{k,i})_-^2\) 已具有准确指数

\[
\limsup_k\frac{\log(1+A_{k,-}^2)}{\log X}=\kappa=2\Theta-1.
\tag{2}
\]

第12轮的四分之一次方网格满足这些输入，\(\alpha=1/4\)。本轮
`../sampling/ORIGINAL_KERNEL_ARBITRARY_POWER_SAMPLING.md` 又对每个预先固定
\(0<\alpha\le1\) 的原核网格 \(M_k=2^{\lceil\alpha k\rceil}\) 证明了
(1)(2)，其中 \(\mu_i\le2/(M_kX)\)。本附录因此适用于该任意固定幂次
网格；没有由节点数独自推出采样正确性。权重若仅有 \(X^{o(1)}\) 因子，
下面的指数证明原样成立。

## 2. 大负例已经足够

给定 \(L_k\ge1\)，且 \(L_k=X^{o(1)}\)，定义

\[
J_k^{\rm deep}=\#\{i:G(x_{k,i})<-\sqrt X L_k\}.
\]

**命题。** RH时 \(J_k^{\rm deep}=0\) 最终成立；非RH时

\[
\boxed{\limsup_k\frac{\log(1+J_k^{\rm deep})}{\log X}=\alpha.}
\tag{3}
\]

证明：RH下用前驱严格正余量。非RH时 \(\kappa>0\)，且已有无条件
\(|G(x)|\ll x^\Theta\)。将节点分为是否超过负阈值两类，(1)给

\[
A_{k,-}^2\ll L_k^2+X^{\kappa-\alpha}J_k^{\rm deep}.
\tag{4}
\]

第一项只有零幂指数。(2)迫使第二项的上指数至少 \(\kappa\)，故计数
上指数至少 \(\alpha\)；总节点数给反向。此论证无需最右零点被取得。

因此对任意这样的预先指定 \(L_k\)，

\[
\boxed{\mathrm{RH}\iff\exists\delta\in(0,\alpha):
J_k^{\rm deep}=O(X^{\alpha-\delta}).}
\tag{5}
\]

这允许忽略所有介于 \(-\sqrt X L_k\) 与0之间的负值，只统计更明显的
负偏离；它还没有给出真实素数满足右侧的无界证明。

## 3. 实际观察与认证区间的更宽误差容许

若实际观察满足

\[
|v_{k,i}-G(x_{k,i})|\le\sqrt X E_k,\qquad E_k=X^{o(1)},\ E_k\ge0,
\]

则统计

\[
J_k(v)=\#\{i:v_{k,i}<-\sqrt X(E_k+L_k)\}
\tag{6}
\]

仍满足(3)(5)。一方面，RH下 \(v\ge G-\sqrt XE_k\) 使(6)最终为空；
另一方面，若 \(G<-\sqrt X(2E_k+L_k)\)，则一定进入(6)。
\(2E_k+L_k\) 仍次多项式，故由上一节计数下界得到结论。

对于包含真实值的认证区间 \([l_{k,i},u_{k,i}]\)，只要求统一宽度

\[
u_{k,i}-l_{k,i}\le\sqrt X E_k,\qquad E_k=X^{o(1)}.
\]

统计已认证的大负例

\[
J_k^{\rm cert}=\#\{i:u_{k,i}<-\sqrt XL_k\}
\tag{7}
\]

即可得到同一个等价判据。RH下真实值最终正使(7)为空；非RH时
\(G<-\sqrt X(E_k+L_k)\) 使 \(u\le G+\sqrt XE_k<-\sqrt XL_k\)。
这利用的是区间上端的负证书。前驱“全部正证书／未认证正节点”的判据
依然需要其原来较紧的宽度假设。

在真实移动匹配 \(\widetilde G_D=G-e\) 中，前驱有
\(|e(x)|\le2x\log2\,\eta_{8X}\)。因此对(6)而言，可以把原来的
\(\eta_{8X}\sqrt X\to0\) 放宽为
\(\eta_{8X}\sqrt X=X^{o(1)}\)，并明确取
\(E_k=4\log2\,\eta_{8X}\sqrt X\)（因 \(x_i\le2X\)）。
这是带明确负阈值的判据放宽；零阈值的最终正性仍保留原精度要求。
