# 三角格的方向分布允许怎样的极限，第一圈衍射能截下多少

母题 `MP-OAI090-TRIANGULAR-UNIVERSAL-OPTIMALITY`。2026-12-13，R50，知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究。只用外部欧氏平面。全部几何、极限及实现定理独立于外部高斯插值稿。由**一个**高斯参数取等反推几何的方向，仍以先稿列出的解析输入为条件。未独立审查、准入或执行原任务。

**结论。** 在密度趋于一的扩张圆窗或方窗中，只要近于违背三角格最小间距的平方代价为每点 $o(1)$，任意局部极限都是不同方向的三角格混合。低频偏差在第一倒格壳层以内自动消失。**朝向的极限分布可以是任意概率分布**，也可以没有唯一极限。把所有趋于无穷的尺度一起考虑，方向分布的聚点集恰可取任意非空紧连通集。

第一圈倒格点上还有一个单独的自由度。即使微观极限是唯一方向的完整三角格，有限窗衍射先截到闭圆再取极限，仍可只留下这一圈中指定的一对对跖点，或留下每对各自指定的比例。下面同时分类方向分布与截取结果。

## 1　有限窗的无条件界

令 $d^2=2/\sqrt3$，$A$ 为沿横轴有最短向量的密度一三角格，$A_\theta$ 为其旋转，$\Theta=\mathbf R/(\pi/3)\mathbf Z$。$X$ 为简单局部有限平面点集，$\Omega$ 为半径至少一的圆窗或边长至少一的方窗，位置方向任意。写 $Z=X\cap\Omega$，$N=\#Z$，$V=|\Omega|$，$\mu_Z=\sum_{x\in Z}\delta_x$，$\lambda_\Omega=1_\Omega\,dx$。用有序异点对，定义

$$
 \begin{aligned}
 P&=\sum_{x\ne y\in Z}(1-|x-y|^2/d^2)_+^2,\\
 T&=P+\sqrt{NP}+(V-N)_++1+\operatorname{per}(\Omega),\\
 S_r&=\int_{|\xi|\le r}|\widehat{\mu_Z-\lambda_\Omega}(\xi)|^2\,d\xi ,
 \qquad \widehat f(\xi)=\int f(x)e^{-2\pi i x\cdot\xi}\,dx .
 \end{aligned}
$$

对每个 $0<r<d$ 有
$$
                 |N-V|\ll T,\qquad S_r\ll(d-r)^{-8}T.               \tag{1}
$$

在固定 $r$ 下，密度趋于一时右边的 $\sqrt{NP}$ 项一般不能换成更小阶。除此之外，对每个中心可以指定一个角度 $\theta_x\in\Theta$，同时控制局部构型和非径向二体势。任意 Schwartz 测试函数 $f$ 满足

$$
 \left|\sum_{x,y\in Z}f(y-x)-\sum_{x\in Z}\sum_{p\in A_{\theta_x}} f(p)\right|
 \ll T\,\sup_z(1+|z|)^8\big(|f(z)|+|\nabla f(z)|\big).               \tag{2}
$$

这里两边均含对角项。[局部估计与最优量级](local.md)还给出带中心的构型和在平面随机取观察点的构型的误差界。证明先从截断胞面积求**一次**几何偏差，再在近正六边形区域逐步匹配格点，最后用 (2) 控制有限窗 Fourier 量。没有假设 $X$ 的最小间距或统一局部点数界。

## 2　极限和量词

若 $N/V\to1$，窗大小趋于无穷，则 $P/N\to0$ 与下列两项分别等价。

* 对所有固定 $\alpha>0$，高斯 $e^{-\pi\alpha |z|^2}$ 的每点有序异点对能量趋于 $A$ 的每点能量。
* 存在 $\alpha_i\to\infty$ 和同一个有限 $C$，对每个固定 $i$，上述窗能量上极限不超过 $C e^{-\pi\alpha_i d^2}$。

若只给定一个正参数的高斯取等，须另假设[先稿下界的插值输入](../triangular/lower.md)，方可由该下界推出 $P/N\to0$。反方向无此依赖。一般非零完全单调势在格能量有限时，$P/N\to0$ 之外，还要核对极近点对的该势能量。见[极限与高阶统计](laws.md)。

记经验角分布 $\nu_\Omega=N^{-1}\sum_{x\in Z}\delta_{\theta_x}$。定义有限窗自相关、衍射、扣背景后的衍射

$$
 G_\Omega=V^{-1}\sum_{x,y\in Z}\delta_{y-x},\qquad
 I_\Omega=V^{-1}|\widehat{\mu_Z}|^2\,d\xi,\qquad
 J_\Omega=V^{-1}|\widehat{\mu_Z-\lambda_\Omega}|^2\,d\xi .
$$

在 $P/N\to0,\ N/V\to1$ 下，沿任何 $\nu_\Omega\to\nu$ 的子列，

