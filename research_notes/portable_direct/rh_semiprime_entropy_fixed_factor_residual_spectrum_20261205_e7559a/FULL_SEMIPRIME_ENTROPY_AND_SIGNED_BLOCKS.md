# 完整半素数组的熵系数与三组真实相关

日期：2026-12-05。作者：root / EM-DIRECT-E7559A，TASK_RESEARCH。
固定前驱：Source 97615c4bf1bcb59e2fd971c5eac726e1f0537b0c。

## 1. 对象、窗口与结论

保留第20轮的原核、全部整数与合数背景、普通素数、真实端点及倒数权。
固定
\[
X=2^k,\quad L=\log X,\quad r=2/3,\quad R=\lfloor X^r\rfloor,
\quad z=L/60,\quad W=\prod_{p\le z}p,\quad s=\log2.
\]
所有渐近式指 \(X\to\infty\)，一个窗口内的 \(R,W\) 固定。
沿用原非负外窗 \(\chi(t)=\psi(t)-\psi(2t)\)，支撑 \([1/2,2]\)，
\(\int\chi(t)dt=3/4\)。
令 \(\nu(n)\) 为含重数的素因子个数，而不是核符号 \(\Omega\)。
\[
A_2(x)=\sum_{\substack{\nu(n)=2\\(n,W)=1}}L_R(n)\Omega_x(n),\qquad
A_{\ge3}(x)=\sum_{\substack{\nu(n)\ge3\\(n,W)=1}}L_R(n)\Omega_x(n).
\tag{1.1}
\]
因此保留合数源准确分为 \(A=A_2+A_{\ge3}\)，平方素数计入 \(A_2\)。
普通素数源 \(P\) 及全部保留源仍满足 \(F=P+A_2+A_{\ge3}\)。
不将已移除的轮合数源 \(B\) 混入这三个分组。

定义
\[
\mathfrak h=-r\log r-(1-r)\log(1-r)=\log3-\tfrac23\log2.
\tag{1.2}
\]
本轮证明，均匀于 \(x=Xt,\ 1/2\le t\le2\)，
\[
\boxed{A_2(x)/x=2s\mathfrak h+O(\log L/L),}
\qquad
\boxed{A_{\ge3}(x)/x=2s(1/3-\mathfrak h)+O(\log L/L).}
\tag{1.3}
\]
所以完整半素数组最终为正，全部至少三素因子保留合数组最终为负。
这里是两个真实加权源函数的结论，各源标签和系数仍保留。

相应真实混合块有
\[
\boxed{
2\langle P,A_2\rangle_\chi
=-2s^2\mathfrak h\,X+O(X\log L/L),}
\tag{1.4}
\]
\[
\boxed{
2\langle P,A_{\ge3}\rangle_\chi
=2s^2(\mathfrak h-1/3)X+O(X\log L/L)>0
\quad\hbox{最终}.}
\tag{1.5}
\]
完整普通素数—保留合数混合块仍为 \(-2s^2X/3+O(X/L)\)。
下面还保留半素数组的首个轮积修正及常数修正。

## 2. 已核算术输入

第20轮 arithmetic/ROUGH_ALMOST_PRIME_SIGNS_AND_POSITIVE_BLOCK.md
§3给出
\[
h_y=\sum_{n\le y}\mu(n)^2/\varphi(n)
=\log y+c_S+O(y^{-1/4})\quad(y\ge1),\qquad
c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)}.
\tag{2.1}
\]
同轮 diagonal/DICKMAN_SECOND_ORDER_AND_TRUE_SOURCE_CONSTANTS.md §3
沿用并明确核对第19轮 Axler 输入：
\[
\mathcal P(v)=\sum_{p\le e^v}\frac{\log p}{p}
=v-c_S+\epsilon(v),\qquad \epsilon(v)=O(v^{-2})
\quad(v\to\infty).
\tag{2.2}
\]
第19轮已付的具体界是 \(|\epsilon(v)|<13/(1000v^2)\) 对 \(v\ge30\)。
这是实际普通素数和，不是随机素数模型。

