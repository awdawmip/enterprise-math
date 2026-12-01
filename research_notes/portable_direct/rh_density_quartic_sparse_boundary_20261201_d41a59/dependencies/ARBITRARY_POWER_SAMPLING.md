# 原固定调和核的任意小正幂观察判据

日期：2026-12-01。Researcher-ID: EM-DIRECT-56ED42 / TASK_RESEARCH。

本轮统筹提出以 Mellin 求积误差自举零点半平面的路线，本分支核对全部实变量显式公式、零点求和、取整、单侧正系数变换及边界后形成以下完整证明。属于共同作者推导，不是独立 Review。

直接对象仍为第11轮的同一个普通素数核 G。第12轮的四分之一次方网格与第13轮另加正乘法平滑的多对数观察，按各自实际范围保留。本稿不平滑 G、不改变其核或源、不假设最右零点实部被取得。新增结论是：对任意预先固定的 epsilon>0，同核每窗 O(X^epsilon) 个整数观察已足以给 RH 等价判据。

## 1. 同核、样点与主定理

保持
\[
\Omega_x(t)=
\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他},
\end{cases}
\qquad
G(x)=\sum_{n\ge1}\Omega_x(n)
-\sum_{p\ {\rm prime}}\Omega_x(p)\log p.
\tag{1.1}
\]
完整整数背景、真实 1/n、普通素数与高次幂的区别均不变。源支撑为 [x,4x]。

固定
\[
0<\epsilon\le\tfrac12,\quad
X_k=2^k,\quad
m_k=2^{\lceil\epsilon k\rceil},\quad
h=\log2,
\]
并在对数中心窗取中点
\[
y_{k,j}=X_k\exp\!\left(\frac{j+1/2}{m_k}h\right)
=X_k\,2^{(2j+1)/(2m_k)},
\quad 0\le j<m_k.
\tag{1.2}
\]

为复用第11轮已经存在的整数网格，令
\[
r_k=2^{\lfloor k/2\rfloor},\qquad
\Pi_k^{\rm old}=\{X_k+\ell r_k:0\le\ell\le X_k/r_k\},
\]
把每个 y_{k,j} 舍入到该网格中的最近点 n_{k,j}；若相等，固定取左点。于是
\[
X_k\le n_{k,j}\le2X_k,\qquad
|n_{k,j}-y_{k,j}|\le\tfrac12r_k\le\tfrac12\sqrt{X_k}.
\tag{1.3}
\]
重复节点保留其出现次数；合并时将相同节点的正权相加。

对预先固定的正号或负号，定义
\[
\mathcal B_{k,\pm}
=\frac1{m_k}\sum_{j=0}^{m_k-1}
\frac{G(n_{k,j})_\pm^2}{n_{k,j}},
\qquad u_-=(-u)_+.
\tag{1.4}
\]

**主定理。** 对每一个预先固定的 epsilon 和每一个预先固定的符号，分别有
\[
\boxed{
{\rm RH}
\iff
\forall\eta>0,\quad \mathcal B_{k,\pm}\ll_\eta2^{\eta k}
\iff
\sup_k\mathcal B_{k,\pm}<\infty.
}
\tag{1.5}
\]
同一族样点还满足
\[
\boxed{
{\rm RH}
\iff
\exists k_0\ \forall k\ge k_0\ \forall j<m_k,\quad
G(n_{k,j})\ge0.
}
\tag{1.6}
\]

观察数为
\[
m_k<2X_k^\epsilon.
\]
这是“任意固定正 epsilon 的一族判据”；本稿没有把 epsilon 随 k 趋零，也没有因此宣称单个 X^{o(1)} 点数的同核判据。取 epsilon=1/16 时，k=1,...,16 每窗均为2个中点观察；k=17,...,32 增为4个，此后继续增长。不能把有限初段每窗2点理解为永远只有2点。

