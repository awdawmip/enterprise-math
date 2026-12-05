# 完整半素数组的熵系数、临界合数层与同核相关余量

日期：2026-12-05（Asia/Hong_Kong）。第21轮续接研究。
Researcher-ID：EM-DIRECT-E7559A / TASK_RESEARCH。
冻结直接科学前驱：Enterprise Math Source
97615c4bf1bcb59e2fd971c5eac726e1f0537b0c。

## 本轮取得的结果

本轮的主要算术推进，是将普通素数—保留合数混合块继续拆到两个完整的真实合数层，并给出全因子比例的明确主项：

\[
\mathfrak h=\log3-\frac23\log2,
\]
\[
A_2(x)/x\longrightarrow2\log2\,\mathfrak h,\qquad
A_{\ge3}(x)/x\longrightarrow
2\log2\,(1/3-\mathfrak h).
\]

这里 \(A_2\) 包括全部保留半素数及素数平方，\(A_{\ge3}\) 包括全部至少三个素因子的保留合数。第一组最终为正，第二组最终为负。因此，普通素数与第二组之间的真实混合块具有正的线性主项

\[
\boxed{
2\langle P,A_{\ge3}\rangle_\chi
=2(\log2)^2(\mathfrak h-1/3)X+o(X)>0.
}
\]

这把此前特定平衡三素数组的 \(X/\log^2X\) 正块，下推到一个完整合数组并加强为 \(X\) 阶正块。整个普通素数—保留合数混合块仍具有此前已证的负线性主项；两条结果同时保留。

本轮还完成了三组接续：

1. 所有预先固定的平衡素因子层都有统一截断公式。\(j\equiv1\pmod3\) 的 \(\log X\) 首项准确消失，而正常数项继续保留；四素数层由此给出一个实际负混合块。
2. 原普通素数组获得全部固定倒数对数阶展开。对每个固定有限阶，分开处理的两组余量仍各自留下 \(X/\log^{2N+2}X\) 的正能量，所需混合抵消被准确写出。
3. 同一个已付清混合项的 \(R=X^{2/3}\) 正窗家族，其对角量被算到常数和 \(1/\log\log X\) 项；移动源能量接回原累计整数能量。RH 条件下，中心化相关的概周期轮廓和二幂均值也已确定，无须假设零点频率之间不存在共振。

全部无条件与条件结论的范围在下文分别列明。真正待取得的仍是实际总相关余量的无界次多项式上界。

---

## 一、固定原核、真实源和观察窗口

继续使用
\[
\Omega_x(n)=
\begin{cases}
2-2x/n,&x<n\le2x,\\
4x/n-1,&2x<n<4x,\\
0,&\text{其他},
\end{cases}
\]
\[
G(x)=\sum_n\Omega_x(n)-\sum_{p\ {\rm prime}}\Omega_x(p)\log p.
\tag{1.1}
\]
完整整数与合数背景、普通素数、倒数权和真实端点保留。研究仍处在既有 P000 / Heartbeat X6 固定轴辅助标量观察内。

有限除数权为
\[
h_R=\sum_{q\le R}\frac{\mu(q)^2}{\varphi(q)},\qquad
L_R(n)=\sum_{\substack{d\mid n\\d\le R}}\lambda_d,
\]
\[
\lambda_d=
\frac{\mu(d)d}{\varphi(d)}
\sum_{\substack{k\le R/d\\(k,d)=1}}
\frac{\mu(k)^2}{\varphi(k)}.
\tag{1.2}
\]
当 \(0\le y<1\) 时取 \(h_y=0\)。固定
\[
X=2^k,\quad L=\log X,\quad r=\frac23,\quad
R=\lfloor X^{2/3}\rfloor,\quad z=L/60,\quad
W=\prod_{p\le z}p\le X^{1/12}.
\tag{1.3}
\]
每个观察窗口内 \(R,W\) 固定。

完整保留源为
\[
F(x)=
\sum_{(n,W)=1}
\bigl(L_R(n)-\mathbf1_{\{n\ {\rm prime}\}}\log n\bigr)\Omega_x(n).
\tag{1.4}
\]
其普通素数部分记为
\[
P(x)=\sum_p(h_R-\log p)\Omega_x(p).
\]
用 \(\nu(n)\) 表示含重数的素因子个数，定义
\[
A_2(x)=
\sum_{\substack{\nu(n)=2\\(n,W)=1}}L_R(n)\Omega_x(n),
\qquad
A_{\ge3}(x)=
\sum_{\substack{\nu(n)\ge3\\(n,W)=1}}L_R(n)\Omega_x(n).
\tag{1.5}
\]
充分大时所有活跃普通素数大于 \(R,W\)，因此准确有
\[
\boxed{F=P+A_2+A_{\ge3}.}
\tag{1.6}
\]
被移除且已支付的轮合数块仍为 \(B\)，完整接口为 \(G=F+B-\Delta\)。式(1.5)研究的是保留在 \(F\) 中的两个合数层。

