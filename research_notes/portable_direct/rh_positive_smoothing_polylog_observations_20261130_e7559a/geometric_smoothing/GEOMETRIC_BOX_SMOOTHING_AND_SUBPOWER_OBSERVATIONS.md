# 几何盒宽正乘法平均：有限层截断与次幂观察数

日期：2026-11-30。作者：EM-DIRECT-E7559A / TASK_RESEARCH。
固定科学前驱：第12轮 Source `11b17f47212ecdbc90b65e8951e4f15ff5c897d8`。
范围：P000 / Heartbeat X6 固定原生轴上的辅助标量观察；本稿是作者解析推导及
参数复算，不是独立 Review，不生成新的正式 Result。

## 0. 结论与依赖

本稿构造一个**新的固定非负算术核**，它是原调和梯形核的正乘法平均。
在二幂窗口 \(X=2^k\) 中，只需

\[
J_k=k,\qquad m_k=\lceil\sqrt{2k}\rceil,\qquad
q_k=2^{2m_k+3},\qquad N_k=m_kq_k
=\exp(O(\sqrt{\log X}))=X^{o(1)}
\tag{0.1}
\]

层、阶和复合子段，便可用整数中心、严格正有理权取得与 RH 等价的单侧能量
判据。这里的 \(J_k\) 是每次平均所保留的盒数，\(N_k\) 是外层观察次数上界；
**它们不是完整源取得成本或端到端运行时间**。一个观察本身仍是有限层平均后的
真实算术和。\(J_k\) 维积分、其等价有限和及覆盖至 \(16X\) 的源取得均须另计。

所需前驱科学事实如下，未在本稿重新宣称为新增结果：

1. 原核及普通素数亏缺为
   \[
   \Omega_x(n)=
   \begin{cases}2-2x/n,&x<n\le2x,\\
   4x/n-1,&2x<n<4x,\\0,&\text{其他},\end{cases}
   \qquad G(x)=\sum_{n\ge1}\Omega_x(n)
       -\sum_{p\ {\rm prime}}\Omega_x(p)\log p.
   \tag{0.2}
   \]
   全部整数背景、真实 \(1/n\)、高次素数幂的返回支付均保留。
2. 第11轮证明 \(G(x)=0\) 于 \(0<x\le1/4\)，且全正轴上
   \[
   |G(y)-G(x)|\le L_0|y-x|,
   \qquad L_0=24\log2\,(2+\log2).
   \tag{0.3}
   \]
   将 \(G(0)=0\) 后，特别有 \(|G(x)|\le L_0x\)。
