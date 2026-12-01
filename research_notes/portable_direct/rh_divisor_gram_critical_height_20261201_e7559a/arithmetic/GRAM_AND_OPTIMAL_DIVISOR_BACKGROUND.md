# 原核的真实二阶相关与最优有限除数背景

状态：本轮作者推导；未作为独立 Formal Review 提交。所有量均由原来的普通素数、完整整数背景、原核及真实端点定义。下文的除数背景只用于一个带有明确恒等修正项的有限分解，不改变原观察量。

## 1. 固定对象与两种应当分开的结论

记

\[
b_n=1-\mathbf1_{n\text{ prime}}\log n,
\qquad G(x)=\sum_{n\ge1}b_n\Omega_x(n),
\]

其中 \(\Omega\) 为前驱中的固定 \(a=2\) 核。定义连续窗口能量

\[
\mathcal E(X)=\int_X^{2X}\frac{G(x)^2}{x^2}\,dx.
\]

本稿无条件证明其真实源对角项的两项渐近和显式余量，并构造一个精确均值为一的有限除数投影。后者能无条件去掉约一半对角对数项，同时给出与原 \(G\) 的趋零能量误差。任何仍需控制的非对角相关上界均在第 4、9 节明确列为未得对象。

## 2. 准确有限 Gram 展开

定义

\[
K_X(m,n)=\int_X^{2X}
 \frac{\Omega_x(m)\Omega_x(n)}{x^2}\,dx\ge0.
\]

只有 \(X<m,n<8X\) 可能有非零贡献，因此

\[
\boxed{\mathcal E(X)=D(X)+C(X)},
\quad
D(X)=\sum_n b_n^2K_X(n,n),
\quad
C(X)=2\sum_{m<n}b_mb_nK_X(m,n).
\tag{2.1}
\]

该式是有限恒等式。\(K_X(m,n)\) 非负，不意味着带有真实符号 \(b_mb_n\) 的 \(C(X)\) 非负。

作为观察参数 \(x\) 的函数，单源核为

\[
\Omega_x(n)=
\begin{cases}
-1+(4/n)x,&n/4<x\le n/2,\\
2-(2/n)x,&n/2<x<n,\\
0,&\text{其他}.
\end{cases}
\]

将 \([X,2X]\) 按 \(m/4,m/2,m,n/4,n/2,n\) 分段；若某段两个活跃仿射式为 \(A_m+B_mx,A_n+B_nx\)，则原语是

\[
-\frac{A_mA_n}{x}
+(A_mB_n+A_nB_m)\log x+B_mB_nx.
\tag{2.2}
\]

对角的两支原语分别为

\[
-\frac1x-\frac8n\log x+\frac{16x}{n^2},
\qquad
-\frac4x-\frac8n\log x+\frac{4x}{n^2}.
\tag{2.3}
\]

## 3. 真实对角项的无条件精确主项

令

\[
\ell=\log2,
\quad I=12-16\ell>0,
\quad d=I\ell,
\quad d_0=I\left(\frac32\ell^2-\ell\right).
\]

数值仅为阅读提供尺度：

\[
d=0.630517944028120918333145036271\ldots,
\quad d_0=0.025044658765197212422214454927\ldots.
\]

**定理 3.1。** 对 \(X\ge8\)，

\[
\boxed{
\left|D(X)-d\log X-d_0\right|
\le\frac1X+15.86\ell
\left(\frac1{\log X}+
\frac{1-\ell}{\log^2X}\right).
}
\tag{3.1}
\]

特别地，\(D(X)=d\log X+d_0+O(1/\log X)\)，无 RH 假设。

### 证明

置 \(w_x(t)=\Omega_x(t)^2\)。直接积分和核的连续性给出

\[
\int_x^{4x}w_x(t)dt=xI,
\quad \int_x^{4x}w_x(t)\log(t/x)dt=xI\ell,
\quad \int_x^{4x}t|w'_x(t)|dt=4x.
\tag{3.2}
\]

最后一式的两段分别为 \(x(8\ell-4)\) 和 \(x(8-8\ell)\)。总变差 \(\operatorname{TV}(w_x)=2\)，故

\[
\left|\sum_nw_x(n)-\int w_x(t)dt\right|\le2.
\tag{3.3}
\]

真实源满足

\[
b_n^2=1+\mathbf1_{n\text{ prime}}
 \big((\log n)^2-2\log n\big).
\]

因此除整数误差外，对角源和的素数部分是
\(\int(\log t-2)w_x(t)\,d\vartheta(t)\)。使用 Dusart 作者原文 Theorem 5.2 的

\[
|\vartheta(t)-t|<A\,t/\log^2t,
\quad A=3.965,\quad t>2,
\tag{3.4}
\]