本轮沿用同一个正外窗
\[
\chi(t)=\psi(t)-\psi(2t),
\qquad
\psi(t)=
\begin{cases}
1,&t\le1,\\
1-3(t-1)^2+2(t-1)^3,&1\le t\le2,\\
0,&t\ge2.
\end{cases}
\tag{1.7}
\]
它支撑于 \([1/2,2]\)，两端函数值及一阶导数为零，并满足
\[
\int\chi(t)\,dt=\frac34,\qquad
\int\chi(t)\frac{dt}{t}=\log2.
\]
连续配对为
\[
\langle U,V\rangle_{\chi,X}^{c}
=\int_{X/2}^{2X}\chi(x/X)\frac{U(x)V(x)}{x^2}\,dx.
\tag{1.8}
\]
上标 \(\mathbb Z\) 表示在同一闭区间的全部整数位置求和，使用同样的权和原核。记 \(E^\bullet(U)=\langle U,U\rangle^\bullet\)。

## 二、完整半素数组的熵主项与二项展开

### 2.1 小素因子端需要准确的互素区间质量

令
\[
h_y^{(p)}=
\sum_{\substack{k\le y\\p\nmid k}}\frac{\mu(k)^2}{\varphi(k)}.
\]
对每个素数 \(p\)，正项分解准确给
\[
h_y=h_y^{(p)}+\frac1{p-1}h_{y/p}^{(p)}.
\tag{2.1}
\]
当 \(n=pq,\ p<q,\ q>R,\ p\le R<n\) 时，准确有
\[
\boxed{
L_R(pq)=h_R^{(p)}-h_{R/p}^{(p)}
=\sum_{\substack{R/p<k\le R\\p\nmid k}}
\frac{\mu(k)^2}{\varphi(k)}\ge0.
}
\tag{2.2}
\]
前驱已经证明
\[
h_y=\log y+c_S+O(y^{-1/4}),\qquad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\]
本轮保留内层互素条件，取得统一式
\[
\boxed{
L_R(pq)=\log p+
O\!\left(\frac{\log p+1}{p}+(R/p)^{-1/4}\right)
\quad(q>R).
}
\tag{2.3}
\]
其中被删去的 \(p\) 倍数质量不超过
\[
\frac{h_{R/p}-h_{R/p^2}}{p-1}
\ll\frac{\log p+1}{p}.
\]
即使 \(p^2\le R\)，这个费用仍成立。

在两个因子都不超过截断的区域，
\[
p<q\le R<pq,
\]
则
\[
L_R(pq)=\log(pq/R)-c_S+
O\!\left(
(R/q)^{-1/4}+(R/p)^{-1/4}+R^{-1/4}
+L/p+L/q
\right).
\tag{2.4}
\]
\((R/q)^{-1/4}\) 在 \(q\) 接近 \(R\) 时未必逐点趋零。本轮对这个截断面的全和另付 \(O(X/L^2)\)，保留了其真实影响。

### 2.2 全因子比例的真实测度

令 \(f\) 支撑于固定紧区间 \([a,b]\subset(0,\infty)\)，并且上确界和总变差一致有界。定义
\[
\mathcal S_X(f)=
\sum_{\substack{p\le q\\p,q>z}}
L_R(pq)f(pq/X).
\]
本轮证明
\[
\boxed{
\begin{aligned}
\mathcal S_X(f)
={}&X\int_a^b f(u)
\left[
\mathfrak h+
\frac{r\log2\,\log u-\log z-c_S\log2}{L}
\right]du\\
&+O_f\!\left(
\frac{X}{L(\log z)^2}
+\frac{X(\log z)^2}{L^2}
\right),
\end{aligned}
}
\tag{2.5}
\]
其中
\[
\mathfrak h=-r\log r-(1-r)\log(1-r)
=\log3-\frac23\log2.
\tag{2.6}
\]
余项为 \(o(X/L)\)。所有因子比例 \(z<p\le q\) 均包含在内，素数平方也按真实定义保留并支付。

证明先对较大素数 \(q\) 作普通素数部分求和。活跃 \(q\ge\sqrt{aX}\)，Johnston–Yang 的无条件 PNT 误差足以使该项小于任意固定 \(X/L^m\)。再对实际素数和
\[
\sum_{p\le e^v}\frac{\log p}{p}=v-c_S+\epsilon(v),
\qquad \epsilon(v)=O(v^{-2})
\]
作 Stieltjes 分部积分。写 \(\ell=\log(Xu)\)、\(s_R=\log R\)，两个因子区间的密度主式准确合并为
\[
H(s_R/\ell)
+\log(1-\log z/\ell)
-\frac{c_S}{\ell}\log\frac{s_R}{\ell-s_R},
\]
其中 \(H(v)=-v\log v-(1-v)\log(1-v)\)。在固定 \(u\) 区间展开即给(2.5)。

下端 \(p>z\) 使用准确的右连续素数和，保留了 \(-\log z/L\)；相应误差为 \(O(1/[L(\log z)^2])\)。截断面及互素修正的全和为 \(O(X/L^2)\)。证明未加入固定素数差条件。

熵系数也可由因子指数直接辨认：
\[
\mathfrak h
=\int_0^{1/3}\frac{d\alpha}{1-\alpha}
+\frac13\int_{1/3}^{1/2}
\frac{d\alpha}{\alpha(1-\alpha)}.
\tag{2.7}
\]
小因子段的真实 \(\log p\) 权，准确消除了 \(\alpha=0\) 处的计数奇性。

### 2.3 回到原核，保留轮积修正和常数修正

