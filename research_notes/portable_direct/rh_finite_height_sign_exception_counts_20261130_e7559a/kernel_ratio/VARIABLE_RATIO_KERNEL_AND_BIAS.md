# 可变倍率单核：准确谱幅值、较短源跨度与偏置阈值

日期：2026-11-30（Asia/Hong_Kong）。作者分支 kernel_ratio_r12；统筹身份
EM-DIRECT-E7559A / TASK_RESEARCH。直接科学前驱为 Source
26e4da82e916de0191dc55181ff70de1b92e7fdf 的单核 Mellin 与平方偏置证明。
当前规范由统筹读取于 global main 3eeae65341abb8cd4cac529f29ecc126bcc3c20c、
EM control acc9fe73dd8cabcecd7423951db1adadee5866ee。

本稿沿用 P000 / Heartbeat X6 固定轴辅助标量观察范围，完整整数背景、
真实1/n、完整道路与实际端点保持原义。以下 a 始终是预先固定的实数 a>1；
没有把固定参数的渐近结论自动用于随 x 任意变化的 a。

## 1. 固定倍率 a 的原道路核

定义峰值为1的非负核

\[
\Omega_{a,x}(t)=
\begin{cases}
\dfrac{a}{a-1}(1-x/t),&x<t\le ax,\\
\dfrac{a^2x/t-1}{a-1},&ax<t<a^2x,\\
0,&\text{其他}.
\end{cases}
\tag{1.1}
\]

其源跨度为[x,a²x]，完整背景与普通素数差为

\[
G_a(x)=\sum_{n\ge1}\Omega_{a,x}(n)
-\sum_{p\ {\rm prime}}\Omega_{a,x}(p)\log p.
\tag{1.2}
\]

保持原完整道路 q_D，令

\[
T_{D,a}(x)=
\frac{(a+1)q_D(ax)-a q_D(x)-q_D(a^2x)}{a-1}.
\tag{1.3}
\]

逐源作用于(y/m−1)_+，得到

\[
T_{D,a}(x)=ax\log a-\sum_m\Omega_{a,x}(m)D_m.
\tag{1.4}
\]

源位置m≤x的仿射贡献准确相消；m≥a²x时贡献为零。所有实端点均使用原道路
定义；若实际实现要取得这些点值，相关查询及完整前史仍计入成本。

定义

\[
Z_a(x)=\sum_n\Omega_{a,x}(n),\quad
K_a(x)=ax\log a-Z_a(x),\quad
Q_a(x)=\sum_{p,j\ge2}\Omega_{a,x}(p^j)\log p.
\]

参考源为Λ时准确有

\[
\boxed{G_a=T_a-K_a+Q_a.}\tag{1.5}
\]

积分背景为ax log a，核关于t的总变差是2，因此对所有实x

\[
|K_a(x)|\le2.\tag{1.6}
\]

这里用单位区间逐段积分—格点比较即可；非整数端点下没有沿用旧整数端点的
更强K≥0结论。

若F(t)=floor(t)−theta(t)，则相同概率尾计算还给

\[
A_a(x)=\frac{ax}{a-1}\int_x^{ax}\frac{F(t)}{t^2}\,dt,\qquad
G_a(x)=A_a(ax)-A_a(x).
\tag{1.7}
\]

## 2. 完整 Mellin 乘子与任一单侧能量

在Re s>1，对每个固定m直接分段积分得

\[
\int_0^\infty\Omega_{a,x}(m)x^{-s-1}\,dx
=m^{-s}\mathcal K_a(s),
\qquad
\boxed{\mathcal K_a(s)=
\frac{a(a^s-1)(a^{s-1}-1)}{(a-1)s(s-1)}.}
\tag{2.1}
\]

可去点的值为Kcal_a(0)=log a、Kcal_a(1)=a log a。其余零点只在Re s=0或1；
故1/2<Re s<1的所有非平凡ζ零点留数均保留。令

\[
D(s)=\zeta(s)+\zeta'(s)/\zeta(s)
+\sum_{p,j\ge2}\log p\,p^{-js}.
\]

准确有

\[
\int_1^\infty G_a(x)x^{-s-1}dx
=\mathcal K_a(s)D(s)-E_a(s),\qquad
E_a(s)=\int_{a^{-2}}^1G_a(x)x^{-s-1}dx,
\tag{2.2}
\]

