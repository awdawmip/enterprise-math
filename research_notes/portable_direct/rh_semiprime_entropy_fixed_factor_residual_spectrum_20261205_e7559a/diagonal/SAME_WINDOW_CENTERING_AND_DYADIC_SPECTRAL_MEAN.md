# 同一正窗的准确对角中心化、整数跨窗守恒与二幂谱均值

日期：2026-12-05（Asia/Hong_Kong）。作者分支：diagonal_normalization。
冻结直接前驱：Round20 Source 97615c4bf1bcb59e2fd971c5eac726e1f0537b0c。
范围保持原 P000 / Heartbeat X6 固定轴辅助标量观察，原核、全部整数与合数、
普通素数、倒数权、真实端点以及移动参数的逐窗固定约定。
本文是作者推导，不是正式独立 Review。

## 1. 本轮新增与复用范围

本文把已经付清混合项的同一个家族
\[
X_k=2^k,\qquad R_k=\lfloor X_k^{2/3}\rfloor,\qquad
W_k=\prod_{p\le(\log X_k)/60}p
\tag{1.1}
\]
的正窗对角推进到准确常数项与正的 \(1/\log\log X\) 项。
相应中心化非对角等于原 \(G\) 的真实整数能量加趋零误差。

第二个新增结论是保留真实上端边缘后的跨窗求和常数：
移动源的全部能量在相邻二幂正窗上累加，准确接回原累计整数能量，
其已付源修正绝对可求和。

第三个新增结论是在 RH 条件下，中心化实际非对角有明确的概周期能量轮廓，
其二幂 Cesaro 均值无额外频率非共振假设。原因是本正窗准确消去所有非零
二幂混叠频率，而不是假设零点虚部之间没有这种关系。

较早冻结稿 PRIME_SQUARE_BIAS_AND_SIGN_CRITERION.md §4.1 已经证明
\[
S_+(B)=(c_{\rm sq}^2+V_T)\log B+o(\log B)
\]
（RH 条件下），并证明最终正性和负部只留有限初段。本文复用该结果及绝对
谱展开，不把它们列作本轮新发现。Round20 已把整数—连续累计差强化为
一个收敛常数及显式尾费；这里进一步处理同一移动保留源的跨窗关联。

## 2. 真实源、同一外窗及其准确对数矩

原核和原 \(G\) 为
\[
\Omega_x(n)=
\begin{cases}
2-2x/n,&x<n\le2x,\\
4x/n-1,&2x<n<4x,\\
0,&\text{其他},
\end{cases}
\qquad
G(x)=\sum_n\Omega_x(n)-\sum_p\Omega_x(p)\log p.
\]
沿用冻结的 \(L_R,h_R,b_W(R),b_\infty(W)\)；实际保留源系数为
\[
a_n^{F}=\mathbf1_{(n,W)=1}
\{L_R(n)-\mathbf1_{n\ {\rm prime}}\log n\},\qquad
F(x)=\sum_n a_n^F\Omega_x(n).
\tag{2.1}
\]
一个窗口内 \(R,W\) 不变。令
\[
\psi(t)=
\begin{cases}
1,&t\le1,\\
2t^3-9t^2+12t-4,&1\le t\le2,\\
0,&t\ge2,
\end{cases}
\qquad \chi(t)=\psi(t)-\psi(2t).
\tag{2.2}
\]
正窗支持于 \([1/2,2]\)。以下以 \(\bullet=c,\mathbb Z\) 区分连续积分
和闭整数求和，且都使用 \(\chi(x/X)/x^2\)。
\[
E_{\chi,X}^{\bullet}(F)=\langle F,F\rangle_{\chi,X}^{\bullet},
\quad
D_{\chi,X}^{\bullet}(F)=
\sum_n(a_n^F)^2\langle\Omega_{\cdot}(n),\Omega_{\cdot}(n)\rangle_{\chi,X}^{\bullet},
\quad C_{\chi,X}^{\bullet}=E_{\chi,X}^{\bullet}-D_{\chi,X}^{\bullet}.
\tag{2.3}
\]
整数端点按原定义保留；正窗支撑端点的权准确为零。