写 \(s=\log2\)，定义
\[
p_1(t)=2sc_S-r\{2s\log t+5s^2-2s\}.
\tag{2.8}
\]
原核准确矩
\[
\int\Omega_t(u)du=2st,\qquad
\int\Omega_t(u)\log u\,du
=t\{2s\log t+5s^2-2s\}
\]
把(2.5)带回 \(A_2\)，给均匀于 \(1/2\le t\le2\) 的
\[
\boxed{
\frac{A_2(Xt)}{Xt}
=2s\mathfrak h
-\frac{2s\log z+s\,p_1(t)}{L}
+O\!\left(
\frac1{L(\log z)^2}+\frac{(\log z)^2}{L^2}
\right).
}
\tag{2.9}
\]
普通素数组满足
\[
\frac{P(Xt)}{Xt}=-\frac23s+\frac{p_1(t)}L+O(L^{-2}).
\]
由准确关系 \(A_{\ge3}=F-P-A_2\) 及已付 \(F(x)/x=O(L^{-2})\)，
\[
\boxed{
\frac{A_{\ge3}(Xt)}{Xt}
=2s(1/3-\mathfrak h)
+\frac{2s\log z+(s-1)p_1(t)}L
+O\!\left(
\frac1{L(\log z)^2}+\frac{(\log z)^2}{L^2}
\right).
}
\tag{2.10}
\]
两个合数层的 \(\log z/L\) 修正互相抵消。
\(\log z=\log\log X-\log60\) 的常数亦已保留。
由 \(e<3\)、\(\log2<1\)，有 \(\mathfrak h>1/3\)，故两个完整合数观察最终分别为正、负。

### 2.4 三组 Gram 主项与线性的正混合块

令
\[
U=(P,A_2,A_{\ge3}),\qquad
v=(-1/3,\mathfrak h,1/3-\mathfrak h).
\]
由共同形状和 \(\int\chi=3/4\)，
\[
\boxed{
\langle U_i,U_j\rangle_{\chi,X}^{c}
=3s^2Xv_iv_j+O(X\log L/L).
}
\tag{2.11}
\]
因此
\[
2\langle P,A_2\rangle_\chi
=-2s^2\mathfrak h X+O(X\log L/L),
\]
\[
\boxed{
2\langle P,A_{\ge3}\rangle_\chi
=2s^2(\mathfrak h-1/3)X+O(X\log L/L).
}
\tag{2.12}
\]
将全部普通素数—保留合数异源项先逐项取正部，其和至少包含这个按原符号相加的正子和，因而最终至少为
\[
s^2(\mathfrak h-1/3)X.
\tag{2.13}
\]
这给出所声明逐项正部预算的线性下界。完整 pc 块的负性依靠两个完整合数层之间的真实抵消。

三个分组的源平方和均为 \(O(XL)\)，故原正窗整数转移只新增 \(O(L/X)\)。半素数源系数最终非负且绝对源质量为 \(O(X)\)，与普通素数组的配对费用还可改进为 \(O(1/X)\)。以上混合主项和最终符号均进入真实闭整数观察。

完整证明：FULL_SEMIPRIME_ENTROPY_AND_SIGNED_BLOCKS.md。

## 三、任意固定平衡素因子层：首项按模三分型

对每个预先固定的 \(j\ge2\)，选择固定因子盒
\[
1<a_j<b_j,\qquad 2<a_j^j<b_j^j<3,
\]
\[
\mathcal S_{j,X}=
\{p_1\cdots p_j:
p_1<\cdots<p_j,\ a_jX^{1/j}<p_i\le b_jX^{1/j}\}.
\tag{3.1}
\]
它由真正互异素因子构成，每个合数仅作为一个源。实际轮积的素因子都不超过 \(L/60\)，故每个固定层最终均被保留。

令
\[
m_j=\left\lceil\frac{2j}{3}\right\rceil-1,\qquad
\delta_j=\frac23-\frac{m_j}{j}>0,
\]
\[
A_j=(-1)^{m_j}\binom{j-1}{m_j},\qquad
B_j=(-1)^{m_j}\binom{j-2}{m_j-1}
=\frac{m_j}{j-1}A_j.
\tag{3.2}
\]
不超过 \(R\) 的真实除数准确对应大小至多 \(m_j\) 的因子子集。本轮统一支付每个子集内的互素删项，得到
\[
\boxed{
L_R(n)=A_j(\log R+c_S)-B_j\log n
+O_j(X^{-\delta_j/4}+X^{-1/j}\log X).
}
\tag{3.3}
\]
常数也依赖固定因子盒。特别是更高层的内层互素条件一般不能省略。

若 \(q_j=(2/3)A_j-B_j\)，则
\[
L_R(n)=q_j\log X+A_jc_S-B_j\log(n/X)+o(1).
\]
三种首项为：

| 固定层 | \(m_j\) | \(q_j\) 及最终权符号 |
|---|---:|---|
| \(j=3a,\ a\ge1\) | \(2a-1\) | \(-\binom{3a-1}{2a-1}/[3(3a-1)]<0\) |
| \(j=3a+1,\ a\ge1\) | \(2a\) | 首项为零，正常数项保留 |
| \(j=3a+2,\ a\ge0\) | \(2a+1\) | \(+\binom{3a+1}{2a+1}/[3(3a+1)]>0\) |

临界类准确满足
\[
\boxed{
L_R(n)=
\binom{3a}{2a}
\left(c_S-\frac23\log(n/X)\right)+o(1)>0.
}
\tag{3.4}
\]
严格正性来自解析界 \(c_S>1,\ \log3<9/8\)，使括号在 \(2\le n/X\le3\) 上大于 \(1/4\)。

