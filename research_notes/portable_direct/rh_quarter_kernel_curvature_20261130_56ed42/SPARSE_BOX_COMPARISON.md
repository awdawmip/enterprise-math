# 稀疏中心、内含区间与定向亏缺的双向传递

协作数学草稿；2026-11-30。依据第8轮固定科学原文 `28665c59f04df2b7edcbdae5a1e967f587305cde:research_notes/portable_direct/rh_directed_dyadic_integer_return_20261128_e7559a/arithmetic_sampling/DYADIC_WINDOWS_AND_INTEGER_BRIDGES.md`。已知后续历史包含第9轮平方根规模粗均值、第10轮四分之一次方调和均值及真实道路锚点、第11轮固定调和核的平方根网格。本稿增加方形区间正亏缺的双向局部统计比较，不称首个稀疏化结果或观察数最优结果。本文是当前主作者的协作推导，不是独立 Review。

## 1. 范围与定义

在固定 X6 轴的辅助标量观察范围，保留完整整数背景。首先允许任意非负整数位置质量 `a_m>=0`；普通素数特例为 `a_m=1_{m prime} log m`。定义

\[
\delta_h(u)=h-\sum_{u<m\le u+h}a_m,
\qquad
J_X^+(h)=\sum_{u=X}^{2X-1-h}\delta_h(u)_+^2,
\]

其中 `X=2^k`，`1<=h<X`。原二幂统计为

\[
K_X^+=\max_{d=2^j<X}\frac{J_X^+(d)}{Xd}.
\]

以下每个正部都在完整区间源和形成后取。源的非负性只用于区间内含关系；不对合数背景作删除，也不把该观察的充分性扩展为全状态充分性。

## 2. 任意整数长度由原二幂长度控制

**引理 1。** 对 `1<=h<X`，

\[
\boxed{\sqrt{J_X^+(h)}\le (1+\sqrt2)\sqrt{XhK_X^+}.}\tag{2.1}
\]

更精确地，若 `h=sum_{j in B}2^j`，右侧可写为

\[
\sqrt{XK_X^+}\sum_{j\in B}\sqrt{2^j}.
\]

**证明。** 按任意固定次序把长度 h 的整数区间拼成这些二幂长度，令 `b_j` 为相应起点偏移。准确有

\[
\delta_h(u)=\sum_{j\in B}\delta_{2^j}(u+b_j).
\]

先用正部次可加性，再用有限维 Minkowski。不论次序如何，每个平移后的起点集合都是 `J_X^+(2^j)` 的允许中心子集，因此

\[
\sqrt{J_X^+(h)}\le\sum_{j\in B}\sqrt{J_X^+(2^j)}
\le\sqrt{XK_X^+}\sum_{j\in B}2^{j/2}.
\]

为付清最后的常数，对每个出现的较大位 j，所有较小位平方根之和不超过 `2^{j/2} sum_{r>=1}2^{-r/2}=(1+sqrt2)2^{j/2}`。展开平方可得

\[
\left(\sum_{j\in B}2^{j/2}\right)^2
\le[1+2(1+\sqrt2)]\sum_{j\in B}2^j
=(3+2\sqrt2)h.
\]

该平方根常数在所有低位都出现且位数趋于无穷时趋于 `1+sqrt2`，故仅就这一二进制根和比较，它是最佳统一常数。此引理不要求 `a_m>=0`；任意可加区间源均可。证毕。

## 3. 每层的稀疏样本、准确权重和边界

固定二幂 `d<X`。置

\[
N=X-d,\quad s=\lfloor\sqrt d\rfloor,\quad q=s-1,
\quad\ell=d-q,\quad t=d-2q.
\tag{3.1}
\]

因为 `d>=s^2>=4(s-1)`，有

\[
0\le q\le d/4,\qquad 3d/4\le\ell\le d,
\qquad d/2\le t\le d.
\tag{3.2}
\]

对原中心 `u=X,...,X+N-1`，取右侧网格点

\[
v(u)=X+s\left\lceil\frac{u-X}{s}\right\rceil.
\]

写 `M=ceil((N-1)/s)`，则所有出现的网格点为 `v_j=X+js`，`0<=j<=M`；准确原像权重为

\[
m_0=1,\qquad
m_j=\min\{s,N-1-(j-1)s\}\quad(1\le j\le M).
\tag{3.3}
\]

权重均为正整数，`m_j<=s`，`sum_j m_j=N`。最后一项按实际窗口截断；不存在补造的中心。定义稀疏统计

\[
T_X(d)=\sum_{j=0}^M m_j\,\delta_\ell(v_j)_+^2.
\tag{3.4}
\]

