# 从导子矩到实测平方能量

取 [本轮记号](README.md)。记 $D=\sum_b|\beta_b|^2$。定义

$$
 w(b)=\prod_{\pi\mid b}
 \left(1+(N\pi)^{-2/3}+(N\pi)^{-4/3}+(N\pi)^{-1}\right),
 \qquad D_w=\sum_b|\beta_b|^2 w(b).
$$

在下列任一情形，存在仅依赖固定参数的 $\kappa>0$ 使

$$
 \sum_a W_A(a)|F_u(a)|^2
   \ll \mathcal Q\{D_w/B+X^{-\kappa}\}.
 \tag{4}
$$

* $B\le X^{1/2-\delta}$，$\delta>0$ 固定，系数任意，$u$ 任意。
* 可到 $B\ll X^{1/2}$，系数为 [两个正幂长度块](two_blocks.md) 的平方自由卷积，允许该文的精确比较条件，$u$ 任意。
* 可到同一端点，系数为 [单素元角度权](angle.md)，$1+|u|\le B^{1/2-\delta}$。单素元情形在该文先处理单一模式及有限 Fourier 和，再用大筛处理余项。

三类均有平方自由 $b$ 支撑和统一的除数界。结论也适用于固定项数的和，各项满足适用的情形，$D_w$ 取合并后的实值。证明中只有大导子需要拆分系数。$a$ 侧未加平方自由限制，故 (4) 也控制加上该限制的正平方。

## 共同部分

沿用冻结稿 [未校正平方的 Poisson 展开和分离](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L130-L342)，只取其中 $d=1$。本节说明哪些界只用除数界，哪里保留精确系数，哪里换入新矩估计。外变量大筛指 [外变量扩张式](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L244-L257)。所有 $X^\epsilon$ 都只在有固定幂节省处使用。

**对角与大公因子。** 对角至多 $O(AD)=O(\mathcal Q D/B)$，这里用 $H\gg1$。非对角写 $b_i=fp_i,\ f=(b_1,b_2),\ F=Nf$。将 $(a,f)=1$ 反演成 $a=mx,\ m\mid f,\ M=Nm$。Poisson 项的零频消失，非零频范数尺度为

$$
 H'=HM/F^2.
$$

固定充分小的 $\rho>0$。若 $F\ge X^\rho$ 且 $H<X^{\rho/2}$，则 $H'\le X^{-\rho/2}$，所有非零频都在任意次幂衰减的尾部。若 $H\ge X^{\rho/2}$，回原平方对 $1_{N(b_1,b_2)\ge X^\rho}$ 作因子反演，系数至多 $\tau(e)$，且 $Ne\ge X^\rho$。抽出 $e$ 后，公共三次符号的绝对值至多一，其余固定相位进入系数。外变量大筛在 $Ne\asymp E$ 层给

$$
 \ll_\epsilon X^\epsilon E\{A+(AB/E)^{2/3}\}B/E
 =X^\epsilon(AB+\mathcal Q E^{-2/3}).
$$

这里 $A\gg B/E$，去掉对角的代价也至多 $X^\epsilon AB$。两项相对 $\mathcal Q$ 都有固定幂节省。

**分离。** 当 $F<X^\rho$，两个 $p_i$ 都非平凡。把已经算出的 Poisson 表达式形式延拓到所有 $p_i$，用 $\sum_{l\mid(p_1,p_2)}\mu(l)$ 恢复互素限制。此步没有对非互素对使用互素的 Poisson 恒等式。写 $p_i=ln_i,\ V=Nl,\ B'=B/(FV)$。固定非零频范数层 $Nh\asymp J$，记 $k=J/H'$。径向变换和两个范数变量作 Mellin 分离，对 $h$ 作 Cauchy。所需平方和形如

