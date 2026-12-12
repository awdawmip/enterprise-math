# 共轭 Gauss 相位、加性误差与实际残差

[第一端点](obstruction.md)的下界涉及 $T$。观察到的正平方涉及 $F$，二者的系数差一个 Gauss 相位。本节区分两者。采用[前稿记号](../cubic/README.md)，所有无穷参数估计仍以[正文列出的解析输入](README.md)为条件。

## 1. 允许的角度权

对固定 $0<\delta<1/2$，以 $Y$ 为单素元范数尺度。取下列权的有限线性组合 $\Gamma$，组合系数绝对值之和及各权自身的对数幂指数均受统一常数控制，允许总质量为 $(\log Y)^C$。每项形如

$$
 \chi_\pi(v)(N\pi)^{it}w_0(N\pi/Y)
 \prod_{j=1}^{s}\varphi_j\left(
 m_j\frac{\arg\pi}{2\pi_{\rm circ}}
 +t_j\log(N\pi/Y)+d_j\right).
 \tag{8}
$$

这里 $\pi_{\rm circ}$ 为圆周率。$w_0$ 在正半轴固定紧区间内光滑支撑，各固定阶导数至多对数幂。$s$ 有固定上界，$\varphi_j$ 是周期一的逐点有界变差函数，其上确界、变差均至多对数幂。$m_j$ 为整数，$|t|,|m_j|,|t_j|\le Y^{1/2-\delta}$。当 $m_j=0$ 时，要求 $t_j=0$ 或 $|t_j|\ge1$。$v$ 是非零 Eisenstein 整数，$Nv\le Y^h$，其中 $h>0$ 取决于上述固定参数并充分小。也允许定点截断 $Y\le N\pi\le2Y$。可把这一截断写成对数半径上的周期区间指标，在 $\log(N\pi/Y)$ 长度小于一的开区间内用固定光滑函数封住 $[0,\log2]$。

以下使用 (8) 及其共轭、两项乘积、附加角阶 $\pm1$、有界光滑尺度因子。后面几种情形仍适用下列估计。这是因为有限个高度相加仍可保留 $\delta/2$，特征取共轭只需将 $v$ 换成 $v^2$，初选 $h$ 时可为有限次乘法预留余量。

**所用例外矩。** 当 $(\log_Y P,\log_Y Q)$ 在 $(1,0)$ 的充分小固定邻域时，存在 $\eta>0$ 使

$$
 \sum_{p,q}\left|\sum_\pi\Gamma_\pi\chi_\pi(pq^2)\right|^2
 \ll Y^{7/3-\eta}.
 \tag{9}
$$

单个角模由[前稿角度矩式 (7)](../cubic/angle.md)给出，该式已允许 $v$。对一般 (8)，按前稿式 (8) 以 Fejér 核逼近，每个乘积的平方误差和至多 $Y^{1-\kappa_0}$，$\kappa_0>0$，平滑后的 Fourier 系数绝对值之和至多对数幂。乘 $\chi_\pi(v)$ 不放大误差，截断后的角阶与高度仍比 $Y^{1/2}$ 小固定幂。误差项固定 $q$ 后用[平方自由三次大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L158-L169)，代价

$$
 \ll_\epsilon Y^\epsilon Q\{P+Y+(PY)^{2/3}\}Y^{1-\kappa_0}.
$$

缩小邻域后仍有固定幂节省。组合用平方和范数的三角不等式。上述做法也支持系数总质量 $Y^{o(1)}$，只须将幂节省略缩，特别适用于[下界证明](obstruction.md)中 $U=\exp(\sqrt{\log Y})$ 时的组合。

## 2. 角度权与实际分支的相关性

对 (8) 的权，存在 $\sigma>0$ 使

$$
 \left|\sum_\pi \Gamma_\pi\overline{G(\pi)}\right|
   +\left|\sum_\pi \Gamma_\pi G(\pi)\right|
 \ll Y^{1-\sigma}.
 \tag{10}
$$

