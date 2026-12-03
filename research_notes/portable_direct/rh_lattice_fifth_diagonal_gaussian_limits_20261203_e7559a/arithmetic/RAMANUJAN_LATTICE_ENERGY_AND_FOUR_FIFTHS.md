# 原核有限除数背景：有理频率合并、四分之五范围与五分之一对角首项

日期：2026-12-03。作者分支：exception_arithmetic。
科学前驱：第 15 轮 `c613a8406ae602098475ec5e7b92d95db848271c`。

本稿沿用原固定核、完整整数/合数背景、普通素数和真实端点。有限除数权在文献中是经典 Selberg/Goldston–Yıldırım 权；本轮新增的是它们进入原核时的准确背景误差合并、连续和闭整数能量支付，以及与已发表无条件平方均值的结合。没有取得剩余真实素数相关正部的无界上界。

## 1. 对象与结论

仍令

\[
\Omega_x(t)=
\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其他},
\end{cases}
\quad
G(x)=\sum_n\Omega_x(n)-\sum_p\Omega_x(p)\log p.
\]

对一个窗口 \([X,2X]\)，固定整数 \(R\ge1\)，使用第 15 轮权

\[
h_R=\sum_{q\le R}\frac{\mu(q)^2}{\varphi(q)},
\quad
\lambda_d=\frac{\mu(d)d}{\varphi(d)}
\sum_{\substack{k\le R/d\\(k,d)=1}}\frac{\mu(k)^2}{\varphi(k)},
\quad
L_R(n)=\sum_{\substack{d\mid n\\d\le R}}\lambda_d.
\tag{1.1}
\]

令

\[
F_R(x)=\sum_n\bigl(L_R(n)-\mathbf1_{n\text{ prime}}\log n\bigr)\Omega_x(n),
\quad\Delta_R(x)=F_R(x)-G(x).
\]

本轮首先无条件证明

\[
\boxed{
\int_X^{2X}\frac{|\Delta_R(x)|^2}{x^2}\,dx
\le\frac{\pi^2}{80}\,
\frac{X+R^2}{X^4}\,\mathfrak J_R
<\frac78\frac{R^3(X+R^2)}{X^4},
}
\tag{1.2}
\]

其中全为有理数的有限量为

\[
\mathfrak J_R=
\sum_{2\le q\le R}
\frac{\mu(q)^2q^4}{\varphi(q)^2}
\prod_{p\mid q}(1-p^{-4})<7R^3.
\tag{1.3}
\]

它把观察误差的均方适用范围从旧逐点费用的 \(R=o(X^{3/4})\) 扩到

\[
\boxed{R=o(X^{4/5}).}
\]

第 5 节另外支付整数化及闭右端点，所以同样结论保留原闭整数能量。

再与 Hooley 的无条件平方均值结合，取

\[
R=\left\lfloor\frac{X^{4/5}}{\log X}\right\rfloor
\tag{1.4}
\]

时，带准确修正分解的对角项满足

\[
\boxed{D_R(X)=\frac d5\log X+O(\sqrt{\log X})},
\quad d=(12-16\log2)\log2.
\tag{1.5}
\]

与此同时，两种能量中的 \(F_R-G\) 根误差都趋零。这是同一个原 \(G\) 的有支付分解；原来的 \(D(X)\) 并未改变成 (1.5)。

## 2. 经典权的准确正规方程与背景恒等式

第 15 轮有限反演已经给出，对每个 \(q\le R\)，

\[
\sum_{\substack{d\le R\\q\mid d}}\frac{\lambda_d}{d}
=\frac{\mu(q)}{\varphi(q)}.
\tag{2.1}
\]

特别地均值为 1。令 \(c_q(n)\) 为 Ramanujan 和，则有限反演也给

\[
L_R(n)=\sum_{q\le R}\frac{\mu(q)}{\varphi(q)}c_q(n).
\tag{2.2}
\]

这正是 Goldston–Yıldırım 和 Walker 使用的经典权，不作为本轮新定义或历史首创。

写

\[
Z(y)=\sum_n\Omega_y(n),\qquad K(y)=2y\log2-Z(y).
\]

完整背景的准确缩放给

\[
\Delta_R(x)=K(x)-\sum_{d\le R}\lambda_dK(x/d).
\tag{2.3}
\]