$$
 \sum_{h\in\mathcal O,\ Nh\asymp J}
 \left|\sum_n \beta_{fln} (Nn)^{iu'}
             \chi_n\big(h(fm)^{-1}\big)\right|^2 .
 \tag{5}
$$

固定互素条件和模一因子可进系数，$h$ 上的排除可丢弃。$u'$ 为 $u$ 加一个公共实移位。两侧移位可不同，Cauchy 后用两个平方的平均。光滑截断只用于范数比上的公共核，取其在全部所需支撑上等于一。由固定阶数的分部积分，核绝对值除去预因子 $AF/(MB)$ 后，至多

$$
 C_R(1+k)^{-R}(1+|v_1|+|v_2|)^{-R}.
$$

$v_i$ 是两侧移位，$R$ 可任取。截到 $k,|v_i|\le X^{\rho'}$ 损失任意小，$0<\rho'\ll\rho$。这与原 $u$ 的大小无关。用 $J^{1/3}B'^2$ 作 (5) 的比较量，归一化系数恰为

$$
 \frac{AF}{MB}\frac{J^{1/3}B'^2}{\mathcal Q}
  =k^{1/3} F^{-5/3} M^{-2/3} V^{-2}.
 \tag{6}
$$

对任意 $H'>0$，$\sum_{J\text{ 二进}}(J/H')^{1/3}(1+J/H')^{-R}\ll_R1$，只需 $R>1/3$。下文小导子估计会保留这点。

当 $V\ge X^\rho$，外变量大筛相对比较量给出 $X^\epsilon$ 乘以 $J^{2/3}/B',\ (J/B')^{1/3},\ 1$ 三项。因 $J\ll X^{\rho'} B/F$，乘上 (6) 中的 $V^{-2}$ 并在该 $l$ 层求和，依次至多为

$$
 \ll_\epsilon X^\epsilon
 \left\{X^{2\rho'/3}(B/F)^{-1/3},\
 X^{\rho'/3}V^{-2/3},\ V^{-1}\right\}.
$$

各项均有固定幂节省。$f,m$ 的权绝对可和。

## 小导子保留能量

余下 $F,V<X^\rho$。照 [冻结稿的频率分解](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L338-L427)，写 $h=\zeta\lambda^i p q^2 j^3$，$\lambda=\sqrt{-3}$，$\zeta$ 为单位，$0\le i\le2$，$p,q$ 互素平方自由，$Np\asymp P,\ Nq\asymp Q$。$PQ^2\ll J$，$j$ 的个数至多 $O((J/(PQ^2))^{1/3})$。对固定 $j$，行是 $\psi_{pq}$，立方部分只排除 $(n,j)>1$。其余单位和固定因子全可并入系数。可扩大到完整的 $p,q$ 层，因为已取绝对值平方。

当 $PQ^2<X^{0.003}$，有 $(PQ)^2\le X^{0.006}\ll B'$。普通大筛无小幂损失，故对每个 $j$ 的行平方和至多

$$
 C B'\sum_n |\beta_{fln}|^2 .
$$

除以 $B'^2(PQ^2)^{1/3}$，再用 $j$ 个数恢复 (5) 的比较量，恰多出因子 $(PQ^2)^{-1/3}$。在二进 $P,Q\ge1$ 上绝对可和。移位、$k$ 也绝对可和或可积。于是由 (6)，全部小导子相对 $\mathcal Q$ 的代价为

$$
 \ll\sum_{f,l}\sum_{m\mid f}
 F^{-5/3}M^{-2/3}V^{-2}\frac{1}{B'}
 \sum_n|\beta_{fln}|^2
 \le \frac1B\sum_b|\beta_b|^2
 \sum_{fl\mid b} F^{-2/3}V^{-1}\sum_{m\mid f}M^{-2/3}.
$$

因 $b$ 平方自由，每枚素元有四种归属，分别是留在 $n$、落在 $f$ 而不在 $m$、落在 $m$、落在 $l$。故内权准确等于 $w(b)$。无需对各层先作除数上界。此处包括单位导子及非零立方频率，**不**取其带符号的主项。

## 大导子获得固定幂节省

对 $PQ^2\ge X^{0.003}$，证明在每个 $j$ 上相对 $B'^2(PQ^2)^{1/3}$ 都有固定幂节省。若对任意小的固定 $\rho,\rho'$ 和任意正节省都失败，可依次取 $\rho\to0,\ \rho'/\rho\to0$ 的反例，再过子列使所有长度指数收敛。于是 $Y=B'=B^{1+o(1)}$，$PQ^2\le Y^{1+o(1)}$。先允许任意除数有界系数，$\tau(fl)^{O(1)}=Y^{o(1)}$。按 $\log_Y P,\log_Y Q$ 的极限值分三种情况。

* 前者较大时固定 $q$，用平方自由三次大筛，所得三项比为
$$
 P^{2/3}Q^{1/3}/Y,\quad (Q/P)^{1/3},\quad (PQ/Y)^{1/3}
$$
乘任意小幂。仅极限 $(1,0)$ 可能不省。
* 后者较大时固定 $p$，同理三项变为
$$
 P^{2/3}Q^{1/3}/Y,\quad (P/Q)^{2/3},\quad (P^2/Y)^{1/3}.
$$
均有严格节省。
* 两者同为 $v$ 时有 $0<v\le1/3$。普通大筛给 $Y^{-v+o(1)}+Y^{3v-1+o(1)}$，仅剩 $v=1/3$。

两个例外都要求 $PQ^2=Y^{1+o(1)}$，从而 $H\ge B^{1-o(1)}$，强制 $B=X^{1/2+o(1)}$。第一类系数本无此情形。

双块情形令 $r=fl$。若 $r$ 不平方自由则系数全零。否则在 $(n,r)=1$ 上有精确分配

$$
 \beta_{rn}=\mu^2(n)
 \sum_{r_1r_2=r}\ \sum_{xy=n}\alpha(r_1x)\nu(r_2y).
$$

互素排除置入两块。比较条件的两侧分别改成在 $r_1x,r_2y$ 上求值。$Nr=Y^{o(1)}$，新长度下界指数可取原 $c/2$，因子分配与系数放大仅花 $Y^{o(1)}$。由 [双块矩 (1)](two_blocks.md)，极限配置有固定幂节省。可取矩邻域再缩到节省指数的四分之一以内，使当地比较量也足够大。所有范数相位都是完全积性的有界扭转。

单素元情形强制 $f=l=1$。固定扭转与排除的范数均为 $Y^{o(1)}$，包括立方部分 $j$。当原模式和 $u$ 比 $Y^{1/2}$ 小固定幂时，移位 $X^{\rho'}$ 仍保留这一性质。[角度矩](angle.md) 排除这两个极限配置。有限 Fourier 和在系数绝对值之和至多对数幂时，只付对数幂。

因此在某组固定充分小的 $\rho,\rho'$ 下，三种情况都有统一正节省，所有小幂损失均可在此后选定。将 $j$ 个数、(6) 的可和因子及对数个层求和，所得代价 $\ll\mathcal Q X^{-\kappa}$。结合前两节得 (4)。这里的 $\kappa$ 未给数值，双块的显式邻域节省不能直接当作整个 Poisson 展开的节省。
