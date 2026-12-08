# 完整素因子层、整生成函数与临界截断的真实剩余

日期：2026-12-08（Asia/Hong_Kong）

Researcher-ID: EM-DIRECT-E7559A / TASK_RESEARCH  
既有 Activity-ID: RA-D2F111EA1C0D4B1DBEFBC1B4  
科学前驱：e9bc54b41c00bf6def246ab8fcdaa30d30e6338d

## 本轮结果

本轮继续原固定核下的真实素数—合数联合余量，完成四项相连的推进：

1. 将完整半素数结果推广到每个固定素因子层的全部因子比例，得到准确的
   单纯形主系数；真实内层互素条件、小素因子面及重复因子的费用均已支付。
2. 求出这些主系数的整生成函数，证明全部系数绝对可和且总和准确为1，
   并认证保留32层后的绝对系数尾小于 \(8.1\times10^{-20}\)。
3. 完整三素因子层及完整至少四素因子层都具有负线性主项；后者与普通素数组
   的实际混合项仍最终大于 \(X/25\)。
4. 在平方根截断下，三素因子的线性主项准确消失，但完整真实下一项产生
   正的 \(X/\log X\) 混合预算。进一步调节截断的固定倍数，可以消掉该混合
   首系数；优化后的三素因子能量仍保有明确的 \(X/\log^2X\) 正余量。

这些结论给出了新的实际源渐近式与截断优化结果。原 \(G\) 的无界负节点数量
幂次节省、全部有符号联合余量的次多项式估计仍未取得。

## 一、固定对象与真正保留的源

原核保持为
\[
\Omega_x(n)=
\begin{cases}
2-2x/n,&x<n\le2x,\\
4x/n-1,&2x<n<4x,\\
0,&\text{其余},
\end{cases}
\]
原观察仍是
\[
G(x)=\sum_{n\ge1}\Omega_x(n)
-\sum_{p\ \mathrm{prime}}\Omega_x(p)\log p.
\]
全部整数与合数背景、普通素数、倒数权和真实端点均保留。

本轮分析的是前驱已建立的实际粗源分解。写
\[
X=2^k,\quad L=\log X,\quad z=L/60,\quad
W=\prod_{p\le z}p,
\]
一个窗口内 \(R,W\) 固定。真实除数系数为
\[
h_y=\sum_{m\le y}\frac{\mu(m)^2}{\varphi(m)},\qquad
L_R(n)=\sum_{\substack{d\mid n\\d\le R}}
\frac{\mu(d)d}{\varphi(d)}
\sum_{\substack{m\le R/d\\(m,d)=1}}
\frac{\mu(m)^2}{\varphi(m)}.
\tag{1.1}
\]
\(\nu(n)\) 表示含重数的素因子个数。定义完整因子层
\[
A_j(x)=\sum_{\substack{\nu(n)=j\\(n,W)=1}}L_R(n)\Omega_x(n),
\qquad j\ge2.
\tag{1.2}
\]
因此 \(p^2q\)、\(p^3\) 等源仍属于对应层。
普通素数组为
\[
P(x)=\sum_p(h_R-\log p)\Omega_x(p),
\]
在充分大的窗口全部活跃普通素数均超过 \(R,z\)，所以这个表达与真实
保留素数源完全相同。准确总关系为
\[
F=P+\sum_{j\ge2}A_j.
\tag{1.3}
\]
\(F\) 是前驱用于比较原 \(G\) 的实际修正观察。本报告不把某个分层函数
的能量直接当成 \(G\) 或 \(F\) 的总能量。

使用同一个非负外窗
\[
\chi(t)=\psi(t)-\psi(2t),\quad
\psi(t)=
\begin{cases}
1,&t\le1,\\
2t^3-9t^2+12t-4,&1\le t\le2,\\
0,&t\ge2.
\end{cases}
\]
它支撑于 \([1/2,2]\)，\(\int\chi(t)dt=3/4\)。配对与能量为
\[
\langle U,V\rangle_\chi^c
=\int\chi(x/X)\frac{U(x)V(x)}{x^2}\,dx,
\qquad E_\chi^c(U)=\langle U,U\rangle_\chi^c.
\tag{1.4}
\]
闭整数版本按真实整数 \(x\in[X/2,2X]\) 求和；外窗端点权准确为零。

