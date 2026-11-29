# 调和块均值、跨窗正桥与完整道路锚点的闭合

日期：2026-11-29（Asia/Hong_Kong）。第10轮作者研究分支；统一作者
EM-DIRECT-E7559A / TASK_RESEARCH。前驱 Source
`bdac3034d85ea327262fe850b4a5e92ec4efda09`。

## 0. 问题与新增结论

第9轮的四分之一次方规模**普通均值**判据另需真实道路端点。这里改变
观察权重，并新增每窗一个跨窗正差。所得判据只读取普通素数相对于完整
整数背景的同一类非负权亏缺，不再要求把真实 `q*` 端点作为独立输入。
新增正桥不能被无声删掉；第7节给出它检测到的一般源盲区。

结论是准确的 RH 等价接口，尚未证明其中算术统计的无条件次多项式上界。
本稿保持 P000 / Heartbeat X6 固定轴辅助标量观察的范围；未把经典标量
平均宣布为原生 BRC 等价。完整整数、合数背景、原 `1/n`、前史及真实
端点均保留。桥是新观察；本稿不宣称旧普通均值数据可以重建新调和均值。

## 1. 精确权重和跨窗桥

记 `F(n)=n-theta(n)`，其中 `theta(n)=sum_{p<=n}log p`。对整数
`1<=a<b`，置

\[
 \beta_{a,b}=\frac1a-\frac1b,\qquad
 H[a,b)=\frac1{\beta_{a,b}}
 \sum_{n=a}^{b-1}\frac{F(n)}{n(n+1)}.
 \tag{1.1}
\]

这是概率权平均，权重准确为

\[
 \lambda_{a,b}(n)=\frac{ab}{(b-a)n(n+1)},\qquad
 \sum_{n=a}^{b-1}\lambda_{a,b}(n)=1.
 \tag{1.2}
\]

取 `X_k=2^k`，`k>=1`，`r_k=2^{s_k}`，`0<=s_k<k`，
`M_k=X_k/r_k=2^{t_k}`。令

\[
 a_{k,i}=X_k+i r_k,\qquad
 H_{k,i}=H[a_{k,i},a_{k,i+1}),\quad 0\le i<M_k.
\]

定义两个非负统计：

\[
\boxed{C_k^{\rm h,+}
=\max_{d=1,2,\ldots,M_k/2\atop d\ {\rm dyadic}}
\frac1{X_kd}\sum_{i=0}^{M_k-1-d}
(H_{k,i+d}-H_{k,i})_+^2,}
\tag{1.3}
\]

\[
\boxed{B_k^{\rm h,+}
=\frac{(H_{k+1,0}-H_{k,M_k-1})_+^2}{X_k}.}
\tag{1.4}
\]

`d` 是块索引距离；分母是 `X_k d`。跨窗两块可以宽度不同。
一个桥准确跨过 `2X_k`，没有删去该合数位置的整数背景。起始均值固定为
`H_{1,0}=F(2)=2-log 2`，只需一个已知普通素数值。

### 1.1 非负调和梯形亏缺

对两个有序不交块 `[a,b)`、`[c,d)`，`a<b<=c<d`，令

\[
\Omega(m)=
\begin{cases}
0,&m\le a,\\
(1/a-1/m)/\beta_{a,b},&a<m<b,\\
1,&b\le m\le c,\\
(1/m-1/d)/\beta_{c,d},&c<m<d,\\
0,&m\ge d.
\end{cases}
\tag{1.5}
\]

则 `0<=Omega<=1`，并准确有

\[
 H[c,d)-H[a,b)
=\sum_m\Omega(m)
-\sum_{p\ {\rm prime}}\Omega(p)\log p.
\tag{1.6}
\]

第一项仍遍历全部整数。其准确背景为

\[
 \sum_m\Omega(m)
=\frac{H_d^{\rm harm}-H_c^{\rm harm}}{\beta_{c,d}}
-\frac{H_b^{\rm harm}-H_a^{\rm harm}}{\beta_{a,b}},
\qquad H_n^{\rm harm}=\sum_{j=1}^n\frac1j.
\tag{1.7}
\]

证明：`F(n)=sum_{m<=n}b_m`，`b_m=1-1_{m prime}log m`。交换有限和，
源 `m` 的系数是右块的概率尾减左块的概率尾。望远镜求和给 (1.5)，
完整背景等于两个概率块的平均位置之差，给 (1.7)。公共前史恰好相消，
各块内和跨窗的亏缺使用同一非负核类；正化均发生在完整差取得之后。

## 2. 有向嵌入不再支付块内点恢复费用

第8、9轮的有向二幂点对嵌入应用于**均值序列本身**，准确给

