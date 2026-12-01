# 完整整数背景的二阶费用与有限谱反见证

日期：2026-12-01（Asia/Hong_Kong）。作者：本轮根分支。
本稿使用同一个原固定核 \(G=G_2\)、完整整数与合数背景、普通素数和全部真实端点。
它给出两个可独立使用的补充：完整背景误差由常数阶降到 \(1/x\)；将本轮高度转移反向写成有限谱见证。
本文及伴随精确常数程序属于作者证据，不是独立 Review 或形式化 Result。

## 1. 原背景误差的无条件二阶界

写

\[
Z(y)=\sum_{n\ge1}\Omega_y(n),\qquad
K(y)=2y\log2-Z(y).
\]

**定理 1。** 对每个实数 \(y>0\)，

\[
\boxed{|K(y)|\le\frac1{2y}.}
\tag{1}
\]

证明保留完整整数背景，没有删去合数或把端点取整。令 \(f(t)=\Omega_y(t)\)，视为整个实轴上的连续紧支撑函数。直接积分给
\(\int_{\mathbb R}f(t)\,dt=2y\log2\)。
在两段开支撑上，

\[
f'(t)=2y/t^2\quad(y<t<2y),\qquad
f'(t)=-4y/t^2\quad(2y<t<4y).
\]

导数在 \(y,2y,4y\) 的跳跃依次为

\[
\frac2y,\quad-\frac3{2y},\quad\frac1{4y}.
\]

两段连续导数变化的绝对积分为 \(3/(2y)\) 与 \(3/(4y)\)。于是

