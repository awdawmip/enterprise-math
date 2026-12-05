# 正外窗与二次周期原函数：实际混合项的进一步支付

第19轮作者分支：exception_arithmetic。
本稿只改变外层观察窗口的正权，不改变原 \(\Omega_x\)、G、普通素数、
完整整数与合数来源、真实端点或倒数权。
硬窗口的一次原函数定理与其端点项保留在同目录前稿。

## 0. 本扩展的新增小核对

在执行检查之前固定以下预测：
\[
\chi_-(t)=-16t^3+36t^2-24t+5\quad(1/2\le t\le1),
\]
\[
\chi_+(t)=2t^3-9t^2+12t-4\quad(1\le t\le2).
\]
两段在1处同值1、同导数0；在外端点1/2、2处函数与一阶导数都为0。
还预测
\[
\chi_+(t)+\chi_-(t/2)=1\quad(1\le t\le2),\quad
\int_{1/2}^2\chi(t)\frac{dt}{t}=\log2,
\]
以及原核测度的新加权变差
\[
\boxed{\int_{[1,4]}u^{-2}\,d|\nu|(u)=441/128}.
\]
检查方式为从上述两段多项式直接微分、积分，另从原 \(\Omega_1\) 的两段
独立生成 \(\nu\) 再积分；不运行任何前驱套件。
实际结果：PASS。两外端点的值和一阶导数、内部连接值和导数、
正分割多项式差、对数质量差全部准确为0；
二阶加权变差准确为441/128。

## 1. 一个准确正二幂分割

