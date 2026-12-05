# 原核闭整数对角转移与原始源相关

日期：2026-12-05（Asia/Hong_Kong）。作者：root / EM-DIRECT-E7559A。
科学前驱：第18轮 Source `af0218b25025eb39067149b57be151848086709d`。
范围为既定 P000 / Heartbeat X6 固定轴辅助观察中的原核 G，保留全部真实整数、
合数、普通素数、倒数权和闭整数端点。本稿为作者证明，非独立 Formal Review。

## 1. 一个准确的单源闭整数转移

设 X 为正整数，n 为正整数，定义

\[
f_n(x)=\Omega_x(n)^2/x^2,\qquad X\le x\le2X.
\]

写 \(h_n(x)=\Omega_x(n)/x\)。它在整个正半轴的准确表达是

\[
h_n(x)=
\begin{cases}
4/n-1/x,&n/4<x\le n/2,\\
2/x-2/n,&n/2<x<n,\\
0,&\text{其他}.
\end{cases}
\tag{1}
\]

因此 h_n 和 f_n 都非负、连续、先增后减。任意严格超水平集
\(\{x\in[X,2X]:f_n(x)>t\}\) 是一个区间；不论其端点是否包含，区间的
整数点数与长度之差绝对值均不超过1。对 t 作层积分，严格得到

\[
\boxed{
\left|\sum_{j=X}^{2X}f_n(j)-\int_X^{2X}f_n(x)\,dx\right|
\le M_n(X):=\max_{X\le x\le2X}f_n(x).}
\tag{2}
\]

闭右端点已经包含在计数差中，没有另行丢弃。最大值准确为

\[
M_n(X)=
\begin{cases}
(2/X-2/n)^2,&X<n\le2X,\\
4/n^2,&2X<n\le4X,\\
(4/n-1/(2X))^2,&4X<n<8X,\\
0,&\text{其他}.
\end{cases}
\tag{3}
\]

特别地 \(0\le M_n(X)\le X^{-2}\)。式(2)的层计数常数1无法在一般区间
计数层面降低：n=6、X=2时，h的高度0给差+1，高度1/6给差−1。
这不声称每个积分误差都达到 M_n。

对任意本窗口固定的有限真实源系数 a_n，令

\[
D_a^{\mathbb Z}(X)=\sum_{j=X}^{2X}\frac1{j^2}\sum_n a_n^2\Omega_j(n)^2,
\qquad
D_a^c(X)=\int_X^{2X}\frac1{x^2}\sum_n a_n^2\Omega_x(n)^2\,dx.
\]

因为平方系数非负，逐源应用(2)得到可直接计算的准确上界

\[
\boxed{
|D_a^{\mathbb Z}(X)-D_a^c(X)|
\le\sum_{X<n<8X}a_n^2M_n(X)
\le X^{-2}\sum_{X<n<8X}a_n^2.}
\tag{4}
\]

这条式子没有要求不同源独立，也没有删除共同相位；它只用于已经明确定义的
对角项。对整个带符号异源双和，不能直接套用同一平方系数结论。

## 2. 实际源平方总量由四个原核覆盖支付

固定 \(0<r_0<1\)，令 \(1\le R\le X^{r_0}\)。沿用前驱 L_R、h_R。
对任意 \(t>0,\ 2t\le n\le4t\)，准确有

\[
\Omega_t(n)+\Omega_{2t}(n)=1,
\quad
\Omega_t(n)^2+\Omega_{2t}(n)^2\ge1/2.
\tag{5}
\]

取中心 \(X/2,X,2X,4X\)，覆盖全部 \([X,8X]\)。所以

\[
\sum_{X<n<8X}L_R(n)^2
\le2\sum_{y\in\{X/2,X,2X,4X\}}
\sum_n L_R(n)^2\Omega_y(n)^2.
\]

在第18轮实际平滑平方均值中取 W=1，选任意固定
\(r_1\in(r_0,1)\)，则当X充分大时四个中心均满足 \(R\le y^{r_1}\)。由此

\[
\boxed{
\sum_{X<n<8X}L_R(n)^2
\le15I Xh_R+O_{r_0}(Xe^{-c_{r_0}\sqrt{\log X}}),
\quad I=12-16\log2.}
\tag{6}
\]

系数15来自 \(2(1/2+1+2+4)\)，使用的是原核的真实覆盖。
结合前驱 \(h_R<6\log(eR)\)，该总量为 \(O_{r_0}(X\log(eR))\)。

对完整普通素数源，已有 \(\vartheta(t)\le5t\) 给

\[
\sum_{X<p<8X}(\log p)^2
\le\log(8X)\vartheta(8X)\le40X\log(8X).
\tag{7}
\]

