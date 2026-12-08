# 完整固定因子层的整生成函数与系数求和

日期：2026-12-08。作者：`/root/layer_generating`，根作者组既有
EM-DIRECT-E7559A / TASK_RESEARCH 的科研分支。本文是数学推导与作者计算核对，
不是独立 Review 或形式化检查器结果。固定前驱 Source 为
`e9bc54b41c00bf6def246ab8fcdaa30d30e6338d`。

## 1. 定义与本分支的结论

令 \(0<r<1\)，\(\alpha_i>0\)，\(\sum_{i=1}^j\alpha_i=1\)。定义

\[
V_j(r;\alpha)=\sum_{S\subseteq[j]}(-1)^{|S|}
\left(r-\sum_{i\in S}\alpha_i\right)_+,
\qquad
c_j(r)=\frac1{j!}\int_{\Delta_{j-1}}
\frac{V_j(r;\alpha)}{\alpha_1\cdots\alpha_j}\,d\alpha_1\cdots d\alpha_{j-1}.
\tag{1.1}
\]

其中 \(c_1(r)=r\)，积分使用消去 \(\alpha_j\) 的标准单纯形坐标；
\(1/j!\) 保留无序、互异素因子集合的准确归一化。根证明将这些系数与
每个固定 \(j\) 的全部实际粗素因子源层连接。本分支独立证明它们的
精确解析求和：

\[
\boxed{
\mathscr C(w,r):=\sum_{j\ge1}c_j(r)w^j
=\frac{\sin\pi w}{\pi}\int_0^r
\left(\frac{1-t}{t}\right)^w dt,
\qquad \Re w<1.}
\tag{1.2}
\]

右端的实正底数采用实对数定义复幂。
其延拓是 \(w\) 的整函数，且

\[
\boxed{\mathscr C(w,r)=w+\mathscr C(-w,1-r).}
\tag{1.3}
\]

因此全部级数在任意有限 \(w\) 处绝对收敛；对整数 \(m\ge1\)，

\[
\mathscr C(m,r)=m,\qquad \mathscr C(-m,r)=0.
\tag{1.4}
\]

尤其

\[
\boxed{\sum_{j\ge1}c_j(r)=1,\qquad
\sum_{j\ge2}c_j(r)=1-r,}
\tag{1.5}
\]

\[
\boxed{\sum_{j\ \mathrm{even}}c_j(r)=\tfrac12,\qquad
\sum_{j\ge3,\ j\ \mathrm{odd}}c_j(r)=\tfrac12-r.}
\tag{1.6}
\]

公式 (1.6) 中的 even/odd 仅表示指标奇偶；其证明是将
\(\mathscr C(1,r)\) 与 \(\mathscr C(-1,r)\) 相加、相减。
这些是极限主系数的恒等式，不是把 \(j\to\infty\) 与实际素数和的
\(X\to\infty\) 直接交换。

## 2. 奇异面的可积性与固定层变换

配对只在一个指定指标上不同的两个子集，利用 \(u_+\) 的一阶 Lipschitz
界，得到

\[
|V_j(r;\alpha)|\le2^{j-1}\min_i\alpha_i.
\tag{2.1}
\]

故 (1.1) 绝对收敛。一个直接的有限上界如下：将单纯形按最小坐标与最大
坐标的有序位置分成至多 \(j(j-1)\) 区域；设最小值为 \(m\)，最大坐标至少
\(1/j\)，消去最大坐标。于是

\[
\int_{\Delta_{j-1}}\frac{\min_i\alpha_i}{\prod_i\alpha_i}d\alpha
\le j^2(j-1)\int_0^{1/j}\bigl(\log(1/m)\bigr)^{j-2}dm<\infty.
\tag{2.2}
\]

固定 \(j\ge2\) 时，这也给出 \(c_j(r)\) 的连续性和有界性。把定义扩展到
\(r\ge0\)：当 \(r\ge1\) 时有限差分中所有截断已经消失，故 \(c_j(r)=0\)
对 \(j\ge2\) 成立；\(c_1(r)=\min(r,1)\)。

