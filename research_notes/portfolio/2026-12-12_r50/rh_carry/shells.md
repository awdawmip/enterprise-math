# 两壳的端点、有限高度和临界线交叉项

以下 $\log$ 取自然对数。记 $L=\log 2,\ a=\log(3/2),\ B=L-a,\ g=2L-1,\ b=1-g$。用 $\psi(x)=\sum_{m\le x}\Lambda(m),\ E(x)=\psi(x)-x$，保留右连续约定。$\rho=\beta+i\gamma$ 始终表示不同的 ζ 非平凡零点，重数写作 $m_\rho$，正负虚部都计。

## 1. 整数恒等式

沿用[任务书](../../../../research_tasks/RH_BRC_COUNT_CENTERED_CARRY_CLOSURE_20260909.md)的旧群体 $m\le n$，置

$$
 c_m(n)=\lfloor 2n/m\rfloor-2\lfloor n/m\rfloor,\quad
 A_n=\sum_{m\le n}c_m(n),\quad \alpha_n=A_n/n,\quad f(m)=\Lambda(m)-1.
$$

对于 $N\le n<2N$，定义
$$
 J(n)=\sum_{m\le n}(c_m(n)-\alpha_n)f(m),\quad
 U_N(n)=\sum_{N<m\le n}(c_m(n)-\alpha_n)f(m),\quad
 V_N(n)=J(n)-U_N(n).
$$
$J$ 中的 $-1$ 可整行消去。单壳必须保留它，否则得到不同的交叉项。写
$$
 \langle u,v\rangle_N=\sum_{N\le n<2N}u(n)\overline{v(n)}/n^2,\quad
 W(N)=\|J\|_N^2,\quad G(N)=\langle U_N,V_N\rangle_N.
$$
我们讨论的交叉项是 $G$，在 $W$ 中它的系数为 2。$N$ 可取任意正整数。

重用[上壳三角式](../../../portable_direct/RH_CARRY_UPPER_SHELL_TRIANGULAR_OBSERVER_20261202_4ab354b0.md)和[全量传递式](../../../portable_direct/2026-12-03_r1_rhcarry_uniform_spectral_energy_aeced7e8.md)。令 $t_n=\lfloor2n/3\rfloor$，则
$$
 \begin{aligned}
 U_N(n)&=E(\max\{t_n,N\})-E(N)-\alpha_n(E(n)-E(N)),\\
 J(n)&=(1-\alpha_n)E(n)-E(2n)+R_n,\\
 R_n&=\log {2n\choose n}-(A_n+n).
 \end{aligned} \tag{1}
$$
第一行因 $N<m\le n$ 时 $\lfloor n/m\rfloor=1$，进位恰在 $m\le t_n$。第二行因 $n<m\le2n$ 全进位，且所有进位的 $\Lambda$ 权和是 $\log{2n\choose n}$。这些式子既保留上壳在 $N$ 的端点，又给下壳相反的端点。

写 $D(x)=\sum_{m\le x}\lfloor x/m\rfloor$，$\Delta(x)=D(x)-x\log x-(2\gamma_E-1)x$，$\gamma_E$ 为 Euler 常数。由 $A_n=D(2n)-2D(n)-n$ 与 Stirling 公式，
$$
 d_n:=A_n-gn=\Delta(2n)-2\Delta(n),\qquad R_n=-d_n+O(\log(2n)).
$$
Tong 的除数问题均方界 $\int_2^X\Delta(x)^2dx\ll X^{3/2}$ 也给整数样本同阶界，因为每个 $[j,j+1)$ 内光滑主项变动 $O(\log(2j))$。所以
$$
 \|d\|_N+\|R\|_N\ll N^{-1/4}. \tag{2}
$$
这一误差估计直接沿用全量传递前件。下文用到 $|E(y)|\ll y$，在[复算说明](phase.md)中另给了足够的初等常数。

## 2. 保留端点的同时近似

设 $s=\log N,\ I=[0,L),\ u\in I,\ y=Ne^u,\ n=\lfloor y\rfloor$，$h(u)=1_{u\ge a}$，$Z(v)=e^{-v/2}E(e^v)$。对整数行作等距嵌入
$$
 (\mathcal D_N w)(u)=\sqrt y\,w(n)/n,\qquad
 \int_I\mathcal D_N w\,\overline{\mathcal D_N z}\,du=\langle w,z\rangle_N.
