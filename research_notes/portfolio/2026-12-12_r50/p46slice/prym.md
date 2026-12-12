# 从三次预解式的根二等分重建 Galois 闭包

以下沿用[一维覆盖](slice.md)的记号，使用同一自然基域 $k$。以 $\mathcal C$ 表示三次预解式的 $S_3$ 分裂曲线，$\mathcal A$ 为它的符号二次商。记
$$
 \mathscr P=\ker\big(\operatorname{Nm}:
    J(\mathcal C)\to J(\mathcal A)\big)^0 .
$$
这是本篇中由三重覆定义的 Prym 曲面，与原始 P46 的二覆 Prym 区分。由亏格表，三类中维数都为二。

**结论。** 取[判别三次曲线](../p46net/net.md) $\Delta$，任选 $k$ 有理原点，例如 $[0:1:0]$。设 $g_1,g_2,g_3$ 是直线 $tb+c=0$ 与 $\Delta$ 的三个交点，视作 $k(\mathcal C)$ 上的点。用 $[2]^{-1}(\cdot)$ 表示取一个二等分点并添入它的坐标，则

$$
 \boxed{
 L^Z=k(\mathcal C)
 \big([2]^{-1}(g_1-g_2),[2]^{-1}(g_2-g_3)\big).
 }
 \tag{1}
$$

该扩张的几何二次特征恰由 $\mathscr P[2]$ 给出，全部定义在 $k$ 上。它包含[覆盖塔 (1)](slice.md)中四次有理映射的全部四个一般逆像 $x_i$。再对任意一个 $x_i$ 添 $\sqrt{v(x_i)/24}$ 即得整个 $L$。下文证明 (1) 在算术上也无需再乘未定常数，并确定整个 Prym 曲面的极化。

## 1　三个椭圆曲线商

按[铅笔的三个奇异成员](../p46net/net.md)，在 $[0:t:1]$ 上四点的三种划分正是 $tb+c=0$ 与 $\Delta$ 的交点。这个铅笔绕 $\xi_Q=[1:0:0]\notin\Delta$，故由投影 $\Delta\to\mathbf P^1_t$ 给出三次扩张。四点群已经是 $S_4$，所以三根分裂域为 $k(\mathcal C)$。三个根各给一个二次态射
$$
 g_i:\mathcal C\to\Delta .
$$
它们分别取不同的换位子群之商。$S_3$ 的三循环 $\sigma$ 循环置换这三个态射，且 $\mathcal A=\mathcal C/\langle\sigma\rangle$。

$\Delta$ 的全部二等分点在 $k$ 上有定义。用[二元四次式 (5)](../p46net/net.md)写
$w^2=Ax^4+Mx^2+D$，其中 $AD=81$。令 $d=9/A$，则 $d^2=D/A$。三个无不动点对合为
$$
 (x,w)\longmapsto(-x,-w),\qquad
 (x,w)\longmapsto(d/x,-dw/x^2),\qquad
 (x,w)\longmapsto(-d/x,dw/x^2).
$$
第一式在 $0,\infty$ 处也交换二覆的两点。后两式在 $x^2=\pm d$ 时将 $w$ 变为 $-w$，而 $M^2-4AD\ne0$ 保证此处 $w\ne0$。它们是三个不同的非零二等分点平移，均在 $k$ 上定义。借所选有理原点即可读出三个有理二等分点。

## 2　四维的 Prym 二扭

本节先在代数闭包上工作。令 $\pi:\mathcal C\to\mathcal A$。在 Jacobian 的二扭上，
$$
 \operatorname{Nm}_\pi\,\pi^*=[3]=1,\qquad
 \pi^*\operatorname{Nm}_\pi=1+\sigma+\sigma^2 .
$$
故 $1+\sigma+\sigma^2$ 的核为四维 $\mathbf F_2$ 空间。它就是 $\mathscr P[2]$，因为该 Prym 曲面的二扭已包含于核且维数为四。其上没有非零的 $\sigma$ 不动元。