写
\[
h=\log2,\qquad I=12-16h,\qquad d=Ih.
\]
直接积分两个真实多项式段给
\[
\int_{1/2}^2\chi(t)\frac{dt}{t}=h,
\qquad
\boxed{\int_{1/2}^2\chi(t)\log t\,\frac{dt}{t}
=\frac{19}{6}h-\frac92h^2.}
\tag{2.4}
\]
一个不含分段对数积分的核对方法是先令
\[
J=\int_1^2\psi(t)\frac{dt}{t}
=\frac{19}{6}-4h.
\]
把 \(\chi\) 的 Mellin 矩在零点展开，得到第二式为 \(hJ-h^2/2\)。
因此该正窗自身的对角常数恰为
\[
\boxed{
c_\chi=I\int_{1/2}^2\chi(t)\log t\,\frac{dt}{t}+dh
=d\left(\frac{19}{6}-\frac72h\right).
}
\tag{2.5}
\]
这不是硬窗口的常数 \(3dh/2\)。

## 3. 同一家族的完整对角展开

### 3.1 同权主式及所有低阶费用

Round18 的逐点平滑互素平方均值和普通素数分部积分，在同一正窗上积分给
\[
D_{\chi,X}^c(F)
=d\{\log X-h_R-b_W(R)\}+c_\chi
+O\!\left(\frac1{\log X}
+\mathfrak s(W)^3e^{-c\sqrt{\log X}}\right).
\tag{3.1}
\]
其中
\[
\mathfrak s(W)=\prod_{p\mid W}(1+p^{-3/4}).
\]
为核对常数，逐点三个源平方项的主式为
\[
\sum_n(a_n^F)^2\Omega_x(n)^2
=xI\{\log x-h_R-b_W(R)+h\}+\text{已付误差}.
\tag{3.2}
\]
它依次来自互素 \(L_R^2\)、\(-2h_R\) 倍的普通素数 \(\log p\) 项，
以及普通素数 \(\log^2p\) 项。后者的核对数矩是 \(Ih\)。
对 \(x\in[X/2,2X]\)，可选一个固定 \(r_0\in(2/3,1)\)，在充分大 \(X\)
使 \(R\le x^{r_0}\) 一致成立。这里没有把最左中心的适用条件省去。

前驱的统一周期余项及调和卷积分别给
\[
h_R=\log R+c_S+O(R^{-1/4}),
\]
\[
b_W(R)=b_\infty(W)
+O\!\left(\frac{\mathfrak s(W)}{P_W}(W/R)^{1/4}\right),
\quad
P_W=\frac{\varphi(W)}W,
\quad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\tag{3.3}
\]
在 (1.1) 下，\(\vartheta(z)\le5z\) 给 \(W\le X^{1/12}\)。因
\(\mathfrak s(W)/P_W=X^{o(1)}\)，周期费用为
\[
X^{-7/48+o(1)}.
\]
此外 \(R^{-1/4}=O(X^{-1/6})\)，取整使
\(\log R=(2/3)\log X+O(X^{-2/3})\)。
轮积平滑费用中 \(\mathfrak s(W)^3\) 为
\(\exp(O((\log X)^{1/4}))\)，可吸收入较小的正指数常数。
故所有这些费用小于 \(O(1/\log X)\)。

Round20 对真实对角的整数转移给
\[
|D_{\chi,X}^{\mathbb Z}(F)-D_{\chi,X}^{c}(F)|
\le\frac{73S_F}{4X^3}=O(\log X/X^2),
\tag{3.4}
\]
其中 \(S_F\) 是扩展源区间内实际系数的平方和。于是两个观察版本同样有
\[
\boxed{
D_{\chi,X}^{\bullet}(F)
=\frac d3\log X-dc_S-d\,b_\infty(W)+c_\chi
+O(1/\log X).
}
\tag{3.5}
\]

### 3.2 常数项与 Dickman 第二项