本轮重新打开 Johnston--Yang 的作者论文 arXiv:2204.01980v2，
Corollary1.2与Table1第一行，以及Corollary1.3。它们给
\[
|\vartheta(y)-y|\le9.40y(\log y)^{1.515}
e^{-0.8274\sqrt{\log y}},
\quad
|\pi(y)-\operatorname{li}(y)|
\le9.59y(\log y)^{0.515}e^{-0.8274\sqrt{\log y}}
\quad(y\ge2).
\tag{2.3}
\]
因此在 \(y\ge cX^{1/2}\)、固定 \(c>0\) 的区间，
对本证明的有界变差权作部分求和时，误差小于任意固定
\(X/(\log X)^m\) 尺度。这里的调用只需单素数变量的部分求和，
没有固定素数差或未证二点相关输入。

## 3. 小素因子的准确保留

记
\[
h_y^{(p)}=\sum_{\substack{k\le y\\p\nmid k}}\mu(k)^2/\varphi(k).
\]
对任意素数 \(p\) 有准确正项分解
\[
h_y=h_y^{(p)}+\frac1{p-1}h_{y/p}^{(p)}.
\tag{3.1}
\]
若 \(n=pq,\ p<q,\ q>R,\ p\le R<n\)，其源权准确为
\[
\begin{aligned}
L_R(pq)
&=h_R-\frac p{p-1}h_{R/p}^{(p)}\\
&=h_R^{(p)}-h_{R/p}^{(p)}
=\sum_{\substack{R/p<k\le R\\p\nmid k}}
\frac{\mu(k)^2}{\varphi(k)}\ge0.
\end{aligned}
\tag{3.2}
\]
这个恒等式正是小素因子端的必要控制；不用 \(O(\log X)\) 代替它。
由(2.1)，\(h_R-h_{R/p}=\log p+O((R/p)^{-1/4})\)。
从该区间移除 \(p\) 的倍数所扣质量为
\[
\frac1{p-1}\{h_{R/p}^{(p)}-h_{R/p^2}^{(p)}\}
\le \frac{h_{R/p}-h_{R/p^2}}{p-1}
\ll\frac{\log p+1}{p}.
\tag{3.3}
\]
当 \(R/p^2<1\) 时，右边改由 \(h_{R/p}\ll\log p+1\) 得到，
故同一最终界有效。于是
\[
\boxed{
L_R(pq)=\log p+
O\!\left(\frac{\log p+1}{p}+(R/p)^{-1/4}\right)
\quad(q>R).}
\tag{3.4}
\]
此处内层互素条件已付；对 \(p^2\le R\) 也成立。

若 \(p<q\le R<pq\)，则只剩除数 \(1,p,q\)，有
\[
L_R(pq)=h_R-\frac p{p-1}h_{R/p}^{(p)}
-\frac q{q-1}h_{R/q}^{(q)}.
\tag{3.5}
\]
对素数 \(\ell\)、\(y\ge1\)，由(3.1)直接得
\[
\left|\frac{\ell}{\ell-1}h_y^{(\ell)}-h_y\right|
\ll\frac{\log(2y)}{\ell}.
\]
故当 \(aX\le pq\le bX\)、固定 \(0<a<b<\infty\) 时，
\[
\boxed{
L_R(pq)=\log(pq/R)-c_S+
O\!\left(
(R/q)^{-1/4}+(R/p)^{-1/4}+R^{-1/4}+
\frac Lp+\frac Lq
\right).}
\tag{3.6}
\]
在此区域 \(p\ge aX/R\gg X^{1/3}\)；
\((R/q)^{-1/4}\) 在 \(q\) 接近 \(R\) 时可为常数量级，
第4节对其全和另付，不假定该项逐点趋零。

最后，\(n=p^2\asymp X\) 的源权为
\(h_R-\frac p{p-1}h_{R/p}^{(p)}=O(L)\)，其总绝对质量
\(O(\sqrt X L)=o(X/L^m)\) 对每个固定 \(m\) 成立。
平方素数因此有显式量级支付，仍属于真实 \(A_2\) 定义。

