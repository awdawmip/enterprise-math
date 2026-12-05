# 第 47 轮文献与适用条件

检索截至 2026 年 12 月 5 日 UTC。对本轮结论影响最大的是 2026 年 5 月修订的短算术级数均方定理。把适合固定素因子集合的无零区代入该定理，可以无条件处理指定的增长模数。以下标出每项推论所用的原文和额外推导。

## 两素数自然层与指定的增长模数

令 $X=2^k$，$m=225^{\lfloor\log X/(20\log225)\rfloor}\le X^{1/20}$，$h\asymp X^{1/2}$。记 $D_a(u,h)$ 为区间 $\left(u-h,u\right]$ 中模 $m$ 的简化类 $a$ 的素数个数减去 $\int_{u-h}^{u}dt/\log t\,/\varphi(m)$。以下估计对固定常数倍的 $h$ 及相应的固定宏观窗口均适用。

**无零区。** Henryk Iwaniec 1974 年论文印刷页 97 的定理 2 对任意整数 $m\ge3$ 的所有非主特征成立。令 $d=\prod_{p\mid m}p$、$L=\log(m(|t|+3))$。在 $\Re s>1-\theta$ 中，至多一个特征有零点，且该特征为实，零点为单实零点，其中 $\theta^{-1}=40000(\log d+(L\log(2L))^{3/4})$。本题 $d=15$。每个实特征在模 $3^j,5^j$ 的奇阶主单位群上都平凡，其本原导子整除 15。这些有限个固定非主实特征在 1 处非零，各有 1 的无实零点邻域。非本原的附加欧拉因子在实部正的半平面无零点。主特征用黎曼 ζ 函数的经典 Vinogradov–Korobov 无零区。缩小绝对常数后，所有特征都满足统一的 $\eta_m(T)=c[(\log(m(T+3)))\log(2\log(m(T+3)))]^{-3/4}$ 无零区，且没有异常项。这里无须排除一组可能包含本模数的例外模数。[Iwaniec 原刊扫描，定理 2](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf#page=104) · [期刊 DOI](https://doi.org/10.1007/BF01405163)

**零点计数。** James Maynard 在《Topics in Analytic Number Theory》第 2 章命题 2.9 及式 (2.4.2) 记载固定模数全部特征的对数自由估计。对 $T\ge1$，零点数的和至多为 $C(mT)^{(12/5+1/1000)(1-\sigma)}$。放宽指数即可取下文的 $A=3,g(m,T)=1$。这一输入逐模数有效。[Maynard 原文，印刷页 13–14](https://ora.ox.ac.uk/objects/uuid%3A3bf4346a-3efe-422a-b9b7-543acd529269/files/m974d52162ce264f85c240598419ddbfe#page=19)

**代入近期定理。** Michael Harm 的预印本初版为 2025 年 7 月 21 日，v2 为 2026 年 5 月 19 日。其条件 1.1 为上述全部特征的无零区，条件 1.2 为 $\sum_{\chi\bmod m}N(\sigma,T,\chi)\ll(mT)^{A(1-\sigma)}g(m,T)$。取 $A=3,g=1$ 与上段 $\eta_m$，有 $\eta_0=0<1/A$。定理 2.11 的长度下限为
$$
 mX^{1-2/A}\exp\!\left(\frac{\log(g(m,X)\log^{2+\epsilon}(mX))}{A\eta_m(X^{2/A})}\right).
$$
它至多为 $X^{1/20+1/3+o(1)}$。定理右侧在没有实零异常项时为
$$
 \frac{h^2X}{\varphi(m)}
 \left(\frac{mX^{1-2/A}}h\right)^{A\eta_m(X^{2/A})}g(m,X).
$$
括号为 $O(X^{-7/60})$。因此存在 $c'>0$，使 $\sum_a\int_X^{2X}|D_a(u,h)|^2du\ll h^2X E_X/\varphi(m)$，其中 $E_X=\exp[-c'(\log X)^{1/4}/(\log\log X)^{3/4}]$，胜过任意负对数幂。定理 2.4 另给每个简化类的长窗估计。长度 $y\asymp X$ 满足其下限 $m^2X^{1-1/A+o(1)}\le X^{23/30+o(1)}$。将其误差除以 $y/m$，上界为 $O((m^2X^{1-1/A}\log(mX)/y)^{1-\tau})$，其中 $1-\tau=A\eta_m(X^{1/A})/(1+A\eta_m(X^{1/A}))$。所以每类长窗计数相对主项 $y/(\varphi(m)\log X)$ 的误差同样胜过任意负对数幂。两条应用都用固定模数的原定理。Harm 的推论 2.10 则在 GRH 下直接给出短窗均方 $O(hX)$。[修订日期](https://arxiv.org/abs/2507.15334) · [Harm v2，条件 1.1、1.2 及定理 2.4、2.11](https://arxiv.org/html/2507.15334v2)

**本题所需的起点加权。** 取整数 $h$ 后素数计数在每个单位半开区间上固定。对数积分的单位平移改变量按各剩余类求和为 $O(1)$。故可以把积分移到素数起点。对首素数与第二余类一起作 Cauchy–Schwarz，上界为 $O(\sqrt{\varphi(m)X/\log X}\sqrt{h^2XE_X/\varphi(m)}+X)$，是主尺度 $Xh/\log^2X$ 的小量。第二素数允许长度随第一素数缓变时，先固定有限宏箱，逐箱取上下两个整数长度，取 $X\to\infty$ 后再缩小箱宽。这给近层类对分布的总变差控制。远层固定矩形使用上述逐类长窗结果，再接本轮证书中的分数部指数和估计。对固定模数有更早的独立入口。Koukoulopoulos 定理 1.2 在 $h\asymp\sqrt X$ 给出对 $q\le Q$ 的最大类误差积分之和 $\ll_A Xh/(\log X)^A$，任取固定 $Q$ 即够。其范数在对增长模数的所有简化类求和时会增加代价。[Koukoulopoulos，2015，定理 1.2](https://arxiv.org/pdf/1405.6592#page=3)

## 单出口固定短词的两次辨识

De Bonis 在 2024 年修订的《Improved bounds for group testing in arbitrary hypergraphs》推论 4 中，假定未知对象恰为给定超图的一条边，每边大小最多 $d$。每个池查询返回与该边相交的一位。存在两批自适应查询，总数 $O(\sqrt d\log|E|+d)$。Family129 的一次探针用同一个接受集观察两个访问集的相交位，两个集合还受指定词和被改写迁移约束。原文允许一批内并行选择多个池，因此不能从“两批”推出 Family129 的两次探针判据或最大状态数。迁移时应保留两通道共享同一接受集这一限制。[原文推论 4，页 14](https://arxiv.org/pdf/2404.18783#page=14)

## 三次 Gauss 和与共轭标签

2026 年 9 月 25 日的母题原稿研究 Eisenstein 整数环 $\mathbb Z[\omega]$ 的主素元。分裂有理素数 $p\equiv1\pmod3$ 有两枚共轭素元，范数均为 $p$。原稿的色散部分明确区分平方自由卷积系数和 Poisson 展开中的三次频率校正。Dunn–Radziwiłł 的 2024 年《Annals》论文则在 $\mathbb Q(\omega)$ 的 Hecke $L$ 函数 GRH 下证明平滑三次 Gauss 和一阶矩渐近。两文给出相位及系数应用的算术背景。本轮剖面中无放回选取 $t$ 枚标签的平均相位 $e_t/\binom gt$ 来自有限集合的枚举。在同一复算中使用高斯有理数只为精确表示相位。一般相位的大筛误差仍依赖冻结的解析输入。[母题固定稿，色散原节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex) · [Dunn–Radziwiłł，原刊](https://annals.math.princeton.edu/2024/200-3/p03)

## 单胞面积、Palm 平均与零密度缺陷

Mazel、Stuhl、Suhov 在 2022 年 11 月 7 日给出一个逐胞证明。任意不重叠的平面开单位圆盘堆积中，每个中心的 Voronoi 胞面积至少为 $2\sqrt3$，等号只在内切半径为 1 的规则六边形达到。同比缩放到最短间距 $d$ 后，胞面积下界是 $\sqrt3 d^2/2$。因此当 $d^2=2/\sqrt3$ 时为 1。Last–Penrose 第 9.4 节的 Palm 反演适用于非空几乎必然、有限正强度的平稳简单点过程，典型胞满足 $\gamma\mathbb E^0|V|=1$。若允许空构型混合，未条件化的等式为 $\gamma\mathbb E^0|V|=\Pr(X\ne\varnothing)$。强度一和上述逐胞下界便迫使非空概率为一且典型胞面积等于一。再由 Campbell 公式，每个有界区域内坏胞中心计数的期望为零。本题有限方窗估计进一步覆盖确定性点集的零密度缺陷。无限构型的点态周期性不能只由渐近密度推出。[Mazel–Stuhl–Suhov 的证明](https://arxiv.org/pdf/2211.03255) · [Last–Penrose，§9.4](https://www.math.kit.edu/stoch/~last/seite/lehrbuch_poissonp/media/lastpenrose2017.pdf#page=99) · [2026 年 9 月 26 日母题稿](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026)