其中E_a整函数。完整背景在s=1的主部相消，变换在实s>1/2局部全纯。

前驱的初等Chebyshev界给|F(t)|≤C_theta t、C_theta=4log2。由(1.7)求导，

\[
|G_a(y)-G_a(x)|\le L_a|y-x|,
\qquad
L_a=\frac{a(a+1)}{a-1}C_\theta(\log a+2).
\tag{2.3}
\]

于是完整整数单侧能量与连续能量之间仍只支付有界常数。应用前驱同一非负
Mellin Landau论证，任一预先固定符号分别满足

\[
\boxed{\mathrm{RH}
\iff S_\pm(G_a;B)=O_a(\log(2B))
\iff S_\pm(G_a;B)=B^{o(1)}.}\tag{2.4}
\]

RH正向可由原道路O(sqrt x)、(1.6)及高次幂O_a(sqrt x)得到。反向不要求
最右零点实部被取得。平方根网格的前驱证明也直接适用，常数L_0换为L_a；
完整中心窗[X,2X]所需源范围为2a²X。

## 3. 平方主项与准确正谱质量

在固定a下，由PNT对theta(t)分部积分，

\[
Q_{2,a}(x)=c_{\rm sq}(a)\sqrt x+o_a(\sqrt x),
\]

\[
\boxed{c_{\rm sq}(a)
=\int_1^{\sqrt a}\frac a{a-1}(1-u^{-2})du
+\int_{\sqrt a}^a\frac{a^2u^{-2}-1}{a-1}du
=\frac{2\sqrt a(\sqrt a-1)}{\sqrt a+1}.}
\tag{3.1}
\]

j≥3部分是O_a(x^(1/3)log x)，故Q_a具有相同主项。该平方主项无条件成立。

RH下写rho=1/2+i gamma，c_rho=1/(gamma²+1/4)>0，按重数计，并复用

\[
C_*=\sum_\rho c_\rho=2+\gamma_E-\log(4\pi).
\]

原三点组合的乘子为

\[
\frac{(a+1)a^\rho-a-a^{2\rho}}{a-1}
=e^{i\gamma\log a}
\frac{(a+1)\sqrt a-2a\cos(\gamma\log a)}{a-1}.
\tag{3.2}
\]

括号的分子至少为sqrt(a)(sqrt(a)−1)²>0。因此T_a/sqrt x等于绝对一致收敛、
非负谱系数的实概周期函数，在log x+log a处的值，加O_a(x^(−5/2))。
其准确谱质量为

\[
\boxed{C(a)=\frac{\sqrt a}{a-1}
\left[(a+1)C_*
-2\{q^*(a)-\log(2\pi)+\mathcal T(a)\}\right].}
\tag{3.3}
\]

这里不是分别支付三个道路值的绝对值；q*(a)由完整源前缀直到a取得，
保持其实际素数幂贡献。平凡零点尾具有初等闭式

\[
\mathcal T(a)
=\sum_{j\ge1}\frac{a^{-2j}}{2j(2j+1)}
=1+\log a+\frac{a-1}2\log(a-1)-\frac{a+1}2\log(a+1).
\tag{3.4}
\]

该式由1/[2j(2j+1)]=1/(2j)−1/(2j+1)的两条幂级数相减得到。

令delta(a)=c_sq(a)−C(a)。RH下准确有

\[
\liminf_{x\to\infty}\frac{G_a(x)}{\sqrt x}\ge\delta(a),
\qquad
\limsup_{N\to\infty}\frac{G_a(N)}{\sqrt N}=c_{\rm sq}(a)+C(a).
\tag{3.5}
\]

第二个等号使用有限频率同时回返、绝对尾与整数对数网格间距趋零。
第一个式子只宣称下界。

## 4. 1<a≤2内的唯一显式偏置阈值

在1<a≤2内，q*(a)=a(1+gamma_E−log a)，因为任何源贡献均为零。
置H=gamma_E+log(4pi)，则(3.3)化为

\[
C(a)=\sqrt a\left[
-H+2\log a-\log(a-1)
+\frac{a+1}{a-1}\log(a+1)-\frac{2\log2}{a-1}
\right].\tag{4.1}
\]