\[
 H_{k,M_k-1}-H_{k,0}
\le t_k\sqrt{X_kC_k^{\rm h,+}},
\tag{2.1}
\]

\[
 H_{k,i}-H_{k,0}
\le(t_k+1+\sqrt2)\sqrt{X_kC_k^{\rm h,+}}.
\tag{2.2}
\]

定义可显示的全局上包络

\[
\begin{aligned}
U_k={}&2-\log2+
\sum_{j=1}^{k-1}\left[
t_j\sqrt{X_jC_j^{\rm h,+}}+
\sqrt{X_jB_j^{\rm h,+}}\right]\\
&+(t_k+1+\sqrt2)\sqrt{X_kC_k^{\rm h,+}}.
\end{aligned}
\tag{2.3}
\]

完整窗用 (2.1)，跨窗用 (1.4)，最后一窗用 (2.2)，故

\[
\boxed{H_{k,i}\le U_k\quad(0\le i<M_k).}\tag{2.4}
\]

这里未从平均值恢复 `F(n)`，所以第9轮 `O(r_k)` 的点恢复项不出现；
原全局水平由 `2-log 2` 和全部实际跨窗正桥确定。

如果对每个 `epsilon>0` 均有

\[
C_k^{\rm h,+}+B_k^{\rm h,+}\ll_\epsilon X_k^\epsilon,
\tag{2.5}
\]

则对每个 `nu>0`，存在 `K_nu` 使所有 k 满足

\[
U_k\le K_\nu X_k^{1/2+\nu}.
\tag{2.6}
\]

这是二幂几何级数求和：在 (2.5) 先使用任意更小指数，吸收
`t_j<=j` 与最后的 `k` 因子即可。所有充分大 k 的量词是必要的。

## 3. 原道路真实锚点的尾表示及边界成本

保留原完整道路

\[
q^*(y)=y(1+\gamma-\log y)+
\sum_{n\le y}(y/n-1)\Lambda(n).
\tag{3.1}
\]

令 `F_psi(n)=n-psi(n)`，并定义准确的确定性修正

\[
R_N=N(H_N^{\rm harm}-\log N-\gamma),\qquad0<R_N<\tfrac12.
\tag{3.2}
\]

最后的界可直接由凸函数 `1/t` 的梯形界得到：

\[
0<\log(1+1/n)-1/(n+1)
<\tfrac12(1/n-1/(n+1));
\]

从 `n=N` 求和。

### 3.1 先有限望远镜，再处理无穷边界

由 (3.1) 直接相减，

\[
\frac{q^*(n)}n-\frac{R_n}n
-\frac{q^*(n+1)}{n+1}+\frac{R_{n+1}}{n+1}
=\frac{F_\psi(n)}{n(n+1)}.
\tag{3.3}
\]

所以对任意整数 `T>N`，

\[
q^*(N)=\frac NTq^*(T)+
N\sum_{n=N}^{T-1}\frac{F_\psi(n)}{n(n+1)}
+R_N-\frac NT R_T.
\tag{3.4}
\]

无穷端没有被任意设成零。第8轮已证明的绝对零点展开是

\[
q^*(y)=\log(2\pi)+
\sum_\rho\frac{y^\rho}{\rho(1-\rho)}-T(y),
\qquad \sum_\rho\frac1{|\rho(1-\rho)|}<\infty.
\tag{3.5}
\]

非平凡零点均满足 `0<Re rho<1`。除以 y，逐项趋零并由可求和系数支配，
故**无条件**有 `q*(y)/y ->0`。这里复用前驱完整展开及其经典零点输入，
不假设 RH，不要求最右零点存在，也没有重新计算零点。
因此 (3.4) 给准确收敛的尾恒等式

\[
\boxed{q^*(N)=R_N+
N\sum_{n=N}^\infty\frac{F_\psi(n)}{n(n+1)}.}\tag{3.6}
\]

不需要先宣称该有符号尾绝对收敛。

### 3.2 普通素数方向保留高次幂的有利符号

`F_psi=F-(psi-theta)`，且 `psi-theta>=0`。高次幂尾绝对收敛，因为

\[
\sum_p\sum_{j\ge2}\frac{\log p}{p^j}
=\sum_p\frac{\log p}{p(p-1)}<\infty.
\]

故

\[
\boxed{q^*(N)\le\tfrac12+
N\sum_{n=N}^\infty\frac{F(n)}{n(n+1)}.}\tag{3.7}
\]

如果 N 是某个粗块的端点，右侧尾完整划分成 (1.1) 的块，因此