## 4. 全因子比例的加权半素数测度

令 \(f\) 支撑于固定 \([a,b]\subset(0,\infty)\)，且范数
\(\|f\|_\infty+\operatorname{Var}(f)\) 有固定上界。
将(3.4)、(3.6)代入
\[
\mathcal S_X(f)=
\sum_{\substack{p\le q\\p,q>z}}L_R(pq)f(pq/X).
\]
先对较大素数 \(q\) 使用(2.3)。所有活跃 \(q\ge\sqrt{aX}\)，
每个 \(p\) 的权至多多出 \(O(L)\) 及有限个截断点。
再用 \(\sum_{p\le\sqrt{bX}}1/p=O(\log L)\)，
得到的全部素数定理误差是 \(o(X/L^m)\)，任一固定 \(m\)。

源系数误差分别如下：

* 在 \(q>R\) 部分，(3.3)的费用至多
  \[
  \ll\frac XL\sum_{p>z}\frac{\log p+1}{p^2}
  \ll \frac{X}{Lz}=O(X/L^2).
  \tag{4.1}
  \]
  后一个素数尾由 \(\vartheta(t)\ll t\) 的部分求和得到。
  其 \(h\) 尾中 \(p\le bX/R\)，故 \(R/p\gg X^{1/3}\)，
  全和为固定负幂 \(X\) 乘 \(X\) 与至多对数费用。
* 在 \(q\le R\) 部分，\(R/p\gg X^{1/6}\)，其尾和及互素修正
  都是 \(o(X/L^2)\)。
  唯一接触截断面的 \((q/R)^{1/4}\) 全和满足
  \[
  \begin{aligned}
  \sum_{\substack{p\le q\le R\\aX\le pq\le bX}}
  (q/R)^{1/4}
  &\ll \frac XL(X/R)^{1/4}
  \sum_{p\ge aX/R}p^{-5/4}\\
  &\ll X/L^2.
  \end{aligned}
  \tag{4.2}
  \]
  第一行用 \(\pi(Y)\ll Y/\log Y\)；第二行对素数尾再次部分求和。
* 素数平方的费用已在第3节支付。分界等号可分配给任一连续积分，
  单个素数端点误差是固定负幂 \(X\) 的费用。

于是换元 \(u=pq/X\)，设 \(Y=Xu,\ \ell=\log Y,\ s_R=\log R\)，得到
\[
\begin{aligned}
\mathcal S_X(f)
=X\int_a^bf(u)\bigg[
&\sum_{z<p<Y/R}\frac{\log p}{p\log(Y/p)}\\
&+(\ell-s_R-c_S)
\sum_{Y/R\le p\le\sqrt Y}\frac1{p\log(Y/p)}
\bigg]du+O_f(X/L^2).
\end{aligned}
\tag{4.3}
\]
本式对上述有界变差族一致有效；负权由相同绝对变差估计处理。

### 4.1 小素因子段

对(2.2)作 Stieltjes 部分求和，常数 \(-c_S\) 的边界和积分相消，
\[
\begin{aligned}
\sum_{z<p<Y/R}\frac{\log p}{p\log(Y/p)}
&=\int_{\log z}^{\ell-s_R}\frac{dv}{\ell-v}
+O\!\left(\frac1{L(\log z)^2}\right)\\
&=\log\frac{\ell-\log z}{s_R}
+O\!\left(\frac1{L(\log z)^2}\right).
\end{aligned}
\tag{4.4}
\]
例如误差的边界为
\(\epsilon(\ell-s_R)/s_R-\epsilon(\log z)/(\ell-\log z)\)，
积分为 \(-\int\epsilon(v)/(\ell-v)^2dv\)。
这里 \(\ell-v\asymp L\)，而 \(\int_{\log z}^\infty v^{-2}dv\)
收敛，给出所写统一费用。

### 4.2 两个因子均在截断内的部分

