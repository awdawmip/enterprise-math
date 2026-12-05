# 原正外窗的全能量与混合相关：二阶 Bernoulli 闭整数转移

第20轮 sampling 作者分支。
冻结前驱：第19轮 Source d2fc8b90e253be1a6e9740e826b3bbb4d9fa4ac4。
原固定核、普通素数、完整整数与合数背景、倒数权、真实端点、
Q−K 以及 P000 / Heartbeat X6 标量观察不变。
本稿为作者证明与有限代数验证，不是正式独立 Review。

## 1. 结论与准确观察对象

沿用第19轮同一个正外窗
\[
\psi(t)=
\begin{cases}
1,&t\le1,\\
1-3(t-1)^2+2(t-1)^3,&1\le t\le2,\\
0,&t\ge2,
\end{cases}
\qquad \chi(t)=\psi(t)-\psi(2t).
\tag{1.1}
\]
它支撑于 \([1/2,2]\)，属于 \(C^{1,1}\)，而且
\[
0\le\chi\le1,\qquad
\|\chi'\|_\infty\le3,\qquad
\|\chi''\|_\infty\le24,\qquad
\chi(1/2)=\chi'(1/2)=\chi(2)=\chi'(2)=0.
\tag{1.2}
\]

对实数 \(X\ge1\)，在本窗口内固定真实源系数 \(a_n,b_n\)，记
\[
U_a(x)=\sum_n a_n\Omega_x(n),\qquad
U_b(x)=\sum_n b_n\Omega_x(n).
\]
只有 \(X/2<n<8X\) 能在正外窗内作非零贡献。令
\[
A_a=\sum_{X/2<n<8X}|a_n|,\qquad
S_a=\sum_{X/2<n<8X}a_n^2
\tag{1.3}
\]
以及对应的 \(A_b,S_b\)。

定义连续与闭整数配对
\[
\mathcal P^c_{\chi,X}(a,b)
=\int_{X/2}^{2X}\chi(x/X)\frac{U_a(x)U_b(x)}{x^2}\,dx,
\]
\[
\mathcal P^{\mathbb Z}_{\chi,X}(a,b)
=\sum_{\lceil X/2\rceil\le j\le\lfloor2X\rfloor}
\chi(j/X)\frac{U_a(j)U_b(j)}{j^2}.
\tag{1.4}
\]
两端都按闭区间处理；若端点恰为整数，其正窗权准确为0。
每个 \(U_a(j)\) 仍用原核真实端点定义，没有平移格点。

**定理1.1。** 无条件、有限且显式地有
\[
\boxed{
\left|\mathcal P^{\mathbb Z}_{\chi,X}(a,b)
-\mathcal P^c_{\chi,X}(a,b)\right|
\le\frac{73}{4}\frac{A_aA_b}{X^3}
\le146\frac{\sqrt{S_aS_b}}{X^2}.}
\tag{1.5}
\]
第二个上界仅用活跃正整数源数不超过 \(8X\)。
不要求源独立、随机相位、RH，或配对自身趋零。

令 \(E_\chi^\bullet(U_a)=\mathcal P^\bullet_{\chi,X}(a,a)\)。
若 \(S_a=O(X\log X)\)，则整个平方能量自身满足
\[
E_\chi^{\mathbb Z}(U_a)-E_\chi^c(U_a)
=O(\log X/X).
\tag{1.6}
\]
这将第19轮只完成的对角转移推进到完整能量和实际混合项。

## 2. 带折点原子的准确二阶求和公式

令
\[
\beta_2(t)=\frac12\left(\{t\}^2-\{t\}+\frac16\right).
\]
它连续、周期为1，满足
\[
\|\beta_2\|_\infty=\frac1{12},\qquad
D^2\beta_2=1-\sum_{m\in\mathbb Z}\delta_m
\tag{2.1}
\]
的分布恒等式。

