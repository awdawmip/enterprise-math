# 硬窗口的准确半端点、完整混合项与单侧累计能量

日期：2026-12-05（Asia/Hong_Kong）。作者：root / EM-DIRECT-E7559A。
科学前驱：第19轮 Source d2fc8b90e253be1a6e9740e826b3bbb4d9fa4ac4。
本稿沿用 P000 / Heartbeat X6 固定轴辅助标量观察、原核、完整整数及合数背景、
普通素数、倒数权与真实端点。以下属于作者证明和准确有限核验。

## 1. 完整双线性的梯形转移

设 \(X\ge1\) 为整数，\(X<N\le2X\) 为整数。在这个窗口固定有限真实源
\[
U_a(x)=\sum_n a_n\Omega_x(n),\qquad U_b(x)=\sum_n b_n\Omega_x(n),
\]
且令
\[
A=\sum_{X<n<8X}|a_n|,\quad B=\sum_{X<n<8X}|b_n|,
\qquad S_a=\sum_{X<n<8X}a_n^2,\quad S_b=\sum_{X<n<8X}b_n^2.
\]
端点源 \(n=X,8X\) 在本区间上的贡献恒为零。
记 \(q=U_aU_b/x^2\)，并定义
\[
\operatorname{Trap}_{X,N}(q)
=\frac{q(X)+q(N)}2+\sum_{j=X+1}^{N-1}q(j).
\]

**定理1。** 无条件有
\[
\boxed{\left|\operatorname{Trap}_{X,N}(q)-\int_X^Nq(x)\,dx\right|
\le\frac{4AB}{3X^3}
\le\frac{28\sqrt{S_aS_b}}{3X^2}.}
\tag{1}
\]
同一结论适用于 \(q=U_a(x)_+^2/x^2\) 或 \(U_a(x)_-^2/x^2\)，
此时将 \(AB\) 换成 \(A^2\)。其中 \(u_-=\max(-u,0)\)。

因此完整闭整数和准确满足
\[
\boxed{\sum_{j=X}^Nq(j)
=\int_X^Nq(x)\,dx+\frac{q(X)+q(N)}2+\mathcal R,\quad
|\mathcal R|\le\frac{4AB}{3X^3}.}
\tag{2}
\]
两个半端点是公式的组成部分，不能从一般带符号源中直接删除。

### 1.1 二阶测度与全部真实折点

写 \(h_n(x)=\Omega_x(n)/x\)，准确有
\[
h_n(x)=
\begin{cases}
4/n-1/x,&n/4<x\le n/2,\\
2/x-2/n,&n/2<x<n,\\
0,&\text{其他}.
\end{cases}
\tag{3}
\]
它连续，而且在光滑段
\[
|h_n|\le x^{-1},\quad |h_n'|\le2x^{-2},\quad |h_n''|\le4x^{-3}.
\]
在 \(x=n/4,n/2,n\) 的一阶导数跳跃依次为
\[
x^{-2},\qquad -3x^{-2},\qquad 2x^{-2}.
\tag{4}
\]
这三个位置的相邻比值为2，所以在开区间 \((X,N)\subseteq(X,2X)\)
内每个源至多出现一个折点。若两个折点恰为窗口端点，
它们仍不属于开区间，下面的求积核在这些整数端点准确为0。

