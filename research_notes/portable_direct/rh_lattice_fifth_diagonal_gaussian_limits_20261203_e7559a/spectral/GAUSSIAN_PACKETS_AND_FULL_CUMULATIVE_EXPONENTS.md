# 原 G 的有限高斯谱包与累计增长的完整极限

日期：2026-12-03（UTC）。作者分支：finite_tail / spectral。
科学前驱：Round15 Source `c613a8406ae602098475ec5e7b92d95db848271c`。
保持 P000 / Heartbeat X6 原生固定轴上的既有辅助标量观察；仍是原
\(G=G_2\)、普通素数、完整整数背景和真实端点。

## 1. 结果及其量词

令 \(\Theta=\sup_\rho\Re\rho\)、\(\kappa=2\Theta-1\)，并定义

\[
S_\pm(B)=\sum_{1\le n\le B}\frac{G(n)_\pm^2}{n^2}.
\]

**定理 A（累计能量的完整极限）。** 对两个符号分别有

\[
\boxed{\lim_{B\to\infty}\frac{\log(1+S_\pm(B))}{\log B}
=2\Theta-1.}
\tag{1.1}
\]

同一结论适用于连续累计能量 \(\int_1^B G(x)_\pm^2x^{-2}dx\)。
不假设 Θ 被取得，不假设最高零点唯一，也不假设零点虚部线性无关。

**定理 B（累计深例计数的完整极限）。** 若非 RH，则对每个预先固定的
实数 \(a<\Theta\) 和 c>0，令

\[
C_{a,\pm}(B;c)=\#\{1\le n\le B:\ \pm G(n)>c n^a\}.
\]

有

\[
\boxed{\lim_{B\to\infty}
\frac{\log(1+C_{a,\pm}(B;c))}{\log B}=1.}
\tag{1.2}
\]