对 \(t>0\) 定义

\[
I_j(t,r)=\frac1{j!}\int_{\substack{\alpha_i>0\\\sum\alpha_i=t}}
\frac{V_j(r;\alpha)}{\prod\alpha_i}d\alpha_1\cdots d\alpha_{j-1}.
\tag{2.3}
\]

齐次换元给出 \(I_j(t,r)=c_j(r/t)\)。对 \(u,v>0\)，先对截断线性函数
计算 \(r\) 的 Laplace 变换：

\[
\int_0^\infty e^{-vr}V_j(r;\alpha)dr
=\frac1{v^2}\prod_{i=1}^j(1-e^{-v\alpha_i}).
\tag{2.4}
\]

(2.1)–(2.2) 保证原带符号积分的绝对可积性，允许 Fubini；
变换后的各因子非负。再对总量 \(t\) 积分，得到

\[
\begin{aligned}
\int_0^\infty\int_0^\infty e^{-ut-vr}I_j(t,r)drdt
&=\frac1{j!v^2}
\left[\int_0^\infty\frac{e^{-ua}(1-e^{-va})}{a}da\right]^j\\
&=\boxed{\frac{\log(1+v/u)^j}{j!v^2}.}
\end{aligned}
\tag{2.5}
\]

最后一步可直接将被积函数写成
\(\int_u^{u+v}e^{-qa}dq\)，再交换两个非负积分而得。
因此此处没有先假定无限层级数可以穿过奇异单纯形积分。

## 3. 候选解析函数具有同一固定阶变换

在 \(0<w<1\) 先作实参数计算。定义

\[
D(w;t,r)=\frac{\sin\pi w}{\pi}
\int_0^{\min(r/t,1)}\left(\frac{1-a}{a}\right)^w da.
\tag{3.1}
\]

其双变换为

\[
\frac{\sin\pi w}{\pi v}
\int_0^1\frac{a^{-w}(1-a)^w}{u+va}da.
\tag{3.2}
\]

为准确求出最后积分，令 \(b=a/(1-a)\)，并作部分分式分解：

\[
\frac1{(1+b)(u+(u+v)b)}
=\frac1v\left(\frac1{b+u/(u+v)}-\frac1{b+1}\right).
\tag{3.3}
\]

Euler beta 积分与 Gamma 反射公式给

\[
\int_0^\infty\frac{b^{-w}}{b+d}db
=\frac{\pi d^{-w}}{\sin\pi w},\qquad d>0, 0<w<1.
\tag{3.4}
\]

这些外部标准恒等式的适用域已核对于 NIST DLMF §5.12.1、§5.12.3
和 §5.5.3；其具体代数应用在 (3.3)–(3.5) 完整列出。
于是 (3.2) 恰为

\[
\boxed{\frac{(1+v/u)^w-1}{v^2}.}
\tag{3.5}
\]

对任意 \(0<\rho<1\)，当 \(|w|\le\rho\) 时 (3.1) 的积分一致受
\(\int_0^1[a(1-a)]^{-\rho}da\) 控制。因此可对 \(w\) 在零点展开并逐阶
取双变换；(3.5) 的第 \(j\) 个 Taylor 系数恰为 (2.5)。
对两个有界连续函数依次使用一维 Laplace 变换唯一性，得到第 \(j\) 个
Taylor 系数正是 \(I_j(t,r)\)。再取 \(t=1,0<r<1\)，即得 (1.2)。
唯一性的标准适用条款见 NIST DLMF §1.14(iii)，题为 Uniqueness 的段落。

这里完成的是每个固定阶的识别，然后由解析函数得到无限级数；未对
未证明绝对收敛的原始 \(j\) 层积分先行求和。

## 4. 整延拓与反射

在 \(-1<\Re w<1\) 中，两个端点都可积，且