$$
令 $p=\sqrt2,\ r=\sqrt{2/3}$。则两行各自的 $L^2(I)$ 误差均为 $O(N^{-1/4})$，
$$
 \begin{aligned}
 \mathcal D_N U_N&=h r Z(s+u-a)-gZ(s+u)+(g-h)e^{-u/2}Z(s)+\mathrm{err}_1,\\
 \mathcal D_N V_N&=Z(s+u)-p Z(s+u+L)-h r Z(s+u-a)
                 -(g-h)e^{-u/2}Z(s)+\mathrm{err}_2 .
 \end{aligned} \tag{3}
$$
带 $h$ 的移位只在 $h=1$ 时取值。由 (2)，把 (1) 右侧的 $\alpha_n$ 换成 $g$，对 $E(n)$ 和 $E(N)$ 的联合代价都是 $O(N^{-1/4})$。其余项先把 $\sqrt y/n$ 换成 $1/\sqrt y$，代价 $O(N^{-1/2})$。参数相差有界的两个 $E$ 值相差 $O(\log(2N))$。尤其
$$
 E(\max\{t_n,N\})-E(N)
 =h\,[E(2y/3)-E(N)]+O(\log(2N)).
$$
这里一起处理了 $h$ 跳变时的两个端点。若把它们分别截断，在奇数 $N$ 上会多出半格。全量减去上壳即为第二行。

**端点的显式补偿。** 设 $U_*,V_*$ 表示 (3) 右侧去掉误差及所有 $Z(s)$ 端点后的函数。端点 $D_s=(g-h)e^{-u/2}Z(s)$ 在两行以相反符号出现，且
$$
 \|D_s\|^2=K Z(s)^2,\qquad K=g^2/3+b^2/6.
$$
加端点后的内积等于 $\langle U_*,V_*\rangle+\langle D_s,V_*-U_*\rangle-K Z(s)^2$。两壳平方和恰好补回这部分变化的负二倍。这个抵消发生在计算总能量之前，未要求 $E(N)/\sqrt N$ 有界。

## 3. 无条件的有限高度

分别以
$$
 Z_T(v)=-\sum_{|\gamma|\le T}\frac{m_\rho}{\rho}e^{(\rho-1/2)v}
$$
替换 (3) 中随 $u$ 变化的三种 $Z$，固定值 $Z(s)$ 仍用原整数端点。称所得两行 $U_T,V_T$。下列估计对所有充分大整数 $N$ 成立。设
$$
 x=\log N,\qquad D=(x/\log x)^{1/3},\qquad
 T_0=\sqrt N\,e^{-D/1000}.
$$
则对所有 $T\ge T_0$，有
$$
 \|\mathcal D_N U_N-U_T\|+\|\mathcal D_N V_N-V_T\|
 \ll e^{-D/5000}. \tag{4}
$$
在此结论中没有假设 RH。它控制行向量范数。因而 $|\sqrt{W(N)}-\|U_T+V_T\||$ 有同一上界，$|G(N)-\langle U_T,V_T\rangle|$ 的上界要再乘 $O(1+\|U_T\|+\|V_T\|)$。端点随两行相加严格消失。

**证明。** 对任一有限零点子集 $\mathcal A$，及固定有界窗 $0\le w\le 2L$，有
$$
 \int_0^{2L}\left|\sum_{\rho\in\mathcal A}\frac{m_\rho}{\rho}
    e^{(\rho-1/2)(s+w)}\right|^2dw
 \ll \sum_{\rho\in\mathcal A}
 m_\rho\log(2+|\gamma|)\frac{N^{2\beta-1}}{|\rho|^2}. \tag{5}
$$
用一个固定光滑紧支撑非负函数覆盖窗。对任一对频率，实部权 $e^{(\beta+\beta'-1)w}$ 的头两阶导数一致有界。两次分部积分得 $O((1+|\gamma-\gamma'|)^{-2})$。按虚部的单位段分组，记各段绝对系数和为 $B_j$，卷积界给 $O(\sum_j B_j^2)$。每段计重数仅有 $O(\log(2+|j|))$ 项，这是 Riemann–von Mangoldt 公式的直接推论。用 Cauchy–Schwarz 得 (5)。因此任意 $T\ge2$ 的高尾范数先有
$O(\sqrt N\log(2T)/\sqrt T)$。对每个固定窗，这给局部 $L^2$ 收敛。经典对称显式公式在素数幂的跳点外识别极限为 $Z(v)$ 减去
$$
 e^{-v/2}\big[-\log(2\pi)-\tfrac12\log(1-e^{-2v})\big].
$$
这个光滑修正从 $s=\log N$ 起的窗范数为 $O(N^{-1/2})$，在 $s=0$ 的对数奇性也局部平方可积。用 $L^2$ 收敛子列的几乎处处收敛即可识别，两种极限没有交换的假设。

