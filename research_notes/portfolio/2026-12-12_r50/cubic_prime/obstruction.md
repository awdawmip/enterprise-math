# 第一端点有许多线性无关的大值方向

沿用[正文记号](README.md)。令 $\mathcal P=\{\pi\text{ 为主素元}:Y\le N\pi\le2Y\}$，$L=\log Y$。令 $W$ 为非负光滑函数，支撑在 $(1,2)$ 内且不恒为零。第一端点的矩阵和输出范数为

$$
 T b(p)=\sum_{\pi\in\mathcal P} b_\pi\chi_\pi(p),\qquad
 \|f\|_W^2=\sum_{p\ {\rm squarefree}} W(Np/Y)|f(p)|^2 .
$$

这里 $p$ 可合成。输入用通常平方和 $D(b)$，内积约定第一位置线性。下文采用[冻结稿 Type I 命题](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L486-L512)及其[平方自由格点计数](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex#L549-L566)。另用固定模 3 的算术级数素数定理，得 $|\mathcal P|\asymp Y/L$。下界用分裂素数，上界另加 $O(\sqrt Y)$ 个惰性标签即可。

**命题。** 对充分大的 $Y$ 以及 $1\le U\le Y^{1/200}$，存在维数 $\gg U$ 的复线性子空间 $\mathcal V\subset\mathbb C^{\mathcal P}$，使对全部 $b\in\mathcal V$ 有

$$
 \|Tb\|_W^2\gg \frac{Y^{4/3}}{U^{1/3}L}\,D(b).
 \tag{2}
$$

尤其当 $U$ 缓慢增长时，删去固定个数的输入或输出方向不能使所有有界系数得到统一固定幂节省。文末给出 (SW) 等额外限制下的具体量词。

## 1. Type I 给出相位投影

对平方自由主生成元 $u$，$Nu\asymp U$，令 $w(x)=x^{-1/6}$，定义输入与输出向量

$$
 b_u(\pi)=\overline{G(\pi)}\,\chi_u(\pi) w(N\pi/Y),\qquad
 g_u(p)=G(p)\overline{\chi_u(p)}w(Np/Y).
$$

$Nu<Y$，故 $\pi\nmid u$。逐项有

$$
 \overline{G(p)}\,\chi_{\pi u}(p)
   =G(\pi u)\overline{G(p\pi u)} .
$$

若 $p$ 与 $\pi u$ 有公因子，两侧同为零。其余情形由扭曲乘法直接得到。对任意 $|b_\pi|\le1$，代入 Type I，取层变量为 $\pi u$，全理想变量为 $p$，权为 $Ww$，外系数为 $b_\pi G(\pi u)$。在必要处对整个式子取共轭。层长度为 $YU$，总尺度为 $Y^2U$，有 $YU\ll(Y^2U)^{0.51}$。乘 $\mu^2(p)$ 的要求在原项由 $G$ 自动施加，在模型项由 $\mu^2(p\pi u)$ 保留。于是

$$
 \langle Tb,g_u\rangle_W =
 c_*Y^{-1/3}(Nu)^{-1/6}G(u)\,\|g_u\|_W^2
              \langle b,b_u\rangle
 +O\big((Y^2U)^{5/6-1/100}\big) .
 \tag{3}
$$

确切地，$\mu^2(p\pi u)$ 要求 $p$ 平方自由、$(p,u)=1$、$\pi\nmid p$。最后这一排除改成不排除时，对每个 $\pi$ 只增 $O(1)$ 个标签，总价 $O(Y^{2/3}U^{-1/6})$，已计入误差。注意 (3) 的输入是**有界坐标**。后文只把它施于各个 $b_v$，不会把这个误差直接当作从单位球得到的算子误差。

取 $u=1$，有 $\|g_1\|_W^2\asymp Y$，$D(b_1)\asymp Y/L$，仅用 (3) 和 Cauchy 已给

$$
 \|T b_1\|_W^2\gg Y^{7/3}/L^2 .
$$

## 2. 两组小导子向量

可选一组 $\mathcal U$，含 $\asymp U$ 枚 $Nu\asymp U$ 的平方自由主生成元，满足

$$
 \|g_u\|_W^2\asymp Y,\quad
 \left\|\sum_{u\in\mathcal U} z_u g_u\right\|_W^2\ll Y\sum|z_u|^2,\quad
 \left\|\sum_{u\in\mathcal U} z_u b_u\right\|_2^2\ll (Y/L)\sum|z_u|^2 .
 \tag{4}
$$

第一项来自平方自由计数。$\|g_u\|_W^2$ 的主项是固定正常数乘 $Y\prod_{\pi\mid u}(1+1/N\pi)^{-1}$，误差 $O_\epsilon(Y^{1/2+\epsilon})$。在 $Nu\asymp U$ 上有 $\asymp U$ 个平方自由标签，且

$$
 \sum_{Nu\asymp U}\sum_{\pi\mid u}\frac1{N\pi}\ll U\sum_\pi(N\pi)^{-2}\ll U .
$$

故可保留正比例的标签，使乘积统一有正下界。有界的小 $U$ 取单标签 $u=1$ 并放宽固定比例常数。

为证其余两项，先记一个粗糙的格点估计。若 $u\ne v$，则 $\chi_u\overline{\chi_v}$ 在模 $3uv$ 的主生成元剩余类上总和为零，因为至少一个局部非主特征未消去。对固定光滑紧支撑权和范数尺度 $Z$，每类的格点数之差受 $O(1+\sqrt{Z/N(3uv)})$ 控制。由平移格的基本域覆盖圆盘及分部求和可得。相加后，扭转和为

$$
 O(U^2+U\sqrt Z) .
 \tag{5}
$$

在 $g$ 的非对角内积中用 $\mu^2(p)=\sum_{d^2\mid p}\mu(d)$，非互素 $d$ 项直接为零，其余在 (5) 中取 $Z=Y/(Nd)^2$。得 $O(\sqrt Y(U^2+UL))$。绝对行和加上对角为 $O(Y)$，证第二项。

**素元上的对数因子。** 对第三项，选 $Z_0=Y^{1/100}$，$\mathcal D$ 为范数至多 $Z_0$ 的平方自由标签。置 $\phi(k)=N k\prod_{\pi\mid k}(1-1/N\pi)$，并取

$$
 \mathcal G=\sum_{k\in\mathcal D}1/\phi(k)\gg\log Z_0,\qquad
 y_k=\mu(k)/(\phi(k)\mathcal G),\qquad
 \lambda_d=Nd\sum_{k\in\mathcal D,\ d\mid k}\mu(k/d)y_k .
$$

第一式用平方自由标签计数和分部求和。于是 $\lambda_1=1,\ |\lambda_d|\le Nd$，且

$$
 \sum_{d,f}\frac{\lambda_d\lambda_f}{N[d,f]}
 =\sum_k\phi(k)\left(\sum_{k\mid d}\frac{\lambda_d}{Nd}\right)^2
 =\sum_k\phi(k)y_k^2=\mathcal G^{-1}.
 \tag{6}
$$

这里 $[d,f]$ 表示最小公倍理想的主生成元。第一步用 $N(d,f)=\sum_{k\mid(d,f)}\phi(k)$，第二步用有限 Möbius 反演。

取固定光滑非负 $W_1$ 在 $[1,2]$ 上大于等于 1，紧支撑在正半轴。因 $w$ 在此区间至多为 1，所求平方和被下式控制

$$
 \sum_n W_1(Nn/Y)
  \left(\sum_{d\in\mathcal D,\ d\mid n}\lambda_d\right)^2
  \left|\sum_{u\in\mathcal U}z_u\chi_u(n)\right|^2 .
$$

对角内积先用 $|\chi_u(n)|^2\le1$，再展开除数平方，由 (6) 及普通格点计数得 $O(Y/\mathcal G+Z_0^4\sqrt Y)$。非对角内积展开后，对每个 $[d,f]$ 的倍数上用 (5)。若 $[d,f]$ 与 $uv$ 不互素则为零。故绝对值至多 $O(Z_0^4(U^2+U\sqrt Y))$。这里 $\sum|\lambda_d|\ll Z_0^2$ 足够。再乘 $O(U)$ 个标签仍为 $o(Y/L)$，绝对行和给出 (4) 的第三项。

## 3. 按维数保持下界

取 $A_{uv}=\langle b_v,b_u\rangle$，$C_{uv}=\langle Tb_v,g_u\rangle_W$。由 (4)，$A$ 的谱范数为 $O(Y/L)$，而每一对角元均 $\asymp Y/L$。由迹知至少 $\gg U$ 个特征值 $\gg Y/L$。令 $E_0$ 为这些特征向量张成的空间。对 $z\in E_0$ 有

$$
 \left\|Az\right\|_2\gg (Y/L)\|z\|_2,\qquad
 b=\sum_v z_v b_v,\quad D(b)\asymp (Y/L)\|z\|_2^2.
$$

以 (3) 的显式标量作对角阵 $D_0$，则 $C=D_0 A+\mathcal E$，每个对角因子的模均 $\asymp Y^{2/3}U^{-1/6}$。误差阵的谱范数至多 $O(U(Y^2U)^{5/6-1/100})$。与 $Y^{5/3}U^{-1/6}/L$ 相比，其比值至多

$$
 O(LY^{-1/50}U^{199/100})=O(LY^{-201/20000}).
$$

因此 $\|Cz\|_2\gg Y^{5/3}U^{-1/6}\|z\|_2/L$。由 (4) 的第二项取对偶，$\|Cz\|_2^2\ll Y\|Tb\|_W^2$。代入 $D(b)$，即得 (2)。$z\mapsto b$ 在 $E_0$ 上单射。

## 4. 任意低秩移除与 (SW)

固定任意 $o(U)$ 条复线性约束，要求 $b$ 满足这些齐次条件。它们可以包括任意秩 $o(U)$ 的线性映射 $R$ 的条件 $Rb=0$，亦可要求 $Tb$ 与指定的 $o(U)$ 个输出方向正交。将条件拉回 $E_0$，仍有维数 $m\gg U$。存在满足这些条件的单位向量 $z$ 使 $\max_{\pi}|b_\pi|\ll\sqrt L$。事实上取该子空间的一组正交归一基，对每个基向量配独立等概率正负号，求和再除以 $\sqrt m$。每个坐标 $b_\pi$ 由一个平方范数 $\ll U$ 的系数向量作用于 $z$ 得到。由 $\cosh t\le\exp(t^2/2)$ 对实、虚部各作指数矩估计，尾概率 $\ll\exp(-c t^2)$。在 $O(Y)$ 个标签上取并集即得所需选择。

将 $b$ 除以适当的 $C\sqrt L$，得

$$
 |b_\pi|\le1,\qquad D(b)\asymp Y/L^2,\qquad
 \|(T-R)b\|_W^2=\|Tb\|_W^2\gg Y^{7/3}U^{-1/3}L^{-3}.
 \tag{7}
$$

特别取 $U=\exp(\sqrt L)$，$Z=\exp(L^{1/3})$。可同时施加

$$
 \sum_{\pi\in\mathcal P}
 b_\pi\, G(\pi)^j \,\Theta_\ell(\pi)\,
 \chi(\pi)\big(\log(N\pi/Y)\big)^a=0
$$

给 $j=-1,0,1$，$|\ell|\le Z,\ 0\le a\le\lceil Z^2\rceil$，以及全部有限导子范数至多 $Z$、平凡无穷型的有限阶射线类特征 $\chi$，含主特征。$\Theta_\ell(\pi)=(\pi/|\pi|)^\ell$。特征数 $O(Z^2)$，因为类数一，每个模的类群大小至多模范数。故条件数 $O(Z^5)=o(U)$。采用本原代表即可，考虑对数幂以内模数时，大素元不遇到额外模因子。

在 $|t|\le Z$ 以内，用上述次数的 Taylor 多项式代入 $\exp(it\log(N\pi/Y))$，由 $|\log(N\pi/Y)|\le\log2$ 得误差 $\ll\exp(-c Z^2\log Z)$。再施加任何指定范数 $Y^{O(1)}$ 的互素排除，仅删除 $O(1)$ 个素元标签。因此这些有界权满足[冻结稿 (SW)](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dispersion.tex#L40-L51)，并让含上述 Gauss 幂和角模的同类低导子检验都达到任意对数幂节省。但 (7) 为 $Y^{7/3-o(1)}$，排除了该端点对所有这些权的任何固定幂节省。

这里反驳的是把[例外矩命题](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/dual.tex#L39-L67)的系数条件改成任意有界单素元权的版本。原命题要求独立光滑素元卷积，本论证没有给它反例。式 (2) 的尺度仍小于 $Y^{4/3}D(b)$，故也没有否定保留系数能量的端点估计。