对任一 $i$，$g_i^*:J(\Delta)[2]\to J(\mathcal C)[2]$ 单射。若某非平凡二扭被拉回为零，对应的连通 étale 二覆在 $\mathcal C$ 上分裂，则 $g_i$ 通过这个二覆分解。次数均为二，迫使 $\mathcal C$ 亏格为一，与[亏格表](slice.md)矛盾。

设 $\rho:\Delta\to\mathbf P^1_t$ 为上节的三次映射。三个拉回之和在 $J(\Delta)$ 上为零，因为它等于先沿 $\rho$ 取范数再从 $\mathbf P^1$ 拉回，而 $J(\mathbf P^1)=0$。这一等式可在避开分歧的点除子上直接看出，三个逆像分别由 $g_i$ 给出。于是每个 $g_i^*J(\Delta)[2]$ 都在 $\mathscr P[2]$ 中。两个不同像的公共元素会被两种不同换位固定，因而也被 $\sigma$ 固定，只能为零。因此

$$
 \boxed{\mathscr P[2]=g_1^*J(\Delta)[2]\oplus g_2^*J(\Delta)[2].}
 \tag{2}
$$

第一节的有理性也说明右边的十六个元素均定义于 $k$。

### 整个 Prym 曲面的乘积表示

实际上，在 $k$ 上有带极化同构
$$
 \boxed{
 J(\Delta)^2\xrightarrow{\ \sim\ }\mathscr P,\qquad
 (u,v)\longmapsto g_1^*u+g_2^*v,\qquad
 \lambda_{\mathscr P}\longleftrightarrow
 \begin{pmatrix}2&-1\\-1&2\end{pmatrix}.}
 \tag{3}
$$
这里 $\lambda_{\mathscr P}$ 是 $J(\mathcal C)$ 主极化的限制，右边以椭圆曲线的乘积主极化作识别。先看像落在 $\mathscr P$ 的理由。$\pi^*\operatorname{Nm}_\pi g_i^*=\sum_jg_j^*=0$，$\pi^*$ 核有限，连通像只能落在范数核的单位分量中。

在典范主极化下，$g_i^*$ 的对偶为 $g_{i,*}$，所以对角项为 $[2]$。固定 $i$ 的换位交换另两根，故 $g_{i,*}g_j^*$ 在 $j\ne i$ 时同值，由三个拉回之和为零，非对角项为 $[-1]$。由此得到 (3) 的拉回矩阵。其 Smith 因子为 $1,3$，极化次数为九。特别所写的态射是到 $\mathscr P$ 的同源。

令 $B_0=\pi^*J(\mathcal A)$，$d$ 为 $\pi^*$ 到其像的次数。由 $\operatorname{Nm}_\pi\pi^*=[3]$，核在三扭中，且当前特征下三扭 étale。若一个非零三扭拉回平凡，$\pi$ 便通过它定义的连通 étale 三覆分解，因次数均为三，该三覆必就是 $\pi$。反过来若 $\pi$ 为循环 étale 三覆，定义它的两个非平凡特征恰对应互逆的两个三扭类，无其他非零类给同一覆。因此当 $\mathcal A$ 亏格为二时 $d=3$，当亏格为一时 $d=1$。这两种情况的分歧分别为空与两个三重分歧点，见[惯性和亏格](slice.md)。

设 $J=J(\mathcal C)$。$B_0$ 的限制极化拉回到 $J(\mathcal A)$ 后为三倍主极化，故其次数为 $3^{2g(\mathcal A)}/d^2=9$。$B_0$ 的正交补就是 $\mathscr P$。具体地，包含 $B_0\hookrightarrow J$ 的对偶核是 $\widehat{J/B_0}$，故连通，经 $J$ 的主极化识别便是范数核的单位分量。反过来 $\mathscr P$ 的正交补是 $B_0$，由正交性和维数即得。于是两方限制极化的核都是同一个交群概形 $B_0\cap\mathscr P$，次数相同。$\lambda_{\mathscr P}$ 既已为九次，和 (3) 的拉回次数比较，同源次数的平方为一，得到所述同构。

