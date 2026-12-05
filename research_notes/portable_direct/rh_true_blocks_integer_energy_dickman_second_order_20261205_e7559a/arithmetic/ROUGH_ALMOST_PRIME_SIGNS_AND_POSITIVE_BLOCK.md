# 保留粗糙合数的实际符号与普通素数混合正块

第20轮作者分支 exception_arithmetic，沿用 EM-DIRECT-E7559A 及既有 Activity。
科学前驱为冻结第19轮 Source d2fc8b90e253be1a6e9740e826b3bbb4d9fa4ac4。
只在本分支目录写入，不运行旧主程序，不修改冻结前驱。
原固定核、普通素数、完整整数/合数、真实端点与倒数权保持不变。

## 0. 本任务新的小预测

本轮先固定一项真实算术新预测，执行之后按独立结果判定。
不重复第18轮 R=7 的旧检查；原失败记录仍按其真实状态保留。

取 \(R=11,\ W=2,\ X=32\)，考虑真实源
\(n=165=3\cdot5\cdot11\) 与普通素数 \(p=167\)。
事前预测为
\[
h_{11}=113/30,\qquad
\lambda_3=-3,\quad \lambda_5=-5/2,\quad\lambda_{11}=-11/10,
\]
\[
\boxed{L_{11}(165)=-17/6,\qquad L_{11}(167)=113/30.}
\]
两个源均与 W 互素。

原核新预测为
\[
\Omega_{64}(165)=91/165,\quad
\Omega_{64}(167)=89/167,
\]
\[
\Omega_{56}(165)=59/165,\quad
\Omega_{56}(167)=57/167.
\]
所以在真实硬窗 [32,64] 的子区间 [56,64] 上，
\[
K_{32}(165,167)>
\frac8{64^2}\frac{59}{165}\frac{57}{167}
=\frac{1121}{4702720}.
\]
使用可直接证明的 \(\log167>5\)，这对保留源的真实异源贡献应满足
\[
2L_{11}(165)(h_{11}-\log167)K_{32}(165,167)
>\boxed{\frac{705109}{423244800}}>0.
\]

独立核对方案：从直接试除的 \(\mu,\varphi\) 和
\(c_q(n)=\sum_{d\mid(q,n)}d\mu(q/d)\) 计算 Ramanujan 有限和，
与事前系数预测比较；另从原两段核直接计算四个有理值及乘积。
试除核对167确为素数。该方案不使用上述期望值构造输出。
实际执行结果为 **PASS**。独立输出为：

| 量 | 独立输出 |
|---|---:|
| \(h_{11}\) | \(113/30\) |
| \(\lambda_3,\lambda_5,\lambda_{11}\) | \(-3,-5/2,-11/10\) |
| Ramanujan 和 \(L_{11}(165),L_{11}(167)\) | \(-17/6,113/30\) |
| 另一路直接除数和 \(L_{11}(165)\) | \(-17/6\) |
| 167 的直接试除素性 | true |
| 四项原核值 | \(91/165,89/167,59/165,57/167\) |
| \(K\) 的有理下界 | \(1121/4702720\) |
| 该真实异源正项的有理下界 | \(705109/423244800\) |

这里 \(\log167>5\) 不需要查询一个有限素数对数。事实上
\[
e<\sum_{j=0}^4\frac1{j!}+\frac1{100}
=\frac{65}{24}+\frac1{100}<\frac{11}4,
\qquad (11/4)^5<167.
\]
尾界使用从 \(1/5!\) 起各项比值不超过 \(1/6\)。
在 [56,64] 内两核都严格递增且 \(x^{-2}\ge64^{-2}\)，
故积分下界严格成立。

这次新检查只构造到11的直接试除/公因数有限表，并单独试除167；
计算四个原核有理值和两个有理下界。
没有运行旧主程序，没有完整源筛、有限素数对数评估、G 查询或零点查询。
PASS 只指这个预先固定样例，以下无界结论另由完整证明承担。

## 1. 要证明的实际相关及结论

沿用经典有限除数权
\[
h_R=\sum_{q\le R}\frac{\mu(q)^2}{\varphi(q)},\qquad
\lambda_d=\frac{\mu(d)d}{\varphi(d)}
\sum_{\substack{k\le R/d\\(k,d)=1}}\frac{\mu(k)^2}{\varphi(k)},
\qquad
L_R(n)=\sum_{\substack{d\mid n\\d\le R}}\lambda_d.
\tag{1.1}
\]
这与 \(L_R(n)=\sum_{q\le R}\mu(q)c_q(n)/\varphi(q)\) 相同；
本轮不把该经典权本身称为新结果。令
\[
c_R(n)=L_R(n)-\mathbf1_{\{n\ {\rm prime}\}}\log n,\qquad
F_{R,W}(x)=\sum_{\substack{n\ge1\\(n,W)=1}}c_R(n)\Omega_x(n).
\tag{1.2}
\]
本稿研究同一个 F 内普通素数与保留合数之间的真实异源项。
没有把被移除合数轮的既有负相关当成这些异源项的符号。

