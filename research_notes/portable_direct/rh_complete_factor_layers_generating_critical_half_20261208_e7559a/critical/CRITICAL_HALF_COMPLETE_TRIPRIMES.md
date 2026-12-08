# 平方根截断：完整三素因子层的第一个非零项

日期：2026-12-08。作者分支 `critical_half`。保留原固定核 Omega_x、
真实端点、普通素数和全部实际整数源；本篇明确把辅助除数截断改为
R=floor(sqrt X)。本结论不改变原 R=floor(X^(2/3)) 家族的已证范围，
也不宣告任何 RH 等价无界预算已经关闭。

## 1. 完整结论

令 L=log X，z=L/60，W 为不超过 z 的素数乘积，R=floor(sqrt X)。
实际系数为
\[
\lambda_d=\frac{\mu(d)d}{\varphi(d)}
\sum_{\substack{m\le R/d\\(m,d)=1}}\frac{\mu(m)^2}{\varphi(m)},
\qquad L_R(n)=\sum_{d\mid n,d\le R}\lambda_d.
\tag{1.1}
\]
nu(n) 表示带重数的素因子个数。对固定 0<a<b，以及支撑于 [a,b]
的有界变差函数 f，
\[
\boxed{
\sum_{\nu(n)=3,(n,W)=1}L_R(n)f(n/X)
=-\frac{\pi^2X}{6L}\int_a^b
f(u)\left(c_S-\frac12\log u\right)du+o_f(X/L).
}
\tag{1.2}
\]
余项对有固定 sup 范数与总变差上界的 f 族一致。求和保留 p^2q
和 p^3。此处 c_S=gamma_E+sum_p log(p)/(p(p-1))。

写 s=log 2，
\[
A_{3,1/2}(x)=\sum_{\nu(n)=3,(n,W)=1}L_R(n)\Omega_x(n),
\quad
p_{1,1/2}(t)=2sc_S-\tfrac12(2s\log t+5s^2-2s).
\]
则一致于 1/2<=t<=2，
\[
\boxed{A_{3,1/2}(Xt)/(Xt)
=-\pi^2p_{1,1/2}(t)/(6L)+o(1/L).}
\tag{1.3}
\]
由前驱的 c_S>1 和 log 2<3/4，
\[
p_{1,1/2}(t)\ge s(2c_S+1-7s/2)>3s/8>0.
\tag{1.4}
\]
因此完整三因子观察最终严格为负，在整个闭 t 窗口一致保有 X/L
规模。这是零首项后的实际下一项，不是从首项为零推测误差。

## 2. 真互素精细常数与临界逐点有界性

伴随 `TRUE_LOCAL_INVERSION.md` 已证明：对至多 j 个素数、每个
至少为 3 的平方自由 d，且所有 y>0，
\[
\frac d{\varphi(d)}h_y^{(d)}
=\log y+c_S+\sum_{p\mid d}\frac{\log p}{p}+O_j(y^{-1/4}).
\tag{2.1}
\]
统一尾的常数为 C_0 乘
product_(p|d) [p/(p-1)]/[1-p^(1/4)/(p-1)]；证明包括 y<1
和无限局部逆级数的尾。因此对实际活跃 d，
\[
\lambda_d=\mu(d)\left(\log(R/d)+c_S+
\sum_{p\mid d}\frac{\log p}{p}\right)+O_3((R/d)^{-1/4}).
\tag{2.2}
\]
局部修正是 O(log z/z)，并非粗估计所产生的 O(L/z)。

对互异 n=p_1p_2p_3~X，令 alpha_i=log(p_i)/log n。有限差分
\[
V_3(r;\alpha)=\sum_{S\subseteq\{1,2,3\}}
(-1)^{|S|}(r-\alpha_S)_+
\]
由补集配对及 sum_S (-1)^|S|(r-alpha_S)=0 得 V_3(1/2)=0。
正部函数的 Lipschitz 性于是给
\[
\left|\sum_{d\mid n,d\le R}\mu(d)\log(R/d)\right|
\le8|\log R-\tfrac12\log n|=O_{a,b}(1).
\]
常数项、局部修正及至多 8 个活跃尾也一致有界，故
\[
\boxed{|L_R(p_1p_2p_3)|=O_{a,b}(1).}
\tag{2.3}
\]
这包括除数恰好等于 R 的点。