### 四素数层的具体结果

取
\[
\frac65X^{1/4}<p_i\le\frac54X^{1/4},\qquad i=1,2,3,4.
\]
此时
\[
\boxed{
L_R(n)=3c_S-2\log(n/X)+O(X^{-1/24}),
}
\tag{3.5}
\]
主常数在整个盒内严格大于1。普通素数系数仍为
\(-\frac13\log X+O(1)\)，故这个真实四素数层产生负混合块。

对普通素数 \(p\in(2X,3X]\)，令 \(M_{j,\chi}\) 表示与 \(\mathcal S_{j,X}\) 的混合和，两个方向计入。固定正核积分 \(I_j^\chi\) 给非临界层
\[
M_{j,\chi}(X)
=-\frac{2q_jj^j}{3j!}I_j^\chi
\frac{X}{\log^{j-1}X}
+O_j(X/\log^jX).
\tag{3.6}
\]
临界层保留常数权的正积分 \(J_j^\chi\)，得到
\[
M_{j,\chi}(X)
=-\frac{2j^j}{3j!}J_j^\chi
\frac{X}{\log^jX}
+O_j(X/\log^{j+1}X).
\tag{3.7}
\]
四素数盒有
\[
J_4^\chi>\frac1{11520000},
\]
\[
\boxed{
M_{4,\chi}(X)
=-\frac{64}{9}J_4^\chi\frac{X}{\log^4X}
+O(X/\log^5X)
<-\frac{X}{3240000\log^4X}
}
\tag{3.8}
\]
对全部充分大的 \(X\) 成立。未新增数值起点认证。

同块整数化的新增费用为：非临界层 \(O_j(1/[X\log^{j-1}X])\)，临界层 \(O_j(1/[X\log^jX])\)。

任给固定层数上限 \(J\)，仍可选择固定 \(j>J\) 且 \(3\mid j\)，找到逐项为正的真实混合子块，量级为 \(X/\log^{j-1}X\)。因此只处理有限多个素因子层，再将剩余逐项取正部，仍留下非次多项式的正预算。全部结论针对预先固定的 \(j\)；未把依赖 \(j\) 的误差求和到随 \(X\) 增长的层数。

完整证明：arithmetic/FIXED_FACTOR_CANCELLATION.md。

## 四、全部固定对数阶抵消与不能丢弃的联合余量

### 4.1 实际原核上的完整 PNT 费用

从 Johnston–Yang 的作者界
\[
|\vartheta(y)-y|
\le9.40y(\log y)^{1.515}e^{-0.8274\sqrt{\log y}}
\qquad(y\ge2)
\]
出发，定义
\[
\epsilon_X=
9.40\{\log(8X)\}^{1.515}
e^{-0.8274\sqrt{\log(X/2)}}.
\]
原核导数的准确总费用
\[
\int_x^{4x}y|\partial_y\Omega_x(y)|dy=6x\log2
\]
加上已付的完整背景和移动源修正，给
\[
\boxed{
\left|\frac{F(Xt)}{Xt}\right|\le\eta_X,\qquad
\eta_X=6\log2\,\epsilon_X+\frac4X+20X^{-1/2}.
}
\tag{4.1}
\]
于是无条件有
\[
\boxed{E_{\chi,X}^c(F)\le\frac34X\eta_X^2.}
\tag{4.2}
\]
真实整数版本可直接使用
\[
E_{\chi,X}^{\mathbb Z}(F)\le(3X/2+2)\eta_X^2.
\]
这里的渐近上界仍是 \(X^{1-o(1)}\)，实际目标所需的是 \(X^{o(1)}\)。

### 4.2 原素数组的全部固定阶系数

定义原核对数矩
\[
\mu_j(u)=\int_1^4\Omega_1(v)(u+\log v)^j\,dv.
\]
它们由准确生成函数
\[
\boxed{
M(s)=\int_1^4\Omega_1(v)v^s\,dv
=\frac{2(2^s-1)(2^{s+1}-1)}{s(s+1)}
}
\tag{4.3}
\]
给出，可去奇点按连续延拓理解。
例如
\[
\mu_0=2\log2,\quad
\mu_1(0)=5\log^22-2\log2,
\]
\[
\mu_2(0)=\frac{26}{3}\log^32-10\log^22+4\log2.
\]
令
\[
p_0=-\frac23\log2,\qquad
p_j(t)=(-1)^{j-1}
\{c_S\mu_{j-1}(\log t)-r\mu_j(\log t)\}.
\tag{4.4}
\]
对每个固定 \(N\ge0\)，整个观察窗上一致有
\[
\boxed{
\frac{P(Xt)}{Xt}
=\sum_{j=0}^N\frac{p_j(t)}{L^j}+O_N(L^{-N-1}).
}
\tag{4.5}
\]
每个 \(p_j\) 都是 \(\log t\) 的非零 \(j\) 次多项式。实际完整合数组 \(A=A_2+A_{\ge3}\) 由 \(A=F-P\) 保持反向展开。

因此，完整 PP、PC、CC 相关的共同 \(+1,-2,+1\) 主项关系，延伸到全部固定倒数对数阶。所有这些阶的抵消仍须保留真正的 \(F\) 余量。

### 4.3 每个固定有限阶之后仍有严格正的分组能量