令 \(f(u)=\Omega_1(u)\)，\(\nu=df'\) 是紧支撑在 \([1,4]\) 的有限符号测度。第 15 轮已证明

\[
\|\nu\|_{\rm TV}=6,
\qquad
K(y)=\frac1{2y}\int_{[1,4]}\widetilde B_2(yu)\,d\nu(u),
\tag{2.4}
\]

其中 \(\widetilde B_2(v)=\{v\}^2-\{v\}+1/6\)。于是

\[
\boxed{
\Delta_R(x)=\frac1{2x}\int_{[1,4]}S_R(xu)\,d\nu(u),
}\qquad
S_R(t)=\sum_{d\le R}(\mathbf1_{d=1}-d\lambda_d)\widetilde B_2(t/d).
\tag{2.5}
\]

这里没有先展开渐近主项，也没有留下另一个未经支付的高阶 Euler 余项。

## 3. 必须先合并同一个有理频率

周期 Bernoulli 多项式有一致绝对收敛的 Fourier 展开

\[
\widetilde B_2(v)=\frac1{2\pi^2}\sum_{k\ne0}\frac{e(kv)}{k^2},
\qquad e(t)=e^{2\pi it}.
\]

将频率 \(k/d\) 唯一约为 \(a/q\)，\((a,q)=1\)、\(a\ne0\)。其系数为

\[
\frac1{2\pi^2a^2}
\sum_{m\le R/q}\frac{\mathbf1_{qm=1}-qm\lambda_{qm}}{m^2}
=\frac{\mathbf1_{q=1}-q^2\mu(q)/\varphi(q)}{2\pi^2a^2},
\]

最后一步准确使用 (2.1)。因此所有分母为 1 的频率全部抵消，并且

\[
\boxed{
S_R(t)=-\frac1{2\pi^2}
\sum_{2\le q\le R}\frac{\mu(q)q^2}{\varphi(q)}
\sum_{\substack{a\ne0\\(a,q)=1}}\frac{e(at/q)}{a^2}.
}
\tag{3.1}
\]

不同约分频率之间的距离至少为 \(R^{-2}\)。其准确平方系数总和为

\[
\sum_\xi|c_\xi|^2
=\frac1{4\pi^4}\sum_{2\le q\le R}
\frac{\mu(q)^2q^4}{\varphi(q)^2}
\sum_{\substack{a\ne0\\(a,q)=1}}a^{-4}
=\frac{\mathfrak J_R}{180}.
\tag{3.2}
\]

为得到一个简单有效上界，利用

\[
\sum_{n\le R}\left(\frac n{\varphi(n)}\right)^2
\le R\prod_p\left(1+\frac{2p-1}{p(p-1)^2}\right).
\]

素数 2 的因子为 \(5/2\)。对于 \(p\ge3\)，

\[
1+\frac{2p-1}{p(p-1)^2}
\le1+\frac4{p^2}\le(1-p^{-2})^{-4}.
\]

又 \(\zeta(2)<5/3\)，故乘积小于
\((5/2)((3/4)(5/3))^4=3125/512<7\)。从而

\[
\mathfrak J_R\le R^2\sum_{q\le R}(q/\varphi(q))^2<7R^3.
\tag{3.3}
\]

这里的 \(\zeta(2)<5/3\) 可仅用五项有理和加积分尾证明：
\(\sum_{n=1}^5n^{-2}+1/5=5989/3600<5/3\)。

## 4. 一个自包含的有理频率均方界

**引理 4.1。** 若绝对可和频率级数 \(S(t)=\sum c_\xi e(\xi t)\) 的不同频率间距至少为 \(\delta>0\)，则任意长度为 \(L\) 的区间 \(I\) 满足

\[
\int_I|S(t)|^2dt
\le\frac{\pi^2}{4}(L+\delta^{-1})\sum|c_\xi|^2.
\tag{4.1}
\]

证明：先考虑长度至多 \(\delta^{-1}\)、中心为 \(t_0\) 的一段。在该段上

\[
w(t)=\left(\frac{\sin\pi\delta(t-t_0)}{\pi\delta(t-t_0)}\right)^2
\ge4/\pi^2.
\]

\(w\) 的 Fourier 变换为支撑在 \([-\delta,\delta]\) 的三角函数，在支撑边界为零；故所有异频项的积分为零，且
\(\int_{\mathbb R}w(t)|S(t)|^2dt=\delta^{-1}\sum|c_\xi|^2\)。将一般区间分成 \(\lceil L\delta\rceil\) 段，便得 (4.1)。绝对可和性允许展开和积分换序。证毕。

取 \(\delta=R^{-2}\)，由 (3.2) 得

\[
\int_I|S_R(t)|^2dt
\le\frac{\pi^2}{720}(|I|+R^2)\mathfrak J_R.
\tag{4.2}
\]

对于每个 \(u\in[1,4]\)，变量代换给

\[
\int_X^{2X}\frac{|S_R(xu)|^2}{x^4}dx
\le\frac1{uX^4}\int_{uX}^{2uX}|S_R(t)|^2dt
\le\frac{\pi^2}{720X^4}(X+R^2)\mathfrak J_R.
\]

将其代入 (2.5)，对有限测度 \(|\nu|\) 使用 Minkowski，并使用 \(\|\nu\|=6\)，得到 (1.2) 的首个不等式。再用 (3.3) 及 \(\pi^2<10\)，得到完全有理的后一个上界。

## 5. 闭整数能量的实际支付

这里取整数 \(X\ge1\)。记

\[
W_R=\sum_{d\le R}|\lambda_d|<8R,
\quad A_R=\sum_{d\le R}d|\lambda_d|<8R^2,
\quad \nu_{X,R}^2=\frac{\pi^2}{80}\frac{X+R^2}{X^4}\mathfrak J_R.
\]

对任意实数 \(a>0\)，由 \(-1<\lfloor t\rfloor-t\le0\) 的分部积分，

\[
\left|\sum_{a<n\le2a}\frac1n-\log2\right|\le\frac1a.
\]

原背景在折点外的准确导数因此满足 \(|K'(y)|\le4/y\)。结合 (2.3) 与旧逐点界得

\[
|\Delta_R'(x)|\le\frac{4(W_R+1)}x,
\quad |\Delta_R(x)|\le\frac{A_R+1}{2x}.
\tag{5.1}
\]

令 \(v(x)=\Delta_R(x)/x\)。在整个窗口有

\[
|v'(x)|\le\frac{4(W_R+1)}{X^2}+
\frac{A_R+1}{2X^3}.
\]

逐个单位闭段比较 \(v(n)\) 与 \(v(x)\)，使用 \(\int_0^1t^2dt=1/3\)，并单独支付闭右端点，得到

\[
\boxed{
\begin{aligned}
\left(\sum_{n=X}^{2X}\frac{\Delta_R(n)^2}{n^2}\right)^{1/2}
\le{}&\nu_{X,R}
+\frac{4(W_R+1)}{\sqrt3 X^{3/2}}
+\frac{A_R+1}{2\sqrt3 X^{5/2}}
+\frac{A_R+1}{8X^2}.
\end{aligned}
}
\tag{5.2}
\]

这条证明不依赖对导数 Fourier 级数逐项绝对求和。

伴随有理程序还使用以下更宽、完全有理的平方上界：

\[
\sum_{n=X}^{2X}\frac{\Delta_R(n)^2}{n^2}
\le\frac38\frac{X+R^2}{X^4}\mathfrak J_R
+\frac{[4(W_R+1)+(A_R+1)/(2X)]^2}{X^3}
+\frac{3(A_R+1)^2}{64X^4}.
\tag{5.3}
\]

它由 \((a+b+c)^2\le3(a^2+b^2+c^2)\) 和 \(\pi^2<10\) 得到。

特别地，若 \(R=\lfloor X^r\rfloor\)、\(0<r<4/5\)，连续和闭整数平方误差都满足

\[
O\!\left(X^{\max(3r-3,\,5r-4)}\right)=o(1).
\tag{5.4}
\]

对 \(r=4/5-\varepsilon\)、\(0<\varepsilon<3/10\)，即为 \(O(X^{-5\varepsilon})\)。取 (1.4) 时，主平方费用是
\(O(X^{-3/5}/\log^3X+\log^{-5}X)\)，附加整数费用更小。

由于 \(z\mapsto z_+\) 和 \(z\mapsto z_-\) 都为 1-Lipschitz，同样的根误差适用于任一单侧能量。不能把这条均方结论写成所有节点的逐点 \(o(\sqrt X)\) 误差。

## 6. 无条件平方均值越过旧平方根误差

外部输入是 Hooley, *On the Barban–Davenport–Halberstam theorem: XIII*, Acta Arithmetica 94 (2000), Lemma 2, p.66。其同一权写作 \(\Lambda_R\)，给

\[
\sum_{n\le t}L_R(n)^2=t h_R+O(t\sqrt{\log t}),
\qquad1\le R\le t\exp[-(\log t)^{3/5}].
\tag{6.1}
\]

这是无条件粗误差，常数为绝对常数。本文不从 Walker 的 RH 条件 Proposition 1.3 导入更强幂次误差。权、归一化、实参数及来源的对应在 `SOURCE_NOTES.md` 中列明。

以下取 \(X\ge8\)，并令 \(X\) 足够大以进入 (6.1) 的渐近适用范围。固定一个窗口中的 \(R\)，若

\[
R\le X\exp[-(\log X)^{3/5}],
\tag{6.2}
\]

则对整个 \(t\in[X,8X]\) 可统一使用 (6.1)：这里 \(t\exp[-(\log t)^{3/5}]\) 在 \(t\ge8\) 严格递增。令 \(w_x(t)=\Omega_x(t)^2\)。它两端为零，且第 15 轮已算出

\[
\int w_x=xI,\quad
\int w_x\log(t/x)=xI\log2,\quad
\int t|w_x'(t)|dt=4x,
\qquad I=12-16\log2.
\]

Stieltjes 分部积分立即将 (6.1) 转为

\[
\sum_nL_R(n)^2w_x(n)=xIh_R+O(x\sqrt{\log x}),
\quad X\le x\le2X.
\tag{6.3}
\]

若以 \(C_H\) 记 (6.1) 中尚未数值化的绝对常数，则该步误差可明确写为
\(4C_Hx\sqrt{\log(4x)}\)。这里只证明渐近结论，没有声称一个已经认证的数值起点。

对活跃普通素数 \(p>x\ge X>R\)，准确有 \(L_R(p)=h_R\)。故新分解的对角项

\[
D_R(X)=\int_X^{2X}\frac1{x^2}
\sum_n\bigl(L_R(n)-\mathbf1_{n\text{ prime}}\log n\bigr)^2w_x(n)dx
\]

满足

\[
\boxed{
D_R(X)=d\log X+d_0-d(h_R-1)+O(\sqrt{\log X}),
}
\tag{6.4}
\]

其中 \(d=I\log2\)、\(d_0=I(3\log^22/2-\log2)\)。

注意 \(R>\sqrt X\) 时，\(\log t-2h_R\) 可能为负。这里没有沿用第 15 轮那条要求 \(\log X\ge2h_R\) 的误差式；而是分别对 \(\log t\,w_x\) 和 \(2h_Rw_x\) 作绝对支付。Dusart 输入给其累计误差至多

\[
3.965\log2\,
\frac{I+4\log(8X)+8h_R}{\log^2X}
=O(1/\log X).
\tag{6.5}
\]

主误差来自 (6.3)。由于 \(h_R=\log R+c_S+o(1)\)，取 (1.4) 得 (1.5)。更一般，固定 \(0<r<4/5\) 时

\[
D_{\lfloor X^r\rfloor}(X)=d(1-r)\log X+O(\sqrt{\log X}),
\]

并保持观察根误差趋零。五分之一是当前这一组合估计取得的首项，不是最优性或更大范围不可能的证明。

## 7. 对剩余非对角项的含义

令 \(c_{R,n}=L_R(n)-\mathbf1_{n\text{ prime}}\log n\)，
\(K_X(m,n)=\int_X^{2X}\Omega_x(m)\Omega_x(n)x^{-2}dx\)。仍有有限恒等式

\[
\int_X^{2X}F_R(x)^2x^{-2}dx
=D_R(X)+2\sum_{m<n}c_{R,m}c_{R,n}K_X(m,n).
\]

本轮没有把右侧非对角和的正部界成次多项式。真正新增并已支付的是：更长除数范围的确定背景相消、Hooley 无条件平方均值向原核的转移，以及这些误差在连续/整数单侧能量中的准确费用。相对于第 15 轮，它把同一原核可用的带支付对角主系数由 \(d/2\) 降至 \(d/5\)。

证书只核对有限权、同频合并、Bernoulli 有理值及真实整数背景误差；不把有限例子当作 Hooley 渐近起点，也不据此断言 RH。