特别地，原符号计数 \(C_\pm(B)=\#\{n\le B:\pm G(n)>0\}\)
在非 RH 时也有完整指数1。

这两项把前驱的 **limsup** 升为 **limit**，所指都是累计量。
没有断言每个二幂窗口均具有同样的能量或负节点数量。
\(C_-(B)=B^{1-o(1)}\) 仍允许自然密度为零。

证明的核心是下面带有限输入的定量定理。它还给出一个有限高度离线零点
到任意充分大幂次区间内双向深值的接口。所有阈值均明确写成有限谱包
Gram 常数的函数；本稿没有取得一个实际离线零点，也没有计算该谱包。

## 2. 可直接复用的全局输入及明确常数

前驱绝对零点展开给

\[
G(x)=\sum_\rho a_\rho x^\rho+P(x),\qquad
a_\rho=-\frac{(2^\rho-1)(2^\rho-2)}{\rho(1-\rho)},
\tag{2.1}
\]

零点按重数计数，\(P=Q-K+\)平凡零点组合。
本节证明可统一取

\[
\boxed{\sum_\rho|a_\rho|<\frac45,
\quad |\gamma|>\sqrt{15},
\quad |P(x)|\le80\sqrt x\ (x\ge1),
\quad |G(x)|\le81x^\Theta.}
\tag{2.2}
\]

### 2.1 由准确谱质量得到绝对质量

写 \(c_\rho=1/[\rho(1-\rho)]\)、\(b=\beta(1-\beta)\)、
\(y=\gamma^2\)。准确代数给

\[
\Re c_\rho=\frac{y+b}{(y+b)^2+y(1-4b)}
\ge\frac1{y+1}.
\tag{2.3}
\]

交叉相乘的非负差为 \(b(3y+1-b)\)。前驱在道路值1处的准确恒等式为

\[
\sum_\rho\Re c_\rho=C_*:=2+\gamma_E-\log(4\pi)<\frac1{16}.
\tag{2.4}
\]

因各项为正，(2.3)–(2.4) 迫使 \(y>15\)。于是

\[
\sum_\rho\gamma^{-2}
<\frac{16}{15}\sum_\rho\Re c_\rho<\frac1{15}.
\]

再用 \(|3\,2^\rho-4^\rho-2|\le12\)、\(|c_\rho|\le\gamma^{-2}\)，
得到 (2.2) 的前两项。这里没有引入新的逐零点验证。

### 2.2 完整平方幂与背景费用

沿用前驱已核对的 Dusart 条款
\(|\vartheta(t)-t|<3.965t/\log^2t\)（t>2），可得
\(\vartheta(t)\le5t\)（t≥1）：t≥3 用 log3>1，其余区间直接检查。
令 u=log(4x)。因 \(0\le\Omega_x\le1\)，有

\[
Q(x)\le5\left[(4x)^{1/2}
+\frac{u}{\log2}(4x)^{1/3}\right]
=10\sqrt x\left[1+\frac{u}{\log2}e^{-u/6}\right]
<70\sqrt x.
\]

最后使用 \(ue^{-u/6}\le6/e<3\)、log2>1/2。
原背景 \(|K|\le2\)，而平凡零点组合的绝对值不超过
\(6\mathcal T(1)=6(1-\log2)<3\)。所以 \(|P|<75\sqrt x\)，
取80保留余量。因 Θ≥1/2，最后得到 \(|G|\le81x^\Theta\le81x\)。
前驱已证全局 Lipschitz 常数可取48，后文只在整数转换使用。

## 3. 有限谱包的定义：不用全局最右零点

给定一个离线零点 \(\rho_0=\beta_0+i\gamma_0\)，其中
\(\beta_0>1/2\)、\(\gamma_0>0\)。固定 \(0<\varepsilon<1\)，置

\[
\sigma=\frac{\beta_0+1/2}{2},\quad
h=\frac{\varepsilon^2}{16},\quad
D=\frac4\varepsilon,\quad
T=\max\{\gamma_0,D\}.
\tag{3.1}
\]

在有限非空集合 \(\{|\gamma|\le T\}\) 内取实部最大的零点
\(\rho_c=\beta_c+i\gamma_c\)，并用共轭选择 \(\gamma_c>0\)。
故 \(\beta_c\ge\beta_0\)。这是有限集合的数学最大值，
不是对它已经完成数值定位、认证或比较的声明。

令有限谱包为

\[
\mathcal P=\{\rho:\ |\gamma-\gamma_c|\le D\}.
\]

它全部包含在 \(|\gamma|\le2T\)。将重复零点按重数合并，
合并系数记作 \(A_\rho=m_\rho a_\rho\)。对每个不同零点定义

\[
w_\rho=(\rho-\sigma)-i\gamma_c,
\qquad z_\rho=w_\rho+h w_\rho^2,
\qquad r_c=\beta_c-\sigma+h(\beta_c-\sigma)^2>0.
\tag{3.2}
\]

不同零点给不同 z：若二次映射发生碰撞，则
\(w_1+w_2=-1/h\)，但左侧实部大于−2，右侧不大于−16。

定义有限 Hermitian Gram 矩阵

\[
\mathsf G_{ij}=\int_0^1 e^{(\overline{z_i}+z_j)v}\,dv
=\begin{cases}
\dfrac{e^{\overline{z_i}+z_j}-1}{\overline{z_i}+z_j},
 &\overline{z_i}+z_j\ne0,\\
1,&\overline{z_i}+z_j=0.
\end{cases}
\tag{3.3}
\]

不同指数的有限指数函数线性无关，所以 \(\mathsf G\) 正定。
记其最小特征值为 λ>0，并置

\[
B_0=\min\{1,\sqrt\lambda\,|A_{\rho_c}|\}>0,
\quad q=\sigma-1/2-h(\sigma-1/2)^2\in(0,1/4).
\tag{3.4}
\]

实际留数非零来自 (2.1)：乘子的零点实部只可能为0或1。
若取得了完整包、重数及严格的 Gram 下界 \(\lambda_0\le\lambda\)，
则所有后续阈值可用 \(\lambda_0\) 与留数模的严格下端有效支付。
本稿不把有限谱包“存在”写成已完成认证。

## 4. 两个高斯平均及所有截断费用

对实变量 u 定义

\[
g(u)=\begin{cases}e^{-\sigma u}G(e^u),&u\ge0,\\0,&u<0,
\end{cases}
\quad
W_t(u)=\frac1{\sqrt{4\pi ht}}
\exp\!\left[-\frac{(u-t)^2}{4ht}\right]\quad(t>0).
\]

两个平均为

\[
U(t)=\int_{\mathbb R}g(u)e^{-i\gamma_cu}W_t(u)du,
\qquad I(t)=\int_{\mathbb R}g(u)W_t(u)du\in\mathbb R.
\tag{4.1}
\]

高斯矩恒等式 \(\int e^{wu}W_t(u)du=e^{(w+hw^2)t}\) 给

\[
U(t)=\sum_\rho A_\rho e^{z_\rho t}+E(t),
\qquad |E(t)|\le81e^{-qt}.
\tag{4.2}
\]

这里负 u 的费用没有删除：把谱和延到全轴时，对 u<0 有
\(\sum|A_\rho e^{(\rho-\sigma)u}|\le(4/5)e^{-\sigma u}\)，
其全高斯积分为至多
\((4/5)e^{(-\sigma+h\sigma^2)t}\le(4/5)e^{-qt}\)。
正 u 的 P 费用至多 \(80e^{-qt}\)。合计小于81。
绝对质量有限及高斯矩的统一上界保证全部交换合法。

因为 \(\beta-\sigma<1/2\)、h≤1/16，函数 \(v+hv^2\)
在 v∈(−1,1/2) 上递增，且不超过33/64。
对包外 \(|\gamma-\gamma_c|>D\)，有 \(hD^2=1\)，所以

\[
\left|U(t)-\sum_{\rho\in\mathcal P}A_\rho e^{z_\rho t}\right|
\le82e^{-qt}.
\tag{4.3}
\]

未调制平均中，\(|\gamma|\le T\) 的谱实指数至多
\(r_c-15h\)，而 \(|\gamma|>T\) 的谱实指数至多−31/64。
因此

\[
|I(t)|\le e^{(r_c-15h)t}+e^{-31t/64}+81e^{-qt}.
\tag{4.4}
\]

这一步只使用有限高度 T 内的最大实部；T 以上仍允许有更右零点。
它们在本高斯平均里被 \(-h\gamma^2\) 准确支付。

## 5. 每个充分大 M 都有双侧局部质量

定义明确阈值

\[
M_0=\max\left\{
1,\ \frac{\log(656/B_0)}{r_c+q},\
\frac{\log(24/B_0)}{15h},\
\frac{\log(2592/B_0)}{r_c+3}
\right\}.
\tag{5.1}
\]

任取 M≥M0。Gram 下界与 (4.3) 给

\[
\|U\|_{L^2[M,M+1]}
\ge\sqrt\lambda\,|A_{\rho_c}|e^{r_cM}-82e^{-qM}
\ge\frac78 B_0e^{r_cM}.
\]

故某个 \(t\in[M,M+1]\) 满足同一模下界。
由于 \(r_c<1\)、e<3，对整个该区间由 (4.4) 有

\[
|I(t)|\le3e^{(r_c-15h)M}+82e^{-qM}
\le\frac14B_0e^{r_cM}.
\]

对两个符号分别使用非负平均的不等式

\[
\int g_\pm W_t\ge\frac{|U(t)|-|I(t)|}{2}
\ge\frac5{16}B_0e^{r_cM}.
\tag{5.2}
\]

仍须支付高斯在物理目标区间外的质量。由 \(|G(x)|\le81x\)，
u≥0 时 \(|g(u)|\le81e^{bu}\)，其中 b=1−σ<1/2。
对高斯作指数倾斜，再用单侧 Chernoff 界，区间
\([(1-\varepsilon)t,(1+\varepsilon)t]\) 外的两项分别不超过

\[
81\exp\{[b(1-\varepsilon)-4]t\},\qquad
81\exp\{[b(1+\varepsilon)-4]t\}.
\]

两项合计至多 \(162e^{-3t}\le162e^{-3M}\)。由 (5.1)，它至多为
\(B_0e^{r_cM}/16\)。所以对同一个 t，正、负两侧都满足

\[
\boxed{
\int_{(1-\varepsilon)t}^{(1+\varepsilon)t}
g(u)_\pm W_t(u)du\ge\frac14B_0e^{r_cM}.}
\tag{5.3}
\]

没有预先指定 U 的相位，也没有对某个有限指数项假定独占主导。
包中允许有比 βc 更右的零点；Gram 下界仍保留指定系数的贡献。

## 6. 定量单侧能量下界

置 \(k_\sigma=2\sigma-1>0\)。准确 Gaussian 积分为

\[
\int_{\mathbb R}W_t(u)^2e^{-k_\sigma u}du
=\frac{e^{[-k_\sigma+(h/2)k_\sigma^2]t}}
{2\sqrt{2\pi ht}}.
\tag{6.1}
\]

对 (5.3) 作 Cauchy–Schwarz，其另一个因子正好是原连续能量
\(G(e^u)_\pm^2e^{-u}du\)。因此，令

\[
A_M=e^{(1-\varepsilon)M},\qquad
B_M=e^{(1+\varepsilon)(M+1)},
\]

得到两个符号分别成立的有效下界

\[
\int_{A_M}^{B_M}\frac{G(x)_\pm^2}{x^2}dx
\ge\frac{B_0^2}{8}\sqrt{2\pi hM}\,
e^{[2r_c+k_\sigma-(h/2)k_\sigma^2]M}.
\tag{6.2}
\]

中点选择 σ 的作用现在显现。准确恒等式是

\[
2r_c+k_\sigma-(h/2)k_\sigma^2
=2\beta_c-1+2h(\beta_c-1/2)(\beta_c-\beta_0)
\ge2\beta_0-1.
\tag{6.3}
\]

故可直接使用较简洁的结论

\[
\boxed{
\int_{A_M}^{B_M}\frac{G(x)_\pm^2}{x^2}dx
\ge\frac{B_0^2}{8}\sqrt{2\pi hM}\,e^{(2\beta_0-1)M}
\qquad(M\ge M_0).}
\tag{6.4}
\]

**完整有限输入：** 一个实际离线零点、由其确定的 ε、有限高度 T 内的
最高实部零点、包含于高度2T的完整包及其严格 Gram 下界。
如果这些输入有认证区间，(5.1)、(6.4)可用向外舍入有效实施。
未取得这些区间时，本稿只给出数学定理，不能声称得到了实际数值见证。

## 7. 由局部下界得到累计完整极限

给任意充分大的 B，取 \(M=\log B/(1+\varepsilon)-1\)。式 (6.4) 所在
区间的上端恰为 B。因而对固定 ρ0、ε 存在明确由有限包决定的 c>0、B0′，
使所有 B≥B0′ 都满足

\[
\int_1^B\frac{G(x)_\pm^2}{x^2}dx
\ge c\sqrt{\log B}\,
B^{(2\beta_0-1)/(1+\varepsilon)}.
\tag{7.1}
\]

先对每个固定 ε 使用它，再令 ε↓0，最后让可选 β0 的上确界趋向 Θ，
得到累计连续能量的 liminf≥κ。这不需要对这些参数的起点作一致控制。
由 (2.2)，κ>0 时的统一上界为

\[
\int_1^B\frac{G(x)_\pm^2}{x^2}dx
\le\frac{81^2}{\kappa}(B^\kappa-1).
\]

因此完整极限为κ。RH情形κ=0则由 \(|G|\le81\sqrt x\) 直接得到
\(O(\log B)\)，同一指数结论成立。

### 7.1 闭整数累计能量

前驱全局 Lipschitz 界与 (2.2) 使
\(|(G(x)/x)'|\le129/x\) 几乎处处成立。
正、负部分保持这个单位格差值界。于是各单位格上比较
\(G(x)_\pm/x\) 与 \(G(n)_\pm/n\)，累计根误差至多
\(129\sqrt{\sum n^{-2}}\le129\sqrt2\)。
再支付一个闭右端单位格，额外根费用至多81。因此

\[
\left|\sqrt{S_\pm(N)}-
\left(\int_1^N\frac{G(x)_\pm^2}{x^2}dx\right)^{1/2}\right|
\le129\sqrt2+81<264.
\tag{7.2}
\]

非 RH 时正幂增长使这个有界根误差不影响完整指数；RH时直接上界即可。
实 B 用 floor B 处理，证明定理 A。

## 8. 累计深计数：正确处理负的逐点权指数

固定非 RH、a<Θ、c>0。删去深例之外的浅层贡献，费用至多

\[
c^2\sum_{n\le B}n^{2a-2}
=O\!\left((1+B^{\max(0,2a-1)})\log(2B)\right).
\]

其指数严格小于κ，所以剩余深层能量 \(E_{\rm deep}(B)\)
仍有完整指数κ。

令深点数为 D，并将其标签递增排列 \(n_1<\cdots<n_D\)。
因 \(0<\kappa\le1\)，\(n^{\kappa-1}\) 非增，且 \(n_j\ge j\)。于是

\[
E_{\rm deep}(B)
\le81^2\sum_{j=1}^D n_j^{\kappa-1}
\le81^2\sum_{j=1}^D j^{\kappa-1}
\le\frac{81^2}{\kappa}D^\kappa.
\tag{8.1}
\]

因此 \(\liminf\log(1+D)/\log B\ge1\)；D≤B给反向。
证明定理 B。这里没有把 \(n^{\kappa-1}\) 的最大值错误地放在 B。

## 9. 深点的有限窗口解释与留数下界

由 (5.3) 和概率质量≤1，同一窗口中各存在一个实点满足

\[
\pm G(x)\ge\frac{B_0}{4}e^{r_cM}x^\sigma.
\tag{9.1}
\]

若再令 \((B_0/4)e^{[r_c+\sigma(1-\varepsilon)]M}\ge48\)，
把该实点舍入到最近整数，Lipschitz费用至多24，可得

\[
\pm G(n)\ge\frac{B_0}{16}e^{r_cM}n^\sigma,
\quad n\in[A_M-1/2,B_M+1/2].
\tag{9.2}
\]

由 \(r_c\ge\beta_0-\sigma\)，对任意固定 a<β0 和 Λ>1，
可以先把 ε选得足够小，使
\(a<\sigma+(\beta_0-\sigma)/(1+\varepsilon)\) 及
\((1+\varepsilon)/(1-\varepsilon)<\Lambda\)。
再吸收固定乘数和半整数端点费用，得到：对任意固定 c>0，
每个充分大的 \([X,X^\Lambda]\) 内都存在正、负两个整数深例
\(\pm G(n)>c n^a\)。这不是对每个固定倍率或每个二幂窗口的断言。

实际留数可为有限阈值提供进一步下端。若
\(\beta\in[b_0,b_1]\Subset(1/2,1)\)，则

\[
|a_\rho|\ge
\frac{(2^{b_0}-1)(2-2^{b_1})}{\gamma^2+1}.
\tag{9.3}
\]

若采用已核对的 Ford 零自由宽度
\(\nu(T)=1/[57.54(\log T)^{2/3}(\log\log T)^{1/3}]\)，
则 βc≥β0、γc≤T和 \(\beta_c<1-\nu(T)\) 给

\[
|A_{\rho_c}|\ge
\frac{(2^{\beta_0}-1)(2-2^{1-\nu(T)})}{T^2+1}.
\tag{9.4}
\]

可将 (9.4) 与任何认证的 λ下端一起代入 B0。
这个实际留数下界限制了目标系数，**不单独给出 Gram 下界**；
相邻零点过近可能使 Gram 条件数很差。本稿没有把它们混为一项。
定理 A–B 的定性完整极限只需各有限包的 λ>0与系数非零；
实际留数的定量结构主要用于明确有限阈值。

## 10. 来源与证据边界

核心证明自包含，使用前驱绝对展开、Dusart输入和Lipschitz界。
本轮另打开下列主来源作背景核对，但没有把针对 \(\psi(x)-x\) 的定理
直接套给原 G：

- J.-C. Schlage-Puchta, *Oscillations of the error term in the prime number theorem*，
  作者稿：<https://www.ipv.uni-rostock.de/storages/uni-rostock/Alle_MNF/Mathematik/Struktur/Lehrstuehle/Algebra/papers/Oscillations.pdf>。
- Sz. Gy. Révész, *Effective oscillation theorems for a general class of real-valued remainder terms*,
  Acta Arithmetica 49 (1988), 481–505，作者存档：
  <https://www.renyi.hu/~revesz/actaarithmetica.pdf>。
- Ford的可选留数下端沿用前驱已核对的2025-02-11修订作者稿 Theorem5：
  <https://www.ford126.web.illinois.edu/wwwpapers/zeros.pdf>。

伴随有限脚本只核对高斯指数恒等式、明确费用、一个完全声明为非zeta的
双频模型 Gram 下界及其阈值。没有新增普通素数 G 查询或实际零点查询；
没有把假想离线零点、有限包或其 Gram 特征值写成已观测数据。
