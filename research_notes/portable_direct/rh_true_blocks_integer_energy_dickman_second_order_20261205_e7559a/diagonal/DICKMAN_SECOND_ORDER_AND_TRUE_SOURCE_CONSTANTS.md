# 实际除数权的下一阶 Dickman 修正与真实源常数项

日期：2026-12-05（UTC）。作者分支：finite_tail / diagonal。
固定前驱：第19轮 Source d2fc8b90e253be1a6e9740e826b3bbb4d9fa4ac4。
沿用原 P000 / Heartbeat X6 辅助标量范围、同一身份与 Activity。
本稿只使用实际 \(1/p\) 除数概率；没有替换为 \(1/(p+1)\) 权。

## 1. 新结论

仍令

\[
W(z)=\prod_{p\le z}p,\qquad
\Pr(T_z=t)=\frac{\varphi(W(z))}{W(z)\varphi(t)}
\quad(t\mid W(z)),
\]

且 \(T_z,U_z\) 独立。记

\[
b_\infty(W(z))=\frac12\mathbb E|\log T_z-\log U_z|,
\qquad L=\log z.
\]

令 D、D' 为独立标准 Dickman 变量，

\[
\Phi(t)=\mathbb E e^{it(D-D')}
=\exp\!\left(-2\int_0^t\frac{1-\cos v}{v}\,dv\right),
\quad
c_{\rm D}=\frac1\pi\int_0^\infty\frac{1-\Phi(t)}{t^2}\,dt.
\]

第19轮已认证 \(0.38934248<c_{\rm D}<0.38934253\)；本轮不重新计算该积分。
另定义

\[
g_{\rm D}(0)=\frac1\pi\int_0^\infty\Phi(t)\,dt,
\]

\[
\boxed{
\mathfrak k
=2\gamma_1+\gamma_E^2
+\sum_p\frac{(3p^2-3p+1)\log^2p}{p^2(p-1)^2},
\qquad
a_{\rm D}=\mathfrak k\,g_{\rm D}(0).}
\tag{1.1}
\]

这里 \(\gamma_1\) 采用
\(\zeta(1+s)=s^{-1}+\gamma_E-\gamma_1s+O(s^2)\) 的标准符号。
所有素数和绝对收敛。

**定理。** 当实数 \(z\to\infty\) 时，对实际除数权无条件有

\[
\boxed{
b_\infty(W(z))
=c_{\rm D}L-\frac{a_{\rm D}}L
+O\!\left(\frac{\log L}{L^2}\right).}
\tag{1.2}
\]

O 常数绝对。系数具有无需新增超越常数积分的严格下界

\[
\boxed{\mathfrak k>\frac{479}{900},\qquad
g_{\rm D}(0)>\frac18,\qquad
a_{\rm D}>\frac{479}{7200}>0.}
\tag{1.3}
\]

因此

\[
\boxed{\lim_{z\to\infty}\{b_\infty(W(z))-c_{\rm D}\log z\}=0,}
\tag{1.4}
\]

并且 \(b_\infty(W(z))<c_{\rm D}\log z\) 对所有充分大的 z 成立。
本轮识别了零常数项、非零负的 \(1/\log z\) 项和其收敛率。
“充分大”的数值起点没有在本轮认证。

## 2. 固定前驱输入与记号

第19轮从准确有限除数概率证明

\[
\log T_z=\sum_{p\le z}B_p\log p,\qquad
B_p\sim{\rm Bernoulli}(1/p)
\]

彼此独立。对 \(Z_z=(\log T_z-\log U_z)/L\)，有

\[
\boxed{
\Phi_z(t)=\prod_{p\le z}
\left[1-\frac{2(p-1)}{p^2}\{1-\cos(t\log p/L)\}\right].}
\tag{2.1}
\]

每个因子在 \([0,1]\)。所有 t 都可直接使用乘积；只有第4节明确限制的小频率区
才对严格正的因子取对数。

记

\[
\mathcal P(v)=\sum_{p\le e^v}\frac{\log p}{p},\qquad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)},
\qquad
\epsilon(v)=\mathcal P(v)-v+c_S.
\tag{2.2}
\]