令 \(u=U_a/x,\ v=U_b/x\)。光滑部分满足
\[
|(uv)''|\le16ABx^{-4}.
\]
因此
\[
\int_X^N |q''_{\rm ac}(x)|\,dx
\le16AB\int_X^{2X}x^{-4}dx
=\frac{14AB}{3X^3}.
\tag{5}
\]
在一个真实折点，
\[
\Delta q'=v\,\Delta u'+u\,\Delta v'.
\]
先合并同位置各源的跳跃，再取绝对值。由每源内部至多一个折点以及
其跳跃绝对系数至多3，两个方向的全部原子费用之和不超过
\[
\frac{3AB}{X^3}+\frac{3AB}{X^3}=\frac{6AB}{X^3}.
\tag{6}
\]
于是
\[
\operatorname{TV}_{(X,N)}(Dq')
\le\frac{32AB}{3X^3}.
\tag{7}
\]

对单侧平方，每段 \(u\) 都是常数加常数除以 \(x\)，所以每段至多一个非平凡零点。
在新增过零点，\(u_\pm^2\) 的一阶导数两侧迹均为0，没有新增原子。
在原核折点，其原子由 \(2|u|\,|\Delta u'|\) 支付；
光滑二阶上界仍不超过 \(16A^2x^{-4}\)。故(7)的平方版本成立。

### 1.2 复合梯形的准确 Peano 公式

定义连续周期函数
\[
\mathcal K(x)=\frac12\{x\}(1-\{x\}),\qquad 0\le\mathcal K\le\frac18.
\]
在每个整数单元两次分部积分，并保留内部的真实导数原子，得到
\[
\operatorname{Trap}_{X,N}(q)-\int_X^Nq(x)\,dx
=\int_{(X,N)}\mathcal K(x)\,dq'(x).
\tag{8}
\]
单元端点的 \(\mathcal K\) 为0，其导数左右端分别为 \(1/2,-1/2\)，
恰产生梯形的两个半权。整数内部原子的系数为0，分数折点使用其真实相位。
(7)、(8)证明(1)第一式。活跃源数不超过 \(7X\)，
所以 \(A^2\le7XS_a,\ B^2\le7XS_b\)，证明第二式。

## 2. 原 G 的两个单侧平方：显式 \(3000/X\) 费用

原源系数为 \(a_n=1-\mathbf1_{\{n\ {\rm prime}\}}\log n\)。
沿用已经证明的 \(\vartheta(t)\le5t\)，有
\[
A_G\le7X+\vartheta(8X)\le47X.
\]
故对全平方以及任一单侧平方，(2)的余项满足
\[
|\mathcal R|\le\frac{8836}{3X}<\frac{3000}{X}.
\tag{9}
\]
令 \(q_\sigma(x)=G(x)_\sigma^2/x^2\)，\(\sigma=+,-\)。在 \(N=2X\) 时，
\[
\boxed{
\sum_{j=X}^{2X}\frac{G(j)_\sigma^2}{j^2}
=\int_X^{2X}\frac{G(x)_\sigma^2}{x^2}dx
+\frac{G(X)_\sigma^2}{2X^2}
+\frac{G(2X)_\sigma^2}{8X^2}
+\mathcal R_{\sigma,X},\quad
|\mathcal R_{\sigma,X}|<3000/X.}
\tag{10}
\]

第19轮已支付的 Dusart 输入给：当 \(X\ge3594642\)，对 \(x\in[X,2X]\)，
\[
\frac{|G(x)|}{x}\le
\alpha_X:=\frac{6\log2}{5\log^2X}+\frac1{2X^2}.
\tag{11}
\]
于是完整闭整数能量与连续能量的差位于
\[
-3000/X\le E^{\mathbb Z}_{X,\sigma}-E^c_{X,\sigma}
\le\alpha_X^2+3000/X.
\tag{12}
\]
这是一项无条件趋零的绝对误差；没有先假设能量自身有界。

## 3. 全部整数累计能量只差一个收敛常数

对整数 \(B\ge1\)，定义原来的累计对象
\[
S_\sigma(B)=\sum_{1\le n\le B}\frac{G(n)_\sigma^2}{n^2},
\qquad I_\sigma(B)=\int_1^B\frac{G(x)_\sigma^2}{x^2}dx.
\]
记
\[
Q_\sigma(B)
=S_\sigma(B)-I_\sigma(B)-\frac{q_\sigma(1)+q_\sigma(B)}2.
\]
把 \([1,B]\) 分成完整二幂窗口和最后一个整数短段；
每段使用(8)、(9)，得
\[
|Q_\sigma(B)|<6000.
\tag{13}
\]
同样的二幂分解证明
\[
\int_1^\infty \mathcal K(x)\,dq_\sigma'(x)
\]
绝对收敛。更具体地，若 \(2^m\le B<2^{m+1}\)，尾段和余下完整窗口的
总求积误差绝对值不超过
\[
\frac{3000}{2^m}+\sum_{j=m+1}^\infty\frac{3000}{2^j}
=\frac{6000}{2^m}\le\frac{12000}{B}.
\tag{14}
\]
第一项在末段直接限制同一个二阶总变差测度即可；不要求末段左端为二幂。

定义有限实常数
\[
C_\sigma=\frac12q_\sigma(1)
+\int_1^\infty\mathcal K(x)\,dq_\sigma'(x).
\tag{15}
\]
因此无条件、对全部整数 \(B\ge1\) 有
\[
\boxed{
S_\sigma(B)
=I_\sigma(B)+C_\sigma+\frac{G(B)_\sigma^2}{2B^2}
+r_\sigma(B),\qquad |r_\sigma(B)|\le12000/B.}
\tag{16}
\]
由(11)，
\[
\boxed{S_\sigma(B)-I_\sigma(B)\longrightarrow C_\sigma,\qquad
S_\sigma(B)-I_\sigma(B)
=C_\sigma+O(\log^{-4}B)+O(B^{-1}).}
\tag{17}
\]
同样结论适用于全平方。这里的 \(C_\sigma\) 由真实原 G 确定，
本轮未给它新增数值近似。无界能量的增长指数因此可在这两个观察中直接互换，
累计转移不再需要每窗增长的误差预算。

## 4. 原硬窗口混合支付进入全部整数输出

沿用第18–19轮实际 \(L_R,F_{R,W},B_{R,W},\Delta_R\)。
本节取整数 \(X\ge3594642\)，在每窗固定平方自由整数 \(2\le W\le R<X\)，
有 \(G=F+B-\Delta\)。
令 \(e=F-G=\Delta-B\)，并令 \(A_F,A_B,A_G\) 为第1节的实际源绝对和。

前驱实际整数倍源系数满足 \(V=\sum_\ell\ell|e_\ell|<8R^2W^2\)，
故
\[
|B(x)|\le V/(2x)<4R^2W^2/x.
\tag{18}
\]
对 \(\Delta\) 的准确 Bernoulli 表示，
\[
\Delta(x)=\frac1{2x}\int S_\Delta(xu)\,d\nu(u),\quad
\|\nu\|_{\rm TV}=6,\quad
\|S_\Delta\|_\infty\le\frac16\sum_{2\le q\le R}\frac{q^2}{\varphi(q)}
<\frac5{12}R^2.
\]
最后一步使用前驱 \(\sum_{q\le R}q/\varphi(q)<(5/2)R\)。
所以
\[
|\Delta(x)|<\frac{5R^2}{4x},\qquad
|e(x)|<5R^2W^2/x.
\tag{19}
\]
在 \([X,2X]\) 记
\[
b_X=5R^2W^2/X^2,\qquad d_X=4R^2W^2/X^2,
\]
则 \(|F/x|\le\alpha_X+b_X,\ |B/x|\le d_X\)。

令 \(M^\bullet=2\langle F,B\rangle^\bullet_{[X,2X]}\)。
由(2)，完整闭整数混合项的新增费用为
\[
\boxed{|M^{\mathbb Z}-M^c|
\le 2(\alpha_X+b_X)d_X+\frac{8A_FA_B}{3X^3}.}
\tag{20}
\]
完整能量差的新增费用为
\[
\boxed{|(E_F^{\mathbb Z}-E_G^{\mathbb Z})-(E_F^c-E_G^c)|
\le2\alpha_Xb_X+b_X^2+\frac{4(A_F^2+A_G^2)}{3X^3}.}
\tag{21}
\]
两式中的首项分别来自真实半端点，没有把硬窗端点当作正窗零边界。

第18–19轮真实平方均值的四中心覆盖，对每个固定 \(r_0<1\)、
\(R\le X^{r_0}\)，给 \(S_F,S_B=O_{r_0}(X\log X)\)；
于是(20)、(21)最后的求积费用均为 \(O_{r_0}(\log X/X)\)。

对固定 \(r>0,\ 0\le w\le r\)，若
\[
\boxed{3r+2w\le2,\qquad R\le X^r,\quad W\le X^w,}
\tag{22}
\]
则 \(r+w\le4/5\)，所以 \(b_X,d_X=O(X^{-2/5})\)。
将(20)、(21)接到第19轮连续硬窗定理，完整得到
\[
\boxed{M^{\mathbb Z}=o(1),\qquad E_F^{\mathbb Z}-E_G^{\mathbb Z}=o(1).}
\tag{23}
\]
原连续硬窗的闭边界 \(3r+2w=2\) 仍由其 \(\log^{-2}X\) 费用支付。
例如 \(R=\lfloor X^{1/2}\rfloor,\ W=W((\log X)/20)\le X^{1/4}\)
的同一真实家族也得到全部整数版本。

本轮另一分支的正窗区域 \(4r+3w<3\) 只对其声明的正窗成立。
式(20)并未提高连续硬窗中仍须支付的一次原函数费用。

## 5. 新最小样例与复算范围

在扩展执行前写定新预测：取 \(X=2,\ g(x)=\Omega_x(4)-\Omega_x(6)\)。
从原核定义准确得到
\[
g(x)=3-7x/6\ (2\le x\le3),\qquad
g(x)=-x/6\ (3\le x\le4),
\]
唯一内部零点为 \(18/7\)。对应的连续两个单侧平方积分是
\[
\int_2^4(g/x)_+^2dx=16/9-7\log(9/7),\qquad
\int_2^4(g/x)_-^2dx=10/9-7\log(7/6).
\]
闭整数和依次为 \(1/9,1/18\)，梯形和依次为 \(1/18,1/24\)。
负侧平方在3的一阶导数跳跃为 \(-1/9\)，过零点没有导数原子。
在二阶周期 Bernoulli 写法中，3处的原子项为 \(+1/108\)；
在(8)的 Peano 写法中，其整数相位核值为0，剩余端点导数项承担差额。
两个写法具有不同边界约定，没有把它们的原子项混用。

该新预测已由直接符号积分和有理整数求和准确核对，
保存在 minimal_probe.json；统一 replay.py 将其作为同一入口内的必要样例复算。
本稿没有新算任何原 G 值、素数前缀或零点。
