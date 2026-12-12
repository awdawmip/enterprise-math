# 八分歧点的椭圆二覆给出的整条 theta 奇异集

在代数闭域上工作，特征不为 2。令 $\pi:C\to E$ 为光滑连通的二重覆盖，$E$ 为椭圆曲线，分歧集 $B$ 有八个不同几何点。记覆盖对合为 $\iota$，令

$$
 \pi_*\mathcal O_C=\mathcal O_E\oplus\eta^{-1},\qquad
 \eta^2=\mathcal O_E(B),\quad \deg\eta=4,\quad
 K_C\simeq\pi^*\eta .
$$

故 $g(C)=5$。记 $R_b$ 为 $b\in B$ 上的分歧点，$R_S=\sum_{b\in S}R_b$。取 $\delta\in E[2]\setminus\{0\}$，也把 $\delta$ 看作零次线丛。置

$$
 P=\ker\operatorname{Nm}_\pi,\qquad
 \ell=\langle\pi^*\delta\rangle,\qquad
 q:P\longrightarrow A=P/\ell .
$$

这里的核连通。事实上 $\pi^*$ 的核被 2 消去，对非平凡零次线丛 $N$ 有 $h^0(\pi^*N)=h^0(N)+h^0(N\eta^{-1})=0$，所以对偶于范数的 $\pi^*$ 为嵌入。极化取自 $J(C)$ 的标准主极化。$P$ 与 $\pi^*E$ 互为正交补，交于 $\pi^*E[2]$，故限制极化之核恰为这个四点群。

**定理。** 令 $N_\delta$ 为满足以下条件的无序对分数

$$
 B=S\sqcup S^c,\qquad |S|=4,\qquad
 \mathcal O_E(S)\simeq \eta\otimes\delta .
 \tag{1}
$$

补集自动满足同一条件。在 $A$ 的下降主极化上，任一 theta 除子总共只有 $2+N_\delta$ 个奇点，全部是普通二重点。对称 theta 除子的这些点均在 $A[2]$，即有 $2+N_\delta$ 个偶 theta 零点。奇 theta 特征的截面全在原点一阶消失。

## 1　把商的 theta 拉回一个范数纤维

选 $\beta\in\operatorname{Pic}^2(E)$ 使 $\beta^2=\eta\otimes\delta$，其余三种选择相差 $E[2]$。用

$$
 p\longmapsto D=\pi^*\beta\otimes p
$$

把 $P$ 认作 $Z=\operatorname{Nm}^{-1}(\eta\otimes\delta)\subset\operatorname{Pic}^4(C)$。此处 $D$ 表示线丛。考虑 Jacobian 的 theta 除子 $\Theta_C=\{D:h^0(D)>0\}$ 与该纤维的交。以下先分析交的局部方程，并证明 $Z$ 不会整个落在 $\Theta_C$ 中。

$\iota^*$ 在此纤维上对应 $p\mapsto-p$。另有
$$
 K_C\otimes(\iota^* D)^{-1}
 =D\otimes\pi^*\delta .
$$
$\Theta_C$ 在 $\iota^*$ 和 Serre 对偶下均不变，因而交同时对称并在 $\ell$ 的平移下不变。只要交是除子，它便沿有限 étale 商下降为对称有效除子 $\Theta$。其极化拉回到 $P$ 就是上述限制极化，次数为 4。$q$ 的次数为 2，于是 $\Theta$ 给主极化。

## 2　局部线性项与截面数至少二的情形

这里用到的 Jacobian 局部方程可直接从上同调构造。在 $\operatorname{Pic}^{g-1}(C)$ 的局部通用族上，加上次数充分大的固定有效除子，再限制到该除子，得到两个同秩向量丛之间的映射，其核与余核在点 $D$ 上分别计算 $H^0(D)$ 和 $H^1(D)$。行列式切出 $\Theta_C$。消去可逆块后，若 $h^0(D)=r$，剩下 $r$ 阶矩阵的常数项为零。沿切向 $\xi\in H^1(\mathcal O_C)$，一次项为提升截面的障碍 $s\mapsto \xi\smile s$。这由过渡函数乘 $1+\epsilon\xi$，$\epsilon^2=0$，逐片求截面延拓立即得出。因此在 Serre 对偶下，一次矩阵的条目是乘法像

$$
 H^0(D)\otimes H^0(K_C D^{-1})\longrightarrow H^0(K_C)
$$

对 $\xi$ 的取值。限制到 $Z$ 时只需模去范数的余切像，即一维的 $\pi^*H^0(K_E)$。若 $\gamma$ 是 $E$ 上非零正则微分，则 $\omega=\pi^*\gamma$ 的零除子恰为 $R_B$。余下四维反不变余切空间为 $H^0(E,\eta)$。

设 $h^0(D)\ge2$。秩二向量丛 $\pi_*D$ 的行列式是

$$
 \det(\pi_*D)=\operatorname{Nm}(D)\otimes\det(\pi_*\mathcal O_C)=\delta .
$$

