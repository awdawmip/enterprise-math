# 前两面上每个切片的三参数提升

在[定理](README.md)的 $h=1$ 情形中固定一个有非零项的 $t$，略去该下标。记
$$
 X=S_1\times S_2,\qquad Y=\bigcup_{n_{uv}\ne0}\Gamma_u\times\Gamma_v,\qquad
 W=\sum n_{uv}[\mathcal O_{\Gamma_u\times\Gamma_v}]\in K_0^Y(X).
$$
本节证明 $W$ 可在其原支撑 $Y$ 上提升到三个参数的族 $X'$，其左上块为
$$
 Z'=\begin{pmatrix}r&\lambda z\\z&s\end{pmatrix},
 \qquad R=\mathbf C[r,s,z]/(r,s,z)^2.
 \tag{1}
$$
图格变形取自[前篇第 1 节](../hodge/nine.md)，即 $x$ 的格增量为 $\alpha+Z'\bar\beta$，$y$ 的为 $\beta+(Z')^t\bar\alpha$。这是射影代数变形，加法和乘法自映射均由格上的运算给出并由 GAGA 代数化。特别 $[N]$ 在本族上是有限 étale 映射，可由中央纤维的有限 étale 性、相对光滑性和射影性检验。写 $\bar X=X'/(z)$。在 $\bar X$ 上两个面独立作对角变形，所有相位图各自提升。

## 1　绝对类先提升