再次用(2.2)，此时两个端点的 \(v\asymp L\)，
\[
\begin{aligned}
\sum_{Y/R\le p\le\sqrt Y}\frac1{p\log(Y/p)}
&=\int_{\ell-s_R}^{\ell/2}\frac{dv}{v(\ell-v)}
+O(L^{-4})\\
&=\frac1\ell\log\frac{s_R}{\ell-s_R}+O(L^{-4}).
\end{aligned}
\tag{4.5}
\]
端点单素数的误差仍是固定负幂 \(X\)。

令 \(H(v)=-v\log v-(1-v)\log(1-v)\)。
合并(4.3)--(4.5)，完整密度主式为
\[
H(s_R/\ell)
+\log(1-\log z/\ell)
-\frac{c_S}{\ell}\log\frac{s_R}{\ell-s_R}.
\tag{4.6}
\]
其中没有独立性近似；这是准确素数和经过已付部分求和得到的主式。

由于 \(\ell=L+\log u,\ s_R=rL+O(X^{-r})\)，在固定 \([a,b]\) 一致展开：
\[
\boxed{
\begin{aligned}
\mathcal S_X(f)=X\int_a^bf(u)\bigg[
\mathfrak h+
\frac{r s\log u-\log z-c_Ss}{L}
\bigg]du\\
+O_f\!\left(
\frac{X}{L(\log z)^2}
+\frac{X(\log z)^2}{L^2}
\right).
\end{aligned}}
\tag{4.7}
\]
这里 \(s=\log(r/(1-r))=\log2\)。误差为 \(o(X/L)\)。
本结论保留全部因子比例 \(z<p\le q\)，包括比例趋近零的小因子端。

主项也可由因子指数直接看出：
\[
\mathfrak h
=\int_0^{1/3}\frac{d\alpha}{1-\alpha}
+\frac13\int_{1/3}^{1/2}\frac{d\alpha}{\alpha(1-\alpha)}
=\log3-\frac23\log2.
\tag{4.8}
\]
小因子段的 \(\log p\) 正好消除 \(\alpha=0\) 处的计数奇性；
若在此先换成统一 \(O(L)\) 权，会丢掉这个可积结构。

## 5. 回到原核及全部剩余合数

取 \(f_t(u)=\Omega_t(u)\)，\(1/2\le t\le2\)。这一族都支撑于
\([1/2,8]\)，总变差为2，故(4.7)一致适用。
准确矩为
\[
\int f_t(u)du=2st,\qquad
\int f_t(u)\log u\,du
=t\{2s\log t+5s^2-2s\}.
\tag{5.1}
\]
记
\[
p_1(t)=2sc_S-r\{2s\log t+5s^2-2s\}.
\tag{5.2}
\]
原普通素数组的部分求和，或同轮 joint 分支的第一阶公式，给
\[
P(Xt)/(Xt)=-2s/3+p_1(t)/L+O(L^{-2}).
\tag{5.3}
\]
于是(4.7)给更精确的
\[
\boxed{
\frac{A_2(Xt)}{Xt}
=2s\mathfrak h
-\frac{2s\log z+s\,p_1(t)}L
\quad{}+O\!\left(\frac1{L(\log z)^2}+\frac{(\log z)^2}{L^2}\right).
}
\tag{5.4}
\]
这里首个轮积修正为 \(-2s\log\log X/\log X\)，
\(\log z=\log\log X-\log60\) 的常数也保留。

第20轮的实际误差给 \(F(x)/x=O(L^{-2})\)，故由准确关系
\(A_{\ge3}=F-P-A_2\)，
\[
\boxed{
\frac{A_{\ge3}(Xt)}{Xt}
=2s(1/3-\mathfrak h)
+\frac{2s\log z+(s-1)p_1(t)}L
\quad{}+O\!\left(\frac1{L(\log z)^2}+\frac{(\log z)^2}{L^2}\right).
}
\tag{5.5}
\]
两个合数分组中的 \(\log z/L\) 项互相抵消。
由 \(e<3\) 与 \(\log2<1\)，
\(\mathfrak h=\log3-\frac23\log2>1/3\)，故(1.3)的最终严格符号成立。

