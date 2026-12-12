# 单尺度高斯能量、六邻星与两个可测缺陷

对于任意有限圆窗或方窗，考虑两个无需构造插值函数就可定义的量。一个惩罚过短的点对，另一个衡量低频密度与均匀背景的偏差。本稿证明它们的和控制真实六邻星的平方偏差，也控制一切径向 Schwartz 势扣除压力后的能量偏差。反向使用任务固定版本的高斯插值估计。一旦该解析输入成立，**同一个正参数的高斯**就给出双向控制。平稳强度一的点过程若在这个参数取等，几乎必然是一张三角格。非周期确定性点集的取等只迫使大多数局部星接近六角形。

母题 MP-OAI090-TRIANGULAR-UNIVERSAL-OPTIMALITY。接续 [B 的无穷尾与符号](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-OAI7-090-B-20261007-6F2A81.md) 和 [C 的非周期高斯混合](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-OAI7-090-C-20261007-6F2A81.md)。本文为知情研究驱动者 EM-DVR-3EFD0A 的作者推导和有限复算，未经独立审查。冻结外稿仍按 EXTERNAL_SOURCE_RESEARCH_NOT_ADMITTED 处理。仅涉及外部欧氏平面、平方距离和二体势，不转移到原生 X6 或三元更新律。

## 1. 窗、缺陷与主结论

$A$ 为密度一的三角格，最近邻距 $d$ 满足 $d^2=2/\sqrt3$。$\Omega$ 为半径至少一的圆盘或边长至少一的方窗。允许任意中心和方向，边界开闭均可。$X$ 为任意简单局部有限平面点集，$Z=X\cap\Omega$，$N=\#Z$，$\mu_Z=\sum_{x\in Z}\delta_x$，$B_\partial=1+\operatorname{per}(\Omega)$。以 $\widehat f(\xi)=\int f(x)e^{-2\pi i x\cdot\xi}dx$ 为 Fourier 规范，固定 $\rho=d/2$，置

$$
 P=\sum_{x\ne y\in Z}(1-|x-y|^2/d^2)_+^2,\qquad
 S=\int_{|\xi|\le \rho}
 |\widehat{\mu_Z}(\xi)-\widehat{1_\Omega}(\xi)|^2\,d\xi .
$$

$P$ 计有序异点对。$S$ 先在振幅上减去整个窗的均匀背景。两者都不除以点数。以下不需要周期、统一点数界、分离度或窗内密度假设。

对 $x\in X$，若其在整个 $X$ 中的 Voronoi 胞无界或真面数不为六，令 $\sigma_X(x)=1$。否则将六枚面邻向量按环序记为 $v_i$，相邻向量的正角间隔为 $\psi_i$，令

$$
 \sigma_X(x)=\min\left\{1,\ \max_{0\le i<6}
 \left\{\big||v_i|/d-1\big|,\ |\psi_i-\pi/3|\right\}\right\}.
$$

**局部几何。** 有绝对常数使

$$
 \sum_{x\in Z}\sigma_X(x)^2\ll P+S+B_\partial .
 \tag{G}
$$

[证明](geometry.md) 先把每个胞截到半径 $d/\sqrt3$。不相交圆缺的面积给出非负的逐胞余量，并控制和某个正六边形的对称差。方向可以随中心改变。五次及以下的多项式矩都看不见正六边形的朝向，六阶差额由相邻胞的方向传递及一次平方吸收控制。

**径向势。** 对任意实径向 Schwartz 势 $k(z)=K(|z|^2)$，定义晶格每点有序能量、压力和窗内总偏差

$$
 \begin{aligned}
 e_A(k)&=\sum_{v\in A\setminus\{0\}} k(v),\qquad
 p_k=-\sum_{v\in A\setminus\{0\}} |v|^2 K'(|v|^2),\\
 \mathcal D_\Omega(k)&=
 \sum_{x\ne y\in Z} k(x-y)-N e_A(k)-p_k(N-|\Omega|).
 \end{aligned}
$$

无条件有

$$
 |\mathcal D_\Omega(k)|\ll_k P+S+B_\partial .
 \tag{U}
$$

[证明](upper.md) 在近六邻星区域构造足够大的格点坐标。将每个长位移与另一条较短对角线配对，用四边形恒等式把所有壳层的一阶项递归转回最近邻伸长。求和后这正是 Voronoi 面积的一阶项，所以只余压力修正和平方误差。低频项另控制异常大空洞的面积。

**单尺度高斯。** 对 $k_\alpha(z)=e^{-\pi\alpha|z|^2}$，每个固定 $\alpha>0$，在下述插值输入下有

$$
 \tfrac12 g_\alpha(P+S)-C_\alpha B_\partial
 \ \le\ \mathcal D_\Omega(k_\alpha)
 \ \le\ C'_\alpha(P+S+B_\partial),\qquad g_\alpha>0 .
 \tag{1}
