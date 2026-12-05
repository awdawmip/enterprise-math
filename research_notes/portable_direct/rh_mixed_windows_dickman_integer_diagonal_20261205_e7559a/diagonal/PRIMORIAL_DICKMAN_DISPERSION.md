# 素数轮积损失的 Dickman 常数与有界误差

日期：2026-12-05（UTC）。作者分支：finite_tail / diagonal。
固定范围：P000 / Heartbeat X6 原核的辅助标量研究。
本文复用第18轮已经证明的准确除数平均与统一真实平方均值转移，不改写其条件。
概率记号仅用于表达确定的有限除数权。

## 1. 结论

令

\[
W(z)=\prod_{p\le z}p,\qquad z\ge2,\qquad
P_z=\frac{\varphi(W(z))}{W(z)}.
\]

对独立除数 \(T_z,U_z\mid W(z)\)，取准确概率

\[
\Pr(T_z=t)=\Pr(U_z=t)=\frac{P_z}{\varphi(t)}.
\tag{1.1}
\]

第18轮的轮积损失是

\[
b_\infty(W(z))=\frac12\mathbb E|\log T_z-\log U_z|.
\tag{1.2}
\]

令 \(D,D'\) 是独立标准 Dickman 变量，特征函数为

\[
\chi(t)=
\exp\!\left(\int_0^1\frac{e^{itu}-1}{u}\,du\right).
\tag{1.3}
\]

定义本轮的准确常数

\[
\boxed{
c_{\rm D}
=\frac12\mathbb E|D-D'|
=\frac1\pi\int_0^\infty
\frac{1-\Phi(t)}{t^2}\,dt,\qquad
\Phi(t)=\exp\!\left(-2\int_0^t\frac{1-\cos v}{v}\,dv\right).}
\tag{1.4}
\]

**定理1。** 对所有实数 \(z\ge2\)，有

\[
\boxed{
\left|b_\infty(W(z))-c_{\rm D}\log z\right|<\frac{200}{3}.}
\tag{1.5}
\]

特别地，

\[
\boxed{b_\infty(W(z))\sim c_{\rm D}\log z.}
\tag{1.6}
\]

**定理2。** 新纯整数区间证书给出

\[
\boxed{0.38934248<c_{\rm D}<0.38934253.}
\tag{1.7}
\]

内部向外区间为
\([0.3893424907806442,\,0.3893425123533089]\)；
(1.7) 是留有余量的十进制表述。
常数来自 Dickman 差；其方差为1、四阶矩为 \(7/2\)，不服从标准正态分布。

结合第18轮主定理，在其完整已支付参数范围内，

\[
C_W^{\rm bad}(X)=-d\,b_\infty(W)+o(1),
\qquad I=12-16\log2,\quad d=I\log2.
\tag{1.8}
\]

因此对本轮原安排 \(z=(\log X)/80\)、\(W=W(z)\)、
\(R=\lfloor X^{3/4}\rfloor\)，严格得到

\[
\boxed{
C_W^{\rm bad}(X)
=-d\,c_{\rm D}\log\log X+O(1).}
\tag{1.9}
\]

同一安排的保留真实连续对角为

\[
\boxed{
D_W^{\rm good}(X)
=\frac d4\log X-d\,c_{\rm D}\log\log X+O(1).}
\tag{1.10}
\]

这里给的是实际移除块和保留对角的量级；剩余互素源非对角与混合块仍需另行估计。
本稿本身沿用第18轮连续窗口结论；闭整数转移由父分支的独立新证明负责。

## 2. 准确有限除数模型与极限分布

由 (1.1)，每个 \(p\le z\) 独立地以概率 \(1/p\) 出现在 \(T_z\) 中。因而

\[
\log T_z=\sum_{p\le z}B_p\log p,\qquad
B_p\sim {\rm Bernoulli}(1/p)
\]

彼此独立。该分解来自有限乘积
\(P_z/\varphi(t)\)，不需要给真实素数的位置增加概率假设。

记 \(L=\log z\)，以及

\[
S_z=\frac{\log T_z}{L},\qquad
Z_z=\frac{\log T_z-\log U_z}{L}.
\]

两个准确特征函数分别为

\[
\chi_z(t)=
\prod_{p\le z}\left(1+\frac{e^{it\log p/L}-1}{p}\right),
\]

\[
\boxed{
\Phi_z(t)=|\chi_z(t)|^2
=\prod_{p\le z}\left[
1-\frac{2(p-1)}{p^2}\{1-\cos(t\log p/L)\}\right].}
\tag{2.1}
\]

每个因子都在 \([0,1]\)，包括 \(p=2\) 时可能等于零的情形。
后文始终直接比较乘积，不对这个可能为零的乘积取对数。

### 2.1 极限变量存在且具有所需矩

一个自包含的构造如下。把 \((0,1]\) 分成
\((2^{-j-1},2^{-j}]\)，\(j\ge0\)。在每段取独立
\({\rm Poisson}(\log2)\) 个跳跃；每个跳跃在该段的密度为
\(1/(u\log2)\)。令 D 为全部正跳跃之和。
其期望为
\(\int_0^1u\,du/u=1\)，所以该和几乎处处有限。
有限段的 Poisson 生成函数和单调极限给

\[
\mathbb E e^{sD}
=\exp\!\left(\int_0^1\frac{e^{su}-1}{u}\,du\right)
\quad(s\in\mathbb R).
\tag{2.2}
\]

右侧对每个有限 s 都有限。这一分布就是标准 Dickman 分布；
作者原文的识别和公式见第8节。取 \(s=it\) 得 (1.3)。

由 (2.2) 的绝对收敛幂级数，D 的第 j 阶累积量为 \(1/j\)。
对 \(Z=D-D'\)，奇累积量为零，而

\[
\kappa_{2m}(Z)=\frac1m.
\tag{2.3}
\]

特别地，

\[
\mathbb E Z^2=1,\qquad
\mathbb E Z^4=\frac72,\qquad
\mathbb E Z^6=\frac{137}{6}.
\tag{2.4}
\]

后一个数也由新有限证书按累积量—矩递推准确生成。
Hölder 与 Cauchy–Schwarz 已给不依赖数值积分的检查界

\[
\frac1{\sqrt{14}}\le c_{\rm D}\le\frac12.
\tag{2.5}
\]

## 3. 原文输入：准确的素数和与补偿常数

只在本节使用一个新的外部显式估计：
Christian Axler，Integers 24 (2024), A34，Theorem 6 和 §8 式(61)。
它准确涉及

\[
\sum_{p\le x}\frac{\log p}{p},
\]

并且在 \(x\ge1\,757\,126\,630\,797\) 时给

\[
\left|
\sum_{p\le x}\frac{\log p}{p}
-\log x+c_S
\right|
\le
\frac{0.024334}{2\log^2x}
\left(1+\frac2{\log x}\right),
\qquad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\tag{3.1}
\]

原文的常数 E 等于 \(-c_S\)。这不是
\(\sum(p-1)\log p/p^2\) 的常数；两个权之间的差在第4节单独支付。

令

\[
\mathcal P(v)=\sum_{p\le e^v}\frac{\log p}{p},\qquad
\epsilon(v)=\mathcal P(v)-v+c_S,\qquad v\ge0.
\tag{3.2}
\]

当 \(v<\log2\) 时有限和为空。
由于 \(e>8/3\) 且
\((8/3)^{30}>1\,757\,126\,630\,797\)，(3.1) 对所有 \(v\ge30\) 适用。
另有准确有理比较

\[
\frac{0.024334}{2}\left(1+\frac2{30}\right)<\frac{13}{1000}.
\]

故

\[
|\epsilon(v)|<\frac{13}{1000v^2}\qquad(v\ge30).
\tag{3.3}
\]

### 3.1 低段与全部补偿费用

沿用固定前驱的初等无条件界 \(\vartheta(x)\le5x\)。
分部积分给
\(\mathcal P(v)\le5+5v\)。
又 \(0<c_S<5\)：可用 \(0<\gamma_E<1\)，以及

\[
\sum_p\frac{\log p}{p(p-1)}
\le2\sum_{n\ge2}\frac{\log n}{n^2}<\frac52
\]

证明。最后一步由 \((\log x)/x^2\) 在 \([2,\infty)\) 递减，
首项加积分及 \(\log2<1\) 得到。
因此在 \(0\le v\le30\) 上有
\(|\epsilon(v)|<6v+10\)。

于是两项完全明确的费用满足

\[
\boxed{
K:=\int_0^\infty|\epsilon(v)|\,dv<3001,\qquad
U:=\sup_{v\ge0}v|\epsilon(v)|\le5700.}
\tag{3.4}
\]

第一界低段积分是3000，高段不超过 \(13/30000\)；
第二界在低段用 \(30(6\cdot30+10)=5700\)，高段更小。

另定义收敛的正和

\[
M:=\sum_p\frac{\log^2p}{p^2}<3.
\tag{3.5}
\]

这是因为 \((\log x)^2/x^2\) 为非负单峰函数，
整数和不超过其积分加最大值，而
\(\int_1^\infty(\log x)^2x^{-2}\,dx=2\)、
最大值为 \(e^{-2}<1\)。
本轮没有用新的有限素数筛或素数对数查询估算 K、U、M。

## 4. 全 t 比较；补偿常数准确消失

固定 \(z\ge2,t\ge0\)，写 \(L=\log z\)、\(a=t/L\)，并令

\[
J_z(t)=\sum_{p\le z}\frac{1-\cos(a\log p)}p,\qquad
J(t)=\int_0^L\frac{1-\cos(av)}v\,dv
=\int_0^1\frac{1-\cos(tu)}u\,du.
\]

取

\[
f_a(v)=\frac{1-\cos(av)}v
=\int_0^a\sin(sv)\,ds,\qquad f_a(0)=0.
\]

因此

\[
|f_a'(v)|\le\frac{a^2}{2},\qquad
|f_a(L)|\le\frac{a^2L}{2}.
\tag{4.1}
\]

对 \(\mathcal P(v)-v=-c_S+\epsilon(v)\) 作准确 Stieltjes 分部积分。
因 \(f_a(0)=0\)，常数 \(-c_S\) 的边界和积分贡献完全抵消，得到

\[
J_z(t)-J(t)
=f_a(L)\epsilon(L)-\int_0^L f_a'(v)\epsilon(v)\,dv.
\]

故由 (3.4)

\[
|J_z(t)-J(t)|\le\frac{a^2}{2}(K+U).
\tag{4.2}
\]

这个推导对所有 t 成立，没有要求 \(t/L\) 小。

### 4.1 从有限 Bernoulli 乘积到指数

记

\[
u_p=\frac{2(p-1)}{p^2}\{1-\cos(a\log p)\},
\quad 0\le u_p\le1,\quad B=\sum_{p\le z}u_p.
\]

若 \(0\le u_j\le1\)，乘积逐项替换和
\(0\le e^{-u}-(1-u)\le u^2/2\) 给

\[
\left|\prod_j(1-u_j)-e^{-\sum_j u_j}\right|
\le\frac12\sum_j u_j^2.
\tag{4.3}
\]

利用 \((1-\cos v)^2\le v^2\)，得到

\[
\frac12\sum_pu_p^2\le2a^2M.
\tag{4.4}
\]

而准确的权差是

\[
2J_z(t)-B
=2\sum_{p\le z}\frac{1-\cos(a\log p)}{p^2}
\le a^2M.
\tag{4.5}
\]

两个指数均非负，指数函数在负实轴上的 Lipschitz 常数不超过1。
由 (4.2)–(4.5)，有

\[
|\Phi_z(t)-\Phi(t)|
\le a^2(3M+K+U)
<10000\,\frac{t^2}{L^2}.
\tag{4.6}
\]

同时两特征函数都在 \([0,1]\)，所以

\[
\boxed{
|\Phi_z(t)-\Phi(t)|
\le\min\!\left\{1,\frac{10000t^2}{L^2}\right\}
\quad(t\ge0,z\ge2).}
\tag{4.7}
\]

这里 \(3M+K+U<9+3001+5700<10000\)；
所有粗数值比较都由新证书准确核对。

### 4.2 个别除数的 Dickman 极限

(4.7) 已直接给出 \(Z_z\Rightarrow D-D'\)。
为确认个别除数的极限，对
\((e^{iav}-1)/v\) 作同一分部积分。
此时函数在0的值为 ia，补偿常数留下 \(-ic_Sa\)，而不是被误删。
对每个固定 t，

\[
\sum_{p\le z}\frac{e^{it\log p/L}-1}{p}
=\int_0^1\frac{e^{itu}-1}{u}\,du
-\frac{ic_St}{L}+O_t(L^{-2}).
\tag{4.8}
\]

对 \(w_p=(e^{it\log p/L}-1)/p\)，有 \(|w_p|\le1\)，
并由 (3.5) 得 \(\sum|w_p|^2\le Mt^2/L^2\)。
逐项比较 \(1+w_p\) 与 \(e^{w_p}\)，其中两者模都不超过1，
以及 \(|e^w-1-w|\le(e/2)|w|^2\)（\(|w|\le1\)），可知
两乘积之差为 \(O_t(L^{-2})\)。
由 (4.8) 与 Lévy 连续性定理，

\[
\boxed{\frac{\log T_z}{\log z}\Rightarrow D.}
\tag{4.9}
\]

例如准确的一阶、二阶关系还给

\[
\mathbb E\log T_z=L-c_S+O(L^{-2}),\qquad
\operatorname{Var}(\log T_z)=\frac{L^2}{2}+O(1).
\tag{4.10}
\]

第二式使用
\(\int_0^L v\,d\mathcal P(v)=L^2/2+L\epsilon(L)-\int_0^L\epsilon(v)\,dv\)，
并单独减去 \(\sum_{p\le z}\log^2p/p^2\)。
方差不来自 Lindeberg 正态近似；极限的非零高阶累积量已经明确保留。

## 5. 绝对差的傅里叶公式与有界误差

对每个实数 y，

\[
|y|=\frac2\pi\int_0^\infty\frac{1-\cos(ty)}{t^2}\,dt.
\tag{5.1}
\]

可先加入 \(e^{-\eta t}\)，对 y 求导得到
\(\int_0^\infty e^{-\eta t}\sin(ty)/t\,dt=\arctan(y/\eta)\)，
再积分并令 \(\eta\downarrow0\)。
非负性允许用 Tonelli 与单调收敛把 (5.1) 放入期望。

因有限差 \(Z_z\) 以及 \(Z=D-D'\) 都有有限绝对一阶矩，

\[
\frac{b_\infty(W(z))}{L}
=\frac1\pi\int_0^\infty\frac{1-\Phi_z(t)}{t^2}\,dt,
\]

并得到 (1.4)。由 (4.7)

\[
\begin{aligned}
|b_\infty(W(z))-c_{\rm D}L|
&\le\frac{L}{\pi}
\int_0^\infty\min\!\left\{\frac1{t^2},\frac{10000}{L^2}\right\}\,dt\\
&=\frac{200}{\pi}<\frac{200}{3}.
\end{aligned}
\tag{5.2}
\]

这证明了对全部实数 \(z\ge2\) 的 (1.5)，不只给一个未定起点的渐近。
常数较粗，但首项 \(c_{\rm D}\) 是准确且可复算的。

## 6. 常数区间的完整误差支付

新程序只使用 Python 整数和有理数。
所有有限区间都表示为分母 \(2^{256}\) 的两个整数端点；
四则运算及倒数在每一步朝外舍入。
没有浮点求积结果作为证书输入。

### 6.1 两层积分与端点

写

\[
\Psi(t)=2\int_0^t k(v)\,dv,\qquad
k(v)=\frac{1-\cos v}{v}
=\int_0^1\sin(uv)\,du,\qquad
F(t)=\frac{1-e^{-\Psi(t)}}{t^2}.
\tag{6.1}
\]

在0定义 \(k(0)=0,F(0)=1/2\)。
积分上端固定 \(T_0=128\)。
外层 Simpson 步长 \(h=1/64\)，共8192个步长；
内层步长 \(h_{\rm in}=1/128\)，每个外节点正好结束一个偶数步长的内层积分。

因为
\[
\left|\frac{d^4}{dv^4}\{2k(v)\}\right|\le\frac25,
\]

在任一外节点 t，内层累计 Simpson 误差严格支付为

\[
|\Psi(t)-\Psi_{\rm Simp}(t)|
\le\frac{t h_{\rm in}^4}{450}.
\tag{6.2}
\]

程序把这项先加到 \(\Psi(t)\) 的区间，再计算指数。

另一方面，由

\[
F(t)=
\mathbb E\!\left[
Z^2\int_0^1(1-u)\cos(tuZ)\,du
\right]
\]

与 (2.4) 得全实轴统一导数界

\[
|F^{(4)}(t)|
\le\frac{\mathbb E Z^6}{30}
=\frac{137}{180}.
\tag{6.3}
\]

故外层 Simpson 费用为

\[
\left|\int_0^{T_0}F(t)\,dt-Q_{\rm Simp}\right|
\le\frac{T_0h^4}{180}\cdot\frac{137}{180}.
\tag{6.4}
\]

这里的导数界直接控制原 F，内层费用已进入各节点区间；
没有假定计算出来的近似节点值组成一个具有相同导数界的函数。

为给出 Simpson 常数的自包含核对，在区间 \([-h,h]\) 上，
积分减 Simpson 的四阶 Peano 核为

\[
K_h(s)=-\frac{h^4}{72}
\left(1-\frac{|s|}{h}\right)^3
\left(1+\frac{3|s|}{h}\right),\qquad |s|\le h.
\]

其绝对积分为 \(h^5/90\)，因为
\(\int_0^1(1-u)^3(1+3u)\,du=2/5\)。
叠加相邻长度 \(2h\) 的区间即得到总误差 \(T_0h^4\|f^{(4)}\|_\infty/180\)。
新证书也准确核对了上述多项式积分。

### 6.2 所有超越函数均由有限有理级数包含

π 使用 Machin 恒等式

\[
\pi=16\arctan(1/5)-4\arctan(1/239)
\]

和每个 arctan 的64项交错有理级数；首个遗漏项包住余项。
余弦先减去一个整数倍的 \(2\pi\)，区间保证余角绝对值不超过4。
使用
\(\sum_{j=0}^{32}(-1)^j u^{2j}/(2j)!\)，并加
\(4^{66}/66!\) 的 Lagrange 余项。

指数输入由区间断言保证 \(0\le\Psi\le32\)。
先计算 \(e^{-\Psi/32}\) 的40次 Taylor 多项式，并加
\(1/41!\) 的余项，再作五次区间平方得到 \(e^{-\Psi}\)。
所用范围也有解析上界：
\(\Psi(t)\le2+4\log(t/2)<26\) 对 \(2\le t\le128\) 成立；
\(t\le2\) 时 \(\Psi(t)\le t^2/2\)。

因此各节点的消去和舍入误差都被区间传播包含。
特别是在0没有数值计算 \(0/0\)，其值 \(F(0)=1/2\) 准确给定。

### 6.3 无穷尾不使用浮点渐近

由 \((\log\Phi)'(t)=2(\cos t-1)/t\)，对 \(t\ge T_0\)

\[
\Phi(t)=\Phi(T_0)\left(\frac{T_0}t\right)^2
\exp\!\left(2\int_{T_0}^t\frac{\cos v}{v}\,dv\right).
\tag{6.5}
\]

一次分部积分给

\[
\left|\int_{T_0}^t\frac{\cos v}{v}\,dv\right|
\le\frac1t+\frac1{T_0}+\int_{T_0}^t\frac{dv}{v^2}
=\frac2{T_0}.
\]

因此

\[
\boxed{
\frac{\Phi(T_0)}{3T_0}e^{-4/T_0}
\le\int_{T_0}^\infty\frac{\Phi(t)}{t^2}\,dt
\le\frac{\Phi(T_0)}{3T_0}e^{4/T_0}.}
\tag{6.6}
\]

总尾是 \(1/T_0\) 减去这个正积分。程序使用已包含的 \(\Phi(T_0)\) 区间，
负指数和其正倒数，准确实现 (6.6)。
这一尾不需要输入 Euler 常数、余弦积分函数或外部数值表。

### 6.4 本轮实际有限检查

有限证书验证：

* 扩展工作前已固定的 W=6 新预测：
  \(\mathbb E(\log T-\log U)^4
  =\tfrac12\log^42+\tfrac43\log^22\log^23+\tfrac49\log^43\)，
  由16个原除数有序对、80次有理系数更新独立核验。
* 差变量至六阶的准确矩，其中二、四、六阶分别为 \(1,7/2,137/6\)。
* Peano 核的有理积分以及 Axler 阈值和系数的两条准确有理比较。
* 8193个外节点（含0）、16384次余弦包含、8193次负指数包含。
* 每一步定点区间方向、全部 Simpson 费用与无穷尾。

最终输出 (1.7)。这不是从许多数值样本拟合的常数。
最小样本的实现已经并入同一个正式复算入口，不另保留一套探针程序。

## 7. 回到真实源的无界代价

第18轮给出

\[
b_W(R)=b_\infty(W)
+O\!\left(\frac{\mathfrak s(W)}P(W/R)^{1/4}\right),
\qquad
\frac{\mathfrak s(W)}P=W^{o(1)}.
\tag{7.1}
\]

并在本轮 \(R=\lfloor X^{3/4}\rfloor,W\le X^{1/16}\) 下，准确取得

\[
D_W^{\rm good}(X)
=\frac d4\log X-d\{c_S+b_\infty(W)\}
+\frac32I\log^22+o(1),
\]

\[
C_W^{\rm bad}(X)=-d b_\infty(W)+o(1).
\tag{7.2}
\]

取 \(W=W((\log X)/80)\)。由已付的 \(\vartheta(z)\le5z\)，
\(W\le X^{1/16}\)。而 (1.5) 给

\[
b_\infty(W)=c_{\rm D}\log\log X+O(1);
\]

常数 \(-c_{\rm D}\log80\) 包含在有界项内。
代回 (7.2)，得到 (1.9)–(1.10)。
实际移除块非对角现在以 \(\log\log X\) 量级趋于负无穷。

也可接到第18轮的多对数轮积安排：
若 \(z=\alpha\log\log X\)，其中固定 \(0<\alpha<1/3\)，
则 \(W(z)\le(\log X)^{5\alpha}\)，符合该分支 \(a<5/3\) 的支付范围。
配合 \(R=\lfloor X^{4/5}/\log X\rfloor\)，可得

\[
C_W^{\rm bad}(X)
=-d c_{\rm D}\log\log\log X+O(1),
\]

\[
D_W^{\rm good}(X)
=\frac d5\log X+d\log\log X
-d c_{\rm D}\log\log\log X+O(1).
\tag{7.3}
\]

全部等式保持原核、真实普通素数和完整整数背景。
它们不关闭其余非对角和混合项，也不构成 RH 结论。

## 8. 主来源与作者新增内容

1. Christian Axler, “Effective estimates for some functions defined over primes,”
   Integers 24 (2024), A34。作者原文：
   <https://math.colgate.edu/~integers/y34/y34.pdf#page=5>。
   实际读取 Theorem 6、常数 E 的定义及 §8 式(61)。
   本稿仅取其准确的素数和估计 (3.1)，没有重跑其有限计算。
2. Hsien-Kuei Hwang and Tsung-Hsi Tsai, “Quickselect and Dickman function,”
   作者稿日期2001-09-01，§2 式(1)及累积量陈述：
   <https://staff.stat.sinica.edu.tw/chonghi/Papers/Quickselect_and_Dickman_function.pdf#page=3>。
   用于核对标准 Dickman 的归一化、矩母函数及命名。
3. Chinmoy Bhattacharjee and Larry Goldstein, “Dickman approximation in simulation,
   summations and perpetuities,” arXiv:1706.08192v6，2018-11-22，
   后发表 Bernoulli 25(4A) (2019), 2758–2792：
   <https://arxiv.org/html/1706.08192v6>。
   已定向读其 Theorem 1.4 及距离定义。该定理使用 Bernoulli \(1/(p+1)\)
   和平滑距离 \(d_{1,1}\)，不能直接替换本稿的 \(1/p\) 权与绝对差。
   因而本稿没有以该定理冒领 (1.5) 的有界误差。

有限除数恒等式是固定第18轮输入。本轮新增的是：
对称差的全 t 比较、补偿常数抵消后的显式有界误差、准确常数的严格区间，
以及它们对实际源移除块和保留对角的 \(\log\log X\) 修正。
全文属于作者研究证明；作者交叉核对及 Formal Review 状态按实际记录另列。