对紧支撑连续函数 \(q\)，若 \(q'\) 为有界变差，且所有折点均按真实
导数跳跃计入 \(D^2q\)，两次分部积分给
\[
\boxed{
\sum_{m\in\mathbb Z}q(m)-\int_{\mathbb R}q(x)\,dx
=-\int_{\mathbb R}\beta_2(x)\,d q'(x).}
\tag{2.2}
\]
可逐个整数单元对 \(\beta_2'= \{x\}-1/2\) 分部积分证明；
一阶周期函数在整数处的跳跃为−1，恰产生左侧整数和。
由于 \(\beta_2\) 连续，非整数处 \(q'\) 的原子使用真实的
\(\beta_2(x)\)，没有取整相位。
也可先在各光滑段积分，再显式加
\(-\beta_2(t)\{q'(t+)-q'(t-)\}\)。

本稿的 \(q=\chi(x/X)U_a(x)U_b(x)/x^2\) 在支撑外恒0。
由(1.2)，两支撑端点的 \(q,q'\) 都为0，
所以零延拓没有未支付的端点原子。于是
\[
\left|\sum_mq(m)-\int q\right|
\le\frac1{12}\operatorname{TV}(Dq').
\tag{2.3}
\]
这里的 \(Dq'\) 是有限有符号测度，不能只积分普通二阶导数而省去折点。

## 3. 原核的完整二阶支付与常数219

写
\[
h_n(x)=\frac{\Omega_x(n)}x=
\begin{cases}
4/n-1/x,&n/4<x\le n/2,\\
2/x-2/n,&n/2<x<n,\\
0,&\text{其他}.
\end{cases}
\tag{3.1}
\]
因此 \(h_n\) 连续。在各光滑段，
\[
|h_n(x)|\le x^{-1},\qquad
|h_n'(x)|\le2x^{-2},\qquad
|h_n''(x)|\le4x^{-3}.
\]
其一阶导数的三个真实跳跃准确为
\[
\frac1{x^2}\ (x=n/4),\qquad
-\frac3{x^2}\ (x=n/2),\qquad
\frac2{x^2}\ (x=n).
\tag{3.2}
\]
在同一位置出现的源贡献先按有符号值相加，随后使用三角上界；
这允许损失相消，但不会省略费用。

令 \(u=U_a/x,\ v=U_b/x\)，\(A=A_a,\ B=A_b\)。
在全部光滑段，
\[
|u|\le A/x,\quad |u'|\le2A/x^2,\quad |u''|\le4A/x^3,
\tag{3.3}
\]
对 \(v\) 也有对应界。
对 \(I=[X/2,2X]\)，准确有
\[
\int_Ix^{-2}\,dx=\frac3{2X},\qquad
\int_Ix^{-3}\,dx=\frac{15}{8X^2},\qquad
\int_Ix^{-4}\,dx=\frac{21}{8X^3}.
\tag{3.4}
\]

光滑部分为
\[
q''=
\frac{\chi''(x/X)}{X^2}uv
+\frac{2\chi'(x/X)}X(u'v+uv')
+\chi(x/X)(u''v+2u'v'+uv'').
\tag{3.5}
\]
由(1.2)、(3.3)、(3.4)，这三部分总变差依次至多
\[
36\,\frac{AB}{X^3},\qquad
45\,\frac{AB}{X^3},\qquad
42\,\frac{AB}{X^3}.
\tag{3.6}
\]

在一个原核折点，连续的 \(u,v,\chi\) 给准确原子
\[
\Delta q'=\chi(x/X)\{v(x)\Delta u'(x)+u(x)\Delta v'(x)\}.
\tag{3.7}
\]
每个源在(3.2)中的绝对系数和为6，且 \(x\ge X/2\)；
所以第一部分的原子总变差至多
\[
B\sum_n|a_n|\sum_{\substack{x\in\{n/4,n/2,n\}\\x\in I}}
\frac{|c_x|}{x^3}
\le48\frac{AB}{X^3}.
\]
第二部分同样至多 \(48AB/X^3\)。支撑端点即使与核折点重合，
因 \(\chi=0\) 其贡献为0；使用上述上界仍合法。
综合得
\[
\boxed{\operatorname{TV}(Dq')\le
(36+45+42+48+48)\frac{AB}{X^3}
=219\frac{AB}{X^3}.}
\tag{3.8}
\]
将(3.8)代入(2.3)，即得第一式(1.5)。
再用 \(A_a^2\le8XS_a\)、\(A_b^2\le8XS_b\)，证明第二式。

## 4. 单侧平方、原始源和对角

### 4.1 原固定 G 的无条件有限费用

原 \(G\) 的真实源为
\[
a_n^G=1-\mathbf1_{n\ {\rm prime}}\log n.
\]
沿用前驱已证粗界 \(\vartheta(t)\le5t\)，得到
\[
A_G\le\#\{X/2<n<8X\}+\vartheta(8X)\le48X.
\]
故对全部 \(X\ge1\)，
\[
\boxed{
|E_\chi^{\mathbb Z}(G)-E_\chi^c(G)|\le\frac{42048}{X}.}
\tag{4.1}
\]
这没有调用精细素数误差、PNT 余项或零点位置。
常数不追求最优，但费用真实趋零。

对 \(\sigma\in\{+,-\}\)，同样有
\[
\boxed{
\left|\sum_j\chi(j/X)\frac{G(j)_\sigma^2}{j^2}
-\int_I\chi(x/X)\frac{G(x)_\sigma^2}{x^2}\,dx\right|
\le\frac{42048}{X}.}
\tag{4.2}
\]
证明时把 \(u^2\) 换成 \(u_\sigma^2\)。
每段 \(u\) 为常数加常数除以 \(x\)，新增零点处
\(D(u_\sigma^2)=2u_\sigma Du_\sigma\) 的两侧迹均为0，
因此没有新增一阶导数原子。
原核折点的原子仍由(3.7)的平方特例支付；
普通二阶部分只删去一侧，绝对上界(3.6)不增加。
一般 \(U_a\) 的两个单侧平方也适用(1.5)的平方上界。

### 4.2 实际除数源的平方费用

固定 \(0<r_0<1\)，允许每个窗口取不同 \(1\le R\le X^{r_0}\)，
但同一窗口内 \(R,W\) 固定。
第18轮真实平方均值与第19轮原核覆盖给
\[
S_L(X,R):=\sum_{X/2<n<8X}L_R(n)^2
\le\frac{31}{2}I Xh_R+
O_{r_0}(Xe^{-c_{r_0}\sqrt{\log X}}),
\quad I=12-16\log2.
\tag{4.3}
\]
为完整说明支撑扩大，取五个真实中心
\[
X/4,\ X/2,\ X,\ 2X,\ 4X.
\]
每个相邻中心在其对应源区间满足
\(\Omega_y(n)+\Omega_{2y}(n)=1\)，平方和至少 \(1/2\)，
覆盖全部 \([X/2,8X]\)。
五中心之和为 \(31X/4\)，外乘2即(4.3)的 \(31X/2\)。
选择固定 \(r_0<r_1<1\)；当 \(X\) 充分大时，
\[
R\le X^{r_0}\le(X/4)^{r_1},
\]
故前驱均值在五个中心上统一适用。没有沿用错误的最左中心阈值。
由 \(h_R<6\log(eR)\)，(4.3)为 \(O_{r_0}(X\log X)\)。

普通素数源平方满足
\[
S_P:=\sum_{X/2<p<8X}(\log p)^2
\le40X\log(8X).
\tag{4.4}
\]
对实际 \(B,F,\Delta\) 分别有
\[
S_B\le S_L,\qquad S_F\le2S_L+2S_P,\qquad
S_\Delta\le2S_L+16X.
\tag{4.5}
\]
这些上界不依赖 \(W\)；它们先保留完整非负源平方再删除项。
因此 \(G,F,B,\Delta\) 的每一对实际正窗配对都满足
\[
\mathcal P^{\mathbb Z}_\chi-\mathcal P^c_\chi
=O_{r_0}(\log X/X).
\tag{4.6}
\]
特别地，\(G\) 与 \(B\) 的混合差还能用 \(A_G\le48X\) 改成
\(O_{r_0}(\sqrt{\log X}/X)\)。

### 4.3 真实对角与非对角

设
\[
D_\chi^\bullet(a)=
\sum_n a_n^2\,\mathcal P_\chi^\bullet(e_n,e_n),
\qquad C_\chi^\bullet(a)=E_\chi^\bullet(U_a)-D_\chi^\bullet(a).
\]
逐个单源使用(1.5)，准确得
\[
\boxed{|D_\chi^{\mathbb Z}(a)-D_\chi^c(a)|
\le\frac{73S_a}{4X^3}.}
\tag{4.7}
\]
所以对上面的实际源，对角差为 \(O_{r_0}(\log X/X^2)\)，
整个真实非对角差为
\[
\boxed{C_\chi^{\mathbb Z}(a)-C_\chi^c(a)
=O_{r_0}(\log X/X).}
\tag{4.8}
\]
这里的 \(C\) 仍包含全部 \(m\ne n\) 的带符号源双和。

## 5. 第19轮已支付范围进入闭整数正窗

在 \(2\le W\le R<X/2\)、\(W\) 平方自由的范围内，全部活跃普通素数
大于 \(W\)，所以同一真实源恒等式
\[
G=F_{R,W}+B_{R,W}-\Delta_R
\tag{5.1}
\]
在连续和每个整数格点都准确成立。
记
\[
\mathcal B_{X,R,W}
=\frac{W^2R^3(X+WR^2)}{X^4},\qquad
M_\chi^{\mathbb Z}=2\mathcal P_\chi^{\mathbb Z}(F,B).
\]
第19轮正窗定理加(1.5)，给有限输入的准确新费用
\[
\boxed{
|M_\chi^{\mathbb Z}|
<
230\frac{W^3R^4}{X^3}
+250\mathcal B_{X,R,W}
+\frac{73A_FA_B}{2X^3},}
\tag{5.2}
\]
\[
\boxed{
|E_\chi^{\mathbb Z}(F)-E_\chi^{\mathbb Z}(G)|
<
260\frac{W^3R^4}{X^3}
+150\mathcal B_{X,R,W}
+\frac{73(A_F^2+A_G^2)}{4X^3}.}
\tag{5.3}
\]
其中 \(A_F,A_B,A_G\) 是(1.3)中实际有限源总量。
若用(4.3)–(4.5)解析支付，新增余项均为
\(O_{r_0}(\log X/X)\)。精细平方均值的未数值化常数不变成有限起点证书。

因此对固定 \(r>0,\ 0\le w\le r\)，在实际适用范围
\(R\le X^r,\ W\le X^w\) 内，
\[
\boxed{4r+3w<3}
\tag{5.4}
\]
无条件推出闭整数正窗的
\[
M_\chi^{\mathbb Z}=o(1),\qquad
E_\chi^{\mathbb Z}(F)-E_\chi^{\mathbb Z}(G)=o(1).
\tag{5.5}
\]
条件(5.4)迫使 \(r<3/4\)，可选固定 \(r<r_0<1\) 使用(4.3)。
所有未采样分数折点的影响已由(3.7)–(3.8)支付。

第19轮的同权相关公式也直接转移为
\[
C_{\chi,\mathrm{good}}^{\mathbb Z}
=C_{\chi,R}^{\mathbb Z}+d\,b_W(R)+o(1),
\tag{5.6}
\]
\[
C_{\chi,\mathrm{good}}^{\mathbb Z}-C_{\chi,G}^{\mathbb Z}
=d\{h_R+b_W(R)-1\}+o(1).
\tag{5.7}
\]
若另有 \(R\asymp X^r,\ W\le X^w,\ w<r\)，
按前驱统一周期支付可把 \(b_W(R)\) 换成 \(b_\infty(W)\)。
对角及能量分别转移后相减，不以某个坏块的负号推断混合块符号。

## 6. 一个完整固定家族及闭整数相关入口

沿用第19轮预先固定的
\[
X_k=2^k,\qquad R_k=\lfloor X_k^{2/3}\rfloor,\qquad
W_k=\prod_{p\le(\log X_k)/60}p\le X_k^{1/12}.
\tag{6.1}
\]
使用前驱的有限定义起点
\(k_0=\max\{4,\lceil120/\log2\rceil\}\)。
这里每窗内参数固定，只在不同 \(k\) 之间更换。
由(5.2)–(5.3)，
\[
|M_{\chi,k}^{\mathbb Z}|
<
230X_k^{-1/12}
+250(X_k^{-5/6}+X_k^{-5/12})
+O(\log X_k/X_k),
\tag{6.2}
\]
\[
|E_{\chi,k}^{\mathbb Z}(F_k)-E_{\chi,k}^{\mathbb Z}(G)|
<
260X_k^{-1/12}
+150(X_k^{-5/6}+X_k^{-5/12})
+O(\log X_k/X_k).
\tag{6.3}
\]

令 \(C_k^{\mathbb Z}\) 为实际保留源的全部正窗闭整数非对角，
不是连续对象的名称替换。第19轮 Dickman 轮修正及(4.7)给
\[
D_k^{\mathbb Z}
=\frac d3\log X_k-dc_{\rm D}\log\log X_k+O(1).
\tag{6.4}
\]
而(4.8)给
\[
C_k^{\mathbb Z}-C_k^c=O(\log X_k/X_k).
\tag{6.5}
\]

也可完全在整数观察层接回原判据。对同一原 \(G\)，逐个整数使用
\(\chi(j/X)+\chi(j/(2X))=1\)，准确得
\[
\sum_{j=X}^{2X}\frac{G(j)^2}{j^2}
\le E_{\chi,X}^{\mathbb Z}(G)+E_{\chi,2X}^{\mathbb Z}(G),
\tag{6.6}
\]
\[
E_{\chi,X}^{\mathbb Z}(G)
\le\sum_{j=X/2}^{X}\frac{G(j)^2}{j^2}
+\sum_{j=X}^{2X}\frac{G(j)^2}{j^2}
\quad(X=2^k,\ k\ge1).
\tag{6.7}
\]
式(6.7)允许在右侧重复中点，故方向成立。两个端点都完整保留。
跨窗比较使用固定原 \(G\)，不把移动的 \(F_k,F_{k+1}\) 当成同一函数。

结合已证原核能量接口，得到对应的实际闭整数版本
\[
\boxed{
\mathrm{RH}
\iff (C_k^{\mathbb Z})_+=2^{o(k)}
\iff \sup_{k\ge k_0}(C_k^{\mathbb Z})_+<\infty
\iff C_k^{\mathbb Z}\le0\quad\text{最终}.}
\tag{6.8}
\]
这里 \(2^{o(k)}\) 按 \(\log(1+A_k)/k\to0\) 定义。
反向：由 \(0\le E_k^{\mathbb Z}\le D_k^{\mathbb Z}+
(C_k^{\mathbb Z})_+\)、(6.3)、(6.6)，进入原闭整数能量判据。
正向：RH 下原 \(G=O(\sqrt x)\)，故 \(E_k^{\mathbb Z}=O(1)\)，
与(6.4)相减得
\[
C_k^{\mathbb Z}
=-\frac d3\log X_k+dc_{\rm D}\log\log X_k+O(1),
\tag{6.9}
\]
从而最终严格为负。“最终非正”可相应换成“最终严格为负”。
这些量词没有要求最右零点实部上确界被取得。

实际 \((C_k^{\mathbb Z})_+\) 的所需无界上界仍未取得。
本稿完成的是原正窗连续结果到真实闭整数能量、混合项和相关的误差支付。

## 7. 有限探针、真实相位和范围

新最小探针先写定预测，再执行独立符号计算。
对 \(X=2,\ g(x)=\Omega_x(4)\)，准确有
\[
E_\chi^{\mathbb Z}=\frac{19}{72},\qquad
E_\chi^c=10\log2-\frac{27}{4},
\]
\[
E_\chi^{\mathbb Z}-E_\chi^c=\frac{505}{72}-10\log2.
\tag{7.1}
\]
\(q'\) 在2的跳跃为 \(-3/4\)，对(2.2)的贡献为 \(+1/16\)。
普通二阶积分加该原子才恢复完整误差。

为覆盖非整数别名相位，又作一个有限双源检查：
\[
q(x)=\chi(x/2)\Omega_x(3)\Omega_x(5)/x^2.
\]
整数配对准确为 \(1/10\)，在 \(5/4,3/2,5/2,3\) 处的导数跳跃
依次为 \(4/75,-4/45,-27/500,4/135\)。
四项 Bernoulli 原子贡献依次为
\[
\frac1{1800},\quad-\frac1{270},\quad-\frac9{4000},\quad-\frac1{405}.
\]
两例均直接从原核和正窗定义生成分段，连续积分、整数求和与包含实际
分数相位的 Bernoulli 公式准确一致。没有运行旧主程序，未筛普通素数。
首次符号结构等号把 \(10\log2\) 与 \(\log1024\) 视为不同表达式；
改为化简差式判定后通过，过程保存在 TASK_RECORD.md。

本稿没有把正窗的零边界自动移给硬窗口混合项。
硬窗的二次求和/积分仍须支付其端点；(6.6)–(6.7)只用于原 G
非负能量的相邻窗口比较。
若直接取得某窗口全部实际源并计算(1.3)，完整源仍有 \(O(X)\) 个位置；
本轮解析转移和两个小探针没有把这项成本改称稀疏采样成本。