定义中心域为 p_1<p_2<p_3，p_i>z，n 属于 [aX,bX]，且 p_3^2<n。
若活跃除数集合稳定等于 d<sqrt n，则中心域只有空集及三个单因子
活跃，(2.2) 主式为
\[
\log n-2\log R-2c_S-\sum_i\log(p_i)/p_i.
\tag{2.4}
\]
外域 p_3>sqrt n 则只有 1,p_1,p_2,p_1p_2 活跃；其对数、常数及
局部 log(p)/p 修正全部抵消。

## 3. 除数壳层及逐点尾的全部支付

前驱的普通素数定理经粗化和分部求和给
\[
\pi(y)\ll y/\log y,\quad
\sum_{p\le y}1/p\ll\log\log(3y),\quad
\sum_{p\le y}\log(p)/p\ll\log y,\quad
\sum_{p>z}\log(p)/p^2\ll1/z.
\tag{3.1}
\]
先指定至少为 (aX)^(1/3) 的最大素因子，再对另外两个因子求调和和，
可得全体互异三因子数 N_3(X)<<X(log L)^2/L。

取 T=L^16。把存在真除数 d 属于 [R/T,TR] 的源称为坏点。d 若为
单素数，它自己在壳层；若为两素数乘积，互补素数 n/d 位于
[cR/T,CRT]，其中 c,C 仅依赖 a,b。因此每个坏点有一个素数在
这个扩大壳层。固定该素数 p 后，另外两因子的乘积尺度 Y=X/p，
log Y 与 L 同阶；先对较小因子求和给半素数数目 O(Y log L/L)。
壳层素数的调和质量 O((1+log T)/L)，故
\[
N_{\rm bad}(X,T)\ll X\log L(1+\log T)/L^2
\ll X(\log L)^2/L^2.
\tag{3.2}
\]
(2.3) 保证每个坏点只付 O(1)，没有额外 L。

好点每个活跃除数满足 R/d>T；其尾总和 O(X(log L)^2/L^5)。
所有局部修正总绝对和为
O((X(log L)^2/L)(log z/z))=O(X(log L)^3/L^2)。
再用 2log R-log X=O(X^(-1/2))，得到强于带符号求和的归约：
\[
\boxed{
\sum_{\substack{n=p_1p_2p_3\in[aX,bX]\\p_1<p_2<p_3,\ p_i>z}}
\left|L_R(n)-\mathbf1_{p_3^2<n}
\{\log(n/X)-2c_S\}\right|
\ll_{a,b}X(\log L)^3/L^2.
}
\tag{3.3}
\]
截断不稳定、端点和全部逐点尾都已在这个绝对误差内。

## 4. 重复因子

对 n=p^2q，若 p<=cX^(1/4)，固定 c 足够小，则 q>R。实际平方
自由除数只看 radical(n)，故前驱的准确区间恒等式给
\[
L_R(p^2q)=h_R^{(p)}-h_{R/p}^{(p)}\ge0,
\quad L_R(p^2q)\ll\log p+1.
\]
q 的数目 O(X/(p^2L))，所以这部分总绝对质量
\[
\ll(X/L)\sum_{p>z}(1+\log p)/p^2
\ll X/(Lz)=O(X/L^2).
\tag{4.1}
\]
若 p>cX^(1/4)，直接数所有 q 也只有 O(X^(3/4)) 个源；每个实际
权 O(L)，故质量 O(X^(3/4)L)=o(X/L)。p^3 已包含在后一上界。

## 5. 中心域的密度和小因子端

中心单纯形为 alpha_i>0、sum alpha_i=1、max alpha_i<1/2。
无序互异源的密度常数是
\[
J=\frac16\int_{\max\alpha_i<1/2}
\frac{d\alpha_1d\alpha_2}{\alpha_1\alpha_2\alpha_3}.
\tag{5.1}
\]
固定 a=alpha_1 后，1/2-a<alpha_2<1/2；积分得
\[
J=\tfrac13\int_0^{1/2}\frac{-\log(1-2a)}{a(1-a)}da
=\tfrac13\int_0^1\frac{-\log(1-t)}{t(1-t/2)}dt.
\]
因 1/[t(1-t/2)]=1/t+1/(2-t)，两个积分分别为 zeta(2) 和
sum_(m>=1)(-1)^(m-1)/m^2=zeta(2)/2。因此
\[
\boxed{J=\pi^2/12.}\tag{5.2}
\]
1/6 准确保留有序与无序三因子的重数。

为支付小因子端，固定 0<delta<1/8。若最小素数 p<=X^delta，
中心条件和 q<=r 强制 c sqrt X/p<=q<=C sqrt(X/p)。q,r 的对数均
与 L 同阶。对 r 用(3.1)，对 q 的壳层调和和使用
O((1+log p)/L)，可得该端的点数
\[
\ll\frac X{L^2}\sum_{z<p\le X^\delta}\frac{1+\log p}{p}
\ll\delta X/L+X\log L/L^2.
\tag{5.3}
\]
这是先令 X 无穷后可令 delta 趋零的统一算术费用。