对任意平方自由 \(W\le R\)，令
\(a_n^{\rm bad}=\mathbf1_{(n,W)>1}L_R(n)\)，
\(a_n^{\rm good}=\mathbf1_{(n,W)=1}(L_R(n)-\mathbf1_p\log n)\)。
由(4)、(6)、(7)分别得到

\[
\boxed{|D_{\rm bad}^{\mathbb Z}-D_{\rm bad}^c|
\le\frac{15Ih_R}{X}
+O_{r_0}(X^{-1}e^{-c_{r_0}\sqrt{\log X}}),}
\tag{8}
\]

\[
\boxed{|D_{\rm good}^{\mathbb Z}-D_{\rm good}^c|
\le\frac{30Ih_R+80\log(8X)}X
+O_{r_0}(X^{-1}e^{-c_{r_0}\sqrt{\log X}}).}
\tag{9}
\]

因此两个对角差均为 \(O_{r_0}(\log X/X)=o(1)\)，常数可对W一致。
保留完整L_R源再删除非负项，避免额外引入轮积费用。

## 3. 闭整数对角与移除块非对角的渐近

令 \(d=I\log2\)。第18轮连续对角与(8)–(9)合起来，对
\(W\le R\le X^{r_0}\) 有

\[
\boxed{D_{\rm good}^{\mathbb Z}(X)
=d\{\log X-h_R-b_W(R)\}+\frac32d\log2
+O_{r_0}(1/\log X).}
\tag{10}
\]

其中 \(b_W(R)=h_R-\mathcal M_W(R)\) 与前驱定义完全相同。
对 \(W\le R\)，被移除闭整数对角还可写成

\[
\begin{aligned}
D_{\rm bad}^{\mathbb Z}(X)
={}&d b_\infty(W)\\
&+O_{r_0}\!\left(
\frac{\mathfrak s(W)}{P_W}(W/R)^{1/4}
+\mathfrak s(W)^3e^{-c_{r_0}\sqrt{\log X}}
+\frac{\log X}X\right).
\end{aligned}
\tag{11}
\]

再定义真实闭整数能量和非对角

\[
E_{\rm bad}^{\mathbb Z}(X)=\sum_{j=X}^{2X}B_{R,W}(j)^2/j^2,
\qquad
C_{\rm bad}^{\mathbb Z}=E_{\rm bad}^{\mathbb Z}-D_{\rm bad}^{\mathbb Z}.
\]

第18轮已经单独支付闭整数 E_bad 的导数和闭右端点。故对
\(R\asymp X^r,W\le X^w,r\ge1/2,0\le w\le r,5r+3w<4\)，以及原
\(R=\lfloor X^{4/5}/\log X\rfloor,W\le(\log X)^a,a<5/3\) 安排，严格有

\[
\boxed{C_{\rm bad}^{\mathbb Z}(X)=-d b_\infty(W)+o(1).}
\tag{12}
\]

特别地，最终 \(2\mid W\) 时

\[
\boxed{C_{\rm bad}^{\mathbb Z}(X)
\le-d\log2/4+o(1)<0\quad\text{最终}.}
\tag{13}
\]

这关闭了前驱仅有连续版本、尚未转到闭整数对角的具体对象。
它仍不自动给出剩余互素源的实际相关上界。

## 4. 原始整数—普通素数系数的对角

令 \(a_n^G=1-\mathbf1_p\log n\)。平方准确展开为
\(1-2\mathbf1_p\log n+\mathbf1_p(\log n)^2\)。
原核平方的全整数背景由总变差2给 \(xI+O(2)\)；前驱已支付的
\(\vartheta(t)\) 分部积分分别给

\[
\sum_p\Omega_x(p)^2\log p=xI+O(x/\log^2x),
\]

\[
\sum_p\Omega_x(p)^2(\log p)^2
=xI(\log x+\log2)+O(x/\log x).
\]

这里 \(\int_1^4\Omega_1(u)^2\log u\,du=I\log2\)，可以用
\(u\mapsto4/u\) 的准确对称性核对。积分后得到

\[
\boxed{D_G^c(X)=d(\log X-1)+\frac32d\log2+O(1/\log X).}
\tag{14}
\]

原始系数的平方总量由 \((a_n^G)^2\le2+2\mathbf1_p\log^2n\) 和(7)
支付，故(4)还给

\[
|D_G^{\mathbb Z}-D_G^c|\le\frac{14+80\log(8X)}X.
\tag{15}
\]

因此(14)也适用于闭整数版本。它保留原来的完整整数与普通素数来源。

本轮 `arithmetic/MIXED_CORRELATIONS_AND_FIRST_PRIMITIVE.md` 的实际混合项
定理已证明：若固定 \(r>0,0\le w\le r,3r+2w\le2\)，且
\(R\le X^r,2\le W\le\min\{R,X^w\}\) 并满足该稿的有限适用条件，则
\(E^c(F_{R,W})-E^c(G)=o(1)\)。由(10)的连续前驱与(14)立即得到

