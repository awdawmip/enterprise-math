# 从冻结稿的首格余量到有限窗的带压力下界

此处使用 [OAI090-B](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-OAI7-090-B-20261007-6F2A81.md) 所指的冻结预印本。原件为 openai/math 版本 adc7f1241b42e322a6451854ab7e4b4c146bf78a 中的 main.tex，Git blob 为 dad316cc2ad861a7482d79b46b6f840ed83d2a5e。以下以该稿的无限插值、误差传播、全区间符号及 Schwartz 性为条件。本文提取其首格的显式正余量，并证明任意有限窗内的缺陷下界。只执行有限检查器不能给出这些解析前提。

## 1. 归一化与两个短程下界

用 Fourier 核 $e^{-2\pi i x\cdot\xi}$。记 $k_\alpha(x)=e^{-\pi\alpha|x|^2}$，$\alpha>0$，$b=\sqrt3/2=d^{-2}$，$h_0=17/50$，

$$
 t=\max(\alpha,1/\alpha),\quad
 z^{-1}=\pi(t/b-h_0),\qquad
 I=\{0,1,3,4,7,9,12,13,16,19,21,25,27,28,31\},
$$

$$
 Q_1=(2\pi/36)^2
     \prod_{i\in I\setminus\{1\}}
       (2\sin(\pi(1-i)/36))^2>0,\qquad
 g_\alpha=\max(1,\alpha^{-1})\frac{0.032}{Q_1 z}\, e^{-\pi t/b}.
$$

取冻结稿构造的实径向 $f_\alpha$。除了全平面
$k_\alpha-f_\alpha\ge0,\ \widehat f_\alpha\ge0$ 外，该构造实际给出

$$
 \min\{k_\alpha(x)-f_\alpha(x),\ \widehat f_\alpha(x)\}
 \ \ge\ g_\alpha(1-|x|^2/d^2)_+^2.
 \tag{23}
$$

核对所用版本的四步如下。