沿用 Round20 已证明的实际 \(1/p\) 除数分布结论
\[
b_\infty(W(z))
=c_{\rm D}\log z-\frac{a_{\rm D}}{\log z}
+O\!\left(\frac{\log\log z}{(\log z)^2}\right),
\qquad a_{\rm D}>\frac{479}{7200}.
\tag{3.6}
\]
其 \(c_{\rm D},a_{\rm D}\) 及误差均按已保存定义使用，不重算常数积分。
本节取
\[
\ell=\log\log X,\qquad \tau=\log((\log X)/60)=\ell-\log60.
\]
定义显式确定的中心函数
\[
\boxed{
H(X)=\frac d3\log X-dc_{\rm D}\tau-dc_S+c_\chi
+\frac{da_{\rm D}}{\tau}.
}
\tag{3.7}
\]
则
\[
\boxed{
D_{\chi,X}^{\bullet}(F)
=H(X)+O\!\left(\frac{\log\tau}{\tau^2}\right).
}
\tag{3.8}
\]
这里及以下的渐近式在 \(\tau\to\infty\) 使用。
也可写成
\[
D_{\chi,X}^{\bullet}(F)
=\frac d3\log X-dc_{\rm D}\ell+c_0
+\frac{da_{\rm D}}{\ell}
+O\!\left(\frac{\log\ell}{\ell^2}\right),
\tag{3.9}
\]
\[
\boxed{
c_0=d\left(c_{\rm D}\log60-c_S+\frac{19}{6}-\frac72\log2\right).
}
\tag{3.10}
\]
所有这些结论无条件，且使用已经付清混合项的原固定 \(2/3\) 家族。
公式给出渐近系数，没有新增其可计算的有限起点。

## 4. 中心化总相关的原整数能量解释

令 \(C_k=C_{\chi,X_k}^{\mathbb Z}\)、\(D_k=D_{\chi,X_k}^{\mathbb Z}\)，
\(Q_k=E_{\chi,X_k}^{\mathbb Z}(G)\)。Round20 已证明
\[
E_{\chi,X_k}^{\mathbb Z}(F_k)-Q_k=\varepsilon_k,
\]
\[
|\varepsilon_k|
<
260X_k^{-1/12}
+150(X_k^{-5/6}+X_k^{-5/12})
+O(\log X_k/X_k).
\tag{4.1}
\]
故对实际全非对角量，准确有
\[
C_k+D_k=Q_k+\varepsilon_k.
\tag{4.2}
\]
结合 (3.8)，得到
\[
\boxed{
C_k+H(X_k)
=Q_k+O\!\left(\frac{\log\tau_k}{\tau_k^2}\right).
}
\tag{4.3}
\]
其连续版本同样成立。特别地，无条件有单侧下界
\[
C_k\ge-H(X_k)-O(\log\tau_k/\tau_k^2).
\tag{4.4}
\]
这条式子确定了真实非对角的确定性负背景及尚未压住的非负能量余量。
它没有给 \(Q_k\) 或 \(C_k\) 的所需无界上界。

## 5. 真实上端边缘保留后的跨窗求和常数

本节的结论无条件。令
\[
q_n=\frac{G(n)^2}{n^2},\qquad S(B)=\sum_{1\le n\le B}q_n.
\]
固定家族适用的一个有限起点 \(k_0\)；例如可以沿用前驱
\(k_0=\max\{4,\lceil120/\log2\rceil\}\)。
逐个真实整数 \(n\) 有准确正窗分割
\[
\sum_{k=k_0}^{K}\chi(n/2^k)
=\psi(n/2^K)-\psi(n/2^{k_0-1}).
\tag{5.1}
\]
所有和式有限，因此交换次序不需任何收敛假设。
定义固定下端量和移动的真实上端量
\[
L_{k_0}=\sum_{n\ge1}\psi(n/2^{k_0-1})q_n,
\qquad
R_K=\sum_{2^K<n<2^{K+1}}\psi(n/2^K)q_n\ge0.
\tag{5.2}
\]
于是
\[
\boxed{
\sum_{k=k_0}^{K}Q_k=S(2^K)+R_K-L_{k_0}.
}
\tag{5.3}
\]
点 \(n=2^K\) 在 \(S\) 中，系数为 \(\psi(1)=1\)；
点 \(n=2^{K+1}\) 的系数为 \(\psi(2)=0\)。这些端点不被删去或平移。