令u=(a−1)/(a+1)，于是0<u≤1/3，并设B(u)=delta(a)/sqrt(a)。准确地，

\[
B(u)=H+\log u-2\log(1+u)
+(1+u^{-1})\log(1-u)
+\frac{2u}{1+\sqrt{1-u^2}}.
\tag{4.2}
\]

直接求导得

\[
B'(u)=
-\frac4{1-u^2}-\frac{\log(1-u)}{u^2}
+\frac2{\sqrt{1-u^2}(1+\sqrt{1-u^2})}.
\]

因−log(1−u)>u+u²/2，且最后一项≥1，

\[
B'(u)>
\frac1u+\frac32-\frac4{1-u^2}\ge0
\qquad(0<u\le1/3).
\tag{4.3}
\]

最后一步用1/u≥3与4/(1−u²)≤9/2。故B严格递增。又B(u)→−∞当u→0+，
而前驱认证delta(2)>0，所以存在唯一a0∈(1,2)，且在该完整参数区间

\[
\boxed{\delta(a)>0\iff a>a_0.}\tag{4.4}
\]

本轮向外区间严格认证

\[
\boxed{
1.503428977223163312328208
<a_0<
1.503428977223163312328209.
}
\tag{4.5}
\]

相应a0²约为2.26029868955428690976。该阈值精确描述这个绝对谱幅值证书；
a≤a0时该证书没有严格正余量，实际G_a最终符号仍需其自身证据。

## 5. 每个固定a>a0均有最终符号等价判据

对a≥2，RH下不必逐个计算q*(a)。置s=sqrt a、v=(s−1)/(s+1)，粗谱界给

\[
C(a)\le C_*\,\frac{s(s+1)}{s-1}=\frac{C_*s}{v},
\]

\[
\delta(a)\ge s\left(2v-\frac{C_*}{v}\right)>0.
\tag{5.1}
\]

严格正性来自v随a递增，以及本轮认证

\[
2v(2)^2-C_*=34-24\sqrt2-C_*>0.
\tag{5.2}
\]

结合第4节，得到以下定理，全部量词中的a均预先固定：

\[
\boxed{
\text{对每个 }a>a_0,\quad
\mathrm{RH}
\iff G_a(N)\ge0\text{ 对全部充分大的整数 }N
\iff \sum_{N\ge2}G_a(N)_-^2/N^2<\infty.
}
\tag{5.3}
\]

也等价于全部充分大的实x上非负，以及前驱平方根网格全部节点最终非负。
正向使用严格偏置；反向使用(2.4)。a≥2处的谱比较在RH条件下进行，本稿
没有把该条件比较改写成精确常数函数C(a)在所有a≥2上的无条件全局界。

两个具有不同余量的较短核例子为

| a | 源跨度a² | delta(a)的严格下端 | 相比4x的源右端减少 |
|---|---:|---:|---:|
| 151/100 | 2.2801 | 0.00613723302822120430380680153615980 | 42.9975% |
| 8/5 | 2.56 | 0.07750650954373330088914425796291675 | 36% |
| 2 | 4 | 0.21997921744308347363772603210364505 | 0 |

较短源跨度同时伴随更小余量及变化后的L_a；这些比例不是整体运行时间加速。
完整中心窗的源上限从8X相应变为2a²X。

## 6. 有限高度零点验证的通用支付

这一节只假设|Im rho|≤H0的全部非平凡零点在临界线上，并令

\[
R_{H_0}=\sum_{|\Im\rho|>H_0}|c_\rho|,
\qquad c_\rho=1/[\rho(1-\rho)].
\]

这里使用前驱无条件完整零点展开及sum_rho c_rho=C_*；后一个恒等式也可由
xi'/xi在1与0处之差和函数方程得到。所有非平凡零点满足Re c_rho>0。
已验证低层的正谱质量C_low与(3.3)的有限道路表达满足准确关系

\[
C_{\rm low}
=C(a)+\frac{\sqrt a}{a-1}
\sum_{|\Im\rho|>H_0}c_\rho\{2a^\rho-(a+1)\}.
\]

共轭配对使右侧为实数。保留Re c_rho>0的方向，得到

\[
\boxed{
C_{\rm low}\le C(a)+
\frac{2a\sqrt a}{a-1}R_{H_0}.
}\tag{6.1}
\]