## 3　群给出的 étale 覆盖

用 $V_4\subset S_4$ 表示恒等和三个双换位组成的 Klein 四元群。令
$E_0=\{e\in\mathbf F_2^4:\sum e_i=0\}$，
$Z$ 由全一向量生成。则

$$
 \operatorname{Gal}(L^Z/k(\mathcal C))
  =(E_0/Z)\times V_4\cong (\mathbf Z/2)^4 .
$$
确实，$E_0/Z$ 的三个非零向量自然对应三种两两划分，$V_4$ 在其上作用平凡。$\sigma$ 对上述两个因子都循环置换三个非零元素，所以该群的对偶上 $1+\sigma+\sigma^2=0$。

由[惯性计算](slice.md)，这个十六次扩张在 $\mathcal C$ 上处处 étale。几何上，连通 étale 二覆由非零二扭线丛给出。具体地，若二次子扩张写为 $\sqrt h$，则 $\operatorname{div}(h)=2D_h$，对应 $[D_h]\in J(\mathcal C)[2]$。反向从 $2D_h$ 的主函数构造二覆，常数在代数闭域上都是平方。因此这里的特征空间是 $J(\mathcal C)[2]$ 中被 $1+\sigma+\sigma^2$ 消去的四维子空间，由第二节它正是 $\mathscr P[2]$。

## 4　两个差的二等分

令 $F=k(\mathcal C)$。对 $P\in\Delta(F)$，任选 $2Q=P$，则
$\gamma\mapsto\gamma Q-Q$ 是取值于 $\Delta[2]$ 的 Kummer 特征。因 $\Delta[2]$ 全部有理，这给出 $\Delta(F)$ 到 $\Delta[2]$ 值特征群的同态。与 $\Delta[2]$ 的任意二值特征复合就得到 $F^\times/F^{\times2}$ 中的平方类。

几何上在 $\Delta$ 自身的泛点这样做，得到的三个非零平方类是 $[2]$ 的三个二次子覆，恰穷尽 $J(\Delta)[2]$ 的三个非零元素。沿 $g_i$ 拉回，同一个二值特征对应 $g_i^*T$，$T\in J(\Delta)[2]$。因此沿差 $g_1-g_2$、$g_2-g_3$ 所得的几何类分别为
$$
 g_1^*T+g_2^*T=g_3^*T,\qquad
 g_2^*T+g_3^*T=g_1^*T .
$$
由 (2) 它们合起来张成全部 $\mathscr P[2]$。故 (1) 右端在代数闭常数域上已有次数十六。两次二等分至多给十六次，故算术次数相同。

## 5　排除算术常数差

在 $F^\times/F^{\times2}$ 中比较两个四维特征空间，一边来自 $L^Z/F$，一边来自 (1) 右端。两者向几何平方类的限制都同构到上面求出的 $\mathscr P[2]$。两空间都在 $\sigma$ 作用下稳定。左边因 $L^Z/k(t)$ 正规，右边因
$(g_1-g_2)+(g_2-g_3)+(g_3-g_1)=0$
和 Kummer 取值的可加性。

同一几何类的两种提升相减，给出从 $\mathscr P[2]$ 到常数平方类的 $\sigma$ 等变线性映射。此处用了几何上成为平方的 $F$ 中元素只能相差常数平方类。因为若 $h$ 在代数闭常数域上有平方根，每个常数域 Galois 元素在根上作用为一个符号，除以对应常数二次域的生成根就得到 $F$ 中的平方根。基域是完美域，且 $F$ 几何整。常数上 $\sigma$ 恒等，故 $1+\sigma+\sigma^2$ 在目标上是恒等，在源上为零。映射只能为零，(1) 在基域上成立。