\[
\operatorname{TV}(f')
=\frac1y\left(2+\frac32+\frac14+\frac32+\frac34\right)
=\frac6y.
\tag{2}
\]

令 \(B_2(u)=u^2-u+1/6\)，并作周期延拓 \(\widetilde B_2(t)=B_2(\{t\})\)。
它连续，\(\|\widetilde B_2\|_\infty=1/6\)，其分布二阶导数为

\[
D^2\widetilde B_2=2-2\sum_{m\in\mathbb Z}\delta_m.
\]

连续紧支撑的 \(f\) 具有有限符号测度二阶导数 \(df'\)，故两次分部积分给出准确式

\[
K(y)=\int f-\sum_{m\in\mathbb Z}f(m)
=\frac12\int_{\mathbb R}\widetilde B_2(t)\,df'(t).
\tag{3}
\]

这里 \(f(m)=0\) 对所有 \(m\le0\)，端点核值为零，正是原来的求和。
由 (2)、(3)，
\(|K(y)|\le(1/12)(6/y)=1/(2y)\)。证毕。

式 (1) 可与旧的 \(|K|\le2\) 取较小值。它并不单独消除普通素数项的误差。
本轮高度稿保留旧的较宽 \(2/\sqrt x\) 支付，以免改变其输入依赖；原核当前全实有限上端仍沿用第14轮的 \(10^{29}\)。

## 2. 有限除数背景如何准确返回原 \(G\)

对任意有限实系数 \(\lambda_d\)（\(1\le d\le R\)），假定
\(\sum_{d\le R}\lambda_d/d=1\)，并定义

\[
L_R(n)=\sum_{\substack{d\mid n\\d\le R}}\lambda_d,\qquad
F_R(x)=\sum_n\left(L_R(n)-\mathbf1_{n\ {\rm prime}}\log n\right)\Omega_x(n).
\]

同核缩放 \(\Omega_x(dm)=\Omega_{x/d}(m)\) 与完整背景主项准确相消，给

\[
F_R(x)-G(x)=K(x)-\sum_{d\le R}\lambda_dK(x/d).
\tag{4}
\]

置 \(A_R=\sum_{d\le R}d|\lambda_d|\)。由 (1)，

\[
|F_R(x)-G(x)|\le\frac{A_R+1}{2x}.
\tag{5}
\]

在整个窗口中固定 \(R,\lambda\)，Minkowski 不等式给

\[
\left|
\left(\int_X^{2X}\frac{F_R(x)^2}{x^2}\,dx\right)^{1/2}
-
\left(\int_X^{2X}\frac{G(x)^2}{x^2}\,dx\right)^{1/2}
\right|
\le
\sqrt{\frac7{96}}\frac{A_R+1}{X^{3/2}}.
\tag{6}
\]

系数来自
\(\frac14\int_X^{2X}x^{-4}dx=7/(96X^3)\)。
最优有理除数权、\(A_R<8R^2\)、方差主项及平方根范围内的对角减半，
见 arithmetic/GRAM_AND_OPTIMAL_DIVISOR_BACKGROUND.md。
(6) 的 \(R=o(X^{3/4})\) 观察门槛不能代替那里的 \(R=o(\sqrt X)\) 方差费用。

## 3. 小于平方根余量的算术值迫使有限高度反例

使用 height/HEIGHT_TRANSFER_LOG6_AND_VK.md 中的定理 A：

\[
\mathrm{RH}(H),\quad\log H\ge1000
\Longrightarrow
G(x)>\sqrt x/50
\quad(1\le x\le10^{-12}H^4/(\log H)^6).
\]

**定理 2。** 若 \(t=\log x\ge4000\)，且 \(G(x)\le\sqrt x/50\)，
则存在一个非平凡零点 \(\rho=\beta+i\gamma\)，满足

\[
\boxed{\beta>\frac12,\qquad
0<\gamma\le200\,x^{1/4}(\log x)^{3/2}.}
\tag{7}
\]

**证明。** 取
\(H=200x^{1/4}t^{3/2}\)，于是

\[
L=\log H=t/4+(3/2)\log t+\log200.
\]

显然 \(L\ge t/4\ge1000\)。在 \(t=4000\) 使用
\(\log4000<9,\log200<6\)，再对
\(t/12-(3/2)\log t-\log200\) 求导，可得对所有 \(t\ge4000\)，
\(L\le t/3\)。因此

\[
\frac{10^{-12}H^4/L^6}{x}
=10^{-12}\,200^4\,\frac{t^6}{L^6}
\ge10^{-12}\,200^4\,3^6
=\frac{729}{625}>1.
\]

若 \(\mathrm{RH}(H)\) 成立，高度定理会给 \(G(x)>\sqrt x/50\)，与前提矛盾。
所以高度不超过 \(H\) 有一个离开临界线的非平凡零点。函数方程反射与共轭对称
将其取为 \(\beta>1/2,\gamma>0\)，高度不变。证毕。

这里前提甚至允许 \(G(x)\) 为正但低于所声明余量，不限于负点。
这是一条逻辑蕴涵，不是实际反例的存在断言。

## 4. 极大参数下的四分之一次方以下谱高度

仍写 \(t=\log x\)，令
\(W=(t/\log t)^{1/3}\)。

**定理 3。** 若 \(t\ge5\cdot10^{24}\)，且 \(G(x)\le\sqrt x/50\)，则存在

\[
\boxed{\beta>\frac12,\qquad
0<\gamma\le
x^{1/4}\exp\!\left[
-\frac1{200}\left(\frac{\log x}{\log\log x}\right)^{1/3}
\right].}
\tag{8}
\]

**证明。** 取 \(H=x^{1/4}e^{-W/200}\)，
\(L=\log H=t/4-W/200\)。
因 \(W\le t\)，

\[
\frac t5<\frac{49t}{200}\le L<\frac t4,\qquad L\ge10^{24}.
\]

又 \(\log L<\log t\)，故

\[
V^3:=\frac L{\log L}>\frac{t}{5\log t}>\frac{W^3}{8},
\qquad V>W/2.
\]

于是

\[
\log\left(H^4e^{V/25}\right)
=t-W/50+V/25>t.
\]

若 \(\mathrm{RH}(H)\) 成立，高度稿定理 C 即给与前提相矛盾的严格正余量。
对所得离线零点作同样的反射与共轭处理，得到 (8)。证毕。

定理 3 的阈值非常巨大，不是对现有计算范围的新增数值验证。
它把已经证明的条件高度转移写成了可定位的有限谱反见证。

## 5. 验证与边界

certify_background_inverse_constants.py 用精确整数和有理数核对：
导数变差系数、周期核系数、窗口积分系数、两个对数的正 Taylor 证据、
定理 2 的单调性与 \(729/625\) 余量，以及定理 3 的阈值比例。
它不重新计算素数、零点或旧证书。
分布求和、Minkowski、反证和零点对称性的数学论证由本稿承担。

原问题所需的实际无界负例数量节省、相关正部上界及真实骨架锚点仍未取得。
