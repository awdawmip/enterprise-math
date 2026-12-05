# Dickman 下一阶修正的定向作者交叉核查

核查作者：exception_arithmetic，沿用 EM-DIRECT-E7559A / 既有 Activity。
核查对象为同轮 diagonal/DICKMAN_SECOND_ORDER_AND_TRUE_SOURCE_CONSTANTS.md，
读取版本 SHA256：

ab52dc148f9b10ba7ebadda2e8dc5b15814bc82c62eae5e3c943e420150a327f

本记录是作者交叉核查，不是独立 Formal Review。
本次只读解析稿及相关固定前驱，没有运行程序或重做旧证书。

## 1. 实际核查范围及结果

定向核查主稿第1–7节，包括有限 Bernoulli 权的方差缺额、
Euler/Laurent 常数的符号、低频相对展开、真实有限乘积的中高频控制、
Fourier 积分尾及真实对角/已移除块的接口。结果：通过，未发现需改正的解析缺口。

### 方差与常数

从实际参数 \(B_p\sim{\rm Bernoulli}(1/p)\) 重新推导
\[
\operatorname{Var}(\log T_z)
=\tfrac12L^2-\left(\int_0^\infty\epsilon(v)\,dv
+\sum_p\log^2p/p^2\right)+O(L^{-1}).
\]
其中减去的 \(p^{-2}\) 项确实必须保留。对
\(F(s)=1/s-c_S+s\int e^{-sv}\epsilon(v)dv\) 求导，
与标准约定下
\((\log\zeta(1+s))''=s^{-2}-2\gamma_1-\gamma_E^2+O(s)\)
比较，得到稿件的正号 \(2\gamma_1+\gamma_E^2\)。
素数权的合并
\[
\frac{2p-1}{p(p-1)^2}+\frac1{p^2}
=\frac{3p^2-3p+1}{p^2(p-1)^2}
\]
准确。

对 \(f(x)=\log x/x\) 在 [3,∞) 的递减性使用相邻积分，
可直接给 \(\gamma_1\ge\frac12\log2-\frac12\log^23\)。
因此保留 p=2、3 的正项的计算
\[
-58/75+7/9+19/36=479/900
\]
成立。由 \(\Phi(t)\ge e^{-t^2/2}\)、\(\pi<4\)，
\(g_{\rm D}(0)>1/8\) 与 \(a_{\rm D}>479/7200\) 也成立。

### 低频相对展开

在 \(a=t/L\le1\) 内，
\(u_p\le a^2\log^2p/p\le4/e^2<2/3\)，故有限乘积每个因子的
对数都有定义。重新使用
\[
f_a'(v)=\int_0^a s\cos(sv)\,ds
\]
得到
\[
|f_a'(v)-a^2/2|
\le\min(a^2,a^4v^2/8).
\]
分界 \(v=\sqrt8/a\) 的两段积分各为 \(a^3/\sqrt8\)，
合计 \(a^3/\sqrt2\)，与稿中式(4.6)一致。

分别支付 \(J_z-J\)、实际 Bernoulli 的 \(p^{-2}\) 修正与对数余项，
确得
\[
\log\Phi_z-\log\Phi=\mathfrak k\,a^2+O(a^3+a^2/L).
\]
稿中较粗的 \(|\Delta|<10000a^2\) 足以使指数余项进入
\(\Phi(t)O(a^3+a^2/L)\)。虽然常数极大，仍是绝对常数；
稿件没有将其解释为实用有限阈值证书。

### 中高频与 Fourier 尾

对 \(L\le t\le L^3\)，取
\(v_0=\max(30,\sqrt{t/L})\le L\)。
开下端 \((v_0,L]\) 的 Stieltjes 公式中，两个边界的总绝对费用
不超过 \(4/v_0^3\)，内部积分费用为
\(a/(2v_0^2)+2/(3v_0^3)\)。
因此稿中的
\[
a/(2v_0^2)+14/(3v_0^3)<1
\]
正确；若 \(e^{v_0}\) 是素数，所用右连续累计函数和开下端约定匹配。

删除小素因子在此方向合法：实际特征乘积的每个因子都在 [0,1]，
包括可能等于0的 p=2 因子。结合振荡积分
\(\left|\int_{v_0}^L\cos(av)dv/v\right|\le2/(av_0)\)，
得到
\[
\Phi_z(t)\le e^8v_0^2/L^2
\le6561(900+t/L)/L^2.
\]
不需要素数对数相位等分布。

该界使乘以 \(L^2\) 后的中频积分为
\(O(\log L/L)\)。超过 \(L^3\) 的真实有限乘积尾用
\(\Phi_z\le1\) 支付为 \(1/L\)，极限函数尾由
\(\Phi(t)\ll t^{-2}\) 同样支付。故第6节的无穷积分交换具有完整余量，
没有仅由固定频率的 Taylor 展开推测下一阶。
最终负号来自
\[
b_\infty-c_{\rm D}L
=-\frac L\pi\int_0^\infty(\Phi_z-\Phi)\,dt/t^2,
\]
因此 \(-a_{\rm D}/L\) 及 \(O(\log L/L^2)\) 的方向与尺度准确。

## 2. 对真实源接口的核查

读取了第19轮 INTEGER_DIAGONALS_AND_ORIGINAL_CORRELATIONS.md 的式(8)–(12)，
以及第18轮 JOINT_WHEEL_FREQUENCIES.md 的式(15)–(16)。
在 \(R=\lfloor X^{3/4}\rfloor,\ W\le X^{1/16}\) 下，
闭整数附加根费用的三个指数依次为
\[
-11/16,\quad-7/8,\quad-3/8,
\]
其平方小于主要坏块能量 \(O(X^{-1/16})\)。
真实对角的闭整数费用 \(O(\log X/X)\) 也远小于
\(O(\log\log\log X/(\log\log X)^2)\)。

由 \(h_R=\log R+c_S+\) 更小费用及
\(\tau=\log\log X-\log80\)，第7节的两条常数项和 \(1/\tau\) 项正确。
这些推论只涉及真实对角和已经支付的移除块，
没有为剩余互素源或完整混合相关生成未经证明的上界。
连续和闭整数的 X 取值范围也已分别声明。

## 3. 没有执行的事项

本次未运行同轮结构证书，未重新计算 \(c_{\rm D}\) 或 \(g_{\rm D}(0)\)，
未查询新的有限素数对数或 G 值，也未重跑前驱主程序。
有限有理结构和实际执行成本仍以 diagonal 分支自己的记录为准。