它只查询 `Q_X(d)=1+ceil((X-d-1)/s)` 个区间。最后网格点可能大于原长度 d 的最后允许中心，但

\[
v_j+\ell\le 2X-1
\]

始终成立：`v_j<=X+N-1+q`，且 `ell=d-q`。所有实际样本仍在原窗口内。

## 4. 双向传递，不经 RH

**定理 2。** 对任何上述非负质量，有

\[
\boxed{\sqrt{J_X^+(d)}\le\sqrt{T_X(d)}+q\sqrt N,}\tag{4.1}
\]

\[
\boxed{\sqrt{T_X(d)}\le\sqrt{J_X^+(t)}+q\sqrt N.}\tag{4.2}
\]

**第一方向。** `0<=v(u)-u<=q`，故短样本整数区间 `(v(u),v(u)+ell]` 包含在原区间 `(u,u+d]` 内。非负质量给

\[
\delta_d(u)\le\delta_\ell(v(u))+q,
\quad
\delta_d(u)_+\le\delta_\ell(v(u))_++q.
\]

在准确 N 个原中心上使用 Minkowski；重复样本按原像数 `m_j` 计，得到(4.1)。

**反方向。** 为每个样本 j 取 `m_j` 个起点

\[
w=v_j,v_j+1,\ldots,v_j+m_j-1.
\]

这些起点跨 j 互不重复，因为网格步长为 s 且 `m_j<=s`。对所有这些 w，长度 t 的区间均内含于样本长度 ell 的区间：`w-v_j<=q` 且 `t+q=ell`。所以

\[
\delta_\ell(v_j)_+\le\delta_t(w)_++q.
\]

所有 w 都是 `J_X^+(t)` 的真实允许中心，因为 `w+t<=v_j+ell<=2X-1`。在这 N 个互异起点上使用 Minkowski，再扩大到全中心统计，得到(4.2)。证毕。

令

\[
S_X=\max_{d=2^j<X}\frac{T_X(d)}{Xd},
\qquad
\eta_{X,d}=q\sqrt{\frac{X-d}{Xd}}<1.
\]

由(4.1)和(4.2)，再接引理1，逐层有

\[
\sqrt{\frac{J_X^+(d)}{Xd}}
\le\sqrt{\frac{T_X(d)}{Xd}}+\eta_{X,d},
\]

\[
\sqrt{\frac{T_X(d)}{Xd}}
\le(1+\sqrt2)\sqrt{\frac td K_X^+}+\eta_{X,d}.
\]

因而得到完全无条件的双向比较

\[
\boxed{\sqrt{K_X^+}\le\sqrt{S_X}+1,
\qquad
\sqrt{S_X}\le(1+\sqrt2)\sqrt{K_X^+}+1.}\tag{4.3}
\]

`d=1,2` 时 `s=1,q=0,ell=t=d`，两方向准确退化为 `T_X(d)=J_X^+(d)`。这些边界没有额外误差。

**误差项的必要性。** 即使非负质量完全精确，也不能一般删除 q：取 `d=4,s=2,q=1`，在样本起点 X 为偶数的窗口中，令奇数位置质量 `a_m=3/2`、偶数位置质量0。每个长度3的网格样本质量为3，故 `T_X(4)=0`；每个长度4的原区间质量为3，故 `J_X^+(4)=X-4`，(4.1)取等号。该例属于一般非负质量类，仅证明传递误差的结构必要性，不替换实际素数。

### 4.1 一般步长与平方根费用门槛

上述映射、权重、内含性和双向证明对任意整数

\[
1\le s\le\left\lfloor\frac{d+1}{2}\right\rfloor,
\quad q=s-1,\quad\ell=d-q,\quad t=d-2q\ge1
\]

均成立；不必先把 s 设为 `floor(sqrt d)`。归一化误差准确为

\[
\eta_{X,d,s}=q\sqrt{\frac{X-d}{Xd}}.
\tag{4.4}
\]

因此 `s=O(sqrt d)` 在这一通用单尺度比较中给有界补间费用。更一般的步长可以保留，但必须支付其实际 `q²/d` 规模。

该费用有逐尺度准确等号族。设 `s|d`，令所有非零质量仅位于 `n≡X+1 (mod s)`，每个这样的整数位置质量为

\[
a_n=\frac{s\ell}{d},
\]

其他位置质量为0。每个样本起点 `v_j≡X (mod s)`，长度 `ell=d-s+1` 的样本整数区间含恰好 `d/s` 个非零质量点，故样本质量准确为 ell，样本亏缺为0。任意长度 d 的整数区间同样含恰好 `d/s` 个非零质量点，质量也为 ell，因此其亏缺准确为 q。于是

\[
T_X(d)=0,\qquad J_X^+(d)=(X-d)q^2,
\]