\[
\boxed{C_{\rm good}^c(X)-C_G^c(X)
=d\{h_R+b_W(R)-1\}+o(1).}
\tag{16}
\]

当周期统一余项也趋零时，可换成 b_infinity(W)。式(16)明确以实际能量差
已付为前提；根范数差o(1)本身不能保证两个可能增长能量的差为o(1)。
同轮正外窗定理给出了更大的 \(4r+3w<3\) 范围，但其对角与非对角必须
一起乘同一个正窗权；不能把该范围写成硬窗版本，也不据此声称闭整数
全能量有相同的绝对o(1)差。

## 5. Dickman 首项进入闭整数相关

同轮 `diagonal/PRIMORIAL_DICKMAN_DISPERSION.md` 已证明，对
\(W(z)=\prod_{p\le z}p\)、每个实数 \(z\ge2\)，

\[
|b_\infty(W(z))-c_{\rm D}\log z|<200/3,
\quad
0.38934248<c_{\rm D}<0.38934253.
\tag{17}
\]

其中 \(c_{\rm D}=\tfrac12\mathbb E|D-D'|\)，D、D′是该稿自包含构造的
独立标准 Dickman 变量。概率记号只是准确有限除数权的极限表示，
没有假设真实素数随机。

取第18轮已经支付的真实家族

\[
R=\lfloor X^{3/4}\rfloor,\qquad
W=W((\log X)/80)\le X^{1/16}.
\]

此时 \(5(3/4)+3(1/16)=63/16<4\)，\(w<r\)，所以(10)–(12)、(17)
与 \(h_R=\log R+c_S+o(1)\) 给

\[
\boxed{C_{\rm bad}^{\mathbb Z}(X)
=-d\,c_{\rm D}\log\log X+O(1),}
\tag{18}
\]

\[
\boxed{D_{\rm good}^{\mathbb Z}(X)
=\frac d4\log X-d\,c_{\rm D}\log\log X+O(1).}
\tag{19}
\]

因此被移除的真实合数块非对角，在连续与闭整数两种能量中都以
\(\log\log X\) 量级趋向负无穷。这里没有给出其渐近转移的可计算起点，
也没有把这个参数家族误写进本轮硬窗或正窗混合项趋零范围。

对原 \(R=\lfloor X^{4/5}/\log X\rfloor\)、
\(z=\alpha\log\log X\)、固定 \(0<\alpha<1/3\) 家族，已有
\(W(z)\le(\log X)^{5\alpha}\)、\(5\alpha<5/3\)。同理严格有

\[
C_{\rm bad}^{\mathbb Z}(X)
=-d\,c_{\rm D}\log\log\log X+O(1),
\]

\[
D_{\rm good}^{\mathbb Z}(X)
=\frac d5\log X+d\log\log X
-d\,c_{\rm D}\log\log\log X+O(1).
\tag{20}
\]

## 6. 有限证书、实际成本与作者核查范围

扩展证明前先固定 n=6、X=2 的预测：闭整数平方和1/6、连续积分
\(19/18-(4/3)\log2\)、最大值1/9，以及两种超水平计数差+1和−1。
独立符号与有理计算实际全部通过，详见 `TASK_RECORD.md`。

`integer_diagonal.py` 随后用原核直接权值核对212个单源窗口、1908个
有理超水平集，并对真实参数 \((X,R,W)=(16,3,2),(32,6,6),(64,10,6)\)
生成完整闭整数坏块对角、连续区间、逐源转移帽、坏块能量与非对角。
三组真实坏块非对角的准确有理数均为负；这只是所列有限参数的证书。

一次生成实际使用上限10的μ/φ筛、896个真实有理源值、2357次除数更新、
115个坏块节点观察，以及255个不同有理对数参数对应的256条有限对数级数
（包含一次log2初始化）。没有新增G、普通素数log权或ζ零点查询，也没有
运行前驱主程序。统一重放另计一次相同的完整新证书生成。

sampling 作者分支逐项核查了§1–3：原核方向、单峰性、闭右端点的层计数、
四中心覆盖系数15、最小中心的r_1适用条件及好源平方费用80。有限证书不
承担全参数解析证明，作者核查也不是独立 Formal Review。
若只证明加权窗口的能量差，须使用相同权下的对应对角，不能套用硬窗(16)。

## 5. 有限验证与成本边界

展开前的单源新预测为 n=6、X=2：闭整数和1/6，连续积分
19/18−(4/3)log2，最大值1/9，两个超水平计数差分别+1和−1。
SymPy独立符号积分、原核有理值和直接整数计数已全部准确通过。
结果记录在本轮 TASK_RECORD，探针不替代全参数证明。

后续有限核验使用冻结的原核、除数权和有理对数辅助函数；不会重跑旧主程序。
对角渐近的有限起点仍依赖前驱未数值化常数，不由小样本认证。
