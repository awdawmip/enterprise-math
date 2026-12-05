# 原核真实合数相关、全整数能量与 Dickman 次项

日期：2026-12-05（Asia/Hong_Kong）。第20轮续接研究。
Researcher-ID：EM-DIRECT-E7559A / TASK_RESEARCH。
固定科学前驱：Enterprise Math Source
d2fc8b90e253be1a6e9740e826b3bbb4d9fa4ac4。

## 本轮结论

本轮取得四组可独立使用的结果：

1. 对已经固定的 \(R=\lfloor X^{2/3}\rfloor\) 家族，**整个普通素数—保留合数
   混合块**具有无条件负主项 \(-2(\log2)^2X/3\)。同时，两个具体真源子块
   分别有 \(-c_2X/\log X\) 与 \(+c_3X/\log^2X\) 的准确量级。
2. 原正外窗的**完整能量、混合项和非对角相关**都完成连续到闭整数的转移，
   新增绝对费用 \(O(\log X/X)\)。硬窗口也已显式付清两个半端点。
3. 原 \(G\) 的两个单侧累计能量，整数和与连续积分之差都趋于有限常数；
   更准确的式子保留 \(G(B)_\pm^2/(2B^2)\)，剩余求积费至多 \(12000/B\)。
4. 实际除数概率下的轮积修正从
   \(c_{\rm D}\log z+O(1)\) 推进为
   \(c_{\rm D}\log z-a_{\rm D}/\log z+
   O(\log\log z/(\log z)^2)\)，其中 \(a_{\rm D}>479/7200\)。
   这确定了零常数项、负次项以及两个真实源量的常数项。

保留相关整体所需的无界正部上界仍待证明。本轮没有新增普通素数 \(G\)
查询，没有延长有限正性区间；上述无界结果分别由完整书面推导承担。
有限代数样例、脚本、准确输出、前驱依赖与作者核查均随完整包保存。

---

## 一、固定观察和本轮使用的真实源

继续使用
\[
\Omega_x(t)=
\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他},
\end{cases}
\qquad
G(x)=\sum_n\Omega_x(n)-\sum_p\Omega_x(p)\log p.
\tag{1.1}
\]
研究仍位于既定 P000 / Heartbeat X6 固定轴辅助标量观察内。
完整整数与合数背景、普通素数、倒数权、真实端点以及 \(Q-K\) 接口均保留。

有限除数权仍为
\[
L_R(n)=\sum_{q\le R}\frac{\mu(q)}{\varphi(q)}c_q(n)
=\sum_{\substack{d\mid n\\d\le R}}\lambda_d,\qquad
h_R=\sum_{q\le R}\frac{\mu(q)^2}{\varphi(q)},
\tag{1.2}
\]
\[
\lambda_d=\frac{\mu(d)d}{\varphi(d)}
\sum_{\substack{k\le R/d\\(k,d)=1}}\frac{\mu(k)^2}{\varphi(k)}.
\tag{1.3}
\]
对每个窗口固定平方自由 \(W\)，令
\[
F=F_{R,W}
=\sum_{(n,W)=1}
\bigl(L_R(n)-\mathbf1_{\{n\ {\rm prime}\}}\log n\bigr)\Omega_x(n),
\]
\[
B=B_{R,W}
=\sum_{(n,W)>1}L_R(n)\Omega_x(n),\qquad
\Delta=\sum_n(L_R(n)-1)\Omega_x(n).
\tag{1.4}
\]
当活跃普通素数均大于 \(W\) 时，准确有
\[
\boxed{G=F+B-\Delta.}
\tag{1.5}
\]
这里的 \(B\) 是已经移除并支付的轮合数块。下面首先研究的是
**保留在 \(F\) 内的普通素数—合数相关**；两种分组保持各自的定义。