## 6. 三组真实 Gram 主项与正的线性混合块

令 \(U=(P,A_2,A_{\ge3})\)，
\[
v=(-1/3,\ \mathfrak h,\ 1/3-\mathfrak h),\qquad v_1+v_2+v_3=0.
\]
由第5节的一致展开，
\[
\boxed{
\langle U_i,U_j\rangle_\chi
=3s^2X\,v_iv_j+O(X\log L/L).
}
\tag{6.1}
\]
这是有明确真实源分组的三阶 Gram 矩阵首项。
它由原核的共同形状导出，不宣告源组可删除。
两个交叉方向合计即为 \(2\langle U_i,U_j\rangle_\chi\)，
特别给(1.4)、(1.5)。

若把全部普通素数—保留合数异源项先逐项取正部，
其和至少等于 \(2\langle P,A_{\ge3}\rangle_\chi\)。
因此它最终至少为
\[
s^2(\mathfrak h-1/3)X,
\tag{6.2}
\]
已有充分大起点的存在性证明，未计算数值起点。
这把第20轮特定平衡三素数组给出的 \(X/\log^2X\) 下界加强为线性下界。
完整 pc 块却仍然有负线性主项：保留不同合数层之间的符号相消是实际估计需要。

逐源对角为 \(O(L)\)，从(6.1)中扣除它们不改变线性主系数。
三组全部相加时 \(v_1+v_2+v_3=0\) 消掉这一首项；
它仍未给出总保留非对角相关所需的 \(X^{o(1)}\) 正部上界。

## 7. 真整数观察及费用

第20轮统一转移定理对任意有限真实源给
\[
|\mathcal P^\mathbb Z_{\chi,X}(a,b)-\mathcal P^c_{\chi,X}(a,b)|
\le73A_aA_b/(4X^3)
\le146\sqrt{S_aS_b}/X^2.
\]
本轮三个分组都是既有真实源的子集。
普通素数组和除数源平方和均为 \(O(XL)\)，其子集也满足同界。
故(6.1)及两个完整混合块的整数化新增绝对误差为 \(O(L/X)\)。
所有渐近式和最终严格符号保持成立。

还可对半素数组使用更小费用。对 \(p^2>R\)，准确源权同样为
\(h_R^{(p)}-h_{R/p}^{(p)}\ge0\)，虽(3.2)最初按 \(q>R\) 的互异因子写出。
由这个平方情形及(3.2)、(3.6)，所有活跃半素数
系数最终非负；(4.7)作用于覆盖 \([1/2,8]\) 的指标权给
\(A_{A_2}=O(X)\)。同样 \(A_P=O(X)\)，
故 \(P,A_2\) 配对的新增误差为 \(O(1/X)\)。

## 8. 有限新样例、来源与开放对象

固定新样例 \(R=17,n=69=3\cdot23\) 的三路准确计算给
\[
L_{17}(69)
=h_{17}^{(3)}-h_{17/3}^{(3)}=199/240.
\]
直接 Ramanujan 和、真实除数系数和以及保留互素条件的区间和一致。
半素数熵积分、原核第一对数矩及外窗质量也作准确符号核验。
这个样例有实际内层互素条件，不能用平衡因子时的简化公式替代。
它验证有限代数及所用常数；无界结论由第2--7节证明承担。

一级外部来源：

1. Johnston, D. R.; Yang, A., Some explicit estimates for the error term in
   the prime number theorem, arXiv:2204.01980v2,
   https://arxiv.org/pdf/2204.01980v2 ，Cor.1.2、Table1第一行与Cor.1.3。
2. Axler 的实际素数和输入沿用第19轮冻结证明及作者原文核对，
   第20轮上述 Dickman 文件§3保留完整常数、阈值和来源。

本轮新证明研究整个半素数群及其余真实合数的共同观察；
最终目标仍是 \(F=P+A_2+A_{\ge3}\) 的完整相关余量。