证明不经过把所有未观察负能量逐窗压到常数的弦插值。它控制的是同一 G 的带复参数 Mellin 求积误差，并利用正权样本的非负 Dirichlet 变换逐步排除零点。

## 2. 需要的既有解析事实

第11轮给出
\[
K_{\rm M}(s)
=\frac{2(2^s-1)(2^{s-1}-1)}{s(s-1)}
=\frac{(2^s-1)(2^s-2)}{s(s-1)}.
\tag{2.1}
\]
其非可去零点只落在 Re s=0 或 Re s=1。对任意非平凡零点 rho，若 1/2<Re rho<1，则 K_M(rho) 不为零。

从2开始的 Mellin 变换
\[
\mathcal M(s)=\int_2^\infty G(x)x^{-s-1}\,dx
\]
在 Re s>1 初始收敛，并按既有公式亚纯延拓到 Re s>1/2：
\[
\mathcal M(s)
=K_{\rm M}(s)
\left(\zeta(s)+\frac{\zeta'(s)}{\zeta(s)}
+P_{\rm pp}(s)\right)-E_2(s),
\tag{2.2}
\]
其中 E_2 是整函数，
\[
P_{\rm pp}(s)=\sum_p\sum_{a\ge2}\frac{\log p}{p^{as}}
\]
在 Re s>1/2 绝对收敛。真实非平凡零点 rho 的留数为
\[
\operatorname*{Res}_{s=\rho}\mathcal M(s)
=m_\rho K_{\rm M}(\rho)\ne0.
\tag{2.3}
\]
另一方面，(2.2)在每个实 s>1/2 局部全纯，包括 s=1 的准确主部消去。

还复用以下原核事实：
\[
G(x)=O(x),\qquad |G(x)-G(y)|\le L_0|x-y|,
\tag{2.4}
\]
以及 RH 下
\[
G(x)=O(\sqrt x),\qquad
\liminf_{x\to\infty}G(x)/\sqrt x\ge\delta_*>0.
\tag{2.5}
\]
现有认证常数给
\(\delta_*>0.21997921744308347363772603210364505\)。
本稿只用它严格为正。

使用的经典计数输入为按重数计的
\[
N(T)\ll T\log(2+T).
\tag{2.6}
\]
本轮实际核对了 Brent–Platt–Trudgian 的作者 PDF，第2节(5)–(7)：
\[
N(T)=\frac{T}{2\pi}
\left(\log\frac{T}{2\pi}-1\right)+\frac78+O(\log T).
\]
该来源明确说明其零点求和不以 RH 为前提。以下只需较弱的(2.6)。

## 3. 全实变量显式公式与正确的零点符号

以下零点和遍历不同的非平凡零点，m_ρ为其重数；N(T)按重数计。既有完整道路展开为
\[
q^*(x)=\log(2\pi)
+\sum_\rho m_\rho\frac{x^\rho}{\rho(1-\rho)}
-\mathcal T(x),
\quad
\mathcal T(x)=\sum_{a\ge1}\frac{x^{-2a}}{2a(2a+1)}.
\]
对每个固定 x>=2，零点和绝对收敛，并在紧 x 区间一致收敛。由
\[
3q^*(2x)-q^*(4x)-2q^*(x)
\]
形成三点量时，常数准确消去，而且
\[
\frac{3\cdot2^\rho-4^\rho-2}{\rho(1-\rho)}
=K_{\rm M}(\rho).
\tag{3.1}
\]
因此这里的零点项是正号 \(+\sum_\rho m_\rho K_{\rm M}(\rho)x^\rho\)。

普通素数与完整 von Mangoldt 源之间的高次幂贡献满足
\[
0\le Q(x)
=\sum_{p,a\ge2}\Omega_x(p^a)\log p
\le \psi(4x)-\theta(4x)=O(\sqrt x).
\tag{3.2}
\]
最后一个界来自前驱初等 Chebyshev 包络；无需 RH 或平方主项渐近。

对实 x 而非仅整数 x，完整背景也足够控制：
\[
\int_0^\infty\Omega_x(t)\,dt=2x\log2,\qquad
\left|\sum_n\Omega_x(n)-2x\log2\right|\le2.
\tag{3.3}
\]
第二式可逐单位区间比较和与积分，再用
\(\int|\partial_t\Omega_x(t)|dt=2\)。
不需要把仅在整数节点给出的更锐 O(1/x) 背景界推广到未核对的实数位置。

结合(3.1)–(3.3)及平凡零点尾，得到全实变量分解
\[
\boxed{
G(x)=Z(x)+R(x),\qquad
Z(x)=\sum_\rho m_\rho K_{\rm M}(\rho)x^\rho,
\qquad R(x)=O(\sqrt x),\quad x\ge2.
}
\tag{3.4}
\]
这里
\[
|K_{\rm M}(\beta+i\gamma)|\ll(1+\gamma^2)^{-1}
\quad(0<\beta<1,\ \rho\text{为零点}),
\tag{3.5}
\]
故
\[
\sum_\rho m_\rho|K_{\rm M}(\rho)|<\infty.
\tag{3.6}
\]
有限高度的零点单独吸收到常数；高处使用(2.6)。没有使用零点简单性。

一个重要处理是：不对 R 的高阶导数作假设。由于 R=O(sqrt x)，其积分变换和全部正权离散变换各自在 Re s>1/2 绝对收敛。这已经付清后面的非零点项。

## 4. 单指数中点误差

设 h=log2，令 a 为复数，且 Re a 保持在一个固定有界区间。对 m>=1，
\[
\left|
\frac hm\sum_{j=0}^{m-1}e^{a(j+1/2)h/m}
-\int_0^h e^{au}\,du
\right|
\le C\min\left\{1,\frac{|a|^2}{m^2}\right\}.
\tag{4.1}
\]
常数只依赖 Re a 的上下界及 h。

证明：每个子区间在中点展开，常数项准确，线性项积分为零；积分形式二阶余量与
\(|(e^{au})''|=|a|^2e^{(\Re a)u}\)
给 \(C|a|^2/m^2\)。分别估计和与积分的绝对值给统一常数 C。取两者较小值即可。此论证对高虚部同样成立，不把高频指数当成低频 Taylor 多项式。

在任一 s 的紧集合上，取 a=rho-s，便有
\[
\left|
\frac hm\sum_j y_j^{\rho-s}
-\int_X^{2X}x^{\rho-s-1}\,dx
\right|
\le C_{\mathcal K}
X^{\beta-\sigma}
\min\left\{1,\frac{(1+|\gamma|)^2}{m^2}\right\},
\tag{4.2}
\]
其中 sigma=Re s，\(y_j=Xe^{(j+1/2)h/m}\)。

## 5. 全零点求和：一次误差给出固定的解析延拓增量

假设当前已知所有非平凡零点满足
\[
\Re\rho\le B,\qquad \tfrac12\le B\le1.
\tag{5.1}
\]
最初可取 B=1。注意这是一个可逐步改进的已证上界，不是 RH 假设。

由(3.5)、(4.2)，一窗零点部分的中点误差至多
\[
C_{\mathcal K}X^{B-\sigma}
\sum_\rho\frac{m_\rho}{1+\gamma_\rho^2}
\min\left\{1,\frac{(1+|\gamma_\rho|)^2}{m^2}\right\}.
\]
将和拆成 |gamma|<=m 与 |gamma|>m。低频部分
\[
\ll\frac{N(m)+1}{m^2}\ll\frac{\log(2m)}m.
\]
高频部分按(2.6)分部求和或二幂分组，
\[
\sum_{|\gamma|>m}\frac{m_\rho}{1+\gamma^2}
\ll\frac{\log(2m)}m.
\]
故
\[
\boxed{
|{\rm Error}_{Z,k}(s)|
\le C_{\mathcal K}
X_k^{B-\sigma}\frac{\log(2m_k)}{m_k}
\ll_{\epsilon,\mathcal K}
(k+1)2^{(B-\sigma-\epsilon)k}.
}
\tag{5.2}
\]

每窗误差本身是整函数：固定紧集合下，有限区间的零点级数由(3.6)一致支配。对 k 求和后，(5.2)在
\[
\Re s>B-\epsilon
\]
的每个紧集合上一致收敛。因此零点部分的累计求积误差在这个开半平面全纯。

这一步允许最右零点实部上确界不被任何零点取得。仅使用每个 beta<=B。

## 6. 舍入到旧平方根整数网格的费用

定义未舍入与舍入的离散变换
\[
D_y(s)=h\sum_{k\ge1}\frac1{m_k}
\sum_jG(y_{k,j})y_{k,j}^{-s},
\]
\[
D_n(s)=h\sum_{k\ge1}\frac1{m_k}
\sum_jG(n_{k,j})n_{k,j}^{-s}.
\tag{6.1}
\]
它们最初均在 Re s>1 绝对收敛。

对紧集合中的 s，利用(2.4)、(1.3)及正实轴上 \(x^{-s}\) 的导数，
\[
\begin{aligned}
&|G(n)n^{-s}-G(y)y^{-s}|\\
&\le |G(n)-G(y)|\,n^{-\sigma}
+|G(y)|\,|n^{-s}-y^{-s}|\\
&\ll_{\mathcal K}X^{1/2-\sigma}.
\end{aligned}
\tag{6.2}
\]
正权总量为1，所以一窗总舍入误差仍为同一量级，与 m 无关。对 k 求和局部一致收敛于 Re s>1/2。

若直接舍入到最近整数，误差域可改善到 Re s>0；本稿不需要这个改善。舍入到旧网格的优势是原有限证书的每个新节点已经存在。

由 R=O(sqrt x)，\(D_y(R)-\mathcal M_R\) 也在 Re s>1/2 全纯。将其与(5.2)、(6.2)相加，得到本稿的核心传递命题：

**解析误差引理。** 在已证零点上界 beta<=B 下，初始定义于 Re s>1 的
\[
H_B(s):=D_n(s)-\mathcal M(s)
\]
延拓为
\[
\boxed{\Re s>\alpha_B,\qquad
\alpha_B=\max\{\tfrac12,B-\epsilon\}}
\tag{6.3}
\]
上的全纯函数。

H_B 的下标表示已验证的延拓区域；不同 B 下是同一个初始误差函数的相容延拓，不是逐步更换观察或另建变换。

## 7. 正权单侧观察与 Landau 自举

把舍入离散变换分为
\[
D_\pm(s)=h\sum_{k\ge1}\frac1{m_k}
\sum_jG(n_{k,j})_\pm n_{k,j}^{-s},
\quad D_n=D_+-D_-.
\tag{7.1}
\]
所有权重非负。重复整数节点可以合并为普通正系数 Dirichlet 级数；任何有界整数区间只含有限个观察，因此合并合法。

若某一固定侧的 \(\mathcal B_{k,\pm}=2^{o(k)}\)，则 Cauchy 给
\[
\begin{aligned}
\frac1{m_k}\sum_jG(n_{k,j})_\pm n_{k,j}^{-\sigma}
&\le \sqrt{\mathcal B_{k,\pm}}\,
\left(\frac1{m_k}\sum_jn_{k,j}^{1-2\sigma}\right)^{1/2}\\
&\ll_\sigma\sqrt{\mathcal B_{k,\pm}}\,X_k^{1/2-\sigma}.
\end{aligned}
\tag{7.2}
\]
对每个 sigma>1/2，选足够小的次多项式指数后对 k 求和。因此该侧 D_pm 在 Re s>1/2 绝对收敛、全纯。

以下以该侧为负侧，正侧时交换正负。最初 D_+ 在 Re s>1 收敛。设其收敛横坐标为 sigma_c。非负 Dirichlet 级数的 Landau 性质是：若 sigma_c 有限，它必须在实 sigma_c 处存在奇点。该性质可直接由右侧 Taylor 展开、非负 log(n)矩和 Tonelli 证明，和前驱非负 Mellin 证明相同，允许非负原子测度。

现已知 beta<=B，并记 alpha_B 如(6.3)。假设 sigma_c>alpha_B。先在原始 Re s>1 上有
\[
D_+(s)=D_-(s)+\mathcal M(s)+H_B(s)
\tag{7.3}
\]
式(7.3)右侧在 Re s>alpha_B 给出亚纯延拓，并在 Re s>1 与原 Dirichlet 级数 D_+ 相同。由亚纯恒等定理，它在 Re s>max{sigma_c,alpha_B} 与该级数定义的 D_+ 相同，该区域内的表面极点均可去。在实 sigma_c 的邻域，右侧又局部全纯：D_- 的域是 Re s>1/2；H_B 的域是 Re s>alpha_B；真实完整 Mellin 在每个实 s>1/2 局部全纯。因此它确实给同一原 Dirichlet 级数跨越实收敛边界 sigma_c 的全纯续接，与 Landau 性质矛盾。故
\[
\sigma_c\le\alpha_B.
\]
两侧 D_pm 于是均在 Re s>alpha_B 全纯，故由
\[
\mathcal M=D_+-D_--H_B
\]
知完整 Mellin 在该半平面全纯。其每个真实零点具有(2.3)中的非零留数，故
\[
\boxed{
\bigl(\forall\rho,\ \Re\rho\le B\bigr)
\Longrightarrow
\bigl(\forall\rho,\ \Re\rho\le\max\{\tfrac12,B-\epsilon\}\bigr)
}
\tag{7.4}
\]
成立，前提始终只是同一个固定侧的原采样预算。

从 B_0=1 开始重复此解析推论，
\[
B_\ell=\max\{\tfrac12,1-\ell\epsilon\}.
\]
至多
\[
\left\lceil\frac1{2\epsilon}\right\rceil
\]
步即得所有非平凡零点 beta<=1/2，再由函数方程反射对称得到 RH。

也可直接取 Theta=sup Re rho，在(6.3)中置 B=Theta；若 Theta>1/2，则(7.4)把它压到严格较小数，与上确界定义矛盾。有限自举写法更清楚展示了推理没有预设任何最右层存在或前置 RH。

## 8. 主定理的反向、符号版及匹配误差

RH 下(2.5)给 \(|G(n)|\le C\sqrt n\)，故
\[
\mathcal B_{k,\pm}\le C^2
\]
一致成立。这证明(1.5)的全部方向。

如果全部充分大的样点非负，则 \(\mathcal B_{k,-}=0\) 对充分大 k 成立，(1.5)推出 RH。反向，RH 下严格最终正余量对全部充分大的实数成立，所以每个所选整数节点最终为正。得到(1.6)。

这不需要证明被舍弃的点逐个接近采样点，也不需要假设某个固定频率不会混叠。固定 epsilon 的增长中点数带来的解析误差增量 epsilon，在有限次 Landau 自举中完成排除。

### 8.1 同一新网格的准确能量指数

令
\[
\Theta=\sup_\rho\Re\rho\in[1/2,1],\qquad
\alpha_\pm=\limsup_{k\to\infty}
\frac{\log(1+\mathcal B_{k,\pm})}{\log X_k}.
\]
两个符号各自满足
\[
\boxed{\alpha_\pm=2\Theta-1.}\tag{8.2}
\]

证明：由(3.4)–(3.6)，不论最右实部是否被取得，都有
\(|G(x)|\ll x^\Theta\)，故
\(\mathcal B_{k,\pm}\ll X_k^{2\Theta-1}\)，给出上界。
若 Theta=1/2，下界由定义中1+预算直接给0。

若 Theta>1/2 且某侧 alpha<2Theta−1，选
\[
\frac{1+\alpha}{2}<a<\Theta.
\]
按(7.2)，该侧正系数离散变换在 Re s>a 绝对收敛。完全相同的 Landau 论证现将(7.4)改为
\[
B\longmapsto\max\{a,B-\epsilon\}.
\]
从B=1开始有限次后得到所有零点 beta<=a，与a<Theta矛盾。因此准确下界成立。这个指数属于本稿同核任意小正幂网格；没有把旧quarter网格或另加平滑后的指数逐值移植。

### 8.2 新网格上的负节点计数

令
\[
\mathcal N_k^-=
\#\{j:0\le j<m_k,\ G(n_{k,j})<0\},
\]
按出现次数计。非RH时，对每个固定delta>0，无穷多个k满足
\[
\boxed{\mathcal N_k^-\ge m_kX_k^{-\delta}.}\tag{8.3}
\]
否则由 \(|G(n)|\ll n^\Theta\)，会有
\[
\mathcal B_{k,-}
\ll X_k^{2\Theta-1}\mathcal N_k^-/m_k
\ll X_k^{2\Theta-1-\delta},
\]
使 \(\alpha_-\le\max\{0,2\Theta-1-\delta\}<2\Theta-1\)，违反(8.2)。

所以对于任意预先固定delta>0，均有
\[
\boxed{
\mathrm{RH}\iff
\mathcal N_k^-=O\!\left(X_k^{\epsilon-\delta}\right).
}\tag{8.4}
\]
右侧量词覆盖所有充分大窗口。RH方向因为最终负节点数为0；逆向由同一计数节省与(8.2)。这项结论的变化在于采用本稿新网格，保留不同原中点落到同一整数后的 multiplicity。

### 8.3 实际匹配源

若实际匹配族返回
\[
\widetilde G(n)=G(n)+e_{k,n},
\qquad
\max_j|e_{k,n_{k,j}}|/\sqrt{n_{k,j}}\longrightarrow0,
\tag{8.5}
\]
则 Minkowski 或逐点正负部的1-Lipschitz性给
\[
\left|\sqrt{\widetilde{\mathcal B}_{k,\pm}}
-\sqrt{\mathcal B_{k,\pm}}\right|
\le \max_j|e_{k,n_{k,j}}|/\sqrt{n_{k,j}}.
\]
所以(1.5)对修正观察保持；RH 下的严格余量又使最终非负版保持。这里只把移动匹配源作为已支付误差比较，不将每窗不同源放入一个虚构的固定 Mellin 变换。

## 9. 整数选点、重复权重与实际成本

设相邻旧网格点为 n 和 n+r_k。它们的中界为 n+r_k/2。判断某个 y 是否落在中界左边，准确等价于
\[
(2n+r_k)^{2m_k}
\ \ge\
(2X_k)^{2m_k}\,2^{2j+1}.
\tag{9.1}
\]
因此选点可由有限整数比较完成，不需通过浮点近似判定相等。相等时按已声明规则取左点。

新节点是旧平方根网格的子集。若多个中点舍入到同一整数节点，设该节点出现 c 次，其预算与变换权重准确为 c/m_k。不得去重后把其权重错误改成1/不同节点数。

每个中心窗的不同核观察至多 m_k<2X_k^epsilon；全部中心仍在 [X_k,2X_k]，所以源覆盖最远到8X_k。给定这些同核值以后，聚合只需相应正权；源筛、对数认证、前缀与实际核求和成本仍须独立支付。本稿不声称端到端次线性。

本稿推导时没有重新筛素数、查询新零点或重新评估原 G。有限旧区间的实际提取和新预算重聚合由统筹在独立证书中记录；本理论文件不凭“属于旧网格”一项便虚报完成数值回读。

## 10. 为什么本证明还不能把节点数换成任意慢增长

如果 m_k=2^{o(k)}，(5.2)只保证误差在 Re s>B 全纯，没有固定正量的左移。因而本稿的 Landau 自举失去每一步的严格改进。这是当前证明的承重缺口，不是已经证明所有更慢增长同核取样都不可能。

继续减少到一个单独的次多项式点数网格，需要另外控制误差的解析边界或使用更强的实际谱结构。下节给出固定有限相位的精确谱及整数源盲区，说明仅靠一般源的低阶频谱条件不足以直接证明固定有限观察的充分性。

## 11. 固定有限几何相位的同核整数源盲区

这一节是一般非负整数源类中的反例，不把构造质量称为实际普通素数。

### 11.1 同核乘子在二幂别名类内不相消

写 \(c_\rho=[\rho(1-\rho)]^{-1}\)。对0<beta<1，
\[
\Re c_{\beta+i\gamma}
=\frac{\beta(1-\beta)+\gamma^2}
{[\beta(1-\beta)+\gamma^2]^2+\gamma^2(1-2\beta)^2}>0.
\]
当 \(2^\rho=z\) 固定时，
\[
K_{\rm M}(\rho)=-(z-1)(z-2)c_\rho.
\]
同一别名类合并后的系数因此为
\[
C_z=-(z-1)(z-2)\sum_{2^\rho=z}m_\rho c_\rho\ne0.
\tag{11.1}
\]
这排除准确同类系数的相消，但不能把非零频率在连续变量中的振荡，自动传给有限个几何相位。频率可能成为离散零频。

### 11.2 四元组模型与同一个核

固定 beta 属于(1/2,1)，取
\[
\gamma=2\pi M/\log2,\qquad \rho=\beta+i\gamma,
\]
并取共轭、临界线反射四元组
\[
\mathcal Q=\{\rho,\bar\rho,1-\rho,1-\bar\rho\}.
\]
定义实密度
\[
h_{\beta,M}(t)=\sum_{\sigma\in\mathcal Q}t^{\sigma-1}.
\]
用完全相同的核(1.1)而不是另造核，
\[
\mathscr G(x)=\int_0^\infty\Omega_x(t)h_{\beta,M}(t)\,dt
=\sum_{\sigma\in\mathcal Q}K_{\rm M}(\sigma)x^\sigma.
\tag{11.2}
\]
此等式直接以 t=xu 换元得到。

由于2^rho=2^beta为正实数，\(K_{\rm M}(\rho)\) 与 c_rho 同相位，
\[
|\arg K_{\rm M}(\rho)|
=\arctan\frac{\gamma|2\beta-1|}{\gamma^2+\beta(1-\beta)}
<1/\gamma.
\tag{11.3}
\]
反射配对系数具有相反小相位。

给定任意固定有限实相位 alpha_1,...,alpha_J，同时 Diophantine 逼近给任意大的正整数 M，使
\[
\|M\alpha_j\|_{\mathbb R/\mathbb Z}<1/12
\quad(1\le j\le J).
\tag{11.4}
\]
这个存在性只需对有限维单位立方体使用抽屉原理；若逼近分母有界，则存在共同准确周期，其倍数本身任意大。

在所有 \(x=2^{k+\alpha_j}\) 上，指数相位为
\(e^{2\pi iM\alpha_j}\)。由(11.3)–(11.4)，四元组中两个共轭对的实贡献均严格为正，因此
\[
\mathscr G(2^{k+\alpha_j})>0
\quad\text{对全部 k、全部所给相位成立。}
\tag{11.5}
\]
但在连续实变量中，右侧 beta 层是一个非零余弦，较左层为低阶，所以
\[
\liminf_{x\to\infty}\frac{\mathscr G(x)}{x^\beta}
=-2|K_{\rm M}(\rho)|<0.
\tag{11.6}
\]

### 11.3 升为完整整数背景和严格正有界质量

对足够大整数 n，令
\[
b_n=h_{\beta,M}(n),\qquad a_n=1-b_n.
\]
因
\[
|h_{\beta,M}(n)|\le4n^{\beta-1}\longrightarrow0,
\]
可选有限 n_0，使全部 n>=n_0 满足
\[
\tfrac12\le a_n\le\tfrac32.
\]
在 n<n_0 的任意给定有限前缀上，a_n 可以保持为任意原先指定的非负质量，包括实际普通素数的有限前缀。

定义真正整数位置的同核响应
\[
G_a(x)=\sum_{n\ge1}(1-a_n)\Omega_x(n).
\]
当 x>=n_0，有限前缀完全在核支撑外。将和与积分逐单位区间比较，
\[
G_a(x)-\mathscr G(x)
=O_{\beta,M}(x^{\beta-1}).
\tag{11.7}
\]
理由是 \(f_x(t)=\Omega_x(t)h_{\beta,M}(t)\) 在[x,4x]支撑，且
\[
\int|f_x'(t)|dt
\ll_{\beta,M}x^{\beta-1};
\]
核的总变差为2，密度及其导数分别为
\(O(t^{\beta-1})\)、\(O_{\beta,M}(t^{\beta-2})\)。

于是(11.5)变为全部充分大的所给几何样点上 \(G_a>0\)，而(11.6)的负峰仍存在。这个反例同时保留同一 Omega、完整整数背景、非负且最终严格正有界的质量、相同共轭反射谱结构，以及任意指定有限源前缀。它没有普通素数的真实 Dirichlet 商结构。

将这些固定相位的实数中心舍入到最近整数，甚至舍入到本稿的旧平方根网格，也保留最终正号。原因是有界质量使同核响应具有固定 Lipschitz 包络，舍入费用至多O(sqrt x)，而正峰主项为有统一正系数的x^beta且beta>1/2。因此这个盲区也覆盖“每窗固定有限个对数中点再舍入”的整数输入。

因此，有限个固定几何相位的充分性不能仅从上述一般输入推出。主定理之所以超过这个盲区，是使用真实 zeta 商的实轴解析性和全部非零留数，再以不断增长的对数中点数获得可重复的解析域改进。

## 12. 来源、实际增量与尚未支付的算术命题

科学前驱：

- 第11轮固定核、全部 Mellin 留数、全局 Lipschitz、RH下平方根上界及严格正余量：
  https://github.com/awdawmip/enterprise-math/blob/26e4da82e916de0191dc55181ff70de1b92e7fdf/research_notes/portable_direct/rh_single_kernel_bias_convex_fiber_20261130_e7559a/REPORT.md
- 本地已读的完整前驱证明：
  research_work/dependencies/R11_ONE_HARMONIC_TRAPEZOID_AND_RH.md；
  research_work/dependencies/R11_PRIME_SQUARE_BIAS_AND_SIGN_CRITERION.md。
- Richard P. Brent, David J. Platt, Timothy S. Trudgian,
  Accurate estimation of sums over zeros of the Riemann zeta-function,
  Mathematics of Computation 90 (2021), 2923–2935,
  DOI 10.1090/mcom/3652。第2节(5)–(7)给本稿使用的无条件零点计数，按重数计：
  https://maths-people.anu.edu.au/brent/pd/rpb276-MC-preprint.pdf

本稿新增的是：同核对数中点求积的全零点误差、平方根格舍入、正系数单侧变换的有限次零点半平面自举，以及由此得到的任意固定小正幂节点 RH 等价。固定有限相位反例是另一个一般源范围的结构结果。

仍然没有证明实际普通素数 G 的这些无界节点最终非负，或它们的单侧预算无条件次多项式。主定理准确缩小了待控制的同核观察集合；算术不等式本身仍承载 RH 强度。