## 二、全部固定素因子层的单纯形定理

固定 \(0<r<1\)，取 \(R=\lfloor X^r\rfloor\)。对正坐标
\(\alpha_1+\cdots+\alpha_j=1\)，令
\[
V_j(r;\alpha)=\sum_{S\subseteq[j]}(-1)^{|S|}
\left(r-\sum_{i\in S}\alpha_i\right)_+,
\tag{2.1}
\]
\[
c_j(r)=\frac1{j!}
\int_{\alpha_i>0,\ \sum_i\alpha_i=1}
\frac{V_j(r;\alpha)}{\alpha_1\cdots\alpha_j}
\,d\alpha_1\cdots d\alpha_{j-1}.
\tag{2.2}
\]
积分采用消去最后坐标的标准测度；\(1/j!\) 保留无序互异因子的准确计数。

本轮证明：对每个预先固定的 \(j\ge2\)，及支撑于固定正紧区间、具有统一
有界变差范数的权 \(f\)，
\[
\boxed{
\sum_{\substack{\nu(n)=j\\(n,W)=1}}L_R(n)f(n/X)
=Xc_j(r)\int f(u)du+o_j(X).}
\tag{2.3}
\]
它覆盖整个因子比例空间，不再要求各因子都处于平衡盒。

### 1. 互素条件与最小因子相消

前驱输入为
\[
h_y=\log y+c_S+O(y^{-1/4}),\qquad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\]
保留内层互素条件，先在真实有限除数和中逐项支付误差。对平方自由
\(n=p_1\cdots p_j\asymp X\)，设
\(Y=\log n\)、\(\alpha_i=\log p_i/Y\)，则
\[
L_R(n)=YV_j(\log R/Y;\alpha)+O_j(1).
\tag{2.4}
\]
所有 \(p_i>z=L/60\)，因此粗互素误差 \(O_j(L/z)\) 已经是固定常数；
接近 \(d=R\) 的截断尾也包含在这里。

把含某个指标与不含该指标的子集配对，得到
\[
\boxed{|V_j(r;\alpha)|\le2^{j-1}\min_i\alpha_i.}
\tag{2.5}
\]
这个最小因子决定了边界的可控性。单纯形上
\[
\int_{\min\alpha_i\le\delta}
\frac{|V_j|}{\prod_i\alpha_i}\,d\alpha
\ll_j\delta(1+|\log\delta|)^{j-2}.
\tag{2.6}
\]
因而全部系数积分绝对收敛。

### 2. 真实算术边界与重复因子

仅证明积分可积还不够。本轮对真实素数和也支付同尺度的边界：选最小素数
\(p\) 和最大素数 \(q\)，先用 \(q\gg X^{1/j}\) 得最后变量计数
\(O_j(X/(mL))\)，其余因子用素数倒数和控制。结合(2.5)，得到
\[
\sum_{\min\log p_i/\log n\le\delta}
|YV_j|\ll_j X\delta(1+|\log\delta|)^{j-2}+o_j(X).
\tag{2.7}
\]
固定层的源数为 \(O_j(X(1+\log L)^{j-1}/L)\)，故(2.4)逐源的固定
误差合计为 \(o_j(X)\)。重因子源则有
\[
\sum_{\substack{\nu(n)=j,(n,W)=1\\n\text{非平方自由}}}|L_R(n)|
\ll_j XL\sum_{p>z}p^{-2}
\ll_j X/\log z=o_j(X).
\tag{2.8}
\]
在 \(\min\alpha_i\ge\delta\) 的固定内部，普通素数定理进行逐变量
部分求和。先让 \(X\to\infty\)，再让 \(\delta\downarrow0\)，即得(2.3)。
较小的 \(p\asymp\log X\) 没有被当作大幂尺度的素数变量处理。

代回原核，\(\int\Omega_t(u)du=2t\log2\)，于是
\[
\boxed{A_j(Xt)/(Xt)=2\log2\,c_j(r)+o_j(1)}
\tag{2.9}
\]
均匀于整个 \(1/2\le t\le2\)。完整证明见
`COMPLETE_FIXED_FACTOR_LAYERS.md`。

## 三、全部主系数的整生成函数