在 alpha_i>=delta 的紧域，三次一维 Stieltjes 分部求和以普通
素数定理把 d pi(y) 换为 dy/log y。每个素数至少固定常数乘
X^delta；前驱 PNT 的指数型 log 误差，乘任何固定次对数仍为
o(X/L)。固定其他变量后，单项式截断域在每个变量上是一段区间，
相应 BV 部分求和适用。

令 n=Xu、p_i=n^(alpha_i)。准确 Jacobian 为
\[
\frac{dp_1dp_2dp_3}{\log p_1\log p_2\log p_3}
=\frac{X\,du\,d\alpha_1d\alpha_2}
{(L+\log u)\alpha_1\alpha_2\alpha_3}.
\tag{5.4}
\]
先 X 无穷，再用(5.3)令 delta 趋零，即得中心源对固定 BV 权 g 的
测度为 (JX/L) integral g(u)du+o(X/L)。指标权的累积分布极限连续；
由单调性得 u 上一致收敛，再分部求和给固定 BV 范数类的一致性。
所以这里没有未经支付地把 PNT 用于 p~log X。

对 g(u)=f(u)(log u-2c_S) 应用该测度，结合(3.3)、(4.1)，即得(1.2)。

## 6. 核与真实混合块

原核准确矩为 integral Omega_1(v)dv=2s，
integral Omega_1(v)log v dv=5s^2-2s。取 f_t(u)=Omega_t(u)，其支撑
包含于 [1/2,8] 且 BV 范数一致有界，得到(1.3)。

实际普通素数组 P_(1/2)(x)=sum_p(h_R-log p)Omega_x(p) 由同一
一维素数部分求和给 P_(1/2)(Xt)/(Xt)=-s+O(1/L)。

采用前驱非负外窗 chi(t)=psi(t)-psi(2t)：psi=1 在 t<=1，
psi=2t^3-9t^2+12t-4 在 [1,2]，其后为零。准确矩为
\[
\int\chi(t)dt=3/4,\qquad
\int\chi(t)\log t\,dt=3s/4-7/16.
\tag{6.1}
\]
配对为 integral chi(x/X)U(x)V(x) dx/x^2。于是实际双向混合块是
\[
\boxed{
2\langle P_{1/2},A_{3,1/2}\rangle
=\frac{\pi^2s^2}{3}
\left(\frac32c_S+\frac{19}{16}-\frac{21}{8}s\right)
\frac XL+o(X/L).
}\tag{6.2}
\]
由 c_S>1、s<3/4，括号严格大于 23/32，主系数严格大于
23*pi^2*s^2/96>0。更具体地，atanh 的前两项给 s>56/81>69/100；
对 1/(1+t^2) 在 [0,1] 的八项有限交错几何下界积分给 pi>3。
所以主系数严格大于 985527/960000>1。未计算有效数值起点，
最终严格性是存在性结论。

## 7. 整数观察与结论边界

这里不借用 2/3 家族的源平方和。当前实际普通素数绝对源质量
A_P=O(X)，由(3.3)、(4.1)和中心测度，三因子绝对源质量 A_3=O(X/L)。
令 mathcal P 表示第6节的双线性配对，其整数版本把积分替换为
同一闭整数窗求和。前驱对任意有限真实源的通用转移给
\[
|\mathcal P^{\mathbb Z}-\mathcal P^c|
\le73A_PA_3/(4X^3)=O(1/(XL)).
\tag{7.1}
\]
双向混合块 2 mathcal P 的绝对转移界相应为两倍，但仍为
O(1/(XL))。因此(6.2)原样适用于真实闭整数窗。若把普通素数与全部三因子源
的每一异源配对先取正部，所得预算至少为(6.2)，最终严格大于
\[
\frac X{\log X}.
\tag{7.2}
\]
平方根截断确实消掉三因子层的 X 首项，但留下了这个正混合次项；
逐项正部拆分仍不是次多项式预算。此结论不把 r=1/2 自动接入
此前 r=2/3 的每个保真或谱判据。全部层的真实联合剩余仍开放。

有限证据检查新局部逆卷积、中心/外部子集系数和外窗矩；完整
渐近论证由本篇与局部逆卷积证明承载。作者检查不等于正式验证
或独立 Review。前驱数值程序未重新执行。