1. [正弦积、节点和归一化](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L664-L759) 给出 $s=b|x|^2$，$Q_1$ 正是正弦积在 $1$ 的二阶系数。$t\ge1$ 时，$G(s)=Q_1z e^{(1-s)/z}$，两侧未归一的差分别为 $G-J_1$ 与 $J_2$。
2. 对 $0\le s\le1$ 令 $v=s-1$。由 [精确值和一阶导数](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L1693-L1717)，两差分别等于 $v^2(U_1[G]-U_1[J_1])$、$v^2 U_1[J_2]$，其中 $U_1$ 表示在 $1$ 处扣除常数和一次项后除以 $v^2$ 的余商。[有限多项式证书](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L1352-L1369) 给出 $T_2>0.174$、$Q_1/(2Z_0)-T_1>0.057$，$Z_0=0.391$。因 $z\le Z_0$ 且 $U_1[G]\ge Q_1/(2z)$，[原稿的余商误差估计及首格证明](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L1870-L1959) 对两项均保留大于 $0.05-0.018=0.032$ 的余量。
3. 乘回 [共同归一化因子](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L2137-L2155) $e^{-\pi h_0s}/(Q_1 z e^{1/z})$，在 $0\le s\le1$ 上它至少为 $e^{-\pi t/b}/(Q_1z)$。首格左端含零，右端在节点处两边同为零。
4. [倒参数变换](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex#L354-L386) 在 $0<\alpha<1$ 时恰好交换两差并乘 $\alpha^{-1}$。这给出 (23)。

[Faulhuber–Petersen 预印本 v1 的引理 4.2](https://arxiv.org/html/2611.06278v1#S4) 已指出首个正节点以前的严格性可用于周期唯一性。该文引用的文献 [23] 是另一篇 9 月 23 日的预印本。Faulhuber–Petersen 的式 (40)、(52) 使用 $h=2/5$ 及 $0.000888$。上面按本库任务固定的模 $36$、$h_0=17/50$ 版本重新提取余量，两个版本的数字不可互换。

## 2. 零频值就是晶格压力

令 $A$ 为密度一三角格。其对偶格是它的直角旋转。由 $f_\alpha$ 在 $A\setminus\{0\}$ 上接触 $k_\alpha$、$\widehat f_\alpha$ 在 $A^*\setminus\{0\}$ 上取零，以及两侧非负差的光滑性，两套接触点上也都匹配径向一阶导数。对 $u>0$ 写

$$
 \sum_{v\in A} f_\alpha(\sqrt u\,v)
   = u^{-1}\sum_{\xi\in A^*}\widehat f_\alpha(\xi/\sqrt u).
$$

Schwartz 衰减允许在一附近逐项求导。令 $u=1$ 得常数项，再对 $u$ 求导后取一，得到

$$
 \widehat f_\alpha(0)-f_\alpha(0)=e_A(k_\alpha),\qquad
 \widehat f_\alpha(0)=p_\alpha
 =\pi\alpha\sum_{v\in A\setminus\{0\}} |v|^2 e^{-\pi\alpha|v|^2}.
 \tag{24}
$$

这把 [上界](upper.md) 中的系数与下界精确对齐，且 $p_\alpha$ 可直接用三角格壳层求和。

## 3. 控制有限窗中的真实低频偏差

取 [本轮定义](README.md) 的有限集 $Z$、圆窗或方窗 $\Omega$，记 $\nu=\mu_Z-1_\Omega\,dx$。以下 $\sum'$ 计有序异点对，$f=f_\alpha$，$a_0=\widehat f(0)$。有限 Fourier 展开与 (24) 给出

$$
 \begin{aligned}
 \sum_{x,y\in Z}' k_\alpha(x-y)-N e_A(k_\alpha)
 &=\sum_{x,y\in Z}'(k_\alpha-f)(x-y)
   +\int\widehat f|\widehat{\mu_Z}|^2-a_0N ,\\
 \int\widehat f|\widehat{\mu_Z}|^2
 &=\int\widehat f|\widehat\nu|^2
   +2\sum_{x\in Z}(f*1_\Omega)(x)
   -\int_\Omega(f*1_\Omega)(x)\,dx .
 \end{aligned}
$$

由 (23)，第一式的实空间和至少为 $g_\alpha P$，第二式的第一项至少为 $(9/16)g_\alpha S$，因 $\rho=d/2$。其余项可在没有原始点数上界的条件下处理。

设 $r(x)=\operatorname{dist}(x,\partial\Omega)$。在窗内，
$|(f*1_\Omega)(x)-a_0|\le C_\alpha(1+r(x))^{-5}$，
这是直接对 $|f|$ 的尾部积分。其面积积分为 $O_\alpha(B_\partial)$。对离散和，按边长 $d/4$ 的小方格分箱，计数 $n_i$，记 $w_i$ 为箱内窗中 $(1+r)^{-5}$ 的上确界。每一固定厚度边带至多碰到 $O(B_\partial)$ 个箱，故 $\sum w_i+\sum w_i^2\ll B_\partial$。又 $\sum_i n_i(n_i-1)\ll P$。由 $n_i\le1+\sqrt{n_i(n_i-1)}$ 及 Cauchy，

$$
 \sum_{x\in Z}|(f*1_\Omega)(x)-a_0|
 \ll_\alpha B_\partial+\sqrt{P B_\partial}.
$$

以 Young 不等式吸收离散和两倍中的 $g_\alpha P/2$，得到

$$
 \boxed{
 \sum_{x,y\in Z}' k_\alpha(x-y)
 -N e_A(k_\alpha)-p_\alpha(N-|\Omega|)
 \ \ge\ \tfrac12 g_\alpha(P+S)-C_\alpha B_\partial .}
 \tag{L}
$$

这是对**总和**的界，未将密度偏差并入周长。[显式周长常数](collar.md) 给出每个 $\alpha$ 的上界，允许它随参数增大或趋零而变坏。[混合势的推论](limits.md) 只在先取各个固定尺度的极限后积分。