若第一相位只有一个值 $u$，由[条件 (2)](README.md) 的第一行，每个有效 $v$ 均为 $\lambda u$。同理若第二相位只有一个值。此时直接提升这张图即可。事实上只要 $v=\lambda u$，
$$
 (Z')^t=\operatorname{diag}(u,v) Z'\operatorname{diag}(\bar u,\bar v),
$$
故图的格平移保留图方程，得到沿 (1) 的光滑闭嵌入，见[前篇第 4 节](../hodge/ranks.md)。以下两种相位各至少有两个有效取值。

在绝对群 $K_0(S_2)_{\mathbf Q}$ 中有
$$
 \sum_v n_{uv}[\mathcal O_{\Gamma_v}]
   =\frac{\sum_v n_{uv}e(v)}{e(\lambda u)}
      [\mathcal O_{\Gamma_{\lambda u}}] .
 \tag{2}
$$
第二行向量条件给出 $\sum_v n_{uv}e(v)(v-\lambda u)=0$，还可对它取共轭。于是两边在上同调中的一阶 Chern 项相等。每张图的法线平凡，结构层的 Chow Chern 特征只有该除子类。对称除子张成的有理空间在上同调中单射，因为线丛在 $\operatorname{Pic}^0$ 中时对称意味着二阶扭结。由有理 Chern 特征同构得 (2)。与各 $\Gamma_u$ 作外积，可知 $W$ 的绝对像有有理提升。此步允许 (2) 右边出现原支撑以外的图，后面的带支撑提升始终使用左边的原图。

## 2　最低层的障碍

记 $D_u=\Gamma_u\times S_2,\ D'_v=S_1\times\Gamma_v$，上标横线表示在 $\bar X$ 上的对角提升。每个图交类是两个除子结构层在带支撑 $K$ 理论中的积，因为相交横截。一个除子结构层在 $\tau_{\ge1}$ 中有带支撑代表，投到 $H^1_D(\mathcal O^\times)$ 后为线丛 $\mathcal O(D)$ 连同补集上的自然平凡化。这可用两项复形 $[\mathcal O(-D)\to\mathcal O]$ 取行列式验证。等价地，$\mathcal K_0$ 为秩层，带真闭支撑的秩为零，$\tau_{\ge1}$ 的首项由行列式计算。相乘给出 $W$ 在 $\tau_{\ge2}$ 中的代表，其首项是两个带支撑单位类的符号乘积。所用过滤乘法由谱层的乘法
$\tau_{\ge1}K\otimes\tau_{\ge1}K\to\tau_{\ge2}K$
给出，因左侧为 2 连通截断范围，故乘法可分解至右侧。

用[相对群 (1)–(4)](relative.md)计算该代表的 $\partial W$ 在
$H^3_Y(\mathcal R_2)$ 中的像。对单个 $D$ 记
$$
 c(\bar D)\in H^1_D(X,\Omega^1_{\bar X/\mathbf Q}|_X)
$$
为上述带平凡化的对角提升线丛取 $d\log$ 并限制系数到 $X$ 的类。令
$h_D\in H^2_D(X,\mathcal O_X)$
为该线丛连同平凡化从 $\bar X$ 到 $X'$ 的连接类，去掉因子 $z$。有自然映射
$$
 J:\Omega^1_{\bar X/\mathbf Q}|_X\longrightarrow I\Omega^1_{X'/\mathbf Q},
 \qquad df\longmapsto z\,d\widehat f ,
 \tag{3}
$$
$\widehat f$ 为任意提升。它良定，因为 $z\,dz=0$ 且 $z I=0$。

$\partial W$ 的首项是下列两类之和，每一类允许一个统一的符号。杯积后把支撑扩大到 $Y$。
$$
 \sum_{u,v} n_{uv} J_*\big(c(\bar D_u)\cup h_{D'_v}\big),\qquad
 \sum_{u,v} n_{uv} J_*\big(h_{D_u}\cup c(\bar D'_v)\big).
 \tag{4}
$$
确实，在 $\bar X$ 上先取两个带支撑的单位 1 余圈，再任意提升到 $X'$ 的单位上链。其上边界形如 $1+z h$。对符号杯积用上链 Leibniz 公式，按[相对群 (4)](relative.md)，所得项正是 (4)。交换单位的顺序至多改动统一符号，两个 $1+z h$ 的符号为零。此计算可在 Godement 余单纯解消上执行。每一项由茎的乘积构造，取带支撑截面时仅保留相应点的因子，所以层满射允许逐项提升上链。Alexander–Whitney 乘法保交支撑且满足该微分公式。

## 3　带支撑的除子连接类

对光滑除子 $D$，局部方程 $f_i$ 在两个提升图之间相差一个单位因子和 $z$ 乘误差。将误差限制到 $D$ 后按法向坐标变换，即为嵌入提升的 $H^1(D,N_{D/X})$ 类。它映到 $H^2_D(\mathcal O_X)$ 正给出 $h_D$，符号按过渡方向选择。具体地，对角族上的方程和过渡单位满足 $\bar f_i=\bar g_{ij}\bar f_j$，提升后若差为 $z a_{ij}$，则补集上相应比值的一次差为 $a_{ij}/f_i$，这里分母已取中央纤维。模正则函数只依赖 $a_{ij}|_D$，给出
$$
 N_{D/X}=\mathcal O(D)/\mathcal O
   \longrightarrow \mathcal H^1_D(\mathcal O_X).
$$
因除子局部主，局部支撑层仅有一次，故可在上述层上取 $H^1$。同理 $c(\bar D)$ 的局部代表为 $d\bar f_i/\bar f_i$ 限制系数到中央纤维后模正则形式，是一个简单极点类。这说明它乘以 $H^1(\mathcal O)$ 的类时，乘法只依赖后者在 $D$ 上的限制。

在 $D'_v$ 上用 $y_2-vx_2$ 的局部线性部分平凡化法向，令 $\tau_v\in H^1_{\Gamma_v}(S_2,\mathcal O)$ 是该平凡化中法向常数 1 的简单极点像。由 (1) 的格平移，沿 $z$ 的法向跳跃为 $\lambda\bar\alpha_1-v\bar\beta_1$。这是 $H^1(D'_v,N)$ 中来自 $S_1$ 的
$$
 \eta_v=\lambda\,d\bar x_1-v\,d\bar y_1 .
$$
这里通过 Dolbeault 表示计算相干上同调类，上述常数格余圈有反全纯线性原函数。GAGA 只在相干法丛类上使用，随后用代数简单极点映射。因此
$$
 h_{D'_v}=\eta_v\boxtimes\tau_v,\qquad
 h_{D_u}=\tau_u\boxtimes\eta'_u,\qquad
 \eta'_u=d\bar x_2-\lambda u\,d\bar y_2
 \tag{5}
$$
成立至每种统一符号。$\tau_u$ 同理取第一面上的法向常数。

## 4　逐线消去

第一类 (4) 中固定 $v$，令 $L=\bigcup_{u:n_{uv}\ne0}\Gamma_u\subset S_1$，$\bar S_1$ 为单参数 $r$ 的对角族。由 (5)，只需证明
$$
 \sum_u n_{uv}\,c(\bar\Gamma_u)\cup\eta_v=0
 \quad\text{于}\quad
 H^2_L(S_1,\Omega^1_{\bar S_1/\mathbf Q}|_{S_1}).
 \tag{6}
$$
因为 $\bar D_u$ 从该面拉回，外积 $\tau_v$ 后支撑正落在 $L\times\Gamma_v$，这个并已在 $Y$ 内。

若只有一个 $u$，[定理的相位条件 (2)](README.md) 即 $\lambda-v\bar u=0$，所以 $\eta_v$ 在 $\Gamma_u$ 上限制为零。用前节的简单极点描述即得 (6)。若有至少两个不同 $u$，任两条不同图的定义同态组成到 $E^2$ 的同源，所以这两图之和丰沛。其余各图为 nef，故 $L$ 丰沛，补集仿射。于是 (6) 中带支撑的二次群同构于绝对二次群。

投到 $\Omega^1_{S_1/\mathbf C}$ 后，绝对类由
$$
 c_1(\Gamma_u)=\tfrac i2\,e(u)
    (dy_1-u\,dx_1)\wedge(d\bar y_1-\bar u\,d\bar x_1)
$$
与 $\eta_v$ 的外积计算，$d\log$ 到该公式的通用常数无关紧要。两个全纯分量为
$\sum n_{uv}e(u)(\lambda-v\bar u)(1,-u)$
的统一倍数，故为零。投影的层核为
$\mathcal O_{S_1}\otimes_\mathbf C
 (\Omega^1_{\mathbf C[r]/(r^2)\,/\,\mathbf Q}\otimes\mathbf C)$，
这里最后一次张量沿底环取中央纤维。取逆 $[-1]$ 在此核的二次上同调上为正，因为在底上恒等，在 $H^2(\mathcal O)$ 上也为正。(6) 的类则为负，因图在对角族中保持对称而 $\eta_v$ 为负。故投影为零已足够。

对第二类 (4) 固定 $u$，在 $S_2$ 上得到的两分量为
$\sum n_{uv} e(v)(1-\lambda u\bar v)(1,-v)$
的统一倍数，按另一行条件同样为零。至此 $\partial W$ 的最低层消失。

## 5　最高层的检测

将 [相对群 (2)](relative.md) 用于四维 $X$。上一节说明有
$$
 \gamma\in H^4_Y(X,\mathcal R_3)
 \quad\text{映到}\quad \partial W\in K_{-1}^Y(X',X).
 \tag{7}
$$
这是先把边界提升到 $\tau_{\ge3}$，再用 $\tau_{\ge4}$ 在总次数 $-1,-2$ 均无项。接下来用两个映射
$$
 H^4_Y(X,\mathcal R_3)\longrightarrow H^4(X,\mathcal R_3)
    \longrightarrow K_{-1}(X',X)
 \tag{8}
$$
的单射性。

**第一个映射。** 对有限秩向量丛 $F$ 和任意闭集 $L\subset X$，Serre 对偶给出
$$
 H^p_L(X,F)^\vee=
 \varprojlim_a H^{4-p}(L_a,(F^\vee\otimes\omega_X)|_{L_a}),
 \tag{9}
$$
$L_a$ 由定义理想的 $a$ 次幂给出。确实，左边取对偶前为
$\varinjlim_a\operatorname{Ext}^p_X(\mathcal O_{L_a},F)$，对每项用光滑射影簇上的 Serre 对偶，再取逆极限。特别 $H^4_L(\mathcal O)$ 的对偶可由沿 $L$ 的形式函数乘一个固定的体积形式表示。

对 $L=Y$，任何形式函数限制到每个分量的形式邻域后都是该分量法向上的幂级数。原因是互素高斯系数可补成可逆矩阵，每个图因而有椭圆补因子，每个乘积分量也有乘积补因子，各级法向系数在完备连通分量上均为常数。在共同原点取形式对数，各补投影都是线性映射。于是此处的同一幂级数沿每个分量的切空间均不变。两面各至少两种相位，所以这些切空间张成 $T_0X$，幂级数只能为常数。

这里也用到一个不要求张满的事实。沿任意一组这类分量之并的形式函数，取在原点的形式芽是单射。若此芽为零，刚才的乘积分裂先给出在每个分量的形式邻域上为零。对每个闭点取过它的一个分量，得该闭点的完整形式芽也为零。各固定厚度的截面在所有闭点的完备化中为零，故由忠实平坦性它本身为零。

由此，忘掉 $Y$ 的支撑在 $H^4(\mathcal O)$ 层面为同构。在 $H^3(\mathcal O)$ 层面为满射，因为对偶映射在 $H^1(\omega_X)$ 上单射。选择不变体积形式后，限制到所有单分量的 $H^1(\mathcal O)$ 已是单射，这再次来自切空间张满。两条性质对 $\mathcal O$ 的直和成立，且由长正合列知对有限次扩张仍成立。由[相对群第 2、3 节](relative.md)和 $X$ 的余切丛平凡，得到 (8) 的第一个映射为同构。

**第二个映射。** 在无支撑限制的谱序列中，$H^4(\mathcal R_3)$ 无流出。可能流入的只有 $H^2(\mathcal R_2)$ 和 $H^1(I)$ 的子商。用乘二拉回 $[2]^*$，在 $H^p(\Omega^c_{X/\mathbf C})$ 上特征值为 $2^{p+c}$。由[相对群的滤过](relative.md)，前两源的可能特征值均至多 $2^3$，目标均至少 $2^4$。更确切地，各空间都被以所列值为根的某个多项式消去，这由有限滤过和长正合列得到，不要求有限维。因此流入全零，第二个映射单射。

由第 1 节，$\partial W$ 的绝对像为零。有理化不损失相对群信息。结合 (7)、(8) 得 $\gamma=0$，从而 $W$ 在 $K_0^Y(X')$ 中有整数提升。

## 6　从共同原点推入最高层

为后面的关系提升另记一条结论。若 $Y$ 为任意非空的上述乘积图并，允许切空间不张满，则
$$
 H^4_{\{0\}}(X,\mathcal R_4)\twoheadrightarrow H^4_Y(X,\mathcal R_4).
 \tag{10}
$$
对 $\mathcal O$，这是第 5 节的原点形式芽单射的对偶。它对直和及有限次扩张仍成立，因这些拟凝聚层的带支撑四次上同调右正合。故对 $\mathscr{HH}_3(X',X)$ 成立。再用[相对群 (3)](relative.md)的满射及其核的五次支撑上同调为零，即得 (10)。此核正是 $\mathcal R_3$ 经 Connes $B$ 的像，与 $\mathcal R_3$ 同构。
