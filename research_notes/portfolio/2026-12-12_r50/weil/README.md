# 从有限高度零点验证到半宽 $11/4$ 的 Weil 严格正性

在下文的加法坐标中，若复值函数 $f$ 支撑于 $[-11/4,11/4]$，属于对数加权形式域，则

$$
\boxed{\displaystyle Q(f)\ \ge\ \exp(-67\,000\,000\,000)\,\|f\|_2^2.}
$$

证明采用 Platt–Trudgian 已发表的有限高度定理，在 $|\Im\rho|>3\cdot10^{12}$ 处允许偏离临界线的零点。计算只需逐一核验 73 个素数幂的平移在 4096 个区间上的上界，以及一组对数不等式。没有输入任何单个零点的位置。本稿为作者推导与复算，未作独立审查，不推出任意支撑下的正性或 RH。

这个下界很小。它解决的是窗宽覆盖问题。小窗上已有的数值余量仍有价值，特别是 [项目在 $(\log 5)/2$ 处的作者证书](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_notes/driver/2026-12-02_portfolio_e37119_rotation5/weil.md) 给出 $8\cdot10^{-20}$。本稿另走显式公式两侧分工的路线。用同一个整函数滤波器将二次型分成两项。一项从低处已验证的零点获得非负性，只须估计未验证的高处零点。另一项从几何侧的高频伽马因子获得正余量。紧支撑迫使变换在高频留有质量，使该余量能严格盖过两项的误差。

## 1. 形式、口径和引用的定理

先取 $L=11/4$，$f\in C^\infty_c((-L,L),\mathbb C)$，$\|f\|_2=1$。记

$$
 F(z)=\int_{\mathbb R} f(x)e^{izx}\,dx,\qquad
 F^\#(z)=\overline{F(\bar z)},\qquad
 G=F F^\#,\qquad D(t)=\Re\psi(1/4+it/2)-\log\pi .
$$

设 $U$ 是光滑紧支撑函数 $u$ 的同约定傅里叶变换。Riemann–Weil 显式公式为

$$
\mathcal W(U)=\sum_\rho U(z_\rho)
=U(i/2)+U(-i/2)+\int_{\mathbb R} D(t) U(t)\,\frac{dt}{2\pi}
-\sum_{n\ge 2}\frac{\Lambda(n)}{\sqrt n}\big(u(\log n)+u(-\log n)\big),
\quad z_\rho=\frac{\rho-1/2}{i}. \tag{1}
$$