对x≥1，高层原三点量直接支付为

\[
|T_{\rm high}(x)|
\le\frac{2a(a+1)}{a-1}\,xR_{H_0}.
\tag{6.2}
\]

三点量的平凡零点尾具有有利符号。逐j的系数为

\[
\frac{a+a^{-4j}-(a+1)a^{-2j}}{a-1}
=\frac{(1-a^{-2j})(a-a^{-2j})}{a-1}>0,
\]

所以该尾在T_a中非负，可以在下界中直接丢弃。

假设在整个区间[sqrt x,a sqrt x]已知

\[
|\theta(t)-t|\le\varepsilon t.
\]

对平方核分部积分，准确总变差矩为

\[
\int_1^a u|f_a'(u)|du=2\sqrt a,
\qquad f_a(u)=\Omega_{a,1}(u^2).
\]

因此Q_a≥Q_2,a≥[c_sq(a)−2sqrt(a)epsilon]sqrt x。合并(1.6)、(6.1)、(6.2)：

\[
\boxed{
\frac{G_a(x)}{\sqrt x}\ge
\delta(a)-2\sqrt a\,\varepsilon
-\frac{2a\sqrt a}{a-1}R_{H_0}
-\frac{2a(a+1)}{a-1}R_{H_0}\sqrt x
-\frac2{\sqrt x}.
}\tag{6.3}
\]

本式只使用其明确的有限高度与theta输入，不假设完整RH。
式中的C(a)、delta(a)仍通过有限q*(a)的表达定义，因此可以无条件认证常数。
具体公开零点验证和theta上界由同轮finite_height分支核对，本稿没有另行
重复其文献计算。

当其他费用允许时，有限高度可覆盖的中心尺度受
delta(a)/C_tail(a)影响，其中C_tail(a)=2a(a+1)/(a−1)。
本轮少量明确参数的认证比较为：

| a | delta(a)严格下端 | delta(a)/C_tail(a)严格下端 |
|---:|---:|---:|
| 2 | 0.21997921744308347363772603210364505 | 0.01833160145359028946981050267530375 |
| 3 | 0.70527887538438589291842089256309575 | 0.05877323961536549107653507438025797 |
| 4 | 1.17373185827476143168497107820556867 | 0.08802988937060710737637283086541765 |
| 6 | 1.93239972491828317355434353038323258 | 0.11502379314989780794966330537995432 |
| 9 | 2.82974448893801348055061028356048787 | 0.12576642173057837691336045704713279 |
| 16 | 4.59116741492220803530277003033088874 | 0.12659468974969323626753961480691788 |
| 25 | 6.41658687440670691324079240437357660 | 0.11846006537366228147521462900381987 |

这是一组严格参数例证，不是全局最优性结论；放大a也扩大了源跨度a²及平方
输入区间，具体应用须保留这些费用。

## 7. 有限复算与前驱依赖

certify_kernel_ratios.py读取固定kernel_ratio_inputs.json，复用第11轮完整包
中的80位向外区间辅助函数、C_*与log(4pi)认证常数，以及该轮log3区间。
旧证书主程序不执行；辅助模块初始化会重新求log2，该费用明确计入。

脚本使用Fraction验证344个有理几何、10,281个原完整源脉冲、2,640个前史或
边界相消、864个Mellin整数矩、1,720个非负核探针及7个准确平方积分。
常数计算只分类2..25的24个整数，包含14个素数幂，没有新增素数筛、
零点求值或厚度指数。13个有限q*(a)值直接按完整有限源公式取得。

新增有限atanh级数共39次，含helper初始化；各实际参数和整数平方根参数
都保存在证书。所有符号判断使用Fraction或80位向外整数区间；阈值的唯一性
由(4.3)的解析证明承担，端点的严格异号由新证书承担。

复算命令：

    python kernel_ratio/certify_kernel_ratios.py --previous previous/riemann_single_kernel_bias_convex_fiber_20261130

可以用--output写临时证书，再与保存版本逐字比较。前驱依赖的完整相对路径和
SHA256保存在新证书中。经典输入PNT、ζ解析性质与非负Mellin引理沿用前驱
已经列明的原始来源。本分支是作者推导与作者核验。