准确加减同一个中心
\[
H_{N,X}(x)=x\sum_{j=0}^N p_j(x/X)L^{-j},
\]
\[
P_N=P-H_{N,X},\qquad A_N=A+H_{N,X},\qquad P_N+A_N=F.
\]
令
\[
J_N=\int_{1/2}^2\chi(t)p_{N+1}(t)^2dt>0.
\]
本轮证明
\[
\boxed{
E(P_N)=\frac{X}{L^{2N+2}}\{J_N+O_N(L^{-1})\},
}
\]
\[
\boxed{
E(A_N)=\frac{X}{L^{2N+2}}\{J_N+O_N(L^{-1})\},
}
\]
\[
\boxed{
2\langle P_N,A_N\rangle
=-\frac{2X}{L^{2N+2}}\{J_N+O_N(L^{-1})\}.
}
\tag{4.6}
\]
三式均保留为真实闭整数结论。若 \(m=N+1\)、\(a=\log(3/2)\)，正系数还满足解析下界
\[
J_N\ge
\frac{(r\mu_0)^2}{2}
\frac{a^{2m+1}}{(2m+1)\binom{2m}{m}^2}>0.
\tag{4.7}
\]
它来自移位 Legendre 多项式的最小平方范数。

所以，每个固定有限阶中心化之后，分开估计两组平方余量仍留下 \(X/L^{2N+2}\)；(4.6)的混合项准确承担其抵消。

确定性几何尾另有一个可执行的数学安排。取
\[
N_X=
\left\lceil\frac{L}{2\log(L/(3\log2))}\right\rceil,
\]
则该形状的截断平方费用为 \(O(L^{-2})\)。将系数中的 \(c_S\) 换成准确的 \(h_R-rL\)，可以消除 \(h_R\) 替换误差。实际普通素数误差仍单独保留；未运行移动阶算法，也未据项数单独声称全流程成本改进。

### 4.4 两个非负余量必须同时保留

在同一连续或整数内积中定义
\[
\alpha=-\frac{\langle P,A\rangle}{E(P)},\qquad
\rho=\frac{\langle P,A\rangle}{\sqrt{E(P)E(A)}}.
\]
准确投影恒等式为
\[
\boxed{
E(F)=E(P)(1-\alpha)^2+E(A)(1-\rho^2).
}
\tag{4.8}
\]
两项分别记录幅值误差与正交误差，均非负。已无条件取得
\[
|1-\alpha|=O(\eta_X),\qquad
1-\rho^2=O(\eta_X^2).
\]
结合既有同核能量接口，所需更强尺度为
\[
\mathrm{RH}\iff
\left[
|1-\alpha_X|=O(X^{-1/2})
\ \text{且}\ 
1-\rho_X^2=O(X^{-1})
\right].
\tag{4.9}
\]
当前证明得到的是前一组无条件估计；(4.9)右侧仍是待取得的真实算术上界。

完整证明：joint/ALL_ORDER_CENTERING_AND_JOINT_RESIDUAL.md。

## 五、同一家族对角量的准确中心

对真实源系数
\[
a_n^F=
\mathbf1_{(n,W)=1}
\{L_R(n)-\mathbf1_{\{n\ {\rm prime}\}}\log n\},
\]
定义逐源平方对角
\[
D_{\chi,X}^{\bullet}(F)
=\sum_n(a_n^F)^2
\langle\Omega_{\cdot}(n),\Omega_{\cdot}(n)\rangle_{\chi,X}^{\bullet},
\]
\[
C_{\chi,X}^{\bullet}=E_{\chi,X}^{\bullet}(F)-D_{\chi,X}^{\bullet}(F).
\tag{5.1}
\]
这里 \(C\) 是全部真实异源项按原符号相加后的总相关。

令
\[
h=\log2,\qquad I=12-16h,\qquad d=Ih.
\]
本轮准确计算同一外窗的对数矩
\[
\int_{1/2}^2\chi(t)\log t\,\frac{dt}{t}
=\frac{19}{6}h-\frac92h^2.
\]
因此该正窗的常数为
\[
\boxed{c_\chi=d\left(\frac{19}{6}-\frac72h\right).}
\tag{5.2}
\]
使用已有的互素平方均值、普通素数分部积分和本轮同权积分，连续及整数版本均有
\[
\boxed{
D_{\chi,X}^{\bullet}(F)
=\frac d3\log X-dc_S-d\,b_\infty(W)+c_\chi+O(1/\log X).
}
\tag{5.3}
\]
其中全部轮积周期尾、\(h_R\) 尾、取整、扩展窗最左端适用范围和整数转移已逐项支付。

沿用第20轮已证的实际除数分布展开
\[
b_\infty(W(z))
=c_{\rm D}\log z-\frac{a_{\rm D}}{\log z}
+O\!\left(\frac{\log\log z}{(\log z)^2}\right),
\qquad a_{\rm D}>\frac{479}{7200}.
\]
这些是实际每素数选入概率 \(1/p\) 的除数分布常数。
为明确其定义，令
\[
\Phi(t)=\exp\left(-2\int_0^t\frac{1-\cos v}{v}\,dv\right),
\]
\[
c_{\rm D}=\frac1\pi\int_0^\infty\frac{1-\Phi(t)}{t^2}dt,\qquad
g_{\rm D}(0)=\frac1\pi\int_0^\infty\Phi(t)dt,
\]
\[
a_{\rm D}=g_{\rm D}(0)
\left[
2\gamma_1+\gamma_E^2+
\sum_p\frac{(3p^2-3p+1)\log^2p}{p^2(p-1)^2}
\right].
\]
既有 \(0.38934248<c_{\rm D}<0.38934253\) 证书沿用，本轮不重算该积分。