两端核为零的 Stieltjes 分部积分，将其与 \(dt\) 的差界为

\[
\frac{A}{\log^2x}
 \int_x^{4x}t\left|\big((\log t-2)w_x(t)\big)'\right|dt
\le\frac{Ax}{\log^2x}
 \left[I+4\big(\log(4x)-2\big)\right].
\tag{3.5}
\]

这里 \(x\ge8>e^2\) 保证 \(\log t-2\ge0\)。剩余主积分为

\[
\int_x^{4x}(\log t-1)w_x(t)dt
=xI(\log x+\ell-1).
\]

乘以 \(x^{-2}\)，在 \([X,2X]\) 积分得到 \(d\log X+d_0\)。整数误差积为 \(1/X\)。在 (3.5) 中用 \(\log x\ge\log X\)、\(\log(4x)\le\log X+3\ell\)、\(\int_X^{2X}dx/x=\ell\)，而
\(I+12\ell-8=4(1-\ell)\)，即得 (3.1)。证毕。

来源：Pierre Dusart, *Estimates of some functions over primes without R.H.*, Theorem 5.2，作者稿 <https://arxiv.org/pdf/1002.0442>。本轮重新打开作者全文核对；相同输入也已被前驱固定。

## 4. 相关上界究竟还缺什么

由 \(\mathcal E\ge0\) 已无条件得到

\[
C(X)\ge-D(X)=-d\log X-d_0+O(1/\log X).
\tag{4.1}
\]

这是相关和的下界。所需的 RH 方向是相关正部的上界。前驱的同核 Mellin/Landau 能量定理也适用于连续窗口；因此在二幂窗口上

\[
\mathrm{RH}
\Longleftrightarrow
C(2^k)_+=2^{o(k)}
\Longleftrightarrow
C(2^k)\le0\quad\text{最终}.
\tag{4.2}
\]

第一项反向来自 \(\mathcal E\le D+C_+\)；第二项反向来自 \(\mathcal E\le D=O(\log X)\)。RH 正向有 \(G=O(\sqrt x)\)，故 \(\mathcal E=O(1)\)，由 (3.1) 得

\[
C(X)=-d\log X+O(1),
\tag{4.3}
\]

从而最终严格为负。上述等价关系是清楚的相关接口；本稿没有声称已取得其无界上界。尤其，不能把 (4.1) 的已证下界当作 (4.2) 所需上界。