\[
\begin{aligned}
\mathscr C(w,r)-\mathscr C(-w,1-r)
&=\frac{\sin\pi w}{\pi}\int_0^1t^{-w}(1-t)^w dt\\
&=\frac{\sin\pi w}{\pi}\Gamma(1-w)\Gamma(1+w)=w.
\end{aligned}
\tag{4.1}
\]

原积分给出半平面 \(\Re w<1\) 上的全纯函数；

\[
w-\frac{\sin\pi w}{\pi}
\int_0^{1-r}\left(\frac{t}{1-t}\right)^w dt
\tag{4.2}
\]

给出半平面 \(\Re w>-1\) 上的全纯函数。二者在交集相同，且两个半平面
覆盖整个复平面。这就直接构造了整延拓，无须只凭形式抵消 Mellin 极点。

负整数 \(-m\) 处原积分有限而正弦为零，故 \(\mathscr C(-m,r)=0\)。
正整数处用 (1.3) 得 \(\mathscr C(m,r)=m\)。因 Taylor 级数整收敛，
(1.4)–(1.6) 都是绝对收敛级数的合法取值。

补集代换还直接给出几何层反射

\[
V_j(r;\alpha)=(-1)^jV_j(1-r;\alpha),\qquad j\ge2,
\tag{4.3}
\]

它与生成函数反射逐系数一致。特别是

\[
c_{2m+1}(1/2)=0\quad(m\ge1).
\tag{4.4}
\]

这只消除这些层的 \(X\) 主项；实际较低阶项必须另行支付。

## 5. 可计算的绝对层尾

令

\[
\ell_r=\left|\log\frac r{1-r}\right|,\qquad
\tau_r=\sqrt{\pi^2+\ell_r^2},\qquad K_r=\frac{\max(r,1-r)}\pi.
\tag{5.1}
\]

当 \(\Re w\le0\) 使用原积分，当 \(\Re w\ge0\) 使用 (4.2)，得到

\[
|\mathscr C(w,r)|\le |w|+K_r
\exp\bigl(\pi|\Im w|+\ell_r|\Re w|\bigr).
\tag{5.2}
\]

因而对任意实数 \(R>1\)，圆周 Cauchy 系数界给

\[
|c_j(r)|\le\frac{R+K_re^{\tau_rR}}{R^j},\qquad
\boxed{\sum_{j>J}|c_j(r)|\le
\frac{R+K_re^{\tau_rR}}{(R-1)R^J}.}
\tag{5.3}
\]

固定 \(r\) 时令 \(R\) 随 \(J\) 增长，这强于任一预先固定的几何衰减。
同时 (5.3) 在任何固定闭区间 \(r\in[\varepsilon,1-\varepsilon]\) 上一致。

在本项目实际使用的 \(r=2/3\) 下，严格有
\(K_r<2/9\)、\(\tau_r<13/4\) 和 \(e<68/25\)。
脚本全部使用有理数，分别取 \((J,R)=(16,4),(32,8),(64,16)\)，认证：

| 保留到层 \(J\) | \(\sum_{j>J}|c_j(2/3)|\) 的严格上界 |
|---:|---:|
| 16 | \(10^{-5}\) |
| 32 | \(8.1\times10^{-20}\) |
| 64 | \(10^{-55}\) |

其中 \(J=32\) 实际有理上界小于
\(7.973\times10^{-20}\)。没有用浮点误差估计替代以上不等式。

## 6. 低阶识别与真实算术用途

在零点展开 (1.2)，得到

\[
c_1(r)=r,\qquad c_2(r)=-r\log r-(1-r)\log(1-r),
\tag{6.1}
\]

\[
c_3(r)=\frac12\int_0^r\log^2\frac{1-t}{t}\,dt-\frac{\pi^2r}{6},
\tag{6.2}
\]

\[
c_4(r)=\frac16\int_0^r\log^3\frac{1-t}{t}\,dt
-\frac{\pi^2}{6}\,c_2(r).
\tag{6.3}
\]