由 (4.1) 的真实费用，
\[
\sum_{k=k_0}^\infty|\varepsilon_k|<\infty,\qquad
\sum_{k>K}|\varepsilon_k|=O(2^{-K/12}).
\]
因此存在由真实源决定的有限常数
\[
J=-L_{k_0}+\sum_{k=k_0}^\infty\varepsilon_k
\]
使
\[
\boxed{
\sum_{k=k_0}^{K}(C_k+D_k)
=S(2^K)+R_K+J+O(2^{-K/12}).
}
\tag{5.4}
\]
这是移动参数家族对原累计整数观察的真实跨窗转移。上端 \(R_K\) 被显式保留；
无条件证明没有把它当成有界量。常数 \(J\) 未作数值计算。
式 (5.4) 中使用准确 \(D_k\)。若把每个 \(D_k\) 换成 \(H(X_k)\)，
应另外保留 (3.8) 的累计误差；不能把逐窗 \(o(1)\) 自动写成可求和误差。

## 6. RH 下的中心化相关轮廓

以下第6–8节假设 RH。冻结的完整零点展开及平方素数主项给
\[
\frac{G(e^u)}{e^{u/2}}=f(u)+o(1),
\tag{6.1}
\]
其中
\[
f(u)=c_{\rm sq}
+2\sum_{\gamma>0}^{\rm distinct}A_\gamma\cos(\gamma(u+h)),
\quad c_{\rm sq}=6\sqrt2-8,
\tag{6.2}
\]
\[
A_\gamma=
\frac{m_\gamma(3\sqrt2-4\cos(\gamma h))}{\gamma^2+1/4}>0.
\tag{6.3}
\]
这里 \(m_\gamma\) 是同一个零点的实际重数，先按相同频率合并；
没有假设零点简单或不同虚部线性无关。
已证准确绝对质量为
\[
2\sum_{\gamma>0}A_\gamma=C_T,\qquad
C_T=\sqrt2\{3\log3-\gamma_E-\log(4\pi)\},
\]
\[
\delta_*=c_{\rm sq}-C_T>0.
\tag{6.4}
\]
故级数绝对一致收敛，且
\(\delta_*\le f(u)\le c_{\rm sq}+C_T\) 对所有实 \(u\) 成立。

定义完整能量轮廓
\[
\boxed{
\mathcal E_\chi(u)=
\int_{1/2}^2\chi(t)\,f(u+\log t)^2\,\frac{dt}{t}.
}
\tag{6.5}
\]
它是绝对一致收敛 Fourier 级数的概周期函数，并有
\[
h\delta_*^2\le\mathcal E_\chi(u)
\le h(c_{\rm sq}+C_T)^2.
\tag{6.6}
\]
把 (6.1) 在固定乘法窗上使用，再用 Round20 的原 \(G\) 整数误差，
得到
\[
Q_k=\mathcal E_\chi(kh)+o(1).
\tag{6.7}
\]
若需要速率，冻结 Dusart 界使平方素数的归一化误差为
\(O((\log x)^{-2})\)；三次以上素数幂为
\(O(x^{-1/6}\log x)\)，完整背景为 \(O(x^{-1/2})\)，
平凡零点更小。因此 (6.7) 的余项可取 \(O(k^{-2})\)。
这一步用的是先前已核的素数误差，不取得新素数表。
结合 (4.3)，有
\[
\boxed{
C_k+H(X_k)
=\mathcal E_\chi(kh)
+O\!\left(\frac{\log\tau_k}{\tau_k^2}\right)
\quad(\mathrm{RH}).
}
\tag{6.8}
\]
由此，RH 下相关的确定性趋势和有界剩余形状均被明确识别；
本文没有把这个概周期表达擅自替换为一个逐点收敛常数。

## 7. 原正窗准确消除全部非零二幂混叠