记 \(c_1(r)=r\)。本轮取得
\[
\boxed{
\mathscr C(w,r)=\sum_{j\ge1}c_j(r)w^j
=\frac{\sin\pi w}{\pi}
\int_0^r\left(\frac{1-t}{t}\right)^w dt,
\qquad \Re w<1.}
\tag{3.1}
\]
右端的延拓是 \(w\) 的整函数，并满足
\[
\boxed{\mathscr C(w,r)=w+\mathscr C(-w,1-r).}
\tag{3.2}
\]

证明先对每个固定 \(j\) 处理双 Laplace 变换。总坐标和为 \(t\) 时的
单纯形系数记为 \(I_j(t,r)=c_j(r/t)\)，则
\[
\int_0^\infty\!\int_0^\infty e^{-ut-vr}I_j(t,r)drdt
=\frac{\log(1+v/u)^j}{j!v^2}.
\tag{3.3}
\]
候选积分的双变换是 \(((1+v/u)^w-1)/v^2\)。在零点逐阶展开后，用
Laplace 唯一性识别每一个系数，避免预先交换尚未控制的无限层积分。
Beta 积分和 Gamma 反射给(3.2)，由两个交叠半平面直接构造整延拓。

因此对于每个正整数 \(m\)，
\[
\mathscr C(m,r)=m,\qquad \mathscr C(-m,r)=0.
\]
特别地，下列都是绝对收敛的准确恒等式：
\[
\boxed{\sum_{j\ge1}c_j(r)=1,\qquad
\sum_{j\ge2}c_j(r)=1-r,}
\tag{3.4}
\]
\[
\sum_{j\text{ 偶}}c_j(r)=\frac12,\qquad
\sum_{\substack{j\ge3\\j\text{ 奇}}}c_j(r)=\frac12-r.
\tag{3.5}
\]
截断敏感度也有准确闭式。若 \(\ell=\log((1-r)/r)\)，则
\[
\boxed{c_j'(r)=\frac{\operatorname{Im}(\ell+i\pi)^j}{\pi j!}.}
\tag{3.6}
\]

### 可复算的层尾

令
\[
\tau_r=\sqrt{\pi^2+\log^2(r/(1-r))},\qquad
K_r=\max(r,1-r)/\pi.
\]
任取 \(q>1\)，圆周 Cauchy 界给
\[
\boxed{\sum_{j>J}|c_j(r)|
\le\frac{q+K_re^{\tau_rq}}{(q-1)q^J}.}
\tag{3.7}
\]
在原 \(r=2/3\) 下，全部有理支付认证：

| 保留层数 \(J\) | \(\sum_{j>J}|c_j(2/3)|\) 的严格上界 |
|---:|---:|
| 16 | \(10^{-5}\) |
| 32 | \(8.1\times10^{-20}\) |
| 64 | \(10^{-55}\) |

32层实际使用的有理上界小于 \(7.973\times10^{-20}\)。
这说明系数尾衰减快于任意固定几何级数。

### 已经可以交换什么

对原 \(r=2/3\) 家族，令真实余层 \(A_{>J}=A-\sum_{j=2}^J A_j\)。
前驱给出实际总合数系数，故对每个固定 \(J\)，
\[
\frac{A_{>J}(Xt)}{Xt}=2\log2\sum_{j>J}c_j(2/3)+o_J(1).
\tag{3.8}
\]
因而确实有
\[
\lim_{J\to\infty}\limsup_{X\to\infty}
\sup_{1/2\le t\le2}|A_{>J}(Xt)/(Xt)|=0.
\tag{3.9}
\]
这里的顺序保留为先固定 \(J\)、后取 \(X\) 极限。取得
\(J=J(X)\) 时的真实一致误差，是进一步把系数求和用于联合余量的关键对象。
固定32层的 \(10^{-19}X\) 级线性费用仍不是次多项式费用。

## 四、完整三素因子和至少四素因子的实际符号

从(3.1)或本轮独立的截断单纯形计算，可得
\[
c_2(r)=-r\log r-(1-r)\log(1-r),
\]
\[
c_3(r)=\frac12\int_0^r\log^2\frac{1-t}{t}dt-\frac{\pi^2r}{6}.
\tag{4.1}
\]
独立计算保留两个发散截面的相消，先得到
\(c_3''(r)=\log(r/(1-r))/(r(1-r))\)，再用端点及反射确定积分常数。

在 \(r=2/3\) 时，令
\[
h=\log3-\tfrac23\log2,\qquad
c_3=c_3(2/3),\qquad \tau_4=\tfrac13-h-c_3.
\]
真实完整组的主系数如下：

| 源组 \(U\) | \(U(Xt)/(2\log2\,Xt)\) 的极限 | 最终符号 |
|---|---:|---:|
| 普通素数组 \(P\) | \(-1/3\) | 负 |
| 全部半素数 \(A_2\) | \(0.63651416829481281845\ldots\) | 正 |
| 全部三素因子 \(A_3\) | \(-0.26122535012787852282\ldots\) | 负 |
| 全部至少四素因子 \(A_{\ge4}\) | \(-0.04195548483360096229\ldots\) | 负 |

四个主系数准确相加为零。42位向外区间保存在有理证书中；显示的小数为
该证书的缩写。

若 \(a\le b\le c\)、\(a+b+c=1\)，三因子的逐比例对数主权准确是
\[
V_3(2/3;a,b,c)=-\max\{0,\min(a,2/3-c)\}.
\tag{4.2}
\]
这给出了完整三因子负主项的几何来源。

写 \(v=(-1/3,h,c_3,\tau_4)\)、\(U=(P,A_2,A_3,A_{\ge4})\)，实际 Gram
首项为
\[
\bigl(\langle U_i,U_j\rangle_\chi\bigr)
=3(\log2)^2Xvv^T+o(X).
\tag{4.3}
\]
具体混合系数经有理区间认证为
\[
2\langle P,A_3\rangle_\chi
=(0.25101301356155332047\ldots)X+o(X),
\]
\[
2\langle P,A_{\ge4}\rangle_\chi
=(0.04031527827740594383\ldots)X+o(X).
\tag{4.4}
\]
所以对所有充分大的 \(X\)，
\[
\boxed{2\langle P,A_3\rangle_\chi>X/4,
\qquad 2\langle P,A_{\ge4}\rangle_\chi>X/25.}
\tag{4.5}
\]
这些是完整真实源组的结论，连续与闭整数配对均成立；本轮没有计算有效起点。

若把所有异源配对先逐项取正部，再相加，则三个不相交的组配对
\((P,A_3)\)、\((P,A_{\ge4})\)、\((A_3,A_{\ge4})\) 已经给出
\[
\mathcal B_{\rm off}^+(X)
\ge(0.32292240988951393332\ldots)X+o(X)>8X/25
\tag{4.6}
\]
最终成立。这个方便的下界用于说明分组取正部的实际费用，不宣称是全预算的
最优常数。它与先合并全部有符号非对角项后再取正部的目标 \((C_k)_+\)
是不同的操作。

## 五、真实互素源的精细局部反演

本轮另得到一条可复用的精细公式。对平方自由 \(d\)，每个素因子至少为3，
令
\[
h_y^{(d)}=\sum_{\substack{m\le y\\(m,d)=1}}\frac{\mu(m)^2}{\varphi(m)}.
\]
用准确局部逆级数
\[
h_y^{(d)}=\sum_{m:\ p\mid m\Rightarrow p\mid d}
\left(\prod_{p\mid d}\left(-\frac1{p-1}\right)^{v_p(m)}\right)h_{y/m}
\]
可以保留两个准确局部矩，得到
\[
\boxed{
\frac d{\varphi(d)}h_y^{(d)}
=\log y+c_S+\sum_{p\mid d}\frac{\log p}{p}+E_d(y),}
\tag{5.1}
\]
\[
|E_d(y)|\le C_0y^{-1/4}
\prod_{p\mid d}\frac{p/(p-1)}{1-p^{1/4}/(p-1)}.
\tag{5.2}
\]
对固定因子数，这是全 \(y>0\) 的统一尾。证明把 \(h_y=0\) 延拓到
\(y<1\)，并支付逆级数超过真实截断的尾。
因此局部互素偏差准确到 \((\log p)/p\)，比直接删除互素条件产生的
\(O(L/p)\) 费用小。这正是下一阶结论所需的改进。

## 六、平方根截断下的完整下一项

本节明确改用 \(R=\lfloor\sqrt X\rfloor\)，原核和粗源定义保持不变。
补集反射
\[
V_j(r;\alpha)=(-1)^jV_j(1-r;\alpha)
\]
使所有奇数 \(j\ge3\) 的 \(r=1/2\) 线性主权都为零。
本轮对 \(j=3\) 实际推进到下一阶：
\[
\boxed{
\sum_{\substack{\nu(n)=3\\(n,W)=1}}L_R(n)f(n/X)
=-\frac{\pi^2X}{6L}
\int f(u)\left(c_S-\tfrac12\log u\right)du+o(X/L).}
\tag{6.1}
\]

### 四项关键支付

对互异三因子，准确有限差分先给 \(|L_R(n)|=O(1)\)。取
\(T=L^{16}\)，把某个真除数在 \([R/T,TR]\) 的源单独处理。

| 来源 | 所付绝对量级 |
|---|---:|
| 截断壳层坏点 | \(O(X(\log L)^2/L^2)\) |
| 好点的 \(h_y\) 尾 | \(O(X(\log L)^2/L^5)\) |
| 全部局部互素修正 | \(O(X(\log L)^3/L^2)\) |
| 重复因子 \(p^2q,p^3\) | \(O(X/L^2)+O(X^{3/4}L)\) |

其中重复因子的小底数部分使用真实正区间恒等式
\(L_R(p^2q)=h_R^{(p)}-h_{R/p}^{(p)}\ll\log p+1\)，从而把费用压到
\(X/(Lz)\)。这些量级全部为 \(o(X/L)\)。

好点若最大素因子小于 \(\sqrt n\)，活跃除数为 \(1,p_1,p_2,p_3\)，
主式为 \(\log(n/X)-2c_S\)；其余区域连同局部修正准确相消。
中心域的无序密度是
\[
\frac16\int_{\max\alpha_i<1/2}\frac{d\alpha_1d\alpha_2}
{\alpha_1\alpha_2\alpha_3}=\frac{\pi^2}{12}.
\tag{6.2}
\]
中心域小因子端的真实点数另外支付为
\(O(\delta X/L+X\log L/L^2)\)，因此同样覆盖全部因子比例。

### 回到混合项

写 \(s=\log2\)，设
\[
p_{1,1/2}(t)=2sc_S-\tfrac12(2s\log t+5s^2-2s).
\]
则
\[
A_{3,1/2}(Xt)/(Xt)=-\pi^2p_{1,1/2}(t)/(6L)+o(1/L),
\]
且 \(p_{1,1/2}(t)>3s/8\) 在整个闭窗成立。实际混合项是
\[
\boxed{
2\langle P_{1/2},A_{3,1/2}\rangle_\chi
=\frac{\pi^2s^2}{3}
\left(\frac32c_S+\frac{19}{16}-\frac{21}{8}s\right)
\frac XL+o(X/L).}
\tag{6.3}
\]
主系数严格大于 \(985527/960000>1\)，所以实际混合项最终大于
\(X/\log X\)。闭整数新增误差为 \(O(1/(XL))\)；这里根据当前实际
源绝对质量重新支付，没有借用另一截断参数的全源平方和。

## 七、优化截断倍数后的剩余能量

现在允许
\[
R_\xi=\lfloor e^\xi\sqrt X\rfloor.
\]
对每个固定 \(\xi\)，第六节证明把 \(c_S\) 换成 \(c_S+\xi\) 即可；
对任意预先固定的有界 \(\xi\) 区间，误差还可一致控制。
令
\[
\boxed{\xi_*=-c_S-\frac{19}{24}+\frac74\log2.}
\tag{7.1}
\]
完整三因子的混合项首系数简化为
\[
\boxed{
2\langle P_\xi,A_{3,\xi}\rangle_\chi
=\frac{\pi^2(\log2)^2}{2}(\xi-\xi_*)\frac XL+o(X/L).}
\tag{7.2}
\]
所以选 \(\xi=\xi_*\) 确实能够消掉这一实际混合项的 \(X/L\) 首项。

同一选择仍留下三因子层在窗口内的 \(\log t\) 变化。准确外窗矩为
\[
M_0=\frac34,\quad
M_1=\frac34s-\frac7{16},\quad
M_2=\frac98s-\frac34s^2-\frac{35}{96}.
\]
于是
\[
V_\chi=M_2-M_1^2/M_0
=2s-\frac32s^2-\frac{119}{192}>0.
\tag{7.3}
\]
对每个固定 \(\xi\)，得到真实能量的准确首项
\[
\boxed{
E_\chi(A_{3,\xi})
=\frac{\pi^4s^2}{36}
\{V_\chi+3(\xi-\xi_*)^2\}\frac X{L^2}
+o(X/L^2).}
\tag{7.4}
\]
因此优化后的系数仍是明确正数
\[
\boxed{
M_*:=\inf_{\xi\in\mathbb R}
\lim_{X\to\infty}\frac{L^2}{X}E_\chi(A_{3,\xi})
=\frac{\pi^4s^2}{36}V_\chi>0.}
\tag{7.5}
\]
本轮严格有理区间为
\[
0.0595707510972376387606012375802846040454
<M_*<
0.0595707510972376387606012375802846040455.
\]
连续与原闭整数能量均适用。对任意有界的移动 \(\xi(X)\)，一致误差还给
\(E_\chi(A_{3,\xi(X)})\ge(M_*+o(1))X/L^2\)。
这精确区分了两个效果：调节截断能够抵消一个积分混合首系数；同一标量
参数不能消掉完整窗口里的非恒定三因子轮廓。其余合数层与它的有符号
联合抵消仍然需要保留。

## 八、验证、文件与实际成本

本轮的数学证明由以下材料共同承载：

- `COMPLETE_FIXED_FACTOR_LAYERS.md`：完整固定层源定理与全部边界支付。
- `generating/COMPLETE_LAYER_GENERATING_FUNCTION.md`：双变换、整延拓、求和与层尾。
- `arithmetic/COMPLETE_TRIPRIME_COEFFICIENT.md`：独立三因子积分及实际四组相关。
- `critical/TRUE_LOCAL_INVERSION.md` 与 `critical/CRITICAL_HALF_COMPLETE_TRIPRIMES.md`：
  真互素精细常数及临界完整下一项。
- `shifted/`：截断倍数调节、准确窗矩及优化后的剩余能量。

新程序只计算有理子集代数、有限局部卷积、带明确余项的初等函数级数、
准确多项式窗矩和系数区间。前驱程序未重新运行，也没有新增原 \(G\)
节点或非平凡零点查询。复算的实际文件、输入摘要和比较结果记录在
`REPLAY_DEPENDENCIES.json` 与 `REPLAY_RESULT.json`；作者核对记录单独保存。

统一入口已实际执行一次：六份冻结证明输入全部匹配；五个新生成器产生的
六份 JSON 全部与保存版本 **BYTE_EXACT**。调节截断分支读取的正是这次
新生成的三素因子常数证书。没有重新运行历史主程序。

源材料来自真实普通素数定理、已冻结项目证明及本轮新推导。
外部输入的准确条款与链接见 `SOURCE_NOTES.md`。
本轮四条作者路线之间做了数学交叉核对；其性质是作者检查。

完整交付包保留本轮新材料和完整714文件前驱包，沿前驱目录可继续追溯
更早证明、固定输入、脚本与保存回执。报告自身不承担远程发布状态；
实际 Source、Activity、全局日志及备份回执在交付包的 publication 目录和
另附交付回执中记录。

## 九、现在集中的未闭合算术对象

原负节点数量目标仍是
\[
J^{(4)}_{k,-}=O(X^{1/4-\delta})\qquad\text{某个固定 }\delta>0,
\]
或已建立的单侧能量接口。当前保真粗源族对应的真实剩余，则仍要求对
全部有符号非对角相关先合并后估计 \((C_k)_+\)，不能用逐源取正部预算替代。

本轮把接续方向进一步明确为两个可具体研究的对象：

1. 将每个固定层的 \(o_j(X)\) 改成对增长层数 \(j\le J(X)\) 足够一致的
   真实算术估计，同时保留高层有符号余量。整生成函数已经解决主系数求和，
   尚需完成的是算术误差的一致性。
2. 在临界调节后保留三因子的非恒定轮廓，与其他完整层共同估计。单独优化
   三因子层仍有(7.4)的正能量；它揭示应继续联合处理的具体函数方向。

上述两个对象是本次推导所支持的接续方向，不作为其他可能路线的必要性断言。
本轮没有新的 formal Result 或 independent Review；历史
NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED 状态保持原记录的范围。