定义单调截断
\[
\psi(t)=
\begin{cases}
1,&t\le1,\\
1-3(t-1)^2+2(t-1)^3,&1\le t\le2,\\
0,&t\ge2,
\end{cases}
\quad
\chi(t)=\psi(t)-\psi(2t).
\tag{1.1}
\]
则 \(\chi\ge0\)，支撑在 \([1/2,2]\)，为 \(C^{1,1}\) 函数，
两外端点满足 \(\chi=\chi'=0\)。准确有
\[
0\le\chi\le1,\qquad |\chi'|\le3,\qquad |\chi''|\le24
\quad\text{几乎处处}.
\tag{1.2}
\]
两非零分段即第0节的多项式。

对 \(x>0\)，望远镜求和给
\[
\boxed{\sum_{k\in\mathbb Z}\chi(x/2^k)=1.}
\tag{1.3}
\]
每个 x 至多有两个非零项。在 \([X,2X]\) 上准确有
\[
\chi(x/X)+\chi(x/(2X))=1.
\tag{1.4}
\]
令
\[
\langle f,g\rangle_{\chi,X}
=\int_{X/2}^{2X}\chi(x/X)\frac{f(x)g(x)}{x^2}\,dx.
\]
对任意实函数 f，包括 \(G_+\) 或 \(G_-\)，非负性给
\[
\|f\|_{\chi,X}^2\le
\|f\|_{[X/2,X]}^2+\|f\|_{[X,2X]}^2,
\]
\[
\boxed{\|f\|_{[X,2X]}^2
\le\|f\|_{\chi,X}^2+\|f\|_{\chi,2X}^2.}
\tag{1.5}
\]
所以原 G 的二幂窗口能量有界性、次幂上界与相应单侧判据，
均可在这组正窗和原硬窗之间按相邻常数比较。

另由 (1.4) 换元，
\[
\boxed{\int_{1/2}^2\chi(t)\frac{dt}{t}=\log2.}
\tag{1.6}
\]
因此真实对角的主系数仍是前驱 \(d=(12-16\log2)\log2\)。

## 2. 主要加权定理

以下固定 \(X\ge2\) 和整数 \(2\le W\le R<X/2\)，W 平方自由。
在整个扩展窗口内，所有活跃普通素数都大于 W，
所以准确关系依旧为 \(G=F+B-\Delta\)。
所有 R、W 在一个正窗内固定。

定义真正的加权混合项
\[
M_{\chi,R,W}(X)=2\langle F_{R,W},B_{R,W}\rangle_{\chi,X},
\quad
\mathcal B_{X,R,W}=\frac{W^2R^3(X+WR^2)}{X^4}.
\]

**定理2.1。** 无条件有
\[
\boxed{
|M_{\chi,R,W}(X)|
<
230\,\frac{W^3R^4}{X^3}
+250\,\mathcal B_{X,R,W}.}
\tag{2.1}
\]
并且加权能量自身满足
\[
\boxed{
\left|\|F_{R,W}\|_{\chi,X}^2-\|G\|_{\chi,X}^2\right|
<
260\,\frac{W^3R^4}{X^3}
+150\,\mathcal B_{X,R,W}.}
\tag{2.2}
\]

若 \(R\le X^r,\ W\le X^w\)，其中 \(r>0,\ 0\le w\le r\)，
且实际仍满足 \(W\le R<X/2\)，则新区间
\[
\boxed{4r+3w<3}
\tag{2.3}
\]
给 \(M_{\chi,R,W}(X)\to0\) 和加权能量的绝对误差趋零。
因为第一项指数为 \(4r+3w-3<0\)，而
\[
3r+2w-3<-\frac34,\qquad
5r+3w-4<r-1<-\frac14.
\]

一个明确家族为
\[
R=\lfloor X^{2/3}\rfloor,\qquad
W=\prod_{p\le(\log X)/60}p\le X^{1/12}.
\tag{2.4}
\]
进入非平凡适用窗口后，
\[
|M_{\chi,R,W}(X)|
<
230X^{-1/12}+250(X^{-5/6}+X^{-5/12}),
\tag{2.5}
\]
\[
\left|\|F_{R,W}\|_{\chi,X}^2-\|G\|_{\chi,X}^2\right|
<
260X^{-1/12}+150(X^{-5/6}+X^{-5/12}).
\tag{2.6}
\]
此家族不满足硬窗口的 \(3r+2w\le2\) 条件；
本稿没有把 (2.5) 解释成原硬窗的同一估计。

## 3. 二次周期原函数的绝对质量

在前稿的 \(T'=S\) 后再取一次原函数
\[
U_{R,W}(t)=\frac1{8\pi^4}
\sum_q q^4b_q
\sum_{\substack{a\ne0\\(a,q)=1}}\frac{e(at/q)}{a^4}.
\tag{3.1}
\]
绝对收敛保证 \(U''=S\)。

前稿的 \(\sum_{n\le T}n/\varphi(n)<(5/2)T\) 给
\[
\sum_{n\le T}n^4/\varphi(n)<(5/2)T^4.
\]
用同一准确系数及 \(|I-h|\le I+h\)，得到
\[
\sum_q q^4|b_q|
<
\frac52R^4\left[
1+
P_W\sum_{s\mid W}\frac{s^4}{\varphi(s)}
\sum_{t\mid W}\frac1{\varphi(t)t^4}
\right].
\]
其中
\[
P_W\sum_{s\mid W}\frac{s^4}{\varphi(s)}
=\prod_{p\mid W}(p^3+1-p^{-1})<\frac54W^3,
\quad
\sum_t\frac1{\varphi(t)t^4}\le\zeta(4)<\frac98.
\]
于是
\[
\sum_q q^4|b_q|<\frac{245}{64}W^3R^4.
\tag{3.2}
\]

由 \(\zeta(4)=\pi^4/90\)，
\[
\boxed{\|U_{R,W}\|_\infty
\le\frac1{360}\sum_q q^4|b_q|
<\frac1{90}W^3R^4.}
\tag{3.3}
\]
对原背景及真实误差 \(e=\Delta-B\)，相同计算给
\[
\|U_\Delta\|_\infty<\frac1{144}R^4,\qquad
\boxed{\|U_e\|_\infty<\frac1{80}W^3R^4.}
\tag{3.4}
\]

## 4. 原 G 的二阶导数是实际跳跃测度

令 \(b_n=1-\mathbf1_{n\ {\rm prime}}\log n\)。
对一个实际源 n，核关于 x 的斜率跳跃分别为
\[
\frac4n\quad(x=n/4),\qquad
-\frac6n\quad(x=n/2),\qquad
\frac2n\quad(x=n).
\]
同位置相加后只会减少总变差。因此在
\(I=[X/2,2X]\) 上，
\[
\operatorname{TV}_I(G')
\le12\sum_{X/2\le n\le8X}\frac{|b_n|}{n}.
\tag{4.1}
\]
这里使用分布导数 \(dG'\)，没有把 \(G''\) 当作普通有界函数。

完整整数调和和不超过 \(\log16+2/X\)。
前驱的全局粗界 \(\vartheta(t)\le5t\) 给
\[
\sum_{X/2\le p\le8X}\frac{\log p}{p}
\le5+5\log16.
\]
所以对 X≥2，
\[
\boxed{\operatorname{TV}_I(G')<274.}
\tag{4.2}
\]

同一个粗界与前稿的准确 G、G' 表达式给
\[
\boxed{|G(x)|<18x,\qquad |G'(x)|<69
\quad(x\in I,\ \text{后一式几乎处处}).}
\tag{4.3}
\]
这些固定常数只用 \(\log2<7/10\)、\(|K(x)|\le1/(2x)\)
和 \(|K'(x)|\le4/x\)，不需要 Dusart 的精细大 x 界。

## 5. 两个端点消失后，二次积分的完整支付

令
\[
a(x)=\chi(x/X)\frac{G(x)}{x^3}.
\]
a 与 a' 在 X/2、2X 的内部迹都为0。
a' 是有界变差函数，且
\[
da'=\chi(x/X)x^{-3}\,dG'
+2\frac{d}{dx}\{\chi(x/X)x^{-3}\}G'\,dx
+\frac{d^2}{dx^2}\{\chi(x/X)x^{-3}\}G\,dx.
\tag{5.1}
\]
用 (1.2)、(4.2)、(4.3) 和
\[
\int_Ix^{-2}dx=\frac3{2X},\quad
\int_Ix^{-3}dx=\frac{15}{8X^2},\quad
\int_Ix^{-4}dx=\frac{21}{8X^3},
\]
三部分的总变差分别不超过
\[
\frac{2192}{X^3},\qquad
\frac{1863}{X^3},\qquad
\frac{1822.5}{X^3}.
\]
故
\[
\boxed{\operatorname{TV}(a')<6000/X^3.}
\tag{5.2}
\]

对 \(H(x)=(2x)^{-1}\int S(xu)d\nu(u)\)，两次积分准确给
\[
\langle G,H\rangle_{\chi,X}
=\frac12\int_{[1,4]}\frac{d\nu(u)}{u^2}
\int_I U(xu)\,da'(x).
\tag{5.3}
\]
由新的核常数 \(\int u^{-2}d|\nu|=441/128\)，
\[
|\langle G,H\rangle_{\chi,X}|
\le\frac{441}{256}\,\|U\|_\infty\,
\frac{6000}{X^3}.
\tag{5.4}
\]
对 H=B，由 (3.3)，右侧小于 \(115W^3R^4/X^3\)。
对 H=e，由 (3.4)，其两倍小于 \(260W^3R^4/X^3\)。

还须支付真实 \(\Delta,B,e\) 的平方部分。
由 \(\chi\le1\) 分成相邻两个硬窗，第18轮界给
\[
\|B\|_{\chi,X}^2<102\mathcal B_{X,R,W},\qquad
\|\Delta\|_{\chi,X}^2<
\frac{119}{8W^2}\mathcal B_{X,R,W}.
\]
从而
\[
2|\langle\Delta,B\rangle_{\chi,X}|+
2\|B\|_{\chi,X}^2<250\mathcal B_{X,R,W},
\]
\[
\|\Delta-B\|_{\chi,X}^2<150\mathcal B_{X,R,W}.
\tag{5.5}
\]
将 (5.4)、(5.5) 代入准确源恒等式，证明 (2.1)、(2.2)。

## 6. 硬窗口的障碍没有被消掉

对未乘正窗的硬区间 \([X,2X]\)，记
\(a_0(x)=G(x)/x^3\)。同样两次积分得到
\[
\langle G,B\rangle_X=\Gamma_1-\Gamma_2+\mathcal R_2,
\tag{6.1}
\]
\[
\Gamma_1=\frac12\int\frac{d\nu(u)}u
\left[a_0(x)T_{R,W}(xu)\right]_{X}^{2X},
\]
\[
\Gamma_2=\frac12\int\frac{d\nu(u)}{u^2}
\left[a_0'(x)U_{R,W}(xu)\right]_{X}^{2X},
\quad
\mathcal R_2=\frac12\int\frac{d\nu(u)}{u^2}
\int_{(X,2X)}U_{R,W}(xu)\,da_0'(x).
\tag{6.2}
\]
端点一阶导数采用窗口内部迹。
第二余项可以支付为 \(O(W^3R^4/X^3)\)，但 \(\Gamma_1\)
仍只有前稿的 \(O(W^2R^3/(X^2\log^2X))\) 通用界。
因此 (2.3) 是本稿正外窗的结果，不是硬窗端点自动抵消的结果。

三次继续积分会遇到 \(dG'\) 的分布导数；
本稿没有把二阶总变差结论自动再使用一次。

## 7. 真正的相关与原判据

所有对角和非对角均乘同一个正外窗权，仍有准确恒等式
\[
C_{\chi,R}=C_{\chi,\rm good}+C_{\chi,\rm bad}+M_{\chi,R,W}.
\]
先固定 \(r<r_0<1\)。在足够大的 X 上，
\(R\le X^r\le(X/2)^{r_0}\)，所以第18轮逐 x 的真实平方均值
在本稿整个支撑区间上一致适用，然后乘正权积分；
由 (1.6)，
\[
D_{\chi,\rm bad}(X)=d\,b_W(R)+o(1).
\]
在 (2.3) 的范围内，(2.1) 与 \(\|B\|_{\chi,X}^2=o(1)\) 给
\[
\boxed{C_{\chi,\rm good}(X)
=C_{\chi,R}(X)+d\,b_W(R)+o(1).}
\tag{7.1}
\]
如果再有 \(R\asymp X^r,\ W\le X^w,\ w<r\)，则
\[
C_{\chi,\rm good}(X)
=C_{\chi,R}(X)+d\,b_\infty(W)+o(1).
\tag{7.2}
\]

同轮根稿对原始整数—普通素数对角的逐 x 展开也可乘同一 \(\chi\) 积分。
与好源对角相减，所有含 \(\log x\) 的窗口矩互相消去，留下
\[
D_{\chi,G}-D_{\chi,\rm good}
=d\{h_R+b_W(R)-1\}+o(1).
\]
所以由实际加权能量差 (2.2)，还有
\[
\boxed{
C_{\chi,\rm good}(X)-C_{\chi,G}(X)
=d\{h_R+b_W(R)-1\}+o(1).}
\tag{7.3}
\]
这没有把硬窗常数项原封不动套到正窗；它使用同权对角之差和
\(\int\chi(t)dt/t=\log2\)。

由 (1.5)，原 G 的正窗全能量和原硬窗全能量的二幂判据常数可比；
由 (2.2)，实际 \(F_{R,W}\) 的正窗全能量与它还有绝对 o(1) 差。
因此这一新的真实相关分解仍接在原 G 的无界能量判据上。
对原 G 的单侧正负能量，(1.5) 也成立；
本稿不单凭全能量差 (2.2) 断言移动观察单侧能量有相同绝对误差。

该结论支付了实际混合块，却没有证明保留互素源的相关正部次幂上界。
也没有从已知坏块负相关推断混合项的符号。