定义整函数型正窗 Mellin 变换
\[
M_\chi(s)=\int_{1/2}^2\chi(t)t^{s-1}\,dt.
\]
在 \(\Re s>0\) 直接换元、分部积分，得到
\[
\boxed{
M_\chi(s)=(1-2^{-s})\Psi(s),\qquad
\Psi(s)=-\frac1s\int_1^2\psi'(t)t^s\,dt.
}
\tag{7.1}
\]
右边在 \(s\ne0\) 的延拓与左边一致；零点的可去奇点给 \(M_\chi(0)=h\)。
因为 \(\psi'\) 紧支撑在 \([1,2]\)，\(\Psi\) 在每个非零纯虚点有限。
于是对每个非零整数 \(m\)，准确有
\[
\boxed{
M_\chi\!\left(\frac{2\pi im}{h}\right)=0.
}
\tag{7.2}
\]
这是既定正外窗自身的恒等式，不是零点虚部的算术假设。

### 7.1 纯虚轴零集及准确观察核

还可以完整确定该滤波器的纯虚轴零集。令 \(z=2^s\)，直接积分得
\[
\boxed{
M_\chi(s)=
\frac{6(z-1)(4sz+s-4z+5)}
{s z(s+1)(s+2)(s+3)}.
}
\tag{7.2a}
\]
在分母的有限零点处按原整函数的可去延拓理解。
若 \(s=i\nu\ne0\) 且第二个分子因子为零，则
\[
|(i\nu+5)|=4|i\nu-1|
\quad\Longrightarrow\quad \nu^2=3/5.
\]
然而
\[
s\Psi(s)=\int_1^2[-\psi'(t)]t^s\,dt,\qquad
-\psi'(t)=6(t-1)(2-t)>0\quad(1<t<2).
\]
当 \(|\nu|=\sqrt{3/5}\) 时，把这个积分旋转相位 \(-\nu h/2\)，其被积
函数的实部严格为正，因为 \(|\nu|h/2<1/2<\pi/2\)。
故第二个因子在全部非零纯虚轴上不为零。得到准确结论
\[
\boxed{
M_\chi(i\nu)=0
\iff \nu\in(2\pi/h)\mathbb Z\setminus\{0\}.
}
\tag{7.2b}
\]
各个零点都为简单零点。

因此，在绝对收敛概周期 Fourier 级数这一明确函数类内，
\[
\mathcal W_\chi f(u)=\int_{1/2}^2\chi(t)f(u+\log t)\frac{dt}{t}
\]
的核恰好由 \(h\)-周期、零均值的级数组成。
证明是逐频率乘以 \(M_\chi(i\nu)\)，再用 Fourier 系数的 Cesaro 唯一性。
这是该指定线性观察的完整核描述；原源、其他观察和后续操作仍保留其各自信息。

### 7.2 平方谱与二幂均值

为完整处理平方展开，令 \(\Gamma=\{0\}\cup\{\pm\gamma\}\)，
\[
b_0=c_{\rm sq},\qquad
b_\gamma=A_\gamma e^{i\gamma h},\qquad
b_{-\gamma}=\overline{b_\gamma}.
\]
则 \(\sum_{\gamma\in\Gamma}|b_\gamma|<\infty\)，因此
\[
\mathcal E_\chi(u)
=\sum_{\gamma,\lambda\in\Gamma}
b_\gamma b_\lambda
M_\chi(i(\gamma+\lambda))e^{i(\gamma+\lambda)u}
\tag{7.3}
\]
绝对一致收敛。

连续 Cesaro 平均只留下 \(\gamma+\lambda=0\)。
二幂样本 \(u=kh\) 的 Cesaro 平均可能留下所有
\((\gamma+\lambda)h\in2\pi\mathbb Z\)，但 (7.2) 把其中非零频率的
系数全部准确置零。因此两种均值完全相同：
\[
\boxed{
\lim_{K\to\infty}\frac1K\sum_{k=k_0}^{k_0+K-1}\mathcal E_\chi(kh)
=h\left(c_{\rm sq}^2+2\sum_{\gamma>0}^{\rm distinct}A_\gamma^2\right).
}
\tag{7.4}
\]
交换无限和与均值由 \(|M_\chi(i\nu)|\le h\) 和绝对双和支配。
没有使用零点间隔下界或线性独立，也没有要求控制任何小分母
\((\gamma+\lambda)^{-1}\)。

### 7.3 连续轮廓确实不是常数

RH 下，不是所有零点虚部都属于 \((2\pi/h)\mathbb Z\)。
否则 (6.4) 中每个余弦都为1，便有
\[
C_T=(3\sqrt2-4)C_*,
\qquad C_*=\sum_\rho(\gamma_\rho^2+1/4)^{-1}<1/16.
\]
冻结常数证书给 \(C_T>1/4\)，而 \(3\sqrt2-4<1/4\) 将右边压至
\(1/64\) 以下，矛盾。这里只读取已保存常数证书，没有新增零点数据。

选一个非二幂谐波的正虚部 \(\gamma_0\)。在 \(f^2\) 的频率 \(\gamma_0\) 上，
所有贡献共用相位 \(e^{i\gamma_0 h}\)，余下实系数全非负，
且 \(2c_{\rm sq}A_{\gamma_0}>0\)。因此该 Fourier 系数不为零。
由 (7.2b)，外窗没有删除这个频率，故 \(\mathcal E_\chi\) 非常数。

把 (1.1) 的同一公式延至实数 \(X\) 后，(3)–(6) 的一致证明仍成立，
所以 RH 下 \(C_{\chi,X}^{\mathbb Z}+H(X)\) 沿全部实数 \(X\to\infty\)
不趋于常数。沿全部正整数 \(X\) 也如此：\(\log(n+1)-\log n\to0\)，
而 \(\mathcal E_\chi\) 一致连续，整数对数网格能传递其不同的回返值。
这项非收敛结论不用于断言二幂子序列的非收敛；该子序列的确定结论是 (7.4)。

## 8. 实际闭整数总相关的准确 Cesaro 常数

记
\[
\mathcal M=c_{\rm sq}^2+V_T,\qquad
V_T=2\sum_{\gamma>0}^{\rm distinct}A_\gamma^2.
\]
这就是较早原累计能量定理的同一个系数，不新增一个不同的谱常数。
由 (6.8)、(7.4) 得到本轮同家族新接口
\[
\boxed{
\lim_{K\to\infty}\frac1K
\sum_{k=k_0}^{k_0+K-1}\{C_k+H(X_k)\}
=h\mathcal M
\quad(\mathrm{RH}).
}
\tag{8.1}
\]
再使用 (3.9) 的常数项，
\[
\boxed{
\lim_{K\to\infty}\frac1K
\sum_{k=k_0}^{k_0+K-1}
\left\{
C_k+\frac d3\log X_k-dc_{\rm D}\log\log X_k
\right\}
=h\mathcal M-c_0
\quad(\mathrm{RH}).
}
\tag{8.2}
\]
此外
\[
c_{\rm sq}^2<\mathcal M
\le c_{\rm sq}^2+\frac{C_T^2}{2},
\tag{8.3}
\]
因为正频率系数为正，其和为 \(C_T/2\)。不查询任何新零点即可得到这个区间。

还有一个直接的跨窗复核：RH 下 \(G(x)=O(\sqrt x)\)，使 (5.2) 中
\(R_K=O(1)\)。将已冻结的
\(S(2^K)=\mathcal M K h+o(K)\) 代入 (5.4)，除以 \(K\)，
再用 (3.8) 的 Cesaro 趋零误差，即得 (8.1)。
此证法与 (7.1)–(7.4) 的谱混叠消除相互吻合。

本节只给 Cesaro 极限，不声称相关逐点趋于常数，
也不声称累计振荡项具有 \(O(1)\) 原函数。后者需要额外控制小频率分母。

## 9. 有限核验、实际成本与未闭目标

扩展前先固定 (2.4)–(2.5) 的预测，然后由原 \(\psi\) 自动生成两段 \(\chi\)，
用4次准确符号定积分核对质量和对数矩，全部通过。
保存生成器还核对：

- \(\Psi(s)\) 的原多项式积分与分部积分式准确相同；
- 写 \(z=2^s\) 时 \(M_\chi(s)\) 的分子含 \(z-1\)，所以全部非零二幂混叠被消去；
- 有限实际辅助源 \(\Omega_x(3)-2\Omega_x(15)\)，二幂窗 \(k=1,2,3\)，
  逐个整数验证 (5.1)，并验证非零的真实下端 \(1/9\) 和真实上端项共同恢复 (5.3)。

生成器文件为 diagonal_moments.py；每次生成执行4次符号定积分、
32次有理原核调用、16个辅助源平方观察和16项分割恒等式检查。
前置预测探针单独执行过一次（4次定积分）；随后保存生成器执行一次。
统一重放如由 root 执行，应另计一次，不重复视为新数学数据。
没有新增原 \(G\) 查询、普通素数前缀筛、认证素数对数、Dickman 常数积分或零点查询。

本轮已确定同一家族对角的全部所列系数、中心化非对角的真实能量解释、
跨窗常数与 RH 下二幂均值。所需实际 \(C_k\) 正部的无界上界仍开放；
中心化不能把未估计的非负 \(Q_k\) 删除。