$$
 \begin{aligned}
 G_\Omega&\longrightarrow G_\nu=\int_\Theta\mu_{A_\theta}\,d\nu(\theta),\\
 I_\Omega&\longrightarrow I_\nu=\int_\Theta\mu_{A_{\theta+\pi/2}}\,d\nu(\theta),\\
 J_\Omega&\longrightarrow I_\nu-\delta_0 .
 \end{aligned}                                                       \tag{3}
$$

在平面上指连续紧支撑测试的模糊收敛。任意一项的极限都唯一决定 $\nu$。相应的带中心局部极限按 $\nu$ 选 $A_\theta$，随机观察点的极限再在该格的基本胞内均匀取相位。局部弱收敛本身不保证无界的三点统计收敛。[同一证明](laws.md)给出任意固定阶 $k\ge3$ 的必要充分矩条件和反例。

## 3　第一圈的闭圆截取

令 $H_\nu$ 是 $I_\nu$ 在圆周 $|\xi|=d$ 上的限制，质量为六。设

$$
 \Sigma_\Omega=1_{\{|\xi|\le d\}}J_\Omega,\qquad
 \mathcal C=\{(\nu,\sigma):\nu\in\mathcal P(\Theta),
                  0\le\sigma\le H_\nu,\ \sigma(E)=\sigma(-E)\}.
$$

**精确分类。** 固定原点为中心，以所有连续趋大的半径或边长 $R$ 取圆窗或方窗。设 $N/V\to1,\ P/N\to0$。则 $(\nu_\Omega,\Sigma_\Omega)$ 的聚点集是 $\mathcal C$ 的非空紧连通子集。反之，对任意这样的子集，都有一个**无非零平移周期且最小间距恰为 $d$** 的 $X$ 实现它，且同一 $X$ 对中心圆窗和任意固定方向的中心方窗都实现同一集合。因此完整的联合分类在 $P$ 恒等于零时也成立。

实现还允许预先指定任意单调不减、趋于无穷的函数 $\omega(R)$，要求
$$
             \left|\#(X\cap\Omega_R)-|\Omega_R|\right|=O(R\omega(R)).
$$
这项计数界对**所有平移中心和方向**一致。构造本身还给出 $O(R(1+\log R)^5)$ 的上界，因而即使给定的 $\omega$ 增长很快，密度也一致趋于一。方向和截取聚点只对固定中心断言。

因此 $S_d/V$ 的极限可以是 $[0,6]$ 中任意数，整组聚点可为其中任意非空闭区间。把 (3) 的极限直接截到闭圆会错误地固定为六。在频率严格小于 $d$ 的每个固定球，(1) 已给出消失速度。若固定 $d<r<\sqrt3d$，则 $S_r/V\to6$。

[必要性与三对方向的独立形变](edge.md) · [确定性实现及临界频圈的误差控制](realization.md) · [恢复精确最小间距](spacing.md)

## 4　来源与复算

* [OAI090-C 任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-OAI7-090-C-20261007-6F2A81.md) 限定圆盘、近零频率、非周期有序能量及极限顺序。[B 任务书](../../../../research_tasks/RS-OAI7-090-B-20261007-6F2A81.md) 所涉冻结外稿仍按 `EXTERNAL_SOURCE_RESEARCH_NOT_ADMITTED` 处理。未运行或签署 [A 的检查器审计](../../../../research_tasks/RS-OAI7-090-A-20261007-6F2A81.md)。
* [R47 的方窗与双晶](../../2026-12-05_r47/triangular/README.md)给出相邻双晶界面和大参数序列下的局部刚性。[同一作者线 R50 先稿](https://github.com/awdawmip/enterprise-math/blob/60a516874c8f73afd22b935c3bda455e7ff6dde7/research_notes/portfolio/2026-12-12_r50/triangular/README.md)使用短对和低频两项，末段留下零密度界面与长程方向分布问题。本文继承其截断胞和有限步匹配，具体位置见各证明。保留[早期有限窗频率稿](../../../portable_direct/OAI090_BANDLIMITED_BOUNDARY_DEFECT_LEDGER_20261202_277abdfb.md)及[周期稿](../../../portable_direct/OAI090_PERIODIC_GAUSSIAN_LOCAL_RIGIDITY_20261202_813f6387.md)原署名。
* 本文没有把二体极限解释为位置选择律、三元动力学、原生 X6 几何或外部首创性。仍可问，若同时强制最小间距 $d$ 和不带任何增长因子的统一 $O(R)$ 点数误差，方向分布或截取测度是否受到新限制。

[程序](verify.py)与[输出](results.json)复算八个对跖方向选择、格与对偶的代数关系、分数质量的实现、环带分块和短对量级例子。只核有限等式与界，连续极限由正文证明。Python 3.10 以上标准库运行

```sh
python3 -BI -S verify.py | cmp - results.json
```