写
\[
\tau=\log((\log X)/60),
\]
定义
\[
\boxed{
H(X)=\frac d3\log X-dc_{\rm D}\tau-dc_S+c_\chi
+\frac{da_{\rm D}}{\tau}.
}
\tag{5.4}
\]
则无条件有
\[
D_{\chi,X}^{\bullet}(F)
=H(X)+O(\log\tau/\tau^2).
\tag{5.5}
\]
若改用 \(\ell=\log\log X\)，准确常数项是
\[
\boxed{
c_0=d\left(
c_{\rm D}\log60-c_S+\frac{19}{6}-\frac72\log2
\right),
}
\]
\[
D_{\chi,X}^{\bullet}(F)
=\frac d3\log X-dc_{\rm D}\ell+c_0
+\frac{da_{\rm D}}{\ell}
+O(\log\ell/\ell^2).
\tag{5.6}
\]
这是本轮同一 \(2/3\) 家族、同一正窗的准确展开。

## 六、中心化相关接回原整数能量，并跨窗累加

令
\[
C_k=C_{\chi,X_k}^{\mathbb Z},\quad
D_k=D_{\chi,X_k}^{\mathbb Z},\quad
Q_k=E_{\chi,X_k}^{\mathbb Z}(G).
\]
既有完整能量转移已经给
\[
C_k+D_k=Q_k+\varepsilon_k,
\]
\[
|\varepsilon_k|
<
260X_k^{-1/12}
+150(X_k^{-5/6}+X_k^{-5/12})
+O(\log X_k/X_k).
\tag{6.1}
\]
故
\[
\boxed{
C_k+H(X_k)=Q_k+O(\log\tau_k/\tau_k^2).
}
\tag{6.2}
\]
这确定了总相关的确定性负背景，并准确保留尚未估计到目标尺度的非负能量 \(Q_k\)。无条件下界为
\[
C_k\ge-H(X_k)-O(\log\tau_k/\tau_k^2).
\]

跨窗时令
\[
q_n=G(n)^2/n^2,\qquad S(B)=\sum_{n\le B}q_n.
\]
对每个真实整数 \(n\)，正窗准确伸缩相消：
\[
\sum_{k=k_0}^K\chi(n/2^k)
=\psi(n/2^K)-\psi(n/2^{k_0-1}).
\]
定义固定下端和真实移动上端
\[
L_{k_0}=\sum_{n\ge1}\psi(n/2^{k_0-1})q_n,
\]
\[
R_K=\sum_{2^K<n<2^{K+1}}\psi(n/2^K)q_n\ge0.
\]
则
\[
\sum_{k=k_0}^K Q_k=S(2^K)+R_K-L_{k_0}.
\tag{6.3}
\]
又因(6.1)的费用绝对可求和，存在真实常数
\[
J=-L_{k_0}+\sum_{k=k_0}^{\infty}\varepsilon_k
\]
使
\[
\boxed{
\sum_{k=k_0}^{K}(C_k+D_k)
=S(2^K)+R_K+J+O(2^{-K/12}).
}
\tag{6.4}
\]
上端 \(R_K\) 被显式保留；在无条件证明中未把它视为有界量。\(J\) 未作数值计算。
式(6.4)使用准确 \(D_k\)。若逐窗换成 \(H(X_k)\)，还须累计(5.5)的误差，逐窗趋零本身不等于可求和。

## 七、RH 条件下的概周期轮廓和无共振假设的二幂均值

本节全部谱结论假设 RH。
冻结的原绝对零点展开及平方素数主项给
\[
G(e^u)e^{-u/2}=f(u)+O(u^{-2}),
\]
\[
f(u)=c_{\rm sq}
+2\sum_{\gamma>0}^{\rm distinct}A_\gamma
\cos(\gamma(u+h)),
\qquad c_{\rm sq}=6\sqrt2-8,
\]
\[
A_\gamma=
\frac{m_\gamma(3\sqrt2-4\cos(\gamma h))}
{\gamma^2+1/4}>0.
\tag{7.1}
\]
相同频率已按实际零点重数 \(m_\gamma\) 合并，未假设零点简单。
已证绝对质量
\[
2\sum_{\gamma>0}A_\gamma=C_T,\qquad
C_T=\sqrt2\{3\log3-\gamma_E-\log(4\pi)\},
\]
\[
\delta_*=c_{\rm sq}-C_T>0
\]
保证级数绝对一致收敛。

定义完整轮廓
\[
\boxed{
\mathcal E_\chi(u)=
\int_{1/2}^{2}\chi(t)f(u+\log t)^2\frac{dt}{t}.
}
\tag{7.2}
\]
它是概周期函数，并有
\[
h\delta_*^2\le\mathcal E_\chi(u)
\le h(c_{\rm sq}+C_T)^2.
\]
原整数转移和同一窗口内的一致谱展开给
\[
Q_k=\mathcal E_\chi(kh)+O(k^{-2}),
\]
\[
\boxed{
C_k+H(X_k)
=\mathcal E_\chi(kh)
+O(\log\tau_k/\tau_k^2).
}
\tag{7.3}
\]

### 7.1 正窗自身消除二幂混叠频率