对 (4)，高度 $>N^2$ 直接使用粗尾界。剩下按 $M<|\gamma|\le2M$ 从 $T_0$ 倍增到 $N^2$，允许裁切。两项外部输入如下。

* 对 $3/5\le\sigma\le1$，$\#\{\beta\ge\sigma,|\gamma|\le 2M\}\ll M^{A(1-\sigma)}$，$A=2401/1000$，均计重数。取 [Maynard 博士论文命题 2.9 和式 (2.4.2)，印刷页 14](https://ora.ox.ac.uk/objects/uuid%3A3bf4346a-3efe-422a-b9b7-543acd529269/files/m974d52162ce264f85c240598419ddbfe#page=19) 中一个固定模的主特征。其附加欧拉因子在 $\Re s>0$ 无零点。下段只用放宽后的 $A=3$。
* 对此高度范围，$1-\beta\ge D/(200x)$，由 [Mossinghoff、Trudgian 和 Yang 定理 1.1](https://arxiv.org/pdf/2212.06867v1#page=2) 的常数 $55.241$ 得出。实际上 $\log(2N^2)\le 3x,\ \log\log(2N^2)\le2\log x$，且 $55.241\cdot 3^{2/3}2^{1/3}<200$。

在每个高度段，$\beta<3/5$ 的零点对 (5) 右侧至多贡献 $O(x^2 N^{1/5}/M)$。其余按实部宽 $1/x$ 分层，左端点为 $\sigma$，记 $\nu=1-\sigma$。非空层有 $\nu\ge D/(200x)$，贡献
$$
 \ll x N^{1-2\nu}M^{-2+3\nu}
 \le x\exp\big(-\nu x/2+2D/1000\big)
 \le x e^{-D/2000}.
$$
实部层宽造成的 $e^2$ 已计入常数。全部分层数 $O(x^2)$，求和后开方可吸收固定对数幂，因 $D/\log x\to\infty$。再合并 (3) 得 (4)。

## 4. 把未控部分缩到少于 $N^{0.226}$ 个模态

对 $\beta\ge 1/2$ 定义
$$
 d(\beta)=
 \begin{cases}
 1,&\beta<3/5,\\
 (2401/1000)(1-\beta),&\beta\ge3/5 ,
 \end{cases}\qquad
 \mathcal B_N=\{\rho:\beta>1/2,\quad
 N^{2\beta-1}>(2+|\gamma|)^{2-d(\beta)}\}.
$$
这个集合有限。用 $\|\cdot\|$ 表示 $L^2(I)$ 范数。无条件有
$$
 \left|\sqrt{W(N)}-
 \left\|\sum_{\rho\in\mathcal B_N}
 \frac{m_\rho(2^\rho-b)}{\rho}N^{\rho-1/2}e^{(\rho-1/2)u}\right\|\right|
 \ll (1+\log N)^2,\qquad
 \sum_{\rho\in\mathcal B_N}m_\rho\ll N^{0.226}. \tag{6}
$$
所以原题固定对数幂界只剩下这一个有限**带符号**和的范数界。这个筛选依赖零点的位置。不能据有限核验高度断言 $\mathcal B_N$ 在全部尺度为空。

先注意 $\nu=1-\beta$ 时 $d(\beta)\le 3\nu$，故入选必有 $2+|\gamma|<\sqrt N$。对未选的 $\beta\le1/2$，(5) 右侧全和一致有界。对 $\beta>1/2$，高度 $>N^2$ 已处理。其余按 $Q=2+|\gamma|\in[M,2M)$ 和上述宽度 $1/x$ 的实部层分组，实部在 $3/5$ 处分开，$x=\log N$。若层内有未选零点，则
$$
 N^{2\sigma-1}\ll M^{2-d(\sigma)}.
$$
这里使用同一段内 $d$ 的变化 $\ll 1/x$ 且 $\log M\ll x$。该层总重数 $\ll x M^{d(\sigma)}$，由 (5) 得每层 $O(x^2)$，全部 $O(x^4)$。全量行中模态乘数 $2^\rho-b$ 一致有界。由 (3) 得 (6) 的范数界。

若层内有入选零点，则 $M^{2-d(\sigma)}\ll N^{2\sigma-1}$。所以总重数至多
$$
 O\left(x^3 N^{\sup_\sigma (2\sigma-1)d(\sigma)/(2-d(\sigma))}\right).
$$
对 $\sigma<3/5$ 指数至多 $1/5$。其余写 $A=2401/1000$，求 $A\nu(1-2\nu)/(2-A\nu)$ 的最大值，驻点 $\nu=1/(2+\sqrt{4-A})$，最大值 $(2-\sqrt{4-A})/(2+\sqrt{4-A})<0.226$。严格余量吸收 $x^3$。这一步只减少未控模态数，尚未给其和的小能量估计。

## 5. 临界线逐模符号和原算术的对数平均

对每个临界线上的不同零点 $\rho=1/2+i\gamma$，定义
$$
 \begin{aligned}
 T_\rho(u)&=(g-h(2/3)^\rho)e^{i\gamma u}+(h-g)e^{-u/2},\\
 S_\rho(u)&=(2^\rho-b)e^{i\gamma u}-T_\rho(u),\\
 C_\rho&=\Re\int_0^L T_\rho(u)\overline{S_\rho(u)}\,du .
 \end{aligned}
$$
[相位不等式和精确证书](phase.md)给出**无条件逐模界 $C_\rho<-1/61$**。这里的 $h=1_{u\ge a}$。$e^{-u/2}$ 这一项来自真的上壳端点。

**对原算术交叉项的条件结论。** 若 RH 成立，则
$$
 \lim_{X\to\infty}\frac1{\log X}\sum_{N\le X}\frac{G(N)}{N}
 =\sum_\rho\frac{m_\rho^2 C_\rho}{|\rho|^2}
 <-\frac1{61}\sum_\rho\frac{m_\rho^2}{|\rho|^2}<0 . \tag{7}
$$
此外存在绝对常数 $\delta>0$，使 $G(N)<-\delta$ 的正整数集合有严格正的下对数密度。这里 $N$ 走遍整数，包括重叠的窗，结论不涉及每个单独窗的符号，也没有把左边偷换成 $N=2^k$ 的离散平均。

**证明。** 以连续 $s\ge0$ 取 $N=\lfloor e^s\rfloor$，把 (3) 中参数 $\log N$ 换为 $s$。对应的 $E$ 自变量变化有界，归一化因子相对变化 $O(1/N)$，故附加代价 $O(\log(2N)/\sqrt N)$。在 RH 下 (5) 给任意长度 $2L$ 的窗
$$
 \|Z-Z_T\|_{L^2([s,s+2L])}\ll \log(2T)/\sqrt T+e^{-s/2}.
$$
$s=0$ 附近的对数奇性用绝对常数覆盖。即使在 (3) 中直接把**端点** $Z(s)$ 换成 $Z_T(s)$，按 $ds/R$ 在 $[0,R]$ 的均方根误差仍为 $O(\log(2T)/\sqrt T+R^{-1/2})$，把 $s$ 分成上述固定长度窗即可。这一步只在平均后使用，没有假设点态截断一致。

因此两行在 $[0,R]\times I$、测度 $ds\,du/R$ 上分别由
$$
 \sum_{|\gamma|\le T}\frac{m_\rho}{\rho}e^{i\gamma s}T_\rho(u),
 \qquad
 \sum_{|\gamma|\le T}\frac{m_\rho}{\rho}e^{i\gamma s}S_\rho(u)
$$
逼近，$L^2$ 误差均为 $O(\log(2T)/\sqrt T+R^{-1/2})$。各行的 $L^2$ 范数一致有界，故交叉项的 $L^1(ds/R)$ 误差同阶。固定 $T$，先令 $R\to\infty$，差频 $\gamma-\gamma'\ne0$ 的项消失，再令 $T\to\infty$。重零先合并再平方。由单位段计数及 $C_\rho=O(1)$，级数绝对收敛。连续平均给整数权 $\log(1+1/N)$。在 RH 下有经典界 $E(x)\ll\sqrt x\,\log^2(2x)$，由 (1)、(2) 得 $|G(N)|\ll\log^4(2N)$。故可换为 $1/N$ 并丢掉尾部残窗，得到 (7)。

记 (7) 的右边为 $-c$，$c>0$。固定充分大的 $T$，使近似交叉项 $G_T^*(s)$ 的平均绝对误差上极限小于 $c/4$，其中两行都取刚才的有限和。它有逐点上界 $|G_T^*|\le M_T<\infty$。在 $G(N)\ge-c/4$ 的部分，$-G(N)\le c/4$，在其余部分用 $M_T+|G_T^*-G|$。因此后者下对数密度至少 $c/(2M_T)>0$。这一论证排除了只有零密度尖峰造成整个负均值的情形。

**无条件保留的范围。** 只取临界线上的零点建立上述两行的 $L^2$ 极限，不需要 RH。其交叉平均是 (7) 右侧限制到该线的和。真实算术的离线贡献尚未消去。(4)、(6) 仍无条件成立。用临界线投影代替原上下壳来宣告原题闭合会遗漏这部分。