$$

[下界证明与 $g_\alpha$ 的显式公式](lower.md) 使用冻结稿模 $36$ 插值的 Schwartz 性、全局符号、精确接触和首格余商的误差界。零频值由对格缩放求导精确等于 $p_{k_\alpha}$。$N-|\Omega|$ 未并入周长，因为密度一不提供收敛速度。[谱列包络与周长常数](collar.md) 给出下界一侧 $C_\alpha$ 的计算公式。特别在 $\alpha=1$ 时有

$
 \mathcal D_\Omega(k_1)\ge0.003(P+S)-2^{30}B_\partial .
$

常数取了便于核验的宽值。几何界及上界一侧的常数没有数值化。

## 2. 取等和适用范围

[极限证明](limits.md) 给出以下推论。

* 同一列密度趋于一的扩张窗上，一个正参数的高斯能量趋于晶格值当且仅当 $(P+S)/N\to0$。此时每个固定径向 Schwartz 势都趋于晶格值。若只知道下极限，沿实现它的子列应用。
* 对平方距离的非零非负完全单调势，若晶格能量有限，还须且只须短于 $d/2$ 的点对对该势的每点贡献趋零。对零点处有界势，这个条件自动成立。文中给出一列极近点对使所有高斯取等、逆幂势能量却发散的点集。
* 对平移平稳且强度一的简单局部有限点过程，单个高斯或上述任一非零混合的期望单位面积能量取等，等价于几乎必然是三角格的刚体像。允许方向和相位随机，无需遍历性。

### 为什么是平方偏差

取 $A_t=\operatorname{diag}(e^t,e^{-t})A$，使一条最近邻边沿第一坐标轴。小 $t>0$ 时，四枚斜邻的相对距离平方为 $(e^{2t}+3e^{-2t})/4=1-t+O(t^2)$，另两枚变长。每点短边代价 $4t^2+O(t^3)$，星偏差为 $\asymp t$。每个固定高斯的每点能量变化也为 $\asymp_\alpha t^2$，可独立验证。若 $\alpha\ge1$，按六重旋转求和，$t^2$ 系数恰为

$$
 \sum_{v\in A\setminus\{0\}}
 e^{-a_v}(a_v^2-2a_v),\qquad a_v=\pi\alpha|v|^2.
$$

事实上，一枚向量的相对长度平方为
$\cosh(2t)+\cos(2\theta)\sinh(2t)$。
在每个六重轨道上 $\cos(2\theta)$ 平均为零、平方平均为 $1/2$，展开即得上式。高斯衰减允许逐项微分。每个 $a_v\ge\pi d^2>2$，故系数严格正。若 $\alpha<1$，一切二维余体积一格的对偶都是其直角旋转，Poisson 把能量差变成倒参数的差乘 $\alpha^{-1}$。所以不可能把同类线性能量控制中的 $\sigma^2$ 统一换成 $\sigma^p$，$0<p<2$。

## 3. 来源、复算与后继

* [前件的双通道有限窗界](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/OAI090_BANDLIMITED_BOUNDARY_DEFECT_LEDGER_20261202_277abdfb.md) 和 [周期局部刚性](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/OAI090_PERIODIC_GAUSSIAN_LOCAL_RIGIDITY_20261202_813f6387.md) 署名为 TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4。前者保留实空间和频率两项非负余量，后者用周期 Euler、删点和 Voronoi 面积给出大参数局部刚性。
* [R47 的方窗与双晶](../../2026-12-05_r47/triangular/README.md) 用无界增长的高斯参数序列得出平稳分类，并给出确定性无周期反例。[前台的有界周期族](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/driver/2026-12-02_portfolio_e37119_rotation4/periodic.md) 已记载 [Faulhuber–Petersen 的周期唯一性](https://arxiv.org/html/2611.06278v1#S1)。本稿使用不同的几何量，取等分类针对平稳过程，压力修正的有限窗比较不限制周期表示族。
* [核验程序](verify.py) 和 [结果](checks.json) 检查圆缺常数、六重矩、四边形递推、近格有序位移、Voronoi 面积和压力一阶系数。在 35 点变形环面上核对 18,900 个带方向位移、13,860 个四边形和 12 个独立面积导数。另检验式 (31) 的数值余量。以有理数和 $\mathbb Q(\sqrt3)$ 中的精确运算为主，不作随机估计。运行

```sh
python3 -B verify.py | cmp - checks.json
```

这些复算只检查有限代数。原预印本的检查器覆盖、无限插值与符号传播没有在此重新验收。下一个可独立处理的问题是把 (G) 的几何常数变为可逐项核验的数值，并收紧 (31) 的周长代价，再用于有限窗的缺陷计数。确定性构型中，零密度界面如何影响刚体方向的长程分布仍需另行研究。
