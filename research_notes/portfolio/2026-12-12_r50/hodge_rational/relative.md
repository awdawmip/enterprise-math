# 平方零族的带支撑相对群

本节约定 $X$ 是复光滑射影簇，$X'$ 光滑于
$R=\mathbf C\oplus V$，$V^2=0$，中央纤维为 $X$。$V$ 有限维，固定参数基，令 $D=\mathbf Q\oplus V_0$ 为同一基给出的有理平方零代数。记 $I=V\otimes_{\mathbf C}\mathcal O_X$ 为纤维理想。微分、Hochschild 及循环同调的绝对底域均为 $\mathbf Q$，写 $X'/R$ 时才对 $R$ 取微分。

## 1　障碍和局部到整体

用非连通代数 $K$ 理论及其 Zariski 下降。$K^Y$ 表示带闭支撑 $Y\subset X$ 的谱，由限制到补集的同伦纤维给出。带支撑群 $K_0^Y$ 用完美复形的 Grothendieck 群实现，见 Thomason–Trobaugh 的局部化定理。记 $\mathcal R_j$ 为 $K(X',X)=\operatorname{fib}(K(X')\to K(X))$ 的第 $j$ 个同伦层，此处先在各开集取相对谱再作层化。

由 [Cortiñas–Haesemeyer–Weibel，Definition 5.1、Theorem 6.1](https://arxiv.org/pdf/math/0703133v2)，幂零相对 Chern 特征给出自然等价
$$
 K(X',X)\simeq HN(X',X)\simeq HC(X',X)[1] .
$$
同样适用于开集，故取支撑后相对群也都是有理向量空间。局部在光滑仿射图上可取分裂 $B'=B\otimes_{\mathbf Q}D$。这是用 $B$ 对 $\mathbf C$ 形式光滑提升恒等映射，再用平坦性检验所得同构。故 $\mathcal R_j=0$ 对 $j\le0$ 成立，对 $j\ge1$ 为相对 $HC_{j-1}$ 层，且
$$
 0\longrightarrow\mathcal R_j\longrightarrow
 \mathcal K'_j\longrightarrow\mathcal K_j\longrightarrow0
 \tag{1}
$$
逐茎分裂。相对比较全程针对光滑中央纤维的幂零厚化，无需厚化在 $\mathbf Q$ 上光滑。

将相对谱按同伦度截断，得到
$$
 E_2^{p,j}=H^p_Y(X,\mathcal R_j)
  \Longrightarrow K_{j-p}^Y(X',X),\qquad
 d_r:(p,j)\longmapsto(p+r,j+r-1).
 \tag{2}
$$
这里 $H^p_Y(X,\mathcal R_j)=0$ 若 $p>\dim X$。确实，第 4 节的局部计算说明每个 $\mathcal R_j$ 作为加法层局部同构于绝对微分层的直和。光滑坐标中这些层都是自由层的直和，因而在余维 $r$ 点的局部上同调仅见于次数 $r$。用按余维滤过的 Cousin 解消，即得所需带支撑维数界。谱序列收敛也可先用一般 Zariski 上同调维数界和开补集给出的 $\dim X+1$ 粗界。故每个总次数都只用有限层。下文称由 $\tau_{\ge j}$ 映入的部分为第 $j$ 层滤过，$K_0$ 上恰为 $p\ge j$ 的部分。

从含支撑的类 $\xi\in K_0^Y(X)$ 到 $K_{-1}^Y(X',X)$ 的边界记为 $\partial$。若选定 $\xi$ 在 $\tau_{\ge j}$ 上的提升，则 $\partial$ 也有该截断上的提升。其投向
$H^{j+1}_Y(X,\mathcal R_j)$ 的值正是中央类在 $H^j_Y(X,\mathcal K_j)$ 的像沿 (1) 的连接。事实上局部分裂保证三项逐个截断后仍给出纤维序列，且投向第 $j$ 个同伦层与该序列相容。

## 2　需要的四层

记 $\Omega^a=\Omega^a_{X'/\mathbf Q}$。在下面的表示中 $I\Omega^a$ 是乘法像，自动为 $\mathcal O_X$ 模。有自然表示
$$
 \begin{array}{ll}
 \mathcal R_1=I,&\mathcal R_2=I\Omega^1,\\
 \mathcal R_3=I\Omega^2\oplus
     (\mathcal O_X\otimes_{\mathbf Q}T),&
 \mathscr{HH}_3(X',X)\twoheadrightarrow\mathcal R_4,
 \end{array}
 \qquad T=\operatorname{Sym}^3_{\mathbf Q} V_0 .
 \tag{3}
$$
这里的自然性取固定底环 $R$ 上的态射。给出验证，尤其说明奇异底环的额外直和项。

在分裂图中给参数及其微分赋次数 1，中央环及其微分赋次数 0。相对形式即投到中央环为零的部分，只有正次数。Euler 导子收缩 $\iota$ 把相对形式送入 $I\Omega^{a-1}$，杀掉 $I\Omega^a$，且 $d\iota+\iota d$ 等于次数算子。因此相对 $a$ 形式模掉相对全微分后由 $I\Omega^a$ 唯一表示，$d$ 在此子空间单射。包含映射本身不依赖分裂，故可粘合。$HC_0$ 与 $HC_1$ 的标准计算立即给出前两层。

在相对 Connes 正合列中，$B:HC_0\to HH_1$ 是单射 $d$，所以 $HC_2$ 由 $HH_2$ 除去 $B(HC_1)$ 得到。交换代数 $HH_2$ 有由一次形式 shuffle 积给出的 $\Omega^2$ 直和项，投影用 $a_0\otimes a_1\otimes a_2\mapsto a_0\,da_1\wedge da_2/2$。$B(a\,db)$ 正给出 $da\wedge db$ 的反对称代表。因此 $B:HC_1\to HH_2$ 也单射，继而 $HH_3\to HC_3$ 满射。

计算 $HH_2$ 到形式投影的核。$B$ 作为光滑复代数，在绝对底域上可用 HKR，因 $\mathbf C$ 为光滑 $\mathbf Q$ 代数的滤过直极限，亦可用[前篇第 3 节](../hodge/nine.md)的 étale 计算。Künneth 公式把投影核化为 $B$ 张量 $D$ 上的相应核。在 $D$ 上用正规化链 $D\otimes V_0^{\otimes j}$。第 2 次的系数为 1 的闭链须在后两位反对称，精确给出该次数的二形式。系数在 $V_0$ 中的链全部闭合，边界关系是三项张量的循环置换，因为参数积全为零。循环余不变量在特征零中为 $\operatorname{Sym}^3V_0\oplus\bigwedge^3 V_0$，第二项精确映到 $V_0\Omega_D^2$。所以投影核为 $T$，被参数理想消去。每个 $T$ 元素从参数环映入后只需乘一个中央函数的任意提升，与提升的选择无关。这样得到全局直和项和 (3)。

约定将单位乘积的 $K$ 类写为花括号。在 $\mathcal R_2$ 和 $\mathcal R_3$ 的形式项上，采用相容符号时有
$$
 \{1+a,f\}\longmapsto a\,d\log f,\qquad
 \{1+a,f,g\}\longmapsto a\,d\log f\wedge d\log g ,
 \qquad a\in I,\quad f,g\in\mathcal O_{X'}^\times.
 \tag{4}
$$
第二式只写对 $I\Omega^2$ 的投影。验证可把相对 Chern 特征再投到 $HH$，即 Dennis 迹。单位的迹为 $d\log$，乘积取 shuffle，按 $1/j!$ 归一投影到形式即外积。在 $HC_{j-1}\to HN_j\to HH_j$ 一侧该复合为 Connes $B$，投到形式为 $d$，$T$ 的投影为零。由上面的单射性和 $a\,da=0$ 得 (4)。在局部环中一次微分由单位的微分生成，故这些符号的形式投影张成相应各项。若统一改用相反的连接符号，只会改变边界的整体符号。

## 3　对偶与自然滤过

导出对偶 $\mathbb D=R\mathcal Hom(-,\mathcal O)$ 在 $K$ 谱上给出对合，保留支撑。在交换环上它保乘法，单位给出的 $K_1$ 元素取逆。这也可由有限自由模上的逆转置与张量相容直接看出。于是三单位的乘积在 $\mathcal R_3$ 上为负特征向量。

$\mathcal O_X\otimes T$ 对该对合稳定。确实它局部由有理对偶数环 $\mathbf Q[\epsilon]/(\epsilon^2)$ 的相对 $K_3$ 通过 $\epsilon\mapsto b v$ 的像生成，$b\in B,\ v\in V_0$。对偶数环的 (3) 只有一维 $T$ 项，正规化链 $\epsilon\otimes\epsilon\otimes\epsilon$ 的像在形式项为零，在 $T$ 项为 $b^3v^{\otimes3}$。这由 Künneth 投影把中央系数相乘即得。纯立方张成对称三次幂，每个 $b$ 都是立方的有理线性组合，故得稳定性。由 (4) 在商上对合为负，故
$$
 \mathcal R_3^{+}=(\mathcal O_X\otimes_{\mathbf Q} T)^{+}.
 \tag{5}
$$
无需判定对偶数环上对合的具体符号。

对 $I\Omega^a$ 按至多多少个来自 $X'/R$ 的相对微分作递增滤过。用局部坐标展开，滤商是 $\Omega^c_{X/\mathbf C}$ 的直和，$0\le c\le a$，系数来自底环的绝对微分乘参数理想。对 $\mathscr{HH}_3(X',X)$ 同样有有限滤过，滤商是 $0\le c\le3$ 的这些直和。具体地先按至多 $c$ 个相对一次因子滤过 $\mathscr{HH}_3(X'/\mathbf Q)$，商为
$$
 \Omega^c_{X'/R}\otimes_R HH_{3-c}(R/\mathbf Q).
$$
证明见[前篇第 3 节](../hodge/nine.md)。限制到中央纤维在滤商上逐项满射，故相对核取对应的核。底系数先按参数理想再滤过，便得到所述中央层。上述滤过都在固定底环上的拉回下自然。系数因 $\Omega_{\mathbf C/\mathbf Q}$ 可以无限维，所用准紧分离开集上的拟凝聚上同调和带支撑上同调均与直和交换。

## 4　同源推前

在[关系提升](relation.md)中要沿有限 étale 自映射 $f=[N]$ 使用推前。设 $f(Y)\subset Y$，支撑映射由推前再扩大到 $Y$ 给出。$\mathcal R_2,\mathcal R_3$ 是拟凝聚层，有限映射的高次直像为零。故推前在 (2) 这些行上由层的迹给出，先取在原支撑上的类，允许扩大到 $f^{-1}Y$ 后再取迹。

补充这一相容性的理由。相对谱先作导出直像，再用完美复形的有限推前映到目标相对谱。对仿射开集及其有限原像，各相对群由仿射相对循环同调给出。在所需的第 1、2、3 次上，局部到整体没有高次修正。事实上所有相对同伦层均为局部仿射可无高次上同调的层，这也可直接由相对 $HH$ 层开始，用 Connes 正合列和下降证明如下。

在固定分裂 $B'=B\otimes_{\mathbf Q}D$ 的仿射图上，按参数总次数 $\ell\ge1$ 分解正规化 Hochschild 链。在 $D$ 一侧，每个这样的次数只有相邻两项，次数为 $\ell,\ell-1$，均为 $V_0^{\otimes\ell}$。边界为 $1-\rho$，其中 $\rho$ 为乘 $(-1)^{\ell-1}$ 的循环置换。反向的 Connes 算子为 $1+\rho+\cdots+\rho^{\ell-1}$，因而在这两项的同调上由低到高是同构。与 $HH_*(B)$ 作 Künneth 积后，Connes 算子在同调上按带符号的两因子之和作用。这是 shuffle 的标准 $B$ 公式，两边之差为循环 shuffle 的 Hochschild 链同伦，见 Loday《Cyclic Homology》第 4 章的 cyclic Eilenberg–Zilber 公式。故对每个 $\ell$，相对 $HH$ 上的 $B$ 复形正合，且原来低项的张量部分直补 $\operatorname{im} B$。具体地，$B$ 从低项投到高项是同构，所以像与低项交零，给定高项可减去像而落到低项。

现在由相对 Connes 正合列从下归纳，$HH_j\to HC_j$ 满射，$HC_j\to HH_{j+1}$ 单射。归纳步使用 $\ker(B:HH_j\to HH_{j+1})=\operatorname{im}(B:HH_{j-1}\to HH_j)$。故 $HC_j$ 作为加法群在分裂图上自然同构于上述低项的直和，即
$$
 \bigoplus_{1\le\ell\le j+1}
   HH_{j+1-\ell}(B/\mathbf Q)\otimes_{\mathbf Q}
   (V_0^{\otimes\ell})_{\rho}.
$$
下标是余不变量。表示与该分裂图上的主开集相容，因而各层在图上作为加法层均同构于拟凝聚层。有限映射的仿射原像也能选取这样的分裂。这证明逐层取导出直像时高次直像均为零，因维数有界也就能交换同伦截断与导出直像。

最后核对这些直像上的映射。在有限 étale 覆盖分裂后，推前为各支的和，这是完美复形有限平坦推前的平坦换基公式。仿射的相对 $K$ 群识别与 étale 拉回自然，(3) 前三层的表示及滤过在 étale 拉回下按张量换基。因而可在忠实平坦的 étale 覆盖检验迹公式。特别在中央滤商 $\Omega^c_{X/\mathbf C}$ 上就是有限 étale 迹。在 (5) 的直和项上推前也与对偶交换，可由各支求和或有限 étale 的迹完美配对得到。