\[
\sqrt{J_X^+(d)}=\sqrt{T_X(d)}+q\sqrt{X-d}.
\tag{4.5}
\]

对二幂 d 可选择任意较小二幂除数 s，覆盖 `s>>sqrt d`。这证明若扩大步长，通用单尺度传递不能无条件删去相应增长费用。此等号族不排除利用实际普通素数的额外结构取得更强比较，也不否定后续历史以不同加权观察得到更少观察数的结果。

## 5. 省去已自动受控的短长度

对任何非负质量，`delta_d(u)_+<=d`，故

\[
\frac{J_X^+(d)}{Xd}\le d(1-d/X)\le d.
\tag{5.1}
\]

令 `D(X)>=1`，仅保留二幂长度 `d>=D(X)`，定义

\[
S_X(D)=\max_{D(X)\le d=2^j<X}\frac{T_X(d)}{Xd},
\]

空集合的最大值约定为0。原比较给

\[
\boxed{
K_X^+\le\max\{D(X),(\sqrt{S_X(D)}+1)^2\},
}\tag{5.2}
\]

\[
\boxed{
\sqrt{S_X(D)}\le(1+\sqrt2)\sqrt{K_X^+}+1.
}\tag{5.3}
\]

所以只要 `D(X)=X^{o(1)}`，原 K 的次多项式条件与 S(D) 的次多项式条件严格等价。

## 6. 实际普通素数的稀疏 RH 判据

取 `a_m=1_{m prime}log m`，复用第8轮已证明的

\[
\mathrm{RH}\Longleftrightarrow K_{2^k}^+=2^{o(k)}
\Longleftrightarrow K_{2^k}^+\ll k^2.
\]

对任意预先给定的 `D(2^k)=2^{o(k)}`，由完全无条件比较得到

\[
\boxed{
\mathrm{RH}
\Longleftrightarrow S_{2^k}(D)=2^{o(k)}
\Longleftrightarrow S_{2^k}(D)\ll k^2.
}\tag{6.1}
\]

最后一个等价的右至左方向依次经次多项式条件、(5.2)及原判据；左至右方向经原 `K<<k^2` 与(5.3)。因此即使删去的短长度阈值 D 大于 k²，也不影响这个逻辑。无需在本稿重新调用 Selberg 或重做 Landau/Mellin 论证。

## 7. 准确样本数与成本范围

令 d0 为不小于 D 的最小二幂，且保留长度非空。每层准确查询数

\[
Q_X(d)=1+\left\lceil\frac{X-d-1}{\lfloor\sqrt d\rfloor}\right\rceil.
\tag{7.1}
\]

二幂 d 满足 `floor(sqrt d)>=sqrt(d/2)`。因而

\[
\begin{aligned}
\sum_{d\ge d_0\atop d=2^j<X}Q_X(d)
&\le\sqrt2 X\sum_{d\ge d_0\atop d=2^j<X}d^{-1/2}+2k\\
&\le(2+2\sqrt2)\frac X{\sqrt{d_0}}+2k\\
&\le(2+2\sqrt2)\frac X{\sqrt D}+2k.
\end{aligned}\tag{7.2}
\]

例如对任意固定 A>0，取 `D(2^k)=k^{2A}`，样本区间数为

\[
O(2^k/k^A+k).
\]

若希望只用整数二幂阈值，可取 `D=2^{ceil(2A log_2 k)}`，得到同阶结论。每个样本需要该短区间的完整素数 log 质量；有精确源前缀后是两次前缀读取及权重累计。筛、log认证、前缀构造、输出精度以及存储成本另计。这里证明的是所需区间查询数的降低，不是生成原素数输入的端到端次线性算法。

## 8. 与真实道路锚点的关系

此处样本是非负源的内含区间质量，并保留准确 multiplicity 和 `q sqrt N` 补间支付。它与每个原道路窗口仅给恒定个 `q*` 值的输入不同。上述证明没有从恒定道路锚点恢复全中心 K，也没有得到真实 `S_X(D)` 的无条件次多项式上界。

若无截断，(4.3)可直接把前驱依赖 `sqrt(K_X^+)` 的 Green 上界替换为依赖 `sqrt(S_X)+1` 的上界；实际源、原 1/n 和 Green 常数均无需改动。带阈值时按(5.2)保留短长度的明确 D 支付。

数学工作状态：本稿提供完整解析推导，已逐项检查映射、权重、内含性、互异起点、最小长度及常数；未运行实际普通素数的新统计，也未重算任何旧证书。第9—11轮已有稀疏化已由主线程定位；本稿的实际增量限于此处方形区间统计的双向比较、准确权重和通用步长费用。