对全部非平凡零点计重数。也可先取 $U$ 的偶部再用偶函数版，因两侧关于反射对称。记 $Q(f)=\mathcal W(G)$。这时 $u(y)=\int f(x+y)\overline{f(x)}\,dx$，实频带上 $G=|F|^2$，素数幂项计 $\log n<2L$，相切端点自相关为零。极项为 $2\Re(F(i/2)\overline{F(-i/2)})$，在偶部为 $2|F(i/2)|^2$，在奇部为 $-2|F(i/2)|^2$。下文保留全部复振幅，按绝对值控制极项，不预设其非负。本式与[原任务交接中的精确公式](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_artifacts/mcp/RS-RH-WEIL-L5-SCHUR-CERT/MCP-c618a61189764f23846a391a08518a1a/b4e672cfedda391b2a4d/RH_L5_EXACT_WEIL_FORM_LI_WINDOW_TRANSFER_20261116.md)只差傅里叶变量反射。亦见 [Zhu v2](https://arxiv.org/abs/2608.24827v2) §§2、6。

用 [Platt–Trudgian, Theorem 1](https://arxiv.org/pdf/2004.09765v1)（[期刊版](https://doi.org/10.1112/blms.12460)）的较弱数值 $H=3\cdot10^{12}$。若 $|\Im\rho|\le H$，则 $z_\rho$ 实。负半轴由共轭对称，实区间 $(0,1)$ 由交错级数知无零点。有限高度计算按已发表定理引用，本次没有重做零点认证。

还需要一个很宽松的高处零点权重界。对 $\rho=\beta+i\gamma$，有 $0<\beta<1$。由完成函数 $\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)/2$ 的 Hadamard 乘积，在 1 和 0 取对数导数之差，得

$$
 \sum_{\rho}\frac{1}{\rho(1-\rho)}
 =\frac{\xi'}{\xi}(1)-\frac{\xi'}{\xi}(0)
 = 2+\gamma_{\rm E}-\log(4\pi)<3.
$$

这里用了 $\xi(1-s)=\xi(s)$、$\psi(1/2)=-\gamma_{\rm E}-2\log 2$ 和 $\zeta$ 在 1 的 Laurent 常数 $\gamma_{\rm E}$。差级数绝对收敛。各项实部均正，且 $|\gamma|\ge1$ 时 $\Re(1/(\rho(1-\rho)))\ge 1/(3\gamma^2)$，因分子至少为 $\gamma^2$，分母至多为 $(\gamma^2+1/4)^2+\gamma^2$。于是

$$
 \sum_{|\gamma|>H}\gamma^{-2}<9. \tag{2}
$$

## 2. 任意紧窗都留下的带外质量

对任意 $B>0$，有

$$
 E_B=\int_{|t|\ge B}|F(t)|^2\frac{dt}{2\pi}
 \ \ge\ \frac1{1+\exp(2LB)}
 \ \ge\ \tfrac12\exp(-2LB). \tag{3}
$$

取上半平面内的平方根 $r(z)=\sqrt{B^2-z^2}$，使其实部正。在 $z=x+iy$、$y>0$ 时，

$$
2(\Re r(z))^2=|B^2-z^2|+B^2-x^2+y^2\ge2y^2.
$$

因此 $G(z)e^{-2Lr(z)}$ 在上半平面无奇点，且用分部积分得到的 $|G(z)|\le C_f(1+|z|)^{-4}e^{2Ly}$ 后，大半圆的积分趋零。平方根在实轴两分支点处连续有界，可绕以趋零小弧。沿实轴取边界值再取实部，得

$$
 \int_{|t|< B} |F(t)|^2e^{-2L\sqrt{B^2-t^2}}\,dt
 =-\int_{|t|\ge B}|F(t)|^2\cos(2L\sqrt{t^2-B^2})\,dt .
$$

左边除以 $2\pi$ 后至少为 $e^{-2LB}(1-E_B)$，右边至多给出 $E_B$，即证 (3)。

## 3. 正滤波与紧支撑

取以下整数及尺度。

$$
\begin{aligned}
 T&=700\,000\,000,& B&=1\,900\,000\,000,\\
 M&=5\,400\,000\,000,& N&=50\,000\,000\,000,\\
 a&=10^{-12},& A&=L+Na=14/5 .
\end{aligned}
$$

记 $s(z)=\sin(az)/(az)$，在零点补值 1，$v=1-s^2$，并将二项式分开

$$
 h(z)=\sum_{k=M}^N {N\choose k}v(z)^k s(z)^{2(N-k)},\qquad
 W(z)=1-h(z)=\sum_{k=0}^{M-1}{N\choose k}v(z)^k s(z)^{2(N-k)}. \tag{4}
$$

实轴上 $0\le h,W\le1$。所有次数虽高，程序无需展开这些多项式。$s$ 是 $[-a,a]$ 上均匀概率的傅里叶变换。于是 $hG,WG$ 都是 $[-2A,2A]$ 上光滑函数的变换，适用 (1)。

更重要的是，几何侧 $h(t)|F(t)|^2$ 可写成一族支撑在 $[-A,A]$ 上的函数的变换模方的正加权平均。令 $U,V$ 为独立的 $[-a,a]$ 上均匀变量，则

$$
 v(t)=\mathbb E[1-\cos(t(U-V))]
 =\mathbb E\left|\sqrt2\sin(t(U-V)/2)\right|^2 .
$$

对每个 $k$，取 $k$ 个独立副本，将 $F$ 乘以这些差分因子及 $s^{N-k}$。每个差分是两个位移绝对值不超过 $a$ 的平移的复线性组合。每个 $s$ 在物理空间卷积一个半宽 $a$ 的概率。因此所得变换均来自所述扩大窗。取模方、期望并以 $\binom Nk$ 加权相加得到 $h|F|^2$。所有求和均有限，各卷积都在有界支撑内，换序也可直接由有限总变差与 $F$ 的快速衰减保证。

令 $C=\binom NM$，$p=12/10^7$，$q=1/(6\,000\,000)$，$K=1/8$，则

$$
\begin{aligned}
 |t|\le T&\quad\Longrightarrow\quad h(t)\le Cq^M,\\
 |t|\ge B&\quad\Longrightarrow\quad h(t)\ge C p^M(1-p)^{N-M},\\
 |h(i/2)|&=|h(-i/2)|\le4Cq^M,\\
 |\gamma|>H&\quad\Longrightarrow\quad
 |W(z_\rho)|\le M C(1+K)^M K^{N-M}(H/|\gamma|)^2 . \tag{5}
\end{aligned}
$$

逐项说明如下。

- $|t|\le T$ 时 $v(t)\le(aT)^2/3<q$。实轴的 $h$ 是 $N$ 次成功率 $v$ 的独立试验至少成功 $M$ 次的概率，对每个 $M$ 元子集求并集上界即可。
- $|t|\ge B$ 时 $v(t)\ge p$。在 $[aB,\pi]$ 上 $\sin x/x$ 单调下降至零，起点值至多 $1-(aB)^2/6+(aB)^4/120$。在 $[\pi,\infty)$ 上绝对值至多 $1/\pi$。用实轴二项概率对成功率的单调性，再只取成功率为 $p$ 时恰好 $M$ 次的一项。
- $s(i/2)=\sinh(a/2)/(a/2)\le\cosh(a/2)\le(1-a^2/4)^{-1}$，故 $|v(i/2)|\le a^2<q$。每个 $s^{2(N-k)}$ 至多为 $e^{Na^2}<2$。求和 $\sum_{k=M}^N\binom Nk a^{2k}$ 的相邻项比至多 $Na^2<1/2$。
- 对离实轴距离不超过 $1/2$ 的 $z_\rho$，有 $|\sin(az_\rho)|\le\cosh(a/2)$，故 $|s(z_\rho)|^2\le K(H/|\gamma|)^2$。因 $2M<N$，所有 $k<M$ 时 $\binom Nk\le C$。在 (4) 中用 $|v|\le 1+K$，保留至少一个衰减因子，得最后一项。

## 4. 扩大窗内的素数幂算子

记 $u_n=\Lambda(n)/\sqrt n$，$d_n=\log n$。在 $J=[-A,A]$ 上，以窗外补零定义

$$
 (Pg)(x)=\sum_{n\ge2} u_n\big(g(x+d_n)+g(x-d_n)\big).
$$

这是有界自伴算子。对非零正权函数 $w$，若 $w$ 与 $1/w$ 都有界，且 $Pw\le Rw$ 几乎处处成立，则 $\langle g,Pg\rangle\le R\|g\|_2^2$。将每对端点 $x,y$ 的交项以
$2|g(x)g(y)|\le |g(x)|^2 w(y)/w(x)+|g(y)|^2 w(x)/w(y)$ 分摊，换元平移即得。这里取

$$
 R=37/2 .
$$

[权重](weight.txt) 为 4096 个正整数，按 $x$ 递增依次赋给 $J$ 中的等长区间，窗外为零。令 $D_0=4096$，$k_n=\lfloor d_n D_0/(2A)\rfloor$。以 $i=0,\ldots,D_0-1$ 编号，若 $x$ 位于区间 $i$，正向平移最多碰到区间 $i+k_n,i+k_n+1$，负向同理。核验如下 4096 条不等式即可，所有越界权重取零。

$$
 \frac{1}{w_i}\sum_{n}u_n\left(\max(w_{i+k_n},w_{i+k_n+1})+
 \max(w_{i-k_n},w_{i-k_n-1})\right)
 \ \le\ 18.493033222\ <\ R. \tag{6}
$$

[整数复算](verify.py) 确认 $\log270<2A<\log271$，在 $2,\ldots,270$ 内按素数逐个生成全部 73 个素数幂。对数先取出 2 的幂，再以 $\log(x/y)=2\operatorname{arctanh}((x-y)/(x+y))$ 算 $1\le x/y\le2$ 的有理包围。令 $S=10^{24}$，前 28 个奇次幂分别向下取整到 $1/S$，尾部由 $2\cdot 3^{-57}/(57(1-1/9))<1/S$ 控制。每个平移除格长后的整数部分都由上下界一致确定。以整数平方根向下包围 $\sqrt n$，将 $u_n$ 向上取整到 $1/S$，再交叉相乘检验 (6)。无须假定平移对齐网格，也无须在网格点采样 $g$。

在 (1) 中对 $hG$ 使用第 3 节的模方分解。每个分量的素数幂项都是 $-\langle g,Pg\rangle$，故总和下界为

$$
 -R Z,\qquad Z=\int_\mathbb R h(t)|F(t)|^2\frac{dt}{2\pi}.
$$

这利用完整支撑上的能量。将 $R$ 当成三角多项式 $\sum_n 2u_n\cos(td_n)$ 的点态上界会出错。这里也未对高频投影后的函数直接施加物理支撑限制。

## 5. 两侧估计合并

实轴上 $D(t)>-7$，因 $\Re\psi(1/4+it/2)\ge\psi(1/4)=-\gamma_{\rm E}-\pi/2-3\log2>-5$，首个不等式来自 digamma 级数各项之差。另有 $|t|\ge4$ 时

$$
 D(t)\ge \log(|t|/(2\pi))-1/|t|.
$$

这是 Zhu v2 引理 3.1 的范围内情形。直接用 Binet 第二公式，在 $z=5/4+it/2$ 时，$\psi(z)-\log z+1/(2z)$ 的积分项绝对值至多 $2(4/(5|t|))\int_0^\infty u/(e^{2\pi u}-1)\,du=1/(15|t|)$，因 $|u^2+z^2|\ge5|t|/4$。再扣除 $1/(2z)$ 及递推到 $z-1$ 所需的 $1/(z-1)$ 的实部，合计额外损失不超过 $7/(2t^2)$。因此 $|t|\ge T$ 时

$$
 D(t)-R>\frac1{50},
$$

用 $\pi<22/7$ 和对数下界即能检验。对任一 $|\Im z|\le1/2$，Cauchy–Schwarz 给 $|G(z)|\le2Le^L<150$。故按 (5) 估极项，低频处的 $D-R$ 相比 $1/50$ 最多损失 26。由 (1) 得

$$
 \mathcal W(hG)
 \ \ge\ Z/50-(26+2\cdot150\cdot4)\,Cq^M . \tag{7}
$$

从零点侧估计另一项。$|\gamma|\le H$ 的各项 $W(z_\rho)G(z_\rho)$ 均为非负实数。若 $z_\rho$ 非实，则 $\rho\mapsto1-\bar\rho$ 把它映到 $\bar z_\rho$，保留重数。$W$、$G$ 均满足 $U^\#=U$，故配对之和为实。对所有 $|\gamma|>H$ 项按绝对值估，由 (2)、(5) 有

$$
 \mathcal W(WG)\ge -150\cdot9H^2 M C (1+K)^M K^{N-M}. \tag{8}
$$

(3)、(5) 给出
$Z\ge\frac12 C p^M(1-p)^{N-M}e^{-2LB}$。
以下指数计算均保留共同因子 $C$，避免计算巨大的二项式。

|估计|依据|
|---|---|
|$p^M(1-p)^{N-M}e^{-2LB}\ge e^{-84\,073\,707\,040}$|$-\log p<13.634$，$-\log(1-p)\le 2p$|
|$q^M\le e^{-84\,240\,000\,000}$|$-\log q>15.6$|
|$(1+K)^M K^{N-M}\le e^{-88\,000\,000\,000}$|$\log 8>2$，$\log(9/8)<1/8$|

共同因子也能带回一部分余量。令 $x=M/N$，对概率 $\binom Nk x^k(1-x)^{N-k}$，由相邻项之比知 $k=M$ 为众数，因此该项至少为 $1/(N+1)$。这给出

$$
 \log C\ge M\log(N/M)+(N-M)\log(N/(N-M))-\log(N+1)
 >17\,108\,319\,975,
$$

其中三项所用的对数界依次为 $>2.225$、$>0.1142$、$<25$。

两种误差前的常数之和小于 $10^{40}$。因此由 $G=hG+WG$ 得

$$
 Q(f)\ge C e^{-84\,073\,707\,040}
 \left(1/100-10^{40}e^{-166\,292\,960}\right)
 \ge \frac C{200} e^{-84\,073\,707\,040}
 \ge e^{-67\,000\,000\,000}.
$$

这一步利用完整形式，已计入无限维函数的带外质量与极项绝对误差。

## 6. 形式域、复算和用途

按齐次性恢复范数。取共同形式域为物理支撑在 $[-L,L]$、满足 $\int\log(2+|t|)|F(t)|^2dt<\infty$ 的 $L^2$ 函数。先用 $r^{-1/2} f(x/r)$、$r\uparrow1$ 使支撑缩进窗内。频域对应 $\sqrt r F(rt)$，在此加权 $L^2$ 中强连续，因 $1/2<r<1$ 时算子范数一致有界，且连续紧支撑函数稠密。再卷以支撑充分小的光滑近似恒等元，由支配收敛在相同范数下逼近。伽马项按上述界与 Stirling 公式连续，极项和有限平移项由支撑内 $L^2$ 范数连续。故结论传至整个形式域，较小窗均以零延拓继承同一下界。无需在非光滑函数上逐项解释零点求和。

在本目录执行 `python3 -B verify.py`，只需 Python 3.9 或更新版本的标准库。程序读取随附权重，逐行证实 (6)，以有理数检查 (5)、(7)、(8) 所用标量及指数。可加 `--rebuild` 从常向量开始，迭代 25 次重建权重并与文件逐字节比较。权重搜索只给候选，验算另按 (6) 逐项取下标。两种方式输出相同，见 [checks.json](checks.json)。程序验证有限算术部分，分析步骤见上文。

- 本稿属于 [EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_task_records/RS-RH-WEIL-L5-SCHUR-CERT/TP2-836A025740E28C349B4D.json) 的知情研究，作者线 Driver EM-DVR-3EFD0A，2026-12-12，子代理 weil 推导与计算。原[任务书](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_tasks/RH_WEIL_L5_SCHUR_CERT_20260909.md)的目标为固定小窗。本次采用另一种全空间证法，不改变正式任务、证书方法要求或接纳状态。
- 参照[此前的边条延拓](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_notes/portable_direct/2026-12-03_r2_weil_strip_plancherel_342b16af.md)与[外部工作的交接记录](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_artifacts/mcp/RS-RH-WEIL-L5-SCHUR-CERT/MCP-c618a61189764f23846a391a08518a1a/b4e672cfedda391b2a4d/RH_L5_POSTHANDOFF_PRIOR_ART_SCOPE_LEDGER_20261116.md)。本证明不以此前的端点矩阵、条带估计或外部窗宽 2 的数值结论为前提。未主张文献优先权。
- 本次核对的公开论文 PDF，Platt–Trudgian arXiv:2004.09765v1 的 SHA-256 为 `3362f66af9fa9373977eee70e2282ec33989d5d8b97e0852df9e32cc25b52885`，Zhu arXiv:2608.24827v2 为 `70332e428dd7ab82a352131787ac3db4b321459f0e12a6765a8ab1e6fbc22026`。前者给固定零点高度输入。后者用于显式公式口径与伽马因子估计。
- 进一步增宽时，扩大窗的素数平移算子范数、滤波器支撑开销和未知零点上的衰减必须联合预算。式 (3) 仅利用了紧支撑，未利用低处零点样值的实际大小。保留部分已验证样值的定量贡献是改善余量的一条方向。