还有全部固定层对截断参数的精确敏感度。置
\(\ell(r)=\log((1-r)/r)\)，则

\[
\boxed{c_j'(r)=
\frac{\operatorname{Im}\!\left[(\ell(r)+i\pi)^j\right]}{\pi j!}
\qquad(j\ge1).}
\tag{6.3a}
\]

证明只需对 (1.2) 的上端点求导：
\(\partial_r\mathscr C(w,r)=e^{w\ell(r)}\sin(\pi w)/\pi\)。
比较其 Taylor 系数便得 (6.3a)，没有引入新的素数渐近假设。
特别地 \(c_3'(1/2)=-\pi^2/6\)，与本轮平方根截断的实际下一项相接。

(6.1) 恢复前驱完整半素数熵系数；(6.2) 由本轮 triprime 分支从截断
单纯形再次独立导出。二者是作者组交叉核对，不是独立 Review。

本轮根证明已经给出每个固定 \(j\ge2\)、均匀于 \(t\in[1/2,2]\) 的实际源结论

\[
\frac{A_j(Xt)}{Xt}=2\log2\,c_j(r)+o_j(1),
\tag{6.4}
\]

在已付的实际 \(r=2/3\) 家族，前驱还已给出完整实际合数源的估计
\(A(Xt)/(Xt)=2\log2(1-r)+o(1)\)。因此固定 \(J\) 的准确余层
\(A_{>J}=A-\sum_{j=2}^J A_j\) 无条件满足

\[
\frac{A_{>J}(Xt)}{Xt}
=2\log2\sum_{j>J}c_j(r)+o_J(1).
\tag{6.5}
\]

本项目已保存的完整源估计与费用覆盖实际 \(r=2/3\) 家族；
对其他 \(r\)，此处 (6.5)–(6.6) 以相应完整源估计为额外前提。

所以本分支真正允许的量词顺序是

\[
\boxed{\lim_{J\to\infty}\limsup_{X\to\infty}
\sup_{1/2\le t\le2}\left|\frac{A_{>J}(Xt)}{Xt}\right|=0.}
\tag{6.6}
\]

(5.3) 给其中外层 \(J\) 的显式系数尾。可是 (6.4) 的阈值和误差仍可能
依赖 \(j\)；本分支没有给出 \(J=J(X)\) 的真实均匀算术误差。
即使固定 \(J=32\) 后的线性系数小于 \(10^{-19}\)，它仍然乘以 \(X\)，
不能由此得到所需次多项式联合能量、负例数量节省或 RH。

## 7. 新执行与范围

先记录 `TASK_RECORD.md` 中的新预测，再执行 `--probe-only`。
三个新有界级数比较全部通过：

* \(\mathscr C(1/2,1/2)=1/4+1/(2\pi)\)；
* \(\mathscr C(-1/2,1/2)=-1/4+1/(2\pi)\)；
* \(u=v=1,w=1/2\) 的 Stieltjes 积分等于 \(\sqrt2-1\)。

前两项使用截断不完全 beta 的二项式级数，后者使用中心化分母的几何级数，
与闭式独立比较；全部保留确定的尾界。随后认证 (5.3) 的三个层尾。
本分支没有查询新素数、零点、原 \(G\) 节点，也没有重跑前驱程序。

## 外部标准输入

1. NIST DLMF [§5.12](https://dlmf.nist.gov/5.12)，公式 5.12.1、5.12.3：
   Euler beta 积分及其 Gamma 表示；本证明只在所要求的正实部区域先使用。
2. NIST DLMF [§5.5](https://dlmf.nist.gov/5.5)，公式 5.5.1、5.5.3：
   Gamma 递推与反射，应用为 \(\Gamma(1-w)\Gamma(1+w)=\pi w/\sin\pi w\)。
3. NIST DLMF [§1.14(iii)](https://dlmf.nist.gov/1.14#iii)，Uniqueness 段落：
   连续函数的 Laplace 变换唯一性。本文使用的函数有界，所有正实参数变换收敛。