第19轮已经核对 Axler Theorem 6 的准确权、阈值与常数，并证明

\[
\begin{split}
|\epsilon(v)|&<\frac{13}{1000v^2}\quad(v\ge30),\\
K_\epsilon:=\int_0^\infty|\epsilon(v)|\,dv&<3001,\qquad
U_\epsilon:=\sup_{v\ge0}v|\epsilon(v)|\le5700,\\
M:=\sum_p\frac{\log^2p}{p^2}&<3.
\end{split}
\tag{2.3}
\]

这些是本稿唯一需要的素数和误差输入。本轮没有引入更强素数分布假设。
还将使用绝对收敛常数

\[
M_4=\sum_p\frac{\log^4p}{p^2}<\infty.
\tag{2.4}
\]

例如用整数和与积分即可给 \(M_4<25\)：非负单峰函数
\((\log x)^4/x^2\) 的积分为24，最大值 \(16/e^4<1\)。

### 2.1 Dickman 差的密度常数

第19轮已经证明 D 的存在及上述 \(\Phi\)。
对 \(t\ge1\)，

\[
\Phi(t)=\frac{\Phi(1)}{t^2}
\exp\!\left(2\int_1^t\frac{\cos v}{v}\,dv\right)
\le\frac{e^4}{t^2}.
\tag{2.5}
\]

这里一次分部积分给 \(|\int_1^t\cos v\,dv/v|\le2\)。
故 \(\Phi\in L^1(\mathbb R)\)，Fourier 反演给差变量连续密度，
且其在0的值正是 \(g_{\rm D}(0)\)。

由于 \(1-\cos v\le v^2/2\)，有 \(\Phi(t)\ge e^{-t^2/2}\)。
在 \(0\le t\le1\) 上，\(\Phi(t)>1/2\)，再用 \(\pi<4\)，即得
\(g_{\rm D}(0)>1/8\)。没有重新积分第19轮的 \(c_{\rm D}\)。

## 3. 方差缺额的准确常数及严格符号

令

\[
E_0=\int_0^\infty\epsilon(v)\,dv,\qquad
\mathfrak k=E_0+M.
\tag{3.1}
\]

先证明该量等于 (1.1)，并说明其为何自然出现。

### 3.1 实际有限模型的方差

按原 Bernoulli 参数，

\[
\operatorname{Var}(\log T_z)
=\sum_{p\le z}\frac{(p-1)\log^2p}{p^2}.
\]

准确分部积分给

\[
\int_0^L v\,d\mathcal P(v)
=\frac{L^2}{2}+L\epsilon(L)-\int_0^L\epsilon(v)\,dv.
\]

所以由 (2.3)

\[
\boxed{
\operatorname{Var}(\log T_z)
=\frac{L^2}{2}-\mathfrak k+O(L^{-1}).}
\tag{3.2}
\]

其中尾 \(\sum_{p>z}\log^2p/p^2=O(L^2e^{-L})\)，可由完整整数尾积分支付。
这里的 \(-M\) 是实际 \(1/p\) Bernoulli 方差中的必要项。

### 3.2 从 Laurent 展开识别 \(E_0\)

对 \(s>0\)，令

\[
F(s)=\sum_p\frac{\log p}{p^{1+s}},
\qquad
E(s)=\int_0^\infty e^{-sv}\epsilon(v)\,dv.
\]

由 \(\mathcal P(0)=0\) 作分部积分，

\[
F(s)=\frac1s-c_S+sE(s).
\tag{3.3}
\]

求导并利用绝对可积的 \(\epsilon\)，

\[
\sum_p\frac{\log^2p}{p^{1+s}}-\frac1{s^2}
=-\int_0^\infty(1-sv)e^{-sv}\epsilon(v)\,dv
\longrightarrow-E_0.
\tag{3.4}
\]

支配收敛合法，因为 \(|(1-r)e^{-r}|\le1\) 对 \(r\ge0\) 成立。

另一方面，Euler 乘积的两次导数给