采用第19轮已冻结的正外窗
\[
\psi(t)=
\begin{cases}
1,&t\le1,\\
1-3(t-1)^2+2(t-1)^3,&1\le t\le2,\\
0,&t\ge2,
\end{cases}
\qquad
\chi(t)=\psi(t)-\psi(2t).
\tag{1.3}
\]
它非负，支撑为 [1/2,2]。定义真实正 Gram 核
\[
K_{\chi,X}(m,n)
=\int_{X/2}^{2X}\chi(x/X)
\frac{\Omega_x(m)\Omega_x(n)}{x^2}\,dx.
\tag{1.4}
\]
因此
\[
C_{\chi,{\rm good}}(X)
=2\sum_{\substack{m<n\\(mn,W)=1}}
c_R(m)c_R(n)K_{\chi,X}(m,n).
\tag{1.5}
\]
式 (1.5) 是有限和，因为原核保留其真实紧支撑。

以下固定
\[
R=\lfloor X^{2/3}\rfloor.
\tag{1.6}
\]
允许 W 随 X 移动，但每个窗口内保持不变。为覆盖第19轮的实际家族，
可取任意平方自由 W 满足
\[
2\le W\le X^w,\qquad 0\le w<1/3
\tag{1.7}
\]
并从全部参数条件成立的充分大 X 开始。特别包括
\[
W=\prod_{p\le(\log X)/60}p\le X^{1/12}.
\tag{1.8}
\]
定义三个具体真源集合：
\[
\mathcal P_X=\{p\ {\rm prime}:2X<p\le3X\},
\tag{1.9}
\]
\[
\mathcal S_{2,X}
=\{p_1p_2:\ p_1<p_2\ {\rm primes},\
(3/2)X^{1/2}<p_i\le(8/5)X^{1/2}\},
\tag{1.10}
\]
\[
\mathcal S_{3,X}
=\{p_1p_2p_3:\ p_1<p_2<p_3\ {\rm primes},\
(4/3)X^{1/3}<p_i\le(7/5)X^{1/3}\}.
\tag{1.11}
\]
所有这些源最终都与 W 互素；下文给出证明。
两块真正的普通素数—合数混合项是
\[
\mathcal M_{j,\chi}(X)
=2\sum_{p\in\mathcal P_X}\sum_{n\in\mathcal S_{j,X}}
c_R(p)L_R(n)K_{\chi,X}(p,n),\qquad j=2,3.
\tag{1.12}
\]
它们是 (1.5) 的互不重合实际子和。系数2来自平方展开的两个方向；
不要求这里的 p 与 n 按数值大小排序。

**定理1.1。** 设
\[
\mathcal K_\chi(s,t)
=\int_{1/2}^2\chi(u)
\frac{\Omega_u(s)\Omega_u(t)}{u^2}\,du,
\tag{1.13}
\]
\[
(a_2,b_2)=(3/2,8/5),\qquad
(a_3,b_3)=(4/3,7/5),
\]
\[
I_j^\chi
=\int_2^3\int_{[a_j,b_j]^j}
\mathcal K_\chi(s,u_1\cdots u_j)
\,du_1\cdots du_j\,ds.
\tag{1.14}
\]
则 \(I_2^\chi,I_3^\chi\) 为与 X、W 无关的固定正数，且无条件有
\[
\boxed{
\mathcal M_{2,\chi}(X)
=-\frac49I_2^\chi\frac X{\log X}
+O\!\left(\frac X{\log^2X}\right),}
\tag{1.15}
\]
\[
\boxed{
\mathcal M_{3,\chi}(X)
=I_3^\chi\frac X{\log^2X}
+O\!\left(\frac X{\log^3X}\right).}
\tag{1.16}
\]
误差对所有符合 (1.7) 的 W 一致，因为这些所选真源最终不受轮筛影响。
此外有无需数值积分的明确下界
\[
I_2^\chi\ge\frac1{7200},\qquad
I_3^\chi\ge\frac1{243000},
\tag{1.17}
\]
故
\[
\liminf_{X\to\infty}\frac{\log X}{X}
(-\mathcal M_{2,\chi}(X))\ge\frac1{16200},
\quad
\liminf_{X\to\infty}\frac{\log^2X}{X}
\mathcal M_{3,\chi}(X)\ge\frac1{243000}.
\tag{1.18}
\]