本轮沿用同一个非负外窗
\[
\psi(t)=
\begin{cases}
1,&t\le1,\\
1-3(t-1)^2+2(t-1)^3,&1\le t\le2,\\
0,&t\ge2,
\end{cases}
\qquad \chi(t)=\psi(t)-\psi(2t).
\tag{1.6}
\]
它支撑于 \([1/2,2]\)，满足
\[
0\le\chi\le1,\quad \|\chi'\|_\infty\le3,\quad
\|\chi''\|_\infty\le24,\quad
\int_{1/2}^2\chi(t)\frac{dt}{t}=\log2,\quad
\int_{1/2}^2\chi(t)\,dt=\frac34.
\tag{1.7}
\]
两端的 \(\chi,\chi'\) 均为0。

## 二、整个普通素数—保留合数块的负主项

固定实际家族
\[
X=2^k,\qquad R=\lfloor X^{2/3}\rfloor,\qquad
W=\prod_{p\le(\log X)/60}p\le X^{1/12}.
\tag{2.1}
\]
在 \(F\) 内准确分成普通素数部分和保留合数部分：
\[
P_R(x)=\sum_p(h_R-\log p)\Omega_x(p),\qquad
A_{R,W}(x)=
\sum_{\substack{n\ {\rm composite}\\(n,W)=1}}L_R(n)\Omega_x(n),
\qquad F=P_R+A_{R,W}.
\tag{2.2}
\]
所有公式从参数条件成立的充分大窗口开始；一个窗口内的 \(R,W\) 不移动。

### 2.1 普通素数部分的主幅值

由原核积分和普通素数部分求和，均匀于 \(x\in[X/2,2X]\)，
\[
\sum_p\Omega_x(p)\log p
=2x\log2+O(x/\log^2X),
\]
\[
\sum_p\Omega_x(p)
=\frac{2x\log2}{\log X}+O(x/\log^2X).
\tag{2.3}
\]
结合 \(h_R=(2/3)\log X+c_S+o(1)\)，得到
\[
\boxed{\frac{P_R(x)}x=-\frac23\log2+O(1/\log X).}
\tag{2.4}
\]
这里使用的算术输入是 Dusart 作者论文 Theorem5.2 的无条件
\(\vartheta\) 界；原文严格阈值 \(t>3594641\) 已重新核对。[外部来源1]

另一方面，前驱及本轮硬窗证明中的真实逐点费用给
\[
|B(x)|<4R^2W^2/x,\qquad
|\Delta(x)|<5R^2/(4x),
\]
\[
|F(x)-G(x)|<5R^2W^2/x.
\tag{2.5}
\]
在扩展窗口内，\((F-G)/x=O(X^{-1/2})\)；
而 \(G(x)/x=O(\log^{-2}X)\)。因此
\[
F(x)/x=O(\log^{-2}X).
\tag{2.6}
\]

### 2.2 全混合块最终严格为负

以
\[
\langle U,V\rangle_\chi
=\int_{X/2}^{2X}\chi(x/X)\frac{U(x)V(x)}{x^2}dx
\]
记连续正窗配对。由(1.7)、(2.4)，
\[
E_\chi(P_R)
=\frac{(\log2)^2}{3}X+O(X/\log X).
\tag{2.7}
\]
又由(2.6)，\(\langle P_R,F\rangle_\chi=O(X/\log^2X)\)。
准确使用 \(A=F-P_R\)，得到
\[
\boxed{
M_{{\rm pc},\chi}
:=2\langle P_R,A_{R,W}\rangle_\chi
=-\frac{2(\log2)^2}{3}X+O(X/\log X).
}
\tag{2.8}
\]
所以这个**完整的真实普通素数—保留合数混合块最终严格为负**。

同样得到 \(E_\chi(A)=(\log2)^2X/3+O(X/\log X)\)。
实际源对角都为 \(O(\log X)\)，所以三种非对角分组的首项为：

| 实际分组 | \(X\) 阶首项 |
|---|---:|
| 普通素数—普通素数 | \(+(\log2)^2X/3\) |
| 保留合数—保留合数 | \(+(\log2)^2X/3\) |
| 普通素数—保留合数，包含两个方向 | \(-2(\log2)^2X/3\) |

三个首项准确抵消。本轮下述全整数转移使这些式子在同权闭整数观察上也成立。
当前 \(O(X/\log X)\) 余量仍远大于最终保留相关判据所需的尺度；
首项抵消与精细上界是不同的证明任务。

## 三、混合块内部的实际正、负合数子块

全混合块最终为负，与内部存在大正子块同时成立。
本轮把这种结构落实到两个明确定义的真实源集合。

取普通素数 \(p\in(2X,3X]\)。合数集合分别取
\[
\mathcal S_{2,X}=
\left\{p_1p_2:
p_1<p_2,\quad
\tfrac32X^{1/2}<p_i\le\tfrac85X^{1/2}\right\},
\tag{3.1}
\]
\[
\mathcal S_{3,X}=
\left\{p_1p_2p_3:
p_1<p_2<p_3,\quad
\tfrac43X^{1/3}<p_i\le\tfrac75X^{1/3}\right\}.
\tag{3.2}
\]
因子均为真正的普通素数。两类合数都落在 \((2X,3X)\)，最终均与
任意固定 \(w<1/3\) 下的 \(W\le X^w\) 互素。

### 3.1 权的正负直接来自准确截断

在这些集合上，\(n\) 的不超过 \(R\) 的除数恰为1及其单个素因子；
每个 \(p_i^2>R\)。因此
\[
\boxed{L_R(n)=h_R-\sum_i\frac{p_i}{p_i-1}h_{R/p_i}.}
\tag{3.3}
\]
统一的 \(h_t=\log t+c_S+O(t^{-1/4})\) 给
\[
\begin{array}{c|c}
\text{真实源}&\text{实际系数}\\ \hline
p\in(2X,3X]&(h_R-\log p)=-\tfrac13\log X+O(1)\\
n\in\mathcal S_{2,X}&L_R(n)=+\tfrac13\log X+O(1)\\
n\in\mathcal S_{3,X}&L_R(n)=-\tfrac13\log X+O(1).
\end{array}
\tag{3.4}
\]
所以半素数混合项最终逐项为负，三素数混合项最终逐项为正。
证明保留真实合数源，没有假设 Möbius 符号随机。

### 3.2 两个实际子块的准确量级

定义
\[
K_{\chi,X}(m,n)
=\int_{X/2}^{2X}\chi(x/X)
\frac{\Omega_x(m)\Omega_x(n)}{x^2}dx
\]
及
\[
M_{j,\chi}(X)
=2\sum_{\substack{2X<p\le3X\\p\ {\rm prime}}}
\sum_{n\in\mathcal S_{j,X}}
(h_R-\log p)L_R(n)K_{\chi,X}(p,n).
\tag{3.5}
\]
原核在 \(5X/4\le x\le3X/2\) 上直接给
\[
K_{\chi,X}(m,n)\ge\frac1{72X}
\qquad(2X\le m,n\le3X).
\tag{3.6}
\]
令 \(I_j^\chi\) 为完整证明中给出的固定紧矩形核积分，则
\[
I_2^\chi\ge\frac1{7200},\qquad
I_3^\chi\ge\frac1{243000}.
\]
对独立遍历的素因子变量逐次部分求和，删除重复因子的费用并除以
真实无序分解的 \(j!\)，得到
\[
\boxed{
M_{2,\chi}(X)
=-\frac49 I_2^\chi\frac X{\log X}
+O(X/\log^2X),}
\tag{3.7}
\]
\[
\boxed{
M_{3,\chi}(X)
=I_3^\chi\frac X{\log^2X}
+O(X/\log^3X).}
\tag{3.8}
\]
这里没有施加固定素数差一类二点关系；所用的是有限个自由素数变量的乘积和。
例如全部充分大的 \(X\) 满足
\[
M_{2,\chi}(X)<-\frac{X}{32400\log X},\qquad
M_{3,\chi}(X)>\frac{X}{486000\log^2X}.
\tag{3.9}
\]
本轮没有数值认证“充分大”的起点。

闭整数的同两个真实子块，与连续版本的差分别为
\[
O\!\left(\frac1{X\log X}\right),\qquad
O\!\left(\frac1{X\log^2X}\right).
\tag{3.10}
\]
因此全部渐近式、严格最终符号和有理安全系数均保留。

### 3.3 对估计方法的具体约束

若把普通素数—保留合数的每一个异源项先取正部，再求和，
这个正预算至少包含(3.8)，故不能满足 \(X^{o(1)}\) 上界。
但将该整个组按原符号相加时，(2.8)已经给出了负的 \(X\) 阶主项。

这两项结果指向同一个后续要求：在实际源组内完成必要的符号相消，
再估计其余量。整个 \(C_{\chi,\mathrm{good}}\) 的正部上界尚未因此取得。
完整定义、统一误差、无序计数、有限真源例和全混合块证明见
arithmetic/ROUGH_ALMOST_PRIME_SIGNS_AND_POSITIVE_BLOCK.md。

## 四、完整能量和混合项的闭整数转移已经支付

### 4.1 正窗：统一绝对误差

对窗口内固定的有限真实源
\[
U_a(x)=\sum_n a_n\Omega_x(n),\qquad
A_a=\sum_{X/2<n<8X}|a_n|,\qquad
S_a=\sum_{X/2<n<8X}a_n^2,
\]
连续与整数配对使用同一 \(\chi\)、同一 \(x^{-2}\) 权和原核真实端点。
本轮证明有限、显式的
\[
\boxed{
|\mathcal P_{\chi,X}^{\mathbb Z}(a,b)
-\mathcal P_{\chi,X}^c(a,b)|
\le\frac{73A_aA_b}{4X^3}
\le146\frac{\sqrt{S_aS_b}}{X^2}.}
\tag{4.1}
\]

关键量是 \(h_n=\Omega_x(n)/x\) 的真实导数跳跃：
\[
\Delta h_n'=
\frac1{x^2},\ -\frac3{x^2},\ \frac2{x^2}
\quad\text{分别在 }n/4,n/2,n.
\tag{4.2}
\]
对 \(q=\chi U_aU_b/x^2\)，完整二阶变差费用由
\[
36+45+42+48+48=219
\]
组成。周期 Bernoulli 核的绝对界为 \(1/12\)，给出 \(219/12=73/4\)。
最后两项支付全部真实折点原子，包括四分点与半整数相位。
两端的正窗一阶 jet 为零，因此零延拓没有额外端点原子。

五个真实中心 \(X/4,X/2,X,2X,4X\) 的覆盖，加上已有的源平方均值，
给 \(S_a=O_{r_0}(X\log X)\)，适用于固定 \(r_0<1\)、\(R\le X^{r_0}\)
的实际 \(F,B,\Delta\) 等源。因此所有这些实际配对的新增误差为
\[
\boxed{O_{r_0}(\log X/X).}
\tag{4.3}
\]
逐源对角的差更小，为 \(O_{r_0}(\log X/X^2)\)。
整个非对角的差于是也为 \(O_{r_0}(\log X/X)\)。

对原 \(G\)，真实源绝对和不超过 \(48X\)，所以全部 \(X\ge1\) 有
\[
\boxed{|E_\chi^{\mathbb Z}(G)-E_\chi^c(G)|\le42048/X.}
\tag{4.4}
\]
同一界分别适用于 \(G_+^2,G_-^2\)。过零处平方正部的一阶导数为0，
没有新增未支付原子。

### 4.2 两个既有参数范围都进入对应的真实整数观察

记
\[
\mathcal B_{X,R,W}=\frac{W^2R^3(X+WR^2)}{X^4}.
\]
第19轮正窗界现在成为
\[
|M_{F,B,\chi}^{\mathbb Z}|
<
230\frac{W^3R^4}{X^3}
+250\mathcal B_{X,R,W}
+\frac{73A_FA_B}{2X^3},
\tag{4.5}
\]
\[
|E_\chi^{\mathbb Z}(F)-E_\chi^{\mathbb Z}(G)|
<
260\frac{W^3R^4}{X^3}
+150\mathcal B_{X,R,W}
+\frac{73(A_F^2+A_G^2)}{4X^3}.
\tag{4.6}
\]
这里 \(M_{F,B}=2\langle F,B\rangle\)，它与第2节的 \(M_{\rm pc}\)
对应不同的真实分组。

| 观察窗口 | 参数条件，\(R\le X^r,\ W\le X^w,\ 0\le w\le r\) | 本轮完成的整数结论 |
|---|---|---|
| 原硬窗口 \([X,2X]\) | \(3r+2w\le2\) | \(M_{F,B}^{\mathbb Z}=o(1)\)，完整 \(E_F^{\mathbb Z}-E_G^{\mathbb Z}=o(1)\) |
| 同一非负正窗 \(\chi\) | \(4r+3w<3\) | 对应正窗混合项及完整能量差都为 \(o(1)\) |

硬窗的证明使用本轮新的梯形转移，两个半端点分别显式支付。
正窗的较大参数区域保持属于它自己的观察。固定家族(2.1)中，
已有 \(X^{-1/12}\) 主费用继续有效，另加 \(O(\log X/X)\)。

完整正窗证明见 sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md；
硬窗证明及各个有限端点费用见
HARD_WINDOWS_AND_CUMULATIVE_ONE_SIDED_ENERGY.md。

## 五、原单侧累计能量：整数与连续只差收敛常数

### 5.1 硬窗口的准确半端点公式

设 \(X,N\) 是整数，\(X<N\le2X\)。对 \(q=U_aU_b/x^2\)，
在硬窗口只需令 \(A=\sum_{X<n<8X}|a_n|,\ B=\sum_{X<n<8X}|b_n|\)。
本轮证明
\[
\boxed{
\sum_{j=X}^Nq(j)
=\int_X^Nq(x)\,dx+\frac{q(X)+q(N)}2+\mathcal R,
\qquad |\mathcal R|\le\frac{4AB}{3X^3}.}
\tag{5.1}
\]
它也适用于两个单侧平方。

每个源的三个折点相邻比值为2，所以在 \((X,2X)\) 内至多出现一个。
光滑二阶费用为 \(14AB/(3X^3)\)，原子总费用至多 \(6AB/X^3\)。
复合梯形的 Peano 核
\[
\mathcal K(x)=\tfrac12\{x\}(1-\{x\}),\qquad0\le\mathcal K\le1/8
\]
于是给出(5.1)的 \(4/3\)。

对原 \(G\)，\(A_G\le47X\)，因此余项小于 \(3000/X\)。
对任一 \(\sigma\in\{+,-\}\)，准确有
\[
\boxed{
\sum_{j=X}^{2X}\frac{G(j)_\sigma^2}{j^2}
=\int_X^{2X}\frac{G(x)_\sigma^2}{x^2}dx
+\frac{G(X)_\sigma^2}{2X^2}
+\frac{G(2X)_\sigma^2}{8X^2}
+\mathcal R_{\sigma,X},\quad
|\mathcal R_{\sigma,X}|<3000/X.}
\tag{5.2}
\]

### 5.2 累计误差绝对可求和

定义
\[
S_\sigma(B)=\sum_{1\le n\le B}\frac{G(n)_\sigma^2}{n^2},
\qquad
I_\sigma(B)=\int_1^B\frac{G(x)_\sigma^2}{x^2}dx.
\]
二幂窗口上的求积费用可求和。更精确地，存在由真实原 \(G\) 确定的
有限常数 \(C_\sigma\)，使全部正整数 \(B\) 满足
\[
\boxed{
S_\sigma(B)
=I_\sigma(B)+C_\sigma
+\frac{G(B)_\sigma^2}{2B^2}
+r_\sigma(B),\qquad
|r_\sigma(B)|\le12000/B.}
\tag{5.3}
\]
常数有准确、绝对收敛的表示
\[
C_\sigma=\frac12G(1)_\sigma^2+
\int_1^\infty\mathcal K(x)\,d\!\left(
\frac{G(x)_\sigma^2}{x^2}\right)'.
\tag{5.4}
\]
这个 Stieltjes 积分包括全部真实导数跳跃；本轮没有新增其数值计算。

当 \(B\ge3594642\)，已有显式界
\[
\frac{|G(B)|}{B}\le
\frac{6\log2}{5\log^2B}+\frac1{2B^2}
\]
使最后的半端点趋零，故
\[
\boxed{
S_\sigma(B)-I_\sigma(B)
=C_\sigma+O(\log^{-4}B)+O(B^{-1})
\longrightarrow C_\sigma.}
\tag{5.5}
\]
两个符号各自成立，全平方也成立。它直接匹配了原本使用的完整整数
单侧累计能量与连续观察，新增费用不改变无界增长指数。

## 六、实际轮积的负次项与准确常数项

令 \(W(z)=\prod_{p\le z}p\)。仍用实际除数概率
\[
\Pr(T_z=t)=\frac{\varphi(W(z))}{W(z)\varphi(t)}
\quad(t\mid W(z)),
\qquad
b_\infty(W(z))=\tfrac12\mathbb E|\log T_z-\log U_z|,
\tag{6.1}
\]
其中 \(T_z,U_z\) 独立。每个素数的选入概率准确为 \(1/p\)。

令 \(D,D'\) 为标准 Dickman 独立变量，
\[
\Phi(t)=\mathbb E e^{it(D-D')}
=\exp\!\left(-2\int_0^t\frac{1-\cos v}{v}dv\right),
\]
\[
c_{\rm D}=\frac1\pi\int_0^\infty\frac{1-\Phi(t)}{t^2}dt,\qquad
g_{\rm D}(0)=\frac1\pi\int_0^\infty\Phi(t)dt.
\tag{6.2}
\]
前轮的严格区间 \(0.38934248<c_{\rm D}<0.38934253\) 沿用原证书。

### 6.1 新定理

记
\[
\mathfrak k
=2\gamma_1+\gamma_E^2+
\sum_p\frac{(3p^2-3p+1)\log^2p}{p^2(p-1)^2},
\qquad a_{\rm D}=\mathfrak k\,g_{\rm D}(0).
\tag{6.3}
\]
\(\gamma_1\) 采用标准 Laurent 约定
\(\zeta(1+s)=s^{-1}+\gamma_E-\gamma_1s+O(s^2)\)，
已对照 NIST DLMF25.2.4–5、25.2.11 核查。[外部来源2]
素数和绝对收敛。

令 \(L=\log z\)。本轮无条件证明
\[
\boxed{
b_\infty(W(z))
=c_{\rm D}L-\frac{a_{\rm D}}L
+O\!\left(\frac{\log L}{L^2}\right).}
\tag{6.4}
\]
并取得严格解析下界
\[
\boxed{\mathfrak k>\frac{479}{900},\qquad
g_{\rm D}(0)>\frac18,\qquad
a_{\rm D}>\frac{479}{7200}>0.}
\tag{6.5}
\]
所以 \(b_\infty(W(z))-c_{\rm D}\log z\to0\)，且对全部充分大的
\(z\)，实际轮积修正严格低于 \(c_{\rm D}\log z\)。

### 6.2 为什么可以保留次项

写
\[
\epsilon(v)=\sum_{p\le e^v}\frac{\log p}{p}-v+c_S,\qquad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\]
前驱已经支付 \(\epsilon(v)=O(v^{-2})\) 及其绝对可积性。实际方差满足
\[
\operatorname{Var}(\log T_z)
=\frac{L^2}{2}-\mathfrak k+O(L^{-1}),
\quad
\mathfrak k=\int_0^\infty\epsilon(v)\,dv+
\sum_p\frac{\log^2p}{p^2}.
\tag{6.6}
\]
Euler 乘积与 Laurent 展开再把这一常数识别成(6.3)。
保留 \(p=2,3\) 的正项，配合初等的 \(\gamma_1\) 下界，即得到(6.5)。

实际差变量的特征函数仍是完整有限乘积
\[
\Phi_z(t)=\prod_{p\le z}
\left[1-\frac{2(p-1)}{p^2}
\{1-\cos(t\log p/L)\}\right].
\tag{6.7}
\]
本轮把必要的频率支付分为三个范围：

| 频率范围 | 关键控制 |
|---|---|
| \(0\le t\le L\) | \(\log\Phi_z-\log\Phi=\mathfrak k(t/L)^2+O((t/L)^3+(t/L)^2/L)\) |
| \(L\le t\le L^3\) | \(\Phi_z(t)\le6561(900+t/L)/L^2\)，由实际素数乘积和 \(\epsilon\) 尾推出 |
| \(t>L^3\) | 保留 \(0\le\Phi_z\le1\)，二阶缩放后的尾积分至多 \(1/L\) |

结合 \(\Phi(t)=O(t^{-2})\)，得到
\[
L^2\int_0^\infty\frac{\Phi_z(t)-\Phi(t)}{t^2}dt
=\pi\mathfrak k\,g_{\rm D}(0)+O(\log L/L),
\]
再由绝对差 Fourier 公式得到(6.4)。
低频对数只在因子严格为正的区间使用，高频允许原有限乘积出现零因子。
这个证明保留了无穷积分尾；未将固定频率的展开直接当成可积的二阶极限。

### 6.3 两个真实源量的常数项随之确定

现在对另一个已经固定的实际家族
\[
R=\lfloor X^{3/4}\rfloor,\qquad z=(\log X)/80,\qquad
W=W(z)\le X^{1/16},
\]
令
\[
I=12-16\log2,\quad d=I\log2,\quad
\tau=\log((\log X)/80).
\]
该家族用于已支付的坏块能量和对角；它与(2.1)的混合项家族各自使用。
已有全部误差比固定负幂 \((\log\log X)^{-m}\) 更小，所以(6.4)给
\[
\boxed{
C_W^{\rm bad}(X)
=-dc_{\rm D}\tau+\frac{da_{\rm D}}{\tau}
+O(\log\tau/\tau^2),}
\tag{6.8}
\]
\[
\boxed{
D_W^{\rm good}(X)
=\frac d4\log X-dc_{\rm D}\tau-dc_S
+\frac32I(\log2)^2+\frac{da_{\rm D}}{\tau}
+O(\log\tau/\tau^2).}
\tag{6.9}
\]
因此准确常数项为
\[
\lim_{X\to\infty}
\{C_W^{\rm bad}(X)+dc_{\rm D}\log\log X\}
=dc_{\rm D}\log80,
\tag{6.10}
\]
\[
\lim_{X\to\infty}
\{D_W^{\rm good}(X)-\tfrac d4\log X
+dc_{\rm D}\log\log X\}
=dc_{\rm D}\log80-dc_S+\tfrac32I(\log2)^2.
\tag{6.11}
\]
对应的闭整数版本同样成立。完整证明见
diagonal/DICKMAN_SECOND_ORDER_AND_TRUE_SOURCE_CONSTANTS.md。

## 七、剩余无界目标与本轮证据范围

对(2.1)的真实保留源，令
\[
C_k^{\mathbb Z}=E_{\chi,X_k}^{\mathbb Z}(F_k)
-D_{\chi,X_k}^{\mathbb Z}(F_k).
\]
本轮已将前驱判据完整转移到这个实际闭整数对象：
\[
\boxed{
\mathrm{RH}
\iff (C_k^{\mathbb Z})_+=2^{o(k)}
\iff \sup_k(C_k^{\mathbb Z})_+<\infty
\iff C_k^{\mathbb Z}\le0\quad\text{最终}.}
\tag{7.1}
\]
这里 \(2^{o(k)}\) 表示 \(\log(1+A_k)/k\to0\)。
正向使用 RH 下原 \(G=O(\sqrt x)\) 与已付能量误差；
反向使用非负能量 \(E\le D+C_+\)、\(D=O(\log X)\)
以及同一原 \(G\) 的相邻正窗覆盖。跨窗时没有把两个不同参数的 \(F_k\)
当成同一个固定函数。

**真正尚未取得的是(7.1)右侧对实际普通素数与保留合数的无界上界。**
整个 pc 块的负首项已经确定；还需要在三种大块相加后控制足够小的实际余量。
先对所有局部块取正部，会失去本轮已明确展示的必要抵消。
原负节点数量节省、实际帽混合亏缺及真实骨架锚点的开放状态继续保留。

### 有限证据与复算

统一入口 replay.py 只生成本轮新证据，读取12份固定前驱文件作绑定。
四类新证据为：

| 分支 | 本轮固定输入与实际核验 |
|---|---|
| 硬窗与单侧平方 | \(\Omega_x(4)-\Omega_x(6)\)、\([2,4]\)、零点 \(18/7\)，两侧积分、闭整数及梯形和、导数原子与 Peano 恒等式 |
| 真实算术子块 | \(R=11,W=2\)，\(165=3\cdot5\cdot11\)、素数167，双路有限权、四个原核有理值和正异源项下界 |
| 实际轮积次项 | \(W=30\) 的64个有序除数对，直接二阶/四阶矩及第四累积量，Euler 多项式与全部有理常数支付 |
| 正窗整数化 | 单源4，以及双源3、5；四个分数折点的真实相位、正负导数原子与完整二阶公式 |

其中真实算术样例得到
\[
L_{11}(165)=-17/6,\qquad L_{11}(167)=113/30,
\]
并证明其一个实际异源正项
\[
>\frac{705109}{423244800}.
\]
这是一项真实源相关证据，不是负 \(G\) 示例。
轮积第四累积量准确为
\[
-\tfrac14\log^42-\tfrac4{27}\log^43+\tfrac8{625}\log^45,
\]
所有混合项为0。

一次统一入口新增23次符号定积分调用，其中硬窗6次、正窗17次；
轮积分支执行1344次有理矩系数更新及36次矩乘积更新。
算术样例只试除到11的有限表与167，未进行原 \(G\) 的素数前缀筛。
旧主程序、原 \(c_{\rm D}\) 积分、新认证素数对数及零点查询均为0。
生成次数、实际发生的符号表示修正和文稿排版修正分别保存在各 TASK_RECORD。

本轮实际统一复算一次，四类新证据全部达到 BYTE_EXACT，整体状态 PASS。
最终统一复算状态及逐字比较见 REPLAY_RESULT.json；
作者实际核查范围见 AUTHOR_CHECKS.md 及分支核查文件。
作者团队核对不作为正式独立 Review。历史正式失败
NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED 保持原状态。

## 八、完整交付与来源

完整包保留本轮全部证明、程序、准确输出、任务记录、作者核查和来源绑定，
并完整嵌入632文件的冻结第19轮包及其所有更早依赖。
运行方式见 README.md；不需要从网络重新寻找科学输入。
Source、Activity和全局进展记录各据实际不可变读回保存于包内 publication。

外部来源只承担所引用的经典输入，本轮新结论由所列证明推导：

1. Pierre Dusart, *Estimates of Some Functions Over Primes without R.H.*,
   arXiv:1002.0442v1，Theorem5.2（原文第4页）。
   <https://arxiv.org/pdf/1002.0442>
2. NIST Digital Library of Mathematical Functions，§25.2，
   公式25.2.4、25.2.5和25.2.11：Laurent 展开、Stieltjes 定义与 Euler 乘积。
   <https://dlmf.nist.gov/25.2>
3. 第19轮已核的 Axler 素数和误差及全部证明依赖，
   精确文件和 SHA256 见 REPLAY_DEPENDENCIES.json 与冻结前驱来源记录。

最集中的下一步是对真实保留相关作保留符号的联合估计，
在已确定的三种 \(X\) 阶首项及具体合数子块之间支付抵消后的余量。
本轮给出的整数化定理保证这类连续算术进展可以带着明确误差接回原整数目标。