最后，中央同时翻转 $Z$ 固定全部四个 $x_i$，又在每个 $\sqrt{v(x_i)/24}$ 上取负。因此只需再加一个这样的根号就得到 $L$。此处只断言上述特定 Galois 闭包的重建，未将新出现的 Prym 曲面等同于原先的四维主极化商。

## 6　识别三种 $S_4$ 子域中的原四次式

对每个非零 $T\in J(\Delta)[2]$，以第四节的对应取 $[2]$ 的二值特征。用该特征分别作用于 $g_1-g_2$、$g_2-g_3$ 的二等分，得到两个二次子域，合成后记为 $M_T$。则

$$
 \boxed{k(\mathcal M)=M_{T_\tau},}
$$
其中 $T_\tau$ 就是[由极化核恢复的平移](../p46net/moduli.md)通过 $R\simeq\Delta$ 搬回的非零二等分点，以 $\Delta\simeq J(\Delta)$ 识别。

先看几何类。对 $\xi\in\Delta$，令 $A(\xi)$ 为[网中的对称矩阵](../p46net/net.md)。秩二二次曲线的两条直线由根号 $\sqrt{-\operatorname{adj}(A)_{jj}}$ 区分，其中取任一非零的主余子式。因为在对应的坐标平面限制成非退化二元式后，它的两个因子已经可区别。将根号除以任一非零一次型就给出函数域中的表示。

在 $\Delta$ 上记 $D_0=\mathcal O_\Delta(1)$，$L_0$ 为 $R$ 的平面一次线丛经核同构的拉回。$\operatorname{adj}(A)$ 的射影值是 $zz^t$，其中 $z$ 为核点。这些二次式无共同零点，故第 $jj$ 个主余子式的零除子恰为 $z_j=0$ 的两倍。上面根号的二扭类为 $L_0D_0^{-1}$。再看平面映射的 Jacobian 矩阵 $J(z)$，其伴随矩阵同样处处非零，射影值为 $(\tau z)\xi^t$。比较这个 Segre 映射的线丛得到
$$
 L_0^2\simeq\tau^*L_0\otimes D_0,\qquad
 L_0D_0^{-1}\simeq\tau^*L_0\otimes L_0^{-1}=T_\tau .
$$
最后一个等号用到 $L_0$ 的次数为三，而 $T_\tau$ 为二扭。

在 $F$ 上，区分三条奇异二次曲线的直线因子就给出全部四个点。从两种不同划分中各取一条直线，交点就是所求点。反过来，已知四点即可写出所有直线。于是 $k(\mathcal M)/F$ 的几何二次特征正是 $g_i^*T_\tau$ 张成的二维空间。第四节的差也给出这个空间，且两种算术提升都在 $\sigma$ 下稳定，第五节的常数排除逐字适用。

最后，三个 $M_T$ 各自都是 $k(t)$ 上的 $S_4$ 扩张。事实上
$$
 \operatorname{Gal}(L^Z/k(t))\simeq (V_2\oplus V_2)\rtimes S_3,
 \qquad V_2=\mathbf F_2^2,
$$
其中 $S_3$ 作自然的 $\operatorname{GL}_2(\mathbf F_2)$ 作用。因为 $S_4=V_4\rtimes S_3$，第三节的两个因子均为这一自然模。每个 $M_T$ 的两条生成特征独立，且由三个差之和为零知所张空间在整个 $S_3$ 下稳定，作用为自然模。相应商群为 $V_2\rtimes S_3\simeq S_4$。三个特征空间两两不同，由 (2) 即见。除这三种以外无其他包含 $F$ 的 $S_4$ 子域，因为自然模不可约，两个副本直和中的二维稳定子空间只能是两个坐标副本或一个等变同构的图，而自然模唯一可逆的等变自映射是恒等。