\[
q^*(N)\le\tfrac12+N\sum_{[a,b)\subset[N,\infty)}
\beta_{a,b}\,H[a,b).
\tag{3.8}
\]

给定 `0<nu<1/2`，若 (2.6) 成立，块内 `t>=X_k`，所以

\[
\boxed{q^*(N)\le\tfrac12+
\frac{K_\nu}{1/2-\nu}N^{1/2+\nu}}
\tag{3.9}
\]

对每个真实粗端点成立。证明是对有限尾先用 `H<=U`，然后令尾端趋∞，
再用 `sum beta X_k^{1/2+nu}<=int_N^infty t^{-3/2+nu}dt`。
这是完整道路真实值的上界，前史已由准确归一化和尾边界消化。
有限个已计算窗口本身不提供未知未来尾的统一上界。

## 4. 从粗端点回到真实全部整数点

原源 `Lambda(n)>=0`，分布意义下

\[
(q^*)''(y)=-1/y+\sum_n\Lambda(n)n^{-1}\delta_n.
\]

对粗间隙 `[a,b]`，真实端点割线记为 `J_[a,b]`。比较二阶导数，得到

\[
\boxed{q^*(y)\le J_{[a,b]}(y)
+\frac{(y-a)(b-y)}{2a},\qquad a\le y\le b.}\tag{4.1}
\]

这是原道路的连续界；正的源跳跃只使上凸偏差更小。对
`a>=X_k`、`b-a=r_k`，点值费用不超过 `r_k^2/(8X_k)`。
因 `y^{1/2+nu}` 为凹函数，(3.9) 的两个真实端点插值仍受同一幂函数控制：

\[
q^*(y)\le\tfrac12+
\frac{K_\nu}{1/2-\nu}y^{1/2+\nu}
+\frac{r_k^2}{8X_k},\quad X_k\le y\le2X_k.
\tag{4.2}
\]

特别地，闭整数窗口满足

\[
\|(q^*)_+\|_{w,[X_k,2X_k]}
\le\frac{\sqrt{X_k+1}}{2X_k}
+\frac{K_\nu}{1/2-\nu}\sqrt{X_k+1}X_k^{-1/2+\nu}
+\frac{r_k^2\sqrt{X_k+1}}{8X_k^2}.
\tag{4.3}
\]

所有端点均在闭窗口中；最后项是一条显式充分界，未优化其常数。

## 5. 四分之一次方规模的无独立道路锚点判据

选择

\[
r_k=2^{\lfloor3k/4\rfloor},\qquad
M_k=2^{\lceil k/4\rceil}.
\tag{5.1}
\]

**定理。** 对真实普通素数的 (1.3)、(1.4)，

\[
\boxed{\mathrm{RH}
\iff \forall\epsilon>0,\ C_k^{\rm h,+}+B_k^{\rm h,+}
\ll_\epsilon2^{\epsilon k}
\iff C_k^{\rm h,+}+B_k^{\rm h,+}\ll k^4.}
\tag{5.2}
\]

**逆向。** 因 `r_k^2<=X_k^{3/2}`，(4.3) 的最后项有界，前两项为
`O_nu(X_k^nu)`。逐 dyadic 窗求和，任意缩小 nu，得到原完整道路的单侧
正平方能量 `S_+(q*;B)=B^{o(1)}`。第9轮完整单侧 Landau 判据推出 RH。

**正向。** 记 `w_{k,i}` 为旧普通均值，
`M_X^F=max_{X<=n<2X}|F(n)|`。从 (1.2)，逐点准确有

\[
|r\lambda_{a,a+r}(n)-1|\le(r-1)/X,
\]

因此

\[
|H_{k,i}-w_{k,i}|\le\frac{r_k-1}{X_k}M_{X_k}^F.
\tag{5.3}
\]

对差的正平方使用 `(u+v)_+^2<=2u_+^2+2v^2`，保持同一中心和同一 d，
得到

\[
\boxed{C_k^{\rm h,+}
\le2C_k^{\rm uniform,+}
+\frac{8r_k}{X_k^2}(M_{X_k}^F)^2.}\tag{5.4}
\]

注意第二项的分母是 `X_k^2`；若直接用每个 H 的绝对值控制所有差，
将产生不必要的 `M_k` 因子。

RH 下，前驱的 Selberg 输入给 `C_uniform<=K_full<<k^2`，并有
`M_X^F<<sqrt X(log X)^2`。后者也可不增加外部输入地由第8轮**双侧**
全中心统计 `K_full<<k^2` 配合无平均的有向嵌入、真实二幂桥推得：
对 F 和 −F 各应用同一嵌入，单窗增幅为 `O(k^2 sqrt X)`，再求和。
代入 (5.4)，因 `r_k<=X_k`，得到 `C_h<<k^4`。
两个相邻窗口的绝对 F 界直接给 `B_k<<k^4`。证毕。