3. 对 \(\Re s>1\)，完整 Mellin 身份为
   \[
   \int_0^\infty G(x)x^{-s-1}\,dx=K(s)D(s),
   \quad K(s)=\frac{2(2^s-1)(2^{s-1}-1)}{s(s-1)},
   \quad D(s)=\zeta(s)+\frac{\zeta'(s)}{\zeta(s)}+P_{\rm pp}(s).
   \tag{0.4}
   \]
   \(P_{\rm pp}\) 在 \(\Re s>1/2\) 全纯；右边在每个实 \(s>1/2\)
   处全纯，在每个 \(1/2<\Re\rho<1\) 的非平凡零点处有非零留数。
4. 令 \(\Theta=\sup_\rho\Re\rho\)、\(\kappa=2\Theta-1\)。第12轮证明
   \(|G(x)|\le Cx^\Theta\)；上确界无须取得。RH 下有严格渐近正余量
   \(\liminf G(x)/\sqrt x\ge\delta_*>0\)。第12轮已有全实数有限区间结论
   \(G(x)>\sqrt x/50\) 于 \(1\le x\le T=3\cdot10^{19}\)。

本稿的前驱文件为 `research_round11/laplace_deficit/ONE_HARMONIC_TRAPEZOID_AND_RH.md`
及 `research_round12/SPECTRAL_EXPONENT_AND_EXCEPTION_COUNTS.md`。

## 1. 几何宽度、固定核和有理支持常数

令 \(V_j\) 相互独立且在 \([0,1]\) 均匀分布，定义

\[
a_j=2^{-j-1},\quad h_j=\log(1+a_j),\quad
U_J=\sum_{j=1}^Jh_jV_j,\quad U=\sum_{j=1}^\infty h_jV_j,
\quad S=\sum_{j\ge1}h_j<\frac12.
\tag{1.1}
\]

由于尾和被确定性收敛级数支配，\(U_J\to U\) 对所有样本一致成立。置

\[
F_J(x)=\mathbb E G(xe^{U_J}),\qquad
F(x)=\mathbb E G(xe^U),\qquad R_\infty=e^S.
\tag{1.2}
\]

令 \(\widetilde\Omega_x(n)=\mathbb E\Omega_{xe^U}(n)\)，有限层核同理。
则 \(0\le\widetilde\Omega_x(n)\le1\)，且

\[
F(x)=\sum_n\widetilde\Omega_x(n)
 -\sum_p\widetilde\Omega_x(p)\log p.
\tag{1.3}
\]

对每个固定 \(x\)，这些和均有限，所以交换期望与和无需额外收敛假设。

除 \(R_\infty<2\) 外，还有一个精确有理上界。前四项乘积为

\[
R_4=\frac54\frac98\frac{17}{16}\frac{33}{32}
=\frac{25245}{16384},\qquad
S-S_4<\sum_{j>4}2^{-j-1}=\frac1{32}.
\]

利用 \(e^u\le(1-u)^{-1}\) 于 \(0\le u<1\)，有

\[
\boxed{R_\infty<\frac{25245}{15872}<\frac85.}
\tag{1.4}
\]

因此每个有限层或无限层核的源支撑均包含于
\([x,(32/5)x]\)；中心遍历 \([X,2X]\) 时，总源范围包含于
\([X,(64/5)X]\)。统一匹配上端取 \(B=16X\) 足够。
这扩大了原 \(G\) 的乘法支持，不能称为原 \(G\) 的同核观察。

正平均还立即继承前驱的有限严格正区间：所有 \(J\ge0\) 及无限层均满足

\[
F_J(x)>\frac{\sqrt x}{50},\qquad F(x)>\frac{\sqrt x}{50},
\qquad 1\le x\le\frac58T=1.875\cdot10^{19}.
\tag{1.5}
\]

这里没有进行新的大源计算，只是用 \(xe^U<T\) 逐点应用已有全实数结论。

## 2. 对数变量的任意阶导数

令 \(g(t)=G(e^t)\)、\(f(t)=F(e^t)\)。记盒平均算子
\(B_hg(t)=h^{-1}\int_0^h g(t+u)\,du\)。对每个固定 \(r\)，先用前 \(r\)
个盒积分，再留下独立尾平均。连续函数经 \(r\) 个盒平均后可微 \(r\) 次，且

\[
f^{(r)}(t)=\frac1{\prod_{j=1}^rh_j}
\sum_{\epsilon\in\{0,1\}^r}(-1)^{r-|\epsilon|}
\mathbb E_{>r}g\!\left(t+\sum_{j\le r}\epsilon_jh_j+U_{>r}\right).
\tag{2.1}
\]

所有参数都位于 \([t,t+S]\)。由
\(h_j\ge a_j/(1+a_j)\ge2^{-j-2}\)，得到

\[
\boxed{|f^{(r)}(t)|\le L_0e^{t+S}A_r,
\qquad A_r=2^{r(r+7)/2},\qquad r\ge0.}
\tag{2.2}
\]

于是 \(f\in C^\infty(\mathbb R)\)。这里没有把有限层 \(F_J\) 当作无限可微；
后面的求积误差对固定无限层 \(F\) 证明，再明确支付 \(F_J-F\)。

对 \(g_s(t)=f(t)e^{-st}\)、\(\sigma=\Re s\)，Leibniz 系数具有与阶数无关的界：

\[
\binom r\ell\frac{A_{r-\ell}}{A_r}\le\frac{4^{-\ell}}{\ell!},
\qquad0\le\ell\le r.
\tag{2.3}
\]

当 \(r\ge1\) 时，左边不超过
\(r^\ell 2^{-r\ell-7\ell/2+\ell^2/2}/\ell!\)，再用
\(\ell\le r\)、\(r2^{-r/2}\le2\) 即得；\(r=0\) 直接成立。
因此

\[
\boxed{|g_s^{(r)}(t)|\le L_0e^S e^{(1-\sigma)t}
A_r e^{|s|/4}.}
\tag{2.4}
\]

对任意紧集 \(K\subset\mathbb C\)，在 \(t\in[kL,(k+1)L]\)、\(L=\log2\) 上，

\[
|g_s^{(r)}(t)|\le C_K X^{1-\sigma}A_r,\quad X=2^k,
\quad C_K=L_0e^S\max_{s\in K}e^{|s|/4}2^{\max(1-\Re s,0)}.
\tag{2.5}
\]

**网格参数不依赖复数 \(s\)**。紧集只影响证明中的常数，这保证后面的观察
级数是一项固定的 Dirichlet 级数，而不是随 Mellin 参数改选的数据。

## 3. 正复合 Gauss 观察及显式误差

### 3.1 使用的标准求积事实及其简证

\(m\) 点 Gauss–Legendre 求积的节点严格位于区间内部，权均严格为正，且
精确积分次数至多 \(2m-1\) 的多项式。可直接由正测度正交多项式证明：
次数 \(m\) 的正交多项式具有 \(m\) 个简单内点根；多项式除法将次数
\(\le2m-1\) 的多项式分成正交项和插值余项，给出精确性。
Lagrange 基函数 \(l_i\) 的权为 \(\lambda_i=\int l_i\)，由精确性又等于
\(\int l_i^2>0\)。常数函数给出权之和等于区间长度。
标准出处：NIST DLMF §3.5(v), <https://dlmf.nist.gov/3.5#v>。

对长度 \(\delta\) 的子段，在中点作 \(2m-1\) 次 Taylor 展开。积分余量和
正权求积余量分别被 \(\delta M(\delta/2)^{2m}/(2m)!\) 控制，故复值函数也有
总误差上界 \(2\delta M(\delta/2)^{2m}/(2m)!\)。这里只使用模长估计，
不使用只对实值函数成立的“某点处导数”余项。

### 3.2 本稿的固定参数

将对数窗口 \([kL,(k+1)L]\) 均分为 \(q=q_k\) 段，每段作 \(m=m_k\) 点求积。
令所有节点为 \(t_{ki}\)，\(x_{ki}=e^{t_{ki}}\)，原权为 \(w_{ki}>0\)。则
\(\sum_iw_{ki}=L\)。对每个 \(s\in K\)，由(2.5)，

\[
\left|\int_{kL}^{(k+1)L}f(t)e^{-st}\,dt
 -\sum_iw_{ki}F(x_{ki})x_{ki}^{-s}\right|
\le2LC_KX^{1-\sigma}
\left(\frac{L}{2q}\right)^{2m}\frac{A_{2m}}{(2m)!}.
\tag{3.1}
\]

取(0.1)。因为 \(L<1\)、\((2m)!\ge1\)，而

\[
2^{-2m}q^{-2m}A_{2m}
=2^{2m^2+5m-2m(2m+3)}
=2^{-2m^2-m}\le2^{-4k}=X^{-4},
\tag{3.2}
\]

得到逐窗 Mellin 误差

\[
\boxed{|\text{误差}_k(s)|\le2LC_KX^{-3-\sigma}.}
\tag{3.3}
\]

逐窗误差之和局部一致收敛于 \(\Re s>-3\)，所以在该半平面全纯。
观察次数为 \(N_k=m_k2^{2m_k+3}\)，确为 \(X^{o(1)}\)。显式常数没有优化；
在小窗口中 \(N_k\) 可以超过整数位置数，不作实际加速声明。同窗重复中心
可合并，但本稿的定义保留带权观察项，故不依赖合并。

### 3.3 严格正有理权

归一化原权 \(p_{ki}=w_{ki}/L\)，使 \(\sum_ip_{ki}=1\)。取

\[
M_k=2^{4k+\lceil\log_2N_k\rceil+2}\ge4N_kX^4.
\tag{3.4}
\]

这些归一化权为代数数，公共长度 \(L\) 已消去。
为每个正数 \(p_{ki}\) 取得宽度 \(\le1/M_k\) 的有理包围 \([l_i,u_i]\)，置
\(a_i=\lceil M_ku_i\rceil\ge1\)、\(A=\sum_ia_i\)、\(\widehat p_{ki}=a_i/A\)。
则所有 \(\widehat p_{ki}\) 严格为正且总和为1，并且

\[
\sum_i|\widehat p_{ki}-p_{ki}|\le\frac{4N_k}{M_k}\le X^{-4}.
\tag{3.5}
\]

证明：\(a_i/M_k-p_{ki}\in[0,2/M_k]\)；将总质量归一化多支付同一总误差。
于是将 \(w_{ki}\) 替成 \(L\widehat p_{ki}\)，对 Mellin 窗口造成的误差也是
\(O_K(X^{-3-\sigma})\)。单个有理权的分子分母表示长度为 \(O(k)\) 位。
认证 Gauss 代数节点、权和有限指数的取得成本并不因“存在有理包围”而省略；
这里给出所需精度和表示长度，不宣称已经执行大规模节点计算。

## 4. 非消去的完整 Mellin 乘子

正平均的乘子为

\[
P(s)=\mathbb E e^{sU}
=\prod_{j=1}^\infty\frac{e^{sh_j}-1}{sh_j}.
\tag{4.1}
\]

每个因子在 \(s=0\) 取可去值1。在任意紧集上，因子为 \(1+O_K(h_j)\)，
\(\sum h_j<\infty\) 保证乘积局部一致收敛为整函数。
当 \(\Re s>0\) 时每个因子非零；尾部对数绝对收敛，所以乘积也非零。
有限乘积同样如此。特别地，任何原有 \(\Re\rho>1/2\) 零点的非零留数均不消失。

对 \(\Re s>1\)，变量替换 \(y=xe^U\) 并绝对收敛交换积分得到

\[
\int_0^\infty F(x)x^{-s-1}\,dx=P(s)K(s)D(s).
\tag{4.2}
\]

由于 \(F(x)=0\) 于 \(0<x\le1/(4R_\infty)\)，减去 \(x<2\) 的有限积分
只引入整函数。因而从 \(k=1\) 开始的二幂窗覆盖 \([2,\infty)\) 与完整 Mellin
身份具有同样的半平面极点和实轴正则性。有限初始窗口的选择不影响结论。

## 5. 只保留 \(J=k\) 层并取得整数中心

尾部宽度为

\[
0\le U-U_J\le\sum_{j>J}h_j<2^{-J-1}.
\tag{5.1}
\]

由(0.3)、\(|e^u-e^v|\le e^S|u-v|\)，有

\[
|F(x)-F_J(x)|\le L_0xR_\infty2^{-J-1}
<\frac45L_0x2^{-J}.
\tag{5.2}
\]

每个 \(F_J\) 的全局 Lipschitz 常数不超过 \(R_\infty L_0<(8/5)L_0\)。
因此在 \([X,2X]\) 取 \(J=k\)，截断误差小于 \((8/5)L_0\)。

为避免判定某个超越节点是否极近半整数，先取得 \(x_{ki}\) 的误差不超过
\(1/4\) 的有理近似，再将该有理数取最近整数 \(n_{ki}\)。这样

\[
X\le n_{ki}\le2X,\qquad |n_{ki}-x_{ki}|\le3/4.
\tag{5.3}
\]

令**实际有限层观察**

\[
v_{ki}=F_k(n_{ki}).
\tag{5.4}
\]

则

\[
\boxed{|v_{ki}-F(x_{ki})|<\frac{14}{5}L_0<3L_0.}
\tag{5.5}
\]

定义固定实系数 Dirichlet 级数

\[
\mathscr D(s)=L\sum_{k\ge1}\sum_i\widehat p_{ki}v_{ki}n_{ki}^{-s}.
\tag{5.6}
\]

在紧集 \(K\) 上，\(|n^{-s}-x^{-s}|\le C_KX^{-\sigma-1}\)。
再用 \(|F(x)|=O(X)\)、(5.5)及各窗权之和为1，整数中心和有限层修正的
总逐窗误差为 \(O_K(X^{-\sigma})\)，故它们的误差级数在 \(\Re s>0\) 全纯。
结合(3.3)、(3.5)、(4.2)，得

\[
\boxed{\mathscr D(s)=P(s)K(s)D(s)+H(s),\qquad \Re s>1,}
\tag{5.7}
\]

其中 \(H\) 在 \(\Re s>0\) 全纯。这是从有限取得数据返回固定平滑核的
完整解析支付；没有把随窗改变的 \(F_k\) 冒称为一个固定 Mellin 乘子。

同一个整数可能出现在相邻闭窗口，但对应的 \(F_k\)、\(F_{k+1}\) 不同。
必须将它们保留为不同观察项，再取正负部；不可先跨窗相加而抵消。

## 6. 单侧正权能量、Landau 推论及准确指数

对任一预先固定符号，定义

\[
\boxed{A_{k,\pm}^2=
\sum_i\frac{\widehat p_{ki}}{n_{ki}}(v_{ki})_\pm^2.}
\tag{6.1}
\]

权中的 \(1/n_{ki}\) 来自 \(dt=dx/x\)，不是旧整数能量 \(1/n^2\) 权的
直接替换；这是新正求积测度下的定义。

**定理1。** 对(0.1)、(3.4)及任意符合上述认证精度的固定节点和权选择，
对正号或负号各自均有

\[
\mathrm{RH}\quad\Longleftrightarrow\quad
\sup_k A_{k,\pm}<\infty
\quad\Longleftrightarrow\quad
A_{k,\pm}=X^{o(1)}.
\tag{6.2}
\]

此外

\[
\mathrm{RH}\quad\Longleftrightarrow\quad
v_{ki}\ge0\ \text{对所有充分大窗口中的全部观察成立}.
\tag{6.3}
\]

这里的 \(X^{o(1)}\) 表示每个 \(\varepsilon>0\) 均有
\(A_{k,\pm}=O_\varepsilon(X^\varepsilon)\)。

证明：RH 下已有 \(|G(x)|\le C\sqrt x\)，正平均且 \(e^U<8/5\) 使
\(|v_{ki}|\le C'\sqrt{n_{ki}}\) 一致成立，故 \(A_{k,\pm}\le C'\)。
严格渐近正余量保证所有充分大的 \(v_{ki}\) 严格为正。

反向由 Cauchy–Schwarz，

\[
\sum_i\widehat p_{ki}(v_{ki})_\pm n_{ki}^{-\sigma}
\le A_{k,\pm}
\left(\sum_i\widehat p_{ki}n_{ki}^{1-2\sigma}\right)^{1/2}
\ll_\sigma A_{k,\pm}X^{1/2-\sigma}.
\tag{6.4}
\]

所以假设的一侧非负 Dirichlet 级数在 \(\Re s>1/2\) 绝对收敛。
另一侧至少在 \(\Re s>1\) 收敛。若其有限收敛横坐标 \(\sigma_c>1/2\)，
则(5.7)、原 Mellin 变换在每个实 \(s>1/2\) 的正则性及已控制的一侧，
把它解析延拓到 \(\sigma_c\) 的邻域。这违反非负 Laplace/Mellin 测度的
Landau 性质。故另一侧也在 \(\Re s>1/2\) 收敛，\(\mathscr D\) 在该半平面
全纯，迫使所有 \(\Re\rho>1/2\) 的非平凡零点不存在。反射对称给 RH。
(6.3)的反向令负部最终为零即可。

此处 Landau 对象可把原子放在 \(t=\log n_{ki}\)，质量为
\(L\widehat p_{ki}(v_{ki})_\pm\)。每个有限 \(t\) 范围只含有限窗口和有限项，
所以是局部有限正测度；同整数的重复原子不妨碍该论证。

所需 Landau 性质也可直接证明。若非负测度的 Laplace 变换在有限收敛横坐标
\(\sigma_c\) 邻域可延拓，选稍右的实数 \(b>\sigma_c\)，使以 \(b\) 为中心
的 Taylor 圆盘越过 \(\sigma_c\)。向左展开的系数
\(\int t^j e^{-bt}\,d\nu(t)/j!\) 都非负；在圆盘中取实数
\(a<\sigma_c\)，用 Tonelli 交换非负级数与积分，便得到
\(\int e^{-at}\,d\nu(t)<\infty\)，与收敛横坐标的定义矛盾。

**定理2。** 两个符号各自均有准确指数

\[
\boxed{\limsup_{k\to\infty}
\frac{\log(1+A_{k,\pm}^2)}{k\log2}=2\Theta-1=\kappa.}
\tag{6.5}
\]

证明上界：\(|G(x)|\le Cx^\Theta\) 给 \(|v_{ki}|\le C'n_{ki}^\Theta\)，
各窗权和为1，所以 \(A_{k,\pm}^2=O(X^{2\Theta-1})\)。
当 \(\kappa=0\) 时非负性已给等号。若 \(\kappa>0\) 且下界失败，
选 \(0<a<\kappa\) 使该侧 \(A_{k,\pm}^2=O(X^a)\)。由(6.4)，该侧变换在
\(\Re s>(1+a)/2\) 收敛；相同 Landau 论证使另一侧也收敛。
但上确界定义保证存在零点 \(\Re\rho>(1+a)/2\)，与(5.7)的非零留数矛盾。

本稿没有从 \(N_k=X^{o(1)}\) 推出“负例少于 \(N_k\) 的某个固定幂次即足够”
之类计数命题。第12轮旧网格的 \(X\) 次幂计数结论不能把节点总数符号机械
替换为新的 \(N_k\)；本稿保留准确正权能量和最终无负例这两个已证明结论。

## 7. 带真实匹配误差的返回

设一个窗口采用已授权真实匹配源，满足
\(|D_n-\Lambda(n)|\le\eta_B\) 对全部 \(n\le B=16X\) 成立。
令 \(P_{\ge2}(n)=\Lambda(n)-\mathbf1_{n\ {\rm prime}}\log n\)，将普通素数源
精确写回为

\[
F_{D,J}(x)=\sum_n\widetilde\Omega_{J,x}(n)
\{1-D_n+P_{\ge2}(n)\}.
\tag{7.1}
\]

于是 \(F_{D,J}-F_J=-\sum_n\widetilde\Omega_{J,x}(n)(D_n-\Lambda(n))\)。
式(7.1)是已包含高次幂返回的源表达；若从真实道路三点量开始，相同背景及
高次幂修正仍须准确保留。

原核在连续源变量的积分为 \(2y\log2\)，总变差为2，故
\(\sum_n\Omega_y(n)\le2y\log2+2\)。正平均后，利用(1.4)，对 \(x\ge1\)，

\[
|F_{D,J}(x)-F_J(x)|
\le\eta_B\left(\frac{16}{5}x\log2+2\right)
\le C_{\rm geo}\eta_Bx,
\quad C_{\rm geo}=\frac{16}{5}\log2+2.
\tag{7.2}
\]

将观察替为 \(v^D_{ki}=F_{D,k}(n_{ki})\) 时，其正、负根能量变化均不超过

\[
\boxed{C_{\rm geo}\eta_B\sqrt{2X}.}
\tag{7.3}
\]

如果 \(\eta_B\sqrt B\to0\)，该支付趋零，(6.2)、(6.3)、(6.5)均继续成立。
证明可直接用根能量的三角不等式；最终正性用 RH 下的统一 \(\sqrt n\)
正余量，而匹配点误差为 \(o(\sqrt X)\)。如从变换证明，匹配误差级数只保证
在 \(\Re s>1/2\) 全纯，**不把它误记为整数舍入的 \(\Re s>0\) 支付**。

既有已证明的有理厚度族 \(m=\lceil0.7\log B\rceil\)、\(\theta=1/2\)
满足该条件，可以逐窗接入。该连接没有控制原完整道路的骨架锚点，也没有
证明旧未平滑实际中粗层的统一算术亏缺。

## 8. 与多项式盒宽路线的取得成本比较

| 项目 | 几何宽度 \(\log(1+2^{-j-1})\) | 多项式宽度 \(\log(1+1/[4j(j+1)])\) |
|---|---:|---:|
| 确定性尾宽上界 | \(2^{-J-1}\) | \(1/[4(J+1)]\) |
| 仅用通用 Lipschitz 界将点值截断成本压为 \(O(1)\) 的充分层数 | \(J=O(\log X)\) | \(J=O(X)\) |
| 对数导数界 | \(O(x)2^{r(r+7)/2}\) | \(O(x)9^r r!(r+1)!\) |
| 已给出的正外层观察数 | \(\exp(O(\sqrt{\log X}))\) | \(O((\log X)^2)\) |
| 本稿/主稿使用的求积修正域 | \(\Re s>-3\) | 主稿紧凑网格为 \(\Re s>3/8\) |

两条路线都足以保留 \(\Re s>1/2\) 的全部零点信息。表中的层数是当前粗尾界
给出的**充分数目**，没有证明多项式宽度必须用 \(J\asymp X\)，也没有排除更好
的尾积分取得法。几何宽度减少截断层数，代价是较多外层节点。

这张表只比较**直接丢弃尾盒**。本轮 `finite_smoothing` 与 `smooth_sampling`
的融合主线另外以正 Gauss 求积保留尾分布，将多项式宽度也接到
\(J=4(k+1)\) 个有限盒及每个外观察 \(k+1\) 个尾求积值；完整有限观察上界
为 \(4k(k+1)^2\)。该改进的完整取得证明由对应分支承担，本稿不据上表声称
几何宽度在所有成本指标上优于融合主线。

如果有限盒平均按逐盒端点展开，可能出现 \(2^J\) 个项；本稿的 \(J=k\) 会使
这个直接展开有 \(2^J=X\) 项。这再次说明外层 \(N_k=X^{o(1)}\) 不能充当完整
算术取得复杂度结论。对所有源至 \(B\) 的筛、求和、厚度指数及证书位复杂度
均须另行核算。

## 9. 本地精确核验和边界

`certify_geometric_smoothing.py` 只使用 Python 整数与 Fraction，固定输入为
`geometric_smoothing_inputs.json`，输出 `geometric_smoothing_certificate.json`。
核验覆盖：64个宽度下界；有理支持常数；\(0\le r\le64\) 的全部2145个
Leibniz系数不等式；1024个窗口参数的精确指数、权精度和尾层支付；小阶
Legendre多项式的精确正交矩。计数以实际输出为准。

归档复算可在包含 `geometric_smoothing/` 与 `previous/` 的包根目录运行：

```bash
python geometric_smoothing/certify_geometric_smoothing.py \
  --previous previous/riemann_finite_height_sign_exception_counts_20261130 \
  --output /tmp/round13_geometric_smoothing_replay.json
```

`--previous` 指定的前驱树具有优先且独占的依赖解析权：程序在树内按文件名
检索，再逐一验证固定输入中预置的 SHA-256；缺失或不匹配即停止，不回退到
其他工作目录副本。`--output` 允许统一重放写入临时路径，避免覆写已存证书。
不提供参数时，仍可按原工作目录规则定位依赖并在脚本旁生成证书。

该程序不求新素数表、不求零点、不计算实际 \(G\) 或 \(F_k\) 大源、不生成
指数数量的 Gauss 节点、不复跑旧完整主表。参数与矩恒等式检查不替代上述
无界解析证明；既有有限正区间由前驱继承。本稿与主平滑稿的交叉核对属于
同作者研究过程，不是独立 Review。

作者互核记录：已实读 `smooth_sampling/POSITIVE_SMOOTHING_POLYLOG_SAMPLING.md`
的有理权、Mellin 相位修正和正原子 Landau 部分，逐项核对了
\(M=2^{6k+7}\)、误差全纯域 \(\Re s>3/8\)、准确 \(\kappa\) 指数和最终非负链。
本支路的小参数程序另外精确检查了主稿紧凑 Gauss 网格所用的两个有理比较。
主平滑分支作者反向实读本稿第3.3节及第5—7节，核对了严格正有理权、
\(14L_0/5\) 点支付、逐窗有限核与固定乘子的区分、Mellin 相位、正原子
Landau、准确谱指数及保留高次幂的匹配返回，未发现需要修正的科学问题。