非平凡的 $\delta$ 没有截面，故任两全局截面楔积为零。所有截面生成的子层饱和后为线丛 $M$，且 $h^0(M)\ge2$，于是 $\deg M\ge2$。由伴随性 $\pi^*M\to D$ 非零，比较次数强迫它是同构。因此恰有

$$
 D=\pi^*M,\qquad M^2=\eta\otimes\delta .
 \tag{2}
$$

反过来每个这样的 $D$ 恰有两个截面。其对偶 $K_C D^{-1}=\pi^*(M\otimes\delta)$ 也有两个截面。对应乘法

$$
 H^0(M)\otimes H^0(M\otimes\delta)\longrightarrow H^0(\eta)
$$

是同构。因为 $M$ 为无基点二次线性系，由其求值正合列知核是 $H^0(\delta)=0$，两边均四维。因此局部方程的首项为四个独立线性形式组成的二阶行列式，Hessian 满秩。特别地 $Z$ 没有整个落入 $\Theta_C$，第一节的下降已成立。式 (2) 的四个点模 $\ell$ 后给两个普通二重点。

## 3　截面唯一时的切触和 Hessian

若 $h^0(D)=1$，其唯一有效除子 $D_0$ 和对偶有效除子 $D_1$ 给出光滑 $\Theta_C$ 上的法向微分，零除子为 $D_0+D_1$。在 $Z$ 上成为奇点的充要条件是这个微分正比于 $\omega$，即 $D_0+D_1=R_B$。于是 $D_0=R_S$，恰好得到 (1)。

反过来，满足 (1) 的 $R_S$ 确有 $h^0=1$。在分歧点取局部参数 $t$，$\iota(t)=-t$。允许一阶极点只会给反不变分量增加一个基底上的简单极点，因而

$$
 \pi_*\mathcal O_C(R_S)=\mathcal O_E\oplus\eta^{-1}(S)
 =\mathcal O_E\oplus\delta .
$$

补集和原集相差 $\pi^*\delta$，由 $\mathcal O_C(R_B)=K_C$ 和 $2R_S=\pi^*S$ 即得。不同四点集的有效除子不同，截面唯一保证线丛类也不同。因此每个无序对分恰给商上的一个点。

**切触均非退化。** 在 $\Theta_C$ 的光滑处，Gauss 映射取值于 $\mathbf P H^0(K_C)$，给出上述法向微分。$D_0=R_S$ 为四个不同点，可以在其附近使用四点的位置作参数。事实上 Abel 映射的微分对偶为 $H^0(K_C)\to H^0(K_C|_{D_0})$，核为 $H^0(K_C(-D_0))=k\omega$，故微分满秩。微分 $\omega$ 的八个零点全简单，每个在一阶变形下都唯一延拓。以下直接给出 Gauss 映射的微分。

固定一组反不变微分，在 $R_b$ 处选择局部参数 $t_b$，令其四个取值系数构成列 $v_b$，并写 $\omega=(c_b t_b+\cdots)\,dt_b$，$c_b\ne0$。对 $S$ 中的四点拼列得可逆矩阵 $V_S$，记 $C_S=\operatorname{diag}(c_b)_{b\in S}$。以速度列 $u$ 移动四点时，Abel 切向在 $T_0P$ 坐标中为 $V_Su$。保持法向微分在移动点上为零，得到其一阶变化 $h$ 满足

$$
 V_S^{\,t}h=-C_Su .
$$

故 Gauss 微分为 $-V_S^{-t}C_SV_S^{-1}$，可逆。它在相差非零倍数的意义下正是限制方程的 Hessian。理由是用平移不变向量场平凡化余切丛，Gauss 微分即对局部方程的梯度求导再模去 $\omega$。$Z$ 是阿贝尔子簇的平移，切空间在此平凡化中恒为 $\omega$ 的零空间，且限制方程一次项为零。因此沿 $Z$ 对梯度的导数就是该点的二次微分。此论证在正特征中也不需要解析对数坐标。

可以选取代表使切锥二次型 $Q_S$ 满足

$$
 Q_S^{-1}=\sum_{b\in S} c_b^{-1}v_bv_b^t .
 \tag{3}
$$

右端的矩阵元是两反不变微分之积除以 $\omega$ 在 $R_b$ 的留数之和。全曲线留数和为零，故换为补集恰给相反数。这也说明式 (3) 对局部参数选择无依赖。

## 4　从交到所有 theta 特征

以上已穷尽 $\Theta_C|_Z$ 的一切奇点，且二次项非退化。因 $q$ 是 étale 映射，商上奇异子概形亦为约化的 $2+N_\delta$ 点。在 (1)、(2) 中均有 $D^2=\pi^*(\eta\otimes\delta)$，所以对应 $p\in P[2]$，奇点全落在 $A[2]$ 中。主极化上的对称代表正好由 $\Theta$ 作 $A[2]$ 平移得到，一般代表也只差一次平移。

归一化的 $[-1]$ 在原点纤维上为恒等，在截面上的符号由最低次非零齐次项的奇偶性确定，因微分为负恒等。这给出偶 theta 零点恰为上述普通二重点，奇 theta 特征必为光滑零点，证毕。