\[
(\log\zeta(1+s))''
=\sum_p\frac{\log^2p}{p^{1+s}}
+\sum_p\log^2p\sum_{m\ge2}\frac{m}{p^{m(1+s)}}.
\]

第二项在 \(s\ge0\) 的邻域绝对一致收敛，且

\[
\sum_{m\ge2}\frac{m}{p^m}
=\frac{2p-1}{p(p-1)^2}.
\tag{3.5}
\]

标准 Laurent 展开给
\[
(\log\zeta(1+s))''
=\frac1{s^2}-2\gamma_1-\gamma_E^2+O(s).
\]

比较 (3.4)–(3.5)，得到

\[
E_0
=2\gamma_1+\gamma_E^2
+\sum_p\frac{(2p-1)\log^2p}{p(p-1)^2}.
\tag{3.6}
\]

再加上 M，正是 (1.1) 中的权
\[
\frac{2p-1}{p(p-1)^2}+\frac1{p^2}
=\frac{3p^2-3p+1}{p^2(p-1)^2}.
\tag{3.7}
\]

本轮已打开 NIST DLMF 25.2.4、25.2.5、25.2.11，
分别核查 Laurent 展开的 \((-1)^n/n!\)、Stieltjes 极限定义与 Euler 乘积。
这些公式的符号没有依赖未声明的 \(\gamma_1\) 约定。

### 3.3 不查询新对数值即可证明 \(\mathfrak k>0\)

对 \(f(x)=\log x/x\)，它在 \([3,\infty)\) 严格递减。
将 Stieltjes 常数定义的整数和与相邻积分比较，给

\[
\gamma_1
\ge\sum_{n=1}^3\frac{\log n}{n}
-\frac12\log^23-\frac{\log3}{3}
=\frac12\log2-\frac12\log^23.
\]

用初等严格界

\[
\log2>\frac23,\qquad
1<\log3<\frac65,
\]

即可得 \(\gamma_1>-29/75\)。
第一条由 \(\log2=2\operatorname{arctanh}(1/3)>2/3\)；
后两条由 \(e<3\) 与
\[
e^{6/5}>1+\frac65+\frac{(6/5)^2}{2}+\frac{(6/5)^3}{6}>3.
\]

保留 (1.1) 中 p=2、p=3 的正项，删除其余非负项与 \(\gamma_E^2\)，得到

\[
\mathfrak k
>-\frac{58}{75}+\frac74\left(\frac23\right)^2+\frac{19}{36}
=\frac{479}{900}.
\tag{3.8}
\]

结合第2.1节即得 (1.3)。

## 4. 低频区的相对展开

以下取 \(L\ge30\)、\(0\le t\le L\)，写 \(a=t/L\in[0,1]\)，并记

\[
J_z(t)=\sum_{p\le z}\frac{1-\cos(a\log p)}p,\qquad
J(t)=\int_0^L\frac{1-\cos(av)}v\,dv.
\]

第19轮的准确分部积分式为

\[
J_z(t)-J(t)
=f_a(L)\epsilon(L)-\int_0^L f_a'(v)\epsilon(v)\,dv,
\quad
f_a(v)=\frac{1-\cos(av)}v=\int_0^a\sin(sv)\,ds.
\tag{4.1}
\]

首先说明本区间中的取对数完全合法。令

\[
u_p=\frac{2(p-1)}{p^2}\{1-\cos(a\log p)\}.
\]

由于 \((\log p)^2/p\le4/e^2\)，有

\[
0\le u_p\le a^2\frac{\log^2p}{p}
\le\frac4{e^2}<\frac{16}{25}<\frac23.
\tag{4.2}
\]

故在本节内所有因子严格为正。定义
\[
\Delta(t,L)=\log\Phi_z(t)-\log\Phi(t).
\]

### 4.1 用于统一支配的粗相对界

对 \(0\le u\le2/3\)，

\[
|\log(1-u)+u|\le\frac32u^2.
\]

又 \(\sum u_p^2\le4a^2M\)，
\(2J_z-\sum u_p\le a^2M\)，
以及第19轮的
\(2|J_z-J|\le a^2(K_\epsilon+U_\epsilon)\)，所以

