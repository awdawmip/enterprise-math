# R47 的原刊条件复核

本轮以正式源 f40c9f9d 内的 R47 稿为起点，复核了其增长模数无条件总变差结论与 GRH 下逐格结论。二者成立。此处补出例外项的原始分母及保留该项时的有效估计，使推导也覆盖将某个固定实零点保守记为例外的记法。[登记版本的 R47 证明](https://github.com/awdawmip/enterprise-math/blob/f40c9f9df0037cc0c7fe9b9d85cdf152343b08f8/research_notes/portfolio/2026-12-05_r47/factor/smooth_modulus.md)

Harm v2 在定理 2.1 后定义
$$
 B(x,q)=x^{\beta_0}/\varphi(q)
$$
当相应实特征有例外零点 $\beta_0$；没有例外零点时取零。定理 2.11 的实际附加项为 $H^2B(X^2,q)/(X\log^2 X)$。Iwaniec 定理 2 的参数是 $d=\prod_{p\mid q}p$, $l=\log(q(|t|+3))$, $\vartheta^{-1}=4\cdot10^4(\log d+(l\log(2l))^{3/4})$。其结论针对模 $q$ 的非主特征；可能的单一例外是实特征的实单零点。$q=225^e$ 时实特征的本原导子为 $1,3,5,15$，不因 $e$ 增长而产生新的实本原特征。非主实特征在 1 处非零，非本原所增欧拉因子只可能在实部零处为零，主特征可单独用 $\zeta$ 的零点区处理。因而可缩小所选零点区的绝对常数以使原文 $B=0$。若保留可能的固定实 $\beta_0\le1-\delta_*$，则均方附加项相对于 $H^2X/\varphi(q)$ 至多为 $X^{-2\delta_*}/\log^2 X$；宏箱定理 2.4 中 $y B(x,q)/(x\log x)$ 相对于 $y/(\varphi(q)\log x)$ 至多为 $x^{-\delta_*}$。两者均不影响本处渐近。此论证不依赖定理 2.11 后额外的小模数充分条件。[Harm 定理 2.1 的定义](https://arxiv.org/pdf/2507.15334v2#page=4) · [Iwaniec 定理 2 原扫描](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf#page=104)

Maynard 命题 2.9、式 (2.4.2) 对指定模数所有特征求和，允许 $A=12/5+1/1000$，这里放宽为 $A=3,g=1$。取 $H\asymp\sqrt X$ 时，定理 2.11 的必要窗口下限在本模数上至多 $X^{23/60+o(1)}$；非例外误差相对 $H^2X/\varphi(q)$ 至多 $\exp[-c(\log X)^{1/4}/(\log\log X)^{3/4}]$。对全部类合计可推出总变差趋零。这个节省独自不能吸收逐一比较 $X^{1/20}$ 级模数下所有细格时可能出现的剩余类数因子。[Maynard 命题 2.9](https://ora.ox.ac.uk/objects/uuid%3A3bf4346a-3efe-422a-b9b7-543acd529269/files/m974d52162ce264f85c240598419ddbfe#page=19) · [Harm 定理 2.11](https://arxiv.org/pdf/2507.15334v2#page=7)

在 GRH 下，Harm 推论 2.10 给 $\sum_b\int_X^{2X}|\Delta_b(y,H)|^2dy\ll HX$，条件为 $H\ge q\log^{2+\varepsilon}(qX)$。以整长 $H\asymp\sqrt X$、$q\le X^{1/20}$ 满足该条件。离散素数起点的总绝对误差可用相邻单位区间和平移估计，给任一指定两类 $a,b$ 至多 $O(X\sqrt H+X)$；这里外层可扩至全部整数，积分用 Cauchy–Schwarz。除以其预期的对数 $XH/(\phi^2\log^2X)$ 后为 $O(\phi^2\log^2X/\sqrt H)=o(1)$。首素数的宏箱误差以及远层的相位窗误差也一致趋零；余类对映至细格的每个原点通过格至少有一个前像，参照近远比至少 $15/8$。因此 GRH 下最终逐条支配成立。这里用的是区间平均估计，且对首因子本身求和；单个固定起点的点态短窗素数定理不是这一步的前提。[Harm 推论 2.10](https://arxiv.org/pdf/2507.15334v2#page=7)

作为两种精度的边界，若另取固定素因子支集、$m=225^{e(X)}$ 且 $\log m=o((\log X)^{1/4}/(\log\log X)^{3/4})$，则上述无条件均方节省也足以吸收逐类损失。对固定 $a,b$ 用 Cauchy–Schwarz 与全部首整数，得到相对于 $XH/(\varphi(m)^2\log^2X)$ 的误差 $O(\varphi(m)^{3/2}\log^2X\,e^{-c(\log X)^{1/4}/(\log\log X)^{3/4}}+\varphi(m)^2\log^2 X/H)$，其中 $c$ 可缩小。远层估计继续适用。因此这个更慢的增长族无条件最终精确相等；正式 $M_k$ 的非对角问题仍在上述范围之外。
