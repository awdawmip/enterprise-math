# 三次 Gauss 和的相位误差与校正色散

母题 MP-OAI023-CUBIC-GAUSS。承接 [B 校正平方](https://github.com/awdawmip/enterprise-math/blob/c18b456722a2cb1a2085a384b0225e01345f1386/research_tasks/RS-OAI7-023-B-20261007-6F2A81.md)、[C 卷积与停止](https://github.com/awdawmip/enterprise-math/blob/c18b456722a2cb1a2085a384b0225e01345f1386/research_tasks/RS-OAI7-023-C-20261007-6F2A81.md)、[D 增长角模](https://github.com/awdawmip/enterprise-math/blob/c18b456722a2cb1a2085a384b0225e01345f1386/research_tasks/RS-OAI7-023-D-20261007-6F2A81.md) 的局部问题。知情研究驱动者 EM-DVR-3EFD0A 的作者推导，未作独立审查。解析部分以指定外稿的明确输入为条件，沿用 EXTERNAL_SOURCE_RESEARCH_NOT_ADMITTED 的证据边界。运算在经典复数和 Eisenstein 整数上进行，不作原生 BRC 解释。

**本轮结论。** 对至少两个正幂长度的素元组成的固定阶卷积，逐素元方向误差可任意，长度可到 $B\asymp\sqrt X$。无论与真相位比较还是与 R47 的最优范数剖面比较，记 $D$ 为聚合后的实际残差系数平方和，则

$$
 \boxed{\displaystyle
 \|F(\Delta)\|^2\ll \mathcal Q\left(D/B+X^{-\kappa}\right),
 \qquad D=\sum_b|\Delta_b|^2,\quad\kappa>0.}
$$

因此 $D/B$ 只按对数幂变小时也能得到相应的对数幂节省。单素元在端点另有角度条件，包含把实际素元 Gauss 相位舍入到最近的 $3m$ 次单位根。若 $B\le X^{1/2-\delta}$，对残差系数的分解和角度均无要求，使用下文的加权能量即可。

[先前的分因子能量](https://github.com/awdawmip/enterprise-math/blob/c18b456722a2cb1a2085a384b0225e01345f1386/research_notes/driver/2026-12-03_oai023_factorized_residual_energy_ab7e7966.md) 给出元组能量上界，[R47 的平方自由投影](../../2026-12-05_r47/gauss/README.md) 给出聚合后 $D$ 的精确计算，但二者调用一般大筛时在残差范数上还带 $X^\epsilon$。本轮保留原有聚合相消，在小导子逐项回收 $D$，大导子只付一个加性幂次误差。

## 1. 定义与解析边界

$\mathcal O=\mathbb Z[\omega]$，$\omega=e^{2\pi i/3}$，$N(z)=|z|^2$。与 $3$ 互素的非零理想一律用模 $3$ 同余于 $1$ 的唯一主生成元。分裂的有理素数上方两个标签分开计。对素元 $\pi$ 以 $\chi_\pi(v)\equiv v^{(N\pi-1)/3}\bmod\pi$ 取三次剩余符号，非互素取零，分母乘法延拓。采用 [冻结稿的算术规范](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L1-L85)

$$
 G(b)=\frac{1}{\sqrt{Nb}}\sum_{v\bmod b}\chi_b(v)
 e^{2\pi i\operatorname{Tr}(v/b)},\qquad
 |G(a)|=\mu^2(a),\qquad G(ab)=G(a)G(b)\overline{\chi_b(a)}.
$$

取 $AB\asymp X,\ X^{0.32}\le B\ll X^{1/2},\ H=B^2/A\gg1,\ L=\log X$，$\mathcal Q=ABH^{1/3}=A^{2/3}B^{5/3}$。$W$ 为固定非负光滑径向环带权，$W_A(a)=W(a/\sqrt A)$。系数 $\beta$ 支撑在 $Nb\asymp B$ 的平方自由主生成元上，$|\beta_b|\le L^C\tau(b)^C$，其中 $\tau$ 为理想除数函数，$C$ 固定。定义

$$
 \begin{aligned}
 F_u(\beta)(a)&=\sum_b\beta_b(Nb)^{iu}G(b)\overline{\chi_b(a)},\\
 S_u(\beta)&=\sum_b\beta_b(Nb)^{iu-1/6},\qquad c_*=(2\pi)^{2/3}/(3\Gamma(2/3)),\\
 M_u(\beta)(a)&=c_*\overline{G(a)}(Na)^{-1/6}S_u(\beta),\\
 \|Z\|^2&=\sum_a\mu^2(a)W_A(a)|Z(a)|^2 .
 \end{aligned}
$$

下文省略共同的 $u$。各证明使用的输入及结果如下。

| 证明 | 冻结的解析输入 | 本轮得到的界 |
|---|---|---|
| [双长块](two_blocks.md) | 普通大筛、三次大筛内变量扩张、非对角 Gram 引理 | 两块长度至少 $\gg Y^c$，两处例外导子的指数半径 $c/10^6$ 内，平方矩 $\ll Y^{7/3-5c/10^6}$，可带任意方向、共同完全积性有界扭转和精确比较条件 |
| [单素元](angle.md) | 同上及主生成元角模的 Hecke 函数方程 | 角阶和范数高度到 $Y^{1/2-\delta}$ 的例外矩，及周期 BV 角度、对数半径权的格点逼近 |
| [正平方](dispersion.md) | 未校正 Poisson 恒等式、普通大筛、三次大筛及其外变量扩张 | 实际系数加权平方和，保留对角与小导子能量，大导子节省固定幂 |
| 下节的校正推论 | 仅对原始 $\beta$ 另用外稿校正估计 | 用实测能量控制近似前后的范数差 |

各文给出原稿冻结版本的具体行号。项目内的方法来源还包括 [先前的三个系数与粗糙性障碍](https://github.com/awdawmip/enterprise-math/blob/c18b456722a2cb1a2085a384b0225e01345f1386/research_notes/portable_direct/20261118_fair_queue_6b0fba/thirteenth/dispersion.md)、[锐乘积截止](https://github.com/awdawmip/enterprise-math/blob/c18b456722a2cb1a2085a384b0225e01345f1386/research_notes/portable_direct/20261118_fair_queue_6b0fba/twentyfifth/cubic.md) 和 [增长角模的一阶矩接口](https://github.com/awdawmip/enterprise-math/blob/c18b456722a2cb1a2085a384b0225e01345f1386/research_notes/portable_direct/20261118_fair_queue_6b0fba/eighteenth/angular.md)。本轮不把例外矩的频率范围迁移到整篇一阶矩。

## 2. 将正平方能量转回校正问题

令 $\Delta_b$ 满足 [式 (4) 的任一情形](dispersion.md)。记

$$
 D_w=\sum_b|\Delta_b|^2
 \prod_{\pi\mid b}(1+(N\pi)^{-2/3}+(N\pi)^{-4/3}+(N\pi)^{-1}).
$$

若 $\Omega(b)$ 有固定上界，则 $D_w\ll D$。若所有素因子范数至少 $L^r$，固定 $r\ge3/2$，同样有 $D_w\ll D$，因为对数权至多 $O(\Omega(b)L^{-2r/3})$，且 $\Omega(b)\ll L$。一般情形保留实际 $D_w$。令

$$
 \widehat F=F(\beta)+F(\Delta),\qquad
 \widehat M(a)=\overline{R_a}\, M(\beta)(a),\qquad
 E_a=A^{-1}\sum_a\mu^2(a)W_A(a)|R_a-1|^2.
$$

由式 (4)、反三角不等式与 $Na\asymp A$ 得

$$
 \frac{\left|\|\widehat F-\widehat M\|-\|F(\beta)-M(\beta)\|\right|}{\sqrt{\mathcal Q}}
 \ll \sqrt{D_w/B+X^{-\kappa}}
  +\frac{|S(\beta)|}{B^{5/6}}\sqrt{E_a}.
 \tag{9}
$$

这里 $S(\beta)$ 保持原值，$|S(\beta)|/B^{5/6}\ll L^{O(1)}$。若实际观测还把 $S$ 改成 $S(\beta+\Delta)$，在 $|R_a|\le1$ 时附加项至多 $O(\sqrt{D/B})$，由 Cauchy 与 $O(B)$ 个标签立即得到。

**任意方向的多素元残差。** 设原系数为

$$
 \beta_b=\mu^2(b)\sum_{\pi_1\cdots\pi_k=b}
                 \prod_{j=1}^k w_j(N\pi_j/F_j)
$$

其中 $2\le k\le k_0$，$\prod F_j\asymp B$，$\min F_j\gg B^c$，权在固定比例区间有统一对数幂界。给每枚素元任意 $|r_\pi|\le1$，写 $R_b=\prod_{\pi\mid b}r_\pi$。精确互反因子不动，以 $G(\pi)r_\pi$ 替代 $G(\pi)$，得到 $\Delta_b=\beta_b(R_b-1)$。分别将 $\beta_bR_b,\beta_b$ 按第一因子与其余因子分组，恰好是两个平方自由双块卷积之差，每个块除数有界。不需 $r_\pi$ 对共轭、角度或范数保持任何正则性。由 (4) 得开头结论。更一般地，$\beta_b(R_b-S_b)$ 也适用，其中 $S_b$ 是另一组逐素元单位圆盘权的乘积。

### R47 的最优范数剖面也可直接使用

对每个范数 $n$ 取全体主素元标签。令 $d_n(b)$ 计数其中有多少枚整除 $b$，称 $d=(d_n(b))$ 为剖面。令 $m_n$ 为该轨道的 $r_\pi$ 均值，有两枚时令 $h_n$ 为它们的积。定义

$$
 P(b)=\prod_{d_n(b)=1}m_n\prod_{d_n(b)=2}h_n.
$$

径向权下，同一剖面的 $\beta_b$ 相同。按范数分别均匀地无放回选取标签可知 $P(b)$ 正是 $R_b$ 的剖面均值。于是对任意剖面函数 $T$ 都有

$$
 \sum_b|\beta_b|^2 |R_b-T(d)|^2
 = D_{\min}+\sum_b|\beta_b|^2 |P(b)-T(d)|^2,
 \quad D_{\min}=\sum_b|\beta_b|^2 |R_b-P(b)|^2.
$$

关键在于 $P$ 通常不能写成逐素元乘积，但仍可进入双块矩。分出第一枚素元 $\pi$，其余乘积记 $v$，将 $v$ 的 $k-1$ 枚素元按任意固定顺序记为 $\pi_j(v)$，范数 $n_j$。在 $\pi v$ 平方自由时

$$
 P(\pi v)=m_{N\pi}P(v)
 +\sum_{\substack{1\le j\le k-1\\d_{n_j}(v)=1}}
 1_{N\pi=n_j}\big(h_{n_j}-m_{n_j}^2\big)P(v/\pi_j(v)).
 \tag{10}
$$

单标签轨道可将 $h_n$ 任设为零，此时等号条件在互素支撑上不可能出现。若同范数出现两枚，必是一对共轭，故至多一项要将 $m_n^2$ 改成 $h_n$。式 (10) 没有除以可能为零的 $m_n$。除了等号条件外，修正项完全依赖余块，等号由 [两个精确秩比较](two_blocks.md) 给出。故 $\beta_bP(b)$ 是固定个允许双块之和，(4) 直接给出

$$
 \|F(\beta R)-F(\beta P)\|^2
 \ll\mathcal Q(D_{\min}/B+X^{-\kappa}).
$$

当 $r_\pi$ 为单位相位时，$D_{\min}$ 正可由 R47 的有限递推求出。这一界控制观测与其最佳剖面近似之间的差。要同真值比较，仍须计入剖面自身偏离 $1$ 的能量。最优性只对系数平方和成立，未声称对色散后的范数也最优。

**原校正项的假设。** 若要由 (9) 得到 $\|\widehat F-\widehat M\|^2\ll\mathcal Q L^{-K}$，原始 $\beta$ 需另满足 [冻结稿命题第二项](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L13-L78)。具体为 $|u|\le L^{O(1)}$，所有支撑素因子范数大于 $L^{C_r}$，$H\ge L^{C_g}$，$C_r,C_g$ 依目标 $K$ 充分大。在 $B>X^{0.40}$ 仍须原稿的独立光滑素元卷积，各素元范数至少 $X^c$。还要原始的 (SW)，即对任意固定对数幂的导子和范数高度、非主三次 Hecke 特征及任意指定范数 $X^{O(1)}$ 的互素排除，扭转系数和对每个固定 $D_0>0$ 均为 $O_{D_0}(BL^{-D_0})$。在这些条件下，只须 $D_w/B+|S(\beta)|^2B^{-5/3} E_a\ll L^{-K}$。无需为扰动系数另行假设 (SW)。正平方的 Poisson 非零立方项、Type I 的混合项和模型平方按 $1,-2,1$ 在主项上相消。混合项始终使用真实权，此处的扰动估计也没有把相位替成正质量。

## 3. 单素元的一种实际离散化

按 [冻结稿相位恒等式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/angular.tex#L802-L815)，$G(\pi)^3=-\pi/|\pi|$。可直接核对该符号。写 $q=N\pi,\chi=\chi_\pi$，Jacobi 和 $J=\sum_x\chi(x)\chi(1-x)$ 满足 $G(\pi)^3=J/\sqrt q$，由展开两份 Gauss 和按和变量分组及 $\chi(-1)=1$ 得到。模 $\pi$ 时多项式次数 $2(q-1)/3<q-1$，故 $\pi\mid J$。$\chi$ 在非零域元上三个值等频，写 $\chi(x)=\omega^{e_x}$，$e_x\in\{0,1,2\}$。在 $x\ne0,1$ 上两组指数和各为 $q-1$。用 $\omega=1-(1-\omega)$ 按 $(1-\omega)^2$ 展开，得 $J\equiv q-2\equiv-1\bmod3$。由 $|J|=\sqrt q$ 和唯一主生成元可知 $J=-\pi$。

取正整数 $m$，把 **实际** $G(\pi)$ 的辐角舍入到最近的 $3m$ 次单位根，平局向上。令 $d(s)=\lfloor s+1/2\rfloor-s$，$\eta=\pi_{\rm circ}/(3m)$，此处 $\pi_{\rm circ}$ 为圆周率。舍入值除以真值恰为

$$
 r_\pi=\exp\left(\frac{2\pi_{\rm circ}i}{3m}
 d\left(m\frac{\arg\pi}{2\pi_{\rm circ}}+\frac m2\right)\right).
$$

因为 $d$ 周期为一，三次根的分支差在括号中只增加整数。故 $|r_\pi-1|\le\eta$，且 $(r_\pi-1)/\eta$ 作为括号内变量的周期函数具有绝对有界的变差，含跳点。该公式只消去**相对误差**中的分支选择。从立方值仍不能单独恢复原相位。

对任何固定 $K$，在上一节原校正条件下，存在 $C_K$，使所有整数 $m\ge L^{C_K}$ 的这一舍入都保持校正平方 $\ll\mathcal Q L^{-K}$。证明如下。

* $a$ 侧由乘积望远镜有 $|R_a-1|\le\Omega(a)\eta\ll L/m$。同理 $D_w/B\ll L^{O(1)}/m^2$。
* $B\le X^{0.40}$ 或 $k\ge2$ 时直接用 (9)。$B>X^{0.40},k=1,m\le B^{1/4}$ 时，残差是 [单素元 BV 权](angle.md)，亦用 (9)。
* $m>B^{1/4}$ 时，一般三次大筛已给 $\|F(\Delta)\|^2\ll_\epsilon X^\epsilon\mathcal Q D/B$，$m^{-2}$ 的固定幂节省可吸收 $X^\epsilon$。从而无需设 $m$ 上界。

## 4. 复算和边界

[纯 Python 复算](verify.py) 与 [输出](checks.json) 使用四对分裂标签和两个惰性素元，在整数系数的分圆环内验证 Gauss 立方与 Jacobi 和。另核验 6216 对三次互反、111 行平方自由反演、5461 个导子权单项式、682 个精确比较条件和 7272 次舍入。式 (10) 的 2550 次拆分含 186 次单选均值为零的共轭碰撞。指数间隙用精确有理数检查分段线性函数的端点。可在本目录运行

```sh
python3 -B verify.py | cmp - checks.json
```

有限算术只核验上述代数环节。全部解析界来自证明及列明的输入，未从样本外推。仍开的最小问题是 $B\asymp\sqrt X$、单素元支撑、每枚素元的残差均任意时，能否保留同样的聚合均方界。第一处要补的是任意素元权在两种例外导子下的矩，双块复制需要一个正幂短块，单素元乘任意序列也不能照搬 $\Lambda$ 的短卷积恒等式。