所选半素数和三素数的除数权主符号相反。这是普通素数—保留合数混合项
内部的真实正负切换，不是关于整个 \(C_{\chi,{\rm good}}\) 符号的结论。
普通素数—普通素数块本来就有大量正项；本稿没有把这一旧事实冒称为新发现。
本轮新增的是：即使先按“普通素数—合数”分组，该组内部也不能
一概使用非正性，并且一个明确正子块有 \(X/\log^2X\) 的真实量级。
第6.2节进一步保留完整源的抵消，证明整个普通素数—保留合数混合块
最终为负，准确首项为
\(-2(\log2)^2X/3\)。这与局部三素数正块并不矛盾。

## 2. 除数首项的自包含一致证明

为了控制随 X 移动的因子，不只在固定整数上使用 \(h_t=\log t+O(1)\)。
以下给出对所有实数 \(t\ge1\) 的统一式。

定义乘法函数 g：
\[
g(p)=\frac1{p(p-1)},\qquad
g(p^2)=-\frac1{p(p-1)},\qquad
g(p^j)=0\quad(j\ge3).
\tag{2.1}
\]
逐素数幂相乘准确得到
\[
\frac{\mu(n)^2}{\varphi(n)}
=\sum_{d\mid n}\frac{g(d)}{n/d},
\qquad
h_t=\sum_{d\le t}g(d)H_{\lfloor t/d\rfloor}.
\tag{2.2}
\]
这里 H 是普通调和和。局部恒等式是
\[
\left(1+\frac z{p-1}\right)\left(1-\frac zp\right)
=1+\frac z{p(p-1)}-\frac{z^2}{p(p-1)}.
\]
绝对矩
\[
A=\sum_d|g(d)|d^{1/4}
=\prod_p\left(1+\frac{p^{1/4}+p^{1/2}}{p(p-1)}\right)<\infty
\tag{2.3}
\]
收敛，因为局部增量 \(O(p^{-3/2})\) 的和收敛。
由绝对收敛可逐因子微分或逐素数分离，得到
\[
\sum_dg(d)=1,\qquad
\sum_dg(d)\log d
=-\sum_p\frac{\log p}{p(p-1)}.
\tag{2.4}
\]
记
\[
c_h=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\tag{2.5}
\]
使用 \(H_{\lfloor y\rfloor}=\log y+\gamma_E+O(2/y)\)，
有限项误差不超过 \(2A t^{-1/4}\)。
完成无限和的尾项不超过
\[
\sum_{d>t}|g(d)|\{\log(d/t)+1\}
\le (1+4/e)A t^{-1/4},
\]
其中 \(\sup_{v\ge1}v^{-1/4}\log v=4/e\)。
于是得到可直接使用的统一界
\[
\boxed{|h_t-\log t-c_h|<5A\,t^{-1/4}\quad(t\ge1).}
\tag{2.6}
\]
这里 A、\(c_h\) 都是明确定义的绝对收敛常数。
本稿不为无界定理另行数值化它们，也不由此冒称已认证某个有限最终符号起点。

## 3. 真实平衡合数的准确截断与符号

**引理3.1。** 若 \(n=p_1\cdots p_j\)，因子为互异素数且
\[
p_i\le R,\qquad p_i^2>R,\qquad p_ip_\ell>R\quad(i\ne\ell),
\tag{3.1}
\]
则准确有
\[
\boxed{
L_R(n)=h_R-\sum_{i=1}^j\frac{p_i}{p_i-1}h_{R/p_i}.}
\tag{3.2}
\]

证明：n 的不超过 R 的除数只有1与各单个 \(p_i\)。
而 \(p_i^2>R\) 给 \(R/p_i<p_i\)，因此 (1.1) 定义
\(\lambda_{p_i}\) 中的互素限制自动满足，遂有
\[
\lambda_{p_i}=-\frac{p_i}{p_i-1}h_{R/p_i}.
\]
无近似、无截断遗漏。证毕。