同一论证允许 `r_k<=X_k^{3/4+o(1)}`，只要每窗均值个数为二幂。
本稿固定 (5.1)，使新增观察数量明确：每窗约 `X^{1/4}` 个调和均值、
原有二幂块距离，以及一个真正跨窗的正桥。

## 6. 算术目标、匹配返回与数据成本

剩余目标是对**新的**非负调和梯形亏缺同时控制窗内正差平方和跨窗正差。
这个目标与 RH 等价；本稿没有给出其所需无条件增长界。

真实道路 `q_D` 若满足前驱完整匹配误差 `||q_D-q*||_w` 一致趋零，
则正部能量及真实端点的返回按前驱完整匹配界支付；本文并未把一族随
窗口变化的 `D` 直接置入无穷尾 (3.6)。无穷尾恒等式作用于固定参考源
`Lambda`，再返回每个实际窗口。

旧普通块均值没有记录 `1/[n(n+1)]` 权矩，不能据此精确重建 H。
有限新计算可复用已认证素数对数，另做真实加权前缀；如重新筛取，应计入
全前缀取得成本。桥 k 需要第 k+1 窗的第一个均值，不能从最后一个已有
窗口自行补出。解析尾没有被当成有限算法免费获得的输入。

## 7. 正桥检测到的明确盲区

以下只对一般 `F(n+1)-F(n)<=1` 源类，不是实际普通素数反例。
每窗选择上述 quarter r，定义

\[
F(n)=c_k+((n-X_k)\bmod r_k),\quad X_k\le n<2X_k,
\qquad c_{k+1}=c_k+r_k.
\tag{7.1}
\]

窗内上升为 1、复位负跳跃为 `1-r_k`，窗边界准确上升 1。
对块左端 a，令

\[
m_r(a)=\sum_{v=0}^{r-1}
\frac{a(a+r)}{r(a+v)(a+v+1)}v.
\tag{7.2}
\]

则 H=`c_k+m_r(a)`。把 a 暂作正实变量，该概率权仍归一化。
其对数导数 score 为

\[
s_a(v)=1/a+1/(a+r)-1/(a+v)-1/(a+v+1).
\]

score 随 v 递增，跨度至多 `2(r-1)/a^2`。概率权微分给
`m'_r(a)=Cov(v,s_a(v))`，由单调协方差非负及取值区间的
`|Cov(U,V)|<=range(U)range(V)/4`，有

\[
0\le m'_r(a)\le\frac{(r-1)^2}{2a^2}.
\tag{7.3}
\]

故 lag d 的均值差不超过 `d r^3/(2X^2)`。用
`(M-d)d<=M^2/4` 得

\[
\boxed{C_k^{\rm h,+}\le\frac{r_k^4}{16X_k^3}\le\frac1{16}.}
\tag{7.4}
\]

另一方面，权重随 v 递减，所以 `m_r(a)<=(r-1)/2`，且下窗
`m_{r_{k+1}}(2X)>=0`。于是

\[
H_{k+1,0}-H_{k,M-1}\ge r_k/2,
\qquad
\boxed{B_k^{\rm h,+}\ge\frac{r_k^2}{4X_k}.}\tag{7.5}
\]

quarter r 给后者为 `X^{1/2}` 阶，而窗内 C 一致有界。
这准确说明本构造新增的桥并非被窗内亏缺自动支付。

## 8. 作者核验与依赖

`check_harmonic_bridge.py` 使用 `fractions.Fraction` 检验：概率权与完整
背景、非负梯形源恒等式、普通/调和统计的 (5.4)、有限归一化道路望远镜
(3.3)–(3.4)、正源对连续抛物线支付的有利方向，以及 (7.4)–(7.5)
的有限几何。证书记录实际计数。无界结论由上述解析证明承担。

必要前驱：第8轮 `directed_dyadic` 有向点对嵌入、
`arithmetic_sampling/DYADIC_WINDOWS_AND_INTEGER_BRIDGES.md` 的 Selberg
输入及完整整数桥；`return_energy/LOGARITHMIC_RETURN_ENERGY.md` (2.1)
的完整零点展开。第9轮 `block_means/COARSE_BLOCK_MEANS_AND_RH.md` 和
`moving_shift_return/SUBPOLYNOMIAL_ONE_SIDED_ENERGY_AND_QUARTER_MEANS.md`
的单侧完整能量判据。本稿是作者推导与作者核验，不是独立 Review 或
形式证明器结果。