正窗 Mellin 变换为
\[
M_\chi(s)=\int_{1/2}^{2}\chi(t)t^{s-1}dt.
\]
准确换元与分部积分给
\[
M_\chi(s)=(1-2^{-s})\Psi(s),\qquad
\Psi(s)=-\frac1s\int_1^2\psi'(t)t^sdt.
\tag{7.4}
\]
因此
\[
\boxed{
M_\chi(2\pi im/h)=0\qquad(m\in\mathbb Z\setminus\{0\}).
}
\tag{7.5}
\]
进一步令 \(z=2^s\)，本轮求出
\[
M_\chi(s)=
\frac{6(z-1)(4sz+s-4z+5)}
{sz(s+1)(s+2)(s+3)}.
\tag{7.6}
\]
在纯虚轴上，第二个分子因子若为零，会迫使 \(\nu^2=3/5\)；但
\[
s\Psi(s)=\int_1^2[-\psi'(t)]t^sdt,\qquad
-\psi'(t)=6(t-1)(2-t)>0
\]
经适当相位旋转后在该候选频率具有严格正实部，排除了零点。故
\[
\boxed{
M_\chi(i\nu)=0
\iff \nu\in(2\pi/h)\mathbb Z\setminus\{0\},
}
\tag{7.7}
\]
且这些零点均为简单零点。

由此，在绝对收敛概周期 Fourier 级数类内，这个指定线性正窗观察的核准确由 \(h\)-周期、零均值级数组成。它给出本观察的完整信息损失范围，原源与其它观察仍保留其各自数据。

### 7.2 二幂均值及同一谱常数

将 \(f^2\) 展开成绝对收敛的双频率和。连续平均只保留总频率零；二幂点 \(u=kh\) 的平均还可能保留非零整数谐波，而(7.5)准确消去这些项。
所以无须任何零点频率非共振假设，
\[
\boxed{
\lim_{K\to\infty}\frac1K
\sum_{k=k_0}^{k_0+K-1}\mathcal E_\chi(kh)
=h\mathcal M,
}
\tag{7.8}
\]
\[
\mathcal M=c_{\rm sq}^2+V_T,\qquad
V_T=2\sum_{\gamma>0}^{\rm distinct}A_\gamma^2.
\]
这个 \(\mathcal M\) 沿用此前原累计能量定理的同一系数。本轮将它接入同一移动保留源的真实闭整数总相关，得到
\[
\boxed{
\lim_{K\to\infty}\frac1K
\sum_{k=k_0}^{k_0+K-1}\{C_k+H(X_k)\}
=h\mathcal M,
}
\]
\[
\boxed{
\lim_{K\to\infty}\frac1K
\sum_{k=k_0}^{k_0+K-1}
\left\{C_k+\frac d3\log X_k-dc_{\rm D}\log\log X_k\right\}
=h\mathcal M-c_0.
}
\tag{7.9}
\]
所有无穷和与均值的交换由绝对双和控制，不需要小频率分母估计。

本轮还证明 \(\mathcal E_\chi\) 确实非常数：既有绝对谱常数排除所有零点虚部都落在二幂谐波格上；一个非谐波频率在 \(f^2\) 中保留非零系数，而(7.7)不删除它。
因而沿全部实数 \(X\)、以及全部正整数 \(X\) 的中心化相关均不趋于常数。二幂子序列这里的确定结论是(7.9)的 Cesaro 均值，未另断言其逐点收敛或不收敛。

完整证明：diagonal/SAME_WINDOW_CENTERING_AND_DYADIC_SPECTRAL_MEAN.md。

## 八、已关闭的估计步骤与仍待证明的实际上界

本轮现在把以下问题分开定位：

| 对象或估计步骤 | 已取得结论 |
|---|---|
| 全部半素数与至少三素因子保留合数 | 两个完整源函数的主项、首个轮积修正与常数修正 |
| 全 pc 逐项正部预算 | 无条件线性下界 |
| 任意固定多个因子层之后的逐项正预算 | 仍含一个明确正子块 \(X/\log^{j-1}X\) |
| 任意固定有限对数阶中心化后的分组平方预算 | 两组各有 \(J_NX/\log^{2N+2}X\)，混合项支付其抵消 |
| 同一家族完整对角量 | 常数项、正 \(1/\log\log X\) 项和闭整数误差 |
| 同一移动家族跨窗累加 | 原累计整数能量、真实上端边缘与收敛源修正常数 |
| RH 下的中心化实际相关 | 非常数概周期轮廓及准确二幂 Cesaro 均值 |

真正剩余的是
\[
\boxed{
(C_k)_+=2^{o(k)}
\quad\text{对当前实际普通素数与保留合数}.
}
\tag{8.1}
\]
既有并已付清整数误差的判据仍为
\[
\mathrm{RH}
\iff(C_k)_+=2^{o(k)}
\iff\sup_k(C_k)_+<\infty
\iff C_k\le0\quad\text{最终}.
\]
其中 \(2^{o(k)}\) 按 \(\log(1+A_k)/k\to0\) 理解。

本轮获得多个实际、无条件、无界参数的合数块估计；尚未取得(8.1)。需要继续研究保留符号的跨层联合余量，而有限层或有限对数阶展开后的分开正预算已有明确的真实费用。
原负节点数量节省、实际帽混合亏缺与真实骨架锚点仍保持其开放状态。

## 九、固定有限证据、作者核查与最终复算状态

本轮无界定理由所列完整证明承担。有限程序核查新的代数、端点、矩与常数义务，使用如下固定输入：

| 分支 | 固定新输入及核验内容 |
|---|---|
| 完整半素数组 | \(R=17,n=69=3\cdot23\)，Ramanujan 和、真实除数和、互素区间和三路比较；熵积分、原核第一对数矩、外窗质量 |
| 固定素因子层 | \(R=161,n=5005=5\cdot7\cdot11\cdot13\)，真实内层互素删项、11个活跃子集及临界系数 |
| 联合余量 | 原核三个对数矩、生成函数、首阶形状与准确投影恒等式 |
| 同窗对角与谱观察 | 正窗质量和对数矩、Mellin 分子、辅助源 \(\Omega_x(3)-2\Omega_x(15)\) 的整数跨窗恒等式及真实边缘 |

半素数样例准确给
\[
L_{17}(69)=h_{17}^{(3)}-h_{17/3}^{(3)}=\frac{199}{240}.
\]
四素数样例准确给
\[
L_{161}(5005)=
\frac{9353385306835357}{3942339577656480}.
\]
若该样例错误删去全部内层互素条件，真实值减去删条件后所得值准确为
\[
\frac{5521}{3600}.
\]
这些有限样例核查真实互素义务，不用来认证渐近符号起点。

各分支首次执行及随后一次统一重放的实际费用分别记录。首次执行包括根半素数探针6次、联合余量保存生成6次、对角前置探针4次及对角保存生成4次符号定积分，共20次；一次统一重放再执行16次。因此，本轮实际符号定积分调用总数为36次。

固定因子层首次生成与统一重放各构造161个 Möbius 值和161个 totient 值，执行13041次公因数比较、161项 Ramanujan 和、11项真实除数和、11项子集和、6次试除分解及14项有理指数级数。对角保存生成器一次执行核查32次有理原核调用、16个辅助源平方观察和16项正窗分割；统一重放另计一次相同生成执行。

没有执行前驱主程序，没有新增原 \(G\) 查询、普通素数前缀筛、认证素数对数、Dickman 常数积分或零点查询。

作者核查按各自实际文件版本与范围记录。根半素数二项展开已接受一次作者检查，所发现的三处显示加号遗漏及平方源说明已修复并读回；联合余量的全阶、整数、投影及正系数证明也已有作者检查。其它作者检查以随包记录为准。
这些是作者团队核查，不作为正式独立 Review。

### 最终统一复算

统一入口已实际执行一次并通过：先验证10份冻结依赖文件，再执行根最小探针与三个新分支主程序。完整半素数组、固定素因子层、联合余量、同窗对角四份新证书均与保存版本逐字一致（BYTE_EXACT）。此次执行的16次符号定积分已计入上述36次总数，没有另行重跑旧主程序。

冻结依赖、各次执行费用与作者检查由完整包中的对应记录绑定。Scientific Source、Activity 与全局知识记录的实际发布及读回回执另列于完整包和最终回复，本科学报告不预先声明远程发布完成，也不以自身尚未产生的发布摘要作为依赖。

历史正式失败 NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED 保持其既有状态；本轮未申报新的 formal Result 或独立 Review。

## 十、科学来源与后续接点

本轮新证明文件：

1. FULL_SEMIPRIME_ENTROPY_AND_SIGNED_BLOCKS.md。
2. arithmetic/FIXED_FACTOR_CANCELLATION.md。
3. joint/ALL_ORDER_CENTERING_AND_JOINT_RESIDUAL.md。
4. diagonal/SAME_WINDOW_CENTERING_AND_DYADIC_SPECTRAL_MEAN.md。

直接冻结前驱为第20轮完整包，包括原核源分组、统一 \(h_y\) 尾、真实点态费用、正窗整数转移、Dickman 第二项及更早的绝对谱展开。各分支依赖清单保留准确文件和摘要。此前原累计能量系数与有限正性结果按其已有证据继续使用，本轮没有重跑旧主程序或延长有限正性上端。

一级公开输入：

- Daniel R. Johnston and Andrew Yang, *Some explicit estimates for the error term in the prime number theorem*, arXiv:2204.01980v2，Corollary1.2、Table1第一行及Corollary1.3。作者原文：
  <https://arxiv.org/pdf/2204.01980v2>。
- Pierre Dusart, *Estimates of Some Functions Over Primes without R.H.*, arXiv:1002.0442，Theorem5.2。固定素因子乘积和继续复用前驱已经核对的该输入：
  <https://arxiv.org/pdf/1002.0442>。
- Christian Axler 的作者论文 Theorem6及式(19)，给出实际素数和常数 \(E=-c_S\)，以及从 \(x\ge1757126630797\) 起适用的显式费用
  \(0.024334(1+2/\log x)/(2\log^2x)\)。本轮重新打开作者正文核对，数学输入仍沿用第19轮冻结证明和第20轮 Dickman 文件；未重新计算素数和或常数。作者原文：
  <https://math.colgate.edu/~integers/y34/y34.pdf>。

新的接点已经更具体：完整半素数组给出一个可精确扣除的熵背景，至少三素因子的总观察带来正的线性 pc 相关；固定层与固定对数阶的残余正费用均已明确。下一步需要把这些真实组的符号联合起来，控制原 \(Q_k\) 所对应的实际能量余量。