在[相位投影式 (3)](obstruction.md)中取 $u=1$，令 $b_\pi=\overline{\Gamma_\pi}(N\pi/Y)^{1/6}$。若有必要，支撑改为相同的固定比例区间，外系数先除以对数幂，最后补回。式 (3) 的内积 $\langle b,b_1\rangle$ 恰为第一和的共轭。由 (9) 取 $P=Y,q=1$，左侧由 Cauchy 至多 $O(Y^{5/3-\eta/2})$。投影系数为 $\asymp Y^{2/3}$，Type I 误差至多 $Y^{5/3-1/50+o(1)}$，得第一和估计。对共轭权应用同一结论得第二和。又由 $G(\pi)^3=-\Theta_1(\pi)$，其中 $\Theta_\ell(\pi)=(\pi/|\pi|)^\ell$，有 $G(\pi)^2=-\Theta_1(\pi)\overline{G(\pi)}$，故二次幂也有同类节省。

[冻结稿固定角模定理](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/angular.tex#L19-L40)给出了精细的 $5/6$ 尺度比较，项目内[增长角模稿](../../../portable_direct/20261118_fair_queue_6b0fba/eighteenth/angular.md)进一步处理增长窗口。(10) 只在 $Y$ 尺度省固定幂，允许更高的角阶及范数高度，足以处理下面的交叉项。这里没有在这一高频范围提取 $5/6$ 尺度的次主项。

## 3. 两个相位分量可按合并后的能量计费

取 $AB\asymp X,\ X^{0.32}\le B\ll X^{1/2}$，$H=B^2/A\gg1$，$\mathcal Q=A^{2/3}B^{5/3}$，$W_A$ 为固定非负光滑径向环带权。用 (8) 取 $Y=B$，所有共同范数移位已计入该式。设

$$
 \Delta_\pi=\Gamma_{0,\pi}+\overline{G(\pi)}\Gamma_{1,\pi},
 \qquad
 F(\Delta)(a)=\sum_\pi\Delta_\pi G(\pi)\overline{\chi_\pi(a)},
 \qquad D=\sum_\pi|\Delta_\pi|^2 .
$$

则存在 $\kappa>0$ 使

$$
 \boxed{\displaystyle
 \sum_a W_A(a)|F(\Delta)(a)|^2
 \ll \mathcal Q\big(D/B+X^{-\kappa}\big).}
 \tag{11}
$$

特别是，给实际 Gauss 相位施加乘性误差，再**额外**加上一个 (8) 型观测误差，正好产生这样的系数。两部分可以取不同权。由 (10) 施于 $\Gamma_1\overline{\Gamma_0}$，

$$
 D=\sum_\pi(|\Gamma_{0,\pi}|^2+|\Gamma_{1,\pi}|^2)+O(B^{1-\sigma}).
 \tag{12}
$$

因此只需分别论证。对第一部分使用[前稿正平方证明](../cubic/dispersion.md)。说明加上 $\chi_\pi(v)$ 和有限线性组合后的适用性。小导子和对角在合并前不展开系数，使用实际平方和。大导子所需的式 (5) 在单素元情形强制 $f=l=1$，余下 Mellin 移位在幂次小的截断内，缩小 $\rho'$ 即保持角度条件。大导子第一例外邻域直接用 (9)，第二邻域可用[混合导子式 (1)](mixed.md)，其余三次大筛比较不要求系数分解。于是全证明只须在大导子例外处作有限线性组合，原有误差仍省固定幂。

对第二部分，$F(\overline G\Gamma_1)(a)=\sum_\pi\Gamma_{1,\pi}\overline{\chi_\pi(a)}$。当 $A$ 超过 $B$ 一个固定幂时，由前稿式 (4) 的任意系数情形已得结论。以下设 $A\ll B^{1+\xi}$，$\xi>0$ 充分小，且 $A\gg B$。若只需平方自由 $a$，直接用 (9) 的共轭形式取 $P=A,q=1$，得到更强的

$$
 \sum_a\mu^2(a) W_A(a)|F(\overline G\Gamma_1)(a)|^2
 \ll B^{7/3-\eta} .
 \tag{13}
$$

这也说明[下界 (7)](obstruction.md) 的大值权在 $U=\exp(\sqrt{\log Y})$、$A=B=Y$ 时可使实际 $F$ 的平方自由输出省固定幂。确实其输入是 $\overline G$ 乘以 (8) 型的组合，组合总质量至多 $Y^{o(1)}$。

对一般 $a$，唯一地写 $a=pq^2j^3$，其中 $p,q$ 平方自由且互素。固定其范数二进长度 $P,Q$。因 $Nj\ll A^{1/3}\ll B^{(1+\xi)/3}$，有 $\pi\nmid j$，故 $j$ 只带来 $O((A/(PQ^2))^{1/3})$ 的个数。若 $PQ^2\le B^{1/100}$，用[普通大筛](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L181-L196)且 $(PQ)^2\ll B$，这一部分合计至多

$$
 C A^{1/3}B\sum_\pi |\Gamma_{1,\pi}|^2
 \sum_{P,Q\text{ 二进}}(PQ^2)^{-1/3}
 \ll (\mathcal Q/B)\sum_\pi |\Gamma_{1,\pi}|^2 .
$$

对 $PQ^2>B^{1/100}$，每层矩相对 $B^2(PQ^2)^{1/3}$ 有固定幂节省。否则令 $\xi$ 与节省趋零并过子列，取 $x=\lim\log_B P,\ y=\lim\log_B Q$，有 $1/100\le x+2y\le1$。若 $x>y$，固定 $q$ 后三次大筛的三项相对指数为 $(2x+y)/3-1,(y-x)/3,(x+y-1)/3$，只有 $(1,0)$ 可能不省。若 $y>x$，固定 $p$ 后相对指数为 $(2x+y)/3-1,2(x-y)/3,(2x-1)/3$，均严格为负。若 $x=y$，普通大筛给 $-x,3x-1$，只剩 $(1/3,1/3)$。上述两个邻域已由 (9) 和 (1) 排除。补回 $j$ 的个数并加总，代价 $\ll A^{1/3}B^{2-\eta'}$，其中 $\eta'>0$。由 $A\gg B$ 即得 (11)。

## 4. 两种不同的相位修改

**只从角度与范数选根。** 取 $A=B=Y$，在 $Y\le N\pi\le2Y$ 上把 $G(\pi)$ 换成 (8) 型的估计值 $Z_\pi$。例如由 $-\pi/|\pi|$ 取一个固定割线的主三次根，这是有界变差角度权。若坚持 $|Z_\pi|=1$，由 (10)

$$
 \sum_\pi|Z_\pi-G(\pi)|^2=2|\mathcal P|+O(Y^{1-\sigma}).
$$

实际正平方中，此替换对应系数 $\overline{G(\pi)}Z_\pi$，平方自由输出由 (13) 控制。若仍减去原来的模型

$$
 M(a)=c_*\overline{G(a)}(Na)^{-1/6}
              \sum_{\pi\in\mathcal P}(N\pi)^{-1/6},
$$

则 $\|M\|_W^2\asymp Y^{7/3}/(\log Y)^2$，其中权固定非零。由反三角不等式，该替换的校正平方为 $(1+o(1))\|M\|_W^2$。这里强调原模型保留。若连模型中的系数也一起修改，(10) 会改变其大小。

**单位相位的小扰动。** 取任意固定 $C>0$ 以及 $(\log Y)^{-C}\le t\le c_0$，$c_0>0$ 是充分小的常数。令

$$
 r_\pi=\exp\!\left(i t\,\Im\overline{G(\pi)}\right),\qquad
 b_\pi=r_\pi-1\qquad(\pi\in\mathcal P).
$$

则 $|r_\pi|=1,\ |b_\pi|\le t$。对[第一端点](obstruction.md)的投影，

$$
 \langle b,b_1\rangle =
 \tfrac t2\sum_{\pi\in\mathcal P}
 \big(1-G(\pi)^2\big)w(N\pi/Y)
 +O(t^2Y/\log Y),\qquad w(x)=x^{-1/6}.
$$

由 (10) 及二次幂推论，其模 $\gg tY/\log Y$。代入该文式 (3) 并用 Cauchy，得

$$
 \|Tb\|_W^2\gg t^2Y^{7/3}/(\log Y)^2 .
$$

如需原权光滑，可取在 $[1,2]$ 上恒为一的光滑紧支撑权，在 $\mathcal P$ 外不施加扰动，残差仍正好是 $b$。这说明即使限于实际单位相位的对数级小扰动，第一例外矩仍不能要求统一固定幂节省。这里的 $b$ 未声称属于 (11) 的两分量类。