对 \(\mathcal S_{2,X}\)，每个因子为 \(\asymp X^{1/2}\)，
单因子最终小于 R，任何两因子积都大于 R，且各因子的平方都大于 R。
对 \(\mathcal S_{3,X}\)，每个因子为 \(\asymp X^{1/3}\)，并且
\[
p_ip_\ell>(16/9)X^{2/3}>R,\qquad p_i^2>R.
\]
故 (3.2) 对两类真合数都准确成立。
与此同时
\[
\mathcal S_{2,X}\subset((9/4)X,(64/25)X],\qquad
\mathcal S_{3,X}\subset((64/27)X,(343/125)X],
\tag{3.3}
\]
两者都落在 (2X,3X) 内。所有因子最终大于 \(X^w\ge W\)
（固定 \(w<1/3\)），所以都与 W 互素；\(\mathcal P_X\) 亦然。

由 (2.6)，且 \(R/p_i\to\infty\) 一致，(3.2) 给
\[
L_R(n)
=\log n-(j-1)\log R-(j-1)c_h+o(1).
\tag{3.4}
\]
前置因子 \(p_i/(p_i-1)\) 的总误差为
\(O(\log X/\min_i p_i)=o(1)\)。
在半素数类中 (2.6) 的误差为 \(O(X^{-1/24})\)，
在三素数类中为 \(O(X^{-1/12})\)，所以这里确为一致 o(1)。
由于 \(\log R=(2/3)\log X+o(1)\)，准确主符号是
\[
\boxed{
L_R(n)=\frac13\log X+O(1)>0
\quad(n\in\mathcal S_{2,X}),}
\tag{3.5}
\]
\[
\boxed{
L_R(n)=-\frac13\log X+O(1)<0
\quad(n\in\mathcal S_{3,X}),}
\tag{3.6}
\]
其中严格符号对全部充分大的 X 一致成立。
普通素数 \(p\in\mathcal P_X\) 均大于 R，因此
\[
\boxed{
c_R(p)=h_R-\log p=-\frac13\log X+O(1)<0.}
\tag{3.7}
\]
这证明 (1.12) 的半素数项最终逐项为负、三素数项最终逐项为正。
此处没有假设 Möbius 符号随机，也没有用任何 RH 条件输入。

## 4. 真实原核的正下界与缩放

若 \(m,n\in[2X,3X]\)，在
\[
5X/4\le x\le3X/2
\]
上分别考虑 \(m\le2x\) 与 \(m>2x\)，原核直接给
\[
\Omega_x(m)\ge1/2,\qquad \Omega_x(n)\ge1/2.
\]
同时 \(\chi(x/X)\ge1/2\)。
保留原端点和原来的 \(x^{-2}\) 观察权，得到
\[
\boxed{
K_{\chi,X}(m,n)\ge
\frac{X}{4}\cdot\frac12\cdot\frac14\cdot\frac4{9X^2}
=\frac1{72X}.}
\tag{4.1}
\]
未加外权的硬窗核
\[
K_X(m,n)=\int_X^{2X}\frac{\Omega_x(m)\Omega_x(n)}{x^2}\,dx
\]
同样满足 \(K_X(m,n)\ge1/(36X)\)。

原核的齐次关系准确给
\[
K_{\chi,X}(Xs,Xt)=X^{-1}\mathcal K_\chi(s,t).
\tag{4.2}
\]
在 (1.14) 的所有积分变量中，s 和 \(u_1\cdots u_j\) 都属于 [2,3]。
\(\mathcal K_\chi\) 在这个紧矩形上连续、非负且有界，
并在每个变量上有统一 Lipschitz 界：
原 \(\Omega_u(s)\) 在每个线段内部的 s 导数有统一界，
在真实断点处函数连续，积分后此性质仍成立。
与有限乘积 \(u_1\cdots u_j\) 复合也保留统一 Lipschitz 界。
此外 \(0\le\mathcal K_\chi\le3/2\)。

因此 (4.1) 和积分矩形的体积直接给
\[
I_2^\chi\ge(1/72)(1/10)^2=1/7200,\qquad
I_3^\chi\ge(1/72)(1/15)^3=1/243000.
\tag{4.3}
\]
这些是解析有理下界；没有把数值积分估计冒充认证值。

## 5. 独立乘积素数和：不要求素数二点猜想