连续/整数接口不会掩盖新的假设：原普通素数源和 \(\vartheta(t)\ll t\) 直接给 \(|G'(x)|\ll1\)（折点外），故单位格内的有权根误差 \(O(X^{-1/2})\)；一个闭右端点至多贡献 \(O(1)\) 能量。这保留每个严格正幂指数和次多项式判据。

若 \(A_X(L)=\{x\in[X,2X]:G(x)<-L\sqrt X\}\)，则直接有

\[
\frac{|A_X(L)|}{X}\le\frac{4\,[D(X)+C(X)]}{L^2}.
\tag{4.4}
\]

因而式 (2.1) 给出实际二阶相关向带阈值负例量的入口。仅估算对角项无法给出右端上界；略去非对角项没有正当性。

## 5. 一个不需要未知素数相关的最优有限除数投影

固定整数 \(R\ge1\)。以下仅涉及有限整数 Möbius 函数和 Euler 函数，\(\varphi(1)=1\)。令

\[
h_R=\sum_{q\le R}\frac{\mu(q)^2}{\varphi(q)},
\qquad
\lambda_d=d\sum_{k\le R/d}
 \frac{\mu(k)\mu(dk)}{\varphi(dk)},\quad1\le d\le R,
\]

\[
L_R(n)=\sum_{\substack{d\mid n\\d\le R}}\lambda_d.
\tag{5.1}
\]

**有限恒等式。**

\[
\boxed{
\sum_{d\le R}\frac{\lambda_d}{d}=1,
\quad\lambda_1=h_R,
\quad\sum_{d,e\le R}\frac{\lambda_d\lambda_e}{[d,e]}=h_R.
}
\tag{5.2}
\]

若 \(p>R\) 为真正的普通素数，则只有除数 \(1\) 进入 (5.1)，故

\[
\boxed{L_R(p)=h_R.}
\tag{5.3}
\]

这个素数交叉项没有使用素数对猜想、算术级数分布或 RH。

### 最优性与证明

对任意实系数 \(\lambda_d\)，置
\(y_q=\sum_{q\mid d\le R}\lambda_d/d\)。由 \((d,e)=\sum_{q\mid(d,e)}\varphi(q)\)，

\[
S(\lambda):=\sum_{d,e\le R}\frac{\lambda_d\lambda_e}{[d,e]}
=\sum_{q\le R}\varphi(q)y_q^2.
\]

有限 Möbius 反演给
\(\lambda_1=\sum_{q\le R}\mu(q)y_q\)。于是准确完成平方：

\[
\boxed{
S(\lambda)-2\lambda_1
=-h_R+
\sum_{q\le R}\varphi(q)
\left(y_q-\frac{\mu(q)}{\varphi(q)}\right)^2.
}
\tag{5.4}
\]

唯一极小由 \(y_q=\mu(q)/\varphi(q)\) 取得，它自动满足均值约束 \(y_1=1\)。反演即为 (5.1)，并得 (5.2)。所以这组权不是任意试配；它准确最小化固定除数范围内的对角残差主二次型。

全部权都是有理数。直接用筛得到 \(\mu,\varphi\) 后，按 (5.1) 的除数和可有限构造；无需任何新素数对数或 \(G\) 查询。

还可完全避免为分解重新读取普通素数源。若 \(N_j=\lfloor jy\rfloor\)、\(H_m=\sum_{n\le m}1/n\)、\(H_0=0\)，则

\[
Z(y)=3N_2-2N_1-N_4
+2yH_{N_1}-6yH_{N_2}+4yH_{N_4}.
\tag{5.5}
\]

所以对有理观察点，(7.1) 中的完整背景修正是有限有理数；可以在已有同一点 \(G\) 证据上直接加该修正。真实的整数、合数及端点仍由 (5.5) 全部保留。

## 6. 有效权长与无条件渐近

若 \(d\) 不是平方自由数，则 \(\lambda_d=0\)。若是，则

\[
\lambda_d=\mu(d)\frac d{\varphi(d)}
\sum_{\substack{k\le R/d\\(k,d)=1}}
 \frac{\mu(k)^2}{\varphi(k)}.
\]

因此

\[
W_R:=\sum_{d\le R}|\lambda_d|
=\sum_{n\le R}\frac{\mu(n)^2\sigma_1(n)}{\varphi(n)}
\le R\prod_p\left(1+\frac2{p(p-1)}\right)
\le e^2R<8R.
\tag{6.1}
\]

第二个不等式将乘积展开为非负除数和；最后只用
\(\sum_p1/[p(p-1)]\le\sum_{n\ge2}1/[n(n-1)]=1\)。从而

\[
A_R:=\sum_{d\le R}d|\lambda_d|\le RW_R<8R^2.
\tag{6.2}
\]

另有自包含的渐近

\[
\boxed{h_R=\log R+c_S+o(1)},
\qquad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\tag{6.3}
\]

为证它，定义乘法函数 \(g\) 的局部值
\(g(p)=1/(p-1),g(p^2)=-p/(p-1),g(p^j)=0\ (j\ge3)\)。则
\(n\mu(n)^2/\varphi(n)=(1*g)(n)\)，且
\(\sum |g(n)|(1+\log n)/n<\infty\)。因此

\[
h_R=\sum_{d\le R}\frac{g(d)}d H_{\lfloor R/d\rfloor}
=\log R+\gamma_E-\sum_{d\ge1}\frac{g(d)\log d}d+o(1).
\]

这里 \(\sum g(d)/d=1\)，可直接逐素数乘积验证；对该绝对收敛乘积求导给
\(-\sum g(d)\log d/d=\sum_p\log p/[p(p-1)]\)。该论证不调用 PNT 或 RH。

## 7. 完整整数背景的准确修正费用

令

\[
F_R(x)=\sum_n\bigl(L_R(n)-\mathbf1_{n\text{ prime}}\log n\bigr)\Omega_x(n).
\]

仍写 \(Z(y)=\sum_n\Omega_y(n)\)、\(K(y)=2y\log2-Z(y)\)。利用同核缩放 \(\Omega_x(dm)=\Omega_{x/d}(m)\) 和 (5.2)，有准确恒等式

\[
\boxed{F_R(x)=G(x)+\Delta_R(x)},
\qquad
\Delta_R(x)=K(x)-\sum_{d\le R}\lambda_dK(x/d).
\tag{7.1}
\]

本轮根分支由周期 Bernoulli 二阶求和证明
\(|K(y)|\le1/(2y)\)：\(\Omega_y\) 连续紧支撑、\(\operatorname{TV}(\Omega_y')=6/y\)，而周期二阶 Bernoulli 核的系数界为 \(1/12\)。故

\[
\boxed{|\Delta_R(x)|\le\frac{A_R+1}{2x}<\frac{8R^2+1}{2x}.}
\tag{7.2}
\]

在一个窗口中固定 \(R\)，有

\[
\boxed{
\left|\mathcal E_R(X)^{1/2}-\mathcal E(X)^{1/2}\right|
\le\sqrt{\frac7{96}}\frac{A_R+1}{X^{3/2}},
}
\quad
\mathcal E_R(X)=\int_X^{2X}\frac{F_R(x)^2}{x^2}dx.
\tag{7.3}
\]

所以仅就观察误差而言，\(R=o(X^{3/4})\) 足够使根能量误差趋零。它并不自动保证下一节的对角主项误差趋零。

## 8. 真正支付方差后，对角对数首项减半

定义这个带准确修正的分解的对角项

\[
D_R(X)=\int_X^{2X}\frac1{x^2}
\sum_n\bigl(L_R(n)-\mathbf1_{n\text{ prime}}\log n\bigr)^2
 \Omega_x(n)^2\,dx.
\]

假定 \(X\ge8\)、\(R<X\)、\(\log X\ge2h_R\)。那么

\[
\boxed{
\left|D_R(X)-\{d\log X+d_0-d(h_R-1)\}\right|
\le\frac{W_R^2}{X}
+15.86\ell\left(\frac1{\log X}+
\frac{1-\ell}{\log^2X}\right).
}
\tag{8.1}
\]

证明中，除数平方项按 \([d,e]\mid n\) 展开；总变差 2 使其误差至多 \(2W_R^2\)，而主项由 (5.2) 为 \(xIh_R\)。对每个活跃素数有 (5.3)，所以素数修正为
\(\int(\log t-2h_R)w_x(t)d\vartheta(t)\)。其主项与除数项合成
\(xI(\log x+\ell-h_R)\)；误差用 (3.5) 同法控制，因为
\(\log t-2h_R\ge0\) 且 \(h_R\ge1\)。乘 \(x^{-2}\) 积分便得 (8.1)。

现在在每个足够大窗口选

\[
R=\left\lfloor\frac{\sqrt X}{\log X}\right\rfloor.
\]

由 (6.3)，\(\log X\ge2h_R\) 最终满足。又由 (6.1)，\(W_R^2/X\le64/\log^2X\to0\)。因此

\[
\boxed{
D_R(X)=\frac d2\log X+d\log\log X
+d_0+d(1-c_S)+o(1).
}
\tag{8.2}
\]

与此同时 (7.3) 的根误差为 \(O(X^{-1/2}/\log^2X)\)。这严格说明：在全部原整数和普通素数的带支付恒等分解中，有限除数结构可以无条件去掉约一半对角对数项。

更一般，固定 \(0<r<1/2\) 并取 \(R=\lfloor X^r\rfloor\)，则
\(D_R(X)=d(1-r)\log X+O(1)\)，且观察误差趋零。

这里没有将 (7.2) 的 \(3/4\) 观察门槛误用为 \(3/4\) 对角消减。当前方差误差 \(W_R^2/X\) 只允许上述平方根范围。更大的 \(R\) 需要新的真实除数相关估计或保留其完整有限误差。

## 9. 仍然需要控制的真实非对角项

令 \(c_{R,n}=L_R(n)-\mathbf1_{n\text{ prime}}\log n\) 并

\[
C_R(X)=2\sum_{m<n}c_{R,m}c_{R,n}K_X(m,n),
\qquad \mathcal E_R=D_R+C_R.
\]

第 8 节选择下，\(D_R\) 仍然是正的对数阶。减小对角项本身没有控制 \(C_R\) 的正部，也没有产生无界负例数量节省。其价值是精确识别并付掉了一部分真实、无条件的整数除数相关，留下一个更小、可有限复算且带明确修正的相关目标。

对角项依赖所选有限源分解。式 (8.2) 是新的 \(D_R\) 的定理，不是把原来的 \(D\) 数值改小；原 \(D\) 仍然严格服从第 3 节的 \(d\log X\) 主项。只有整个能量连同修正项才重新对应同一个 \(G\)。

例如，\(C_R(2^k)_+=2^{o(k)}\) 仍足以推出 RH，RH 也蕴含它；这只是接口，不是本稿已经证明的上界。普通素数源在 (5.3) 中给出的确定交叉作用是真实新增算术输入，不能据此跳过剩余的素数对项。

## 10. 证据范围

根分支的 `research_round15/gram/` 负责原 \(G\) 的连续能量和 Gram 有限证书；本稿提供其精确原语及理论主项。伴随脚本 `certify_divisor_projection.py` 仅用一次小整数 \(\mu,\varphi\) 筛及精确有理算术核查 (5.2)、(5.4)、(6.1) 的有限恒等式，不读取新增素数对数、不进行新增 \(G\) 查询、不将有限核查写成无界证明。