\[
\boxed{
|\Delta(t,L)|
\le a^2(7M+K_\epsilon+U_\epsilon)
<10000a^2.}
\tag{4.3}
\]

该界只在已声明的 \(t\le L\) 区间使用。

### 4.2 提取第二项及其统一余量

由 (4.1)

\[
\begin{split}
J_z-J+\frac{a^2E_0}{2}
={}&f_a(L)\epsilon(L)
+\frac{a^2}{2}\int_L^\infty\epsilon(v)\,dv\\
&-\int_0^L\left(f_a'(v)-\frac{a^2}{2}\right)\epsilon(v)\,dv.
\end{split}
\tag{4.4}
\]

前两项由 (2.3) 合计支付为 \(O(a^2/L)\)。
对最后一项，有准确全局界

\[
\left|f_a'(v)-\frac{a^2}{2}\right|
\le\min\left(a^2,\frac{a^4v^2}{8}\right).
\tag{4.5}
\]

在 \(v\le30\) 用第二项和 \(K_\epsilon<\infty\)，费用 \(O(a^4)\)；
在 \(v\ge30\) 用 \(|\epsilon(v)|\ll v^{-2}\)，并把上界积分延伸到
\((0,\infty)\)，有

\[
\int_0^\infty
\min\left(\frac{a^2}{v^2},\frac{a^4}{8}\right)\,dv
=\frac{a^3}{\sqrt2}.
\tag{4.6}
\]

故

\[
J_z-J=-\frac{a^2E_0}{2}+O(a^3+a^2/L).
\tag{4.7}
\]

另一方面，Taylor 余项和 (2.4) 给

\[
2\sum_{p\le z}\frac{1-\cos(a\log p)}{p^2}
=a^2M+O(a^4+a^2/L),
\tag{4.8}
\]

其中遗漏的完整整数尾仍为 \(O(L^2e^{-L})=O(1/L)\)。
再次使用 (4.2)，但这次保留较强的
\(\sum u_p^2\le a^4M_4\)，从而对数展开余项是 \(O(a^4)\)。
合并 (4.7)–(4.8)，得到

\[
\boxed{
\Delta(t,L)=\mathfrak k\,a^2+O(a^3+a^2/L)
\quad(0\le t\le L).}
\tag{4.9}
\]

所有 O 常数绝对，且对该整个频率区间一致。
再用 (4.3) 与指数的带余项展开，

\[
\boxed{
|\Phi_z(t)-\Phi(t)-\mathfrak k\,a^2\Phi(t)|
\ll\Phi(t)(a^3+a^2/L).}
\tag{4.10}
\]

这里允许绝对常数包含 \(e^{10000}\)；本稿证明渐近和收敛率，
没有把这一粗常数当成有实用数值起点的证书。

## 5. 中高频区的真实素数乘积上界

这一节是把点态展开升级为绝对差下一阶的必要步骤。
仅用第19轮的全 t 绝对差界，不能交换这里所需的二阶极限与无穷积分。

取

\[
L\le t\le L^3,\qquad a=t/L\in[1,L^2],\qquad
v_0=\max(30,\sqrt a)\le L.
\]

因为 (2.1) 中全部因子在 \([0,1]\)，删除小素因子只会增大乘积。
对余下的 \(\log p>v_0\)，用 \(1-u\le e^{-u}\)，得到

\[
\Phi_z(t)\le
\exp\left(-2J_{\rm hi}
+2\sum_{\substack{p\le z\\\log p>v_0}}
\frac{1-\cos(a\log p)}{p^2}\right),
\]

其中
\[
J_{\rm hi}=\sum_{\substack{p\le z\\\log p>v_0}}
\frac{1-\cos(a\log p)}p.
\]

这个步骤在有因子为零时同样有效。
最后一项不超过 \(4\sum_p p^{-2}<4\)。

对开下端区间 \((v_0,L]\) 作 Stieltjes 分部积分。
常数 \(-c_S\) 的贡献仍准确抵消。使用
\(|\epsilon(v)|\le v^{-2}\)、\(|f_a(v)|\le2/v\)、
\(|f_a'(v)|\le a/v+2/v^2\)，得到

\[
\left|J_{\rm hi}-\int_{v_0}^L\frac{1-\cos(av)}v\,dv\right|
\le\frac{a}{2v_0^2}+\frac{14}{3v_0^3}<1.
\tag{5.1}
\]

因 \(a/v_0^2\le1\)、\(v_0\ge30\)，最后的不等式对整个范围一致。
若 \(e^{v_0}\) 恰为素数，开下端的约定与分部积分中的
\(\mathcal P(v_0)\) 准确匹配；没有漏付边界原子。

一次普通分部积分给

\[
\left|\int_{v_0}^L\frac{\cos(av)}v\,dv\right|
\le\frac2{av_0}<1.
\]

故 \(J_{\rm hi}\ge\log(L/v_0)-2\)，继而

\[
\boxed{
\Phi_z(t)\le e^8\,\frac{v_0^2}{L^2}
\le6561\,\frac{900+t/L}{L^2}
\quad(L\le t\le L^3).}
\tag{5.2}
\]

这里仅用 \(e<3\)。上界大于1的地方仍是合法上界。
对 \(t>L^3\)，继续使用原来的 \(0\le\Phi_z(t)\le1\) 即可。
因此不需要任何未证明的素数对数相位等分布或零点间隔条件。

## 6. 完成 Fourier 积分中的下一阶

由 (2.5)

\[
\int_0^L\Phi(t)\,dt=O(1),\qquad
\int_0^L t\Phi(t)\,dt=O(1+\log L).
\]

将 (4.10) 除以 \(t^2/L^2\) 再积分，得到

\[
L^2\int_0^L\frac{\Phi_z(t)-\Phi(t)}{t^2}\,dt
=\mathfrak k\int_0^L\Phi(t)\,dt
+O(\log L/L).
\tag{6.1}
\]

在 \(L\le t\le L^3\)，(5.2) 给

\[
L^2\int_L^{L^3}\frac{\Phi_z(t)}{t^2}\,dt
\ll\int_L^{L^3}\frac{900+t/L}{t^2}\,dt
=O(\log L/L).
\tag{6.2}
\]

余下的真实有限乘积尾满足
\[
L^2\int_{L^3}^\infty\frac{\Phi_z(t)}{t^2}\,dt\le\frac1L.
\]

极限函数的相应尾由 \(\Phi(t)\ll t^{-2}\) 给 \(O(1/L)\)。
又 \(\int_L^\infty\Phi(t)\,dt=O(1/L)\)。
故

\[
\boxed{
L^2\int_0^\infty\frac{\Phi_z(t)-\Phi(t)}{t^2}\,dt
=\pi\mathfrak k\,g_{\rm D}(0)+O(\log L/L).}
\tag{6.3}
\]

第19轮已经证明的绝对差公式是

\[
b_\infty(W(z))-c_{\rm D}L
=-\frac L\pi\int_0^\infty
\frac{\Phi_z(t)-\Phi(t)}{t^2}\,dt.
\]

代入 (6.3)，即得 (1.2)。低频相对展开、中高频真实乘积界和最后的无条件尾
都已经支付，因此这里不是仅凭固定 t 的特征函数展开猜出的修正。

## 7. 真实源对角与移除块的常数项

第18–19轮对

\[
R=\lfloor X^{3/4}\rfloor,\qquad
z=\frac{\log X}{80},\qquad W=W(z)
\]

已经支付

\[
C_W^{\rm bad}(X)=-d\,b_\infty(W)+\mathcal E_C(X),
\]

\[
D_W^{\rm good}(X)
=\frac d4\log X-d\{c_S+b_\infty(W)\}
+\frac32I\log^22+\mathcal E_D(X),
\tag{7.1}
\]

其中 \(I=12-16\log2,d=I\log2\)；
\(\mathcal E_C\) 由负幂能量、负幂周期余项及
\(e^{-c\sqrt{\log X}}\) 组成，
\(\mathcal E_D=O(1/\log X)\) 再加上述更小费用。
这些误差都小于本节保留的任何固定负幂 \((\log\log X)^{-m}\)。
固定 R 的取整也已经包含。

令
\[
\ell=\log\log X,\qquad \tau=\log z=\ell-\log80.
\]

将 (1.2) 代入 (7.1)，得到

\[
\boxed{
C_W^{\rm bad}(X)
=-d c_{\rm D}\tau+\frac{d a_{\rm D}}{\tau}
+O\!\left(\frac{\log\tau}{\tau^2}\right),}
\tag{7.2}
\]

\[
\boxed{
D_W^{\rm good}(X)
=\frac d4\log X-d c_{\rm D}\tau-dc_S
+\frac32I\log^22+\frac{d a_{\rm D}}{\tau}
+O\!\left(\frac{\log\tau}{\tau^2}\right).}
\tag{7.3}
\]

因此两个此前仅记作 O(1) 的常数项准确确定：

\[
\boxed{
\lim_{X\to\infty}
\{C_W^{\rm bad}(X)+d c_{\rm D}\log\log X\}
=d c_{\rm D}\log80,}
\tag{7.4}
\]

\[
\boxed{
\lim_{X\to\infty}
\left\{D_W^{\rm good}(X)-\frac d4\log X
+d c_{\rm D}\log\log X\right\}
=d c_{\rm D}\log80-dc_S+\frac32I\log^22.}
\tag{7.5}
\]

还可把 \(1/\tau\) 换成 \(1/\ell\)，差额进入
\(O(\log\ell/\ell^2)\)。
第19轮闭整数对角转移的 \(O(\log X/X)\) 费用同样小于此误差尺度，
所以在该已冻结接口的适用闭整数窗口上，两式与极限也保持。
连续结论沿实数 \(X\to\infty\)；闭整数结论沿正整数 \(X\to\infty\)。
已实际读取的接口为第19轮 INTEGER_DIAGONALS_AND_ORIGINAL_CORRELATIONS.md
的式(8)–(12)和第5节，SHA256 为
fc2e8aa4e8e010c0de5bcdb528f4675a7bc14c9feeb86c226f4c6a6f59ec18fc。
闭整数能量的速率另按第18轮联合轮积稿式(15)–(16)核对：
本家族的附加根费用分别为 \(O(X^{-11/16})\)、\(O(X^{-7/8})\)、
\(O(X^{-3/8})\)，其平方均小于主能量费用 \(O(X^{-1/16})\)。
本稿没有为剩余互素源非对角或混合块提供其所需的最终预算。

## 8. 有限结构核验、来源和范围

扩展前的新固定预测取 W=30：

\[
\kappa_4(\log T-\log U)
=-\frac14\log^42-\frac4{27}\log^43+\frac8{625}\log^45.
\]

本轮从原除数概率独立枚举64个有序对，分别求二阶与四阶矩，再相减；
1344次有理矩系数更新和36次乘积系数更新准确验证全部系数，包括混合项为零。
这针对本稿实际 \(1/p\) 权，不是重复第19轮的 W=6 样本。

主结构证书将该样本合入唯一入口，并检查 (3.7)、(3.8)、
低频区 \(16/25<2/3\)、高频误差
\(1/2+14/(3\cdot30^3)<1\) 与本轮使用的准确有理指数比较。
它不运行旧套件，也不重算 \(c_{\rm D}\) 积分。

固定前驱来源：第19轮 Axler 素数和证明、Dickman 特征函数及实际连续/整数源接口。
本轮新打开的官方来源是 NIST DLMF §25.2：
<https://dlmf.nist.gov/25.2#E4>，
实际读取25.2.4、25.2.5与25.2.11。
本稿的新结论由已明确的有限除数模型、相位乘积与解析误差推导，
不是引用一个用于 \(1/(p+1)\) 权的分布近似定理。

本稿属于作者研究证明；作者交叉核对和 Formal Review 状态按实际另列。
没有新增普通素数 G 查询、有限正性端点或 RH 结论。