本节唯一外部渐近输入是普通素数的 \(\vartheta(t)\) 界。
前驱已核的 Dusart 作者论文
[Estimates of Some Functions Over Primes without R.H.](https://arxiv.org/pdf/1002.0442)
第4页 Theorem 5.2 给
\[
|\vartheta(t)-t|<0.2\,t/\log^2t
\quad(t>3594641).
\tag{5.1}
\]
本轮重新打开作者原文核对了这个严格阈值。
这里只使用其随 \(t\to\infty\) 的推论，不额外调用零点或素数计算。

若固定 \(0<a<b\)，则在 \(a\le v\le b\) 上一致有
\[
\frac{\log Y}{Y}\#\{p:aY<p\le vY\}
=(v-a)+O(1/\log Y).
\tag{5.2}
\]
例如先对区间应用 (5.1)，再在每项
\(\log p=\log Y+\log(p/Y)\) 中用 \(\log(p/Y)=O_{a,b}(1)\)，
即可得 (5.2)。这也可由部分求和得到。

令
\[
d\nu_{Y,[a,b]}(v)
=\frac{\log Y}{Y}\sum_{aY<p\le bY}\delta_{p/Y}(dv).
\]
对任何在 [a,b] 上一致有界、总变差一致有界的函数 f，
Stieltjes 分部积分与 (5.2) 给
\[
\int f\,d\nu_{Y,[a,b]}=\int_a^b f(v)\,dv+O_f(1/\log Y).
\tag{5.3}
\]
各紧区间固定，测度总质量一致有界。
逐个变量使用 (5.3)，可将固定多个这样的独立素数和
替换为 Lebesgue 乘积积分，误差为 \(O(1/\log X)\)。
这里的“独立”只指每个变量独立遍历一个固定比例区间；
不主张任何概率独立性，也没有附加 \(p'-p=h\) 一类未证二点约束。

先允许 \(\mathcal S_{j,X}\) 的 j 个素因子有序且可重复。
取 \(Y=X^{1/j}\)，由 (4.2)、(5.3) 得
\[
\sum_{p\in\mathcal P_X}
\sum_{\substack{a_jY<p_1,\ldots,p_j\le b_jY\\p_i\ {\rm prime}}}
K_{\chi,X}(p,p_1\cdots p_j)
=\frac{j^jX}{\log^{j+1}X}
\left(I_j^\chi+O(1/\log X)\right).
\tag{5.4}
\]
每个素因子变量的密度尺度是 \(Y/\log Y=jY/\log X\)，
普通素数源 p 的尺度是 \(X/\log X\)，而 K 带来 \(1/X\)；
这三项共同给出 (5.4) 的 \(j^j\) 与 X 次数。

若因子区间有 \(N_j\) 个素数，则有重复因子的有序 j 元组为
\(O_j(N_j^{j-1})\)，全部有序元组为 \(N_j^j\)；
相对费用 \(O(1/N_j)=O(\log X/X^{1/j})=o(1/\log X)\)。
K 的统一界保证删除这些碰撞元组的费用进入 (5.4) 的误差。
每个互异因子乘积恰对应 \(j!\) 个有序元组，且不同无序元组
给不同整数 n（唯一分解）。因此真源和满足
\[
\sum_{p\in\mathcal P_X}\sum_{n\in\mathcal S_{j,X}}
K_{\chi,X}(p,n)
=\frac{j^j}{j!}\frac X{\log^{j+1}X}
\left(I_j^\chi+O(1/\log X)\right).
\tag{5.5}
\]
这里没有将重复的同一个整数当成多个源。

同一计数也给
\[
|\mathcal P_X|\sim X/\log X,\quad
|\mathcal S_{2,X}|\sim\frac X{50\log^2X},\quad
|\mathcal S_{3,X}|\sim\frac X{750\log^3X}.
\tag{5.6}
\]
两个素因子区间和三个素因子区间的单个素数数目均有首项
\((1/5)X^{1/j}/\log X\)，但无序因子的阶乘不同。

最后由 (3.5)–(3.7)，在全部所选源上一致有
\[
c_R(p)L_R(n)
=
\begin{cases}
-(1/9)\log^2X+O(\log X),&j=2,\\
+(1/9)\log^2X+O(\log X),&j=3.
\end{cases}
\tag{5.7}
\]
将 (5.7) 代入 (1.12) 与 (5.5)，主系数分别是
\[
-\frac{2\cdot2^2}{9\cdot2!}=-\frac49,\qquad
+\frac{2\cdot3^3}{9\cdot3!}=1.
\]
余项分别为 \(O(X/\log^2X)\)、\(O(X/\log^3X)\)，
即得定理1.1。严格符号的最终起点存在，但本稿未将其数值化。

## 6. 对真正剩余目标的准确意义

定义整个普通素数—保留合数混合块的逐项正部预算
\[
\mathcal P_{{\rm pc},+}(X)
=2\sum_{\substack{p\ {\rm prime},\ n\ {\rm composite}\\(pn,W)=1}}
\{c_R(p)L_R(n)\}_+\,K_{\chi,X}(p,n).
\tag{6.1}
\]
所有和都只含核的活跃源。由三素数块的逐项严格正性，
\[
\boxed{\mathcal P_{{\rm pc},+}(X)
\ge\mathcal M_{3,\chi}(X)
=I_3^\chi\frac X{\log^2X}
+O(X/\log^3X).}
\tag{6.2}
\]
所以 (6.1) 本身不可能满足 \(X^{o(1)}\) 上界。
更一般地，若一个上界方法将 \(\mathcal P_X\times\mathcal S_{3,X}\)
先作为单独一块取正部，则该方法的正预算至少含有这个真实量级。
这否定的只是这种把该块先隔离取正部的估计步骤。

相反，半素数块已获得真正的无条件负上界：
对全部充分大的 X，
\[
\mathcal M_{2,\chi}(X)<-\frac{X}{32400\log X}.
\tag{6.3}
\]
例如 (1.18) 也给充分大时
\[
\mathcal M_{3,\chi}(X)>\frac{X}{486000\log^2X}.
\tag{6.4}
\]
这两项是同一实际 \(C_{\chi,{\rm good}}\) 的可分离、可检验真源子和。
它们的量级不同，不能由它们直接决定余下全部子和或总和的符号。

特别地，本稿没有证明 \((C_{\chi,{\rm good}})_+=X^{o(1)}\)，
也没有证明其失败。第19轮最终相关判据仍是开放的真实算术上界。
本轮结果要求后续估计在“普通素数—合数”内部保留更细的符号抵消，
而不是将全部保留合数的权当成非负，或将全部 prime–composite 异源项
当成有利的负预算。

上述两块定理完全使用原 \(\Omega\) 与真实有限除数权，
没有引入模拟素数、概率模型、删去未支付的源或修改真实端点。
R19 的外窗只用于固定正权；硬窗版本也成立：
将 \(\mathcal K_\chi\) 换为
\(\mathcal K_{\rm hard}(s,t)=\int_1^2\Omega_u(s)\Omega_u(t)du/u^2\)，
同样有 (1.15)、(1.16)，且 (1.18) 的两个安全下界分别变为
\(1/8100,\ 1/121500\)。
这只是所选实际相关块的硬窗定理，没有扩大 R19 硬窗混合误差的参数区间。

### 6.1 同一实际子块的闭整数正窗版本

取整数 X，仍在该窗口内固定 R、W 和三个源集合，记
\[
U_{\mathcal P}(x)=\sum_{p\in\mathcal P_X}c_R(p)\Omega_x(p),
\qquad
V_j(x)=\sum_{n\in\mathcal S_{j,X}}L_R(n)\Omega_x(n).
\]
真正的闭整数混合子块是
\[
\mathcal M_{j,\chi}^{\mathbb Z}(X)
=2\sum_{s\in\mathbb Z\cap[X/2,2X]}
\chi(s/X)\frac{U_{\mathcal P}(s)V_j(s)}{s^2}.
\tag{6.5}
\]
这不是把连续对象改名；它直接使用原核在全部闭整数位置的真实值。
第20轮已冻结
sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md 的式(1.5)
给任意两个有限实际源组的双线性误差。因此令
\[
A_{\mathcal P}=\sum_{p\in\mathcal P_X}|c_R(p)|,\qquad
A_j=\sum_{n\in\mathcal S_{j,X}}|L_R(n)|,
\]
可准确支付
\[
\boxed{
|\mathcal M_{j,\chi}^{\mathbb Z}(X)-\mathcal M_{j,\chi}(X)|
\le\frac{73A_{\mathcal P}A_j}{2X^3}.}
\tag{6.6}
\]
第3、5节分别给
\[
A_{\mathcal P}=O(X),\quad
A_2=O(X/\log X),\quad
A_3=O(X/\log^2X).
\]
所以 (6.6) 的费用依次为
\[
O\!\left(\frac1{X\log X}\right),\qquad
O\!\left(\frac1{X\log^2X}\right).
\tag{6.7}
\]
它们远小于 (1.15)–(1.16) 的余项。
于是定理1.1的两条渐近、明确下界和第6节的实际混合正部障碍，
全部保留为闭整数正窗结论，特别适用于原先固定的 \(X=2^k\) 家族。
两端的外权为零，有限闭端仍按定义完整列入；分数源折点的费用
由所引用的双线性定理承担，没有漏掉未观察区间。
本追加没有比较不同窗口的移动 F，也没有新增数值执行。

### 6.2 完整普通素数—保留合数块的无条件负首项

本节固定第19轮实际家族
\[
R=\lfloor X^{2/3}\rfloor,\qquad
W=\prod_{p\le(\log X)/60}p\le X^{1/12}.
\tag{6.8}
\]
在 \(x\in[X/2,2X]\) 内，所有活跃普通素数最终都大于 R、W。
把真正的 F 按素数与合数完整分开：
\[
\begin{split}
\mathcal P(x)&=\sum_{p\ {\rm prime}}
(h_R-\log p)\Omega_x(p),\\
\mathcal A(x)&=\sum_{\substack{n\ {\rm composite}\\(n,W)=1}}
L_R(n)\Omega_x(n),\qquad F=\mathcal P+\mathcal A.
\end{split}
\tag{6.9}
\]
整数1在这个外窗的原核支撑之外，因此 (6.9) 没有漏掉其它整数源。
这里 \(\mathcal P,\mathcal A\) 是完整源组，不是第1节的局部子集。

令
\[
P_1(x)=\sum_p\Omega_x(p)\log p,\qquad
P_0(x)=\sum_p\Omega_x(p).
\]
对原核作一次 Stieltjes 分部积分，使用 (5.1)，得到在该外窗一致的
\[
P_1(x)=2x\log2+O(x/\log^2X).
\tag{6.10}
\]
这也是冻结前驱已证明的普通素数主质量。
因原核非负且活跃素数属于 [x,4x]，
\[
\frac{P_1(x)}{\log(4x)}\le P_0(x)\le\frac{P_1(x)}{\log x}.
\]
故
\[
P_0(x)=\frac{2x\log2}{\log x}+O(x/\log^2X).
\tag{6.11}
\]
由 (2.6) 与 \(\log x=\log X+O(1)\)，全普通素数组遂满足
\[
\boxed{\frac{\mathcal P(x)}x
=-\frac23\log2+O(1/\log X).}
\tag{6.12}
\]

另一方面，完整整数背景支付与 (6.10) 给
\(G(x)/x=O(1/\log^2X)\)。
使用同轮 HARD_WINDOWS_AND_CUMULATIVE_ONE_SIDED_ENERGY.md
式(18)–(19) 的真实点态界
\[
|B(x)|<4R^2W^2/x,\quad
|\Delta(x)|<5R^2/(4x),\quad
|F(x)-G(x)|<5R^2W^2/x,
\]
可在整个外窗一致支付
\[
\frac{|F(x)-G(x)|}{x}
<20\,\frac{R^2W^2}{X^2}=O(X^{-1/2}).
\tag{6.13}
\]
这里的点态界由准确 Bernoulli 背景式给出，并不只在硬窗积分中成立；
本节没有把硬窗的零边界或混合积分范围迁移到正窗。
因此
\[
\boxed{
\frac{F(x)}x=O(1/\log^2X),\qquad
\frac{\mathcal A(x)}x
=\frac23\log2+O(1/\log X).}
\tag{6.14}
\]
特别地，完整素数组观察最终为负、完整保留合数组观察最终为正，
两者在整个外窗上一致。这不要求每一个合数系数非负；
第3节已经给出真实反例类。

正外窗的普通质量准确为
\[
\int_{1/2}^2\chi(u)\,du
=\frac12\int_0^\infty\psi(u)\,du
=\frac12(1+1/2)=\frac34.
\tag{6.15}
\]
记 \(q=(\log2)^2/3\)。由 (6.12)，
\[
E_{\mathcal P}:=\|\mathcal P\|_{\chi,X}^2
=qX+O(X/\log X).
\tag{6.16}
\]
而 (6.12)、(6.14) 给
\[
\langle\mathcal P,F\rangle_{\chi,X}=O(X/\log^2X),
\qquad
\|F\|_{\chi,X}^2=O(X/\log^4X).
\tag{6.17}
\]
故整个真实普通素数—保留合数混合块满足
\[
\begin{split}
\mathcal C_{\rm pc,\chi}
&:=2\langle\mathcal P,\mathcal A\rangle_{\chi,X}\\
&=-2E_{\mathcal P}+2\langle\mathcal P,F\rangle_{\chi,X},
\end{split}
\]
从而取得无条件上、下渐近：
\[
\boxed{
\mathcal C_{\rm pc,\chi}(X)
=-\frac{2(\log2)^2}{3}X+O(X/\log X)<0
\quad\text{最终}.}
\tag{6.18}
\]
这是一整个真正异源相关块的最终负性，不只是一个 RH 等价目标的改写。
更精确的准确关系还保留了
\(\mathcal C_{\rm pc,\chi}+2E_{\mathcal P}=O(X/\log^2X)\)。
同时
\[
E_{\mathcal A}=E_{\mathcal P}+O(X/\log^2X)
=qX+O(X/\log X).
\tag{6.19}
\]

同权真实对角分解为
\(D_{\rm good}=D_{\mathcal P}+D_{\mathcal A}\)；
两项非负且由第19轮已证对角式都不超过 \(O(\log X)\)。
因而完整非对角的三组实际首项是

| 真源非对角组 | 已证首项与误差 |
|---|---|
| 普通素数—普通素数 | \(C_{\rm pp,\chi}=qX+O(X/\log X)\) |
| 普通素数—保留合数 | \(\mathcal C_{\rm pc,\chi}=-2qX+O(X/\log X)\) |
| 保留合数—保留合数 | \(C_{\rm cc,\chi}=qX+O(X/\log X)\) |

三组相加准确等于 \(C_{\chi,{\rm good}}\)，X 级首项相消。
三素数正块 (1.16) 只是中间那一负总块的一个正子和，
所以总负性与局部正性完全兼容。
这种完整分组保留了第6节逐项正部所丢失的真实抵消。
现有剩余误差仍是 \(X\) 除以对数幂的尺度；
即使使用 (6.17) 的完整能量上界，也远未达到第19轮需要的次多项式界。
本节不把首项抵消当成已证明 RH。

**闭整数版本。** 对 (6.9) 的两个完整实际源组，冻结前驱真实平方均值给
\[
S_{\mathcal P}:=\sum_n|a_n^{\mathcal P}|^2=O(X\log X),
\qquad
S_{\mathcal A}:=\sum_n|a_n^{\mathcal A}|^2=O(X\log X)
\]
（只计活跃支撑 [X/2,8X]）。
第一个式子也可直接由普通素数个数与 \(h_R-\log p=O(\log X)\) 得出；
第二个式子由先保留完整 \(L_R(n)^2\) 再删去非负项得到。
有限支撑包含 \(O(X)\) 个整数，因此
\(A_{\mathcal P},A_{\mathcal A}=O(X\sqrt{\log X})\) 足够使用同轮
正窗双线性离散定理。三个能量/混合项各自的连续—闭整数差均为
\[
O(\log X/X).
\tag{6.20}
\]
对角差更小，故 (6.16)、(6.18)、(6.19) 与三组非对角首项
均保留为真正的闭整数正窗结论，沿整数 X（特别是 \(X=2^k\)）成立。
本段不新增数值执行，也不把不同窗口的移动源组当成同一个函数。

## 7. 输入、成本和核查范围

冻结定义依赖：

- 第18轮 arithmetic/JOINT_WHEEL_FREQUENCIES.md：经典权与真实轮分解。
- 第19轮 arithmetic/POSITIVE_WINDOWS_AND_SECOND_PRIMITIVE.md：
  仅复用正外窗定义及原源解释；本稿主分块渐近不依赖该稿的
  二次积分常数或其能量误差上界。
- 第19轮 arithmetic/POSITIVE_WINDOW_CORRELATION_CRITERION.md：
  用于解释当前真正剩余目标，未把等价性当成该目标已证。
- Dusart 作者原文 Theorem 5.2：只使用 (5.1) 的实际普通素数渐近推论。
- 同轮 sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md 式(1.5)：
  用于第6.1–6.2节的真实闭整数双线性费用，文件 SHA256 为
  a88da3dc6f5fdd3d8f30484efeea7c3829d991e183b74221b924f5be733607c6。
- 同轮 HARD_WINDOWS_AND_CUMULATIVE_ONE_SIDED_ENERGY.md 式(18)–(19)：
  只用于第6.2节在真实扩展窗口上的点态背景费用；
  第6.2节的闭整数转移还复用 sampling 稿的真实平方均值支付。

新增有限证据只有第0节的一个预先固定新样例。
正文的积分常数用解析有理下界支付，没有新增积分数值实验。
无旧套件重跑、无新的完整素数前缀、无有限高度零点输入、无远程发布。
本文件是作者研究证明；作者交叉核查的实际范围另在收到核查后记录，
不将它称为 Formal Review。

同一样例的保存复算入口为 certify_rough_source_blocks.py；
它只重建 R=11 的直接试除/公因数表，核对第0节已声明值，
并检查 (1.17)–(1.18) 的有理几何常数。不扩展新源实例。
首个临时执行的 PASS 与保存入口的追加复算分别记入本分支验证记录；
统一重放以根目录的实际重放记录为准。
